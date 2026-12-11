"""Bedroom 3 bathroom (tour stop A3) of zone `baths`: the whole room's finishes and fixtures; see baths.py for the
shared helpers.

Nineteenth round (2026-12-10; DESIGN_V19, items V19-SOUTH-12 to -17): the room as sheet A2.1 of
sizes/latestDesign.pdf draws "(N) BATH #2" (numbers: bl/revision_spec.py, V19_BED3_BATH_* and
V19_BED3_SHOWER_NICHE). It is 8'-3" x 5'-0" and stands x 0.225 .. 8.475, z 36.639 .. 41.639. From west to east:
  * the SHOWER over the west 3'-0" and the room's whole 5'-0", clear to the wall faces: mosaic floor without a curb,
    the house's square point drain in its middle, the light porcelain on its three walls. On the north wall (the
    partition to Bedroom 4), on the middle of the 3'-0": the lit niche recessed into the wall (bl/rev19/south.py
    builds the recess; its tile lining, stone sill, light and bottles are built here), the valve under it and the
    rain head on its arm over it. In the west wall the window W11 (3'-0" x 5'-0" from a 2'-0" sill, satin glass;
    bl/rev19/south.py) with tiled returns and a stone sill in its reveal. On the 3'-0" line the fixed glass panel
    in its floor channel, held by two wall brackets and a ceiling stay; the walk-in opening south of it is
    2'-5 1/2".
  * the 2'-6" strip: the floor-standing one-piece TOILET with its tank on the north wall, on the strip's centre
    line (x 4.475), its front 2'-4" from the wall; the paper holder beside it on the vanity's side panel (the
    specification wrote it onto the north wall behind the seat; revision_spec.V19_BED3_BATH_PAPER); opposite, on
    the south wall between the glass line and the door, the towel bar with the bath towel.
  * the VANITY 2'-9" x 1'-9" in the north-east corner, straight ahead of the door: floating walnut body with a
    warm toe glow, white quartz top, one rectangular undermount basin with the deck tap behind it, the pill mirror
    over it on the basin's axis; hand towels and soap on the top; the outlet on the east wall over the counter.
  * the door D05 at the east end of the south wall, hinged, standing open along the east wall (bl/rev19/south.py
    builds wall, liners, saddle and leaf); the door wall's tile is cut to its liners.
Finishes as before: the black fluted porcelain on the north wall from the glass line to the east wall, the light
porcelain on every other wall, the stone floor, black fittings; two ceiling cans and the exhaust grille.

Everything is built AFTER the warp, in plan feet, by build_room() (called by bl/revisions.bedroom3_bath_fit_out):
a number here is a number of the built model. baths.build_suite3(), which runs with the zone before the warp,
builds nothing.

Until the nineteenth round the room held the sixteenth round's arrangement (the vanity on the north wall on a
pocket door's axis, a wall-hung toilet on the east wall, the shower in front of a furred wet wall with a linear
drain), half of it built on the concept plan and carried over by the warp.
"""
import math
import re

import bpy

from .. import lighting
from .. import revision_spec as S
from . import baths_kit as K
from .baths import CAN_K, CEIL, ZONE, floating_vanity

C = f'{ZONE}_suite3'
CL = f'{ZONE}_lights'
LT = 0.018                                     # the niche's and the window reveal's thin porcelain lining
SILL_T = 0.035                                 # the niche's and the window's stone sill


def _boxes(pattern, coll):
    """Boxes (x0, x1, y0, y1, z0, z1) of the built mesh pieces in collection `coll` whose name matches."""
    from ..revisions import bbox, find
    return sorted(tuple(float(v) for v in bbox(o)) for o in find(pattern, coll) if o.type == 'MESH')


def _room():
    """The room between its wall faces (x0, x1, z0, z1) and the stone floor's top, read off the shell's floor slab.
    The slab must lie on the room table's rectangle (revision_spec.V19_BED3_BATH_CLEAR)."""
    from ..revisions import COLL_SHELL
    slab = _boxes(r'^\d+ Suite 3 warm stone floor$', COLL_SHELL)
    if len(slab) != 1:
        raise RuntimeError(f"the bath's floor slab: {len(slab)} pieces, expected 1")
    b = slab[0]
    box = (b[0], b[1], b[4], b[5])
    if max(abs(a - w) for a, w in zip(box, S.V19_BED3_BATH_CLEAR)) > 0.01:
        raise RuntimeError(f'the room is not where the room table has it: {[round(v, 4) for v in box]}, '
                           f'expected {S.V19_BED3_BATH_CLEAR}')
    return box, b[3]


def _niche():
    """The shower niche's recess in the partition to Bedroom 4, read off the wall as bl/rev19/south.py built it:
    (x0, x1, y0, y1, the back's z, where the numbers come from). The spec's numbers where the wall has no recess."""
    from ..revisions import COLL_SHELL
    n = S.V19_BED3_SHOWER_NICHE
    want = n['x'] + n['y'] + (n['back_z'],)
    back = _boxes(r'^Bedroom 4 service wall \(back of the shower niche\)$', COLL_SHELL)
    if len(back) == 1:
        b = back[0]
        got = (b[0], b[1], b[2], b[3], b[5])
        if max(abs(p - q) for p, q in zip(got, want)) > 0.005:
            raise RuntimeError(f"the niche's recess is not where revision_spec.V19_BED3_SHOWER_NICHE has it: "
                               f'{[round(v, 4) for v in got]}')
        return got + ('the built recess',)
    return want + ('revision_spec: NO RECESS FOUND IN THE WALL, the lining stands in the solid wall',)


def _door_frame():
    """D05's frame on the bath face of the door wall, read off the built model: the outer faces (x) of its two
    liners and the top of its head trim; the spec's numbers where the door is not built. Returns (west face, east
    face, top, where the numbers come from)."""
    from ..revisions import COLL_OPEN
    d0, d1 = S.V19_BED3_BATH_DOOR_X
    ln = S.V19_DOOR_KIT['liner']
    jw = _boxes(r'^Bedroom 3 bath door jamb west$', COLL_OPEN)
    je = _boxes(r'^Bedroom 3 bath door jamb east$', COLL_OPEN)
    hd = _boxes(r'^Bedroom 3 bath door head trim$', COLL_OPEN)
    if len(jw) == 1 and len(je) == 1 and len(hd) == 1:
        return jw[0][0], je[0][1], hd[0][3], 'the built door frame'
    return d0 - ln, d1 + ln, S.V19_BED3_BATH_DOOR_TRIM_Y, 'revision_spec (no door frame found)'


def _window():
    """W11's clear opening inside its painted liners, read off the built unit: (z0, z1, y0, y1, where the numbers
    come from); the spec's numbers where the unit is not built."""
    from ..revisions import COLL_OPEN
    jn = _boxes(r'^W11 window jamb liner north$', COLL_OPEN)
    js = _boxes(r'^W11 window jamb liner south$', COLL_OPEN)
    si = _boxes(r'^W11 window sill liner$', COLL_OPEN)
    hd = _boxes(r'^W11 window head liner', COLL_OPEN)
    if len(jn) == 1 and len(js) == 1 and len(si) == 1 and len(hd) == 1:
        return jn[0][5], js[0][4], si[0][3], hd[0][2], 'the built unit'
    (z0, z1), (y0, y1) = S.V19_BED3_BATH_WIN_Z, S.V19_BED3_BATH_WIN_Y
    lj, ls = S.V19_BED3_BATH_WIN_LINER
    return z0 + lj, z1 - lj, y0 + ls, y1 - ls, 'revision_spec (no window unit found)'


def build_room(ctx):
    """Fit out the Bedroom 3 bathroom on the built model, in plan feet (called by bl/revisions.bedroom3_bath_fit_out,
    after bl/rev19/south.py has built the walls, the niche's recess, W11 and D05). The checks of where the room, the
    recess, the window and the door stand run before the first piece is built."""
    from . import baths_primary_kit as Q
    from ..revisions import bbox
    c = C
    ctx.coll(c, ZONE)
    ctx.coll(CL, ZONE)
    (X0, X1, Z0, Z1), floor_top = _room()
    FL = S.V19_BED3_BATH_FLOOR_Y
    T, TS = S.V19_BED3_BATH_TILE, S.V19_BED3_BATH_TILE_SOUTH
    XW, ZN, XE, ZS = X0 + T, Z0 + T, X1 - T, Z1 - TS       # the tile faces: west, north (in the shower), east, south
    FB, FD, FP = S.V19_BED3_BATH_FLUTED
    ZV, ZC = Z0 + FB, Z0 + FB + FD                         # the fluted north wall: its valleys' plane, its rib crests' plane
    SX = S.V19_BED3_BATH_SHOWER[1]                         # the shower's glass line
    FX = S.V19_BED3_BATH_FITTINGS_X                        # niche, valve, rain head and drain
    NX0, NX1, NY0, NY1, NB, niche_src = _niche()
    WZ0, WZ1, WY0, WY1, win_src = _window()
    h0, h1, htop, door_src = _door_frame()
    VX0, _vx1, _vz0, VZ1 = S.V19_BED3_BATH_VANITY
    TX = S.V19_BED3_BATH_TOILET_X
    if abs(SX - (X0 + 3.0)) > 0.005 or abs((NX0 + NX1) / 2 - FX) > 0.005:
        raise RuntimeError(f"the shower's glass line {SX} or the niche's middle {(NX0 + NX1) / 2:.4f} is off the 3'-0\" strip")
    if not (h0 - 0.4 > S.V19_BED3_BATH_TOWEL_BAR[1] and h1 < XE):
        raise RuntimeError(f"the door frame x {h0:.3f} .. {h1:.3f} does not fit between the towel bar and the east tile")
    por = K.porcelain_material(ctx)
    r4 = lambda *v: tuple(round(float(a), 4) for a in v)       # noqa: E731
    out = {'room': r4(X0, X1, Z0, Z1), 'tile faces (west, north, east, south)': r4(XW, ZN, XE, ZS)}

    # ---- wall finishes ---------------------------------------------------------------------------------------
    # west wall: light porcelain, cut to W11's clear opening (it covers the edges of the unit's painted liners)
    K.skin(ctx, 'A3 tile west', 'x', X0, XW, Z0, Z1, FL, CEIL, por, c, holes=[(WZ0, WZ1, WY0, WY1)])
    # in the window's reveal, on the liners, from just inside the sash's lock to the tile's face: thin porcelain
    # returns on the two jambs and the head, and a stone sill that starts clear of the sash's crank
    rx, sx = S.V19_BED3_BATH_WIN_RETURN_X
    K.box(ctx, 'A3 window return sill', sx, XW + 0.012, WY0, WY0 + SILL_T, WZ0, WZ1, 'quartz_white', c, bevel=0.004)
    K.box(ctx, 'A3 window return north', rx, XW, WY0 + SILL_T, WY1 - LT, WZ0, WZ0 + LT, por, c)
    K.box(ctx, 'A3 window return south', rx, XW, WY0 + SILL_T, WY1 - LT, WZ1 - LT, WZ1, por, c)
    K.box(ctx, 'A3 window return head', rx, XW, WY1 - LT, WY1, WZ0, WZ1, por, c)
    out['west tile hole (z, y)'] = r4(WZ0, WZ1, WY0, WY1) + (win_src,)
    # north wall inside the shower: light porcelain on the partition's own face, from the west tile to the glass
    # line, with the niche's hole
    K.skin(ctx, 'A3 tile north', 'z', Z0, ZN, XW, SX, FL, CEIL, por, c, holes=[(NX0, NX1, NY0, NY1)])
    # the niche's lining in the wall's recess: tiled back, sides and head, a stone sill a little proud of the tile
    zl = NB + LT
    K.box(ctx, 'A3 niche back', NX0, NX1, NY0, NY1, NB, zl, por, c)
    K.box(ctx, 'A3 niche side west', NX0, NX0 + LT, NY0 + SILL_T, NY1 - LT, zl, ZN, por, c)
    K.box(ctx, 'A3 niche side east', NX1 - LT, NX1, NY0 + SILL_T, NY1 - LT, zl, ZN, por, c)
    K.box(ctx, 'A3 niche head', NX0, NX1, NY1 - LT, NY1, zl, ZN, por, c)
    K.box(ctx, 'A3 niche sill', NX0, NX1, NY0, NY0 + SILL_T, zl, ZN + 0.012, 'quartz_white', c, bevel=0.004)
    # its light under the head and its two bottles on the sill, all inside the wall's recess
    led = K.box(ctx, 'A3 niche led', NX0 + LT + 0.02, NX1 - LT - 0.02, NY1 - LT - 0.022, NY1 - LT - 0.004,
                Z0 - 0.12, Z0 - 0.01, None, c)
    led.data.materials.append(lighting.emitter('niche_led', 3500, 16.0))
    zb = (zl + Z0) / 2
    K.bottle(ctx, c, 'A3 niche bottle 1', FX - 0.17, NY0 + SILL_T, zb, r=0.075, h=0.5)
    K.bottle(ctx, c, 'A3 niche bottle 2', FX + 0.15, NY0 + SILL_T, zb, r=0.075, h=0.5,
             mat=K.matte_material('bottle_white', (0.80, 0.79, 0.76), 0.5))
    out['niche'] = {'opening x, y': r4(NX0, NX1, NY0, NY1), 'back z': round(NB, 4), 'lining': LT,
                    'clear depth from the tile face': round(ZN - zl, 4), 'from': niche_src}
    # north wall east of the glass line: the black fluted porcelain, whole ribs from the glass line to the east
    # tile's face, a valley at each end (the plain tile's edge closes it at the glass line)
    K.fluted_wall(ctx, 'A3 fluted north', 'z', Z0, 1, SX, XE, FL, CEIL, FB, FD, FP, K.fluted_material(ctx), c)
    n = max(1, int(round((XE - SX) / FP)))
    out['fluted north'] = {'x': r4(SX, XE), 'crests z': round(ZC, 4), 'ribs': n, 'pitch': round((XE - SX) / n, 5)}
    K.skin(ctx, 'A3 tile east', 'x', XE, X1, Z0, Z1, FL, CEIL, por, c)
    K.skin(ctx, 'A3 tile south', 'z', ZS, Z1, XW, XE, FL, CEIL, por, c, holes=[(h0, h1, 0.0, htop)])
    out['south tile hole x'] = r4(h0, h1, htop) + (door_src,)

    # ---- the shower: mosaic floor without a curb, point drain, fixed walk-in panel, black trim ---------------
    sx0, sx1, sz0, sz1 = S.V19_BED3_BATH_SHOWER
    sy = FL + 0.015
    K.box(ctx, 'A3 shower floor', sx0, sx1, FL, sy, sz0, sz1, 'tile_shower_floor', c)
    dx, dz = S.V19_BED3_BATH_DRAIN
    Q.point_drain(ctx, c, 'A3 shower drain', dx, dz, sy)
    g = S.V19_BED3_BATH_GLASS
    gx, (gz0, gz1), (gy0, gy1) = g['x'], g['z'], g['y']
    K.glass_panel(ctx, c, 'A3 glass', (gx, gz0), (gx, gz1), gy0, gy1)
    # the channel runs from the wall's tile to just past the panel's free end and stands on the stone floor (the
    # mosaic ends under its middle)
    K.u_channel(ctx, c, 'A3 channel', (gx, ZN), (gx, gz1 + 0.03), floor_top, h=sy + 0.055 - floor_top)
    # two brackets carry the panel's edge off the wall: each reaches from the tile to 0.09 ft onto the glass
    for yy in (1.1, 5.9):
        K.clamp(ctx, c, 'A3 wall clamp', gx, yy, (ZN + gz0 + 0.09) / 2, 'z', size=(gz0 + 0.09 - ZN, 0.10, 0.075))
    K.clamp(ctx, c, 'A3 post clamp', gx, gy1 - 0.03, gz1 - 0.10, 'z', size=(0.10, 0.08, 0.07))
    ctx.cylinder('A3 ceiling stay', (gx, (gy1 + 0.01 + 8.0) / 2, gz1 - 0.10), 0.025, 8.0 - gy1 - 0.01, K.BLACK, c, verts=24)
    ctx.cylinder('A3 ceiling stay rose', (gx, 7.99, gz1 - 0.10), 0.055, 0.02, K.BLACK, c, verts=24)
    fn = K.Frame(0.0, ZN, 0.0, 1.0)                        # the shower's north wall, on its tile: u = z - ZN, v = x
    K.valve_trim(ctx, fn, c, 'A3 valve', FX, S.V19_BED3_BATH_VALVE_Y)
    ry, arm, dia = S.V19_BED3_BATH_RAIN
    K.rain_head_wall(ctx, fn, c, 'A3 rain', FX, ry, arm=arm, dia=dia)
    out['shower'] = {'floor': r4(sx0, sx1, sz0, sz1), 'drain': (dx, dz), 'glass x': gx, 'glass z': r4(gz0, gz1),
                     'walk-in opening to the south tile': round(ZS - gz1, 3), 'fittings x': FX,
                     'rain head centre z': round(ZN + arm, 3)}

    # ---- the toilet: floor-standing, one piece, its tank on the fluted tile, on the 2'-6" strip's centre line -
    # (baths_kit.skirted_wc, the primary bath's make; its tank's back stands 0.02 ft in front of the frame's origin)
    length = S.V19_BED3_BATH_TOILET_FRONT_Z - (ZC - 0.02)
    fw = K.Frame(TX, ZC - 0.02, 0.0, 1.0)                  # u = out of the north wall (south), v = x - centre line
    wc = K.skirted_wc(ctx, fw, c, 'A3 WC', floor=FL, length=length)
    fc = K.Frame(0.0, ZC, 0.0, 1.0)                        # the fluted wall, on its rib crests: u = z - ZC, v = x
    # the paper holder between toilet and vanity (S.V19_BED3_BATH_PAPER): on the vanity's west side panel, the bar
    # and the roll running south from the rose, beside the seat, the bar's open end toward the user; or, as
    # V19-SOUTH-15 wrote it, on the north wall with the roll hanging east of the rose
    pp = S.V19_BED3_BATH_PAPER
    if pp['on'] == 'vanity':
        vy0, vy1, _ = S.V19_BED3_BATH_VANITY_Y
        if not (ZC + 0.07 <= pp['at'] and pp['at'] + 0.44 <= VZ1 - 0.08 and vy0 + 0.07 <= pp['y'] <= vy1 - 0.07):
            raise RuntimeError(f"the paper holder {pp} does not fit on the vanity's side panel (z {ZC:.3f} .. "
                               f'{VZ1 - 0.08:.3f}, y {vy0} .. {vy1})')
        K.tp_holder(ctx, K.Frame(VX0, 0.0, -1.0, 0.0), c, 'A3 paper', pp['at'], pp['y'])     # u = VX0 - x, v = z
    else:
        K.tp_holder(ctx, fc, c, 'A3 paper', pp['at'], pp['y'])
    out['paper holder'] = dict(pp)

    # ---- the vanity in the north-east corner: floating walnut body, quartz top, one rectangular basin ----------
    # (body and top run back to the fluted tile's valleys, so the ribs die into them; the east end stands on the
    # east wall's tile)
    fv = K.Frame(0.0, ZV, 0.0, 1.0)                        # u = z - ZV, v = x
    y_bot, y_top0, y_top = S.V19_BED3_BATH_VANITY_Y
    v0, v1 = VX0, XE - 0.004
    depth = VZ1 - ZV
    bx, bw, bz0, bz1 = S.V19_BED3_BATH_BASIN
    uc, a, b = (bz0 + bz1) / 2 - ZV, (bz1 - bz0) / 2, bw / 2
    floating_vanity(ctx, fv, c, 'A3 vanity', v0, v1, depth, y_bot, 'quartz_white',
                    [(v0 + 0.006, v1 - 0.006, y_bot, y_top0 - 0.095)], top_y=y_top, top_t=y_top - y_top0,
                    holes=[(uc, bx, a, b)])
    K.undermount_bowl(ctx, fv, c, 'A3 basin', uc, bx, y_top0, a=a + 0.02, b=b + 0.02, depth=0.42)
    # the deck tap on the basin's axis, in the middle of the strip between the rib crests and the basin
    ut = (FD + uc - a) / 2
    K.deck_faucet(ctx, fv, c, 'A3 faucet', ut, bx, y_top, height=0.72, reach=0.44, r=0.035)
    mx, my, mw, mh = S.V19_BED3_BATH_MIRROR
    K.pill_mirror(ctx, fc, c, 'A3 mirror', mx, my, mw, mh)
    fe = K.Frame(XE, 0.0, -1.0, 0.0)                       # the east wall's tile: u = XE - x, v = z
    oz, oy = S.V19_BED3_BATH_OUTLET
    K.outlet(ctx, fe, c, 'A3 outlet', oz, oy)
    # on the top: two folded hand towels on the strip west of the basin, their long side front to back; the soap
    # on the strip east of it, by the wall, its pump pointing at the basin
    x, z = fv.w(uc, (v0 + bx - b) / 2)
    sage = K.towel_band_material('towel_sage', K.SAGE_TOWEL)
    K.folded_towel(ctx, c, 'A3 hand towel 0', x, y_top, z, 0.70, 0.42, 0.075, math.pi / 2, sage)
    K.folded_towel(ctx, c, 'A3 hand towel 1', x, y_top + 0.075, z, 0.68, 0.40, 0.075, math.pi / 2 + 0.03, sage)
    x, z = fv.w(FD + 0.32, (bx + b + v1) / 2)
    soap = K.bottle(ctx, c, 'A3 soap', x, y_top, z, r=0.09, h=0.5, mat=K.matte_material('bottle_white', (0.80, 0.79, 0.76), 0.5))
    head = ctx.coll(c).objects['A3 soap pump head']        # K.bottle points the pump's head along +x: turn it west
    head.location.x = 2 * soap.location.x - head.location.x
    out['vanity'] = {'x': r4(v0, v1), 'z': r4(ZV, ZV + depth), 'top y': (y_top0, y_top), 'basin centre x': bx,
                     'basin opening z': r4(bz0, bz1), 'tap z': round(ZV + ut, 3)}

    # ---- the bath towel on the south wall, between the shower's entry and the door -------------------------------
    fs = K.Frame(0.0, ZS, 0.0, -1.0)                       # the door wall's tile: u = ZS - z, v = -x
    b0, b1, by = S.V19_BED3_BATH_TOWEL_BAR
    u = K.towel_bar(ctx, fs, c, 'A3 towel bar', -(b1 - 0.03), -(b0 + 0.03), by)
    yb = by + 0.026 - 0.98
    K.draped(ctx, fs, c, 'A3 bath towel', u, u, -(b1 - 0.03) + 0.20, -(b0 + 0.03) - 0.20, by + 0.026, 1.10, 0.98,
             K.towel_band_material('towel_A3', K.SAGE_TOWEL, (yb + 0.16, yb + 0.30)), th=0.05, rc=0.026)

    # ---- ceiling: the exhaust grille over the open floor, one can over the rain head and one over the room ----------
    ex, ez = S.V19_BED3_BATH_EXHAUST
    K.exhaust_grille(ctx, c, 'A3 exhaust', ex, ez)
    for x, z in S.V19_BED3_BATH_CANS:
        lighting.can(ctx, x, z, coll=CL, watts=9.0, kelvin=CAN_K)

    # ---- checks on what was built: the toilet's place, nothing loose stands in a wall or in the door's swing --------
    bpy.context.view_layer.update()
    wb = [bbox(o) for o in wc]
    wx0, wx1 = min(q[0] for q in wb), max(q[1] for q in wb)
    wz0, wz1 = min(q[4] for q in wb), max(q[5] for q in wb)
    out['wc'] = {'centre line x': round(float(wx0 + wx1) / 2, 4), 'z': r4(wz0, wz1), 'length': round(length, 4)}
    if abs((wx0 + wx1) / 2 - TX) > 0.02 or abs(wz1 - S.V19_BED3_BATH_TOILET_FRONT_Z) > 0.04 or wz0 - ZC > 0.06:
        raise RuntimeError(f"the toilet is not at its drawn place: {out['wc']}")
    loose = re.compile(r'A3 (WC|vanity (carcass|top|front)|basin|faucet|mirror|soap|hand towel|bath towel|towel bar|paper|'
                       r'outlet|valve|rain|glass|channel|shower drain|exhaust)')
    leaf = S.V19_DOORS['D05']['staged']                    # the open leaf's plan box, with its lever's reach
    off = []
    for ob in ctx.coll(c).all_objects:
        if ob.type == 'MESH' and loose.match(ob.name):
            q = bbox(ob)
            if q[0] < X0 - 1e-3 or q[1] > X1 + 1e-3 or q[4] < Z0 - 1e-3 or q[5] > Z1 + 1e-3:
                off.append((ob.name, 'in a wall', [round(float(v), 3) for v in q]))
            elif q[1] > leaf[0] - 0.20 and q[0] < leaf[1] + 0.20 and q[5] > leaf[2] - 0.05 and q[2] < 6.6:
                off.append((ob.name, "in the door's swing", [round(float(v), 3) for v in q]))
    if off:
        raise RuntimeError(f'bath fixtures out of place: {off[:6]}')
    out['objects'] = len(ctx.coll(c).all_objects)
    return out
