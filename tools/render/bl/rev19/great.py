"""Nineteenth round, area GREAT: the living room, the dining area and the kitchen (one room, x 22.528 .. 39.195,
z 0.225 .. 31.058).

Built after the warp, in plan feet, on the shell as bl/revisions.apply() finds it when it calls the four functions
below (order and rules: bl/rev19/__init__.py). Numbers: bl/revision_spec.py, V19_ROOM_TABLE, V19_WALLS, V19_DOORS,
V19_WINDOWS. Helpers: bl/rev19/kit.py. The items are those of the specification `spec_great.md` (V19-GREAT-nn);
the kitchen, the dining set, the living room's furniture, the lights and the dressing of W08 (casing, cafe
curtains, sconces, tile, worktop into the reveal) are the zones' work (bl/zones/kitchen_dining*.py, living*.py).

walls(ctx)
    V19-GREAT-04  the wall stub at the refrigerator: a new 5 in wall, x 21.218 .. 21.635, z 28.362 .. 31.058,
                  y 0 .. 8.000. (The foyer's east wall above it, 8.000 .. 10.120, is the foyer file's.)
    V19-GREAT-08  the chimney breast: a plain painted box on the east wall's room face, x 38.862 .. 39.195,
                  z 11.642 .. 16.642, floor to ceiling.
    V19-GREAT-05  the rear wall open for D14's frame: x 23.695 .. 26.695, y 0 .. 6.833.
    V19-GREAT-06  the rear wall open for W03 and W04: x 26.945 .. 31.945 and x 32.528 .. 37.528, y 0 .. 6.667.
                  The rear wall east of x 22.348 is seven pieces: 1797, 1798, 1807, 1809, 1815, 1817, 1823.
    V19-GREAT-07  the east wall open for the one high slider W05 (in place of W05 and W06): z 0.368 .. 6.368,
                  y 4.667 .. 6.667; where the shell had two windows (z 0.481 .. 3.349 and 4.096 .. 6.965,
                  y 2.5 .. 7.0) there is wall under and over it.
    V19-GREAT-09  the east wall open for W07: z 17.314 .. 20.314, y 0 .. 7.000.
    V19-GREAT-10  the east wall open for W08: z 23.725 .. 28.725, sill 3.000, jambs to 6.000, an arched head with
                  its crown at 7.000 (radius 3.625 about z 26.225, y 3.375). The flat three-sash window that
                  bl/shell.py: _kitchen_window builds there (objects `W08 ...`) is taken out. The wall over the
                  arch is the piece `Kitchen east wall over the arch of W08`; under the window the wall ends
                  0.010 below the sill on the room side of the frame (the marble worktop's seat, W08_SEAT).

ceilings(ctx)
    No item: the room's flat 8 ft ceiling stays. The dining skylight's hole through it (V19-GREAT-12; well
    x 29.111 .. 32.611, z 16.392 .. 19.892, revision_spec.V19_SKYLIGHTS['W21']) is cut with the roof by
    bl/revisions.outside_v19. The living room's landing (V19-GREAT-13: x 23.299 .. 27.799, z -3.225 .. -0.225,
    top -0.583) is built by the outside team's site code.

units(ctx)
    V19-GREAT-05  D14: a blank white flush leaf with a lever in its frame, hinge west, open 90 degrees
                  (objects `Living rear door ...`). Its foot (Part 0 section 0.8, ruling C; the kit's `sill`): the
                  oak threshold under the closed leaf, z 0.100 .. 0.225, and the aluminium `Living rear door
                  outside sill` from there to 0.03 ft past the wall's outer face (z -0.255).
    V19-GREAT-06  W03, W04: a fixed lite over a closed white slatted panel and a rail.
    V19-GREAT-07  W05: a horizontal slider of two sashes, shown closed; no stone sill.
    V19-GREAT-09  W07: one fixed lite, full height.
    V19-GREAT-10  W08: the kit's two-sash slider under a rail at 6'-0" (panes `W08 glass sash north / south`, at
                  the schedule's glass, where bl/revisions.white_windows finds them) and this file's arch: the
                  frame's arched head, the fixed arched lite `W08 glass arched lite` in a 2 in border, liners up
                  the jambs and round the arch. No sill liner on the room side: the worktop is the stool.
    V19-GREAT-11  grid bars: none are built here. white_windows builds W08's (2 x 3 in each sash) from
                  revision_spec.V19_WINDOWS and no others in this room.

baseboards(ctx)
    V19-GREAT-04  the stub: on its west face from z 28.362 to 31.058 (shell 4006 is cut back to start there),
                  round its north end, and on its east face to the refrigerator's doors (z 28.362 .. 28.891).
    V19-GREAT-08  the east wall's own two-piece board (3236 / 3237) cut where the breast stands, and the same
                  board along the breast's face and on both 4 in returns.
    V19-GREAT-05, -06, -09  the rear wall's run built again between D14's frame, W03 and W04 (four boards); the
                  east wall's board cut at W07, whose glass runs to the floor. Under W05 it runs on unbroken.
    V19-GREAT-09, -18  south of W07 the east wall's board ends at the kitchen's east run (z 21.058, the end panel's
                  north face); behind the run's cabinets the wall has no board.

How the walls are made. The rear wall and the east wall stay where they are; only their openings change. Each old
shell piece that survives in kind is stretched onto its new box (kit.reshape: it keeps its name, its scene index and
the material of every face), a piece with no place any more is taken out, and the one piece that is no box, the
wall over the kitchen window's arch, is a copy of a wall piece with a new mesh. After that kit.fill() is called on
every solid stretch and kit.hole() on every scheduled hole: both find nothing to do when the pieces stand right, and
repair the wall (and say so in the log) when they do not.
"""
import math
import traceback

import bmesh
import bpy
import numpy as np

from .. import revision_spec as RS
from ..common import ft2bl
from . import kit

P = kit.SKIRT_PROUD
STUB = RS.V19_WALLS['fridge_stub']['box']                # (x0, x1, y0, y1, z0, z1)
BREAST = RS.V19_WALLS['chimney_breast']['box']
CEIL = RS.V19_CEILING
FRIDGE_DOORS_Z = 28.891     # V19-GREAT-14: the refrigerator's door faces; the stub's east baseboard ends there
EAST_RUN_END_Z = 21.058     # V19-GREAT-18: the north face of the kitchen's east run (its end panel, in line with the
#                             island's north edge; kitchen_dining_kitchen.RUN_E0); the east wall's baseboard ends there
ARC_N = 64                 # segments of W08's arcs (the chords lie 0.0003 ft inside the true arc)
# The marble worktop is the kitchen window's stool (V19-GREAT-10): it runs into the reveal to the frame with its
# top at the sill's height. So that this top lies in no wall face, the wall under the window ends this far below
# the sill on the room side of the frame; under the frame and outside it the wall runs up to the sill.
W08_SEAT = 0.010
# The living room's own two-piece board on its east and west walls (shell 3236 / 3237, 3234 / 3235): the body and
# the reveal strip on top of it, 0.052 thick. The breast's boards are built in this section (V19-GREAT-08).
BOARD_Y, REVEAL_Y, BOARD_T = (0.035, 0.375), (0.374, 0.390), 0.052


# ------------------------------------------------------------------------------------------------ helpers
def _piece(idx):
    """The shell piece with the scene index `idx` (its name begins with it). It must be there."""
    obs = kit.find(rf'^{idx} ', 'shell')
    if len(obs) != 1:
        raise RuntimeError(f'shell piece {idx}: {len(obs)} objects of that index stand in the shell (one expected)')
    return obs[0]


def _box(ob):
    return [round(v, 3) for v in kit.bbox(ob)]


def _refit(W, table):
    """Put the old pieces of the wall line W on their new boxes. `table` = (scene index, (u0, u1, y0, y1) or None):
    the piece's new place along the wall and in height, or None for a piece that has no place any more."""
    out = {'reshaped': {}, 'taken out': []}
    for idx, new in table:
        ob = _piece(idx)
        if new is None:
            out['taken out'] += kit.take_out([ob])
            continue
        u0, u1, y0, y1 = new
        if W.axis == 'x':
            kit.reshape(ob, x0=u0, x1=u1, y0=y0, y1=y1)
        else:
            kit.reshape(ob, z0=u0, z1=u1, y0=y0, y1=y1)
        out['reshaped'][idx] = [u0, u1, y0, y1]
    return out


def _arc(c, r, u0, u1, n=ARC_N):
    """n + 1 points (u, y) on the upper arc of radius r about c = (u, y), from u0 to u1, in equal steps of angle."""
    a0, a1 = math.asin((u0 - c[0]) / r), math.asin((u1 - c[0]) / r)
    return [(c[0] + r * math.sin(a0 + (a1 - a0) * k / n), c[1] + r * math.cos(a0 + (a1 - a0) * k / n))
            for k in range(n + 1)]


def _half(c, r, y):
    """Half the width of the circle of radius r about c at the height y."""
    return math.sqrt(r * r - (y - c[1]) ** 2)


def _strip(lower, upper):
    """The quads between two rows of points of the same length (rows in the wall's plane, (u, y))."""
    return [[lower[k], lower[k + 1], upper[k + 1], upper[k]] for k in range(len(lower) - 1)]


def _solid(cells, W, n0, n1):
    """The solid that stands on `cells` between the depths n0 and n1 across the wall line W. `cells` are convex
    polygons in the wall's plane, [(u, y), ...], that share their corners. Returns (corners as Blender world
    points, faces as corner lists, a role per face): 'lo' / 'hi' for the two faces in the wall's planes n0 / n1,
    'under' for a face that looks down (an arch's soffit), 'top' for one that looks up, 'end' for an upright one."""
    idx, pts, rings = {}, [], []
    for cell in cells:
        ring = []
        for p in cell:
            k = (round(p[0], 6), round(p[1], 6))
            if k not in idx:
                idx[k] = len(pts)
                pts.append(p)
            if not ring or ring[-1] != idx[k]:
                ring.append(idx[k])
        if len(ring) > 1 and ring[0] == ring[-1]:
            ring.pop()
        if len(ring) < 3:
            continue
        area = sum(pts[a][0] * pts[b][1] - pts[b][0] * pts[a][1] for a, b in zip(ring, ring[1:] + ring[:1]))
        rings.append(ring if area > 0 else ring[::-1])           # counter-clockwise in (u, y)
    used = {}
    for ring in rings:
        for a, b in zip(ring, ring[1:] + ring[:1]):
            used[(min(a, b), max(a, b))] = used.get((min(a, b), max(a, b)), 0) + 1
    m = len(pts)
    faces, roles = [], []
    for ring in rings:
        faces += [list(ring), [i + m for i in ring]]
        roles += ['lo', 'hi']
    for ring in rings:
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if used[(min(a, b), max(a, b))] != 1:                # an edge two cells share lies inside the solid
                continue
            du, dy = pts[b][0] - pts[a][0], pts[b][1] - pts[a][1]
            up = -du / math.hypot(du, dy)                        # the outward normal's upward part
            faces.append([a, b, b + m, a + m])
            roles.append('under' if up < -0.5 else 'top' if up > 0.5 else 'end')
    verts = [ft2bl(W.xz(u, n)[0], y, W.xz(u, n)[1]) for n in (n0, n1) for u, y in pts]
    return verts, faces, roles


def _outward(me):
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    me.update()


def _round(me):
    """Smooth shading over an arc's facets, sharp at every real edge."""
    me.shade_smooth()
    try:
        me.set_sharp_from_angle(angle=math.radians(30))
    except Exception:
        pass


def _part(ctx, name, cells, W, n0, n1, mat):
    """A part of a window unit that is no box, in the `openings` collection: the solid on `cells` (see _solid)
    between n0 and n1 across the wall. One object with its origin at its centre (a pane becomes a light portal
    there). A part that reaches 7 ft carries the kit's " (ceiling band)" in its name, as the kit's own parts do
    (check_holes.py), and every part carries the kit's tag, so that kit.clear() leaves it standing."""
    verts, faces, _ = _solid(cells, W, min(n0, n1), max(n0, n1))
    lo = [min(v[k] for v in verts) for k in range(3)]
    hi = [max(v[k] for v in verts) for k in range(3)]
    org = type(verts[0])([(a + b) / 2.0 for a, b in zip(lo, hi)])
    top = max(y for cell in cells for _, y in cell)
    ob = ctx.mesh_object(name + (kit.BAND if top >= kit.BAND_Y - 1e-4 else ''), [v - org for v in verts], faces, mat,
                         'openings')
    ob.location = org
    _outward(ob.data)
    _round(ob.data)
    ob[kit.KIT_TAG] = True
    return ob


def _wall_on(ob, cells, W):
    """Give the wall piece `ob` (a copy of a shell wall piece, as kit.wall() makes it) the solid on `cells` through
    the wall's whole thickness. The object, its name, its scene index and its three material slots stay; the room
    face is paint, the outer face the wall's outside material, a soffit is painted as the shell paints a reveal."""
    verts, faces, roles = _solid(cells, W, W.lo, W.hi)
    mw = np.array(ob.matrix_world if ob.parent is not None else ob.matrix_basis)
    inv = np.linalg.inv(mw)
    local = [tuple(inv[:3, :3] @ np.array(v) + inv[:3, 3]) for v in verts]
    me = ob.data
    me.clear_geometry()
    me.from_pydata(local, [], faces)
    me.validate()
    _outward(me)
    rule = W.rule()
    slot = {'lo': rule['lo'], 'hi': rule['hi'], 'under': W.reveal, 'top': 0, 'end': 0}
    last = max(len(me.materials) - 1, 0)
    for p, role in zip(me.polygons, roles):
        p.material_index = min(slot[role], last)
    me.update()
    return ob


def _rear():
    return kit.wall_of('D14')            # Wall('x', -0.225, 0.225, outside='north')


def _east():
    return kit.wall_of('W05')            # Wall('z', 39.195, 39.645, outside='east')


def _w08():
    """The kitchen window's numbers: (u0, u1, sill, spring, crown, centre, radius, glass radius)."""
    w = RS.V19_WINDOWS['W08']
    a = w['arch']
    return w['range'][0], w['range'][1], w['y'][0], a['jamb_top'], a['crown'], a['centre'], a['radius'], a['glass_radius']


# --------------------------------------------------------------------------------------------------- walls
def walls(ctx):
    """The stub, the breast, and the rear and the east wall with their new openings (items in the module docstring)."""
    out = {}
    d14, w3, w4 = RS.V19_DOORS['D14'], RS.V19_WINDOWS['W03'], RS.V19_WINDOWS['W04']
    w5, w7 = RS.V19_WINDOWS['W05'], RS.V19_WINDOWS['W07']

    # ---- V19-GREAT-05, -06: the rear wall, this area's stretch (x 22.348 to the east corner)
    W = _rear()
    (a, b), dh = d14['cut'], d14['y'][1]
    (c0, c1), h3 = w3['range'], w3['y'][1]
    (e0, e1), h4 = w4['range'], w4['y'][1]
    x0, x1 = kit.bbox(_piece(1797))[0], kit.bbox(_piece(1823))[1]
    old = kit.take_out(kit.find(r'garden door', 'openings'))             # the old glazed leaf, open into the room
    old += kit.clear(W, x0 + 0.05, x1 - 0.12)                            # the old frames, panes and trims
    out['rear wall'] = _refit(W, (
        (1797, (x0, a, 0.0, CEIL)),                  # the pier west of the door
        (1798, (a, b, dh, CEIL)),                    # the wall over the door
        (1807, (b, c0, 0.0, CEIL)),                  # 3 in of wall between the door's frame and W03
        (1808, None),                                # the sill wall under the old west window: W03 runs to the floor
        (1809, (c0, c1, h3, CEIL)),                  # the wall over W03
        (1815, (c1, e0, 0.0, CEIL)),                 # 7 in of wall between W03 and W04
        (1816, None),
        (1817, (e0, e1, h4, CEIL)),                  # the wall over W04
        (1823, (e1, x1, 0.0, CEIL)),                 # the east pier
    ))
    out['rear wall']['old unit parts out'] = len(old)
    xe = RS.V19_ROOMS['great_room']['x'][1]              # the east wall's room face: the corner beyond it is that wall's
    out['rear wall']['filled'] = [o.name for p, q, y in ((x0, a, 0.0), (a, b, dh), (b, c0, 0.0), (c0, c1, h3),
                                                         (c1, e0, 0.0), (e0, e1, h4), (e1, xe, 0.0))
                                  for o in kit.fill(ctx, W, p, q, y, CEIL, 'the rear wall')]
    out['rear wall']['holes'] = {sid: {k: v for k, v in kit.hole(ctx, sid).items() if v} for sid in ('D14', 'W03', 'W04')}

    # ---- V19-GREAT-07, -09, -10: the east wall from the rear corner to the kitchen / garage wall
    W = _east()
    u0, u1, sill, spring, crown, c, R, _ = _w08()
    (f0, f1), (s5, h5) = w5['range'], w5['y']
    (g0, g1), h7 = w7['range'], w7['y'][1]
    z0, z1 = kit.bbox(_piece(1855))[4], kit.bbox(_piece(4204))[5]
    old = kit.take_out(kit.find(r'^W08 ', 'openings'))                   # the shell's flat three-sash kitchen window
    old += kit.clear(W, z0 + 0.3, z1 - 0.2)                              # the old frames and panes of W05, W06, W07
    out['east wall'] = _refit(W, (
        (1855, (z0, f0, 0.0, CEIL)),                 # the corner pier
        (1856, (f0, f1, 0.0, s5)),                   # the wall under the high slider W05
        (1857, (f0, f1, h5, CEIL)),                  # the wall over it
        (1864, None), (1865, None), (1866, None),    # the pier between the two old windows, the old W06's sill and head
        (1873, (f1, g0, 0.0, CEIL)),                 # solid wall behind the sofa and the breast
        (1874, None),                                # the sill wall under the old window: W07 runs to the floor
        (1875, (g0, g1, h7, CEIL)),                  # the wall over W07
        (4203, (g1, u0, 0.0, CEIL)),                 # solid wall between W07 and the kitchen window
        (4205, (u0, u1, 0.0, sill - W08_SEAT)),      # the wall under the kitchen window, to the marble's seat
        (4204, (u1, z1, 0.0, CEIL)),                 # the south pier
    ))
    out['east wall']['old unit parts out'] = len(old)
    out['east wall']['filled'] = [o.name for p, q, ya, yb in (
        (z0, f0, 0.0, CEIL), (f0, f1, 0.0, s5), (f0, f1, h5, CEIL), (f1, g0, 0.0, CEIL), (g0, g1, h7, CEIL),
        (g1, u0, 0.0, CEIL), (u0, u1, 0.0, sill - W08_SEAT), (u1, z1, 0.0, CEIL))
        for o in kit.fill(ctx, W, p, q, ya, yb, 'the east wall')]
    out['east wall']['holes'] = {sid: {k: v for k, v in kit.hole(ctx, sid).items() if v} for sid in ('W05', 'W07')}
    # W08: under the frame and outside it the wall runs up to the sill; the room side of the frame is the seat,
    # whose floor (the top of 4205) is painted like a wall face: it shows in the reveal until the worktop lies there
    below = _piece(4205)
    rot = np.array(below.matrix_world if below.parent is not None else below.matrix_basis)[:3, :3]
    for p in below.data.polygons:
        if (rot @ np.array(p.normal))[2] > 0.7:
            p.material_index = 0
    seat = kit.wall(ctx, 'Kitchen wall below arched window (under the frame of W08)', W, u0, u1, sill - W08_SEAT, sill,
                    like=_piece(4205), n=(W.c - kit.FRAME_D / 2.0, W.hi))
    # the wall over the arch, from the arc up to the ceiling: a copy of a wall piece on a new mesh
    soffit = _arc(c, R, u0, u1)
    over = kit.wall(ctx, 'Kitchen east wall over the arch of W08', W, u0, u1, spring, CEIL, like=_piece(4203))
    _wall_on(over, _strip(soffit, [(u, CEIL) for u, _ in soffit]), W)
    cut = kit.opening(ctx, W, u0, u1, sill, spring, 'W08')               # nothing stands in it; the kit knows the hole
    out['W08'] = {'hole': [u0, u1, sill, spring, crown], 'arc': {'centre': list(c), 'radius': R},
                  'under the frame': _box(seat), 'over the arch': _box(over),
                  'cut': {k: v for k, v in cut.items() if v}}

    # ---- V19-GREAT-08: the chimney breast, a lining on the east wall's room face
    bw = kit.Wall('z', BREAST[0], BREAST[1])
    out['breast'] = _box(kit.wall(ctx, 'Chimney breast', bw, BREAST[4], BREAST[5], BREAST[2], BREAST[3],
                                  like=_piece(1873)))

    # ---- V19-GREAT-04: the wall stub west of the refrigerator; it butts the corner piece foyer_corner builds
    sw = kit.Wall('z', STUB[0], STUB[1])
    out['stub'] = _box(kit.wall(ctx, 'Wall stub at the refrigerator', sw, STUB[4], STUB[5], STUB[2], STUB[3],
                                like=_piece(3312)))
    # The floor under the stub: the seam between two oak slabs (z about 28.5 .. 29.2) runs across under it.
    # bl/revisions.floor_gaps patches that seam on both sides, but its probes land on the stub and its baseboards,
    # and the foundation showed as a grey spot under the west baseboard's foot. One patch of the same oak, 1/32 in
    # below the finished floor like floor_gaps' own, under the stub and its boards (foyer_corner lays such a patch
    # at the stub's south end); floor_gaps builds its patches round a patch that lies already.
    slabs = [o for o in kit.find(r'^\d+ Oak floor substrate$', 'shell')
             if kit.bbox(o)[0] < STUB[0] and kit.bbox(o)[1] > STUB[1] and kit.bbox(o)[4] < STUB[4] + 1.0 and kit.bbox(o)[5] > STUB[4]]
    if slabs:
        fy = max(kit.bbox(o)[3] for o in slabs)
        # floor_gaps follows the seam on a 0.1 ft grid and lays its own patch 0.06 past the last bare probe, so
        # this patch's two edges across the seam stand 0.04 past a grid line: the three patches then butt
        px0 = math.floor((STUB[0] - 0.12) * 10.0) / 10.0 + 0.04
        px1 = math.ceil((STUB[1] + 0.12) * 10.0) / 10.0 - 0.04
        pb = (px0, px1, fy - 0.1, fy - 0.0026, STUB[4] - 0.12, STUB[4] + 1.0)
        patch = ctx.box('Floor seam patch under the wall stub', *pb, None, 'shell')
        if slabs[0].data.materials:
            patch.data.materials.append(slabs[0].data.materials[0])
        out['floor patch under the stub'] = [round(v, 3) for v in pb]
    return out


# ------------------------------------------------------------------------------------------------ ceilings
def ceilings(ctx):
    """Nothing is built or cut here: the room's flat 8 ft ceiling is the shell's central panel and the slab of the
    frame's step kitchen_ceiling; the dining skylight's well (V19-GREAT-12) is cut by bl/revisions.outside_v19 with
    the roof. The step says where the well goes and checks that both slabs lie at 8 ft over the room."""
    sky = RS.V19_SKYLIGHTS['W21']
    room = RS.V19_ROOMS['great_room']
    slabs = {}
    for ob in kit.find(r'ceiling', 'shell'):
        b = kit.bbox(ob)
        if min(b[1], room['x'][1]) - max(b[0], room['x'][0]) < 0.5 or min(b[5], room['z'][1]) - max(b[4], room['z'][0]) < 0.5:
            continue                                     # it does not lie over this room
        if abs(b[2] - CEIL) > 0.005:
            raise RuntimeError(f'{ob.name!r}: its underside is at {b[2]:.3f}, not at {CEIL}')
        slabs[ob.name] = _box(ob)
    if not slabs:
        raise RuntimeError('no ceiling slab of the shell lies over the great room')
    return {'built': 'nothing: the flat 8 ft ceiling stays', 'slabs': slabs,
            'W21 well (cut by outside_v19)': list(sky['well']), 'W21 frame': list(sky['frame'])}


# --------------------------------------------------------------------------------------------------- units
def _kitchen_window(ctx):
    """W08 (V19-GREAT-10): the kit's two-sash slider under the rail at 6'-0", and over it this file's arch: the
    frame's arched head, the fixed arched lite in its 2 in border, and painted liners up both jambs and round the
    arch on each side of the frame. The room side has no sill liner: the marble worktop is the stool."""
    w = RS.V19_WINDOWS['W08']
    W = _east()
    u0, u1, sill, spring, crown, c, R, rg = _w08()
    head = spring + kit.FRAME / 2.0                      # the rail's top: the kit's frame head IS the rail
    panes = kit.slider(ctx, 'W08', W, (u0, u1), sill, head, outer='north', panes=tuple(g[0] for g in w['glass']),
                       stool=False)
    # the kit lines a rectangular hole on four sides. Here the head is the arch and the room side's sill is the
    # worktop: of its eight liners only the outside sill liner stays, the rest is built below
    for ob in kit.built('W08 window liner '):
        if not ob.name.startswith('W08 window liner sill outside'):
            bpy.data.objects.remove(ob, do_unlink=True)
    s = 1.0 if W.room == 'hi' else -1.0                  # depths q are given from the wall's centre line, + to the room

    def n(q):
        return W.c + s * q
    d = kit.FRAME_D / 2.0
    # the frame's arched head, 1 in, from the rail's top round the arch
    r = R - kit.FRAME
    inner = _arc(c, r, c[0] - _half(c, r, head), c[0] + _half(c, r, head))
    _part(ctx, 'W08 window frame arch', _strip(inner, _arc(c, R, c[0] - _half(c, R, head), c[0] + _half(c, R, head))),
          W, n(-d), n(d), 'black_aluminum')
    # the arched lite, as A3.0 draws it: a 2 in border round the arc inside the frame (the dash-dot arc is the
    # glass's edge) and the glass standing on the rail, with no border along its foot; on the wall's centre line
    yg = head
    edge = _arc(c, rg, c[0] - _half(c, rg, yg), c[0] + _half(c, rg, yg))
    _part(ctx, 'W08 window sash arched lite border', _strip(edge, inner), W, n(-kit.SASH_T / 2.0), n(kit.SASH_T / 2.0),
          'black_aluminum')
    rl, yl = rg + kit.LET, yg - kit.LET                  # the pane is let into border and rail like the kit's panes
    g = _part(ctx, kit.pane_name('W08', w['arched_glass']), [_arc(c, rl, c[0] - _half(c, rl, yl), c[0] + _half(c, rl, yl))],
              W, n(-kit.GLASS_T / 2.0), n(kit.GLASS_T / 2.0), 'glass_clear')
    g.visible_shadow = True
    # liners: up each jamb and round the arch in one piece, 0.004 thinner than the frame
    t = kit.FRAME - 0.004
    for where, q0, q1, foot in (('room side', d, W.t / 2.0, sill), ('outside', -W.t / 2.0, -d, sill + t)):
        outer = [(u0, foot)] + _arc(c, R, u0, u1) + [(u1, foot)]
        lining = [(u0 + t, foot)] + _arc(c, R - t, u0 + t, u1 - t) + [(u1 - t, foot)]
        _part(ctx, f'W08 window liner arch {where}', _strip(lining, outer), W, n(q0), n(q1), 'paint_trim')
    return {'sashes': panes, 'rail': [round(head - kit.FRAME, 3), round(head, 3)],
            'arched glass': {'radius': rg, 'crown': round(c[1] + rg, 3), 'foot': round(yg, 3),
                             'z': [round(c[0] - _half(c, rg, yg), 3), round(c[0] + _half(c, rg, yg), 3)]}}


def units(ctx):
    """The rear door and the five window units (items in the module docstring). A unit that fails does not stop
    the others; the step then raises with every failure in its message."""
    out, failed = {}, []
    for sid, build in (
            ('D14', lambda: {k: v for k, v in kit.door(ctx, 'D14', name='Living rear', sill=True).items()
                             if k != 'leaf dict'}),
            ('W03', lambda: kit.window(ctx, 'W03')),
            ('W04', lambda: kit.window(ctx, 'W04')),
            # W05: no stone sill. A3.0 draws none, the item lists none, and the windows that stood here had none
            ('W05', lambda: kit.window(ctx, 'W05', stool=False)),
            ('W07', lambda: kit.window(ctx, 'W07')),
            ('W08', lambda: _kitchen_window(ctx))):
        try:
            out[sid] = build()
        except Exception as e:
            traceback.print_exc()
            failed.append(f'{sid}: {e!r}')
    if failed:
        raise RuntimeError('; '.join(failed) + f' (built: {sorted(out)})')
    return out


# ---------------------------------------------------------------------------------------------- baseboards
def baseboards(ctx):
    """The rear wall's run between the new openings, the east wall's own board cut at the breast and at W07, the
    breast's board on its three faces, and the stub's on its two faces and round its north end."""
    out = {}
    # ---- the rear wall (the house's section). The old boards go whole, with their tails inside the crossing walls;
    # the new run butts on the west wall's own board and runs into the east corner
    W = _rear()
    lo, hi = kit.bbox(_piece(1797))[0], kit.bbox(_piece(1823))[1]
    out['rear wall, old'] = kit.strip_baseboard(W, 'south', lo + 0.012, hi)
    west = max([kit.bbox(o)[1] for o in kit.find(r'^3234 ', 'shell')] or [RS.V19_ROOMS['great_room']['x'][0]])
    east = RS.V19_ROOMS['great_room']['x'][1] - 0.006
    out['rear wall'] = {o.name: _box(o)[:2] for o in kit.baseboard(ctx, 'Living rear wall', W, 'south', west, east, stop=0.0)}

    # ---- the east wall: its own two-piece board stays and is cut where the breast stands and where W07's glass
    # runs to the floor; under the high slider it runs on unbroken. South of W07 it ends at the kitchen's east run
    # (V19-GREAT-09, -18): the run's end panel, cabinets and plinth stand against the wall from there to the corner
    W = _east()
    w7 = RS.V19_WINDOWS['W07']['range']
    out['east wall, cut'] = [kit.strip_baseboard(W, 'west', BREAST[4], BREAST[5]),
                             kit.strip_baseboard(W, 'west', w7[0], w7[1]),
                             kit.strip_baseboard(W, 'west', EAST_RUN_END_Z, kit.bbox(_piece(4204))[5])]
    # ---- the breast: the same two-piece board along its face and on both returns. The face board covers both
    # corners; each return runs from it back to the face of the wall's own board
    body, strip = _piece(3236), _piece(3237)
    fx, wx = BREAST[0], kit.bbox(body)[0]                # the breast's face; the face of the wall's own board
    made = []
    for like, y, what in ((body, BOARD_Y, ''), (strip, REVEAL_Y, ', top reveal')):
        made.append(kit.board(ctx, f'Chimney breast face{what}', fx - BOARD_T, fx + kit.SKIRT_SUNK,
                              BREAST[4] - BOARD_T, BREAST[5] + BOARD_T, y=y, like=like))
        made.append(kit.board(ctx, f'Chimney breast north return{what}', fx + kit.SKIRT_SUNK, wx,
                              BREAST[4] - BOARD_T, BREAST[4] + kit.SKIRT_SUNK, y=y, like=like))
        made.append(kit.board(ctx, f'Chimney breast south return{what}', fx + kit.SKIRT_SUNK, wx,
                              BREAST[5] - kit.SKIRT_SUNK, BREAST[5] + BOARD_T, y=y, like=like))
    out['breast'] = {o.name: _box(o) for o in made}

    # ---- the stub (the house's section): its west face, joined to the foyer wall's board 4006, which is cut back
    # to the stub's south end; round its north end; its east face as far as the refrigerator's doors. The
    # kitchen / garage wall's board is cut back to the stub's east face (it ran on through the stub's foot)
    sw = kit.Wall('z', STUB[0], STUB[1])
    out['stub, old'] = [kit.strip_baseboard(sw, 'west', STUB[4] - 0.2, STUB[5]),
                        kit.strip_baseboard(kit.Wall('x', STUB[5], STUB[5] + 0.36), 'north', STUB[0] - 1.5, STUB[1])]
    made = kit.baseboard(ctx, 'Wall stub at the refrigerator, west face', sw, 'west', STUB[4] - P, STUB[5], gaps=None)
    made += kit.baseboard(ctx, 'Wall stub at the refrigerator, east face', sw, 'east', STUB[4] - P, FRIDGE_DOORS_Z, gaps=None)
    made.append(kit.board(ctx, 'Wall stub at the refrigerator, north end', STUB[0] + kit.SKIRT_SUNK, STUB[1] - kit.SKIRT_SUNK,
                          STUB[4] - P, STUB[4] + kit.SKIRT_SUNK, block=True))
    out['stub'] = {o.name: _box(o) for o in made}
    return out
