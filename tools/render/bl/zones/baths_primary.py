"""Primary ensuite (tour stop A0) of zone `baths`; see baths.py for the shared helpers.

Eleventh round (2026-11-30 afternoon, "v10 bath"), the owner: "when we enter the primary bath, the left most one is
shower, the right most one is bath tub, and in between we have toilet ... put the shower and the bathtub vertically"
(left as one walks in = east). ONLY the shower, the toilet and the tub and what hangs on them are re-laid, in a row on
the SOUTH wall (numbers: bl/revision_spec.py, the constants marked "v10 bath"); the room, its door, the vanity wall
with stone, beam, mirrors and lamps, the linen niche, the window, the skylight, the ceiling beam, the four cans and
the fan grille, the towel bar under the window, the vanity's mat, switch and outlet are the tenth round's:
  * south-east corner - the SHOWER, 3'-0" x 5'-0", its long side on the east wall (x 6.725..9.725, z 23.362..28.362):
    white tile on the east and south walls, frameless low-iron glass on the west side (one fixed panel) and on the
    north side (a short fixed strip at the corner and the 2'-4" door, hinged on the east wall's tile, facing the
    room's door; it opens outward, north), the exposed nickel set on the east wall centred on the shower's length,
    the rain head over the centre drain, the tiled niche in the south wall (a real recess: _niche_recess), the white
    mosaic floor behind flush stone thresholds. Two robe hooks on the east wall beside the door, a mat before it.
  * south wall, middle - the TOILET, tank on the wall, facing north, centre line x 4.80 (midway between the tub's rim
    and the shower's glass), the paper stand on its west side, the shelf with its still life over it.
  * south-west corner - the full-size freestanding oval TUB of the ninth round, 2'-7" x 4'-10", long axis
    north-south, under the south part of the window; the floor-standing filler on its east side, north of the
    toilet's clear floor space.
  * where the tenth round's shower (south-west), compact tub (south-east) and toilet (east wall) stood: the room's
    stone floor, the painted wall and the white tile base; the west wall is whole again (no niche).
The LAYOUT paragraph below is the tenth round's; its vanity wall, niche, window, beam and lights still hold.

Tenth round (2026-11-30, "v9 bath"), the owner's hand-marked plan sizes/newOptionB.jpg ("update the floor plan based on
that image ... pay more attention to the primary bath and the walkin closet part"; scope: what the owner drew by hand).
The room keeps its walls (9'-6" x 9'-5") and the house's look and is re-laid on the owner's sketch (binding numbers in
bl/revision_spec.py, BATH_* and PRIMARY_BATH_*; every one from the reconciled reading of the image):

LAYOUT. The room is entered from the vestibule through a hinged door at the east end of its north wall (the suite's
revision builds that wall, the door and the hall face; the door swings into the vestibule).
  * north wall - the stacked stone (it follows the vanity: the owner's rule since the sixth round), full height, from
    the west wall to a white stop at the door's frame, with the timber beam across it; the floating oak slab with
    its two carved troughs from the west wall (6'-5" x 1'-9"), deck taps, the two oak-framed mirrors and an enamel
    lamp over each basin.
  * east wall - white. At its north end the open LINEN NICHE, the former hall closet (x 9.725..11.308,
    z 18.945..20.835; bl/revisions._bath_linen_niche takes the wall out and builds its head at 6'-8"): the closet's
    four white shelves on cleats, folded towels, the bath's floor and tile base carried in. South of it the toilet,
    tank on the wall, facing west, centre line z 23.80, with the shelf and its still life over it.
  * south-west corner - the shower, 5'-0" x 3'-0", its long side on the south wall: white tile on the west and south
    walls, frameless low-iron glass on the north side (the door at the west end, hinged on the west wall, and a
    fixed panel to the corner) and on the east side (one fixed panel), the exposed nickel set on the south wall,
    the tiled niche in the west wall, a white mosaic floor behind flush stone thresholds, a centre drain.
  * south-east corner - a compact freestanding oval tub, 4'-0" x 2'-4", long axis east-west, with the
    floor-standing nickel filler on its north side.
  * west wall - window W13 (the same 4'-0" x 3'-0" unit, bl/revisions.bath_window) at z 20.85..24.85, the towel bar
    under it; the skylight beside it (2'-0" x 3'-6" at x 0.725..2.725, z 21.05..24.55) is the skylights' revision:
    every ceiling light and the lamps stay 1 ft clear of its well.
  * the ceiling beam stays where it has been since the sixth round (north-south on x 5.88); four cans, the fan
    grille by the toilet.
Kept from the ninth / seventh / sixth round: every material and fixture type (stone, beams, oak slab, mirrors, lamps,
shower set, glass, tile, floor, nickel fittings, shelf with its still life, towels, mat, basket, cactus).

Ninth round (2026-11-29, "v8 bath"), the owner: "use the design in the optionB pdf": the room became 9'-6" x 9'-5" and
was laid out as Option B draws it (tub north-west under the window, shower 3'-0" x 4'-0" south-west, vanity and stone
on the east wall, toilet south-east, entered through a pocket door from the closet). The owner's sketch replaces that
layout; the walls' sizes stay.

Seventh round (2026-11-21), the owner: "The walls in primary bathroom, it's not coherent, some of the wall are
green, make it coherent be removing these green walls and set it to white". Every wall except the stone wall is
plain white: the shell's own painted wall (the house's `paint_wall`), full height, with a low white tile base at
the floor; the ceiling is the shell's white ceiling; the shower's tile, mosaic and stone trims are white.

Sixth round (2026-11-20): the room was laid out on the first sheet (SKA002) and styled after
styles/primary bathroom wall style.jpg (rustic, warm, low saturation). The style stays.

BUILT AFTER THE WARP, IN PLAN FEET. The other zone modules are written on the concept plan and carried onto the
architect's plan by bl/warp.py. This room has to sit on the sheet's numbers, and the warp moves loose fixtures in
clusters; so the room is fitted out by build_room(), which bl/revisions.primary_bath_fit_out calls after the warp
and after the revisions that prepare the architecture: the suite's walls and doors, bath_window (W13's opening,
frame and glass, the niche recess in the west wall), the skylights and _bath_linen_niche. build_primary(), called
with the other baths before the warp, only makes sure the collection exists. Everything goes into collection
zone_baths_primary as before.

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
XW, XE, ZN, ZS = X0 + T, X1 - T, Z0 + T, Z1 - T      # faces of the tile on the west / south wall and of the tile base
#                                                (T thick: it covers the shell's 0.05 ft painted skirting); the painted
#                                                walls' own faces are X0, X1, Z0, Z1
ZSP = Z0 + 0.06                                # the stone wall's mesh plane (mortar bed) on the NORTH wall, in front of
#                                                the shell skirting
GX, GZ = S.BATH_SHOWER[0], S.BATH_SHOWER[2]    # v10 bath: centre lines of the shower's WEST and north glass (6.725, 23.362)
TILE_W = GX - 0.05                             # v10 bath: the shower tile runs this far west on the south wall (under the
#                                                wall channel of the west glass)
TILE_N = GZ - 0.12                             # ... and this far north on the EAST wall (under the door's hinge plates)
TRIM = 0.012                                   # width of the white edge profile that ends the tile there
# the room's door (the suite's): the hinged door from the vestibule in the north wall. Its clear opening as DESIGN_V9
# gives it; build_room() reads the outer edges of its jamb liners off the built model (_door_frame)
D0, D1 = S.BATH_FIT_DOOR_X
DF = list(S.BATH_FIT_DOOR_FRAME)               # outer edges of the door's jamb liners (west, east)
STOP_W, STOP_D = 0.06, 0.17                    # the white stop that ends the stone beside the door's frame: width, depth
#                                                off the wall (the proudest stones stand 0.153 off it)
# the open linen niche in the east wall (bl/revisions._bath_linen_niche prepares the walls, the head and the floor)
NX0, NX1, NZ0, NZ1 = S.BATH_LINEN_NICHE
NHEAD = S.BATH_LINEN_NICHE_HEAD
NICHE_FRONT = 0.14                             # the shelves' front edge stands this far behind the wall's bath face
THR = FL + 0.03                                # top of the shower's stone threshold
GY0, GY1 = THR + 0.02, 6.6                     # shower glass: bottom, top
BEAM_Y = (6.72, 7.32)                          # the wall beam
BEAM_D = 0.52                                  # ... its depth
BEAM_BACK = 0.03                               # ... and how far its back stands behind the stone's mesh plane (let into
#                                                the mortar bed; 0.01 until the ninth round: the lamps stand 1.015 ft
#                                                clear of the skylight's well with 0.03)
# v8 repair: the ceiling beam is NOT turned with the stone. It stays on the line it has had since the sixth round
# (north-south, x 5.631..6.131) and runs from the north wall to the south wall.
BEAM_X = 5.881                                 # the ceiling beam's centre line (as in the live build)
# v8 repair: the four cans carry a stronger, wider lamp than the other baths' (26 W, 160 degrees) since the ninth
# round, when the room had no skylight. Left as it is in the tenth round (lights are re-placed, not changed).
CAN_WATTS, CAN_BEAM = 26.0, 100.0              # lighting.can: spot size = 1.6 x beam (160 degrees)
# v10 bath: two robe hooks on the east wall between the linen niche and the shower door (z, height), and the mat
# before the shower door (width along the door, depth)
# v10 repair (R1): the hook nearer the shower stood 0.77 ft from the door's hinge line and stopped the leaf at 81
# degrees; the pair now hangs at z 21.35 / 21.95 (the north one 0.5 ft past the linen niche), the leaf opens 85
HOOKS_Z, HOOKS_Y = (21.35, 21.95), 5.6
MAT_W, MAT_D = 2.0, 1.35


def _wall(obs):
    """Mark wall-finish pieces for the web bake (class 'wall' whatever their size or name)."""
    for ob in obs if isinstance(obs, (list, tuple)) else [obs]:
        ob['tg_class'] = 'wall'
    return obs


def _skin(*a, **kw):
    return _wall(K.skin(*a, **kw))


def _box(*a, **kw):
    return _wall(K.box(*a, **kw))


def _door_frame():
    """Outer edges (x) of the bath door's frame on the bath face of the north wall, read off the built model: the
    painted jamb pieces of collection `openings` that stand at the opening D0..D1 from the floor to the head and
    reach the wall's bath face. Returns (west edge, east edge, where the numbers come from); the spec's numbers
    (revision_spec.BATH_FIT_DOOR_FRAME) where the door is not there."""
    from ..revisions import bbox
    lo, hi = [], []
    col = bpy.data.collections.get('openings')
    for ob in (col.all_objects if col else ()):
        if ob.type != 'MESH' or not len(ob.data.vertices):
            continue
        b = bbox(ob)
        if b[2] > 0.3 or b[3] < 6.0 or b[5] < Z0 - 0.01 or b[4] > Z0 + 0.2:
            continue                             # not a floor-to-head piece that reaches the bath face
        if D0 - 0.6 < b[0] and b[1] < D0 + 0.12:
            lo.append(b[0])
        elif D1 - 0.12 < b[0] and b[1] < D1 + 0.6:
            hi.append(b[1])
    if lo and hi:
        return round(float(min(lo)), 4), round(float(max(hi)), 4), 'the built door frame'
    return S.BATH_FIT_DOOR_FRAME[0], S.BATH_FIT_DOOR_FRAME[1], 'revision_spec (no door frame found at the opening)'


# ------------------------------------------------------------------------------------ floor
def _floor(ctx):
    """The shell's floor slab (carried north with the room by bl/revisions.primary_bath_fit_out) and its copy in the
    linen niche get the room's stone; the shower floor and its flush thresholds lie on it, with a centre drain."""
    stone = M.floor_stone((X0 + X1) / 2, (Z0 + Z1) / 2)
    n = 0
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and re.search(r'^(\d+ )?Primary ensuite porcelain floor( — linen niche)?$', ob.name):
            if ob.data.users > 1:
                ob.data = ob.data.copy()
            if len(ob.data.materials):
                for i in range(len(ob.data.materials)):
                    ob.data.materials[i] = stone
            else:
                ob.data.materials.append(stone)
            n += 1
    e = 0.06                                   # half width of the threshold strips under the glass
    # v10 bath: the shower is in the south-east corner (the mosaic runs under the tile of the east and south walls)
    K.box(ctx, 'A0 shower floor', GX + e, X1, FL, FL + 0.012, GZ + e, Z1, M.shower_mosaic(), C)
    K.box(ctx, 'A0 shower threshold N', GX - e, XE, FL, THR, GZ - e, GZ + e, M.sill(), C, bevel=0.006)
    K.box(ctx, 'A0 shower threshold W', GX - e, GX + e, FL, THR, GZ + e, ZS, M.sill(), C, bevel=0.006)
    dx, dz = S.BATH_SHOWER_DRAIN
    Q.point_drain(ctx, C, 'A0 shower drain', dx, dz, FL + 0.012)
    return n


# ------------------------------------------------------------------------------------ walls
def _niche_recess():
    """v10 bath. The shower niche (revision_spec.BATH_SHOWER_NICHE) is a real recess in the bath face of the SOUTH
    wall (shell piece `Old front wall below ensuite`, 0.36 ft thick, the wall to Bedroom 4), inside the shower in
    the south-east corner. The piece is split round it as bl/revisions.bath_window split the west wall until the
    tenth round: west of the niche (the piece that keeps the name), east of it, below, above, and a 0.11 ft back
    toward Bedroom 4 (copies: same paint, same `scene_index`). Bedroom 4's face of the wall stays one plane."""
    from ..revisions import COLL_SHELL, _like, bbox, find, move_face
    nx0, nx1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    nm = 'Old front wall below ensuite'
    obs = [o for o in find(rf'^\d+ {nm}$', COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
    if len(obs) != 1:
        return f'FAILED: {len(obs)} shell pieces "{nm}", expected 1'
    wall = obs[0]
    b = bbox(wall)
    if not (b[0] < nx0 - 0.3 and b[1] > nx1 + 0.3 and abs(b[4] - Z1) < 0.01 and b[5] - b[4] > dep + 0.1
            and b[2] < ny0 - 0.3 and b[3] > ny1 + 0.3):
        return f'FAILED: the south wall does not take the niche: {[round(float(v), 3) for v in b]}'
    _like(wall, f'{nm} (east of the shower niche)', nx1, b[1], b[2], b[3], b[4], b[5])
    _like(wall, f'{nm} (below the shower niche)', nx0, nx1, b[2], ny0, b[4], b[5])
    _like(wall, f'{nm} (above the shower niche)', nx0, nx1, ny1, b[3], b[4], b[5])
    _like(wall, f'{nm} (behind the shower niche)', nx0, nx1, ny0, ny1, b[4] + dep, b[5])
    move_face(wall, 'x', b[1], nx0)
    bpy.context.view_layer.update()
    return [nx0, nx1, ny0, ny1, round(float(b[4] + dep), 3)]


def _walls(ctx):
    """Shower: white tile, full height, on its east and south walls. North wall: the stacked stone, from the west
    wall to the stop at the door's frame. Every other wall is the shell's painted wall as it stands (the house's
    wall white, floor to ceiling): this room adds nothing to it but a low white tile base, which runs on round the
    linen niche. The ceiling is the shell's white ceiling."""
    nx0, nx1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    # the tile base's material is the tenth round's, joints where they were (a vertical joint at z 26.862 on the west
    # wall: the centre line of that round's niche)
    vz0, vz1 = S.BATH_SHOWER_NICHE_V9[:2]
    tile = M.shower_tile(a0_ft=-(vz0 + vz1) / 2, floor_ft=FL)
    tile_s = M.shower_tile(a0_ft=-2.725, floor_ft=FL, name='shower_tile_south')   # south wall, as in the tenth round: its
    #                                    joints fall at x 2.725 and 6.725, so the shower's 3 ft is ONE tile wide, the
    #                                    joint standing behind the west glass's wall channel
    tile_e = M.shower_tile(a0_ft=(GZ + Z1) / 2, floor_ft=FL, name='shower_tile_east')     # v10 bath. East wall: one joint,
    #                                    on the centre line of the shower's length (the set's riser, the drain)
    # --- shower (v10 bath): white tile, full height, on the south wall (with the niche) and the east wall. On each
    # wall the tile runs a little past the glass line and ends on a white edge profile: on the south wall behind the
    # west glass's wall channel, on the east wall under the door's hinge plates
    _skin(ctx, 'A0 tile shower south', 'z', ZS, Z1, TILE_W, X1, FL, CEIL, tile_s, C, holes=[(nx0, nx1, ny0, ny1)])
    _skin(ctx, 'A0 tile shower east', 'x', XE, X1, TILE_N, ZS, FL, CEIL, tile_e, C)
    _box(ctx, 'A0 tile shower edge trim', TILE_W - TRIM, TILE_W, FL, CEIL, ZS - 0.004, Z1, 'paint_trim', C)
    _box(ctx, 'A0 tile shower edge trim E', XE - 0.004, X1, FL, CEIL, TILE_N - TRIM, TILE_N, 'paint_trim', C)
    # niche lining: tiled back, sides and head, a stone sill a little proud of the wall
    zb = Z1 + dep                              # the recess's back (shell)
    lt = 0.02
    _box(ctx, 'A0 tile niche back', nx0, nx1, ny0, ny1, zb - lt, zb, tile_s, C)
    _box(ctx, 'A0 tile niche side W', nx0, nx0 + lt, ny0 + 0.035, ny1 - lt, ZS, zb - lt, tile_s, C)
    _box(ctx, 'A0 tile niche side E', nx1 - lt, nx1, ny0 + 0.035, ny1 - lt, ZS, zb - lt, tile_s, C)
    _box(ctx, 'A0 tile niche head', nx0, nx1, ny1 - lt, ny1, ZS, zb - lt, tile_s, C)
    _box(ctx, 'A0 tile niche sill', nx0, nx1, ny0, ny0 + 0.035, ZS - 0.012, zb - lt, M.sill(), C, bevel=0.004)
    # --- the painted walls' base: the shower's white tile, BASE_Y high and as thick as the tile (flush with it; it
    # covers the shell's painted skirting). v10 bath: West wall: from the stone to the south wall (under the window,
    # behind the tub). South wall: from the west wall to the shower's edge trim (behind the tub and the toilet).
    # East wall: from the niche's corner to the shower's edge trim. North wall: from the door's frame east, on into
    # the niche; then the niche's back and its south side, which meets the east wall's run on the outside corner.
    _skin(ctx, 'A0 tile base west', 'x', X0, XW, ZSP, ZS, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base south', 'z', ZS, Z1, X0, TILE_W - TRIM, FL, BASE_Y, tile_s, C)
    _skin(ctx, 'A0 tile base east', 'x', XE, X1, NZ1 - T, TILE_N - TRIM, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base north', 'z', Z0, ZN, DF[1], NX1, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base niche back', 'x', NX1 - T, NX1, ZN, NZ1 - T, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base niche south', 'z', NZ1 - T, NZ1, X1, NX1, FL, BASE_Y, tile, C)
    # --- north wall: stacked stone, full height, from the west wall to the stop beside the door's frame: a dense
    # grid (~1cm) the material displaces in world space; its west end stands a hair inside the painted west wall,
    # its east end a hair inside the stop
    sx0, sx1 = X0 - 0.01, DF[0] - STOP_W
    nx = int(round((sx1 + 0.01 - sx0) / 0.034))
    ny = int(round((CEIL - FL) / 0.034))
    _wall(Q.grid_wall_z(ctx, 'A0 tile north stone', ZSP, sx0, sx1 + 0.01, FL, CEIL, nx, ny, M.stone(), C, facing=1))
    # the stop: a painted return, floor to ceiling, that closes the stone's end against the door's frame (deeper
    # than the proudest stone, so no stone edge and no mortar bed shows from the door)
    _box(ctx, 'A0 stone end stop', sx1, DF[0], FL, CEIL, Z0, Z0 + STOP_D, 'paint_trim', C)
    return sx1


# ------------------------------------------------------------------------------------ shower
def _shower(ctx):
    ni = M.nickel()
    t = 0.0155                                 # half the glass thickness
    # v10 bath. North side, facing the room's door: a short fixed strip from the corner, then the door (2'-4"), hinged
    # on the east wall's tile and opening outward (north), where it comes to stand along the east wall
    xd1 = XE - 0.05
    xd0 = xd1 - S.BATH_SHOWER_DOOR_W
    Q.glass_panel(ctx, C, 'A0 shower glass door', (xd0, GZ), (xd1, GZ), GY0 + 0.02, GY1)
    Q.glass_panel(ctx, C, 'A0 shower glass north', (GX + t + 0.004, GZ), (xd0 - 0.02, GZ), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel north', (GX + 0.04, GZ), (xd0 - 0.01, GZ), THR)
    # west side: one fixed panel (5'-0") from the corner to a channel on the south wall's tile
    Q.glass_panel(ctx, C, 'A0 shower glass west', (GX, GZ - t), (GX, ZS - 0.02), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel west', (GX, GZ - 0.0375), (GX, ZS - 0.01), THR)
    K.box(ctx, 'A0 shower channel wall', GX - 0.0375, GX + 0.0375, THR, GY1, ZS - 0.065, ZS, ni, C, bevel=0.006)
    for i, yy in enumerate((GY0 + 0.95, GY1 - 0.95)):
        Q.clamp(ctx, C, f'A0 shower hinge {i}', XE - 0.11, yy, GZ, 'x', size=(0.24, 0.26, 0.09))
        K.box(ctx, f'A0 shower hinge {i} plate', XE - 0.018, XE, yy - 0.16, yy + 0.16, GZ - 0.1, GZ + 0.1, ni, C, bevel=0.006)
        Q.clamp(ctx, C, f'A0 shower corner clamp {i}', GX + 0.04, yy, GZ + 0.04, 'x', size=(0.085, 0.12, 0.085))
    # pull: a bar on each face of the door, on two posts through the glass, at its free (west) edge
    xp = xd0 + 0.28
    for dz in (-0.1, 0.1):
        ctx.cylinder('A0 shower door pull', (xp, 3.7, GZ + dz), 0.026, 1.1, ni, C, verts=24)
    for yy in (3.3, 4.1):
        ctx.cylinder('A0 shower door pull post', (xp, yy, GZ), 0.016, 0.2, ni, C, verts=16, axis='Z')
    # exposed nickel set on the east wall, centred on the shower's length; the rain head over the drain, the hand
    # shower on its riser
    fs = K.Frame(XE, 0.0, -1.0, 0.0)           # the east wall's tile face: u = XE - x, v = z
    Q.exposed_shower(ctx, fs, C, 'A0 shower set', (GZ + Z1) / 2, y_valve=3.6, y_top=6.72, reach=1.31,
                     head_r=0.36, hand_y=4.55)
    # the niche's bottles (its sill top is the shelf), as they stood: the bottles on the right, the soap on the left
    nx0, nx1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    ys, zc = ny0 + 0.035, Z1 + dep / 2 - 0.035
    Q.bottle(ctx, C, 'A0 niche bottle 0', nx0 + 0.3, ys, zc, 0.085, 0.56, M.flat('stoneware', '#d9d2c2', 0.45), neck=0.36,
             stopper=ni)
    Q.bottle(ctx, C, 'A0 niche bottle 1', nx0 + 0.56, ys, zc - 0.01, 0.075, 0.48, M.flat('amber', '#3a1c08', 0.1), neck=0.4,
             stopper=ni)
    K.box(ctx, 'A0 niche soap', nx1 - 0.48, nx1 - 0.2, ys, ys + 0.07, zc - 0.08, zc + 0.07, M.flat('soap', '#e6dcc6', 0.6), C,
          bevel=0.025)
    # two robe hooks on the east wall beside the door (its hinge side), between the linen niche and the shower
    fe = K.Frame(X1, 0.0, -1.0, 0.0)           # the painted east wall: u = X1 - x, v = z
    for i, zz in enumerate(HOOKS_Z):
        K.fcyl(ctx, fe, f'A0 robe hook {i} rose', 0.012, zz, HOOKS_Y, 0.065, 0.024, 'u', ni, C, verts=40)
        K.fcyl(ctx, fe, f'A0 robe hook {i} peg', 0.10, zz, HOOKS_Y, 0.022, 0.2, 'u', ni, C)
        K.fcyl(ctx, fe, f'A0 robe hook {i} knob', 0.20, zz, HOOKS_Y, 0.04, 0.024, 'u', ni, C, verts=40)
    # a woven bath mat before the door (the vanity's mat, smaller, without fringe)
    xm = (xd0 + xd1) / 2
    K.box(ctx, 'A0 bath mat', xm - MAT_W / 2, xm + MAT_W / 2, FL, FL + 0.03, GZ - 0.2 - MAT_D, GZ - 0.2, M.jute('x'), C,
          bevel=0.01)
    return xd0, xd1


# ------------------------------------------------------------------------------------ tub
def _tub(ctx):
    """v10 bath. South-west corner: the full-size freestanding oval tub of the ninth round, long axis north-south,
    the overflow on its west (wall) side, and its floor-standing filler on the room (east) side, north of the
    toilet's clear floor space, the spout reaching west over the rim."""
    parts, yb = Q.freestanding_tub(ctx, C, 'A0 tub', *S.BATH_TUB, FL, S.BATH_TUB_RIM_Y, S.BATH_TUB_BASIN,
                                   axis=S.BATH_TUB_AXIS, overflow=-1.0)
    fx, fz = S.BATH_TUB_FILLER
    Q.tub_filler(ctx, C, 'A0 tub filler', fx, fz, FL, toward=-1.0, toward_z=0.0)
    return yb


# ------------------------------------------------------------------------------------ vanity wall
def _vanity(ctx, sx1):
    """North wall: the floating oak slab with two carved troughs, deck taps, oak-framed mirrors on the stone, the
    timber beam above them with two enamel lamps, and what stands on and under the slab. `sx1` = the stone's east
    end (the stop's west face)."""
    vx0, vx1, _, vz1 = S.BATH_VANITY
    vx0 = max(vx0, X0)                         # the slab's west end meets the painted west wall
    yb, yt = 2.38, 2.83                        # 5.4in thick, top at 34in
    oak = M.oak()
    fv = K.Frame(0.0, ZSP, 0.0, 1.0)           # the stone's mesh plane: u = z - ZSP, v = x
    top = K.fbox(ctx, fv, 'A0 vanity top', -0.008, vz1 - ZSP, vx0, vx1, yb, yt, oak, C)
    zf = ZSP + M.stone_relief_ft(1.0)          # the proudest stones' faces
    a, b, bd = 0.46, 0.62, 0.36                # basins 14.9 x 11in, 4.3in deep
    zc = (vz1 + zf) / 2 + 0.05                 # basins a little forward of the middle: the taps stand behind them
    xb = S.BATH_BASINS_X
    for i, xx in enumerate(xb):
        cut = K.sink_cutter(ctx, fv, C, f'A0 vanity cutter {i}', zc - ZSP, xx, yt - bd, yt + 0.12, a, b, 9)
        K.bool_cut(top, cut)
        K.fcyl(ctx, fv, f'A0 basin {i} drain', zc - ZSP, xx, yt - bd + 0.004, 0.065, 0.008, 'y', M.nickel(), C, verts=40)
        Q.deck_tap(ctx, fv, C, f'A0 tap {i}', (zf + 0.13) - ZSP, xx, yt, lever=1 if i else -1)
    ctx.add_bevel(top, 0.012, 3)
    # mirrors, hung on the stone (their backs touch the proudest stones)
    fm = K.Frame(0.0, zf - 0.006, 0.0, 1.0)
    for i, xx in enumerate(xb):
        Q.wood_mirror(ctx, fm, C, f'A0 mirror {i}', xx - 1.0, xx + 1.0, 3.85, 6.35)
    # the beam across the stone above the mirrors, let into it: from the west wall to the stop at the door's frame
    # (its end stands 0.02 inside the stop's width); a lamp over each basin on its face
    zb = ZSP - BEAM_BACK + BEAM_D / 2
    Q.hewn_beam(ctx, 'A0 wall beam', 'x', X0 - 0.02, sx1 + STOP_W - 0.02, zb, BEAM_Y[0], BEAM_Y[1], BEAM_D, M.beam(), C, seed=1.3)
    fl = K.Frame(0.0, zb + BEAM_D / 2 - 0.01, 0.0, 1.0)
    for i, xx in enumerate(xb):
        Q.enamel_lamp(ctx, fl, C, f'A0 lamp {i}', xx, (BEAM_Y[0] + BEAM_Y[1]) / 2)
    # on the slab, between the basins: a barrel cactus in a galvanised bucket, two folded striped hand towels, soap
    xm = (xb[0] + xb[1]) / 2
    Q.bucket(ctx, C, 'A0 cactus pot', xm + 0.35, yt, zf + 0.36, 0.25, 0.40, M.galvanised())
    Q.revolve(ctx, 'A0 cactus soil', [(0.225, 0.345), (0.02, 0.355)], xm + 0.35, yt, zf + 0.36, M.flat('soil', '#3a2e24', 0.95), C,
              seg=32, cap0=False, cap1=True)
    Q.barrel_cactus(ctx, C, 'A0 cactus', xm + 0.35, yt + 0.33, zf + 0.36, 0.2, 0.78)
    st = M.striped('striped_hand', base='#cfc4a8', stripe='#4a4a40', pitch_in=1.25, duty=0.3, axis='x')
    K.folded_towel(ctx, C, 'A0 hand towel 0', xm - 0.5, yt, zc + 0.02, 0.62, 0.5, 0.06, 0.0, st)
    K.folded_towel(ctx, C, 'A0 hand towel 1', xm - 0.5, yt + 0.06, zc + 0.02, 0.6, 0.48, 0.06, 0.04, st)
    K.bottle(ctx, C, 'A0 soap', xb[0] + b + 0.22, yt, zf + 0.2, r=0.1, h=0.5, mat=M.flat('amber', '#3a1c08', 0.1))
    for nm in ('A0 soap pump', 'A0 soap pump head'):         # nickel pump to match the fittings
        ob = bpy.data.objects.get(nm)
        if ob is not None and len(ob.data.materials):
            ob.data.materials[0] = M.nickel()
    # seagrass basket with rolled towels under the slab
    bx, bz = xb[1] - 0.9, zc - 0.05
    K.asset_prop(ctx, C, 'wicker_basket_01', bx, FL, bz, rot=0.0, height=0.5, name='A0 basket')
    terry = K.towel_band_material('primary_towel_white', K.WHITE_TOWEL)
    for i, (dx, dy) in enumerate(((-0.315, 0.0), (0.0, 0.0), (0.315, 0.0), (-0.1575, 0.268), (0.1575, 0.268))):
        tw = ctx.cylinder(f'A0 basket towel {i}', (bx + dx, FL + 0.216 + dy, bz), 0.155, 0.66, None, C, verts=32, axis='Z')
        tw.data.materials.append(terry)
        ctx.add_bevel(tw, 0.035, 2)
    # fringed woven mat in front of the vanity, its length along the wall
    mx0, mx1, mz0, mz1 = xm - 1.7, xm + 1.7, vz1 + 0.15, vz1 + 2.05
    K.box(ctx, 'A0 rug woven', mx0, mx1, FL, FL + 0.03, mz0, mz1, M.jute('x'), C, bevel=0.01)
    Q.fringe(ctx, C, 'A0 rug fringe W', mx0 + 0.01, mz0 + 0.02, mz1 - 0.02, FL + 0.012, -1, seed=1.0)
    Q.fringe(ctx, C, 'A0 rug fringe E', mx1 - 0.01, mz0 + 0.02, mz1 - 0.02, FL + 0.012, 1, seed=4.0)
    return zf


def _toilet(ctx):
    """v10 bath. South wall, between the tub and the shower: the floor-standing one-piece WC, its tank to the painted
    wall (just clear of the tile base), facing north; paper on the floor stand beside the seat, on the tub's side,
    its arm pointing north."""
    fw = K.Frame(S.BATH_TOILET_X, ZS - 0.01, 0.0, -1.0)      # u = out of the south wall (north), v = centre line - x
    K.skirted_wc(ctx, fw, C, 'A0 WC', floor=FL, length=2.25)     # 2'-3" from the tile base
    # v9 repair (reviewer's finding L7): the wall holder hung on the east wall beside the tank, 0.3..0.7 ft behind
    # the seat's back edge, i.e. behind a seated person, and no side wall is in reach (niche wall 2.97 ft, tub
    # 1.90 ft). The same bar and roll now stand on a nickel floor stand between the bowl (z 24.41) and the tub
    # (z 25.84 at this x), beside the seat: base x 8.18..8.72, z 24.78..25.32, the roll at x 7.99..8.35, 0.31 ft
    # east of the tub filler's lever.
    # v10 bath: the same stand, turned with the toilet, on its west (tub) side, 1.275 ft off the south wall. The stand
    # and its roll keep outside the 15 in each side of the centre line (base x 3.00..3.54, roll x 3.08..3.46: 0.64 ft
    # off the bowl, 0.2 ft off the tub's rim, which curves away there); on the east side the base would stand 0.1 ft
    # off the shower's glass.
    Q.tp_stand(ctx, C, 'A0 paper', S.BATH_TOILET_X - 1.25 - 0.28, Z1 - 1.275, FL, toward=(0.0, -1.0))


def _shelf(ctx):
    """v10 bath. South wall, over the toilet (it goes with the toilet): the reclaimed-timber shelf on forged iron
    brackets with its small still life (stoneware and glass bottles, a framed botanical print, a trailing
    succulent), turned a quarter with the toilet: every piece stands where it stood, seen facing the wall."""
    zp = Z1                                    # the painted wall's face
    fp = K.Frame(0.0, zp, 0.0, -1.0)           # u = zp - z, v = -x
    ys, dep, th = 4.75, 0.55, 0.14
    xe = S.BATH_TOILET_X + 0.81                # 1.62 ft long, centred on the toilet: its east (left) end
    xw = xe - 1.62
    K.fbox(ctx, fp, 'A0 shelf timber', 0.0, dep, -xe, -xw, ys, ys + th, M.timber(), C, bevel=0.012)
    for i, xx in enumerate((xe - 0.3, xw + 0.3)):
        Q.iron_bracket(ctx, fp, C, f'A0 shelf bracket {i}', -xx, ys, depth=0.46, drop=0.44)
    y = ys + th
    ware = M.flat('stoneware', '#d9d2c2', 0.45)
    # laid out from the east end (the left, toward the shower) to the west end, where the plant trails
    Q.bottle(ctx, C, 'A0 shelf flagon', xe - 0.2, y, zp - 0.27, 0.095, 0.5, ware, neck=0.34)
    Q.revolve(ctx, 'A0 shelf flagon glaze', [(0.0955, 0.31), (0.087, 0.335), (0.04, 0.385), (0.0335, 0.40), (0.0335, 0.475)],
              xe - 0.2, y, zp - 0.27, M.flat('ochre_glaze', '#8a6234', 0.25), C, seg=32, cap0=False, cap1=False)
    Q.bottle(ctx, C, 'A0 shelf bottle green', xe - 0.42, y, zp - 0.36, 0.055, 0.36, M.flat('green_glass', '#2f4a3c', 0.08), neck=0.45)
    w, h, lean = 0.5, 0.66, 7.0
    Q.framed_print(ctx, C, 'A0 shelf print', xe - 0.78, y, zp - (0.05 + h * math.sin(math.radians(lean)) + 0.012), w, h, lean, 'north')
    Q.jar(ctx, C, 'A0 shelf jar', xe - 1.08, y, zp - 0.38, 0.075, 0.2, ware)
    Q.bottle(ctx, C, 'A0 shelf bottle amber', xe - 1.2, y, zp - 0.22, 0.07, 0.6, M.flat('amber', '#3a1c08', 0.1), neck=0.42,
             stopper=M.flat('cork', '#9c7a52', 0.9))
    Q.trailing_plant(ctx, C, 'A0 shelf trailing plant', xw + 0.2, y, zp - 0.3, heading=-math.pi / 2 - 0.25, fan=(-1.25, 1.0))


def _niche(ctx):
    """The open linen niche at the north end of the east wall (the former hall closet; bl/revisions._bath_linen_niche
    has taken the wall out, built the head at 6'-8" and carried the floor in): the closet's four fixed white shelves
    on cleats, their front edge NICHE_FRONT behind the wall's face, with folded and rolled white towels."""
    try:
        from . import primary_suite_mats as PM
        lac = PM.simple('wardrobe_lacquer_warmwhite', '#eeebe4', rough=0.33)      # the hall closet's shelf lacquer
    except Exception:
        lac = ctx.mat('paint_trim')
    xf, xk = NX0 + NICHE_FRONT, NX1 - 0.004    # front edge, back edge
    n = 0
    for i, y in enumerate(S.BATH_LINEN_SHELVES_Y):
        K.box(ctx, f'A0 linen niche shelf {i}', xf, xk, y, y + 0.06, NZ0 + 0.004, NZ1 - 0.004, lac, C, bevel=0.004)
        for tag, za, zb in (('N', NZ0, NZ0 + 0.06), ('S', NZ1 - 0.06, NZ1)):
            K.box(ctx, f'A0 linen niche shelf {i} cleat {tag}', xf + 0.06, xk, y - 0.09, y, za, zb, 'paint_trim', C)
        K.box(ctx, f'A0 linen niche shelf {i} cleat back', xk - 0.056, xk, y - 0.09, y, NZ0 + 0.06, NZ1 - 0.06, 'paint_trim', C)
        n += 4
    terry = K.towel_band_material('primary_towel_white', K.WHITE_TOWEL)
    st = M.striped('striped_hand', base='#cfc4a8', stripe='#4a4a40', pitch_in=1.25, duty=0.3, axis='x')
    ys = [y + 0.06 for y in S.BATH_LINEN_SHELVES_Y]
    xc = xf + 0.12 + 0.5                       # stacks 1.0 deep, 0.12 behind the shelf's front edge
    zn, zs = NZ0 + 0.5, NZ1 - 0.5
    # bottom shelf: two stacks of bath sheets; second: a stack of bath towels and rolled hand towels; third: the
    # striped towels; top: left empty but for one low stack
    for k in range(4):
        K.folded_towel(ctx, C, f'A0 linen niche towel a{k}', xc + 0.01 * (k % 2), ys[0] + 0.11 * k, zn, 1.0, 0.74, 0.11, 0.0, terry)
    for k in range(3):
        K.folded_towel(ctx, C, f'A0 linen niche towel b{k}', xc - 0.01 * (k % 2), ys[0] + 0.11 * k, zs, 1.0, 0.74, 0.11, 0.0, terry)
    for k in range(3):
        K.folded_towel(ctx, C, f'A0 linen niche towel c{k}', xc, ys[1] + 0.1 * k, zn, 0.96, 0.7, 0.1, 0.0, terry)
    for i, (dz, dy) in enumerate(((-0.17, 0.0), (0.17, 0.0), (0.0, 0.29))):
        tw = ctx.cylinder(f'A0 linen niche roll {i}', (xc - 0.05, ys[1] + 0.165 + dy, zs + dz), 0.165, 0.9, None, C, verts=32, axis='X')
        tw.data.materials.append(terry)
        ctx.add_bevel(tw, 0.035, 2)
    for k in range(3):
        K.folded_towel(ctx, C, f'A0 linen niche towel d{k}', xc, ys[2] + 0.07 * k, zs, 0.9, 0.66, 0.07, 0.0, st)
    for k in range(2):
        K.folded_towel(ctx, C, f'A0 linen niche towel e{k}', xc, ys[3] + 0.1 * k, zn, 0.96, 0.7, 0.1, 0.0, terry)
    return n


def _walls_fittings(ctx):
    """West wall, under the window, between the vanity and the tub (v10 bath: the tub's north end is 0.6 ft south of
    it): a nickel towel bar with a striped bath towel. East wall, just south of the niche (beside the way in): the
    light switch. West wall, over the vanity's end: an outlet. (Unchanged in the eleventh round.)"""
    fww = K.Frame(X0, 0.0, 1.0, 0.0)           # the painted west wall: u = x - X0, v = -z
    yb = 3.3
    u, rb = Q.towel_bar(ctx, fww, C, 'A0 towel bar', -22.80, -21.15, yb)
    K.draped(ctx, fww, C, 'A0 bath towel', u, u, -22.63, -21.32, yb + rb, 1.55, 1.95,
             M.striped('striped_bath', base='#a79d7e', stripe='#3c3b33', pitch_in=1.6, duty=0.34, axis='z'), th=0.055, rc=rb)
    fe = K.Frame(X1, 0.0, -1.0, 0.0)           # the painted east wall: u = X1 - x, v = z
    zs = NZ1 + 0.35
    K.fbox(ctx, fe, 'A0 switch plate', 0.0, 0.018, zs - 0.19, zs + 0.19, 4.0, 4.38, 'paint_trim', C, bevel=0.006)
    for k in (-1, 1):
        K.fbox(ctx, fe, f'A0 switch rocker {k}', 0.018, 0.026, zs + k * 0.085 - 0.05, zs + k * 0.085 + 0.05, 4.08, 4.30,
               K.CERAMIC, C, bevel=0.004)
    K.outlet(ctx, fww, C, 'A0 outlet', -19.9, 3.6)


def _ceiling(ctx):
    """One hewn beam on the shell's white ceiling, north-south where it has been since the sixth round, from the
    stone wall to the south wall (its ends and its top stand a little inside the walls and the ceiling slab); four
    cans and the fan grille, every one at least revision_spec.BATH_LIGHT_CLEAR clear of the skylight's well."""
    Q.hewn_beam(ctx, 'A0 ceiling beam', 'z', Z0 - 0.02, Z1 + 0.02, BEAM_X, 7.50, CEIL + 0.03, 0.46, M.beam(), C, seed=4.1)
    wx0, wx1, wz0, wz1 = S.BATH_SKY_WELL
    sky = getattr(S, 'PRIMARY_BATH_SKY', None)
    if isinstance(sky, (tuple, list)) and len(sky) == 4:          # the skylights' own numbers, when they are there
        wx0, wx1, wz0, wz1 = min(wx0, sky[0]), max(wx1, sky[1]), min(wz0, sky[2]), max(wz1, sky[3])
    k = S.BATH_LIGHT_CLEAR

    def clear(x, z):
        dx = max(wx0 - x, 0.0, x - wx1)
        dz = max(wz0 - z, 0.0, z - wz1)
        return math.hypot(dx, dz)
    cans = list(S.BATH_CANS)
    near = [(x, z, round(clear(x, z), 3)) for x, z in cans + [S.BATH_EXHAUST] if clear(x, z) < k]
    if near:
        raise RuntimeError(f'ceiling fittings within {k} ft of the skylight well: {near}')
    for x, z in cans:
        lighting.can(ctx, x, z, ceil=CEIL, coll=f'{ZONE}_lights', watts=CAN_WATTS, kelvin=CAN_K, beam_deg=CAN_BEAM)   # v8 repair
    K.exhaust_grille(ctx, C, 'A0 exhaust', *S.BATH_EXHAUST, ceil=CEIL)
    return len(cans), round(min(clear(x, z) for x, z in cans), 3)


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
    DF[0], DF[1], src = _door_frame()
    out = {'door frame x': (DF[0], DF[1], src)}
    if abs(DF[0] - S.BATH_FIT_DOOR_FRAME[0]) > 0.25 or abs(DF[1] - S.BATH_FIT_DOOR_FRAME[1]) > 0.25:
        out['door frame'] = f'FAILED: the door frame is not where DESIGN_V9 has it: {DF}'
        DF[0], DF[1] = S.BATH_FIT_DOOR_FRAME
    out['floor slabs restyled'] = _floor(ctx)
    out['shower niche (south wall)'] = _niche_recess()          # v10 bath
    sx1 = _walls(ctx)
    out['stone x'] = (round(X0, 3), round(sx1, 3))
    out['shower door x'] = tuple(round(v, 3) for v in _shower(ctx))
    out['tub bottom y'] = round(_tub(ctx), 3)
    zf = _vanity(ctx, sx1)
    _toilet(ctx)
    _shelf(ctx)
    out['niche parts'] = _niche(ctx)
    _walls_fittings(ctx)
    out['cans'], out['cans clear of the skylight well'] = _ceiling(ctx)
    out['objects'] = len(ctx.coll(C).all_objects)
    out['stone face z'] = round(zf, 3)
    return out
