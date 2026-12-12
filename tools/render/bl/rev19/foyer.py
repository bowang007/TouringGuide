"""Nineteenth round, area FOYER (the second file of the south area): the foyer, the wing's east wall
x 15.085 .. 15.445 with its three doors (both faces), the laundry closet's walls, the entry wall, the
foyer / garage wall, the foyer's ceiling at 10 ft and its raised walls.

Built after the warp, in plan feet; order and rules: bl/rev19/__init__.py; its steps run right after south.py's.
Numbers: bl/revision_spec.py (V19_ROOM_TABLE, V19_WALLS, V19_DOORS, V19_WINDOWS, V19_CEILINGS, V19_SKYLIGHTS).
Helpers: bl/rev19/kit.py. The items are spec_south.md's; south.py's docstring lists every south item with its
numbers, and the ones below are built HERE, not there:

walls(ctx)
    V19-SOUTH-02  the entry wall z 46.222 .. 46.672 from the floor to 10.120: shell 3300 is the west pier
                  x 15.265 .. 16.186, shell 3301 the east pier x 20.477 .. 21.398, shell 4136 the band over the
                  door frame y 7.0625 .. 7.50, a new piece the band over the transom y 9.50 .. 10.12. The four
                  sloped surround pieces 5308 to 5311 and the old door and clerestory go.
    V19-SOUTH-28, -29  the two holes that leaves: D01's frame x 16.186 .. 20.477, y 0 .. 7.0625, and W17's,
                  y 7.50 .. 9.50.
    V19-SOUTH-09, -06, -23  the wing's east wall x 15.085 .. 15.445 with the cuts of D17 (z 29.055 .. 31.389), D04
                  (33.264 .. 35.930) and D03 (42.389 .. 45.055): shell 3338 is the solid between D17 and D04, 3340
                  the header over D04, 3339 and 3345 the solid from D04 to D03, 3347 the header over D03, 3346 the
                  solid from D03 to the entry wall's centre line z 46.447; two new pieces stand north of D17 and
                  over it (`Laundry closet door wall north return`, `Laundry closet door header`).
    V19-SOUTH-08  the laundry closet, 3'-0" x 3'-0" inside (x 12.085 .. 15.085, z 28.722 .. 31.722): its west wall
                  x 11.725 .. 12.085 to z 32.139 with the recess for the washer's outlet box in its closet face
                  (revision_spec.LAUNDRY_HOOKUP_RECESS), its south wall z 31.722 .. 32.139 (5 in) from the west
                  wall's face to the wing's east wall; the oak patch under the closet's floor.
    V19-SOUTH-30  the foyer / garage wall x 21.218 .. 21.578: shell 3312 ends at D02's north jamb z 31.718, 3314
                  is the header over D02, 3313 begins at its south jamb z 34.718, so the old opening
                  z 36.937 .. 40.229 is wall on both faces. (bl/garage.py, which runs later, divides 3313 on the
                  entry wall's centre line; the part beside the recess is the outside's.)
    V19-SOUTH-26  the foyer's walls above 8 ft, y 8.00 .. 10.12, on the walls below: west x 15.085 .. 15.445, east
                  x 21.218 .. 21.578 (north of z 31.058 it stands over the great room's stub), z 28.362 .. 46.447,
                  and the two corner pieces that close the raised box at the street end (x 15.085 .. 15.265 and
                  21.398 .. 21.578, z 46.447 .. 46.672).
    V19-SOUTH-33  the foyer's north end stays open: the step raises if a wall stands on the line.
ceilings(ctx)
    V19-SOUTH-26  the foyer's ceiling: shell 4135 is the slab at 10.00 .. 10.12 from the line z 28.362 to the entry
                  wall's centre line, between the side walls' centre lines. The hall's panel 4126 ends 0.12 ft north
                  of that line, a new slab carries the kitchen's ceiling on beside the foyer (east of x 21.398),
                  and the drop is a wall piece z 28.242 .. 28.362, y 8.00 .. 10.12, x 15.265 .. 21.398, whose south
                  face is the drop face. The entry vault 5305, 5306, its rear gable 5307 and the zone's 48 knee
                  walls go.
    V19-SOUTH-27  the two wells: numbers only (revision_spec.V19_SKYLIGHTS W22, W23). The step says where they
                  lie in the slab; the cut is bl/revisions.outside_v19's.
units(ctx)
    V19-SOUTH-28  D01 `Front door ..`: the kit's frame with the sidelite W24 and the oak threshold; the walnut
                  leaf 3'-0" wide, hinged east, open 90 degrees into the foyer, three hinges, a lever on each face.
                  The frame's foot (Part 0 section 0.8, ruling C; the kit's `sill`): the oak threshold under the
                  closed leaf, z 46.222 .. 46.451, and the aluminium `Front door outside sill` under door and
                  sidelite from there to 0.03 ft past the recess's clad face (z 46.702).
    V19-SOUTH-29  W17, the transom, one fixed lite 2'-0" high over the door frame's width: frame y 7.50 .. 9.50,
                  glass 7.75 .. 9.25.
    V19-SOUTH-30  D02 `Garage entry door ..`, hinge north, on the foyer face, swinging into the foyer and staged 170 degrees (folded back to the wall), on an
                  oak threshold.
    V19-SOUTH-23, -06  D03 `Bedroom 3 entry door ..` and D04 `Bedroom 4 entry door ..`, into the bedrooms.
    V19-SOUTH-09  D17 `Laundry closet door ..`: one leaf, hinge south, open 45 degrees into the foyer, on an oak
                  threshold, with one black bar pull on its foyer face in place of the lever and latch.
baseboards(ctx)
    both faces of the wing's east wall from the old front wall to the entry wall (z 46.447 on the Bedroom 3 face,
    where shell 4018 goes on), the entry wall's inside face, the laundry closet's walls inside and on Bedroom 4's
    side, the foyer face of the foyer / garage wall from z 31.058 (north of it stands the great room's stub). The
    old boards on the entry wall's street face and on the recess's east face go (the recess's finish is the
    outside's). On the garage face only an old board across D02's cut is cut back: the garage's baseboards stand
    on the lowered slab and are the outside's (V19-OUTSIDE-17, bl/garage.py).

The wing's east wall beside the entry recess (shell 3352, z 46.447 .. 52.280), the partitions, the west wall, the
street wall, the bay, Bedroom 3's vault and the bay's ceiling are south.py's. The wall stub at the refrigerator
(x 21.218 .. 21.635, z 28.362 .. 31.058) and its baseboards are great.py's. Everything above 10.120 (the raised
walls up to the foyer roof's underside and, on the entry wall, the gable wall over the front door: bl/roof.py),
the roof, the skins on the entry wall's street face and the garage's floor and step are the outside's.
"""
import bpy

from .. import revision_spec as RS
from ..common import FT
from . import kit

P = kit.SKIRT_PROUD
L = kit.LINER                        # a door kit's liner: a baseboard stops this far outside a cut
HEAD = RS.V19_DOOR_HEAD              # 6.67
CEIL8 = RS.V19_CEILING               # 8.0
CEIL10 = RS.V19_FOYER_CEILING        # 10.0, the foyer ceiling's underside
TOP = RS.V19_FOYER_WALL_TOP          # 10.12, the top of the foyer's walls and of its slab

D01, D02, D03, D04, D17 = (RS.V19_DOORS[k] for k in ('D01', 'D02', 'D03', 'D04', 'D17'))
W17 = RS.V19_WINDOWS['W17']
ENTRY = RS.V19_WALLS['entry']['box']                     # x 15.265 .. 21.398, y 0 .. 10.12, z 46.222 .. 46.672
RAISED_W = RS.V19_WALLS['foyer_west_raised']['box']      # x 15.085 .. 15.445, y 8.0 .. 10.12, z 28.362 .. 46.447
RAISED_E = RS.V19_WALLS['foyer_east_raised']['box']      # x 21.218 .. 21.578, the same y and z
DROP = RS.V19_WALLS['foyer_drop']['box']                 # the face: x 15.445 .. 21.218, y 8.0 .. 10.0, on z 28.362
LAUNDRY = RS.V19_ROOMS['laundry']                        # inside x 12.085 .. 15.085, z 28.722 .. 31.722
LAUNDRY_S = RS.V19_WALLS['laundry_south']['box']         # x 11.725 .. 15.085, z 31.722 .. 32.139
LAUNDRY_W = RS.V19_WALLS['laundry_west']['box']          # x 11.725 .. 12.085, z 28.722 .. 32.139
FOYER = RS.V19_ROOMS['foyer']                            # inside x 15.445 .. 21.218, z 28.722 .. 46.222

WE = kit.Wall('z', *D04['wall'])                         # the wing's east wall = the foyer's west wall
WG = kit.Wall('z', *D02['wall'])                         # the foyer / garage wall
WN = kit.Wall('x', *D01['wall'], outside='south', out_mat=2)     # the entry wall; its street face is wood cladding
WNC = kit.Wall('x', *D01['wall'], outside='south')       # the same line for the two corner pieces: stucco outside
WLW = kit.Wall('z', LAUNDRY_W[0], LAUNDRY_W[1])          # the laundry closet's west wall
WLS = kit.Wall('x', LAUNDRY_S[4], LAUNDRY_S[5])          # the laundry closet's south wall, 5 in
WUW = kit.Wall('z', RAISED_W[0], RAISED_W[1], outside='west')    # the foyer's west wall above 8 ft
WUE = kit.Wall('z', RAISED_E[0], RAISED_E[1], outside='east')    # the foyer's east wall above 8 ft

DROP_T = 0.12                        # the drop wall's body north of its face: as thick as a ceiling slab, so that
#                                      the strip of its underside in the hall's ceiling plane is 1 7/16 in wide
THRESHOLD = RS.LAUNDRY_THRESHOLD_Y   # 0.018: top of the oak thresholds under D17 and D02 (oak floor on the foyer side)
FRONT_LEAF_Y = (0.025, 6.99)         # the walnut leaf: clear of the threshold (top 0.018) and of the frame's head (7.0)
PULL = RS.LAUNDRY_PULL               # the closet door's bar pull: inset from the free edge, y0, y1
STUB_Z1 = RS.V19_WALLS['fridge_stub']['box'][5]          # 31.058: the great room's stub ends here; my boards begin
GARAGE_FRONT = RS.V19_DOORS['D15']['wall'][1]            # 52.785: the garage's street face; shell 3313 ends before it
WE_NORTH = (DROP[4] + FOYER['z'][0]) / 2.0               # 28.542: the old front wall's centre line, where the wing's
#                                                          east wall begins (north of it stands shell 1852)


# --------------------------------------------------------------------------------------------------- helpers
def _one(pat, coll=kit.SHELL):
    obs = kit.find(pat, coll)
    if len(obs) != 1:
        raise RuntimeError(f'{pat!r}: {len(obs)} objects in {coll!r}, expected one')
    return obs[0]


def _box(ob):
    return [round(float(v), 3) for v in kit.bbox(ob)]


def _names(obs):
    return [(ob.name, _box(ob)) for ob in obs if ob is not None]


def _groups(*groups):
    """Run each (name, function) group. A group that raises does not stop the others; afterwards the step raises
    with every failed group's message (what the other groups built stands)."""
    out, bad = {}, []
    for name, fn in groups:
        try:
            out[name] = fn()
        except Exception as e:                           # noqa: BLE001 (the message goes on the revisions line)
            bad.append(f'{name}: {type(e).__name__}: {e}')
    if bad:
        raise RuntimeError('; '.join(bad) + f' | built: {sorted(out)}')
    return out


def _on_line(ob, W, what):
    """Raise unless the plain piece `ob` stands on the wall line W with the wall's two faces."""
    b = kit.bbox(ob)
    lo, hi = (b[4], b[5]) if W.axis == 'x' else (b[0], b[1])
    if abs(lo - W.lo) > 0.01 or abs(hi - W.hi) > 0.01:
        raise RuntimeError(f'{what}: {ob.name!r} is not on {W!r}: {_box(ob)}')
    return b


# ----------------------------------------------------------------------------------------------------- walls
def _entry_wall(ctx):
    """V19-SOUTH-02, -28, -29: the entry wall as two piers and two bands, to 10.120, with the holes of the front
    door's frame and of the transom between them (the transom's from revision_spec.V19_WINDOWS['W17']['y']; the
    band over it is what is left under 10.120)."""
    x0, x1, y0, y1, z0, z1 = ENTRY
    f0, f1 = D01['cut']
    head, (sill17, head17) = D01['y'][1], W17['y']
    gone = kit.take_out(kit.find(r'^\d+ Coordinated entry high-window surround', kit.SHELL))     # 5308 to 5311: sloped
    gone += kit.take_out(kit.find(r'^\d+ Centered front entrance — ', kit.OPEN))     # jambs, casing, threshold, leaf, lever
    gone += kit.take_out(kit.find(r'^\d+ Entry clerestory ', kit.OPEN))              # the old high window
    gone += kit.clear(WN, x0, x1, pat=r'W17|clerestory|front entrance')
    west, east, band = _one(r'^3300 '), _one(r'^3301 '), _one(r'^4136 ')
    for ob in (west, east, band):
        _on_line(ob, WN, 'entry wall')
    kit.reshape(west, x0=x0, x1=f0, y0=y0, y1=y1)
    kit.reshape(east, x0=f1, x1=x1, y0=y0, y1=y1)
    kit.reshape(band, x0=f0, x1=f1, y0=head, y1=sill17)
    top = kit.wall(ctx, 'Entry wall band over the transom', WN, f0, f1, head17, y1, like=west)
    kit.hole(ctx, 'D01', WN)                             # both are open already: this checks them and makes them known
    kit.hole(ctx, 'W17', WN)
    return {'pieces': _names((west, east, band, top)), 'removed': len(gone)}


def _wing_east_wall(ctx):
    """V19-SOUTH-09, -06, -23: the wing's east wall re-cut for D17, D04 and D03. Every shell piece keeps its kind
    (solid or header) and its index; the two pieces north of and over D17 are copies of the host 3338."""
    gone = kit.take_out(kit.find(r'^\d+ Bedroom 4 revised 32 inch entry (casing|head trim|door open inward)', kit.OPEN)
                        + kit.find(r'^\d+ Bedroom 3 entry (casing|head trim|door open inward)', kit.OPEN)
                        + kit.find(r'^\d+ Bedroom door lever', kit.OPEN))
    host, h04, s04, mid, h03, s03 = (_one(p) for p in (r'^3338 ', r'^3340 ', r'^3339 ', r'^3345 ', r'^3347 ', r'^3346 '))
    for ob in (host, h04, s04, mid, h03, s03):
        _on_line(ob, WE, 'wing east wall')
    north = kit.bbox(host)[4]                            # 28.542: the wall's north end, where shell 1852 ends
    if abs(north - WE_NORTH) > 0.01:
        raise RuntimeError(f'shell 3338 does not begin on the old front wall\'s centre line {WE_NORTH:.3f}: {_box(host)}')
    (a17, b17), (a04, b04), (a03, b03) = D17['cut'], D04['cut'], D03['cut']
    kit.reshape(host, z0=b17, z1=a04)                    # the solid between the laundry door and Bedroom 4's door
    ret = kit.wall(ctx, 'Laundry closet door wall north return', WE, north, a17, like=host)
    hdr = kit.wall(ctx, 'Laundry closet door header', WE, a17, b17, HEAD, CEIL8, like=host)
    kit.reshape(h04, z0=a04, z1=b04)
    kit.reshape(s04, z0=b04)
    kit.reshape(mid, z1=a03)
    kit.reshape(h03, z0=a03, z1=b03)
    kit.reshape(s03, z0=b03, z1=D01['c'])                # to the entry wall's centre line, where shell 3352 begins
    for sid in ('D17', 'D04', 'D03'):
        kit.hole(ctx, sid, WE)                           # open already: checked and made known
    return {'pieces': _names((ret, hdr, host, h04, s04, mid, h03, s03)), 'removed': len(gone)}


def _laundry_walls(ctx):
    """V19-SOUTH-08: the laundry closet's two walls, copies of the host wall 3338 (the wing's east wall), and the
    oak patch under its floor. The west wall is split round the recess for the washer's outlet box, as before."""
    host = _one(r'^3338 ')
    cx0, cx1 = LAUNDRY['x']
    cz0, cz1 = LAUNDRY['z']
    zo = LAUNDRY_W[5]                                    # 32.139: the two walls' outer corner, Bedroom 4 side
    rz0, rz1, ry0, ry1, dep = RS.LAUNDRY_HOOKUP_RECESS   # z 28.84 .. 29.50, y 3.50 .. 4.10, 0.24 deep
    if not (cz0 + 0.05 < rz0 < rz1 < cz1 - 0.05 and dep < WLW.t - 0.05):
        raise RuntimeError(f'the outlet box recess {RS.LAUNDRY_HOOKUP_RECESS} does not lie in the closet\'s west wall')
    name = 'Laundry closet west wall'
    west = [kit.wall(ctx, name, WLW, rz1, zo, like=host),
            kit.wall(ctx, f'{name} (north of the outlet box)', WLW, cz0, rz0, like=host),
            kit.wall(ctx, f'{name} (below the outlet box)', WLW, rz0, rz1, 0.0, ry0, like=host),
            kit.wall(ctx, f'{name} (above the outlet box)', WLW, rz0, rz1, ry1, CEIL8, like=host),
            kit.wall(ctx, f'{name} (behind the outlet box)', WLW, rz0, rz1, ry0, ry1, like=host, n=(WLW.lo, WLW.hi - dep))]
    south = kit.wall(ctx, 'Laundry closet south wall', WLS, cx0, cx1, like=host)     # from the west wall's face
    out = {'pieces': _names(west + [south]), 'outlet recess': list(RS.LAUNDRY_HOOKUP_RECESS)}
    # The oak slabs run under the walls; one patch of the same oak lies 1/32 in under the floor over the closet and
    # its doorway: the north slab's skewed edge stops short of Bedroom 4's north wall inside the closet, under the
    # baseboard, where floor_gaps' probes do not see it, and the two slabs' joint crosses the closet.
    floor = [o for o in kit.find(r'^\d+ Oak floor substrate$', kit.SHELL)
             if (lambda b: b[0] < cx1 and b[1] > cx0 and b[4] < cz1 and b[5] > cz0)(kit.bbox(o))]
    if floor:
        fy = max(kit.bbox(o)[3] for o in floor)
        pb = (cx0 - 0.1, WE.hi - 0.01, fy - 0.1, fy - 0.0026, cz0 - 0.1, cz1 + 0.1)
        patch = ctx.box('Floor seam patch laundry closet', *pb, None, kit.SHELL)
        if floor[0].data.materials:
            patch.data.materials.append(floor[0].data.materials[0])
        out['floor patch'] = [round(v, 3) for v in pb]
    return out


def _garage_wall(ctx):
    """V19-SOUTH-30: D02's cut at the north end of the foyer / garage wall; the old opening is wall again, on both
    faces, because the piece south of it now begins at the new cut."""
    gone = kit.take_out(kit.find(r'^\d+ Garage interior access — ', kit.OPEN))       # casings, threshold, leaf, lever
    north, hdr, south = _one(r'^3312 '), _one(r'^3314 '), _one(r'^3313 ')
    for ob in (north, hdr, south):
        _on_line(ob, WG, 'foyer / garage wall')
    c0, c1 = D02['cut']
    kit.reshape(north, z1=c0)
    kit.reshape(hdr, z0=c0, z1=c1)
    kit.reshape(south, z0=c1)
    kit.hole(ctx, 'D02', WG)
    return {'pieces': _names((north, hdr, south)), 'removed': len(gone)}


def _raised_walls(ctx):
    """V19-SOUTH-26: the foyer's two side walls from 8.00 to 10.12 on the walls below, and the two corner pieces that
    close the raised box at the street end (the side walls end on the entry wall's centre line, the entry wall on
    theirs: without the pieces a notch 0.18 x 0.225 stands open at each front corner above the lower roofs)."""
    west = kit.wall(ctx, 'Foyer west wall above 8 ft', WUW, RAISED_W[4], RAISED_W[5], RAISED_W[2], RAISED_W[3])
    east = kit.wall(ctx, 'Foyer east wall above 8 ft', WUE, RAISED_E[4], RAISED_E[5], RAISED_E[2], RAISED_E[3])
    like = _one(r'^3300 ')
    n = (WN.c, WN.hi)                                    # the street half of the entry wall's thickness
    cw = kit.wall(ctx, 'Foyer front corner above 8 ft (west)', WNC, WUW.lo, ENTRY[0], RAISED_W[2], TOP, like=like, n=n)
    ce = kit.wall(ctx, 'Foyer front corner above 8 ft (east)', WNC, ENTRY[1], WUE.hi, RAISED_E[2], TOP, like=like, n=n)
    return {'pieces': _names((west, east, cw, ce))}


def _north_end(ctx):
    """V19-SOUTH-33: the foyer is open to the hall. No wall piece of the shell may stand between the foyer's side
    walls on its north line (z 28.362 .. 28.722 and a foot either side) below the hall's ceiling."""
    x0, x1 = FOYER['x']
    z0, z1 = DROP[4] - 1.0, FOYER['z'][0] + 1.0
    bad = []
    for ob in bpy.data.objects:
        if ob.type != 'MESH' or ob.hide_render or not any(c.name == kit.SHELL for c in ob.users_collection):
            continue
        m = ob.data.materials
        if not (len(m) and m[0] is not None and m[0].name == kit.WALL_MAT) or kit.SKIRT.search(ob.name):
            continue
        b = kit.bbox(ob)
        if b[0] < x1 - 0.05 and b[1] > x0 + 0.05 and b[4] < z1 and b[5] > z0 and b[2] < CEIL8 - 0.05:
            bad.append((ob.name, _box(ob)))
    if bad:
        raise RuntimeError(f'the foyer\'s north end is not open: {bad}')
    return {'open': [x0, x1, round(z0, 3), round(z1, 3)], 'old front wall 1854': _box(_one(r'^1854 '))}


def walls(ctx):
    """The foyer's walls and holes (items in the module docstring)."""
    return _groups(('entry wall', lambda: _entry_wall(ctx)), ('wing east wall', lambda: _wing_east_wall(ctx)),
                   ('laundry closet', lambda: _laundry_walls(ctx)), ('garage wall', lambda: _garage_wall(ctx)),
                   ('above 8 ft', lambda: _raised_walls(ctx)), ('north end', lambda: _north_end(ctx)))


# -------------------------------------------------------------------------------------------------- ceilings
def _corners(ob):
    """The four plan corners (x, z) of a lying eight-corner slab: north-west, north-east, south-east, south-west."""
    w = [ob.matrix_world @ v.co for v in ob.data.vertices]
    pts = sorted({(round(p.x / FT, 4), round(-p.y / FT, 4)) for p in w})
    if len(pts) != 4:
        raise RuntimeError(f'{ob.name!r} has {len(pts)} plan corners, not four')
    north = sorted(sorted(pts, key=lambda p: p[1])[:2])
    south = sorted(sorted(pts, key=lambda p: p[1])[2:])
    return north[0], north[1], south[1], south[0]


def _old_ceilings(ctx):
    """The entry's old ceiling goes: the vault's two planes, its rear gable, the strip that closed it (not built
    since this round) and the 48 knee walls the hall_entry_garage zone stood under the vault."""
    shell = kit.take_out(kit.find(r'^\d+ Coordinated entry (vaulted ceiling|rear gable)', kit.SHELL)
                         + kit.find(r'^Entry vault rear infill ', kit.SHELL))
    knee = kit.take_out(kit.find(r'^entry vault knee wall [EW] \d+$'))
    return {'shell pieces': shell, 'knee walls': len(knee)}


def _hall_line(ctx):
    """V19-SOUTH-26 at the hall: the hall's ceiling panel 4126 ends DROP_T north of the line z 28.362, on its own
    skewed west edge; a copy of it carries the kitchen's ceiling on south of there, from the foyer's east wall's
    centre line (as the garage's ceiling does); the drop is a wall piece from 8.00 to 10.12 whose south face stands
    on the line, from one side wall's centre line to the other's, so that the two raised walls butt on it."""
    hall = _one(r'^4126 Original house ceiling central panel')
    nw, ne, se, sw = _corners(hall)
    line = DROP[4]
    zs = line - DROP_T
    if se[1] < line + 1.0 or abs(se[1] - sw[1]) > 0.01:
        raise RuntimeError(f'4126 does not reach south of the hall line as the shell builds it: corners {nw, ne, se, sw}')
    def at(a, b):                                        # the point of the edge a .. b on z = zs
        return (a[0] + (b[0] - a[0]) * (zs - a[1]) / (b[1] - a[1]), zs)
    kit.slab(ctx, None, [nw, ne, at(ne, se), at(nw, sw)], CEIL8, piece=hall)
    xe = WUE.c                                           # 21.398: the foyer's east wall's centre line
    strip = kit.slab(ctx, 'Kitchen ceiling beside the foyer (south of the hall line)',
                     [(xe, zs), (se[0], zs), se, (xe, se[1])], CEIL8, like=hall)
    drop = kit.wall(ctx, 'Foyer drop wall on the hall line (8 ft to 10 ft)', kit.Wall('x', zs, line),
                    WUW.c, WUE.c, DROP[2], TOP, like=_one(r'^3338 '))
    return {'pieces': _names((hall, strip, drop)), 'drop face': [DROP[0], DROP[1], DROP[2], DROP[3], line]}


def _foyer_slab(ctx):
    """V19-SOUTH-26: shell 4135 (the old 8 ft slab of this hall) is the foyer's ceiling, underside 10.000, from the
    hall line to the entry wall's centre line, between the side walls' centre lines. V19-SOUTH-27: where the two
    skylight wells lie in it (the outside's step cuts them)."""
    slab = _one(r'^4135 Bedroom hall flat ceiling')
    line = DROP[4]
    kit.slab(ctx, None, [(WE.c, line), (WG.c, line), (WG.c, WN.c), (WE.c, WN.c)], CEIL10, t=TOP - CEIL10, piece=slab)
    out = {'slab': _names((slab,))}
    x0, x1 = FOYER['x']
    wells = {}
    for wid in ('W23', 'W22'):
        s = RS.V19_SKYLIGHTS[wid]
        wx0, wx1, wz0, wz1 = s['well']
        if abs(s['ceiling'] - CEIL10) > 1e-6 or wx0 - 0.12 < x0 + 0.3 or wx1 + 0.12 > x1 - 0.3 \
                or wz0 - 0.12 < line + 0.3 or wz1 + 0.12 > FOYER['z'][1] - 0.3:
            raise RuntimeError(f'{wid}: the well {s["well"]} does not lie in the foyer\'s ceiling at {CEIL10}')
        wells[wid] = [wx0, wx1, wz0, wz1]
    out['wells (cut by outside_v19)'] = wells
    out['ceiling between the two linings'] = round((wells['W22'][0] - 0.12) - (wells['W23'][1] + 0.12), 3)
    return out


def ceilings(ctx):
    """The foyer's ceiling (items in the module docstring)."""
    return _groups(('old entry ceiling', lambda: _old_ceilings(ctx)), ('hall line', lambda: _hall_line(ctx)),
                   ('foyer slab', lambda: _foyer_slab(ctx)))


# ----------------------------------------------------------------------------------------------------- units
def _tag(ob):
    """Mark a part built here like the kit's own parts: kit.clear() leaves it, kit.door() sees it."""
    ob[kit.KIT_TAG] = True
    return ob


def _front_door(ctx):
    """V19-SOUTH-28: the kit builds the white frame, the sidelite W24, the oak threshold and (ruling C of Part 0
    section 0.8) the aluminium outside sill on the outer part of the wall's thickness; the leaf is built here:
    the walnut slab 3'-0" wide, hung on the east jamb 1 in inside the foyer face, open 90 degrees into the foyer.
    It stands clear of the threshold and of the frame's head (FRONT_LEAF_Y), so its height is 6.965, not 7.000."""
    res = kit.door(ctx, 'D01', name='Front', wall=WN, sill=True)
    lf = res['leaf']
    y0, y1 = FRONT_LEAF_Y
    leaf = dict(lf, center=(lf['center'][0], (y0 + y1) / 2.0, lf['center'][2]), size=(lf['size'][0], y1 - y0, lf['size'][2]),
                aabb=(lf['aabb'][0], lf['aabb'][1], y0, y1, lf['aabb'][4], lf['aabb'][5]))
    _tag(ctx.box_c('Front door leaf', leaf['center'], leaf['size'], leaf['rot'], 'walnut_door', kit.OPEN, bevel=0.006,
                   segments=2))
    kit.hinges(ctx, 'Front door', leaf, jamb=False)
    kit.levers(ctx, 'Front door', leaf, lever=(0.25, 3.0))
    return {'frame': D01['cut'], 'head': D01['y'][1], 'leaf': [round(v, 3) for v in leaf['aabb']],
            'staged': res['staged'], 'W24 glass': [round(v, 3) for v in res['glass']]}


def _laundry_door(ctx):
    """V19-SOUTH-09: one leaf of the door kit on the south jamb, 45 degrees open into the foyer, on an oak threshold.
    A closet door: the kit's lever, latch and strike are taken off again and one bar pull stands on the leaf's foyer
    face near its free edge (a square black bar on two posts, 3'-0" to 3'-6" above the floor)."""
    res = kit.door(ctx, 'D17', name='Laundry closet', wall=WE, saddle=THRESHOLD)
    tag = 'Laundry closet door'
    for ob in kit.built(f'{tag} lever ') + kit.built(f'{tag} latch ') + kit.built(f'{tag} strike '):
        bpy.data.objects.remove(ob, do_unlink=True)      # parts this very call built: nothing of the shell
    leaf = kit.swing_leaf(WE, D17['cut'], D17['hinge'], 'east', D17['deg'], res['leaf'][2:4], name=f'{tag} leaf')
    (ox, oz), (ax, az), (tx, tz) = leaf['corner'], leaf['along'], leaf['through']

    def at(u, y, v):                                     # u along the leaf from its hinge edge, v into it from its foyer face
        return (ox + ax * u + tx * v, y, oz + az * u + tz * v)
    inset, y0, y1 = PULL
    u, off, bar, post = leaf['size'][0] - inset, 0.085, 0.032, 0.022
    parts = [(f'{tag} pull', at(u, (y0 + y1) / 2.0, -off), (bar, y1 - y0, bar))]
    for k, yp in enumerate((y0 + 0.07, y1 - 0.07)):
        parts.append((f'{tag} pull post {k}', at(u, yp, -(off - bar / 2.0) / 2.0), (post, post, off - bar / 2.0)))
        parts.append((f'{tag} pull rose {k}', at(u, yp, -0.004), (0.05, 0.05, 0.008)))
    for name, c, size in parts:
        _tag(ctx.box_c(name, c, size, leaf['rot'], 'black_metal', kit.OPEN, bevel=0.004, segments=2))
    res['pull'] = [round(v, 3) for v in at(u, (y0 + y1) / 2.0, -off)]
    return res


def units(ctx):
    """The foyer's doors and the transom (items in the module docstring)."""
    return _groups(('D01', lambda: _front_door(ctx)),
                   ('W17', lambda: kit.window(ctx, 'W17', wall=WN)),
                   ('D02', lambda: kit.door(ctx, 'D02', name='Garage entry', wall=WG, saddle=THRESHOLD)),
                   ('D03', lambda: kit.door(ctx, 'D03', name='Bedroom 3 entry', wall=WE)),
                   ('D04', lambda: kit.door(ctx, 'D04', name='Bedroom 4 entry', wall=WE)),
                   ('D17', lambda: _laundry_door(ctx)))


# ------------------------------------------------------------------------------------------------ baseboards
def _door_gaps(*rows):
    return [(r['cut'][0] - L, r['cut'][1] + L) for r in rows]


def _foyer_boards(ctx):
    """The foyer's three faces: the west wall from where shell 3965 ends (z 28.522, the hall's board) to the entry
    wall, the entry wall between the side walls up to the door's frame, the east wall from the stub's end to the
    entry wall. The side walls' runs go into the two corners, the entry wall's start SKIRT_PROUD off them.
    The old boards go from the whole of those faces and from the entry wall's street face; the east wall's old
    board 4008 ran on along the recess to the garage front and goes there too: that face is outdoors now, 5 in
    above the porch slab, and its finish is the outside's (as shell 4019 goes on the recess's other side)."""
    zs = WN.lo                                           # 46.222, the entry wall's foyer face
    old = kit.find(r'^3965 ', kit.SHELL)                 # the hall's board on this face: mine butts on its end
    north = kit.bbox(old[0])[5] if len(old) == 1 and abs(kit.bbox(old[0])[5] - WE_NORTH) < 0.1 else WE_NORTH
    out = {'stripped': {'west wall': kit.strip_baseboard(WE, 'east', north + 0.005, WN.hi),
                        'entry wall': kit.strip_baseboard(WN, 'north', ENTRY[0], ENTRY[1]),
                        'entry wall, recess face': kit.strip_baseboard(WN, 'south', ENTRY[0], ENTRY[1]),
                        'east wall': kit.strip_baseboard(WG, 'west', STUB_Z1, GARAGE_FRONT)}}
    out['west wall'] = _names(kit.baseboard(ctx, 'Foyer west wall', WE, 'east', north, zs,
                                            gaps=_door_gaps(D17, D04, D03)))
    out['entry wall'] = _names(kit.baseboard(ctx, 'Foyer entry wall', WN, 'north', WE.hi + P, WG.lo - P, stop=0.0))
    out['east wall'] = _names(kit.baseboard(ctx, 'Foyer east wall', WG, 'west', STUB_Z1, zs, gaps=_door_gaps(D02)))
    return out


def _wing_boards(ctx):
    """The Bedroom 4 / closets / Bedroom 3 face of the wing's east wall, room by room, from the laundry closet's
    south wall to the entry wall's centre line (where the wall beside the recess and its board 4018 go on). Each
    board runs into the corner of the cross wall it ends on."""
    zc = D01['c']                                        # 46.447
    b4, b3 = RS.V19_ROOMS['bedroom4'], RS.V19_ROOMS['bedroom3']
    cl4, cl3 = RS.V19_ROOMS['bed4_closet'], RS.V19_ROOMS['bed3_closet']
    out = {'stripped': kit.strip_baseboard(WE, 'west', WE_NORTH, zc)}
    runs = (('Bedroom 4 east wall', LAUNDRY_S[5] + P, b4['z'][1], _door_gaps(D04)),
            ('Bedroom 4 closet east wall', cl4['z'][0], cl4['z'][1], None),
            ('Bedroom 3 closet east wall', cl3['z'][0], cl3['z'][1], None),
            ('Bedroom 3 east wall', b3['z'][0], zc, _door_gaps(D03)))
    for name, a, b, gaps in runs:
        out[name] = _names(kit.baseboard(ctx, name, WE, 'west', a, b, gaps=gaps))
    return out


def _laundry_boards(ctx):
    """V19-SOUTH-08: inside the closet (west, south, and the two stubs beside the door on the east) and on the two
    walls' Bedroom 4 faces, with a block at their outer corner. The closet's north side is Bedroom 4's north board
    3969, which runs through; the others start SKIRT_PROUD off it."""
    cx0, cx1 = LAUNDRY['x']
    cz0, cz1 = LAUNDRY['z']
    xo, zo = LAUNDRY_W[0], LAUNDRY_W[5]                  # 11.725, 32.139: the walls' Bedroom 4 faces
    a17, b17 = D17['cut']
    nb = [o for o in kit.find(r'^3969 ', kit.SHELL) if abs(kit.bbox(o)[5] - (cz0 + P)) < 0.02]
    zn = kit.bbox(nb[0])[5] if nb else cz0 + P           # the face of the north wall's board: the others butt on it
    out = {}
    out['inside west'] = _names(kit.baseboard(ctx, 'Laundry closet inside west', WLW, 'east', zn, cz1 - P, gaps=None))
    out['inside south'] = _names(kit.baseboard(ctx, 'Laundry closet inside south', WLS, 'north', cx0, cx1, gaps=None))
    out['inside east'] = _names(kit.baseboard(ctx, 'Laundry closet inside east', WE, 'west', zn, cz1 - P,
                                              gaps=[(a17 - L, b17 + L)]))
    out['Bedroom 4 side'] = _names(
        kit.baseboard(ctx, 'Laundry closet west wall, Bedroom 4 face', WLW, 'west', zn, zo, gaps=None)
        + kit.baseboard(ctx, 'Laundry closet south wall, Bedroom 4 face', WLS, 'south', xo, cx1, gaps=None)
        + [kit.board(ctx, 'Laundry closet outer corner', xo - P, xo, zo, zo + P, block=True)])
    return out


def _garage_face(ctx):
    """The garage face of the foyer / garage wall: only the old board that crossed D02's cut is cut back to the
    liners. The garage's floor drops 11 in and its baseboards are built on the slab by the outside (V19-OUTSIDE-17:
    4007 and 4009 go there), so no board is built here."""
    c0, c1 = D02['cut']
    return {'stripped at D02': kit.strip_baseboard(WG, 'east', c0 - L, c1 + L)}


def baseboards(ctx):
    """Baseboards on the faces this file built, moved or cut (items in the module docstring)."""
    return _groups(('foyer', lambda: _foyer_boards(ctx)), ('wing side', lambda: _wing_boards(ctx)),
                   ('laundry closet', lambda: _laundry_boards(ctx)), ('garage face', lambda: _garage_face(ctx)))
