"""Look for holes in the built shell: ceilings that open into the attic, floors that open to the plinth.

  $BLENDER -b tools/render/.cache/house.blend --python tools/render/check_holes.py

Casts a grid of rays (every 0.2 ft over the house footprint) up from 7 ft and down from 1 ft against the
`shell`, `openings` and `exterior_shell` collections only, so furniture and rugs can't hide a hole.
Prints one line per object that a ray should not have met, with the area it covers; the first line
(`scan: ...`) says what was scanned. Rays that start inside a wall's thickness meet the wall's head.

Ceilings (tags `ceiling`, `height`). An upward ray must stop
  * on a ceiling slab of the shell (a name with ceiling, vault, infill or soffit) at the height the plan
    gives that place: 8 ft, or what bl/revision_spec.py V19_CEILINGS says: 10 ft in the foyer from the line
    z 28.362 to the entry wall, Bedroom 3's vault (8.000 at the west and east walls, 11.096 at the ridge on
    the room's middle). A slab at another height prints as `height` with the height wanted;
  * or on a piece of `openings` whose name says ceiling, skylight or lining (a skylight's well, a part
    that reaches 7 ft and is named "(ceiling band)"), at any height;
  * or on a wall's or header's top at 8 ft, or on the underside of a wall piece at that place's ceiling
    height (the drop face between the hall's 8 ft and the foyer's 10 ft ceiling).
Anything else, or nothing, prints as `ceiling`.

Floors (tags `floor`, `level`, `seam`). A downward ray must stop on a floor at its level: the house floor
at 0, and what V19_FLOORS says: the garage floor at -0.917 with the step at the foyer door at -0.458.
Lower than that, or nothing, prints as `floor`; a floor slab more than 0.15 ft too high prints as `level`
(the garage slab while it still lies at the house's level); bare foundation prints as `seam` (a 0.07 ft
grid). The porch slab of the entry recess (-0.417) lies outside the house's front line and is scanned on
its own, against the same collections and `ext_site`: its first surface from above must be at its level.

Bedroom 3's bay lies outside the house's front line too (the house scan ends 0.1 ft inside the line of the
wing's street wall, relayout.OUTER, which is the bay's mouth: the room's whole width). Its CEILING is scanned on
its own, on a 0.1 ft grid inside the outline of its two canted walls and its front (bl/revision_spec.py
V19_WALLS), 0.1 ft off the mouth's line and off each wall: the underside of the header over the mouth and the
flat ceiling in front of it, both at 7.600 (V19_CEILINGS). The bay's windows stand in its walls' thickness and
are not met by these rays.

Not scanned: the bay's floor (it is under the window seat, which is no shell piece), the walls' own thickness
along the four outer walls and round the bay (so no window's glass), the two rear landings and everything
else outdoors.

Last, baseboards with no wall behind them (each run sampled every 0.1 ft, looking for a shell wall within
0.25 ft on either side). bl/revisions.py repairs floor seams and baseboards (floor_gaps, skirting_trim),
so after a build both should print nothing.
"""
import collections
import json
import os
import re
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

FT = 0.3048
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import relayout as R  # noqa: E402
from bl import revision_spec as RS  # noqa: E402  (pure Python: V19_FLOORS, V19_CEILINGS, V19_CEILING)

KEEP = {'shell', 'openings', 'exterior_shell'}
PORCH_KEEP = KEEP | {'ext_site'}                  # the porch slab may be a shell piece or a piece of the site
CEILING = re.compile(r'ceiling|vault|skylight|lining|infill|soffit', re.I)
FLOOR = re.compile(r'floor|slab|concrete|paving|substrate', re.I)
TOL_CEIL = 0.06                                   # a ceiling slab is at its height within this (ft)
TOL_FLOOR = 0.06                                  # a floor may lie this far below its level ...
TOL_HIGH = 0.15                                   # ... and a floor slab this far above it (tile floors: 0.10)


def shell_bvh(keep=KEEP):
    """BVH of the collections `keep`; owner[i] = (object name, True when it is in `openings`)."""
    dg = bpy.context.evaluated_depsgraph_get()
    verts, polys, owner = [], [], []
    for ob in bpy.data.objects:
        cols = {c.name for c in ob.users_collection}
        if ob.type != 'MESH' or ob.hide_render or not (cols & keep):
            continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        mw, base = ob.matrix_world, len(verts)
        verts += [mw @ v.co for v in me.vertices]
        for p in me.polygons:
            polys.append([base + i for i in p.vertices])
            owner.append((ob.name, 'openings' in cols))
        ev.to_mesh_clear()
    return BVHTree.FromPolygons(verts, polys), owner


def floor_y(x, z):
    """The level a floor must have at (x, z): bl/revision_spec.py V19_FLOORS, else the house floor."""
    for _name, y, (x0, x1, z0, z1) in RS.V19_FLOORS:
        if x0 <= x <= x1 and z0 <= z <= z1:
            return y
    return 0.0


def ceiling_y(x, z):
    """(the height a ceiling's underside must have at (x, z), that height in words): V19_CEILINGS, else the flat
    8 ft."""
    for name, kind, (x0, x1, z0, z1), h in RS.V19_CEILINGS:
        if x0 <= x <= x1 and z0 <= z <= z1:
            if kind == 'vault':                     # springing h[0] at x0 and x1, ridge h[1] on the middle
                xm = (x0 + x1) / 2
                return h[0] + (h[1] - h[0]) * (1.0 - abs(x - xm) / (xm - x0)), f'the vault of {name}'
            return h[0], f'{h[0]:.2f} ({name})'
    return RS.V19_CEILING, f'{RS.V19_CEILING:.2f}'


def main():
    bvh, owner = shell_bvh()
    ex = json.load(open(os.path.join(HERE, 'data', 'scene.json')))['extent'][0]
    o, wall = R.OUTER, 0.45
    foyer = (R.FOYER_WALL[0], R.FOYER_WALL[0] + 6.5)

    def front(x):                                   # inside face of the front wall at x
        if x < foyer[0]:
            return o['front_bed'] - wall
        return o['front_wall'] - wall if x < foyer[1] else o['garage_front'] - wall

    def house(step):                                # the grid inside the house's outer walls
        x = 0.35
        while x < ex - 0.3:
            z = 0.35
            while z < front(x) - 0.1:
                yield x, z
                z += step
            x += step
    porch = next((r for n, _y, r in RS.V19_FLOORS if n == 'porch slab'), None)

    def recess(step):                               # the porch slab, 0.1 ft inside its edges
        x = porch[0] + 0.1
        while porch and x < porch[1] - 0.1:
            z = porch[2] + 0.1
            while z < porch[3] - 0.1:
                yield x, z
                z += step
            x += step
    # Bedroom 3's bay: the inside faces of its two canted walls, each from the mouth's corner (the room's street
    # corner) to the front's corner
    (wa, wb), (ea, eb) = (RS.V19_WALLS[k]['inside'] for k in ('bay_cant_west', 'bay_cant_east'))
    off = 0.1 * ((wb[0] - wa[0]) ** 2 + (wb[1] - wa[1]) ** 2) ** 0.5 / (wb[1] - wa[1])    # 0.1 ft off a cant, along x

    def bay(step):                                  # inside the bay's outline, 0.1 ft off the mouth line, the cants
        z = wa[1] + 0.1                             # and the front wall
        while z < wb[1] - 0.1:
            f = (z - wa[1]) / (wb[1] - wa[1])
            x, x1 = wa[0] + f * (wb[0] - wa[0]) + off, ea[0] + f * (eb[0] - ea[0]) - off
            while x < x1:
                yield x, z
                x += step
            z += step
    out = [f'scan: x 0.35 .. {ex - 0.3:.2f}, z 0.35 .. 0.1 inside the front walls (wing {front(1.0) - 0.1:.3f}, '
           f'foyer {front(foyer[0] + 1.0) - 0.1:.3f}, garage {front(30.0) - 0.1:.3f}); floors also on the porch slab '
           f'x {porch[0]:.3f} .. {porch[1]:.3f}, z {porch[2]:.3f} .. {porch[3]:.3f}; ceilings also in Bedroom 3\'s bay '
           f'(z {wa[1] + 0.1:.3f} .. {wb[1] - 0.1:.3f} between its canted walls; its floor is not scanned)']
    n_head = len(out)

    def scan(y0, d, bad, points, tree=bvh, own=owner):
        """Cast a ray from y0 at every point; bad(name, in_openings, y, x, z) gives a tag for a ray that must
        not end so (and optionally a note), or None."""
        found = collections.defaultdict(list)
        for x, z in points:
            loc, _, i, _ = tree.ray_cast(Vector((x * FT, -z * FT, y0 * FT)), Vector((0, 0, d)), 10 * FT)
            name, opening = own[i] if loc is not None else ('nothing', False)
            y = loc.z / FT if loc is not None else None
            verdict = bad(name, opening, y, x, z)
            if verdict:
                tag, note = verdict if isinstance(verdict, tuple) else (verdict, '')
                found[(tag, name, note)].append((x, z, y))
        for (tag, name, note), v in sorted(found.items(), key=lambda kv: (kv[0][0], -len(kv[1]))):
            xs = [p[0] for p in v]
            zs = [p[1] for p in v]
            ys = [p[2] for p in v if p[2] is not None]
            y = '-' if not ys else f'{min(ys):.2f}' if max(ys) - min(ys) < 0.005 else f'{min(ys):.2f}-{max(ys):.2f}'
            out.append(f'{tag:7s} {name[:48]:48s} {len(v):5d} rays  x {min(xs):6.2f}-{max(xs):6.2f}  '
                       f'z {min(zs):6.2f}-{max(zs):6.2f}  y {y}{note}')

    def bad_ceiling(name, opening, y, x, z):
        if y is None:
            return 'ceiling'
        want, words = ceiling_y(x, z)
        if opening:                                 # a part of `openings`: by its name, or flush with a ceiling
            return None if CEILING.search(name) or abs(y - 8.0) < 0.05 or abs(y - want) < 0.05 else 'ceiling'
        if CEILING.search(name) and not re.search(r'skylight|lining', name, re.I):
            if abs(y - want) <= TOL_CEIL or abs(y - 8.0) < 0.05 and not re.search(r'ceiling|vault', name, re.I):
                return None                         # a slab at its height (or a wall named infill: its top at 8 ft)
            return 'height', f'  want {words}'
        if CEILING.search(name) or abs(y - 8.0) < 0.05 or abs(y - want) < 0.05:
            return None                             # a well's lining; a wall's top; a drop face's underside
        return 'ceiling'

    def bad_bay_ceiling(name, opening, y, x, z):    # the bay: only its tabled height counts. A surface at 8 ft there
        if y is None:                               # is the bay's stucco top, seen through a missing ceiling slab
            return 'ceiling'
        want, words = ceiling_y(x, z)
        return None if abs(y - want) <= TOL_CEIL else ('height', f'  want {words}')

    def bad_floor(name, opening, y, x, z):
        want = floor_y(x, z)
        if y is None or y < want - TOL_FLOOR:
            return 'floor'
        if y > want + TOL_HIGH and FLOOR.search(name) and not re.search(r'foundation', name, re.I):
            return 'level', f'  want {want:.3f}'
        return None

    def bad_seam(name, opening, y, x, z):
        return 'seam' if y is not None and re.search(r'foundation', name, re.I) and y > floor_y(x, z) - 0.5 else None

    def bad_porch(name, opening, y, x, z):         # outdoors: the first surface from above is the slab, at its level
        want = floor_y(x, z)
        if y is None or y < want - TOL_FLOOR:
            return 'floor', f'  want {want:.3f} (porch slab)'
        return ('level', f'  want {want:.3f} (porch slab)') if y > want + TOL_FLOOR else None

    scan(7.0, 1, bad_ceiling, house(0.2))
    scan(7.0, 1, bad_bay_ceiling, bay(0.1))            # the bay's header and flat ceiling (V19_CEILINGS: 7.600); the
    #                                                 bay is 1'-6" deep, so its grid is the finer one
    scan(1.0, -1, bad_floor, house(0.2))
    scan(1.0, -1, bad_seam, house(0.07))
    if porch:
        scan(1.0, -1, bad_porch, recess(0.2), *shell_bvh(PORCH_KEEP))
    out.extend(baseboards())
    if len(out) == n_head:
        out.append('no holes')
    print('\n'.join(out), flush=True)


def baseboards():
    """Baseboard runs (shell objects named skirting / baseboard) with stretches that have no wall behind them."""
    skirt = re.compile(r'skirting|baseboard', re.I)
    dg = bpy.context.evaluated_depsgraph_get()
    verts, polys = [], []
    runs = []
    for ob in bpy.data.objects:
        cols = {c.name for c in ob.users_collection}
        if ob.type != 'MESH' or ob.hide_render or not cols & {'shell', 'exterior_shell'}:
            continue
        if skirt.search(ob.name):
            runs.append(ob)
            continue
        if re.search(r'glass|glazing', ob.name, re.I):
            continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        mw, base = ob.matrix_world, len(verts)
        verts += [mw @ v.co for v in me.vertices]
        polys += [[base + i for i in p.vertices] for p in me.polygons]
        ev.to_mesh_clear()
    bvh = BVHTree.FromPolygons(verts, polys)
    out = []
    for ob in runs:
        w = [ob.matrix_world @ v.co for v in ob.data.vertices]
        xs = [p.x / FT for p in w]
        zs = [-p.y / FT for p in w]
        x0, x1, z0, z1 = min(xs), max(xs), min(zs), max(zs)
        if min(x1 - x0, z1 - z0) > 0.2:             # a board on a canted wall: not a run along x or z, not sampled
            continue
        along_x = x1 - x0 >= z1 - z0
        a0, a1 = (x0, x1) if along_x else (z0, z1)
        bad, t = [], a0 + 0.1
        while t < a1 - 0.1:
            x, z = (t, (z0 + z1) / 2) if along_x else ((x0 + x1) / 2, t)
            o = Vector((x * FT, -z * FT, 0.2 * FT))
            dirs = ((0, -1, 0), (0, 1, 0)) if along_x else ((1, 0, 0), (-1, 0, 0))
            if all(bvh.ray_cast(o, Vector(d), 0.25 * FT)[0] is None for d in dirs):
                bad.append(t)
            t += 0.1
        if len(bad) > 1:
            out.append(f'skirt   {ob.name[:48]:48s} {len(bad):5d} pts  {"x" if along_x else "z"} {min(bad):6.2f}-{max(bad):6.2f}'
                       f'  (run {a0:.2f}-{a1:.2f})')
    return out


main()
