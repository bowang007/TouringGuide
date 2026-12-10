"""Primary ensuite (tour stop A0) of zone `baths`; see baths.py for the shared helpers.

Eighteenth round (2026-12-09, "v18 bath"; DESIGN_V18), the owner, of a list of small refinements offered on paper:
"ok put these optimization into it" ("Seven + fan and outlet"; for the window "Frosted lower panes"). NINE fittings
and fixtures in the seventeenth round's layout (the next paragraph), which does not move (numbers:
bl/revision_spec.py, the constants marked "v18 bath"):
  1. a slim nickel STAY from the shower glass's free top corner straight up to the ceiling (a clamp on the glass's
     top edge, a 3/4 in rod, a rose at the ceiling): the 59 in panel had nothing at its top (_shower, Q.glass_stay);
  2. a WALL-HUNG toilet (baths_kit.wall_hung_wc, as in the hall bath and in Bedroom 3's bath) on the same centre
     line, hung on the face of a LEDGE that holds the cistern: 6 in deep, 34 in high, from the west wall to x 3.0,
     painted like the walls, the tile base carried round it (on its face ONE tile, with its own joints), a cap of
     the window sill's white stone and the flush plate lying on the cap; the floor-standing toilet with its tank is
     not built any more (_toilet, _walls);
  3. the paper on a WALL HOLDER on the west wall, 10 3/4 in in front of the bowl; the floor stand is not built any
     more (_toilet);
  4. a 2'-6" TOWEL RAIL on the west wall under the window with two bath towels, each folded in half lengthwise,
     in the linen niche's off-white (_walls_fittings; each is the house's draped towel, K.draped, which
     Q.doubled_towel then makes read as a folded one: the round fold on its south edge, the two layers 1/4 in
     apart on its north edge, a few shallow vertical folds, a woven border in relief above the hem);
  5. the window's three LOWER LITES in frosted glass, the upper three clear (bl/revisions.bath_window builds the
     pane in two pieces; bl/revisions.white_windows lays the grid out over both as before);
  6. a SLOT DRAIN with a tile-in cover along the foot of the shower's back (south) wall; the square grate under
     the rain head is not built any more and the mosaic is whole there (_floor, Q.tile_in_drain);
  7. a warm LIGHT under the head of the shower niche: one lamp, no tape to be seen (_shower, Q.niche_light);
  8. the FAN GRILLE over the shower's entrance, between the two east cans (revision_spec.BATH_EXHAUST; _ceiling);
  9. a second OUTLET, lying on its side in the vanity's marble upstand between the two basins; the cactus stands
     3 in further east, clear of it (_vanity, Q.outlet_sideways).
Everything else is the seventeenth round's, built by the same calls with the same numbers.

Seventeenth round (2026-12-08, "v17 bath"; DESIGN_V17), the owner: "when we enter the primary bathroom, the right hand
side we have sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all placed
vertically. The toilet is close to the window, the tub is in between, and we can see the shower directly from the
door". The SAME pieces, re-arranged inside the same room (numbers: bl/revision_spec.py, the constants marked
"v17 bath"); the room, its door, the linen niche, the window, the skylight, the ceiling beam, the four cans and the
fan grille stayed (the grille moved in the eighteenth round):
  * north wall (the closet wall), west of the door, on the right as one walks in - the stacked STONE, full height,
    from the west wall to a white stop at the door's frame, with the timber beam across it (the tenth / eleventh
    round's vanity wall); the double VANITY of the fifteenth round (the painted break-front cabinet under its
    marble top: the next paragraph), turned onto this wall (x 0.225..6.642, z 18.945..20.695): its 2 in filler at
    the west wall, its finished frame-and-panel end free at the east end, 3 in west of the door's frame, its fronts
    and the break-front facing south; the two oak-framed mirrors and an enamel lamp over each basin; its mat in
    front of it; the outlet on the west wall over its end.
  * south wall (the wall shared with Bedroom 4) - a row, each piece lengthwise north-south, from west to east:
    the TOILET by the window wall, facing north, centre line x 1.725 (18 in from the west wall and from the tub's
    box), the shelf with its still life over it (in the seventeenth round a floor-standing toilet with its tank on
    the wall, and a paper stand against the west wall just in front of the bowl; since the eighteenth round the
    wall-hung bowl on its ledge and the wall holder: above);
    the full-size freestanding oval TUB, 2'-7" x 4'-10" (x 3.225..5.802, z 23.445..28.278), its floor-standing
    filler on its east side near its north end, the towel bar on the wall over its south end;
    the WALK-IN SHOWER, 3'-0" x 5'-0", in the south-east corner straight ahead of the door (x 6.725..9.725,
    z 23.362..28.362): white tile on the east and south walls, ONE fixed frameless low-iron glass panel on its west
    side (in a floor channel and a channel on the south wall's tile; its north edge free and polished), its north
    end OPEN over a flush stone threshold (no door, no glass, no hardware), the exposed nickel set on the east wall
    with the rain head 3.14 ft from the open end (over the seventeenth round's point drain; the drain today: 6
    above), the tiled niche in the south wall facing the door (a real recess: _niche_recess), the white mosaic floor.
  * east wall, south of the linen niche - plain white with the tile base; the light switch beside the niche, two
    robe hooks between it and the shower's tile, the bath mat on the floor before the shower's open end.
  * west wall - the window; plain white with the tile base from the vanity to the south wall; whole again (no
    niche). (Since the eighteenth round the towel rail hangs on it under the window and the paper holder south of
    the window.)
  * where the twelfth to sixteenth rounds' pieces stood (the vanity wall on the east wall, the toilet on the north
    wall, the tub under the window, the shower in the south-west corner): the room's stone floor, the painted
    walls, the white tile base.

Fifteenth round (2026-12-04, "v15 vanity"; DESIGN_V15), the owner: "there are 3 images for the primary bath sink,
you should update the 3D model based on that primary bath sink" (styles/primarybathSink1..3.PNG). ONLY the vanity
unit was rebuilt (_vanity), in the place and envelope it had then (the east wall, x 7.975..9.725, z 21.945..28.362,
top at 34 in). The unit is still this one; since the seventeenth round _vanity builds it for the wall it is given:
  * a floor-standing BREAK-FRONT cabinet in a warm cream satin paint: two sink bays 28 1/2 in wide that stand
    forward and, between them, an 18 in drawer bay that stands 3 in back (BATH_VANITY_BAYS_X, BATH_VANITY_SETBACK),
    a 2 in filler to the side wall it stands against, a recessed plinth, a frame-and-panel end at its free end (the
    first thing seen from the door);
  * each sink bay: a pair of frame-and-panel fronts in a face frame, a small moulding round each panel, one dark
    bronze knob on each near the meeting line; the drawer bay: a reeded ("fluted") top drawer front under the
    top (below a narrow rail: its top edge is 0.55 in under the marble) and two framed drawer fronts, one knob
    each;
  * one white MARBLE top with soft grey veins: over each sink bay it has a 5 in apron with returns and stands
    1 in before the fronts; over the drawer bay its edge is 1 1/4 in thick and stands back with the bay; a 4 in
    upstand at the back, before the proudest stones;
  * two UNDERMOUNT rectangular white basins, each in the middle of its sink bay (BATH_BASINS_X; 3'-10 1/2" between
    their centres, and the mirrors and lamps with them), each with a domed nickel stopper in its drain, and a
    deck-mounted three-piece nickel tap set at each: a tall curved spout between two lever valves;
  * on the top, where they stood on the slab: the cactus, the two hand towels, the soap. The seagrass basket
    and its towels (they stood under the floating slab) are gone: the cabinet goes to the floor.
The oak slab with its carved troughs and single-lever taps is not built any more (baths_primary_kit.deck_tap and
the material `oak` stay: the mirrors' frames are oak).

HISTORY (the layouts below are not built any more; their materials and fixture types are).

Twelfth round (2026-12-01, "v12 bath"; DESIGN_V12), the owner: "when we enter the primary bath, the double sink is
vertically there ... right next to the wall shared with the shared bathroom. On the right hand side, there is the
toilet ... next to the wall shared with the walkin closet. The shower and the bathtub are next to the wall with the
window." The SAME pieces, re-arranged inside the same room (numbers: bl/revision_spec.py, the constants marked
"v12 bath" and the `*_V12` names); the room, its door, the linen niche, the window, the skylight and the ceiling
beam stayed. This layout stood from the twelfth to the sixteenth round:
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
    over the centre drain, the tiled niche in the west wall (bl/revisions.bath_window cut the recess), the white
    mosaic floor behind flush stone thresholds. Two robe hooks on the south wall beyond the open door, a mat before
    the door.
  * four cans (the south-west one inside the shower) and the fan grille between the toilet and the shower.
  * where the eleventh round's row stood on the south wall (shower, toilet, tub, the niche in the south wall) and
    its vanity wall on the north: the room's stone floor, the painted walls, the white tile base; the south wall
    was whole again.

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
The LAYOUT paragraph below is the tenth round's; in the eleventh round its vanity wall, niche, window, beam and
lights still held.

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
frame and glass; the shower niche's recess when the niche is in the west wall), the skylights and
_bath_linen_niche; build_room() itself cuts the niche's recess into the south wall (_niche_recess).
build_primary(), called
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
XW, XE, ZN, ZS = X0 + T, X1 - T, Z0 + T, Z1 - T      # faces of the tile on the east / south wall and of the tile base
#                                                (T thick: it covers the shell's 0.05 ft painted skirting); the painted
#                                                walls' own faces are X0, X1, Z0, Z1
SPL = 0.06                                     # the stone wall's mesh plane (mortar bed) stands this far before the
#                                                painted wall it is on, in front of the shell skirting
ZSP = Z0 + SPL                                 # v17 bath: the stone's mesh plane on the NORTH wall (as in the tenth /
#                                                eleventh round; ninth and twelfth to sixteenth round: on the east
#                                                wall, X1 - SPL)
GX, GZ = S.BATH_SHOWER[0], S.BATH_SHOWER[2]    # v17 bath: the centre line of the shower's WEST glass and the line of its
#                                                open north end (6.725, 23.362)
TILE_W = GX - 0.05                             # v17 bath: the shower tile runs this far west on the south wall (under the
#                                                wall channel of the west glass)
TILE_N = GZ - 0.12                             # ... and this far north on the EAST wall (0.06 ft beyond the threshold
#                                                that lies across the open end)
TRIM = 0.012                                   # width of the white edge profile that ends the tile there
# the room's door (the suite's): the hinged door from the vestibule in the north wall. Its clear opening as DESIGN_V9
# gives it; build_room() reads the outer edges of its jamb liners off the built model (_door_frame)
D0, D1 = S.BATH_FIT_DOOR_X
DF = list(S.BATH_FIT_DOOR_FRAME)               # outer edges of the door's jamb liners (west, east)
STOP_W, STOP_D = 0.06, 0.17                    # the white stop that ends the stone beside the door's frame (v17 bath, as
#                                                in the tenth / eleventh round; twelfth to sixteenth round: at the linen
#                                                niche's south jamb): width, depth off the wall (the proudest stones
#                                                stand 0.153 off it)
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
# v17 bath: the two robe hooks hang on the east wall between the linen niche and the shower's tile, within reach of
# the shower's open end: z of each, height. The mat before the open end: width along it, depth, and its edge's
# distance from the line of the open end (GZ, the middle of the threshold: as far as it lay from the glass line of
# the twelfth round's shower door).
HOOKS_Z, HOOKS_Y = (21.9, 22.5), 5.6
MAT_W, MAT_D, MAT_OFF = 2.0, 1.35, 0.13
# v17 bath: the towel bar hangs on the south wall over the tub's south end, centred on the tub: half length, height.
# The height is 50 in (it was 3.3 ft, 39 5/8 in, on the north wall beside the tub): the tub stands 1 in off this wall
# and the towel hangs over its end, its hem (1.95 ft below the bar) 3 7/8 in above the rim; at 3.3 ft it hung
# through the rim. The switch: east wall, this far south of the linen niche's south jamb (the eleventh round's place).
BAR_HALF, BAR_Y = 0.825, 50.0 / 12
SWITCH_OFF = 0.35
# v18 bath: the paper hangs on a wall holder on the west wall (revision_spec.BATH_PAPER: the roll's middle and its
# height). Q.tp_holder hangs the roll beside its rose: the roll's middle is this far from the rose along the wall.
# The rose and the arm stand NORTH of the roll, toward the room, where they are seen (from the door a roll with its
# fixing behind it looked stuck to the wall); the bar's free end points south, toward the bowl. (Seventeenth round:
# a floor stand against the west wall, its post at x 0.60, z 25.30, its arm toward the bowl.)
PAPER_ROLL_OFF = 0.24
# v18 bath: the towel rail under the window (revision_spec.BATH_TOWEL_RAIL). Q.towel_bar's bar runs RAIL_END beyond
# each post. On it two bath towels, each folded in half lengthwise (a 27 x 54 in towel: 13 1/4 in wide, doubled):
# RAIL_TOWEL = a towel's width along the rail, the gap between the two, a doubled towel's thickness;
# RAIL_TOWEL_DROPS = for each towel how far it hangs behind and before the rail (the hems 13 in above the floor, clear
# of the tile base; the two a little unlike, as hung by hand)
RAIL_END = 0.035
RAIL_TOWEL = (1.10, 0.10, 0.075)
RAIL_TOWEL_DROPS = ((2.05, 2.25), (2.10, 2.21))
# v18 bath: what makes each of the two read as a towel folded in half lengthwise and hung by hand (Q.doubled_towel;
# plain white and left as K.draped makes them they were two smooth boards). For each towel (the south one first):
# RAIL_TOWEL_WAVES = its shallow vertical folds, each (cycles across the width, phase, weight): two to three folds,
# unlike on the two towels, growing from nothing under the rail to RAIL_TOWEL_FOLD (0.3 in, crest to valley) at the
# hem, toward the wall only; RAIL_TOWEL_LAG = how far the outer layer's edge stands back from the inner layer's at
# the open long edge (mean, swing, phase along the towel); RAIL_TOWEL_SKEW = how far its hems hang out of level.
# The fold of each towel is its SOUTH edge; the open edge, where the two layers show 1/4 in apart, is its north
# edge, toward the door. RAIL_TOWEL_BAND = the woven border across the front half's face: from 3 in to 5 1/2 in
# above the hem, the pile 1/16 in back, two raised ribs (relief only: the towels keep the linen niche's terry)
RAIL_TOWEL_WAVES = (((2.2, 0.10, 1.0), (3.7, 0.55, 0.45)), ((2.7, 0.62, 1.0), (1.6, 0.20, 0.5)))
RAIL_TOWEL_FOLD = 0.025
RAIL_TOWEL_LAG = ((0.020, 0.008, 0.0), (0.024, 0.007, 0.4))
RAIL_TOWEL_SKEW = (0.016, -0.012)
RAIL_TOWEL_BAND = (0.25, 0.46, 0.005, 2)
# v18 bath: the shower niche's light (revision_spec.BATH_NICHE_LIGHT): how far the lamp's middle hangs under the head's
# lining (leaning as it does, its upper edge then hangs 0.0025 ft under the lining: no part of it stands in the
# tile), how far behind the wall tile's face it stands (the niche is 0.295 ft deep from that face), its lean toward
# the niche's back in degrees
NICHE_LIGHT = (0.016, 0.07, 40.0)
# v18 bath: the cactus' pot keeps this far from the plate of the outlet in the upstand (it stands on the free end's
# side of the plate), and its radius at the rim
CACTUS_CLEAR, CACTUS_POT_R = 0.15, 0.255
# v15 vanity: the painted break-front cabinet under the marble top (plan numbers: revision_spec.BATH_VANITY,
# BATH_VANITY_BAYS_X, BATH_VANITY_SETBACK, BATH_BASINS_X). Heights and sections, feet:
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
VAN_MAT = (3.4, 1.9, 0.135)                    # v17 bath: the mat before the vanity: length along the wall, depth, and how
#                                                far its edge lies before the vanity's front line (twelfth to sixteenth
#                                                round: 0.15 ft behind that line, in the toe space)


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
    linen niche get the room's stone; the shower floor and its flush thresholds lie on it, with the drain."""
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
    e = 0.06                                   # half width of the threshold strips
    # v17 bath: the shower is in the south-east corner (the mosaic runs under the tile of the east and south walls).
    # Threshold N lies across the open north end, from under the west glass to the east wall's tile; threshold W
    # lies under the west glass
    K.box(ctx, 'A0 shower floor', GX + e, X1, FL, FL + 0.012, GZ + e, Z1, M.shower_mosaic(), C)
    K.box(ctx, 'A0 shower threshold N', GX - e, XE, FL, THR, GZ - e, GZ + e, M.sill(), C, bevel=0.006)
    K.box(ctx, 'A0 shower threshold W', GX - e, GX + e, FL, THR, GZ + e, ZS, M.sill(), C, bevel=0.006)
    # v18 bath: a linear drain with a tile-in cover along the foot of the south (niche) wall, in place of the square
    # grate under the rain head. The mosaic is one flat box (it was whole under the grate): it stays as it is, flat
    dx, dz = S.BATH_SHOWER_DRAIN
    dl, dw = S.BATH_SHOWER_DRAIN_SIZE
    Q.tile_in_drain(ctx, C, 'A0 shower drain', dx - dl / 2, dx + dl / 2, dz, FL + 0.012, dw, M.shower_mosaic())
    return n


# ------------------------------------------------------------------------------------ walls
def _niche_recess():
    """v17 bath (the eleventh round's cut, restored). The shower niche (revision_spec.BATH_SHOWER_NICHE) is a real
    recess in the bath face of the SOUTH wall (shell piece `Old front wall below ensuite`, 0.36 ft thick, the wall to
    Bedroom 4), inside the shower in the south-east corner. The piece is split round it as bl/revisions.bath_window
    splits the west wall when the niche is there: west of the niche (the piece that keeps the name), east of it,
    below, above, and a 0.11 ft back toward Bedroom 4 (copies: same paint, same `scene_index`). Bedroom 4's face of
    the wall stays one plane."""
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
    linen niche. The ceiling is the shell's white ceiling. Returns the stone's east end (x)."""
    if S.BATH_SHOWER_NICHE_WALL != 'south' or S.BATH_STONE_WALL != 'north':
        raise RuntimeError('v17 bath: the shower niche is built in the south wall and the stone on the north wall '
                           '(BATH_SHOWER_NICHE_WALL, BATH_STONE_WALL)')
    nx0, nx1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    # the tile base's material is the tenth round's, joints where they have been since (a vertical joint at z 26.862
    # on the west wall: the centre line of that round's niche)
    vz0, vz1 = S.BATH_SHOWER_NICHE_V9[:2]
    tile = M.shower_tile(a0_ft=-(vz0 + vz1) / 2, floor_ft=FL)
    tile_s = M.shower_tile(a0_ft=-GX, floor_ft=FL, name='shower_tile_south')    # v17 bath. South wall: its joints fall
    #                                    on the west glass line (x 6.725, behind the glass's wall channel) and 4 ft
    #                                    west of it (x 2.725), so the shower's 3 ft is ONE tile wide
    tile_e = M.shower_tile(a0_ft=S.BATH_SHOWER_SET_Z, floor_ft=FL, name='shower_tile_east')   # v17 bath. East wall:
    #                                    one joint, on the line of the set's riser and the rain head (v18 bath: the
    #                                    same number under its own name; the drain is elsewhere now)
    # --- shower (v17 bath): white tile, full height, on the south wall (with the niche) and the east wall. On each
    # wall the tile runs a little past the shower's edge and ends on a white edge profile: on the south wall behind
    # the west glass's wall channel, on the east wall 0.06 ft north of the threshold across the open end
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
    # covers the shell's painted skirting). v17 bath: West wall: from the stone to the south wall (past the vanity's
    # wall end, under the window, beside the toilet). South wall: from the toilet's ledge to the shower's edge trim
    # (behind the tub; until the seventeenth round from the west wall). East wall: from the linen niche's corner to
    # the shower's edge trim. North wall: from the door's frame east, on into the niche; then the niche's back and
    # its south side, which meets the east wall's run on the outside corner. The stone wall has no base.
    # v18 bath: the toilet's ledge stands in the south-west corner (revision_spec.BATH_WC_LEDGE; _toilet builds it).
    # The south wall's base starts at the ledge's east return and does not run behind the ledge; the base goes
    # round the ledge instead: along its face, from the west wall's base to the outside corner, and along its east
    # return to the south wall's base. (The west wall's base is the one piece it was: its last 5 1/4 in lie in the
    # ledge, out of sight, and the ledge's base starts on its face.)
    lx0, lx1, lz0, lz1 = S.BATH_WC_LEDGE
    _skin(ctx, 'A0 tile base west', 'x', X0, XW, ZSP, ZS, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base south', 'z', ZS, Z1, lx1, TILE_W - TRIM, FL, BASE_Y, tile_s, C)
    # (the face's base is ONE tile: its joints fall on the ledge's outside corner and 4 ft west of it, in the wall.
    # With the south wall's joints, x 6.725 and 2.725, a joint stood on the face 4 in from the corner)
    tile_l = M.shower_tile(a0_ft=-(lx1 + T), floor_ft=FL, name='shower_tile_ledge')
    _skin(ctx, 'A0 tile base ledge', 'z', lz0 - T, lz0, XW, lx1 + T, FL, BASE_Y, tile_l, C)
    _skin(ctx, 'A0 tile base ledge return', 'x', lx1, lx1 + T, lz0, ZS, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base east', 'x', XE, X1, NZ1 - T, TILE_N - TRIM, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base north', 'z', Z0, ZN, DF[1], NX1, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base niche back', 'x', NX1 - T, NX1, ZN, NZ1 - T, FL, BASE_Y, tile, C)
    _skin(ctx, 'A0 tile base niche south', 'z', NZ1 - T, NZ1, X1, NX1, FL, BASE_Y, tile, C)
    # --- north wall (v17 bath): stacked stone, full height, from the west wall to the stop beside the door's frame:
    # a dense grid (~1cm) the material displaces in world space; its west end stands a hair inside the painted west
    # wall, its east end a hair inside the stop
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
    """v17 bath. The walk-in shower in the south-east corner: one fixed glass panel on its west side, the north end
    open toward the room's door; the set on the east wall, the niche's bottles, the robe hooks, the mat. v18 bath:
    a stay from the glass's free top corner to the ceiling, and the niche's light. Returns the z of the glass's
    free north edge and of its south end."""
    ni = M.nickel()
    # west side: ONE fixed panel (5'-0") from the line of the open end, where its free polished edge stands (no
    # post, nothing on the edge), to a channel on the south wall's tile; it stands in a floor channel on the
    # threshold (the channel's north end a hair beyond the glass's edge: no two faces in one plane)
    zg0, zg1 = GZ, ZS - 0.02
    Q.glass_panel(ctx, C, 'A0 shower glass west', (GX, zg0), (GX, zg1), GY0, GY1)
    Q.u_channel(ctx, C, 'A0 shower channel west', (GX, zg0 - 0.004), (GX, ZS - 0.01), THR)
    K.box(ctx, 'A0 shower channel wall', GX - 0.0375, GX + 0.0375, THR, GY1, ZS - 0.065, ZS, ni, C, bevel=0.006)
    # v18 bath: the 59 in panel is held at its free top corner by ONE slim nickel stay straight up to the ceiling
    # (the glass trade allows 30 to 36 in with that corner free): a small clamp on the glass's top edge just inside
    # its free north edge, the rod, a rose at the ceiling. Nothing goes to a wall and nothing crosses the open end
    Q.glass_stay(ctx, C, 'A0 shower stay', GX, zg0 + S.BATH_GLASS_STAY[0], GY1, CEIL, d=S.BATH_GLASS_STAY[1])
    # north end: OPEN over the whole 3'-0" (no glass, no door, no hardware); threshold N lies across it (_floor)
    # exposed nickel set on the east wall, the rain head 3.14 ft from the open end (so that the water stays in),
    # the hand shower on its riser
    fs = K.Frame(XE, 0.0, -1.0, 0.0)           # the east wall's tile face: u = XE - x, v = z
    Q.exposed_shower(ctx, fs, C, 'A0 shower set', S.BATH_SHOWER_SET_Z, y_valve=3.6, y_top=6.72, reach=1.31,
                     head_r=0.36, hand_y=4.55)
    # the niche's bottles (its sill top is the shelf), as they stood in the eleventh round: the bottles on the
    # west, the soap on the east
    nx0, nx1, ny0, ny1, dep = S.BATH_SHOWER_NICHE
    ys, zc = ny0 + 0.035, Z1 + dep / 2 - 0.035
    Q.bottle(ctx, C, 'A0 niche bottle 0', nx0 + 0.3, ys, zc, 0.085, 0.56, M.flat('stoneware', '#d9d2c2', 0.45), neck=0.36,
             stopper=ni)
    Q.bottle(ctx, C, 'A0 niche bottle 1', nx0 + 0.56, ys, zc - 0.01, 0.075, 0.48, M.flat('amber', '#3a1c08', 0.1), neck=0.4,
             stopper=ni)
    K.box(ctx, 'A0 niche soap', nx1 - 0.48, nx1 - 0.2, ys, ys + 0.07, zc - 0.08, zc + 0.07, M.flat('soap', '#e6dcc6', 0.6), C,
          bevel=0.025)
    # v18 bath: a warm LED strip tucked under the niche's head, near its front, centred on the niche and turned
    # toward its back: the tiled back reads gently brighter than the wall round it. One lamp does it (light only)
    ll, lk, lw = S.BATH_NICHE_LIGHT
    ld, lb, lt_ = NICHE_LIGHT
    Q.niche_light(ctx, C, 'A0 niche light', (nx0 + nx1 - ll) / 2, (nx0 + nx1 + ll) / 2, ny1 - 0.02 - ld, ZS + lb, lt_, lw, lk)
    # two robe hooks on the east wall between the linen niche and the shower's tile, within reach of the open end
    fe = K.Frame(X1, 0.0, -1.0, 0.0)           # the painted east wall: u = X1 - x, v = z
    for i, zz in enumerate(HOOKS_Z):
        K.fcyl(ctx, fe, f'A0 robe hook {i} rose', 0.012, zz, HOOKS_Y, 0.065, 0.024, 'u', ni, C, verts=40)
        K.fcyl(ctx, fe, f'A0 robe hook {i} peg', 0.10, zz, HOOKS_Y, 0.022, 0.2, 'u', ni, C)
        K.fcyl(ctx, fe, f'A0 robe hook {i} knob', 0.20, zz, HOOKS_Y, 0.04, 0.024, 'u', ni, C, verts=40)
    # the woven bath mat before the open end (the vanity's mat, smaller, without fringe), its length along the
    # opening, centred on the shower's width
    xm = (GX + X1) / 2
    K.box(ctx, 'A0 bath mat', xm - MAT_W / 2, xm + MAT_W / 2, FL, FL + 0.03, GZ - MAT_OFF - MAT_D, GZ - MAT_OFF, M.jute('x'), C,
          bevel=0.01)
    return zg0, zg1


# ------------------------------------------------------------------------------------ tub
def _tub(ctx):
    """v17 bath. South wall, in the middle of the row: the full-size freestanding oval tub, long axis north-south,
    the overflow on its west inner wall, and its floor-standing filler on its east side near its north end,
    between the rim and the shower's glass (reached from the floor north of the tub), the spout reaching west over
    the rim."""
    parts, yb = Q.freestanding_tub(ctx, C, 'A0 tub', *S.BATH_TUB, FL, S.BATH_TUB_RIM_Y, S.BATH_TUB_BASIN,
                                   axis=S.BATH_TUB_AXIS, overflow=-1.0)
    fx, fz = S.BATH_TUB_FILLER
    Q.tub_filler(ctx, C, 'A0 tub filler', fx, fz, FL, toward=-1.0, toward_z=0.0)
    return yb


# ------------------------------------------------------------------------------------ vanity wall
def _vanity(ctx, wall, env, bays, basins, send, outlet=None):
    """v15 vanity, turned in the seventeenth round (v17 bath). The vanity on the wall `wall` ('north': today, the
    closet wall; 'east': where it stood from the twelfth to the sixteenth round): the painted break-front cabinet
    under one marble top (the module docstring; heights and sections: the VAN_* constants above), two undermount
    basins with a three-piece tap set each, and what stands on the top. On the stone above it: the oak-framed
    mirrors and the timber beam with two enamel lamps; mirrors and lamps stand on the basins' centre lines, which
    are the middles of the sink bays. The mat lies before it, centred on the two basins.
    The plan numbers are arguments, so that a later round can turn the cabinet again: `env` = its envelope (x0, x1,
    z0, z1: revision_spec.BATH_VANITY), `bays` = the four bay lines along the wall in plan feet
    (BATH_VANITY_BAYS_X: the free end, the two sides of the drawer bay, the filler's edge, in either order),
    `basins` = the two basin centres along the wall (the first is the one by the wall end), `send` = the stone's
    end at its stop (the stop's face toward the stone), where the wall beam ends.
    Everything is laid out in the wall's frame (u out of the wall, v along it) from `a`, the distance along the wall
    from the cabinet's FREE end toward the side wall its filler stands against: the free end is a = 0, the wall
    a = 6.417. On the east wall v (= z) grew with a. On the north wall the free end is the east end and v (= x) falls
    with a: that is the mirror image the turn asks for (the fronts and the break-front toward the room, the filler
    at the west wall, the finished end by the door); every builder used is symmetric along v, so the numbers in
    (u, a, y) are the fifteenth round's, one for one.
    v18 bath: `outlet` = the plan coordinate along the wall of a second outlet's centre (revision_spec.
    BATH_VANITY_OUTLET_X), a duplex lying on its side on the face of the marble upstand, centred in its height;
    the cactus then stands CACTUS_CLEAR beyond the plate on the free end's side, if it stood nearer. With None
    (as the fifteenth and seventeenth rounds built it) no outlet is made and the cactus stands where it stood.
    Returns the plan coordinate of the proudest stones' faces."""
    vx0, vx1, vz0, vz1 = env
    if wall == 'north':                        # v17 bath (the tenth / eleventh round's vanity wall)
        fw = K.Frame(0.0, Z0, 0.0, 1.0)        # the north wall's painted face: u = z - Z0 (out of the wall), v = x
        uF = vz1 - Z0                          # the marble's front over the sink bays: 1.75 (z 20.695)
        vF, vW, sg, along = vx1, max(vx0, X0), -1.0, 'x'       # the free east end (x 6.642), the west wall's face
    elif wall == 'east':                       # the twelfth to sixteenth round's vanity wall
        fw = K.Frame(X1, 0.0, -1.0, 0.0)       # the east wall's painted face: u = X1 - x (out of the wall), v = z
        uF = X1 - vx0                          # 1.75 (x 7.975)
        vF, vW, sg, along = vz0, min(vz1, Z1), 1.0, 'z'        # the free north end, the south wall's face
    else:
        raise RuntimeError(f'the vanity is built on the north or on the east wall, not on {wall!r}')

    def V(a):                                  # a (from the free end) -> v along the wall
        return vF + sg * a

    def bx(u0, u1, a0, a1, y0, y1):            # a box in (u, a, y) -> (u0, u1, v0, v1, y0, y1) for Q.slabs
        return (u0, u1, min(V(a0), V(a1)), max(V(a0), V(a1)), y0, y1)

    def span(a0, a1):                          # an interval along the wall -> (v0, v1), v0 < v1
        return min(V(a0), V(a1)), max(V(a0), V(a1))

    aW = abs(vW - vF)                          # the side wall's face: 6.417
    b0, b1, b2, b3 = sorted(abs(b - vF) for b in bays)     # sink bay b0..b1 | drawer bay b1..b2 | sink bay b2..b3 | filler
    if b0 > 1e-6 or not (b0 < b1 < b2 < b3 < aW):
        raise RuntimeError('v17 bath: the vanity bays do not fit BATH_VANITY')
    ab = [abs(b - vF) for b in basins]         # 0: by the wall end, 1: by the free end
    yt = VAN_TOP_Y
    uS = SPL + M.stone_relief_ft(1.0)          # the proudest stones' faces
    paint, marble = M.cabinet_paint(), M.marble()
    t, g, e = VAN_T, VAN_GAP, VAN_EDGE
    # --- planes (u, off the wall's painted face) and levels
    uB = SPL - 0.008                           # the back of everything: a hair behind the stone's mesh plane
    uU = uS + VAN_UPSTAND[1]                   # the upstand's face
    uD = uF - VAN_OVER                         # the sink bays' fronts (on the north wall: z 20.612)
    uT2 = uF - S.BATH_VANITY_SETBACK           # the top's edge over the drawer bay (on the north wall: z 20.445)
    uD2 = uT2 - VAN_OVER                       # the drawer bay's fronts (on the north wall: z 20.362)
    aS = aW + 0.01                             # the wall end: a hair inside the painted side wall
    yA, yE = yt - VAN_APRON, yt - e            # underside of the aprons, underside of the top
    yP = VAN_PLINTH_Y
    cN0, cN1, cS0 = b0 + VAN_SIDE, b1 - VAN_SIDE, b2 + VAN_SIDE     # the cabinet's free end; the sink bays' inner sides
    # --- the marble: ONE piece. The top (its edge stands back over the drawer bay), an apron before each sink bay
    # with returns on the bay's sides (the free-end bay's outer return is the free end; the wall-end bay's apron
    # runs into the side wall), the upstand at the back, before the proudest stones and let into the mortar bed
    P = Q.Parts()
    Q.slabs(P, fw, [bx(uB, uF, b0, b1, yE, yt), bx(uB, uT2, b1, b2, yE, yt), bx(uB, uF, b2, aS, yE, yt),
                    bx(uF - e, uF, b0, b1, yA, yE), bx(uF - e, uF, b2, aS, yA, yE),
                    bx(uB, uF, b0, b0 + e, yA, yE), bx(uB, uF, b1 - e, b1, yA, yE), bx(uB, uF, b2, b2 + e, yA, yE),
                    bx(uB, uU, b0, aS, yt, yt + VAN_UPSTAND[0])])
    top = P.build(ctx, 'A0 vanity top', [marble], C)
    # --- basins: undermount, each in the middle of its sink bay; the cut-out's edge a little proud of the bowl's
    # wall; the tap set behind it on the same centre line
    ha, hb, bd, br = VAN_BASIN
    uc = uF - VAN_BASIN_FRONT - ha             # the bowls' centre line (on the north wall: z 19.934)
    ut = uc - ha - VAN_TAP_BACK                # the taps' line (on the north wall: z 19.288)
    for i, aa in enumerate(ab):
        cut = Q.rrect_prism(ctx, fw, C, f'A0 vanity cutter {i}', uc, V(aa), yE - 0.06, yt + 0.06, ha - VAN_CUT_PROUD,
                            hb - VAN_CUT_PROUD, br - VAN_CUT_PROUD)
        K.bool_cut(top, cut)
        Q.undermount_basin(ctx, fw, C, f'A0 vanity basin {i}', uc, V(aa), yE, ha, hb, bd, br)
        Q.widespread_tap(ctx, fw, C, f'A0 tap {i}', ut, V(aa), yt, *VAN_TAP)
    # v15 repair: no loop slide. With it the bevel narrowed the round-over of the top's edge over the drawer bay
    # to 0.0033 ft on the top (0.01 asked) and left a creased quad at each inner corner of the break-front
    ctx.add_bevel(top, 0.01, 3).loop_slide = False
    # --- the cabinet: ONE piece in the cabinet's paint. Face frames of the three bays (the sink bays' in the plane
    # uD, the drawer bay's uD2), the sink bays' sides in the break-front, the frame-and-panel end at the free end,
    # the filler to the side wall (one with the wall-end bay's face frame) and a bottom under each bay. Their heads
    # stand a hair inside the marble
    hw = min(ab[1] - cN0, cN1 - ab[1], ab[0] - cS0, b3 - ab[0]) - VAN_STILE     # half an opening: the pair of fronts
    #                                    stands on the basin's centre line (1.0525: fronts 12 7/16 in wide)
    yO0, yO1 = yP + VAN_RAIL[0], yA - VAN_RAIL[1]           # the sink bays' openings (0.485 .. 2.313)
    dv0, dv1 = cN1 + VAN_STILE, cS0 - VAN_STILE             # the drawer bay's openings (a 2.47 .. 3.78)
    yF1 = yE - VAN_RAIL[3]                                  # the reeded front's opening: under the top, below its rail
    yF0 = yF1 - VAN_FLUTED - 2 * g
    hd = (yF0 - VAN_RAIL[2] - yO0 - VAN_RAIL[2]) / 2        # each of the two drawer openings below it
    dy = [(yF0, yF1), (yO0 + hd + VAN_RAIL[2], yF0 - VAN_RAIL[2]), (yO0, yO0 + hd)]      # top to bottom
    eu0, eu1 = uS + VAN_FRONT_STILE[0], uD - VAN_FRONT_STILE[0]        # the end's panel opening
    ey0, ey1 = yP + VAN_FRONT_STILE[0], yA - VAN_FRONT_STILE[0]
    big = 5.0
    P = Q.Parts()
    Q.slabs(P, fw,
            [bx(uD - t, uD, cN0, cN1, yP, yA + 0.01), bx(uD2 - t, uD, cN1 - t, cN1, yP, yA + 0.01),       # free-end bay, its side
             bx(uD2 - t, uD2, cN1, cS0, yP, yE + 0.01),                                                    # drawer bay
             bx(uD2 - t, uD, cS0, cS0 + t, yP, yA + 0.01),                                                 # wall-end bay's side
             bx(uD - t, uD, cS0, aS, yP, yA + 0.01),                                                       # wall-end bay + filler
             bx(uB, uD, cN0, cN0 + t, yP, yA + 0.01),                                                      # the free end
             bx(uB, uD, cN0, cN1, yP, yP + 0.02), bx(uB, uD2, cN1, cS0, yP, yP + 0.02), bx(uB, uD, cS0, aS, yP, yP + 0.02)],
            holes=[bx(uD - big, uD + big, ab[1] - hw, ab[1] + hw, yO0, yO1), bx(uD - big, uD + big, ab[0] - hw, ab[0] + hw, yO0, yO1),
                   bx(eu0, eu1, cN0 - big, cN0 + t, ey0, ey1)] +
                  [bx(uD2 - big, uD2 + big, dv0, dv1, y0, y1) for y0, y1 in dy])
    ox, oz = fw.w(0.0, V(cN0))                 # on the wall's face, in the plane of the free end's face
    fN = K.Frame(ox, oz, -sg * fw.lx, -sg * fw.lz)         # the free end's face: u = out of the end, v = sg * (fw's u)
    Q.panel_inset(P, fN, 0.0, min(sg * eu0, sg * eu1), max(sg * eu0, sg * eu1), ey0, ey1)
    P.build(ctx, 'A0 vanity cabinet', [paint], C, bevel=0.004)
    # the plinth: 4 in high, 2 in behind the fronts and the free end, following the break-front; solid to the
    # stone and into the side wall (nothing is seen through it), its head a hair inside the cabinet's bottom
    pin = VAN_PLINTH_IN
    P = Q.Parts()
    Q.slabs(P, fw, [bx(uB, uD - pin, cN0 + pin, cN1 - pin, FL, yP + 0.01), bx(uB, uD2 - pin, cN0 + pin, aS, FL, yP + 0.01),
                    bx(uB, uD - pin, cS0 + pin, aS, FL, yP + 0.01)])
    P.build(ctx, 'A0 vanity plinth', [paint], C, bevel=0.004)
    # the dark behind the fronts' gaps: a board just behind each bay's face frame
    P = Q.Parts()
    for a0, a1, y0, y1, uu in ((ab[1] - hw, ab[1] + hw, yO0, yO1, uD), (ab[0] - hw, ab[0] + hw, yO0, yO1, uD),
                               (dv0, dv1, yO0, yF1, uD2)):
        Q.slabs(P, fw, [bx(uu - t - 0.03, uu - t - 0.002, a0 - 0.04, a1 + 0.04, y0 - 0.04, y1 + 0.04)])
    P.build(ctx, 'A0 vanity reveal', [M.reveal()], C, sharp_deg=30.0)
    # the fronts, set in their face frames with a 1/8 in reveal all round, flush with them; the knobs (one piece)
    KN = Q.Parts()
    for i, aa in enumerate(ab):                # sink bays: a pair of frame-and-panel fronts (front 0 on the free end's
        #                                        side), a knob on each by the meeting line
        for k, (a0, a1) in enumerate(((aa - hw + g, aa - g / 2), (aa + g / 2, aa + hw - g))):
            P = Q.Parts()
            Q.panel_front(P, fw, uD, *span(a0, a1), yO0 + g, yO1 - g, t, VAN_FRONT_STILE[0])
            P.build(ctx, f'A0 vanity bay {i} front {k}', [paint], C, bevel=0.004)
            Q.knob(KN, fw, uD, V((a1 - VAN_FRONT_STILE[0] / 2) if k == 0 else (a0 + VAN_FRONT_STILE[0] / 2)),
                   yO1 - g - VAN_KNOB_DROP)
    am = (dv0 + dv1) / 2
    for k, (y0, y1) in enumerate(dy):          # drawer bay: the reeded front, two framed fronts; a knob in the middle of each
        P = Q.Parts()
        if k == 0:
            uk = Q.fluted_front(P, fw, uD2, *span(dv0 + g, dv1 - g), y0 + g, y1 - g, t)
        else:
            Q.panel_front(P, fw, uD2, *span(dv0 + g, dv1 - g), y0 + g, y1 - g, t, VAN_FRONT_STILE[1])
            uk = uD2 - Q.PANEL_STEP - Q.PANEL_DROP
        P.build(ctx, f'A0 vanity drawer front {k}', [paint], C, bevel=0.003)
        Q.knob(KN, fw, uk, V(am), (y0 + y1) / 2)
    KN.build(ctx, 'A0 vanity knobs', [M.bronze()], C, sharp_deg=40.0)
    # mirrors, hung on the stone, one over each basin (their backs stand 0.006 ft before the proudest stones)
    fm = K.Frame(*fw.w(uS + 0.006, 0.0), fw.dx, fw.dz)
    for i, aa in enumerate(ab):
        Q.wood_mirror(ctx, fm, C, f'A0 mirror {i}', V(aa) - 1.0, V(aa) + 1.0, 3.85, 6.35)
    # the beam across the stone above the mirrors, let into it: from the side wall to the stop at the stone's other
    # end (its end stands 0.02 inside the stop's width); a lamp over each basin on its face
    ub = SPL - BEAM_BACK + BEAM_D / 2          # the beam's centre line
    e0, e1 = sorted((V(aW + 0.02), send - sg * (STOP_W - 0.02)))
    Q.hewn_beam(ctx, 'A0 wall beam', along, e0, e1, fw.w(ub, 0.0)[1 if along == 'x' else 0], BEAM_Y[0], BEAM_Y[1], BEAM_D,
                M.beam(), C, seed=1.3)
    fl = K.Frame(*fw.w(ub + BEAM_D / 2 - 0.01, 0.0), fw.dx, fw.dz)
    for i, aa in enumerate(ab):
        Q.enamel_lamp(ctx, fl, C, f'A0 lamp {i}', V(aa), (BEAM_Y[0] + BEAM_Y[1]) / 2)
    # on the top, where they stood on the slab (their places are measured from the middle between the basins and
    # from the wall-end basin, as before): over the drawer bay a barrel cactus in a galvanised bucket (toward the
    # free end), two folded striped hand towels (toward the wall end), and the soap 0.22 ft beyond the wall-end
    # basin's edge, toward the middle
    am = (ab[0] + ab[1]) / 2
    ac = am - 0.35                             # the cactus, from the free end
    if outlet is not None:
        # v18 bath: the second outlet, on its side on the upstand's face between the two basins, centred in the
        # upstand's height. The cactus moves toward the free end by the least that leaves the plate in clear
        # view: its pot's rim CACTUS_CLEAR beyond the plate (on the north wall: 3 in east, to x 4.115)
        fu = K.Frame(*fw.w(uU, 0.0), fw.dx, fw.dz)
        half = Q.outlet_sideways(ctx, fu, C, 'A0 outlet upstand', outlet, yt + VAN_UPSTAND[0] / 2)
        ac = min(ac, abs(outlet - vF) - half - CACTUS_CLEAR - CACTUS_POT_R)
    cx, cz = fw.w(uS + 0.36, V(ac))
    Q.bucket(ctx, C, 'A0 cactus pot', cx, yt, cz, 0.25, 0.40, M.galvanised())
    Q.revolve(ctx, 'A0 cactus soil', [(0.225, 0.345), (0.02, 0.355)], cx, yt, cz, M.flat('soil', '#3a2e24', 0.95), C,
              seg=32, cap0=False, cap1=True)
    Q.barrel_cactus(ctx, C, 'A0 cactus', cx, yt + 0.33, cz, 0.2, 0.78)
    # (the stripes run across the towel's length, which lies along the wall: on the north wall the linen niche's
    # material `striped_hand`; along the east wall it was `striped_hand_ns`)
    if along == 'x':
        st, rot = M.striped('striped_hand', base='#cfc4a8', stripe='#4a4a40', pitch_in=1.25, duty=0.3, axis='x'), 0.0
    else:
        st, rot = M.striped('striped_hand_ns', base='#cfc4a8', stripe='#4a4a40', pitch_in=1.25, duty=0.3, axis='y'), math.pi / 2
    tx, tz = fw.w((uF + uS) / 2 + 0.07, V(am + 0.5))       # on the line the slab's troughs stood on
    K.folded_towel(ctx, C, 'A0 hand towel 0', tx, yt, tz, 0.62, 0.5, 0.06, rot, st)
    K.folded_towel(ctx, C, 'A0 hand towel 1', tx, yt + 0.06, tz, 0.6, 0.48, 0.06, rot + 0.04, st)
    sx, sz = fw.w(uS + 0.2, V(ab[0] - hb - 0.22))
    K.bottle(ctx, C, 'A0 soap', sx, yt, sz, r=0.1, h=0.5, mat=M.flat('amber', '#3a1c08', 0.1))
    for nm in ('A0 soap pump', 'A0 soap pump head'):         # nickel pump to match the fittings
        ob = bpy.data.objects.get(nm)
        if ob is not None and len(ob.data.materials):
            ob.data.materials[0] = M.nickel()
    # fringed woven mat in front of the vanity, its length along the wall, centred on the two basins, its edge
    # VAN_MAT[2] before the vanity's front line (v17 bath; from the twelfth to the sixteenth round it lay 0.15 ft
    # behind that line, in the toe space, to keep off the bath mat before the shower door)
    ml, md, mo = VAN_MAT
    (xa, za), (xb, zb) = fw.w(uF + mo, V(am - ml / 2)), fw.w(uF + mo + md, V(am + ml / 2))
    mx0, mx1, mz0, mz1 = min(xa, xb), max(xa, xb), min(za, zb), max(za, zb)
    K.box(ctx, 'A0 rug woven', mx0, mx1, FL, FL + 0.03, mz0, mz1, M.jute(along), C, bevel=0.01)
    if along == 'x':
        Q.fringe(ctx, C, 'A0 rug fringe W', mx0 + 0.01, mz0 + 0.02, mz1 - 0.02, FL + 0.012, -1, seed=1.0)
        Q.fringe(ctx, C, 'A0 rug fringe E', mx1 - 0.01, mz0 + 0.02, mz1 - 0.02, FL + 0.012, 1, seed=4.0)
    else:
        Q.fringe(ctx, C, 'A0 rug fringe N', mz0 + 0.01, mx0 + 0.02, mx1 - 0.02, FL + 0.012, -1, seed=4.0, axis='z')
        Q.fringe(ctx, C, 'A0 rug fringe S', mz1 - 0.01, mx0 + 0.02, mx1 - 0.02, FL + 0.012, 1, seed=1.0, axis='z')
    return fw.w(uS, 0.0)[1 if along == 'x' else 0]


def _vanity_front(wall, env):
    """v15 vanity, v17 bath. How far the vanity's parts (cabinet, top, basins, taps) stand out as built: the plan
    coordinate of their outermost point (north wall: the greatest z; east wall: the least x) and whether it keeps
    within the envelope's front line."""
    from ..revisions import bbox
    bpy.context.view_layer.update()            # (for a part that is placed by its object matrix)
    bs = [bbox(ob) for ob in bpy.data.collections[C].all_objects
          if ob.type == 'MESH' and len(ob.data.vertices) and re.match(r'A0 (vanity|tap) ', ob.name)]
    if wall == 'north':
        f = round(float(max(b[5] for b in bs)), 4)
        return f, f <= env[3] + 0.0005
    f = round(float(min(b[0] for b in bs)), 4)
    return f, f >= env[0] - 0.0005


def _toilet(ctx):
    """v18 bath. South wall, at the west end of the row, by the window wall: a WALL-HUNG bowl (the house's own,
    baths_kit.wall_hung_wc: pan and closed seat) on the seventeenth round's centre line, facing north, hung on the
    face of a low LEDGE that holds the cistern (revision_spec.BATH_WC_LEDGE: against the south wall behind the bowl,
    from the west wall to its east return, 6 in deep, 34 in high: a low carrier frame). The ledge is painted like
    the room's walls (its west end and its back stand a hair inside those walls; _walls carries the tile base round
    its face and its return); its top is a thin cap of the window sill's white stone with a slight nose over the
    face and the return; the matt white flush plate with its two buttons lies on the cap, centred on the bowl.
    The ledge stands behind the bowl: it is beside nothing and hides nothing. The floor-standing toilet with its
    tank and flush button (baths_kit.skirted_wc) is not built any more.
    The paper hangs on a wall holder on the west wall (revision_spec.BATH_PAPER): the roll's middle 10 3/4 in in
    front of the bowl's front edge and 4 in south of the window's south jamb, 26 in up, the floor clear below it;
    its rose and arm on the roll's north side, the bar's free end toward the bowl; the floor stand (Q.tp_stand) is
    not built any more.
    Returns the bowl's front edge (z) as built."""
    from ..revisions import bbox
    lx0, lx1, lz0, lz1 = S.BATH_WC_LEDGE
    yc = S.BATH_WC_LEDGE_Y
    ct, cn = S.BATH_WC_LEDGE_CAP
    _box(ctx, 'A0 ledge', lx0 - 0.01, lx1, FL, yc - ct, lz0, lz1 + 0.01, 'paint_wall', C)
    cap = _box(ctx, 'A0 ledge cap', lx0 - 0.01, lx1 + cn, yc - ct, yc, lz0 - cn, lz1 + 0.01, 'quartz_white', C)
    ctx.add_bevel(cap, 0.008, 2)
    pw, pd = S.BATH_FLUSH_PLATE
    Q.top_flush_plate(ctx, C, 'A0 flush plate', S.BATH_TOILET_X, (lz0 + lz1) / 2, yc, pw, pd)
    fw = K.Frame(S.BATH_TOILET_X, lz0, 0.0, -1.0)            # the ledge's face: u = out of it (north), v = centre line - x
    wc = K.wall_hung_wc(ctx, fw, C, 'A0 WC')
    pz, py = S.BATH_PAPER
    fwm = Q.mirrored(K.Frame(X0, 0.0, 1.0, 0.0))             # the painted west wall, turned round: u = x - X0, v = z
    Q.tp_holder(ctx, fwm, C, 'A0 paper', pz - PAPER_ROLL_OFF, py)
    bpy.context.view_layer.update()
    return round(float(min(bbox(ob)[4] for ob in wc)), 4)


def _shelf(ctx):
    """v17 bath. South wall, over the toilet (it goes with the toilet): the reclaimed-timber shelf on forged iron
    brackets with its small still life (stoneware and glass bottles, a framed botanical print, a trailing
    succulent), as it hung over the toilet in the eleventh round: every piece stands where it stood, seen facing
    the wall."""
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
    # laid out from the east end (the left, toward the tub) to the west end, where the plant trails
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
    """v17 bath. South wall, over the tub's south end and centred on the tub: the nickel towel bar with the striped
    bath towel. East wall, just south of the linen niche (beside the way in, on the door's latch side): the light
    switch, where the eleventh round had it (the stone covers the place beside the door's frame on the north
    wall). West wall, over the vanity's wall end: the outlet, where the eleventh round had it.
    v18 bath. West wall, under the window: one plain nickel towel rail (revision_spec.BATH_TOWEL_RAIL: 2'-6" long,
    its axis 40 in up and 3 in off the wall; 7 in under the stone sill, 12 3/4 in south of the vanity's front, 7 in
    short of the window's south jamb) with two bath towels, each folded in half lengthwise and hung over it side
    by side, in the plain off-white terry of the linen niche's towels. Each is hung by K.draped (the house's draped
    towel, as it is) and then worked by Q.doubled_towel so that it reads as a folded towel and not as a board: its
    fold on the south edge, its two layers on the north edge (the one seen from the door), a few shallow vertical
    folds and a woven border in relief (the RAIL_TOWEL_* constants)."""
    fss = K.Frame(0.0, Z1, 0.0, -1.0)          # the painted south wall: u = Z1 - z, v = -x
    xc = (S.BATH_TUB[0] + S.BATH_TUB[1]) / 2
    u, rb = Q.towel_bar(ctx, fss, C, 'A0 towel bar', -(xc + BAR_HALF), -(xc - BAR_HALF), BAR_Y)
    K.draped(ctx, fss, C, 'A0 bath towel', u, u, -(xc + BAR_HALF) + 0.17, -(xc - BAR_HALF) - 0.17, BAR_Y + rb, 1.55, 1.95,
             M.striped('striped_bath', base='#a79d7e', stripe='#3c3b33', pitch_in=1.6, duty=0.34, axis='z'), th=0.055, rc=rb)
    fe = K.Frame(X1, 0.0, -1.0, 0.0)           # the painted east wall: u = X1 - x, v = z
    zs = NZ1 + SWITCH_OFF
    K.fbox(ctx, fe, 'A0 switch plate', 0.0, 0.018, zs - 0.19, zs + 0.19, 4.0, 4.38, 'paint_trim', C, bevel=0.006)
    for k in (-1, 1):
        K.fbox(ctx, fe, f'A0 switch rocker {k}', 0.018, 0.026, zs + k * 0.085 - 0.05, zs + k * 0.085 + 0.05, 4.08, 4.30,
               K.CERAMIC, C, bevel=0.004)
    fww = K.Frame(X0, 0.0, 1.0, 0.0)           # the painted west wall: u = x - X0, v = -z
    K.outlet(ctx, fww, C, 'A0 outlet', -(Z0 + 0.955), 3.6)
    # v18 bath: the towel rail under the window and its two folded towels (v = -z: the first towel is the south one)
    rz0, rz1, ry, ru = S.BATH_TOWEL_RAIL
    u, rb = Q.towel_bar(ctx, fww, C, 'A0 towel rail', -(rz1 - RAIL_END), -(rz0 + RAIL_END), ry, u=ru)
    terry = K.towel_band_material('primary_towel_white', K.WHITE_TOWEL)
    tw, tg, tt = RAIL_TOWEL
    vm = -(rz0 + rz1) / 2
    for i, (va, (db, df)) in enumerate(zip((vm - tg / 2 - tw, vm + tg / 2), RAIL_TOWEL_DROPS)):
        ob = K.draped(ctx, fww, C, f'A0 rail towel {i}', u, u, va, va + tw, ry + rb, db, df, terry, th=tt, rc=rb)
        # the house's draped towel, then made to show its fold, its two layers and a few soft folds (v grows north:
        # the open edge is the north one)
        Q.doubled_towel(ob, fww, u, ry + rb, rb, tt, open_end=1.0, waves=RAIL_TOWEL_WAVES[i], fold=RAIL_TOWEL_FOLD,
                        stagger=RAIL_TOWEL_LAG[i], skew=RAIL_TOWEL_SKEW[i], band=RAIL_TOWEL_BAND)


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


def _fit_check():
    """v18 bath. Three numbers of this file repeat what a builder does inside: PAPER_ROLL_OFF (Q.tp_holder hangs the
    roll's middle 0.24 ft from its rose), RAIL_END (Q.towel_bar's bar runs 0.035 ft beyond each post) and
    CACTUS_POT_R (Q.bucket's rim). So the three pieces are read off the built model and held against
    revision_spec: the paper roll's middle and height (BATH_PAPER), the rail's two ends and its axis' height
    (BATH_TOWEL_RAIL), and the cactus' pot CACTUS_CLEAR east of the plate of the outlet in the upstand (where the
    vanity has that outlet). A piece that is not where its constant says is reported as FAILED, like the bowl's
    front."""
    from ..revisions import bbox
    bpy.context.view_layer.update()
    obs = bpy.data.collections[C].objects
    out = {}
    r = [float(v) for v in bbox(obs['A0 paper roll'])]
    pz, py = round((r[4] + r[5]) / 2, 3), round((r[2] + r[3]) / 2, 3)
    out['paper roll z, y'] = (pz, py) if abs(pz - S.BATH_PAPER[0]) <= 0.005 and abs(py - S.BATH_PAPER[1]) <= 0.005 else \
        f'FAILED: the paper roll\'s middle is z {pz}, y {py}, not revision_spec.BATH_PAPER {S.BATH_PAPER}'
    r = [float(v) for v in bbox(obs['A0 towel rail bar'])]
    rz = (round(r[4], 3), round(r[5], 3), round((r[2] + r[3]) / 2, 3))
    out['towel rail z0, z1, y'] = rz if all(abs(a - b) <= 0.005 for a, b in zip(rz, S.BATH_TOWEL_RAIL[:3])) else \
        f'FAILED: the towel rail\'s bar is z {rz[0]}..{rz[1]} at y {rz[2]}, not revision_spec.BATH_TOWEL_RAIL {S.BATH_TOWEL_RAIL}'
    plate = obs.get('A0 outlet upstand plate')
    if plate is not None and S.BATH_STONE_WALL == 'north':     # (the vanity on the north wall, with its second outlet)
        gap = round(float(bbox(obs['A0 cactus pot'])[0]) - float(bbox(plate)[1]), 3)
        out['cactus pot east of the outlet plate'] = gap if gap >= CACTUS_CLEAR - 0.005 else \
            f'FAILED: the cactus\' pot stands {gap} ft from the plate of the outlet in the upstand, not {CACTUS_CLEAR}'
    return out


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
    out['shower niche (south wall)'] = _niche_recess()          # v17 bath (as in the eleventh round)
    sx1 = _walls(ctx)
    out['stone x'] = (round(X0, 3), round(sx1, 3))             # v17 bath (north wall)
    out['shower glass z'] = tuple(round(v, 3) for v in _shower(ctx))
    out['tub bottom y'] = round(_tub(ctx), 3)
    wall = S.BATH_STONE_WALL                                   # the stone is on the vanity's wall
    zf = _vanity(ctx, wall, S.BATH_VANITY, S.BATH_VANITY_BAYS_X, S.BATH_BASINS_X, sx1,
                 outlet=S.BATH_VANITY_OUTLET_X)                # v18 bath: the second outlet, in the upstand
    vf, ok = _vanity_front(wall, S.BATH_VANITY)                # nothing of it stands beyond its front line
    out['vanity front z'] = vf if ok else f'FAILED: a vanity part stands at z {vf}, south of {S.BATH_VANITY[3]}'
    bz = _toilet(ctx)                                          # v18 bath: the wall-hung bowl on its ledge
    out['bowl front z'] = bz if abs(bz - S.BATH_WC_FRONT_Z) <= 0.005 else \
        f'FAILED: the bowl\'s front is z {bz}, not revision_spec.BATH_WC_FRONT_Z {S.BATH_WC_FRONT_Z}'
    _shelf(ctx)
    out['niche parts'] = _niche(ctx)
    _walls_fittings(ctx)
    out.update(_fit_check())                                   # v18 bath: the paper, the rail and the cactus where their constants say
    out['cans'], out['cans clear of the skylight well'] = _ceiling(ctx)
    out['objects'] = len(ctx.coll(C).all_objects)
    out['stone face z'] = round(zf, 3)
    return out
