"""Nineteenth round, area SOUTH, the wing west of its east wall: Bedroom 4 (the office), the Bedroom 3 bathroom,
both closets, Bedroom 3 with its bay. Walls, holes, ceilings, doors, window units and baseboards.

Built after the warp, in plan feet, on the shell as bl/revisions.apply() finds it when it calls the four functions
below (order and rules: bl/rev19/__init__.py). Numbers: bl/revision_spec.py (V19_ROOMS, V19_WALLS, V19_DOORS,
V19_WINDOWS, V19_CEILINGS, V19_BED3_SHOWER_NICHE). Helpers: bl/rev19/kit.py. The items are those of the
specification `spec_south.md` (V19-SOUTH-nn). The fit-out of these rooms (furniture, fixtures, tile, lights, the
window seat, shades) is the zones' work: bl/zones/bedrooms*.py, baths.py, baths_suite3.py.

relayout.py's maps have put the wing's cross walls on their lines (partitions z 36.222 .. 36.639 and 41.639 ..
42.055, the closets' divider 38.930 .. 39.347, the street wall 52.055 .. 52.505), and with them the floors, the
foundation and the bath's stone floor. This file gives those walls the new plan's openings and builds what the maps
cannot: the west wall's windows, the bay, the vault's new pitch.

A wall piece that survives in kind is reshaped and keeps its name and scene index; nothing is copied where an old
piece can take the place. Where two walls meet in a corner one piece ends on the other's face (no two faces lie
in one another). Each step builds its groups one by one (_each): a group that finds a piece missing does not stop
the others, and the step then reads FAILED with that group's message and the names of the groups it built.

walls(ctx)
    V19-SOUTH-01  floors and foundation: checked on their lines (the maps put them there), nothing moved.
                  Partition Bedroom 4 / band: shell 4045, 4046, 4047 reshaped to solid x 0.0 .. 9.627 and
                  14.293 .. 15.265 with the header over D16.
                  Partition band / Bedroom 3: shell 3354, 3359, 3355, 3366, 3356 reshaped to solid x 0.0 .. 5.808,
                  the header over D05, solid 8.142 .. 9.627, the header over D06, solid 14.293 .. 15.265; the four
                  pocket cavity faces 3357, 3358, 3364, 3365 and both pocket doors go.
                  Bath / closet partition 3353: between the two partitions' faces, z 36.639 .. 41.639.
                  Street wall: below 8 ft it is the bay's mouth, the room's whole width. The header 4139 over
                  the mouth, y 7.60 .. 8.00: x 0.225 .. 15.085 on the room's face, cut to the two cants' inside
                  faces (x 1.554 .. 13.756 on its street face). 4137 and 4138 close the wing's two street corners
                  in the side walls' lines: 4137 x -0.225 .. 0.225 from the west wall's end (z 52.055), 4138
                  x 15.085 .. 15.535 from 3352's end (z 52.280), each to the outer face of its cant.
                  Wing's east wall beside the recess, shell 3352: z 46.447 .. 52.280 (x 15.085 .. 15.535).
    V19-SOUTH-17  the shower niche's recess in the Bedroom 4 / bath partition, on its bath face: x 1.067 .. 2.383,
                  y 4.30 .. 5.25, 0.250 deep, 2 in of wall left to Bedroom 4.
    V19-SOUTH-10, -11, -14  the cuts of D16 (x 9.627 .. 14.293), D06 (x 9.627 .. 14.293) and D05 (x 5.808 .. 8.142).
    V19-SOUTH-05, -13, -18  the west wall from z 28.542 to the street wall: 1886, 1887, 1888, 1895 round W12's
                  hole z 30.222 .. 35.222, y 1.0 .. 7.0; 3371, 3372, 3373 round W11's hole z 37.639 .. 40.639,
                  y 2.0 .. 7.0; 3389 one solid piece from z 40.639 to the street wall's inside face (W10 closed;
                  3380, 3381, 3382 and the old window go).
    V19-SOUTH-19  the bay, the whole street end of the wing, 1'-6" deep: the concept's glazed bay goes; three
                  walls 0.45 thick on the drawn outline (front box z 53.555 .. 54.005, outer face x 4.581 ..
                  10.729; two cants at 18.7 degrees that start on the room's two street corners), mitred where
                  they meet; each cant ends on its side wall's room face (x 0.225, x 15.085). The foundation 4141
                  on the bay's outline; the deck 4140 on the same outline at the room floor's level (it lies under
                  the window seat).
    V19-SOUTH-20  the bay's three window holes, y 2.000 .. 7.000: the centre unit's x 5.155 .. 10.155 in the middle
                  of the front, a casement's 3.000 long in the middle of each cant.

ceilings(ctx)
    V19-SOUTH-22  Bedroom 3's vault: shell 4131, 4132 on the new planes (8.000 at the west and east walls, 5 in 12,
                  11.096 at the ridge on x 7.655, slab 0.12, z 41.847 .. 52.280); the gable infills 4133 and 5359
                  under them, their faces on the room's two faces z 42.055 and z 52.055.
    V19-SOUTH-21  the bay's flat ceiling: shell `4142 Bedroom 3 bay flat soffit` on the bay's outline, from the
                  header's street face, underside 7.600.
    V19-SOUTH-04  Bedroom 4's flat ceiling is bl/revisions.bedroom4_flat's: checked here (underside 8.000, south
                  edge on z 36.43), nothing built.

units(ctx)
    V19-SOUTH-05  W12, two casements over one fixed lite, with the house's stone sill.
    V19-SOUTH-13  W11, the house's one-sash casement, satin obscure glass; no stone sill on the room side (the
                  bath's tile return stands there), outside the sill's nose as under the west face's other windows.
    V19-SOUTH-20  W09, the bay's three units: the centre fixed, a casement on each cant, a stone sill under each.
    V19-SOUTH-10, -11  D16 and D06, two bypass panels each, inside the wall's thickness.
    V19-SOUTH-14  D05, hinge east, on the bath's tiled face, with a saddle and a leaf foot that clear the bath's
                  stone floor.
    V19-SOUTH-31  no grid bars are built here: bl/revisions.white_windows builds the bay centre's 3 x 3 on the
                  pane `W09 glass centre`, which stands at the schedule's glass.

baseboards(ctx)
    V19-SOUTH-01  Bedroom 4: the west wall and the partition; both closets: the partitions' and the divider's
                  faces and their west side (shell 4021 in the Bedroom 4 closet, a new run in the Bedroom 3
                  closet); on the Bedroom 3 closet's back wall the board runs only in the two open bays between
                  the built-in units; Bedroom 3: the partition, the west wall in one board; shell 4018 on the
                  wing's east wall z 46.447 .. 52.055; the skirting 4019 on the recess face goes. The bath's faces
                  are tiled and get none.
    V19-SOUTH-21  Bedroom 3's board on its street side: across the bay's mouth from side wall to side wall (the
                  front of the window seat; the seat is the zone's).

Built in bl/rev19/foyer.py, not here (the other wall items of spec_south.md): V19-SOUTH-02 the entry wall,
-28 / -29 D01 with the sidelite W24 and the transom W17, -08 / -09 the laundry closet's walls and D17, -06 / -23
D04 and D03 in the wing's east wall x 15.085 .. 15.445 (both faces of that wall and their baseboards), -30 the
foyer / garage wall with D02, -26 the foyer's ceiling at 10 ft and its raised walls.
"""
import re

import numpy as np

from . import kit
from .. import revision_spec as RS
from ..common import FT

P = kit.SKIRT_PROUD
SLAB_T = 0.12                                            # every ceiling slab of the shell, upright


def _line(key, outside=None, out_mat=1):
    """The wall line of a row of revision_spec.V19_WALLS that has a `box`."""
    b = RS.V19_WALLS[key]['box']
    if b[1] - b[0] > b[5] - b[4]:
        return kit.Wall('x', b[4], b[5], outside=outside, out_mat=out_mat)
    return kit.Wall('z', b[0], b[1], outside=outside, out_mat=out_mat)


WW = kit.Wall('z', *RS.V19_WINDOWS['W12']['wall'], outside='west')       # the wing's west wall, x -0.225 .. 0.225
W4 = _line('partition_b4')                               # Bedroom 4 / bath and closet band, z 36.222 .. 36.639
W5 = _line('closet_divider')                             # between the two closets, z 38.930 .. 39.347
W3 = _line('partition_b3')                               # band / Bedroom 3, z 41.639 .. 42.055
WP = _line('bath_closet_partition')                      # bath / the two closets, x 8.475 .. 8.835
WS = _line('wing_street', outside='south')               # the wing's street wall, z 52.055 .. 52.505 (the bay's mouth)
WF = _line('bay_front', outside='south')                 # the bay's front wall, z 53.555 .. 54.005


def _one(pat, coll='shell'):
    obs = kit.find(pat, coll)
    if len(obs) != 1:
        raise RuntimeError(f'{pat!r}: {len(obs)} objects in {coll}, one expected')
    return obs[0]


def _box(ob):
    return [round(v, 3) for v in kit.bbox(ob)]


def _each(groups):
    """Run the groups of one step, [(name, function), ...], each on its own: a group that finds a piece missing
    does not stop the others. When any group raised, the step raises after the last one, with every message and
    the names of the groups that were built (it then reads FAILED on the build's `revisions:` line)."""
    out, bad = {}, []
    for name, f in groups:
        try:
            out[name] = f()
        except Exception as e:                           # reported below; the next group is built all the same
            bad.append(f'{name}: {e}')
    if bad:
        raise RuntimeError('; '.join(bad) + f' (built: {sorted(out) or "nothing"})')
    return out


def _on(ob, W, what):
    """Raise unless the piece `ob` stands on the wall line W (its two faces are the line's, 0.01)."""
    b = kit.bbox(ob)
    lo, hi = (b[4], b[5]) if W.axis == 'x' else (b[0], b[1])
    if abs(lo - W.lo) > 0.01 or abs(hi - W.hi) > 0.01:
        raise RuntimeError(f'{ob.name!r} is not on {what}: its faces are {lo:.3f} / {hi:.3f}, the line\'s '
                           f'{W.lo:.3f} / {W.hi:.3f}')
    return ob


def _xyz(ob):
    """The corners of a mesh in plan feet: x, y, z arrays (in the order of its vertices)."""
    mw = np.array(ob.matrix_world)
    co = np.empty(len(ob.data.vertices) * 3)
    ob.data.vertices.foreach_get('co', co)
    w = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
    return w[:, 0] / FT, w[:, 2] / FT, -w[:, 1] / FT


def _put(ob, x, y, z):
    """Write plan-feet corners back into a mesh (the inverse of _xyz)."""
    mw = np.array(ob.matrix_world)
    inv = np.linalg.inv(mw)
    w = np.stack([np.asarray(x) * FT, -np.asarray(z) * FT, np.asarray(y) * FT], axis=1)
    if ob.data.users > 1:
        ob.data = ob.data.copy()
    ob.data.vertices.foreach_set('co', (w @ inv[:3, :3].T + inv[:3, 3]).ravel())
    ob.data.update()


def _face_slot(ob, nx, nz, slot=None):
    """The material slot of the upright face of `ob` that looks along the plan direction (nx, nz); with `slot` it is
    set to that slot first."""
    rot = np.array(ob.matrix_world)[:3, :3]
    for p in ob.data.polygons:
        n = rot @ np.array(p.normal)
        if n[0] * nx - n[1] * nz > 0.9:
            if slot is not None:
                p.material_index = min(slot, max(len(ob.data.materials) - 1, 0))
            return p.material_index
    raise RuntimeError(f'{ob.name!r} has no face that looks along ({nx}, {nz})')


def _gable(ob, x0, x1, xr, y0, yr, z0, z1):
    """Put a gable infill (a six-corner piece: a triangle through a wall's thickness) under a vault: its base on y0
    from x0 to x1, its apex on (xr, yr), between the faces z0 and z1. Name, scene index and materials stay."""
    x, y, z = _xyz(ob)
    if len(x) != 6:
        raise RuntimeError(f'{ob.name!r} is no gable infill (it has {len(x)} corners, six expected)')
    apex = y > (y.min() + y.max()) / 2.0
    west = ~apex & (x < (x.min() + x.max()) / 2.0)
    far = z > (z.min() + z.max()) / 2.0
    if apex.sum() != 2 or west.sum() != 2 or far.sum() != 3:
        raise RuntimeError(f'{ob.name!r}: the corners are not those of a gable infill')
    _put(ob, np.where(apex, xr, np.where(west, x0, x1)), np.where(apex, yr, y0), np.where(far, z1, z0))
    return ob


def _on_cant(C, n, z):
    """The plan point of the canted wall line C, n across it from its inside face, that lies on the line z."""
    return C.xz((z - C.O[1] - C.N[1] * n) / C.U[1], n)


def _cant_at_x(C, n, x):
    """(u along the canted wall line C, plan z) of the point n across it from its inside face that lies on the
    line x."""
    u = (x - C.O[0] - C.N[0] * n) / C.U[0]
    return u, C.xz(u, n)[1]


def _bay_ring(z0, z1, n):
    """Four plan corners round the bay between the lines z0 and z1, `n` outside the cants' inside faces (0: the
    inside faces; half the wall: its centre lines)."""
    c = kit.bay_cants()
    return [_on_cant(c['west'], n, z0), _on_cant(c['west'], n, z1), _on_cant(c['east'], n, z1), _on_cant(c['east'], n, z0)]


# --------------------------------------------------------------------------------------------------- walls
def _floors():
    """V19-SOUTH-01: relayout.py's maps end the wing's floors and foundation on the street wall's centre line and
    put the bath's stone floor on the room. Nothing is moved here; a slab off its line raises."""
    zc = WS.c
    bath = RS.V19_ROOMS['bed3_bath']
    out = {}
    for pat, want in ((r'^0002 Foundation$', (None, None, None, zc)), (r'^1607 Oak floor substrate$', (None,) * 4),
                      (r'^3391 Bedroom 3 front extension substrate$', (None, None, None, zc)),
                      (r'^3490 Suite 3 warm stone floor$', bath['x'] + bath['z'])):
        ob = _one(pat)
        b = kit.bbox(ob)
        got = (b[0], b[1], b[4], b[5])
        off = [f'{g:.3f} (wanted {w:.3f})' for g, w in zip(got, want) if w is not None and abs(g - w) > 0.01]
        if off:
            raise RuntimeError(f'{ob.name!r} is not on the plan\'s lines: {", ".join(off)}')
        out[ob.name[:4]] = [round(v, 3) for v in got]
    return out


def _west_wall(ctx):
    """V19-SOUTH-05, -13, -18: the west wall from the old front wall to the street wall. The pieces round the two
    old windows take the new openings, the third window closes."""
    w12, w11 = RS.V19_WINDOWS['W12'], RS.V19_WINDOWS['W11']
    (a0, a1), (s12, h12) = w12['range'], w12['y']
    (b0, b1), (s11, h11) = w11['range'], w11['y']
    p = {k: _on(_one(rf'^{k} '), WW, 'the west wall') for k in (1886, 1887, 1888, 1895, 3371, 3372, 3373, 3380, 3381,
                                                                 3382, 3389)}
    gone = []
    for sill in (1887, 3372, 3381):                      # the three old units, each in its old hole
        b = kit.bbox(p[sill])
        gone += kit.clear(WW, b[4], b[5])
    top = kit.bbox(p[1886])[3]
    kit.reshape(p[1886], z1=a0)                          # pier north of W12
    kit.reshape(p[1887], z0=a0, z1=a1, y0=0.0, y1=s12)   # the wall under its sill
    kit.reshape(p[1888], z0=a0, z1=a1, y0=h12, y1=top)   # the wall over its head
    kit.reshape(p[1895], z0=a1)                          # pier between W12 and the partition
    kit.reshape(p[3371], z1=b0)                          # pier north of W11
    kit.reshape(p[3372], z0=b0, z1=b1, y0=0.0, y1=s11)
    kit.reshape(p[3373], z0=b0, z1=b1, y0=h11, y1=top)
    # W10 closes: one solid run from W11's south jamb to the street wall's inside face. The piece that stays is
    # 3389, the pier that already stood at the street corner; the three pieces named for the old window go
    kit.reshape(p[3389], z0=b1, z1=WS.lo)
    kit.take_out([p[3380], p[3381], p[3382]])
    kit.hole(ctx, 'W12')                                 # nothing is left to cut: it checks the two holes
    kit.hole(ctx, 'W11')
    return {'old window parts taken out': len(gone), 'W12 hole z, y': (a0, a1, s12, h12), 'W11 hole z, y': (b0, b1, s11, h11),
            'solid from W11 to the street wall': _box(p[3389])}


def _partition_b4(ctx):
    """V19-SOUTH-01, -10, -17: the partition between Bedroom 4 and the band: D16's cut, the shower niche's recess."""
    c0, c1 = RS.V19_DOORS['D16']['cut']
    west, east, head = (_on(_one(rf'^{k} '), W4, 'the Bedroom 4 / band partition') for k in (4045, 4046, 4047))
    hb = kit.bbox(head)
    gone = kit.clear(W4, hb[0], hb[1])                   # the concept's bypass doors and their track
    kit.reshape(west, x1=c0)
    kit.reshape(east, x0=c1)
    kit.reshape(head, x0=c0, x1=c1)
    kit.hole(ctx, 'D16')
    nc = RS.V19_BED3_SHOWER_NICHE
    (nx0, nx1), (ny0, ny1) = nc['x'], nc['y']
    cut = kit.opening(ctx, W4, nx0, nx1, ny0, ny1, 'the shower niche')
    back = kit.wall(ctx, 'Bedroom 4 service wall (back of the shower niche)', W4, nx0, nx1, ny0, ny1,
                    like=west, n=(W4.lo, W4.hi - nc['depth']))
    return {'old doors taken out': gone, 'D16 cut': (c0, c1), 'niche pieces': [cut['cut'][0]] + cut['new'],
            'niche back': _box(back)}


def _partition_b3(ctx):
    """V19-SOUTH-01, -11, -14: the partition between the band and Bedroom 3: the pocket walls go, D05's and D06's
    cuts."""
    d5, d6 = RS.V19_DOORS['D05']['cut'], RS.V19_DOORS['D06']['cut']
    what = 'the band / Bedroom 3 partition'
    west, mid, east, h5, h6 = (_on(_one(rf'^{k} '), W3, what) for k in (3354, 3355, 3356, 3359, 3366))
    cavity = kit.find(r'^(3357|3358|3364|3365) ', 'shell')
    if len(cavity) != 4:
        raise RuntimeError(f'{what}: {len(cavity)} pocket cavity faces found, four expected')
    gone = kit.clear(W3, kit.bbox(h5)[0], kit.bbox(h6)[1])       # both pocket doors, their jambs and head casings
    gone += kit.take_out(cavity)
    kit.reshape(west, x1=d5[0])
    kit.reshape(h5, x0=d5[0], x1=d5[1])
    kit.reshape(mid, x0=d5[1], x1=d6[0])
    kit.reshape(h6, x0=d6[0], x1=d6[1])
    kit.reshape(east, x0=d6[1])
    kit.hole(ctx, 'D05')
    kit.hole(ctx, 'D06')
    # the bath / closet partition stands between the two partitions' faces
    band = RS.V19_ROOMS['bed3_bath']['z']
    side = kit.reshape(_one(r'^3353 '), z0=band[0], z1=band[1])
    return {'taken out': gone, 'D05 cut': d5, 'D06 cut': d6, '3353': _box(side)}


def _street_wall(ctx):
    """V19-SOUTH-01: the wing's street end below the gable, and the wing's east wall beside the entry recess.
    The bay is the room's whole street side, so no wall stands on the street wall's line below the header: the
    header 4139 runs over the bay's mouth from the room's west face to its east face and is cut to the two cants'
    inside faces. The street wall's two pieces close the wing's two street corners, each in its side wall's line
    between that wall's end and the outer face of the bay's cant (the cants' own pieces end on the side walls' room
    faces, _bay): 4137 in front of the west wall, which ends on the room's street face (_west_wall); 4138 in front
    of the recess wall 3352, which keeps its length to the street wall's centre line. Their street ends lie in the
    cants' outer faces, behind the bay's stucco (bl/roof.bay)."""
    m0, m1 = RS.V19_ROOMS['bay']['x']                    # the mouth = the room's west and east faces
    rb = RS.V19_WALLS['wing_recess']['box']              # x 15.085 .. 15.535, z 46.447 .. 52.280
    west, east, head = (_on(_one(rf'^{k} '), WS, 'the wing\'s street wall') for k in (4137, 4138, 4139))
    rec = _one(r'^3352 ')
    b = kit.bbox(rec)
    if abs(b[0] - rb[0]) > 0.01 or abs(b[1] - rb[1]) > 0.01 or abs(b[5] - rb[5]) > 0.01:
        raise RuntimeError(f'{rec.name!r} is not where the plan has it: {_box(rec)}, wanted x {rb[0]} .. {rb[1]}, to z {rb[5]}')
    cw, ce = (kit.bay_cants()[k] for k in ('west', 'east'))
    if abs(cw.O[0] - m0) > 0.01 or abs(ce.O[0] - m1) > 0.01 or abs(cw.O[1] - WS.lo) > 0.01 or abs(ce.O[1] - WS.lo) > 0.01:
        raise RuntimeError(f'the bay\'s cants do not start on Bedroom 3\'s two street corners: {cw.O}, {ce.O}')
    # the header: on the room's face from wall to wall, on its street face between the cants' inside faces
    kit.reseat(head, WS, m0, m1, a=(m0, _on_cant(cw, 0.0, WS.hi)[0]), b=(m1, _on_cant(ce, 0.0, WS.hi)[0]))
    kit.reshape(rec, z0=rb[4])                           # its north end on the entry wall's centre line
    # the two corners. Each piece is read in its side wall's line (north-south): its street end runs from that
    # wall's outer face to its room face along the cant's outer face
    t = cw.t
    kit.reseat(west, WW, WS.lo, _cant_at_x(cw, t, WW.hi)[1], paint=True,
               b=(_cant_at_x(cw, t, WW.lo)[1], _cant_at_x(cw, t, WW.hi)[1]))
    WR = kit.Wall('z', rb[0], rb[1], outside='east', out_mat=_face_slot(rec, 1.0, 0.0))     # 3352's line; its east
    kit.reseat(east, WR, rb[5], _cant_at_x(ce, t, WR.lo)[1], paint=True,                    # face is the recess's
               b=(_cant_at_x(ce, t, WR.lo)[1], _cant_at_x(ce, t, WR.hi)[1]))
    return {'header': _box(head), 'header on its street face': [round(_on_cant(c, 0.0, WS.hi)[0], 3) for c in (cw, ce)],
            '4137 (west corner)': _box(west), '4138 (east corner)': _box(east), '3352': _box(rec)}


def _bay(ctx):
    """V19-SOUTH-19, -20: the concept's glazed bay goes; the bay as drawn: three solid walls with three window
    holes, on a foundation, with a deck under the window seat. The front wall and the two cants are mitred where
    they meet at the front's two corners. At the wing's two corners each cant ends on its side wall's room face
    (x 0.225, x 15.085): its inside face starts on the room's street corner, its outside face where the cant's
    outer line crosses that face; the corner outside it is the street wall's piece (_street_wall)."""
    keep = re.compile(r'^(4139|4140|4141|4142) ')        # the street wall's header; foundation, deck and soffit stay in kind
    old = [o for o in kit.find(r'^\d{4} Bedroom 3 bay ') if not keep.match(o.name)]
    old += kit.find(r'Bay stucco plinth', 'exterior_shell')
    gone = kit.take_out(old)                             # (the window seat `B3 seat ..` is the bedrooms zone's: untouched)
    like = _one(r'^4137 ')
    cants = kit.bay_cants()
    i0, i1 = (cants[k].xz(cants[k].length, 0.0)[0] for k in ('west', 'east'))    # the front wall's inside corners
    f = RS.V19_WALLS['bay_front']['box']
    kit.wall(ctx, 'Bedroom 3 bay front wall', WF, i0, i1, like=like, a=(i0, f[0]), b=(i1, f[1]))
    for k, C in cants.items():
        o = RS.V19_WALLS[f'bay_cant_{k}']['outside']
        kit.wall(ctx, f'Bedroom 3 bay {k} canted wall', C, 0.0, C.length, like=like,
                 a=(0.0, _cant_at_x(C, C.t, C.O[0])[0]), b=(C.length, C.un(*o[1])[0]))
    holes = kit.hole(ctx, 'W09')
    # foundation and deck from the street wall's centre line to the bay walls' centre lines. The deck lies under
    # the window seat; it is level with the room's floor, so that no bare foundation lies in the bay.
    ring = _bay_ring(WS.c, WF.c, WF.t / 2.0)
    found, deck = _one(r'^4141 '), _one(r'^4140 ')
    fb, rf = kit.bbox(found), kit.bbox(_one(r'^3391 '))
    kit.slab(ctx, None, ring, fb[2], fb[3] - fb[2], piece=found)
    kit.slab(ctx, None, ring, rf[2], rf[3] - rf[2], piece=deck)
    return {'taken out': len(gone), 'holes': {k: len(v['new']) for k, v in holes.items()},
            'foundation': _box(found), 'deck': _box(deck)}


def walls(ctx):
    """The wing's walls and holes (items in the module docstring). Six groups, each built on its own."""
    return _each((('floors', _floors), ('west wall', lambda: _west_wall(ctx)),
                  ('partition Bedroom 4 / band', lambda: _partition_b4(ctx)),
                  ('partition band / Bedroom 3', lambda: _partition_b3(ctx)),
                  ('street wall', lambda: _street_wall(ctx)), ('bay', lambda: _bay(ctx))))


# ------------------------------------------------------------------------------------------------ ceilings
def _vault(ctx):
    """V19-SOUTH-22: the vault. 8.000 at the two walls, 11.096 at the ridge on the room's middle (5 in 12), from the
    partition's centre line to the street wall's; the two gable infills under it."""
    (x0, x1, _, _), (ys, yr) = next((r[2], r[3]) for r in RS.V19_CEILINGS if r[0] == 'bedroom 3')
    xr = (x0 + x1) / 2.0
    z0, z1 = W3.c, WS.c
    west, east = _one(r'^4131 '), _one(r'^4132 ')
    kit.slab(ctx, None, [(x0, z0), (xr, z0), (xr, z1), (x0, z1)], (ys, yr, yr, ys), SLAB_T, piece=west)
    kit.slab(ctx, None, [(xr, z0), (x1, z0), (x1, z1), (xr, z1)], (yr, ys, ys, yr), SLAB_T, piece=east)
    north = _gable(_one(r'^4133 '), x0, x1, xr, ys, yr, z0, W3.hi)       # its face on Bedroom 3's north face
    south = _gable(_one(r'^5359 '), x0, x1, xr, ys, yr, WS.lo, z1)       # its face on the street wall's inside face
    return {'west': _box(west), 'east': _box(east), 'ridge': (round(xr, 3), yr), 'gable north': _box(north),
            'gable south': _box(south)}


def _bay_ceiling(ctx):
    """V19-SOUTH-21: the bay's flat ceiling, from the header's street face to the bay walls' centre lines (the
    header stands over the mouth on the room's side of it, at the same underside)."""
    yb = next(r[3][0] for r in RS.V19_CEILINGS if r[0] == 'bedroom 3 bay')
    return _box(kit.slab(ctx, None, _bay_ring(WS.hi, WF.c, WF.t / 2.0), yb, SLAB_T, piece=_one(r'^4142 ')))


def _flat_ceilings():
    """V19-SOUTH-04: Bedroom 4's flat ceiling (bl/revisions.bedroom4_flat) and the band's slab are checked on their
    lines; nothing is built."""
    flat, band = _one(r'^Bedroom 4 flat ceiling$'), _one(r'^4134 ')
    fb, bb = kit.bbox(flat), kit.bbox(band)
    if abs(fb[2] - RS.V19_CEILING) > 0.01 or abs(fb[5] - W4.c) > 0.01 or abs(bb[4] - W4.c) > 0.01 or abs(bb[5] - W3.c) > 0.01:
        raise RuntimeError(f'Bedroom 4\'s or the band\'s flat ceiling is not on its lines: {_box(flat)}, {_box(band)}')
    return _box(flat)


def ceilings(ctx):
    """Bedroom 3's vault and its gable infills, the bay's flat ceiling; Bedroom 4's flat ceiling is checked."""
    return _each((('vault', lambda: _vault(ctx)), ('bay ceiling', lambda: _bay_ceiling(ctx)),
                  ('Bedroom 4 flat ceiling', _flat_ceilings)))


# --------------------------------------------------------------------------------------------------- units
def _bath_door(ctx):
    """V19-SOUTH-14: D05 swings over the bath's stone floor: the saddle stands 0.0125 over the stone, the leaf's
    foot 0.005 over the saddle."""
    stone = kit.bbox(_one(r'^3490 '))[3]
    d5 = kit.door(ctx, 'D05', name='Bedroom 3 bath', saddle=round(stone + 0.0125, 3),
                  leaf_y=(round(stone + 0.0175, 3), RS.V19_DOOR_KIT['leaf_y'][1]))
    return {'leaf': d5['leaf'], 'stone floor top': round(stone, 4)}


def _bath_window(ctx):
    """V19-SOUTH-13: W11, the house's one-sash casement with satin glass. On the room side it gets no stone sill:
    the bath's tiled returns and quartz sill stand on its liners (bl/zones/baths_suite3.py). Outside, every other
    window of the west face (W12 beside it; the suite's W13, W14, W15) shows the nose of the house's stone sill
    under its frame, so the same nose is built here: the outer end of that sill, from 0.10 ft inside the wall's
    outer face to kit.STOOL['out'] in front of it. With kit.STOOL['out'] = 0 (no nose anywhere) none is built."""
    out = kit.window(ctx, 'W11', stool=False)
    g = kit.STOOL
    if g['out'] > 0.0:
        row = RS.V19_WINDOWS['W11']
        U = kit.Unit(ctx, 'W11', WW, row['range'], *row['y'])
        nose = U.part('stone sill (outside)', U.u0 - g['past'], U.u1 + g['past'], U.sill + g['y'][0], U.sill + g['y'][1],
                      -WW.t / 2.0 - g['out'], -WW.t / 2.0 + 0.10, 'quartz_white', 0.008)
        out['sill nose outside'] = _box(nose)
    return out


def units(ctx):
    """The wing's windows and doors (items in the module docstring), each unit built on its own. The result has no
    'todo' key: bl/revisions.white_windows then asks for the bay's centre pane at the schedule's glass."""
    return _each((('W12', lambda: kit.window(ctx, 'W12')),
                  ('W11', lambda: _bath_window(ctx)),
                  ('W09', lambda: kit.window(ctx, 'W09', skin=RS.V19_STUCCO)),   # the bay carries the stucco skin outside
                  ('D16', lambda: kit.door(ctx, 'D16', name='Bedroom 4 closet')['panels']),
                  ('D06', lambda: kit.door(ctx, 'D06', name='Bedroom 3 closet')['panels']),
                  ('D05', lambda: _bath_door(ctx))))


# ---------------------------------------------------------------------------------------------- baseboards
def _standing(coll, W, face):
    """Stretches [(u0, u1), ...] along the wall line W ('x' or 'z') where a mesh of the zone collection `coll`
    stands against the wall's face `face` at the floor: its near side within a baseboard's thickness of the face
    and its foot below a baseboard's top. Such pieces are the backs, sides and plinths of built-in units; stretches
    that touch are one."""
    side = W.face(face)
    plane = W.at(side)
    spans = []
    for ob in kit.find(r'', coll):
        if ob.type != 'MESH' or not len(ob.data.vertices):
            continue
        b = kit.bbox(ob)
        (u0, u1), (n0, n1) = ((b[0], b[1]), (b[4], b[5])) if W.axis == 'x' else ((b[4], b[5]), (b[0], b[1]))
        off = n0 - plane if side == 'hi' else plane - n1
        if b[2] < kit.SKIRT_Y[1] and -0.01 < off < P:
            spans.append([u0, u1])
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1] + 0.005:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(s) for s in out]


def baseboards(ctx):
    """Baseboards on the faces this file built, moved or cut. The cross walls' runs start and end 0.05 off the side
    walls' faces; the side walls' runs go from corner to corner (the wing's east wall's runs are foyer.py's and do
    the same). The old boards go first; then each run is built on its own."""
    b4, b3 = RS.V19_ROOMS['bedroom4'], RS.V19_ROOMS['bedroom3']
    cx0, cx1 = RS.V19_ROOMS['bed4_closet']['x']
    rb = RS.V19_WALLS['wing_recess']['box']

    def old():
        """The old boards: Bedroom 4's three on the west wall; the west wall's three from W11's south jamb to the
        street wall (the first of them stood in the bath's last 1 ft, behind the tile, and on into Bedroom 3);
        every board of the band / Bedroom 3 partition and of its pocket cavities; the skirting on the recess face
        of 3352."""
        a = kit.strip_baseboard(WW, 'east', kit.bbox(_one(r'^1886 '))[4], W4.c)
        b = kit.strip_baseboard(WW, 'east', RS.V19_WINDOWS['W11']['range'][1], WS.hi)
        pocket = [o for o in kit.find(r'^40(2[2-9]|3[0-5]) Painted skirting — ', 'shell')
                  if W3.lo - 0.15 < kit.bbox(o)[4] and kit.bbox(o)[5] < W3.hi + 0.15]
        gone = a['removed'] + b['removed'] + kit.take_out(pocket + kit.find(r'^4019 Painted skirting — ', 'shell'))
        return {'taken out': len(gone), 'cut back': a['cut'] + b['cut']}

    def run(name, W, face, u0, u1, **kw):
        return lambda: [(_box(o)[0], _box(o)[1]) if W.axis == 'x' else (_box(o)[4], _box(o)[5])
                        for o in kit.baseboard(ctx, name, W, face, u0, u1, **kw)]

    def mouth():
        """V19-SOUTH-21: Bedroom 3's board on its street side. The bay's mouth is the room's whole width, so the
        board is the window seat's front from side wall to side wall, between the two side walls' boards; no wall
        stands behind it, so it is a plinth block, which bl/revisions.skirting_trim leaves alone."""
        m0, m1 = RS.V19_ROOMS['bay']['x']
        ob = kit.board(ctx, 'Bedroom 3 bay seat front', m0 + P, m1 - P, WS.lo - P, WS.lo + kit.SKIRT_SUNK, block=True)
        return (ob.name, _box(ob))

    def recess_wall():
        """The wing's east wall beside the recess: its Bedroom 3 board 4018 from the entry wall's centre line to
        the room's street corner, in the house's section, so that its face is the face of foyer.py's board on the
        same wall north of it (the shell's board was 0.007 thicker)."""
        return _box(kit.reshape(_one(r'^4018 Painted skirting — '), x0=rb[0] - P, x1=rb[0] + kit.SKIRT_SUNK,
                                z0=rb[4], z1=b3['z'][1]))

    def closets_west():
        """The closets' west side, the east face of the bath / closet partition 3353. The shell's one board 4021 ran
        through the divider between the two closets; it becomes the Bedroom 4 closet's run, corner to corner, and
        the Bedroom 3 closet gets a run of its own. 4020 on the wall's bath face stays behind the tile; it ends on
        the room's two faces like the wall (the maps had left both boards 0.2 ft inside the partitions)."""
        band = RS.V19_ROOMS['bed3_bath']['z']
        kit.reshape(_one(r'^4020 Painted skirting — '), z0=band[0], z1=band[1])
        north = kit.reshape(_one(r'^4021 Painted skirting — '), x0=WP.hi - kit.SKIRT_SUNK, x1=WP.hi + P,
                            z0=band[0], z1=W5.lo)
        south = kit.baseboard(ctx, 'Bedroom 3 closet west wall', WP, 'east', W5.hi, band[1])
        return [(_box(o)[4], _box(o)[5]) for o in [north] + south]

    def closet3_back():
        """The Bedroom 3 closet's back wall (the divider's south face). The closet's built-in units stand against
        that wall on the floor (the hanging bay's end panel and the two towers; bedrooms._bed3_closet), so the
        board runs only in the open bays between them: under the hanging rods and under the mirror. Without the
        closet's fit-out (a build without the bedrooms zone) it is one board from side to side."""
        units = _standing('zone_bedrooms_bed3_closet', W5, 'south')
        return {'units against the wall': [(round(a, 3), round(b, 3)) for a, b in units],
                'boards': run('Bedroom 3 closet north wall', W5, 'south', cx0 + P, cx1 - P, gaps=units)()}

    return _each((
        ('old boards', old),
        # Bedroom 4
        ('Bedroom 4 west wall', run('Bedroom 4 west wall', WW, 'east', b4['z'][0] + P, b4['z'][1])),
        ('Bedroom 4 south wall', run('Bedroom 4 south wall', W4, 'north', b4['x'][0] + P, b4['x'][1] - P)),
        # the two closets
        ('Bedroom 4 closet north wall', run('Bedroom 4 closet north wall', W4, 'south', cx0 + P, cx1 - P)),
        ('Bedroom 4 closet south wall', run('Bedroom 4 closet south wall', W5, 'north', cx0 + P, cx1 - P)),
        ('Bedroom 3 closet north wall', closet3_back),
        ('Bedroom 3 closet south wall', run('Bedroom 3 closet south wall', W3, 'north', cx0 + P, cx1 - P)),
        ('closets west wall', closets_west),
        # Bedroom 3
        ('Bedroom 3 north wall', run('Bedroom 3 north wall', W3, 'south', b3['x'][0] + P, b3['x'][1] - P)),
        ('Bedroom 3 west wall', run('Bedroom 3 west wall', WW, 'east', b3['z'][0], b3['z'][1])),
        ('mouth', mouth), ('4018', recess_wall)))
