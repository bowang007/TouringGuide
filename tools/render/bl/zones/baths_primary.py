"""Primary ensuite (tour stop A0) of zone `baths`; see baths.py for the shared helpers.

Fifteenth round (2026-12-04, "v15 vanity"; DESIGN_V15), the owner: "there are 3 images for the primary bath sink,
you should update the 3D model based on that primary bath sink" (styles/primarybathSink1..3.PNG). ONLY the vanity
unit is rebuilt (_vanity), in the same place and envelope (bl/revision_spec.BATH_VANITY: east wall, x 7.975..9.725,
z 21.945..28.362, top at 34 in); the room, the stone wall and its beam, the mirrors and the lamps (their look and
size), the mat and everything else are the twelfth round's, described in the next paragraph:
  * a floor-standing BREAK-FRONT cabinet in a warm cream satin paint: two sink bays 28 1/2 in wide that stand
    forward and, between them, an 18 in drawer bay that stands 3 in back (BATH_VANITY_BAYS_Z, BATH_VANITY_SETBACK),
    a 2 in filler to the south wall, a recessed plinth, a frame-and-panel end at the free north end (the first
    thing seen from the door);
  * each sink bay: a pair of frame-and-panel fronts in a face frame, a small moulding round each panel, one dark
    bronze knob on each near the meeting line; the drawer bay: a reeded ("fluted") top drawer front under the
    top (below a narrow rail: its top edge is 0.55 in under the marble) and two framed drawer fronts, one knob
    each;
  * one white MARBLE top with soft grey veins: over each sink bay it has a 5 in apron with returns and stands
    1 in before the fronts; over the drawer bay its edge is 1 1/4 in thick and stands back with the bay; a 4 in
    upstand at the back, before the proudest stones;
  * two UNDERMOUNT rectangular white basins, each in the middle of its sink bay (BATH_BASINS_Z: each about
    2 3/4 in further out than before, 5 1/2 in further apart, and the mirrors and lamps with them), each with a
    domed nickel stopper in its drain, and a deck-mounted three-piece nickel tap set at each: a tall curved
    spout between two lever valves;
  * on the top, where they stood on the slab: the cactus, the two hand towels, the soap. The seagrass basket
    and its towels (they stood under the floating slab) are gone: the cabinet goes to the floor.
The oak slab with its carved troughs and single-lever taps is not built any more (baths_primary_kit.deck_tap and
the material `oak` stay: the mirrors' frames are oak).

Twelfth round (2026-12-01, "v12 bath"; DESIGN_V12), the owner: "when we enter the primary bath, the double sink is
vertically there ... right next to the wall shared with the shared bathroom. On the right hand side, there is the
toilet ... next to the wall shared with the walkin closet. The shower and the bathtub are next to the wall with the
window." The SAME pieces, re-arranged inside the same room (numbers: bl/revision_spec.py, the constants marked
"v12 bath"); the room, its door, the linen niche, the window, the skylight and the ceiling beam stay:
  * east wall (the wall shared with the shared bathroom), south of the linen niche - the stacked STONE, full height,
    from a white stop at the niche's south jamb (z 20.835) to the south wall, with the timber beam across it; the
    floating oak double VANITY (replaced in the fifteenth round, above; 6'-5" x 1'-9", x 7.975..9.725,
    z 21.945..28.362) from the south wall, its free north end 3'-0" from the door's wall; deck taps, the two
    oak-framed mirrors and an enamel lamp over each basin; its mat in front of it.
  * north wall (the closet wall), west of the door - plain white with the tile base; the TOILET, tank on the wall,
    facing south, centre line x 4.80, the shelf with its still life over it, the paper stand on its west side (away
    from the door); the towel bar over the tub's north end; the light switch beside the door's frame.
  * west wall (the window wall) - the full-size freestanding oval TUB, 2'-7" x 4'-10", long axis north-south, under
    the window and the skylight (x 0.302..2.879, z 19.737..24.570), its floor-standing filler on its east side.
  * south-west corner - the SHOWER, 4'-0" x 3'-0", its long side on the south wall (x 0.225..4.225,
    z 25.362..28.362): white tile on the west and south walls, frameless low-iron glass on the north side (one fixed
    panel) and on the east side (a short fixed strip at the glass corner and the 2'-4" door, hinged on the south
    wall's tile, opening out east into the floor before the south basin), the exposed nickel set on the south wall
    over the centre drain, the tiled niche in the west wall (bl/revisions.bath_window cuts the recess), the white
    mosaic floor behind flush stone thresholds. Two robe hooks on the south wall beyond the open door, a mat before
    the door.
  * four cans (the south-west one inside the shower now) and the fan grille between the toilet and the shower.
  * where the eleventh round's row stood on the south wall (shower, toilet, tub, the niche in the south wall) and
    its vanity wall on the north: the room's stone floor, the painted walls, the white tile base; the south wall is
    whole again.

HISTORY (the layouts below are not built any more; their materials and fixture types are).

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
XSP = X1 - 0.06                                # v12 bath: the stone wall's mesh plane (mortar bed) on the EAST wall, in
#                                                front of the shell skirting (ninth round: the same; tenth / eleventh:
#                                                ZSP on the north wall)
GX, GZ = S.BATH_SHOWER[1], S.BATH_SHOWER[2]    # v12 bath: centre lines of the shower's EAST and north glass (4.225, 25.362)
TILE_E = GX + 0.12                             # v12 bath: the shower tile runs this far east on the south wall (under the
#                                                door's hinge plates)
TILE_N = GZ - 0.05                             # ... and this far north on the WEST wall (under the wall channel of the
#                                                north glass)
TRIM = 0.012                                   # width of the white edge profile that ends the tile there
# the room's door (the suite's): the hinged door from the vestibule in the north wall. Its clear opening as DESIGN_V9
# gives it; build_room() reads the outer edges of its jamb liners off the built model (_door_frame)
D0, D1 = S.BATH_FIT_DOOR_X
DF = list(S.BATH_FIT_DOOR_FRAME)               # outer edges of the door's jamb liners (west, east)
STOP_W, STOP_D = 0.06, 0.17                    # the white stop that ends the stone at the linen niche's south jamb
#                                                (v12 bath; until then beside the door's frame): width, depth off the
#                                                wall (the proudest stones stand 0.153 off it)
# the open linen niche in the east wall (bl/revisions._bath_linen_niche prepares the walls, the head and the floor)
NX0, NX1, NZ0, NZ1 = S.BATH_LINEN_NICHE
NHEAD = S.BATH_LINEN_NICHE_HEAD
NICHE_FRONT = 0.14                             # the shelves' front edge stands this far behind the wall's bath face
THR = FL + 0.03                                # top of the shower's stone threshold
GY0, GY1 = THR + 0.02, 6.6                     # shower glass: bottom, top
BEAM_Y = (6.72, 7.32)                          # the wall beam
BEAM_D = 0.52                                  # ... its depth
BEAM_BACK = 0.03                               # ... and how far its back stands behind the stone's mesh plane (let into
#                                                the mortar bed)
# v8 repair: the ceiling beam is NOT turned with the stone. It stays on the line it has had since the sixth round
# (north-south, x 5.631..6.131) and runs from the north wall to the south wall.
BEAM_X = 5.881                                 # the ceiling beam's centre line (as in the live build)
# v8 repair: the four cans carry a stronger, wider lamp than the other baths' (26 W, 160 degrees) since the ninth
# round, when the room had no skylight. Left as it is (lights are re-placed, not changed).
CAN_WATTS, CAN_BEAM = 26.0, 100.0              # lighting.can: spot size = 1.6 x beam (160 degrees)
# v12 bath: the two robe hooks hang on the south wall east of the shower door's hinge, beyond the open leaf (its free
# edge reaches x 6.56 when it stands along the wall): x of each, height. The mat before the shower door: width along
# the door, depth, and its edge's distance from the glass line.
HOOKS_X, HOOKS_Y = (6.80, 7.40), 5.6
MAT_W, MAT_D, MAT_OFF = 2.0, 1.35, 0.13
# v12 bath: the towel bar hangs on the north wall over the tub's north end, centred on the tub (the tub stands under
# the window now, where the bar hung): half length, height. The switch: north wall, this far west of the door's frame.
BAR_HALF, BAR_Y = 0.825, 3.3
SWITCH_OFF = 0.35
# v15 vanity: the painted break-front cabinet under the marble top (plan numbers: revision_spec.BATH_VANITY,
# BATH_VANITY_BAYS_Z, BATH_VANITY_SETBACK, BATH_BASINS_Z). Heights and sections, feet:
VAN_TOP_Y = 2.83                               # top of the marble: 34 in (as the oak slab's)
VAN_APRON = 5.0 / 12                           # the sink bays' marble apron
VAN_EDGE = 1.25 / 12                           # the top's own thickness: its edge over the drawer bay, the aprons' thickness
VAN_OVER = 1.0 / 12                            # the marble stands this far before the fronts under it
VAN_SIDE = 0.02                                # ... and this far (1/4 in) beyond the cabinet's sides (the free end, the sink
#                                                bays' sides in the break-front)
VAN_UPSTAND = (4.0 / 12, 0.75 / 12)            # the upstand: height, thickness before the proudest stones
VAN_PLINTH_Y = 0.36                            # top of the plinth: 4 in above the floor
VAN_PLINTH_IN = 2.0 / 12                       # the plinth stands this far behind the fronts (and the free end)
VAN_T = 0.0625                                 # 3/4 in stock: face frames, fronts, the end
VAN_GAP = 0.125 / 12                           # the reveal round every front: 1/8 in
VAN_STILE = 0.115                              # face frames: the stiles (1 3/8 in)
VAN_RAIL = (0.125, 0.10, 0.0625, 0.035)        # ... the rail on the plinth, the rail under an apron, a rail between two
#                                                drawers, the rail under the drawer bay's top
VAN_FRONT_STILE = (0.19, 0.14)                 # the frame of a hinged front (2 1/4 in) and of a drawer front
VAN_FLUTED = 6.5 / 12                          # height of the reeded drawer front
VAN_KNOB_DROP = 0.36                           # a hinged front's knob: this far below the front's top edge
VAN_BASIN = (12.5 / 24, 19.0 / 24, 5.5 / 12, 0.17)   # the bowl: half its depth front to back, half its width along the
#                                                wall, how deep it is, its rim's corner radius
VAN_BASIN_FRONT = 0.24                         # stone between the top's front edge and the bowl (2 7/8 in)
VAN_CUT_PROUD = 0.015                          # the cut-out's edge stands this far proud of the bowl's wall (3/16 in)
VAN_TAP_BACK = 0.125                           # the taps' line: this far behind the bowl's back edge
VAN_TAP = (1.0 / 3, 0.75, 0.36)                # the valves' distance from the spout (4 in), the spout's height (9 in), its reach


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
    # v12 bath: the shower is in the south-west corner (the mosaic runs under the tile of the west and south walls)
    K.box(ctx, 'A0 shower floor', X0, GX - e, FL, FL + 0.012, GZ + e, Z1, M.shower_mosaic(), C)
    K.box(ctx, 'A0 shower threshold N', XW, GX + e, FL, THR, GZ - e, GZ + e, M.sill(), C, bevel=0.006)
    K.box(ctx, 'A0 shower threshold E', GX - e, GX + e, FL, THR, GZ + e, ZS, M.sill(), C, bevel=0.006)
    dx, dz = S.BATH_SHOWER_DRAIN
    Q.point_drain(ctx, C, 'A0 shower drain', dx, dz, FL + 0.012)
    return n


# ------------------------------------------------------------------------------------ walls
def _walls(ctx):
    """Shower: white tile, full height, on its west and south walls. East wall: the stacked stone, from the stop at
    the linen niche's south jamb to the south wall. Every other wall is the shell's painted wall as it stands (the
    house's wall white, floor to ceiling): this room adds nothing to it but a low white tile base, which runs on
    round the linen niche. The ceiling is the shell's white ceiling. Returns the stone's north end (z)."""
    if S.BATH_SHOWER_NICHE_WALL != 'west':
        raise RuntimeError('v12 bath: the shower niche is built in the west wall (BATH_SHOWER_NICHE_WALL)')
    nz0, nz1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    tile = M.shower_tile(a0_ft=-(nz0 + nz1) / 2, floor_ft=FL)     # west wall: a vertical joint on the niche's centre line
    #                                    (z 26.862, where it has been since the tenth round)
    tile_s = M.shower_tile(a0_ft=-GX, floor_ft=FL, name='shower_tile_south')   # v12 bath. South wall: its joints fall on
    #                                    the east glass line (x 4.225, behind the door's hinge edge) and in the west
    #                                    corner, so the shower's 4 ft is ONE tile wide
    # --- shower (v12 bath): white tile, full height, on the south wall and the west wall (with the niche). On each
    # wall the tile runs a little past the glass line and ends on a white edge profile: on the south wall under the
    # door's hinge plates, on the west wall under the north glass's wall channel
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
    # covers the shell's painted skirting). v12 bath: West wall: from the north corner to the shower's edge trim
    # (behind the tub, under the window). South wall: from the shower's edge trim to the stone (under the hooks and
    # the vanity's end). North wall: from the west corner to the door's frame (behind the toilet; `north west`), and
    # from the frame east, on into the linen niche; then the niche's back and its south side, which runs out to the
    # face of the stone's stop. The stone wall has no base.
    _skin(ctx, 'A0 tile base west', 'x', X0, XW, ZN, TILE_N - TRIM, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base south', 'z', ZS, Z1, TILE_E + TRIM, XSP, FL, BASE_Y, tile_s, C)
    _skin(ctx, 'A0 tile base north west', 'z', Z0, ZN, X0, DF[0], FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base north', 'z', Z0, ZN, DF[1], NX1, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base niche back', 'x', NX1 - T, NX1, ZN, NZ1 - T, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base niche south', 'z', NZ1 - T, NZ1, X1 - STOP_D, NX1, FL, BASE_Y, tile, C)
    # --- east wall (v12 bath): stacked stone, full height, from the stop at the niche's south jamb to the south
    # wall: a dense grid (~1cm) the material displaces in world space; its north end stands a hair inside the stop,
    # its south end a hair inside the painted south wall
    sz0, sz1 = NZ1 + STOP_W, Z1 + 0.01
    nz = int(round((sz1 - sz0 + 0.01) / 0.034))
    ny = int(round((CEIL - FL) / 0.034))
    _wall(Q.grid_wall_x(ctx, 'A0 tile east stone', XSP, sz0 - 0.01, sz1, FL, CEIL, nz, ny, M.stone(), C, facing=-1))
    # the stop: a painted return, floor to ceiling, on the niche's south jamb line, that closes the stone's end
    # (deeper than the proudest stone, so no stone edge and no mortar bed shows from the door)
    _box(ctx, 'A0 stone end stop', X1 - STOP_D, X1, FL, CEIL, NZ1, sz0, 'paint_trim', C)
    return sz0


# ------------------------------------------------------------------------------------ shower
def _shower(ctx):
    ni = M.nickel()
    t = 0.0155                                 # half the glass thickness
    # v12 bath. North side: one fixed panel from the channel on the west wall's tile to the glass corner
    Q.glass_panel(ctx, C, 'A0 shower glass north', (XW + 0.03, GZ), (GX - t - 0.004, GZ), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel north', (XW + 0.02, GZ), (GX - 0.04, GZ), THR)
    K.box(ctx, 'A0 shower channel wall', XW, XW + 0.065, THR, GY1, GZ - 0.0375, GZ + 0.0375, ni, C, bevel=0.006)
    # east side: a short fixed strip that closes the glass corner, then the door (2'-4"), hinged on the south wall's
    # tile and opening outward (east), where it comes to stand along the south wall
    zd1 = ZS - 0.05
    zd0 = zd1 - S.BATH_SHOWER_DOOR_W
    Q.glass_panel(ctx, C, 'A0 shower glass east', (GX, GZ - t), (GX, zd0 - 0.02), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel east', (GX, GZ - 0.0375), (GX, zd0 - 0.01), THR)
    Q.glass_panel(ctx, C, 'A0 shower glass door', (GX, zd0), (GX, zd1), GY0 + 0.02, GY1)
    for i, yy in enumerate((GY0 + 0.95, GY1 - 0.95)):
        Q.clamp(ctx, C, f'A0 shower hinge {i}', GX, yy, ZS - 0.11, 'z', size=(0.24, 0.26, 0.09))
        K.box(ctx, f'A0 shower hinge {i} plate', GX - 0.1, GX + 0.1, yy - 0.16, yy + 0.16, ZS - 0.018, ZS, ni, C, bevel=0.006)
        Q.clamp(ctx, C, f'A0 shower corner clamp {i}', GX - 0.04, yy, GZ + 0.04, 'x', size=(0.085, 0.12, 0.085))
    # pull: a bar on each face of the door, on two posts through the glass, at its free (north) edge
    zp = zd0 + 0.28
    for dx in (-0.1, 0.1):
        ctx.cylinder('A0 shower door pull', (GX + dx, 3.7, zp), 0.026, 1.1, ni, C, verts=24)
    for yy in (3.3, 4.1):
        ctx.cylinder('A0 shower door pull post', (GX, yy, zp), 0.016, 0.2, ni, C, verts=16, axis='X')
    # exposed nickel set on the south wall, centred on the shower's length; the rain head over the drain, the hand
    # shower on its riser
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
    # the two robe hooks on the south wall, beyond the door's hinge side (clear of the open leaf)
    fss = K.Frame(0.0, Z1, 0.0, -1.0)          # the painted south wall: u = Z1 - z, v = -x
    for i, xx in enumerate(HOOKS_X):
        K.fcyl(ctx, fss, f'A0 robe hook {i} rose', 0.012, -xx, HOOKS_Y, 0.065, 0.024, 'u', ni, C, verts=40)
        K.fcyl(ctx, fss, f'A0 robe hook {i} peg', 0.10, -xx, HOOKS_Y, 0.022, 0.2, 'u', ni, C)
        K.fcyl(ctx, fss, f'A0 robe hook {i} knob', 0.20, -xx, HOOKS_Y, 0.04, 0.024, 'u', ni, C, verts=40)
    # the woven bath mat before the door (the vanity's mat, smaller, without fringe), its length along the door
    zm = (zd0 + zd1) / 2
    K.box(ctx, 'A0 bath mat', GX + MAT_OFF, GX + MAT_OFF + MAT_D, FL, FL + 0.03, zm - MAT_W / 2, zm + MAT_W / 2, M.jute('z'), C,
          bevel=0.01)
    return zd0, zd1


# ------------------------------------------------------------------------------------ tub
def _tub(ctx):
    """v12 bath. West wall, under the window and the skylight: the full-size freestanding oval tub, long axis
    north-south, the overflow on its west (wall) side, and its floor-standing filler on the room (east) side, south
    of mid-length (outside the toilet's clear floor space), the spout reaching west over the rim."""
    parts, yb = Q.freestanding_tub(ctx, C, 'A0 tub', *S.BATH_TUB, FL, S.BATH_TUB_RIM_Y, S.BATH_TUB_BASIN,
                                   axis=S.BATH_TUB_AXIS, overflow=-1.0)
    fx, fz = S.BATH_TUB_FILLER
    Q.tub_filler(ctx, C, 'A0 tub filler', fx, fz, FL, toward=-1.0, toward_z=0.0)
    return yb


# ------------------------------------------------------------------------------------ vanity wall
def _vanity(ctx, sz0):
    """v15 vanity. East wall, from the south wall to its free north end 3'-0" from the door's wall: the painted
    break-front cabinet under one marble top (the module docstring's first paragraph; numbers: the VAN_* constants
    above and revision_spec), two undermount basins with a three-piece tap set each, and what stood on the oak
    slab. On the stone above it, as since the twelfth round: the oak-framed mirrors, the timber beam with two
    enamel lamps; mirrors and lamps stand on the basins' centre lines (BATH_BASINS_Z), which are the middles of
    the sink bays now. The mat before the vanity lies where it lay (on the middle of the twelfth round's basins).
    `sz0` = the stone's north end (the stop's south face). Returns the x of the proudest stones' faces."""
    vx0, _, vz0, vz1 = S.BATH_VANITY
    b0, b1, b2, b3 = S.BATH_VANITY_BAYS_Z      # north sink bay b0..b1 | drawer bay b1..b2 | south sink bay b2..b3 | filler
    if abs(b0 - vz0) > 1e-6 or not (b0 < b1 < b2 < b3 < min(vz1, Z1)):
        raise RuntimeError('v15 vanity: BATH_VANITY_BAYS_Z does not fit BATH_VANITY')
    zb = S.BATH_BASINS_Z                       # 0: by the south wall, 1: by the free end
    yt = VAN_TOP_Y
    xf = XSP - M.stone_relief_ft(1.0)          # the proudest stones' faces
    fw = K.Frame(X1, 0.0, -1.0, 0.0)           # the east wall's face: u = X1 - x (out of the wall), v = z
    paint, marble = M.cabinet_paint(), M.marble()
    t, g, e = VAN_T, VAN_GAP, VAN_EDGE
    # --- planes (u, off the east wall's face) and levels
    uF = X1 - vx0                              # the marble's front over the sink bays: 1.75 (x 7.975)
    uB = X1 - XSP - 0.008                      # the back of everything: a hair behind the stone's mesh plane (as the slab's)
    uS = X1 - xf                               # the proudest stones
    uU = uS + VAN_UPSTAND[1]                   # the upstand's face
    uD = uF - VAN_OVER                         # the sink bays' fronts (x 8.058)
    uT2 = uF - S.BATH_VANITY_SETBACK           # the top's edge over the drawer bay (x 8.225)
    uD2 = uT2 - VAN_OVER                       # the drawer bay's fronts (x 8.308)
    zS = min(vz1, Z1) + 0.01                   # the south end: a hair inside the painted south wall
    yA, yE = yt - VAN_APRON, yt - e            # underside of the aprons, underside of the top
    yP = VAN_PLINTH_Y
    cN0, cN1, cS0 = b0 + VAN_SIDE, b1 - VAN_SIDE, b2 + VAN_SIDE     # the cabinet's free end; the sink bays' inner sides
    # --- the marble: ONE piece. The top (its edge stands back over the drawer bay), an apron before each sink bay
    # with returns on the bay's sides (the north bay's north return is the free end; the south bay's apron runs
    # into the south wall), the upstand at the back, before the proudest stones and let into the mortar bed
    P = Q.Parts()
    Q.slabs(P, fw, [(uB, uF, b0, b1, yE, yt), (uB, uT2, b1, b2, yE, yt), (uB, uF, b2, zS, yE, yt),
                    (uF - e, uF, b0, b1, yA, yE), (uF - e, uF, b2, zS, yA, yE),
                    (uB, uF, b0, b0 + e, yA, yE), (uB, uF, b1 - e, b1, yA, yE), (uB, uF, b2, b2 + e, yA, yE),
                    (uB, uU, b0, zS, yt, yt + VAN_UPSTAND[0])])
    top = P.build(ctx, 'A0 vanity top', [marble], C)
    # --- basins: undermount, each in the middle of its sink bay; the cut-out's edge a little proud of the bowl's
    # wall; the tap set behind it on the same centre line
    ha, hb, bd, br = VAN_BASIN
    uc = uF - VAN_BASIN_FRONT - ha             # the bowls' centre line (x 8.736)
    ut = uc - ha - VAN_TAP_BACK                # the taps' line (x 9.382)
    for i, zz in enumerate(zb):
        cut = Q.rrect_prism(ctx, fw, C, f'A0 vanity cutter {i}', uc, zz, yE - 0.06, yt + 0.06, ha - VAN_CUT_PROUD,
                            hb - VAN_CUT_PROUD, br - VAN_CUT_PROUD)
        K.bool_cut(top, cut)
        Q.undermount_basin(ctx, fw, C, f'A0 vanity basin {i}', uc, zz, yE, ha, hb, bd, br)
        Q.widespread_tap(ctx, fw, C, f'A0 tap {i}', ut, zz, yt, *VAN_TAP)
    # v15 repair: no loop slide. With it the bevel narrowed the round-over of the top's edge over the drawer bay
    # to 0.0033 ft on the top (0.01 asked) and left a creased quad at each inner corner of the break-front
    ctx.add_bevel(top, 0.01, 3).loop_slide = False
    # --- the cabinet: ONE piece in the cabinet's paint. Face frames of the three bays (the sink bays' in the plane
    # uD, the drawer bay's uD2), the sink bays' sides in the break-front, the frame-and-panel end at the free north
    # end, the filler to the south wall (one with the south bay's face frame) and a bottom under each bay. Their
    # heads stand a hair inside the marble
    hw = min(zb[1] - cN0, cN1 - zb[1], zb[0] - cS0, b3 - zb[0]) - VAN_STILE     # half an opening: the pair of fronts
    #                                    stands on the basin's centre line (1.0525: fronts 12 7/16 in wide)
    yO0, yO1 = yP + VAN_RAIL[0], yA - VAN_RAIL[1]           # the sink bays' openings (0.485 .. 2.313)
    dv0, dv1 = cN1 + VAN_STILE, cS0 - VAN_STILE             # the drawer bay's openings (z 24.415 .. 25.725)
    yF1 = yE - VAN_RAIL[3]                                  # the reeded front's opening: under the top, below its rail
    yF0 = yF1 - VAN_FLUTED - 2 * g
    hd = (yF0 - VAN_RAIL[2] - yO0 - VAN_RAIL[2]) / 2        # each of the two drawer openings below it
    dy = [(yF0, yF1), (yO0 + hd + VAN_RAIL[2], yF0 - VAN_RAIL[2]), (yO0, yO0 + hd)]      # top to bottom
    eu0, eu1 = uS + VAN_FRONT_STILE[0], uD - VAN_FRONT_STILE[0]        # the end's panel opening
    ey0, ey1 = yP + VAN_FRONT_STILE[0], yA - VAN_FRONT_STILE[0]
    big = 5.0
    P = Q.Parts()
    Q.slabs(P, fw,
            [(uD - t, uD, cN0, cN1, yP, yA + 0.01), (uD2 - t, uD, cN1 - t, cN1, yP, yA + 0.01),           # north bay, its side
             (uD2 - t, uD2, cN1, cS0, yP, yE + 0.01),                                                      # drawer bay
             (uD2 - t, uD, cS0, cS0 + t, yP, yA + 0.01),                                                   # south bay's side
             (uD - t, uD, cS0, zS, yP, yA + 0.01),                                                         # south bay + filler
             (uB, uD, cN0, cN0 + t, yP, yA + 0.01),                                                        # the free end
             (uB, uD, cN0, cN1, yP, yP + 0.02), (uB, uD2, cN1, cS0, yP, yP + 0.02), (uB, uD, cS0, zS, yP, yP + 0.02)],
            holes=[(uD - big, uD + big, zb[1] - hw, zb[1] + hw, yO0, yO1), (uD - big, uD + big, zb[0] - hw, zb[0] + hw, yO0, yO1),
                   (eu0, eu1, cN0 - big, cN0 + t, ey0, ey1)] +
                  [(uD2 - big, uD2 + big, dv0, dv1, y0, y1) for y0, y1 in dy])
    fN = K.Frame(0.0, cN0, 0.0, -1.0)          # the free end's face: u = cN0 - z (north), v = -x
    Q.panel_inset(P, fN, 0.0, eu0 - X1, eu1 - X1, ey0, ey1)
    P.build(ctx, 'A0 vanity cabinet', [paint], C, bevel=0.004)
    # the plinth: 4 in high, 2 in behind the fronts and the free end, following the break-front; solid to the
    # stone and into the south wall (nothing is seen through it), its head a hair inside the cabinet's bottom
    pin = VAN_PLINTH_IN
    P = Q.Parts()
    Q.slabs(P, fw, [(uB, uD - pin, cN0 + pin, cN1 - pin, FL, yP + 0.01), (uB, uD2 - pin, cN0 + pin, zS, FL, yP + 0.01),
                    (uB, uD - pin, cS0 + pin, zS, FL, yP + 0.01)])
    P.build(ctx, 'A0 vanity plinth', [paint], C, bevel=0.004)
    # the dark behind the fronts' gaps: a board just behind each bay's face frame
    P = Q.Parts()
    for v0, v1, y0, y1, uu in ((zb[1] - hw, zb[1] + hw, yO0, yO1, uD), (zb[0] - hw, zb[0] + hw, yO0, yO1, uD),
                               (dv0, dv1, yO0, yF1, uD2)):
        Q.slabs(P, fw, [(uu - t - 0.03, uu - t - 0.002, v0 - 0.04, v1 + 0.04, y0 - 0.04, y1 + 0.04)])
    P.build(ctx, 'A0 vanity reveal', [M.reveal()], C, sharp_deg=30.0)
    # the fronts, set in their face frames with a 1/8 in reveal all round, flush with them; the knobs (one piece)
    KN = Q.Parts()
    for i, zz in enumerate(zb):                # sink bays: a pair of frame-and-panel fronts, a knob on each by the meeting line
        for k, (v0, v1) in enumerate(((zz - hw + g, zz - g / 2), (zz + g / 2, zz + hw - g))):
            P = Q.Parts()
            Q.panel_front(P, fw, uD, v0, v1, yO0 + g, yO1 - g, t, VAN_FRONT_STILE[0])
            P.build(ctx, f'A0 vanity bay {i} front {k}', [paint], C, bevel=0.004)
            Q.knob(KN, fw, uD, (v1 - VAN_FRONT_STILE[0] / 2) if k == 0 else (v0 + VAN_FRONT_STILE[0] / 2),
                   yO1 - g - VAN_KNOB_DROP)
    vm = (dv0 + dv1) / 2
    for k, (y0, y1) in enumerate(dy):          # drawer bay: the reeded front, two framed fronts; a knob in the middle of each
        P = Q.Parts()
        if k == 0:
            uk = Q.fluted_front(P, fw, uD2, dv0 + g, dv1 - g, y0 + g, y1 - g, t)
        else:
            Q.panel_front(P, fw, uD2, dv0 + g, dv1 - g, y0 + g, y1 - g, t, VAN_FRONT_STILE[1])
            uk = uD2 - Q.PANEL_STEP - Q.PANEL_DROP
        P.build(ctx, f'A0 vanity drawer front {k}', [paint], C, bevel=0.003)
        Q.knob(KN, fw, uk, vm, (y0 + y1) / 2)
    KN.build(ctx, 'A0 vanity knobs', [M.bronze()], C, sharp_deg=40.0)
    # mirrors, hung on the stone (their backs touch the proudest stones)
    fm = K.Frame(xf - 0.006, 0.0, -1.0, 0.0)
    for i, zz in enumerate(zb):
        Q.wood_mirror(ctx, fm, C, f'A0 mirror {i}', zz - 1.0, zz + 1.0, 3.85, 6.35)
    # the beam across the stone above the mirrors, let into it: from the stop at the niche's jamb (its end stands
    # 0.02 inside the stop's width) to the south wall; a lamp over each basin on its face
    xb = XSP + BEAM_BACK - BEAM_D / 2
    Q.hewn_beam(ctx, 'A0 wall beam', 'z', sz0 - STOP_W + 0.02, Z1 + 0.02, xb, BEAM_Y[0], BEAM_Y[1], BEAM_D, M.beam(), C, seed=1.3)
    fl = K.Frame(xb - BEAM_D / 2 + 0.01, 0.0, -1.0, 0.0)
    for i, zz in enumerate(zb):
        Q.enamel_lamp(ctx, fl, C, f'A0 lamp {i}', zz, (BEAM_Y[0] + BEAM_Y[1]) / 2)
    # on the top, where they stood on the slab (their places are measured from the middle between the basins and
    # from the south basin, as before): over the drawer bay a barrel cactus in a galvanised bucket, two folded
    # striped hand towels, and the soap 0.22 ft north of the south basin's edge
    zm = (zb[0] + zb[1]) / 2
    xc = (vx0 + xf) / 2 - 0.05                 # the line the slab's troughs stood on: the towels lie on it still
    Q.bucket(ctx, C, 'A0 cactus pot', xf - 0.36, yt, zm - 0.35, 0.25, 0.40, M.galvanised())
    Q.revolve(ctx, 'A0 cactus soil', [(0.225, 0.345), (0.02, 0.355)], xf - 0.36, yt, zm - 0.35, M.flat('soil', '#3a2e24', 0.95), C,
              seg=32, cap0=False, cap1=True)
    Q.barrel_cactus(ctx, C, 'A0 cactus', xf - 0.36, yt + 0.33, zm - 0.35, 0.2, 0.78)
    # (its own material: the stripes run across the towel's length, which lies north-south now; the linen niche's
    # towels keep `striped_hand`)
    st = M.striped('striped_hand_ns', base='#cfc4a8', stripe='#4a4a40', pitch_in=1.25, duty=0.3, axis='y')
    K.folded_towel(ctx, C, 'A0 hand towel 0', xc - 0.02, yt, zm + 0.5, 0.62, 0.5, 0.06, math.pi / 2, st)
    K.folded_towel(ctx, C, 'A0 hand towel 1', xc - 0.02, yt + 0.06, zm + 0.5, 0.6, 0.48, 0.06, math.pi / 2 + 0.04, st)
    K.bottle(ctx, C, 'A0 soap', xf - 0.2, yt, zb[0] - hb - 0.22, r=0.1, h=0.5, mat=M.flat('amber', '#3a1c08', 0.1))
    for nm in ('A0 soap pump', 'A0 soap pump head'):         # nickel pump to match the fittings
        ob = bpy.data.objects.get(nm)
        if ob is not None and len(ob.data.materials):
            ob.data.materials[0] = M.nickel()
    # fringed woven mat in front of the vanity, its length along the wall
    # v12 repair (review F2): the mat lies 0.30 ft further east, its east edge 0.15 ft behind the vanity's front
    # line, so 0.52 ft (6 1/4 in) of floor shows between it and the bath mat before the shower door (was 0.22 ft)
    # v15 vanity: it lies where it lay, on the middle of the twelfth round's basins (BATH_BASINS_V12_Z); its east
    # edge lies in the toe space under the sink bays' fronts, 0.10 ft before their plinth
    zo = (S.BATH_BASINS_V12_Z[0] + S.BATH_BASINS_V12_Z[1]) / 2
    mz0, mz1, mx0, mx1 = zo - 1.7, zo + 1.7, vx0 - 1.75, vx0 + 0.15
    if mx1 > X1 - (uD - pin) - 0.02:
        raise RuntimeError('v15 vanity: the mat would touch the plinth')
    K.box(ctx, 'A0 rug woven', mx0, mx1, FL, FL + 0.03, mz0, mz1, M.jute('z'), C, bevel=0.01)
    Q.fringe(ctx, C, 'A0 rug fringe N', mz0 + 0.01, mx0 + 0.02, mx1 - 0.02, FL + 0.012, -1, seed=4.0, axis='z')
    Q.fringe(ctx, C, 'A0 rug fringe S', mz1 - 0.01, mx0 + 0.02, mx1 - 0.02, FL + 0.012, 1, seed=1.0, axis='z')
    return xf


def _vanity_front():
    """v15 vanity. The westernmost x of the vanity's parts (cabinet, top, basins, taps) as built."""
    from ..revisions import bbox
    bpy.context.view_layer.update()            # (for a part that is placed by its object matrix)
    xs = [bbox(ob)[0] for ob in bpy.data.collections[C].all_objects
          if ob.type == 'MESH' and len(ob.data.vertices) and re.match(r'A0 (vanity|tap) ', ob.name)]
    return round(float(min(xs)), 4)


def _toilet(ctx):
    """v12 bath. North wall (the closet wall), west of the door: the floor-standing one-piece WC, its tank to the
    painted wall (just clear of the tile base), facing south; paper on the floor stand beside the seat, on its west
    side (away from the door), its arm pointing south."""
    fw = K.Frame(S.BATH_TOILET_X, ZN + 0.01, 0.0, 1.0)       # u = out of the north wall (south), v = x - centre line
    K.skirted_wc(ctx, fw, C, 'A0 WC', floor=FL, length=2.25)     # 2'-3" from the tile base
    # the same stand as since the tenth round (v9 repair, reviewer's finding L7: no side wall is in reach), 1.275 ft
    # off the wall. The stand and its roll keep outside the 15 in each side of the centre line (base x 3.00..3.54,
    # 0.64 ft off the bowl, 0.5 ft off the tub's rim, which curves away there).
    Q.tp_stand(ctx, C, 'A0 paper', S.BATH_TOILET_X - 1.25 - 0.28, Z0 + 1.275, FL, toward=(0.0, 1.0))


def _shelf(ctx):
    """v12 bath. North wall, over the toilet (it goes with the toilet): the reclaimed-timber shelf on forged iron
    brackets with its small still life (stoneware and glass bottles, a framed botanical print, a trailing
    succulent), turned half round with the toilet: every piece stands where it stood, seen facing the wall."""
    zp = Z0                                    # the painted wall's face
    fp = K.Frame(0.0, zp, 0.0, 1.0)            # u = z - zp, v = x
    ys, dep, th = 4.75, 0.55, 0.14
    xw = S.BATH_TOILET_X - 0.81                # 1.62 ft long, centred on the toilet: its west (left) end
    xe = xw + 1.62
    K.fbox(ctx, fp, 'A0 shelf timber', 0.0, dep, xw, xe, ys, ys + th, M.timber(), C, bevel=0.012)
    for i, xx in enumerate((xw + 0.3, xe - 0.3)):
        Q.iron_bracket(ctx, fp, C, f'A0 shelf bracket {i}', xx, ys, depth=0.46, drop=0.44)
    y = ys + th
    ware = M.flat('stoneware', '#d9d2c2', 0.45)
    # laid out from the west end (the left, toward the tub) to the east end, where the plant trails
    Q.bottle(ctx, C, 'A0 shelf flagon', xw + 0.2, y, zp + 0.27, 0.095, 0.5, ware, neck=0.34)
    Q.revolve(ctx, 'A0 shelf flagon glaze', [(0.0955, 0.31), (0.087, 0.335), (0.04, 0.385), (0.0335, 0.40), (0.0335, 0.475)],
              xw + 0.2, y, zp + 0.27, M.flat('ochre_glaze', '#8a6234', 0.25), C, seg=32, cap0=False, cap1=False)
    Q.bottle(ctx, C, 'A0 shelf bottle green', xw + 0.42, y, zp + 0.36, 0.055, 0.36, M.flat('green_glass', '#2f4a3c', 0.08), neck=0.45)
    w, h, lean = 0.5, 0.66, 7.0
    Q.framed_print(ctx, C, 'A0 shelf print', xw + 0.78, y, zp + (0.05 + h * math.sin(math.radians(lean)) + 0.012), w, h, lean, 'south')
    Q.jar(ctx, C, 'A0 shelf jar', xw + 1.08, y, zp + 0.38, 0.075, 0.2, ware)
    Q.bottle(ctx, C, 'A0 shelf bottle amber', xw + 1.2, y, zp + 0.22, 0.07, 0.6, M.flat('amber', '#3a1c08', 0.1), neck=0.42,
             stopper=M.flat('cork', '#9c7a52', 0.9))
    Q.trailing_plant(ctx, C, 'A0 shelf trailing plant', xe - 0.2, y, zp + 0.3, heading=math.pi / 2 - 0.25, fan=(-1.25, 1.0))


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
    """v12 bath. North wall, over the tub's north end and centred on the tub: the nickel towel bar with the striped
    bath towel (it hung on the west wall under the window, where the tub stands now). North wall, just west of the
    door's frame: the light switch (the stone covers its old place on the east wall). South wall, over the vanity's
    wall end: the outlet."""
    fn = K.Frame(0.0, Z0, 0.0, 1.0)            # the painted north wall: u = z - Z0, v = x
    xc = (S.BATH_TUB[0] + S.BATH_TUB[1]) / 2
    u, rb = Q.towel_bar(ctx, fn, C, 'A0 towel bar', xc - BAR_HALF, xc + BAR_HALF, BAR_Y)
    K.draped(ctx, fn, C, 'A0 bath towel', u, u, xc - BAR_HALF + 0.17, xc + BAR_HALF - 0.17, BAR_Y + rb, 1.55, 1.95,
             M.striped('striped_bath', base='#a79d7e', stripe='#3c3b33', pitch_in=1.6, duty=0.34, axis='z'), th=0.055, rc=rb)
    xs = DF[0] - SWITCH_OFF
    K.fbox(ctx, fn, 'A0 switch plate', 0.0, 0.018, xs - 0.19, xs + 0.19, 4.0, 4.38, 'paint_trim', C, bevel=0.006)
    for k in (-1, 1):
        K.fbox(ctx, fn, f'A0 switch rocker {k}', 0.018, 0.026, xs + k * 0.085 - 0.05, xs + k * 0.085 + 0.05, 4.08, 4.30,
               K.CERAMIC, C, bevel=0.004)
    fss = K.Frame(0.0, Z1, 0.0, -1.0)          # the painted south wall: u = Z1 - z, v = -x
    K.outlet(ctx, fss, C, 'A0 outlet', -(X1 - 0.955), 3.6)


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
    sz0 = _walls(ctx)
    out['stone z'] = (round(sz0, 3), round(Z1, 3))             # v12 bath (east wall)
    out['shower door z'] = tuple(round(v, 3) for v in _shower(ctx))
    out['tub bottom y'] = round(_tub(ctx), 3)
    xf = _vanity(ctx, sz0)
    vf = _vanity_front()                                       # v15 vanity: nothing of it stands west of its front line
    out['vanity front x'] = (vf if vf >= S.BATH_VANITY[0] - 0.0005 else
                             f'FAILED: a vanity part stands at x {vf}, west of {S.BATH_VANITY[0]}')
    _toilet(ctx)
    _shelf(ctx)
    out['niche parts'] = _niche(ctx)
    _walls_fittings(ctx)
    out['cans'], out['cans clear of the skylight well'] = _ceiling(ctx)
    out['objects'] = len(ctx.coll(C).all_objects)
    out['stone face x'] = round(xf, 3)
    return out
