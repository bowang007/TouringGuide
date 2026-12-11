"""The built shell of the model, as the web data needs it: tools/render/data/shell.json; and what stands in each
room of the built model: tools/render/data/room_inventory.json.

  $BLENDER -b tools/render/.cache/house_v19.blend --python tools/render/dump_shell.py [-- --out FILE] [--inventory FILE]

Runs inside Blender on a BUILT model and only reads it (the .blend is never saved). It writes what the tour's
scene file has to say about walls, door leaves and foundations, taken from the model itself, in plan feet (x west
to east, y up, z from the rear to the street):

  walls        every wall piece of the collection `shell` (its `scene_index` names a SCENE object of the group
               'walls'): name, index, own (True for the piece that still carries its own index in its name,
               "1777 Primary - rear wall"; False for a copy the build made of it, which has a name of its own),
               y [low, high] and outline, the piece's plan outline as [x, z] corners (a convex polygon; the build
               makes wall pieces as upright prisms). `prism` is False for the few pieces that are not (a gable
               triangle, the wall over the kitchen window's arch): their outline is the box of the piece, and
               `mesh` holds the piece itself, {v: [[x, y, z], ...], t: [[a, b, c], ...]}: its corners in plan
               feet and its triangles, wound so that the faces look outward.
  slabs        the floor and ceiling pieces of `shell` that carry their own index, in the same form
  base         the foundation pieces (group 'base'), in the same form
  leaves       the staged door leaves and the bypass closet panels of the collection `openings`: name, y, and the
               leaf's plan rectangle as centre [x, z], size [length, thickness] and rot (radians about the vertical
               axis, the scene file's convention: the length runs along (cos rot, -sin rot))
  garage_door  the vehicle door's slab: box [x0, x1, y0, y1, z0, z1]
  skylights    the four panes: name and box
  indices      every scene_index that has an object in the build (an index that is not listed is a SCENE object the
               build no longer has)

tools/render/apply_revisions_web.py reads the file and gives each SCENE box the place of its piece (nineteenth
round); it checks the pieces against the schedules of bl/revision_spec.py (V19_DOORS, V19_WINDOWS, V19_WALLS)
before it writes. Run this tool again after every build that changes a wall or a door, then the data sequence
(tools/render/README.md). Numbers are rounded to 4 decimals; the output does not depend on the date or the path.

room_inventory.json (nothing reads it; it is the record of what the model holds, room by room):
  {room: {'name', 'id', 'bounds_ft' [x0, x1, z0, z1], <kind>: {piece name: count}}}
A room is a row of bl/revision_spec.py V19_ROOM_TABLE (rooms and open spaces, by its key); an object belongs to the
smallest room rectangle that holds the middle of its box, 'between rooms' when none does inside the house (wall
pieces, doors, windows), 'outside' beyond the walls. Kinds: 'shell' (collection `shell`), 'openings', 'lights'
(light objects and the light collections) and 'fit-out' (everything the zones build: fixtures, furniture, decor).
Piece names are the objects' names without their running numbers, so "kd stool seat 0..3" is one line with the
count 4. The site far from the house (ext_far, ext_context) is counted, not listed.
"""
import json
import math
import os
import re
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from bl import revision_spec as RV  # noqa: E402  (plain Python)

FT = 0.3048
OUT = os.path.join(HERE, 'data', 'shell.json')
INVENTORY = os.path.join(HERE, 'data', 'room_inventory.json')
CONCEPT = os.path.join(HERE, 'data', 'concept', 'scene.json')
LEAF = re.compile(r' door leaf( \(open\))?$| sliding panel (north|south)$')
GARAGE_DOOR = re.compile(r'^ext garage door frame$')
SKY_PANE = re.compile(r' skylight( east| west)? glass$')
PRISM_TOL = 2e-3


def hull(pts):
    """Convex hull of plan points, counter-clockwise, collinear points dropped."""
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 1e-7:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 1e-7:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def area(h):
    return abs(sum(h[i][0] * h[(i + 1) % len(h)][1] - h[(i + 1) % len(h)][0] * h[i][1] for i in range(len(h)))) / 2


def measure(ob, deps, mesh=None):
    """(box, hull of the plan points, volume in cubic feet) of a mesh object, modifiers applied. With `mesh` (a
    dict) the object's corners and triangles are put into it: {'v': plan feet, 't': corner numbers}; plan feet
    are a turn of Blender's axes, so a triangle keeps its winding."""
    ev = ob.evaluated_get(deps)
    me = ev.to_mesh()
    mw = ob.matrix_world
    ws = [mw @ v.co for v in me.vertices]
    xs, ys, zs = [w.x / FT for w in ws], [w.z / FT for w in ws], [-w.y / FT for w in ws]
    vol = 0.0
    for p in me.polygons:
        vs = [ws[i] for i in p.vertices]
        for k in range(1, len(vs) - 1):
            vol += vs[0].dot(vs[k].cross(vs[k + 1])) / 6.0
    if mesh is not None:
        me.calc_loop_triangles()
        mesh['v'] = [[r4(x), r4(y), r4(z)] for x, y, z in zip(xs, ys, zs)]
        mesh['t'] = [list(t.vertices) for t in me.loop_triangles]
    ev.to_mesh_clear()
    box = [min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)]
    return box, hull([(round(x, 5), round(z, 5)) for x, z in zip(xs, zs)]), abs(vol) / FT ** 3


def r4(v):
    return round(float(v), 4) + 0.0         # no -0.0


def piece(ob, deps, index, own, with_mesh=False):
    mesh = {}
    box, h, vol = measure(ob, deps, mesh)
    height = box[3] - box[2]
    prism = len(h) >= 3 and abs(area(h) * height - vol) <= PRISM_TOL * max(1.0, vol)
    if not prism:                           # not an upright prism: its box stands for it
        h = [(box[0], box[4]), (box[1], box[4]), (box[1], box[5]), (box[0], box[5])]
    out = {'name': ob.name, 'index': index, 'own': own, 'y': [r4(box[2]), r4(box[3])],
           'outline': [[r4(x), r4(z)] for x, z in h], 'prism': prism}
    if with_mesh and not prism:             # ... and a wall piece is written out as it is built
        out['mesh'] = mesh
    return out


def rectangle(h):
    """Centre, (length, thickness) and rot of the smallest rectangle round a leaf's plan outline, its length along the
    outline's longest edge."""
    k = max(range(len(h)), key=lambda i: math.hypot(h[(i + 1) % len(h)][0] - h[i][0], h[(i + 1) % len(h)][1] - h[i][1]))
    dx, dz = h[(k + 1) % len(h)][0] - h[k][0], h[(k + 1) % len(h)][1] - h[k][1]
    n = math.hypot(dx, dz)
    dx, dz = dx / n, dz / n
    if dx < -1e-9 or (abs(dx) <= 1e-9 and dz < 0):          # one direction for a line: rot in (-90, 90] degrees
        dx, dz = -dx, -dz
    us = [p[0] * dx + p[1] * dz for p in h]
    vs = [-p[0] * dz + p[1] * dx for p in h]
    cu, cv = (min(us) + max(us)) / 2, (min(vs) + max(vs)) / 2
    rot = math.atan2(-dz, dx)
    return ([r4(cu * dx - cv * dz), r4(cu * dz + cv * dx)], [r4(max(us) - min(us)), r4(max(vs) - min(vs))],
            round(rot, 6) + 0.0)


def inventory():
    """What stands in each room of the built model (see the head)."""
    rooms = [(r['key'], r['x'] + r['z']) for r in RV.V19_ROOM_TABLE if r['kind'] in ('room', 'space')]
    x0 = min(r[1][0] for r in rooms) - 0.5
    x1 = max(r[1][1] for r in rooms) + 0.5
    z0 = min(r[1][2] for r in rooms) - 0.5
    z1 = max(r[1][3] for r in rooms) + 0.5
    out = {key: {'name': RV.V19_ROOMS[key]['name'], 'id': RV.V19_ROOMS[key]['id'],
                 'bounds_ft': [r4(v) for v in rect]} for key, rect in rooms}
    out['between rooms'] = {'name': 'Walls, doors and windows between the rooms', 'id': None, 'bounds_ft': None}
    out['outside'] = {'name': 'Outside the walls: roof, site, garden, street', 'id': None, 'bounds_ft': None}
    far = {}
    for ob in bpy.data.objects:
        if ob.type not in ('MESH', 'LIGHT', 'CURVE', 'CURVES'):
            continue
        cols = sorted(c.name for c in ob.users_collection)
        if any(c in ('ext_far', 'ext_context') or c.startswith('ext_lib') or c == 'portals' for c in cols):
            far[cols[0]] = far.get(cols[0], 0) + 1
            continue
        if ob.type == 'MESH' and ob.data and len(ob.data.vertices):
            mw = ob.matrix_world
            cs = [mw @ __import__('mathutils').Vector(c) for c in ob.bound_box]
            x = (min(c.x for c in cs) + max(c.x for c in cs)) / 2 / FT
            z = -(min(c.y for c in cs) + max(c.y for c in cs)) / 2 / FT
        else:
            p = ob.matrix_world.translation
            x, z = p.x / FT, -p.y / FT
        inside = [(( b[1] - b[0]) * (b[3] - b[2]), key) for key, b in rooms if b[0] <= x <= b[1] and b[2] <= z <= b[3]]
        if inside:
            room = min(inside)[1]
        elif x0 <= x <= x1 and z0 <= z <= z1 + 2.5:
            room = 'between rooms'
        else:
            room = 'outside'
        if ob.type == 'LIGHT' or any('lights' in c for c in cols):
            kind = 'lights'
        elif 'shell' in cols or 'exterior_shell' in cols:
            kind = 'shell'
        elif 'openings' in cols:
            kind = 'openings'
        else:
            kind = 'fit-out'
        name = re.sub(r'\.\d{3}$', '', ob.name)
        name = re.sub(r'^\d{4} ', '', name)
        name = re.sub(r'( \d+(\.\d+)?(,\d+(\.\d+)?)?| [a-z]\d+ [a-z]\d+| #\d+)+$', '', name)
        bucket = out[room].setdefault(kind, {})
        bucket[name] = bucket.get(name, 0) + 1
    for room in out.values():
        for kind in ('shell', 'openings', 'fit-out', 'lights'):
            if kind in room:
                room[kind] = dict(sorted(room[kind].items()))
    out['outside']['far site (objects per collection, not listed)'] = dict(sorted(far.items()))
    return {'_about': 'What stands in each room of the built model (%s), written by tools/render/dump_shell.py; see '
                      'its head. Rooms are the rows of bl/revision_spec.py V19_ROOM_TABLE.'
                      % os.path.basename(bpy.data.filepath), **out}


def write(path, data):
    text = json.dumps(data, indent=1, ensure_ascii=False) + '\n'
    if os.path.exists(path) and open(path, encoding='utf-8').read() == text:
        return 'unchanged'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    return 'wrote'


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    out_path = argv[argv.index('--out') + 1] if '--out' in argv else OUT
    inv_path = argv[argv.index('--inventory') + 1] if '--inventory' in argv else INVENTORY
    groups = [o['group'] for o in json.load(open(CONCEPT))['objects']]
    deps = bpy.context.evaluated_depsgraph_get()
    walls, slabs, base, leaves, sky, indices, door = [], [], [], [], [], set(), None
    for ob in sorted(bpy.data.objects, key=lambda o: o.name):
        idx = ob.get('scene_index')
        if idx is not None:
            indices.add(int(idx))
        if ob.type != 'MESH' or not ob.data or not len(ob.data.vertices):
            continue
        cols = {c.name for c in ob.users_collection}
        if 'shell' in cols and idx is not None and int(idx) < len(groups):
            idx = int(idx)
            own = ob.name.startswith('%04d ' % idx)
            g = groups[idx]
            if g == 'walls':
                walls.append(piece(ob, deps, idx, own, with_mesh=True))
            elif g == 'base':
                base.append(piece(ob, deps, idx, own))
            elif g in ('floor', 'ceiling') and own:
                slabs.append(dict(piece(ob, deps, idx, own), group=g))
        elif 'openings' in cols and LEAF.search(ob.name):
            box, h, _ = measure(ob, deps)
            c, size, rot = rectangle(h)
            leaves.append({'name': ob.name, 'y': [r4(box[2]), r4(box[3])], 'c': c, 'size': size, 'rot': rot})
        elif 'ext_garage_door' in cols and GARAGE_DOOR.search(ob.name):
            door = [r4(v) for v in measure(ob, deps)[0]]
        elif SKY_PANE.search(ob.name):
            sky.append({'name': ob.name, 'box': [r4(v) for v in measure(ob, deps)[0]]})
    key = lambda p: (p['index'], not p['own'], p['name'])      # noqa: E731  (the own piece first, then its copies)
    data = {
        'about': 'The built shell of the tour model, written by tools/render/dump_shell.py from the .blend named in '
                 '`blend`; plan feet. Do not edit by hand: build, then run the tool again.',
        'blend': os.path.basename(bpy.data.filepath), 'objects': len(bpy.data.objects),
        'walls': sorted(walls, key=key), 'slabs': sorted(slabs, key=key), 'base': sorted(base, key=key),
        'leaves': sorted(leaves, key=lambda p: p['name']), 'garage_door': door,
        'skylights': sorted(sky, key=lambda p: p['name']), 'indices': sorted(indices),
    }
    state = write(out_path, data)
    print('dump_shell: %s %s: %d wall pieces (%d copies), %d slabs, %d foundations, %d leaves and panels, %d skylight '
          'panes, %d scene indices in the build' % (state, out_path, len(walls), sum(not p['own'] for p in walls),
                                                    len(slabs), len(base), len(leaves), len(sky), len(indices)))
    inv = inventory()
    print('dump_shell: %s %s: %d rooms and spaces, %d pieces listed' % (
        write(inv_path, inv), inv_path, len(inv) - 3,
        sum(n for room in inv.values() if isinstance(room, dict) for kind in ('shell', 'openings', 'fit-out', 'lights')
            for n in room.get(kind, {}).values())))


if __name__ == '__main__':
    main()
