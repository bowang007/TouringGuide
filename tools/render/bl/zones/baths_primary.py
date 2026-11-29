"""Primary ensuite (tour stop A0) of zone `baths`; see baths.py for the shared helpers.

Ninth round (2026-11-29, "v8 bath"), the owner: "use the design in the optionB pdf". The room is re-planned as the
architect's Option B draws it (sizes/optionB.pdf, sheet SKA005; binding numbers in bl/revision_spec.py, BATH_* and
PRIMARY_BATH_*), with the house's existing look re-arranged on that plan:

LAYOUT. The room is 9'-6" x 9'-5" (it grew 2'-3" north) and is entered only from the walk-in closet, through a
pocket door in its north wall (the suite's revision builds that wall, the east wall's extension and the door).
  * north-west corner - a freestanding oval tub, 2'-7" x 4'-10", under the new window W13 (4'-0" x 3'-0", sill
    4'-0"), with a floor-standing filler in brushed nickel on its room side. NEW.
  * south-west corner - the shower, 3'-0" x 4'-0": white tile on the west and south walls, frameless low-iron glass
    on the north side (one fixed panel) and the east side (a fixed return at the corner and the door, hinged on
    the south wall), the exposed nickel set on the south wall, the tiled niche in the west wall, a white mosaic
    floor behind flush stone thresholds, the sheet's centre drain.
  * east wall - the stacked stone, full length and height (it follows the vanity), with the timber beam across it;
    the floating oak slab with its two carved troughs from the north wall down (6'-5"), deck taps, the two
    oak-framed mirrors and an enamel lamp over each basin; the toilet in the south-east corner, tank to the stone,
    facing west.
  * north, south and west walls - the shell's white painted wall, floor to ceiling, with the 5 5/8in tile base.
  * no skylight (Option B draws none): the shell's ceiling is whole; the timber beam on it stays where it has
    been since the sixth round (north-south on x 5.88) and spans the room's new 9'-5" depth; four cans.
Kept from the seventh / sixth round: every material and fixture type (stone, beams, oak slab, mirrors, lamps, shower
set, glass, tile, floor, nickel fittings, shelf with its still life, towels, mat, basket, cactus).

Seventh round (2026-11-21), the owner: "The walls in primary bathroom, it's not coherent, some of the wall are
green, make it coherent be removing these green walls and set it to white". Every wall except the stone wall is
plain white: the shell's own painted wall (the house's `paint_wall`), full height, with a low white tile base at
the floor; the ceiling is the shell's white ceiling; the shower's tile, mosaic and stone trims are white.

Sixth round (2026-11-20): the room was laid out on the first sheet (SKA002: shower north-west, toilet south-west,
vanity and stone on the south wall, door at the east end of the north wall) and styled after
styles/primary bathroom wall style.jpg (rustic, warm, low saturation). The style stays; the layout is Option B's.

BUILT AFTER THE WARP, IN PLAN FEET. The other zone modules are written on the concept plan and carried onto the
architect's plan by bl/warp.py. This room has to sit on the sheet's numbers, and the warp moves loose fixtures in
clusters; so the room is fitted out by build_room(), which bl/revisions.primary_bath_fit_out calls after the warp
and after the revisions that prepare the architecture: the suite's walls and doors, bath_window (W13's opening,
frame and glass, the niche recess in the west wall) and primary_bath_skylight (which no longer cuts anything).
build_primary(), called with the other baths before the warp, only makes sure the collection exists. Everything
goes into collection zone_baths_primary as before.

Names matter to bake_web.py (README, "Web model contract"): wall finishes (stone, tile, tile base) carry
tg_class = 'wall'.
"""
import math
import re

import bpy

from .. import lighting
from .. import revision_spec as S
from . import baths_kit as K
from . import baths_primary_kit as Q
from . import baths_primary_mats as M
from .baths import CAN_K, T, ZONE

C = f'{ZONE}_primary'
X0, X1, Z0, Z1 = S.PRIMARY_BATH_CLEAR          # wall faces (structure): 0.225..9.725, 18.945..28.362
FL = 0.028                                     # top of the shell's floor slab
CEIL = 8.0                                     # the shell's white ceiling (no skin under it since the seventh round)
BASE_Y = 0.5                                   # top of the white tile base on the painted walls (5 5/8in above the floor)
XW, ZN, ZS = X0 + T, Z0 + T, Z1 - T            # faces of the tile on the west / south wall and of the tile base (T thick:
#                                                it covers the shell's 0.05 ft painted skirting); the painted walls' own
#                                                faces are X0, Z0, Z1
XSP = X1 - 0.06                                # the stone wall's mesh plane (mortar bed) on the EAST wall, in front of
#                                                the shell skirting
GX, GZ = S.BATH_SHOWER[1], S.BATH_SHOWER[2]    # centre lines of the shower's east and north glass (3.225, 24.362)
TILE_E = GX + 0.12                             # the shower tile runs this far east on the south wall (under the door's
#                                                hinge plates)
TILE_N = GZ - 0.05                             # ... and this far north on the west wall (under the glass channel)
TRIM = 0.012                                   # width of the white edge profile that ends the tile there
# the room's only door, the pocket door in the north wall: the suite's numbers when they are there, else Option B's
D0, D1 = getattr(S, 'SUITE_BATH_DOOR_X', S.BATH_OPTB_DOOR_X)
_DL = getattr(S, 'SUITE_BATH_DOOR_LINER', 0.03)
DL0, DL1 = D0 - _DL, D1 + _DL                  # outer edges of the door's jamb liners
DHEAD = getattr(S, 'SUITE_BATH_DOOR_HEAD', 6.67) + 0.06      # top of the head trim
THR = FL + 0.03                                # top of the shower's stone threshold
GY0, GY1 = THR + 0.02, 6.6                     # shower glass: bottom, top
BEAM_Y = (6.72, 7.32)                          # the wall beam
BEAM_D = 0.52                                  # ... and its depth from the stone's mesh plane
# v8 repair: the ceiling beam is NOT turned with the stone. DESIGN_V8: "floor and ceiling as now"; DELTA 1.8: "the
# timber wall beam goes with the stone, the ceiling beam is re-spanned over the 9'-5" room". It stays on the line it
# has had since the sixth round (north-south, x 5.631..6.131) and runs from the north wall to the south wall.
BEAM_X = 5.881                                 # the ceiling beam's centre line (as in the live build)
# v8 repair: the four cans. The room lost its skylight, its window glass went from 1.41 to 0.91 m2 and its floor grew
# by 31 %; with the lamps it had (9 W, 120 degree spots) it measured 0.85 to 1.0 stop darker than the bath of the live
# tour (render_panos.probe median 0.033 / 0.031 against 0.058) and read as an unlit room from the closet. The same
# four cans get a stronger, wider lamp: 26 W, 160 degrees (22 W measured 0.050 / 0.050 on the built model).
CAN_WATTS, CAN_BEAM = 26.0, 100.0              # lighting.can: spot size = 1.6 x beam (160 degrees)


def _wall(obs):
    """Mark wall-finish pieces for the web bake (class 'wall' whatever their size or name)."""
    for ob in obs if isinstance(obs, (list, tuple)) else [obs]:
        ob['tg_class'] = 'wall'
    return obs


def _skin(*a, **kw):
    return _wall(K.skin(*a, **kw))


def _box(*a, **kw):
    return _wall(K.box(*a, **kw))


# ------------------------------------------------------------------------------------ floor
def _floor(ctx):
    """The shell's floor slab (carried north with the room by bl/revisions.primary_bath_fit_out) gets the room's
    stone; the shower floor and its flush thresholds lie on it, with the sheet's centre drain."""
    stone = M.floor_stone((X0 + X1) / 2, (Z0 + Z1) / 2)
    n = 0
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and re.search(r'^\d+ Primary ensuite porcelain floor$', ob.name):
            if ob.data.users > 1:
                ob.data = ob.data.copy()
            if len(ob.data.materials):
                for i in range(len(ob.data.materials)):
                    ob.data.materials[i] = stone
            else:
                ob.data.materials.append(stone)
            n += 1
    e = 0.06                                   # half width of the threshold strips under the glass
    K.box(ctx, 'A0 shower floor', X0, GX - e, FL, FL + 0.012, GZ + e, Z1, M.shower_mosaic(), C)
    K.box(ctx, 'A0 shower threshold N', XW, GX + e, FL, THR, GZ - e, GZ + e, M.sill(), C, bevel=0.006)
    K.box(ctx, 'A0 shower threshold E', GX - e, GX + e, FL, THR, GZ + e, ZS, M.sill(), C, bevel=0.006)
    dx, dz = S.BATH_SHOWER_DRAIN
    Q.point_drain(ctx, C, 'A0 shower drain', dx, dz, FL + 0.012)
    return n


# ------------------------------------------------------------------------------------ walls
def _walls(ctx):
    """Shower: white tile, full height, on its west and south walls. East wall: the stacked stone. Every other wall
    is the shell's painted wall as it stands (the house's wall white, floor to ceiling): this room adds nothing to
    it but a low white tile base. The ceiling is the shell's white ceiling."""
    nz0, nz1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    tile = M.shower_tile(a0_ft=-(nz0 + nz1) / 2, floor_ft=FL)     # west wall: a vertical joint on the niche's centre line
    tile_s = M.shower_tile(a0_ft=-XW, floor_ft=FL, name='shower_tile_south')   # south wall: one 4 ft tile across the shower
    door = [(DL0, DL1, -1.0, DHEAD)]
    # --- shower: white tile, full height, on the south wall and the west wall (with the niche). On each wall the tile
    # runs a little past the glass line and ends on a white edge profile: on the south wall behind the door's hinges,
    # on the west wall under the glass channel
    _skin(ctx, 'A0 tile shower south', 'z', ZS, Z1, X0, TILE_E, FL, CEIL, tile_s, C)
    _skin(ctx, 'A0 tile shower west', 'x', X0, XW, TILE_N, ZS, FL, CEIL, tile, C, holes=[(nz0, nz1, ny0, ny1)])
    _box(ctx, 'A0 tile shower edge trim', TILE_E, TILE_E + TRIM, FL, CEIL, ZS - 0.004, Z1, 'paint_trim', C)
    _box(ctx, 'A0 tile shower edge trim W', X0, XW + 0.004, FL, CEIL, TILE_N - TRIM, TILE_N, 'paint_trim', C)
    # niche lining: tiled back, sides and head, a stone sill a little proud of the wall
    xb = X0 - dep                              # the recess's back (shell)
    lt = 0.02
    _box(ctx, 'A0 tile niche back', xb, xb + lt, ny0, ny1, nz0, nz1, tile, C)
    _box(ctx, 'A0 tile niche side N', xb + lt, XW, ny0 + 0.035, ny1 - lt, nz0, nz0 + lt, tile, C)
    _box(ctx, 'A0 tile niche side S', xb + lt, XW, ny0 + 0.035, ny1 - lt, nz1 - lt, nz1, tile, C)
    _box(ctx, 'A0 tile niche head', xb + lt, XW, ny1 - lt, ny1, nz0, nz1, tile, C)
    _box(ctx, 'A0 tile niche sill', xb + lt, XW + 0.012, ny0, ny0 + 0.035, nz0, nz1, M.sill(), C, bevel=0.004)
    # --- the painted walls' base: the shower's white tile, BASE_Y high and as thick as the tile (flush with it; it
    # covers the shell's painted skirting): the north wall from the west corner to the door's liner and from the
    # liner to the stone, the west wall from the north corner to the shower's edge trim (behind the tub), the south
    # wall from the shower's edge trim to the stone
    _skin(ctx, 'A0 tile base north', 'z', Z0, ZN, X0, XSP, FL, BASE_Y, tile, C, holes=door)
    _skin(ctx, 'A0 tile base west', 'x', X0, XW, ZN, TILE_N - TRIM, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base south', 'z', ZS, Z1, TILE_E + TRIM, XSP, FL, BASE_Y, tile_s, C)
    # --- east wall: stacked stone, full length and height: a dense grid (~1cm) the material displaces in world
    # space; its ends stand a hair inside the painted north and south walls
    z0, z1 = Z0 - 0.01, Z1 + 0.01
    nz = int(round((z1 - z0) / 0.034))
    ny = int(round((CEIL - FL) / 0.034))
    _wall(Q.grid_wall_x(ctx, 'A0 tile east stone', XSP, z0, z1, FL, CEIL, nz, ny, M.stone(), C, facing=-1))


# ------------------------------------------------------------------------------------ shower
def _shower(ctx):
    ni = M.nickel()
    t = 0.0155                                 # half the glass thickness
    # north side: one fixed panel from the channel on the west wall's tile to the corner
    Q.glass_panel(ctx, C, 'A0 shower glass north', (XW + 0.03, GZ), (GX - t - 0.004, GZ), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel north', (XW + 0.02, GZ), (GX - 0.04, GZ), THR)
    K.box(ctx, 'A0 shower channel wall', XW, XW + 0.065, THR, GY1, GZ - 0.0375, GZ + 0.0375, ni, C, bevel=0.006)
    # east side: a fixed return that closes the corner, then the door, hinged on the south wall
    zr = GZ + 1.66
    Q.glass_panel(ctx, C, 'A0 shower glass return', (GX, GZ - t), (GX, zr), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel return', (GX, GZ - 0.0375), (GX, zr + 0.01), THR)
    Q.glass_panel(ctx, C, 'A0 shower glass door', (GX, zr + 0.02), (GX, ZS - 0.05), GY0 + 0.02, GY1)
    for i, yy in enumerate((GY0 + 0.95, GY1 - 0.95)):
        Q.clamp(ctx, C, f'A0 shower hinge {i}', GX, yy, ZS - 0.11, 'z', size=(0.24, 0.26, 0.09))
        K.box(ctx, f'A0 shower hinge {i} plate', GX - 0.1, GX + 0.1, yy - 0.16, yy + 0.16, ZS - 0.018, ZS, ni, C, bevel=0.006)
        Q.clamp(ctx, C, f'A0 shower corner clamp {i}', GX - 0.04, yy, GZ + 0.04, 'x', size=(0.085, 0.12, 0.085))
    # pull: a bar on each face of the door, on two posts through the glass, at its free (north) edge
    zp = zr + 0.28
    for dx in (-0.1, 0.1):
        ctx.cylinder('A0 shower door pull', (GX + dx, 3.7, zp), 0.026, 1.1, ni, C, verts=24)
    for yy in (3.3, 4.1):
        ctx.cylinder('A0 shower door pull post', (GX, yy, zp), 0.016, 0.2, ni, C, verts=16, axis='X')
    # exposed nickel set on the south wall, centred on the shower's width; the rain head over the middle of the
    # floor's south half, the hand shower on its riser
    fs = K.Frame(0.0, ZS, 0.0, -1.0)           # the south wall's tile face: u = ZS - z, v = -x
    Q.exposed_shower(ctx, fs, C, 'A0 shower set', -(X0 + GX) / 2, y_valve=3.6, y_top=6.72, reach=1.31,
                     head_r=0.36, hand_y=4.55)
    # the niche's bottles (its sill top is the shelf)
    nz0, nz1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    ys, xc = ny0 + 0.035, X0 - dep / 2 + 0.035
    Q.bottle(ctx, C, 'A0 niche bottle 0', xc, ys, nz0 + 0.3, 0.085, 0.56, M.flat('stoneware', '#d9d2c2', 0.45), neck=0.36,
             stopper=ni)
    Q.bottle(ctx, C, 'A0 niche bottle 1', xc + 0.01, ys, nz0 + 0.56, 0.075, 0.48, M.flat('amber', '#3a1c08', 0.1), neck=0.4,
             stopper=ni)
    K.box(ctx, 'A0 niche soap', xc - 0.07, xc + 0.08, ys, ys + 0.07, nz1 - 0.48, nz1 - 0.2, M.flat('soap', '#e6dcc6', 0.6), C,
          bevel=0.025)


# ------------------------------------------------------------------------------------ tub
def _tub(ctx):
    """North-west corner, under the window: the freestanding oval tub of sheet SKA005 and its floor-standing filler
    on the room side, on the tub's (and the window's) centre line."""
    parts, yb = Q.freestanding_tub(ctx, C, 'A0 tub', *S.BATH_TUB, FL, S.BATH_TUB_RIM_Y, S.BATH_TUB_BASIN)
    fx, fz = S.BATH_TUB_FILLER
    Q.tub_filler(ctx, C, 'A0 tub filler', fx, fz, FL)
    return yb


# ------------------------------------------------------------------------------------ vanity wall
def _vanity(ctx):
    """East wall: the floating oak slab with two carved troughs, deck taps, oak-framed mirrors on the stone, the
    timber beam above them with two enamel lamps, and what stands on and under the slab."""
    vx0, _, vz0, vz1 = S.BATH_VANITY
    vz0 = max(vz0, Z0)                         # the slab's north end meets the painted north wall
    yb, yt = 2.38, 2.83                        # 5.4in thick, top at 34in
    oak = M.oak()
    fv = K.Frame(XSP, 0.0, -1.0, 0.0)          # the stone's mesh plane: u = XSP - x, v = z
    top = K.fbox(ctx, fv, 'A0 vanity top', -0.008, XSP - vx0, vz0, vz1, yb, yt, oak, C)
    xf = XSP - M.stone_relief_ft(1.0)          # the proudest stones' faces
    a, b, bd = 0.46, 0.62, 0.36                # basins 14.9 x 11in, 4.3in deep
    xc = (vx0 + xf) / 2 - 0.05                 # basins a little forward of the middle: the taps stand behind them
    zb = S.BATH_BASINS_Z
    for i, zz in enumerate(zb):
        cut = K.sink_cutter(ctx, fv, C, f'A0 vanity cutter {i}', XSP - xc, zz, yt - bd, yt + 0.12, a, b, 9)
        K.bool_cut(top, cut)
        K.fcyl(ctx, fv, f'A0 basin {i} drain', XSP - xc, zz, yt - bd + 0.004, 0.065, 0.008, 'y', M.nickel(), C, verts=40)
        Q.deck_tap(ctx, fv, C, f'A0 tap {i}', XSP - (xf - 0.13), zz, yt, lever=1 if i else -1)
    ctx.add_bevel(top, 0.012, 3)
    # mirrors, hung on the stone (their backs touch the proudest stones)
    fm = K.Frame(xf - 0.006, 0.0, -1.0, 0.0)
    for i, zz in enumerate(zb):
        Q.wood_mirror(ctx, fm, C, f'A0 mirror {i}', zz - 1.0, zz + 1.0, 3.85, 6.35)
    # the beam across the wall above the mirrors, let into the stone; a lamp over each basin on its face
    xb = XSP + 0.01 - BEAM_D / 2
    Q.hewn_beam(ctx, 'A0 wall beam', 'z', Z0 - 0.02, Z1 + 0.02, xb, BEAM_Y[0], BEAM_Y[1], BEAM_D, M.beam(), C, seed=1.3)
    fl = K.Frame(xb - BEAM_D / 2 + 0.01, 0.0, -1.0, 0.0)
    for i, zz in enumerate(zb):
        Q.enamel_lamp(ctx, fl, C, f'A0 lamp {i}', zz, (BEAM_Y[0] + BEAM_Y[1]) / 2)
    # on the slab, between the basins: a barrel cactus in a galvanised bucket, two folded striped hand towels, soap
    zm = (zb[0] + zb[1]) / 2
    Q.bucket(ctx, C, 'A0 cactus pot', xf - 0.36, yt, zm + 0.35, 0.25, 0.40, M.galvanised())
    Q.revolve(ctx, 'A0 cactus soil', [(0.225, 0.345), (0.02, 0.355)], xf - 0.36, yt, zm + 0.35, M.flat('soil', '#3a2e24', 0.95), C,
              seg=32, cap0=False, cap1=True)
    Q.barrel_cactus(ctx, C, 'A0 cactus', xf - 0.36, yt + 0.33, zm + 0.35, 0.2, 0.78)
    st = M.striped('striped_hand', base='#cfc4a8', stripe='#4a4a40', pitch_in=1.25, duty=0.3, axis='y')
    K.folded_towel(ctx, C, 'A0 hand towel 0', xc + 0.02, yt, zm - 0.5, 0.62, 0.5, 0.06, math.pi / 2, st)
    K.folded_towel(ctx, C, 'A0 hand towel 1', xc + 0.02, yt + 0.06, zm - 0.5, 0.6, 0.48, 0.06, math.pi / 2 + 0.04, st)
    K.bottle(ctx, C, 'A0 soap', xf - 0.2, yt, zb[0] + b + 0.22, r=0.1, h=0.5, mat=M.flat('amber', '#3a1c08', 0.1))
    for nm in ('A0 soap pump', 'A0 soap pump head'):         # nickel pump to match the fittings
        ob = bpy.data.objects.get(nm)
        if ob is not None and len(ob.data.materials):
            ob.data.materials[0] = M.nickel()
    # seagrass basket with rolled towels under the slab
    bx, bz = xc + 0.05, zb[1] - 0.9
    K.asset_prop(ctx, C, 'wicker_basket_01', bx, FL, bz, rot=math.pi / 2, height=0.5, name='A0 basket')
    terry = K.towel_band_material('primary_towel_white', K.WHITE_TOWEL)
    for i, (dz, dy) in enumerate(((-0.315, 0.0), (0.0, 0.0), (0.315, 0.0), (-0.1575, 0.268), (0.1575, 0.268))):
        tw = ctx.cylinder(f'A0 basket towel {i}', (bx, FL + 0.216 + dy, bz + dz), 0.155, 0.66, None, C, verts=32, axis='X')
        tw.data.materials.append(terry)
        ctx.add_bevel(tw, 0.035, 2)
    # fringed woven mat in front of the vanity, its length along the wall
    mz0, mz1, mx0, mx1 = zm - 1.7, zm + 1.7, vx0 - 2.05, vx0 - 0.15
    K.box(ctx, 'A0 rug woven', mx0, mx1, FL, FL + 0.03, mz0, mz1, M.jute('z'), C, bevel=0.01)
    Q.fringe(ctx, C, 'A0 rug fringe N', mz0 + 0.01, mx0 + 0.02, mx1 - 0.02, FL + 0.012, -1, seed=1.0, axis='z')
    Q.fringe(ctx, C, 'A0 rug fringe S', mz1 - 0.01, mx0 + 0.02, mx1 - 0.02, FL + 0.012, 1, seed=4.0, axis='z')
    return xf


def _toilet(ctx, xf):
    """South-east corner: a floor-standing one-piece WC, its tank to the stone, facing west; paper on the south
    wall beside it."""
    fw = K.Frame(xf - 0.02, S.BATH_TOILET_Z, -1.0, 0.0)      # u = out of the stone (west), v = z - centre line
    K.skirted_wc(ctx, fw, C, 'A0 WC', floor=FL, length=2.15)      # compact, 2'-2" from the stone
    fss = K.Frame(0.0, Z1, 0.0, -1.0)          # the painted south wall: u = Z1 - z, v = -x
    Q.tp_holder(ctx, fss, C, 'A0 paper', -8.15, 2.2)


def _shelf(ctx):
    """North wall, on the painted wall over the tub's north end (west of the door pocket, which carries nothing): a
    reclaimed-timber shelf on forged iron brackets with a small still life (stoneware and glass bottles, a framed
    botanical print, a trailing succulent)."""
    zp = Z0                                    # the painted wall's face
    fp = K.Frame(0.0, zp, 0.0, 1.0)            # u = z - zp, v = x
    px0 = S.BATH_OPTB_POCKET_X[0]
    ys, x1, dep, th = 4.75, px0 - 0.15, 0.55, 0.14       # the shelf ends 0.15 ft short of the pocket
    x0 = x1 - 1.62
    K.fbox(ctx, fp, 'A0 shelf timber', 0.0, dep, x0, x1, ys, ys + th, M.timber(), C, bevel=0.012)
    for i, xx in enumerate((x0 + 0.3, x1 - 0.3)):
        Q.iron_bracket(ctx, fp, C, f'A0 shelf bracket {i}', xx, ys, depth=0.46, drop=0.44)
    y = ys + th
    ware = M.flat('stoneware', '#d9d2c2', 0.45)
    # laid out from the east end toward the corner: the plant trails at the west end, by the window
    Q.bottle(ctx, C, 'A0 shelf flagon', x1 - 0.2, y, zp + 0.27, 0.095, 0.5, ware, neck=0.34)
    Q.revolve(ctx, 'A0 shelf flagon glaze', [(0.0955, 0.31), (0.087, 0.335), (0.04, 0.385), (0.0335, 0.40), (0.0335, 0.475)],
              x1 - 0.2, y, zp + 0.27, M.flat('ochre_glaze', '#8a6234', 0.25), C, seg=32, cap0=False, cap1=False)
    Q.bottle(ctx, C, 'A0 shelf bottle green', x1 - 0.42, y, zp + 0.36, 0.055, 0.36, M.flat('green_glass', '#2f4a3c', 0.08), neck=0.45)
    w, h, lean = 0.5, 0.66, 7.0
    Q.framed_print(ctx, C, 'A0 shelf print', x1 - 0.78, y, zp + 0.05 + h * math.sin(math.radians(lean)) + 0.012, w, h, lean, 'south')
    Q.jar(ctx, C, 'A0 shelf jar', x1 - 1.08, y, zp + 0.38, 0.075, 0.2, ware)
    Q.bottle(ctx, C, 'A0 shelf bottle amber', x1 - 1.2, y, zp + 0.22, 0.07, 0.6, M.flat('amber', '#3a1c08', 0.1), neck=0.42,
             stopper=M.flat('cork', '#9c7a52', 0.9))
    Q.trailing_plant(ctx, C, 'A0 shelf trailing plant', x0 + 0.2, y, zp + 0.3, heading=math.pi / 2 + 0.25, fan=(-1.0, 1.25))


def _walls_fittings(ctx):
    """South wall: a nickel towel bar with a striped bath towel between the shower door and the toilet (clear of the
    door's swing). North wall, east of the door (the solid part, not over the pocket): the light switch beside the
    door and an outlet above the vanity's end."""
    fss = K.Frame(0.0, Z1, 0.0, -1.0)          # the painted south wall: u = Z1 - z, v = -x
    yb = 4.45
    u, rb = Q.towel_bar(ctx, fss, C, 'A0 towel bar', -7.30, -5.65, yb)
    K.draped(ctx, fss, C, 'A0 bath towel', u, u, -7.13, -5.82, yb + rb, 1.55, 1.95,
             M.striped('striped_bath', base='#a79d7e', stripe='#3c3b33', pitch_in=1.6, duty=0.34, axis='z'), th=0.055, rc=rb)
    fn = K.Frame(0.0, Z0, 0.0, 1.0)            # the painted north wall: u = z - Z0, v = x
    xs = DL1 + 0.25
    K.fbox(ctx, fn, 'A0 switch plate', 0.0, 0.018, xs - 0.19, xs + 0.19, 4.0, 4.38, 'paint_trim', C, bevel=0.006)
    for k in (-1, 1):
        K.fbox(ctx, fn, f'A0 switch rocker {k}', 0.018, 0.026, xs + k * 0.085 - 0.05, xs + k * 0.085 + 0.05, 4.08, 4.30,
               K.CERAMIC, C, bevel=0.004)
    K.outlet(ctx, fn, C, 'A0 outlet', 8.85, 4.2)


def _ceiling(ctx):
    """One hewn beam on the shell's white ceiling, north-south where it has been since the sixth round, from the
    door's wall to the south wall (its ends and its top stand a little inside the walls and the ceiling slab); four
    cans in a square about the room's middle, the fan grille between the two south ones."""
    # v8 repair: north-south on the live build's line, re-spanned over the 9'-5" room (was turned east-west)
    Q.hewn_beam(ctx, 'A0 ceiling beam', 'z', Z0 - 0.02, Z1 + 0.02, BEAM_X, 7.50, CEIL + 0.03, 0.46, M.beam(), C, seed=4.1)
    cans = [(2.6, 21.3), (7.35, 21.3), (2.6, 26.1), (7.35, 26.1)]
    for x, z in cans:
        lighting.can(ctx, x, z, ceil=CEIL, coll=f'{ZONE}_lights', watts=CAN_WATTS, kelvin=CAN_K, beam_deg=CAN_BEAM)   # v8 repair
    K.exhaust_grille(ctx, C, 'A0 exhaust', 4.975, 26.1, ceil=CEIL)
    return len(cans)


# ------------------------------------------------------------------------------- entry points
def build_primary(ctx):
    """Called by baths.build() with the other baths, before the warp. The room itself is built by build_room()
    after the warp (see the module docstring); here only its collection is made, which is also the mark that
    tells bl/revisions.primary_bath_fit_out that the baths zone was asked for."""
    ctx.coll(C, ZONE)
    return None


def build_room(ctx):
    """Fit out the primary bath on the built model, in plan feet (called by bl/revisions.primary_bath_fit_out)."""
    ctx.coll(C, ZONE)
    out = {'floor slabs restyled': _floor(ctx)}
    _walls(ctx)
    _shower(ctx)
    out['tub bottom y'] = round(_tub(ctx), 3)
    xf = _vanity(ctx)
    _toilet(ctx, xf)
    _shelf(ctx)
    _walls_fittings(ctx)
    out['cans'] = _ceiling(ctx)
    out['objects'] = len(ctx.coll(C).all_objects)
    out['stone face x'] = round(xf, 3)
    return out
