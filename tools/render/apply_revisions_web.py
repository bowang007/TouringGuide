#!/usr/bin/env python3
"""Record the owner's design changes (bl/revisions.py) in the web tour's data.

  python3 tools/render/apply_revisions_web.py

Updates the measurements (opening list and room notes used by the Dimensions sheet) and notes the changes
in the scene's design_revision. Reads and writes tools/render/data/measurements.json and scene.json through
tools/web/sitedata.py (no index.html). Run it after apply_relayout.py, which resets both files to the
relaid concept data. Idempotent: running it again rewrites the same values.

Laundry closet (fourth round, moved by the owner in the fifth; all numbers from bl/revision_spec.py): the closet
is carved out of Bedroom 4's north-east corner and opens east onto the foyer.
  * measurements.json: room M13 (the clear inside), door D17 (a pair of leaves), and Bedroom 4 (M07), which keeps
    its overall size and loses the closet and its two walls from its area (an L now);
  * scene.objects: the host wall (Bedroom 4's east wall north of the bedroom door, an existing object) is shortened
    IN PLACE to its part south of the opening, which is what leaves the door gap in the plan drawing; the closet's
    wall boxes (west and south walls, the return north of the opening, the door header) and its two open leaves
    are APPENDED. Existing objects keep their index, which bake_web.py's `scene_index` relies on; a re-run updates
    the appended ones in place by name;
  * scene.audit rows, the change lists `design_revision.owner_changes*` (the fifth round, and the fourth marked as
    superseded), `tour.highlights` (the reel, with the sweep facing the closet) and, in
    tools/render/data/design.json, the Design view `LC`. design.json is hand-edited and not rebuilt by
    apply_relayout.py, so an existing `LC` view is left as it is; the tool only prints a note when a view still
    carries a sentence of a superseded layout (SUPERSEDED).

The kitchen stop K0 moves to the west end of the work aisle, clear of the dining chairs that now stand where the
concept had it (NODE_MOVES); place_sweeps.py keeps a stop where the scene has it. The sweep that faces the closet
is `LC` (place_sweeps.py); it joins the tour when apply_sweeps.py runs, which is the next step of the sequence
  apply_relayout.py -> apply_revisions_web.py -> apply_sweeps.py -> extract_scene.py -> tools/web/dimension_plan.py

Primary suite and the Bedroom 3 bathroom's shower window (sixth round; all numbers from bl/revision_spec.py SUITE_*,
BATH_*, PRIMARY_BATH_*, BED3_BATH_WIN_*): the 8 ft zone between the primary bedroom and the primary bath, one open
dressing area until the fifth round, is divided as on the architect's sheet.
  * measurements.json: room M05 becomes the walk-in closet (it keeps its tag), the vestibule is the new room M14;
    door D18 is the closet's pocket door; D10 (bedroom / vestibule), D09 (suite entry, a sliding panel on the hall
    side) and D08 (bath door) get their new extents; W13 and the skylight W20 follow BATH_WIN_Z and
    PRIMARY_BATH_SKY, W11 its new sill and head; notes of the primary bedroom, the primary bath and the Bedroom 3
    bathroom;
  * scene.objects, IN PLACE (index and name stay; reshape() refuses an object that is not where the spec has it):
    the wall between bedroom and closet and the header beside it, the three pieces of the suite entry wall, the
    three pieces of the bath's north wall around D08, the bath's west wall around W13, the wall below and above
    W11 with its frame and pane, and the two old door leaves, which take the place of their successors (the suite
    entry's hinged leaf becomes the sliding panel, the bath door's leaf moves with its door);
  * scene.objects, APPENDED (by name, updated in place on a re-run): the three pieces of the closet's new east
    wall and the pocket door's leaf;
  * tour stops S0 and C0 are named after the two rooms; the change list `owner_changes_6`, and the entries of
    earlier rounds that the round overtakes; `layout_revision` entries of the concept's open dressing area and
    bath layout are marked as superseded. The Design view A0 is hand-edited in design.json (SUPERSEDED reports
    words of the earlier bath).
The ninth round (below) replaces the suite's part of this: the rooms, doors, windows, walls and leaves named here are
written from Option B's numbers now. The Bedroom 3 bathroom's window W11 is as the sixth round made it.

Seventh round (2026-11-21): the refrigerator visible beside the microwave, every window white with grid lines, the
primary bath's walls white, the fireplace sealed with the sofa on its wall and the television opposite, the daylight
for a yard that faces north. No wall and no opening moves, so every size of the schedule stays; the round is texts.
  * measurements.json: the `type` text of every window and glazed door (W01..W15, W17 and the garden door D14; not
    the skylights) says what it is and adds the white frame and the grid, as lites wide x high per sash from
    WINDOW_GRIDS. The kitchen window W08 loses the concept's "segmental arch" (the build has made it flat-headed
    since the first restyle). The primary bath's note (M03) names its walls. A window without a text stops the tool.
  * WINDOW_GRIDS repeats what bl/revisions.white_windows lays out on the BUILT model (it divides each sash by the
    rule of revision_spec.WINDOW_LITE and prints the result as `grids` on the build log's `revisions:` line), because
    the rule needs the built frame members. `--check-grids BUILD_LOG` compares the table with such a log and writes
    nothing; run it after the final build.
  * scene.json: the change list `owner_changes_7` and the entries of earlier rounds that the round overtakes. The
    concept's fireplace (brick mass, mantel, hearth, logs) is still in scene.objects, as is all the concept's
    furniture: an object may not be removed (indices are fixed) and nothing on the web side draws either. The tool
    checks that at every run (fireplace_objects) and stops if one of them is in a group the plan or the page uses.
  * design.json is hand-edited (views front, B3, K0, A0); SUPERSEDED reports words of the earlier windows, kitchen,
    bath and living room.

Ninth round (2026-11-29): the primary suite as the architect's Option B draws it (sizes/optionB.pdf, sheet SKA005;
the owner: "Primary suite only"). Nothing outside the suite changes, so nothing outside it is written differently.
All numbers from bl/revision_spec.py ("v8 suite", "v8 bath": SUITE_*, BATH_*, PRIMARY_BATH_*); the sixth round's
numbers, which those constants held until now, are literals in changes_6().
  * measurements.json: the primary bedroom (M01) is 13'-0" deep and the primary bath (M03) 9'-6" x 9'-5" (only the
    face that moved is written; the others stay as the relaid plan has them); the walk-in closet (M05) is
    7'-6" x 5'-0"; room M14, the vestibule until now, is the entry nook; the hall closet is the new room M15, seen
    from the hall stop H3 (its door is closed). Doors: D09 (suite entry, hinged), D18 (closet pocket door), D08 (the
    bath's only door now: a pocket door from the closet), D10 (bedroom / nook, open to the ceiling) and the new D19
    (hall closet). Windows: W15 and W14 are the sheet's "2640 CASE" (SUITE_WIN_*), W13 the window over the tub
    (BATH_WIN_Z / BATH_WIN_Y), each with its one pane as built; the skylight W20 is gone (PRIMARY_BATH_SKY is
    None: Option B draws none), and comes back by itself if the constant ever holds a rectangle again.
    (Eighteenth round: W13's glass is two pieces in its one sash, clear above the middle grid bar and frosted
    below it. Its `panes` row stays the sash's one glazed opening; see below.)
  * scene.objects, IN PLACE: the west wall round the three windows (SUITE_WEST_WALL, by index: three of its pieces
    share a name), the bedroom's south wall, the closet / bath wall and its door header, the three pieces of the
    suite entry wall, the shared bath's north wall, the bath's floor slab and the three panes; the two old door
    leaves take the place of their successors once more (the suite entry's leaf is hinged again, the bath door's
    leaf is the pocket leaf in the closet / bath wall). A piece the build no longer has stays inside the wall it
    belonged to: the header over the bedroom opening (in the bedroom's south wall, which now runs past it), the
    wall below the sixth round's tall bath window (in the solid wall that closed it), the upper pane of W14 (the
    upper half of the one pane).
  * scene.objects, APPENDED: the closet's east wall (three pieces, at the indices they had) and its leaf, the bath's
    north wall east of its door, the piece that carries the bath's east wall north, the hall closet door's header
    and return, and that door's closed leaf.
  * scene_classification.json (meta.rooms, which place_sweeps.py and tools/web/build_site_data.py read): the room
    regions `primary` and `ensuite` take the new rectangles; `primary_dressing`, closet and vestibule in one until
    now, is the walk-in closet, and the entry nook is the new region `entry_nook`.
  * tour stops: S0 is "Entry nook"; S0 and A0 stand in the new rooms (NODE_MOVES); A0's caption loses the skylight.
  * scene.json: the change lists `owner_changes_8` (the round the owner had taken back, as one line) and
    `owner_changes_9`, and the entries of earlier rounds that the ninth overtakes; `layout_revision` records of the
    concept's suite are marked. The Design view A0 is hand-edited in design.json.

Tenth round (2026-11-30): the owner's hand-marked plan sizes/newOptionB.jpg. The primary suite is planned again and
the house's skylights change; all numbers from bl/revision_spec.py ("v9 suite", "v9 bath", "v9 skylights").
Nothing else changes, so nothing else is written differently. What the ninth round built in the suite is quoted
from literals now (NINTH and the entries of changes_9()), as the sixth round's is: the spec's constants hold this
round's numbers.
  * measurements.json: the walk-in closet (M05) is 6'-1" x 5'-0" with one door, D18, a pocket door at the north end
    of its east wall; room M14 is the vestibule, 4'-7" wide; the primary bath (M03) keeps its rectangle and gains
    the linen niche where the hall closet was; the hall closet M15 and its door D19 are gone. D08 is a hinged door
    from the vestibule in the bath's north wall, D09 swings out into the hall. W13 stands at BATH_WIN_Z. Skylights
    (SKYLIGHTS): the kitchen's W16 and the foyer's W18 / W19 are gone; W20 is the primary bath's again, W21 the
    dining area's and W22 the foyer's one.
    (Fourteenth round: D18 is in the closet's north wall, the bedroom's south wall; see below.)
  * scene.objects: as in the ninth round, from the new numbers; of what that round appended, the hall closet's
    header, return and leaf are no longer written; the piece that carried the bath's east wall north is the stub
    south of the niche, and the niche's head block is appended.
  * scene_classification.json: the regions `primary_dressing` (the closet) and `entry_nook` (the vestibule; the
    region keeps its key, which is the room's id in the tour) take the new rectangles.
  * tour stops: S0 is "Vestibule"; A0 stands further into the bath (NODE_MOVES); S1 and C0 are place_sweeps.py's.
    A0's caption names the skylight again, K0's loses the kitchen's.
  * scene.json: the change list `owner_changes_10`; `owner_changes_9` keeps its seven entries in that round's own
    words and numbers, each with what the tenth round made of it; the entries of rounds one, two and six about the
    kitchen skylight, the foyer's two, the bath's skylight and window and the sixth round's suite say what became
    of them. A skylight has no box in scene.objects: the web side draws it from the schedule (the concept's
    kitchen-skylight boxes are still there, like the concept's furniture, in groups nothing reads).
  * design.json is hand-edited (views A0 and K0); SUPERSEDED reports words of the ninth round's suite and of the
    removed skylights.

Eleventh round (2026-11-30, afternoon): the primary bath's shower, toilet and tub stand in a row along the south wall
(bl/revision_spec.py "v10 bath": BATH_SHOWER, BATH_TOILET_X, BATH_TUB). Nothing else changes: no room, door, window,
skylight, wall box, region or stop is written differently.
  * measurements.json: the note of the primary bath (M03) names the three fixtures in their new places.
  * scene.json: the change list `owner_changes_11`; the tenth round's entry about the bath's fixtures keeps its own
    words and numbers (BATH_SHOWER_V9, BATH_TUB_V9: where they stood in that round) and says what the eleventh made
    of them.
  * design.json is hand-edited (view A0); SUPERSEDED reports words of the tenth round's fixture places.

Twelfth round (2026-12-01): the primary bath's fixtures laid out again as the owner described them (bl/revision_spec.py
"v12 bath": BATH_VANITY on the east wall, BATH_TOILET_X on the north wall, BATH_TUB and BATH_SHOWER along the west
wall). Nothing else changes: no room, door, window, skylight, wall box, region or stop is written differently.
  * measurements.json: the note of the primary bath (M03) names the fixtures in their new places.
  * scene.json: the change list `owner_changes_12`; the tenth and eleventh rounds' entries about the bath's fixtures
    keep their own words and numbers (BATH_*_V9, BATH_*_V10: where the fixtures stood in those rounds) and say what
    the twelfth made of them.
  * design.json is hand-edited (view A0); SUPERSEDED reports words of the eleventh round's row.
    (Seventeenth round: the bath is laid out again, and BATH_VANITY, BATH_TOILET_X, BATH_TUB and BATH_SHOWER hold
    that round's numbers; the twelfth round's are the *_V12 names; see below.)

Thirteenth round (2026-12-02): withdrawn. It had laid out the primary bath again and turned the walk-in closet's door
to the bedroom; the owner asked for the previous version back and the tour returned to the twelfth round's release.
Nothing of it is written here except its one line in the change lists (ROUND_13), as with the eighth round.

Fourteenth round (2026-12-03): the walk-in closet's one door D18 is in the closet's north wall, the bedroom's south
wall, and faces the bed (bl/revision_spec.py "v11 closet": SUITE_CLOSET_DOOR_WALL / _AXIS / _C / _SPAN / _POCKET).
It is the closet door of the withdrawn thirteenth round and nothing else of that round: the primary bath is as the
twelfth round built it. No room's size, no window, skylight, region or seed is written differently.
  * measurements.json: door D18 (axis, line, extent and text) and the notes of the closet (M05), the vestibule (M14)
    and the primary bedroom (M01).
  * scene.objects: the bedroom's south wall west of the door is shortened IN PLACE; the three pieces the tenth round
    appended for the closet's east wall are the plain east wall, the header over the door and the wall east of the
    door, at the same indices (suite_walls()), and the pocket door's leaf lies in the north wall.
  * tour stops: C0 is place_sweeps.py's (WALKIN); no seed moves (NODE_MOVES).
  * scene.json: the change lists `owner_changes_13` (the withdrawn round, as one line) and `owner_changes_14`; the
    tenth round's entries about the closet and the vestibule keep their own words (TENTH) and say what the
    fourteenth made of them.
  * design.json is hand-edited (view A0, one sentence: the way into the closet); SUPERSEDED reports the tenth round's
    "pocket door on the west".

Fifteenth round (2026-12-04): the primary bath's vanity unit after the owner's three photos of a sink
(styles/primarybathSink1.PNG .. 3.PNG, reference only; bl/revision_spec.py "v15 vanity": BATH_BASINS_V15_Z,
BATH_VANITY_BAYS_V15_Z, which were the live names BATH_BASINS_Z and BATH_VANITY_BAYS_Z until the seventeenth round,
and BATH_VANITY_SETBACK). A floor-standing painted cabinet under a marble top stands where the floating oak slab was,
in the same place and at the same size (that round left BATH_VANITY as it was; the rectangle is BATH_VANITY_V12
now), and the basket under the slab is gone; the two mirrors and the two lamps follow the basins, about 2 3/4 in
each. Nothing else changes: no room, door, window, skylight, wall box, region, stop or schedule row is written
differently (the note of M03 tells of the vanity's place and length, not of its make).
  * scene.json: the change list `owner_changes_15`; the entries of the third, sixth, seventh and twelfth rounds that
    tell of the oak vanity keep their own words and say that the fifteenth round replaced the unit. The lines of the
    thirteenth and fourteenth rounds that say the bathroom is as the twelfth round built it keep those words, which
    are true of their rounds, and end with a clause that the vanity unit was replaced in the fifteenth.
  * design.json is hand-edited (view A0: the sentences about the vanity and the one that names the style images);
    SUPERSEDED reports words of the oak slab.

Sixteenth round (2026-12-07): the Bedroom 3 bathroom re-arranged so that its open door shows the vanity and not the
toilet. The owner chose the layout from three drawn ones ("A: the vanity faces the door"). bl/revision_spec.py "v16"
(BED3_BATH_*); Blender side: bl/revisions.bedroom3_bath_door and bedroom3_bath_fit_out, bl/zones/baths_suite3.py. The
vanity with its mirror and the black fluted tile are on the north wall, on the door's axis; the toilet hangs on the
east wall in the corner beside the door; the sliding pocket door D05 is 2'-6" wide instead of 2'-11 1/4", and its
east edge stands 6 7/8 in further west, so that the wall covers the toilet. The room's size, its shower, the window
W11 and every other room are as they were.
  * measurements.json: door D05's start, end and width (BED3_BATH_DOOR_X). Its line `c`, axis, head and type stay
    and are checked against the spec. No room, window or other door is written differently (the note of M09 tells
    of the room's size and of W11, which stay).
  * scene.objects, IN PLACE and by index: the fourteen pieces of the door wall that bl/revisions.bedroom3_bath_door
    reshapes. RV.bed3_bath_door_wall() lists them as they are afterwards (the Blender revision checks the built
    model against the same list): the wall east of the door (3355), carried west over the stretch that is filled,
    the pocket's two cavity faces (3357, 3358) and its header (3359), the leaf in its pocket (3360; it keeps its
    concept name "Ensuite 32 inch pocket door open" and is a 2'-6" door's leaf now), the two jambs (3361, 3362), the
    head casing (3363) and six skirtings (4024, 4025, 4028 to 4031). Only extents along the wall change; index,
    name, group and look stay. The concept's fixtures of this bathroom (scene objects 3527 to 3542: toilet, vanity,
    basin, tap, mirror) stay where the concept had them, like all the concept's furniture: an index may not shift
    and nothing on the web side draws them.
  * tour stops: no seed moves (NODE_MOVES). The stop Y1 in Bedroom 3 is place_sweeps.py's (a bridge stop, not a
    seed): since this round it stands at (6.50, 44.00), 0.56 ft from where it stood, because its straight line to
    the bathroom's stop A3 no longer cleared the door's east jamb. It was moved in the layout that is given to
    `place_sweeps.py --keep` (tools/render/README.md, "Add or move sweeps").
  * scene.json: the change list `owner_changes_16`. No entry of an earlier round describes what this round changed
    (the sixth round's entry about the shower window W11 is still true), so none is reworded.
  * design.json: no view shows this bathroom and none is edited (view B3 says "The bathroom and compact closet
    remain on the opposite wall", which holds).

Seventeenth round (2026-12-08): the primary bath's fixtures laid out again to the owner's words: "when we enter the
primary bathroom, the right hand side we have sinks, and the on the opposite wall, we have tubs, walking shower and
toilet, they are all placed vertically. The toilet is close to the window, the tub is in between, and we can see the
shower directly from the door". bl/revision_spec.py "v17 bath": BATH_VANITY (with BATH_VANITY_BAYS_X, BATH_BASINS_X)
and BATH_STONE_WALL on the north wall, the wall shared with the walk-in closet; on the south wall, west to east,
BATH_TOILET_X (BATH_TOILET_WALL), BATH_TUB and BATH_SHOWER, a walk-in shower without a door whose north end is open
toward the room's door, with its niche in the south wall (BATH_SHOWER_NICHE, BATH_SHOWER_NICHE_WALL). It is the
eleventh round's row with the toilet and the tub changed over and the shower's glass front left out, and the
fifteenth round's cabinet on the tenth and eleventh rounds' vanity wall. Where the fixtures stood from the twelfth
round to the sixteenth is kept in the spec under the *_V12 and *_V15_Z names, which the entries of those rounds read
now (changes_11(), changes_12(), changes_15()). Nothing else changes: no room, door, window, skylight, wall box or
region is written differently. The web scene never had the pieces of the two walls the shower niche
is cut into (the south wall 1853 and the west wall 3166 are whole boxes there), so no wall box moves.
  * measurements.json: the note of the primary bath (M03) names the fixtures in their new places and says what
    lies under the window W13 now (open floor; no longer the tub). suite_rooms() checks the spec before it writes.
  * tour stops: A0 moves to (2.0, 23.5), the open floor by the window between the vanity and the toilet
    (NODE_MOVES): where it stood, the tub's north end is 0.59 ft away. S1 keeps its place inside the door. The two
    opening views are apply_sweeps.py's (OPENING).
  * scene.json: the change list `owner_changes_17` (changes_17(), which checks the spec's constants before it writes
    its text); the entries of the tenth, eleventh, twelfth, thirteenth, fourteenth and fifteenth rounds that tell of
    this bathroom keep their own words and numbers and say what the seventeenth made of them.
  * design.json is hand-edited (view A0: the sentences that place the fixtures); SUPERSEDED reports words of the
    twelfth round's layout. The words of the eleventh round's row that are true again are no longer in it.

Eighteenth round (2026-12-09): nine small refinements of the primary bath, built at the owner's word after a design
review of the finished room: "ok put these optimization into it" (the review's seven numbered refinements, the
exhaust grille and the second outlet; for the window the owner chose "Frosted lower panes"). The seventeenth round's
layout does not move: every fixture is where it was. bl/revision_spec.py "v18 bath": a stay from the free top corner
of the shower's glass panel to the ceiling (BATH_GLASS_STAY); a wall-hung bowl without a tank on a low ledge that
holds the cistern, in the toilet's place (BATH_WC_LEDGE, BATH_WC_LEDGE_Y, BATH_WC_FRONT_Z); the paper on a wall
holder (BATH_PAPER); a towel rail with two bath towels under the window (BATH_TOWEL_RAIL); the window's three lower
lites frosted (BATH_WIN_GLASS); a tile-in slot drain along the foot of the shower's back wall (BATH_SHOWER_DRAIN,
BATH_SHOWER_DRAIN_SIZE); a warm light under the head of the shower niche (BATH_NICHE_LIGHT); the exhaust grille over
the shower's entrance (BATH_EXHAUST); a second outlet in the vanity's marble upstand (BATH_VANITY_OUTLET_X). Where
the drain and the grille were until this round is kept in the spec as BATH_SHOWER_DRAIN_V17 and BATH_EXHAUST_V12,
which changes_17() reads now. Nothing else changes: no room, door, wall box, region or stop is written differently.
  * measurements.json: the note of the primary bath (M03) tells of the wall-hung bowl on its ledge, of the frosted
    lower lites and of the towel rail under the window (suite_rooms() checks the spec before it writes); the `type`
    of W13 says which lites are clear and which frosted (window_types()). W13's `panes` row stays ONE glazed
    opening, 3.706 x 2.65: the schedule gives the glazed opening of the sash; the model's glass is two pieces of
    3.706 x 1.325 that meet on the middle grid bar (suite_panes(), suite_windows()).
  * scene.json: the change list `owner_changes_18` (changes_18(), which checks the spec's live constants before it
    writes its text); the entries of the eleventh, twelfth, fifteenth and seventeenth rounds that tell of the
    toilet with its tank, the paper stand, the drain, the exhaust fan, the cactus and the outlet keep their own
    words and say what the eighteenth made of them. No scene object differs: the web scene has the concept's
    furniture only, and its pane of W13 is one box.
  * tour stops: none moves (NODE_MOVES is as it was); place_sweeps.py keeps all 52.
  * design.json is hand-edited (view A0: a sentence each for the toilet, the shower and the vanity, a clause for
    the window);
    SUPERSEDED reports words of the seventeenth round's toilet with a tank, its paper stand and the point drain.

Nineteenth round (2026-12-10): the whole house on the architect's set of 08 DEC 2026 (sizes/latestDesign.pdf, sheets
A2.0, A2.1, A3.0; the owner: "update the model and the design based on that design layout exactly", and, asked what
wins over earlier requests, "The PDF everywhere"). bl/revision_spec.py holds the round as data (the V19_* block) and
the build is frozen as tools/render/.cache/house_v19.blend. From this round on the tool works in two parts, and
tools/render/revisions_web_v19.py is the second:
  * history(): the change lists of rounds 1 to 18, each in its own words and numbers. The lists that quote sizes of
    the schedule read the eighteenth round's rows, frozen in tools/render/data/round18/measurements.json (the file
    release 2026-12-09a published); every other number is a constant of bl/revision_spec.py that no round changed
    (the spec keeps all its earlier names). The functions above this paragraph that wrote schedule rows and scene
    boxes for rounds 4 to 18 (laundry_*, suite_*, bath_floor, bed3_bath_*, window_types, ...) are no longer called:
    relayout.py puts the wing's rooms on the new sheet, so the scene they checked themselves against is gone. They
    stay as the record of what those rounds wrote, next to the changes_N() that still run.
  * revisions_web_v19.apply(): the schedule of the round (13 rooms, 18 doors, 15 windows, 4 skylights, `spaces`,
    `overall`, `retired`) from the V19 tables; the scene's wall boxes, door leaves, vehicle door and foundations
    from the built model through tools/render/data/shell.json (tools/render/dump_shell.py; in place by index,
    removed pieces marked, new pieces appended; checked against the V19 schedules first); the room regions; the
    audit rows; `owner_changes_19`; and a closing sentence on every earlier entry the round overrides
    (revisions_web_v19.AFTER).
  * here: the seeds of the tour (NODE_MOVES), the reel (HIGHLIGHTS: L7 for L8, no C3), the captions (size_labels),
    WINDOW_GRIDS (bars only in W08's two sashes and the bay's centre unit) and SKYLIGHTS (the four of the round).
    design.json is no longer written by this tool; it only reports words of superseded layouts (SUPERSEDED).
  The sequence: [build] -> dump_shell.py (in Blender, on the build) -> apply_relayout.py -> apply_revisions_web.py
  -> place_sweeps.py --keep -> apply_sweeps.py -> extract_scene.py -> tools/web/dimension_plan.py ->
  tools/web/roof_drawing.py -> tools/web/build_site_data.py.

Twentieth round (2026-12-11): the house brought to the architect's set of 09 DEC 2026 (sizes/lastEdition.pdf; the
owner: "the main diff between it and the current one is the window of bedroom 3, and there is a shower in the shared
bath instead of bathtub", and, asked about the roof over the front door, "Yes, match the PDF"). Four things change:
Bedroom 3's bay (the whole street end of the room, 1'-6" deep) with the wing's roof 1'-0" further forward, a walk-in
shower in place of the shared bathroom's tub, a gable at the street end of the foyer's raised roof, and the transom
W17 2'-0" high. The V19 tables of bl/revision_spec.py keep their names and hold the house as built, and the build is
frozen as tools/render/.cache/house_v20.blend, so revisions_web_v19.apply() writes the new house from them and from
the new data/shell.json. What that module adds for the round is told in its head: `owner_changes_20`, a closing
sentence on the five entries of the nineteenth round's list that the round overtakes (the nineteenth round's own
words and numbers stay), the nineteenth round's appended scene objects at their indices (three pieces of its bay
marked removed, two new pieces appended), and the shower on the shared bathroom's row.
  * here: no seed moves (NODE_MOVES, NODES_GONE and HIGHLIGHTS are as they were; place_sweeps.py --keep keeps all
    52 stops), and SUPERSEDED lists the words of the nineteenth round's bay, tub, hipped end and set.
"""
import argparse
import copy
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True      # keep tools/web free of __pycache__
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'web'))
import sitedata  # noqa: E402
import revisions_web_v19 as V19  # noqa: E402  (the nineteenth round: schedule, scene boxes, regions, change list)
from bl import revision_spec as RV  # noqa: E402

CONCEPT_SCENE = os.path.join(HERE, 'data', 'concept', 'scene.json')
# The dimension schedule as the eighteenth round published it (release 2026-12-09a), frozen: the change lists of the
# rounds before the nineteenth quote sizes from its rows (history()).
ROUND18_ROWS = os.path.join(HERE, 'data', 'round18', 'measurements.json')

# the dining table's size from the fifth round to the eighteenth, which the lists of those rounds quote (six chairs).
# Since the nineteenth round the table is the sheet's, 7'-0" x 3'-6" for eight, between the living room and the island
# (bl/zones/kitchen_dining_dining.py RECT_LEN x RECT_W).
DINING_TABLE_V5 = '6\'-0" x 2\'-9"'
CHANGES = [
    'Bedroom 4 (plan: office): flat 8 ft ceiling instead of the vault',
    'Front bedroom bay (tour: Bedroom 3, plan: Bedroom #2): glazed down to the floor; window seat removed',
    'Foyer: two skylights on the entry roof\'s east slope (hall section and vaulted entry); both are removed in the '
    'tenth round, which puts one skylight on that slope, between their two places',
    'Primary bedroom: the 7 ft rear window becomes a two-panel sliding door to the garden (landing outside)',
    'Bedroom 2 (next to the primary): rear window runs to the ceiling (sill 2\'-0" since the third round)',
    'Primary bathroom: tall west window in clear glass, sill 2\'-0" since the third round (an evergreen screen in the '
    'fenced side yard outside). It stood between the vanity and the shower of the earlier layout; the sixth round '
    'moves it to the architect\'s position and widens it to 3\'-0"; the ninth round closes it: the bathroom\'s '
    'window is the 4\'-0" x 3\'-0" one that the architect\'s Option B draws (over the tub in that round; the tenth '
    'round moves it further south)',
    'Kitchen skylight: 3\'-6" x 4\'-0" on the continuous east roof plane over the sink / dishwasher '
    '(the concept unit straddled the garage-gable ridge); removed in the tenth round: the owner\'s hand-marked plan '
    'draws a skylight over the dining area and none over the sink',
    'Dining: table in line with the island, no island stools (warm oak under a brass lantern since the third round; '
    f'moved to the island\'s west end, {DINING_TABLE_V5} for six, in the fifth round)',
]
CHANGES_2 = [
    'Primary bathroom: a 2\'-0" x 2\'-6" skylight over the shower (in the sixth round it moves with the shower to the '
    'room\'s north-west corner; removed in the ninth round: the architect\'s Option B draws no skylight there; the '
    'tenth round gives the room a skylight again, beside the west window)',
    'The foyer-side wall of Bedroom 4 (office) and Bedroom 3 lines up with the shared bath\'s east wall: both '
    'rooms and the closets between them are 1\'-2 3/4" wider; foyer and covered porch 5\'-9 1/4" wide; '
    'foyer 18\'-6" long as on the plan; the 3\'-0" front door stays centred',
    'Rear landing outside the living room sized as on the plan (3\'-0" deep, garden door to x 38\'-3")',
]
CHANGES_3 = [
    'Bedroom 2 rear window and the primary bathroom window: a 2\'-0" sill instead of glass to the floor (heads stay '
    'at the 8 ft ceiling); the primary bathroom\'s tall window is closed in the ninth round',
    'Bedroom 4: the bed is turned across the room, headboard on the north wall, so the room\'s length stays open',
    'Kitchen, primary bathroom, shared bathroom and garage door restyled from the owner\'s style images (styles/); '
    'the primary bathroom\'s finishes of this round (green shower tile, patterned floor) are superseded by the sixth '
    'round, the oak trough vanity by the fifteenth (a floor-standing painted cabinet under a marble top); the '
    'kitchen\'s black steel grid window and its refrigerator behind cabinet panels are superseded by the seventh '
    'round (a white grid window, a visible stainless-steel refrigerator)',
]
CHANGES_4 = [
    'Laundry closet with a stacked front-load washer and dryer behind a 2\'-6" x 6\'-8" door opening. It was first '
    'built in the kitchen\'s south-west corner, where the architect\'s sheet SKA002 draws "W / D": superseded by the '
    'fifth round, which moves it to Bedroom 4',
    'Kitchen south wall re-planned around that closet (closet, refrigerator, wall ovens, a short counter, the '
    'cooktop): superseded by the fifth round, the wall is back to its third-round layout',
]
_GREAT, _GARAGE = RV.V19_ROOMS['great_room'], RV.V19_ROOMS['garage']
LIVING_W = _GREAT['x'][1] - _GREAT['x'][0]      # the great room's clear width, the sheet's 16'-8"
GARAGE_W, GARAGE_D = _GARAGE['x'][1] - _GARAGE['x'][0], _GARAGE['z'][1] - _GARAGE['z'][0]   # 17'-7 3/8" x 20'-11"


# H1 stands in the plan's foyer (z 28.7 .. 47.2); H2, north of it between the shared bath and the kitchen,
# is the hall. S0 and C0 are the stops of the primary suite's entry nook and walk-in closet (the concept called them
# "Open primary dressing area" and "Primary dressing storage"; S0 was "Primary vestibule" from the sixth round to the
# ninth, which makes the vestibule the entry nook of the architect's Option B). place_sweeps.py gives a new sweep the
# label of the nearest of these stops.
# Tenth round: the nook is 4'-7" wide again and the spec calls it the vestibule (bl/revision_spec.py
# SUITE_VESTIBULE_CLEAR); the stop takes the room's name.
NODE_NAMES = {'H1': 'Foyer', 'H2': 'Hall', 'S0': 'Vestibule', 'C0': 'Walk-in closet'}

# ---------------------------------------------------------------------------------------------------------------------
# The laundry closet in Bedroom 4's north-east corner (bl/revision_spec.py LAUNDRY_*; Blender side:
# bl/revisions.laundry_closet). Fourth round, moved here from the kitchen's south-west corner in the fifth.
LAUNDRY_ROOM, LAUNDRY_DOOR, LAUNDRY_VIEW = 'M13', 'D17', 'LC'
LAUNDRY_NODE = 'LC'             # the sweep facing the closet's doors (place_sweeps.py LAUNDRY['id'])
BEDROOM_4, BEDROOM_4_CLOSET = 'M07', 'M12'
# what the existing wall and door-leaf boxes of the scene look like (painted partition, painted flush door)
WALL_LOOK = {'color': '#f8f6f0', 'group': 'walls'}
LEAF_LOOK = {'color': '#eeece6', 'group': 'door'}
BOX_LOOK = {'shape': 'box', 'alpha': 1, 'collision': True, 'material': 'paint', 'roughness': 0.86}
HOST_TOL = 0.01                 # ft: how far the scene's host wall may be from the spec before the cut is refused
# The concept's kitchen stop (25.63, 26.00) stands 0.4 ft from the south chairs of the dining table since the fifth
# round (the set occupies x 21.43..27.43, z 20.80..25.67: bl/zones/kitchen_dining_dining.py). The stop moves to the
# west end of the work aisle between the island and the cooktop counter, on the runner just east of the table:
# 1.5 ft from the nearest chair, 2.0 ft from the oven tower's end panel, 1.9 ft from the counter (rays on the built
# model), which place_sweeps.py accepts as it is (>= 1.2 ft). Its view direction, east along the aisle, is kept: the
# look point travels with it.
# Ninth round: two seeds of the primary suite stand where the architect's Option B has a wall or a fixture, and move
# into the rooms they are named after (the nearest surface below the eye, 144 directions at 49 heights on the built
# model; chosen with the sweeps, on test panoramas):
#   S0  the concept's (8.23, 16.82) is the doorway of the walk-in closet now, 0.09 ft off the nook's west wall and
#       0.66 ft from the pocket leaf. It goes to the middle of the entry nook's width, as far south as the open
#       suite door allows with 1.5 ft all round: 1.58 ft to the lever of the open leaf, 1.61 ft to the closet door's
#       jamb, 1.56 ft to the hall wall. From there a body walks straight on through the closet's pocket door (from
#       0.35 ft further north the leaf's nose is in the way), north into the bedroom and east into the hall.
#   A0  the concept's (7.49, 24.26) stands 0.49 ft from the front of the vanity, which is on the east wall now. It
#       goes to the far end of the bath, between the shower's glass door and the toilet: 2.05 ft to the toilet,
#       2.26 ft to the glass. Looking back north it has the window, the tub, the door and the vanity on its stone
#       wall in one view, which is what the schedule entries and the Design view that name A0 are about.
# C0 needs no entry: place_sweeps.py puts the closet's stop in front of its one door (WALKIN). A stop that
# is not a seed is place_sweeps.py's to move: S1 is the stop just inside the bath's door (BATH_DOOR).
# Tenth round (the owner's hand-marked plan; the nearest surface on the built model, chosen with the sweeps on test
# panoramas):
#   S0  the ninth round's (9.75, 16.25) has no straight way through the bath's door, which is in the vestibule's south
#       wall now (its east jamb is in the line), nor through the closet's door, which moved to the north end of the
#       closet wall. It goes 0.9 ft north-west: 1.85 ft to the lever of the open bath door, 2.0 ft or more to
#       everything else, and straight lines lead east through the suite door to the hall's stop, west through
#       the closet's pocket door, south through the bath's door and north into the bedroom.
#   A0  the ninth round's (5.5, 25.0) stands 0.44 ft from the shower's glass, which runs along the south wall
#       now. It goes to the middle of the bath's open floor: 2.3 ft to the vanity's top and to the shower's glass,
#       2.5 ft to the toilet. From there the shower, the tub, the window with the skylight beside it and the
#       toilet are all round it, and the vanity on its stone wall is behind.
# Eleventh round (the bath's shower, toilet and tub in a row on the south wall): no stop moves. A0 keeps its place in
# the middle of the open floor (2.0 ft to the shower's west glass, measured on the build), S1 its place inside the door.
# Fourteenth round (the closet's door in its north wall, facing the bedroom): no seed is moved here. S0 keeps its
# place; the closet's pocket door is no longer west of it (that wall is plain), so its line west is gone. C0 is
# place_sweeps.py's (WALKIN): one step inside the new door, on a straight line to the bedroom's stop P4.
# Seventeenth round (the bath laid out again: the vanity on the north wall, the toilet, the tub and the walk-in shower
# in a row on the south wall; measured with place_sweeps.py's own functions on the built model):
#   A0  the tenth round's (4.75, 23.0) stands 0.59 ft from the north end of the tub, which is in the middle of the
#       row now (the tub at 0.6 ft height, due south); a kept stop needs 0.9 ft, and left alone place_sweeps.py
#       moves it to (6.0, 22.25). It goes to the open floor between the vanity and the toilet, in front of the
#       window and under the skylight, the room's largest piece of clear floor: 1.74 ft to the tub, 1.78 ft to the
#       window wall. From there one looks back over the room: the vanity wall with both mirrors, the door and the
#       linen niche, the tub lengthwise with the shower behind its glass. Its straight line to S1 (6.93 ft) passes
#       0.52 ft from the corner of the vanity's top, and a body 0.45 ft to either side walks it both ways. A place
#       in the passage between the vanity and the tub, (4.5, 22.2), passes the rules too, but stands 1.5 ft from
#       the vanity's front, too close to see the vanity wall. S1 keeps its place inside the door.
# Nineteenth round (the whole house on the architect's set; DESIGN_V19 Part 6 section 9 and the hand-over notes of the
# teams that built the model, each place measured on the built model by its team):
#   A0  (5.50, 24.50): the seventeenth round's (2.0, 23.5) is inside the tub, which stands in the north-west corner.
#       2.28 ft to the shower's glass, 2.48 ft to the vanity's front, outside the glass door's swing
#   L2  (23.97, 14.14): it stood inside the dining table; 1.44 ft to the west wall, 1.45 ft to the west chair's back
#   L1  (31.0, 4.4): it stood 3 1/2 in from the armchair; 1.59 ft to the armchair's seat now
#   E0  (18.25, 44.25): inside the front door in the shorter foyer, 1.97 ft from the entry wall (first (18.331,
#       44.25), on the foyer's centre line; see the note under this list)
#   H1  (17.70, 34.4) and H2 (17.65, 27.04): the straight walk between them passes the laundry closet's leaf, which
#       stands open 45 degrees into the foyer, with 0.59 ft to spare
#   B4  (12.2, 34.0): it stood inside the office's desk; 1.79 ft to the door's leaf, 2.24 ft to the desk
#   A3  (5.9, 40.2): clear of the towel on the south wall (the first proposal, (5.6, 40.3), is 1.09 ft from it)
#   G0  (24.38, 33.3): on the garage floor, on the axis of the door from the foyer (its height is apply_sweeps.py's)
#   B3  (10.571, 44.208) and GA (19.021, 38.102): where they stand in the eighteenth round's tour. The teams measured
#       these places free on the new model (B3 2.31 ft clear; GA 2.27 ft from the console, 2.03 ft from the art); the
#       relaid plan would carry both about half a foot north with Bedroom 3 and the foyer's old middle
#   K0 and S0 keep their places. C3 is no seed any more: Bedroom 3's closet is a reach-in closet seen from B3.
# The stops that are not seeds (S1, C0, LC, Z0, Y0 to Y3, L3, L4, OP, OD and the rest) are place_sweeps.py's.
# After the round's check of the tour (a stop stands 2 ft or more square in front of the face of a leaf staged
# open beside it): E0 (18.25, 44.25), 1 in west of the foyer's centre line (18.331), 2.02 ft from the front door's
# leaf, and B2 (14.25, 10.30), 2.09 ft from Bedroom 2's leaf (the relaid plan has it at (13.748, 10.294), 1.59 ft
# from it). place_sweeps.py PLACED holds the same two places; here the look point travels with the seed.
NODE_MOVES = {'K0': (27.6, 26.9), 'S0': (9.0, 15.75), 'A0': (5.5, 24.5), 'L2': (23.97, 14.14), 'L1': (31.0, 4.4),
              'E0': (18.25, 44.25), 'H1': (17.7, 34.4), 'H2': (17.65, 27.04), 'B4': (12.2, 34.0), 'A3': (5.9, 40.2),
              'G0': (24.38, 33.3), 'B3': (10.571, 44.208), 'GA': (19.021, 38.102), 'B2': (14.25, 10.3)}
# the highlight reel: the old page's room stops (tools/web/build_site_data.py HIGHLIGHTS) plus the laundry sweep,
# after Bedroom 4, which the closet stands next to
# (nineteenth round: L7 in place of L8, which stood where the dining table stands now; C3 is gone with the walk-in
# closet of Bedroom 3)
# Seeds the rebuilt model has no place for: they leave the scene's tour with their edges (the technique of the
# withdrawn eighth round). C3 stood in Bedroom 3's walk-in closet, which is a reach-in closet behind sliding panels.
NODES_GONE = ('C3',)
HIGHLIGHTS = ['E0', 'L7', 'D0', 'K0', 'P0', 'B2', 'B3', 'B4', LAUNDRY_NODE, 'A0', 'A1', 'A3', 'S0', 'C0', 'G0']
# design.json is edited by hand: words of a layout the owner has replaced, reported when a view still has them
# (the kitchen-corner laundry closet and the small dining table of the fourth round; the primary bath and the open
# dressing area as they were until the fifth; black window frames without grids, the panelled refrigerator beside two
# wall ovens, the primary bath's wainscot, plaster and cream tile, and the fireplace as they were until the sixth;
# the primary suite of the sixth round, which the ninth replaced with the architect's Option B: the bath's vanity
# on the south wall, its shower under the skylight, its tall window with a transom and a roman shade; the suite of
# the ninth round, which the tenth plans again: the entry nook, the closet as the way into the bathroom with its
# second pocket door, the tub under the window, the vanity on the east wall, the bath without a skylight; and the
# skylights the tenth round removes: the kitchen's over the sink and the foyer's two; the places the bath's shower,
# tub and toilet had in the tenth round, which the eleventh puts in a row on the south wall; that row and the
# vanity on the north wall, which the twelfth round lays out again: vanity east, toilet north, tub and shower west;
# the floating oak slab with its carved basins, the vanity from the third round to the fourteenth, which the
# fifteenth replaces with a painted cabinet under a marble top; the twelfth round's places, which the seventeenth
# lays out again: the vanity on the left along the east wall, the toilet on the right, the tub under the window and
# the shower in the far corner beyond it with its glass door).
# The seventeenth round returns to a row on the south wall and to the vanity on the north wall. Five phrases that
# stood here are true again and are no longer reported: 'in a row along', 'the vanity wall, the north wall' and
# 'south-east corner behind' (the eleventh round's row), 'along the south wall' and 'the south wall, behind' (the
# sixth round's vanity wall). 'toilet in the middle' stays: the tub is in the middle now.
# The eighteenth round keeps that layout and replaces four pieces in it: the phrases of the toilet with a tank, of
# the paper stand and of the drain under the rain head are the seventeenth round's and are reported from now on.
SUPERSEDED = ('kitchen\'s south-west corner', 'behind one door', 'table for four',
              'Sage tile', 'sage-green', 'encaustic', 'between the vanity and the shower', 'dressing area',
              'black frame', 'black grid', 'large clear panes', 'panelled fridge', 'wall ovens',
              'wainscot', 'cream plaster above', 'cream tile', 'cream ceiling', 'fireplace', 'hearth',
              'entry nook', 'under the 2′0″ × 2′6″ skylight',
              'below its transom', 'roman shade',
              'way into the bathroom', 'second pocket door',
              # (nineteenth round: 'corner under the window', 'now the east wall' and 'fills the south-west corner',
              # words of the ninth and tenth rounds, are true of the architect's set again and are no longer listed)
              'draws no skylight', '3′6″ × 4′ skylight', 'over the sink and dishwasher', 'two foyer skylights',
              'compact freestanding', 'toilet is on the east wall',
              'toilet in the middle',
              'back to the far wall',
              'pocket door on the west',           # fourteenth round: the closet's door is in the bedroom's south wall
              'floating solid-oak', 'carved into the wood',    # fifteenth round: the vanity is a painted cabinet
              # (seventeenth round: the twelfth round's places of the vanity, the toilet, the tub and the shower were
              # reported from then on. The nineteenth round returns to that arrangement, so those phrases are no
              # longer in the list.)
              # eighteenth round: the seventeenth round's toilet with a tank on the south wall, its paper stand
              'its tank on the south wall', 'paper stand',
              # nineteenth round: what the architect's set replaced (only words a text about the new house cannot
              # use: "the cooktop is gone" is a true sentence, so 'cooktop' is not listed)
              'glazed to the floor', 'pair of narrow doors', 'wall-hung bowl', 'low white ledge', 'slot drain',
              'lower lites', 'standing-seam', 'three skylights', 'covered porch',
              'bed is turned', 'open linen niche', 'grid bars on every',
              # twentieth round: the nineteenth round's bay (10 ft wide at the room, a 6 ft centre window, 2'-6"
              # casements), the shared bathroom's tub, the foyer roof's hipped end, and the set of 8 December as the
              # one the house follows. ('walk-in shower', a word of the seventeenth round's primary bath that the
              # nineteenth round listed, is no longer in the list: the shared bathroom has a walk-in shower.)
              '10′0″ wide at the room', 'centre window, 6′0″', 'casement, 2′6″', 'alcove tub', 'tub keeps',
              'hipped end', 'latestDesign.pdf')

# ---------------------------------------------------------------------------------------------------------------------
# Sixth round (2026-11-20): the primary suite as the architect's sheet divides it, and the taller shower window of the
# Bedroom 3 bathroom (bl/revision_spec.py; Blender side: bl/revisions.suite_rooms, bath_door, bath_window,
# primary_bath_skylight, bedroom3_bath_window). The ninth round (below) builds the suite again, on Option B: the tags
# and names here are still the suite's, its numbers are the ninth round's.
PRIMARY_BEDROOM, PRIMARY_BATH, BEDROOM_3_BATH = 'M01', 'M03', 'M09'
SUITE_CLOSET_ROOM = 'M05'           # the walk-in closet keeps the tag of the open dressing area it replaces
SUITE_VESTIBULE_ROOM = 'M14'        # new: the next free M tag
SUITE_CLOSET_DOOR = 'D18'           # new: the next free D tag
BATH_DOOR, SUITE_ENTRY, BED_OPENING = 'D08', 'D09', 'D10'
SUITE_CLOSET_NODE, SUITE_VESTIBULE_NODE = 'C0', 'S0'
SUITE_CLOSET_NAMES = ('Primary dressing + storage', 'Walk-in closet')   # room M05 before / after the round
# Fourteenth round (2026-12-03): the closet's one door D18 is in its NORTH wall, the bedroom's south wall, and faces
# the bedroom and the garden (bl/revision_spec.py SUITE_CLOSET_DOOR_WALL / _AXIS / _C / _SPAN / _POCKET, marked
# "v11 closet"); its east wall, where the tenth round had the door, is one plain piece. The three boxes the tenth
# round appended for that east wall (north of the door, header, pocket) are no pieces of the house any more: on a
# scene that still has them (a re-run without apply_relayout.py) each takes the place of one of the three pieces
# RV.suite_closet_walls() returns now, in place, so that no stale box stays and no index shifts (suite_walls()).
SUITE_CLOSET_WALLS_V10 = ('Primary closet east wall north of the door', 'Primary closet east wall door header',
                          'Primary closet east wall door pocket')
# What the tenth round built at the closet's door, for its own entry of the change list (changes_10()): the spec's
# constants hold the fourteenth round's values now.
TENTH = {'closet door': ('at the north end of that wall, used from the vestibule', 'south'),
         'closet tower': 'north'}
ROUND_14_DATE = '2026-12-03'
# Fifteenth round (2026-12-04, the day of the owner's request): the primary bath's vanity unit, rebuilt after the
# owner's three photos of a sink (bl/revision_spec.py "v15 vanity"; changes_15()). Its place and size were the twelfth
# round's (RV.BATH_VANITY_V12 now), so that round changed neither the note of M03 nor the checks on that rectangle.
# The seventeenth round turned the same cabinet onto the north wall (below).
ROUND_15_DATE = '2026-12-04'
# Sixteenth round (2026-12-07, the day of the owner's request and choice): the Bedroom 3 bathroom re-arranged so that
# its open door shows the vanity and not the toilet (bl/revision_spec.py "v16", BED3_BATH_*; changes_16()). The room
# (M09), its window W11 and its stop A3 stay; the door D05 is narrower, and the pieces of its wall follow.
ROUND_16_DATE = '2026-12-07'
BED3_BATH_DOOR = 'D05'              # the bathroom's sliding pocket door, in the wall between it and Bedroom 3
# The pieces of that wall in scene.objects that the round reshapes: RV.bed3_bath_door_wall() gives them by index, with
# their names; here the group each is in (reshape() checks name and group at the index).
BED3_BATH_DOOR_WALL = {3355: 'walls', 3357: 'walls', 3358: 'walls', 3359: 'walls', 3360: 'door', 3361: 'trim',
                       3362: 'trim', 3363: 'trim', 4024: 'trim', 4025: 'trim', 4028: 'trim', 4029: 'trim',
                       4030: 'trim', 4031: 'trim'}
BED3_BATH_LEAF, BED3_BATH_SKIRTINGS = 3360, (4024, 4025, 4028, 4029, 4030, 4031)
# How far a skirting's end stood, before the round, from where the round's rule would have put it at the old
# opening: on the bedroom face the shell's runs stopped 0.03 ft short of the pocket jamb's outer face and ran 0.086 ft
# past the strike jamb's, into the opening; the round ends each run on its jamb.
BED3_BATH_SKIRT_TOL = 0.09
# The wall-hung toilet (bl/zones/baths_kit.wall_hung_wc, as built): how far the pan reaches out from the tile.
BED3_BATH_WC_OUT = 1.75
# Seventeenth round (2026-12-08, the day of the owner's request): the primary bath's fixtures laid out again to the
# owner's words (bl/revision_spec.py "v17 bath"; changes_17(); the note of M03 in suite_rooms()): the vanity on the
# north wall, the toilet, the tub and a walk-in shower in a row on the south wall. The room (M03), its door D08, the
# window W13, the skylight W20 and the stop S1 stay; the stop A0 moves (NODE_MOVES).
ROUND_17_DATE = '2026-12-08'
# What that round's texts say and the spec has no constant for, as built (bl/zones/baths_primary.py; measured on the
# built model: tools/render/DESIGN.md, "Seventeenth round"):
BATH_WC_BOWL_CLEAR = 1.75           # RV.BATH_TOILET_CLEAR ended 21 in in front of that round's bowl (front: z 26.037;
#                                     the eighteenth round's wall-hung bowl: RV.BATH_WC_FRONT_Z, 26.097)
BATH_SHOWER_TILE = 0.065            # the shower's wall tile stands this far before the wall (south wall: face z 28.297)
BATH_TOWEL_BAR_IN = 50              # the towel bar's height in inches (BAR_Y): the towel's hem clears the tub's rim
# Eighteenth round (2026-12-09, the day of the owner's word): nine small refinements of the primary bath, built into
# the seventeenth round's layout, which stays (bl/revision_spec.py "v18 bath"; changes_18(); the note of M03 in
# suite_rooms(); the `type` of W13 in window_types()). No room, door, stop or opening view moves.
ROUND_18_DATE = '2026-12-09'
# What that round's texts say and the spec has no constant for, as built (bl/zones/baths_primary.py,
# baths_primary_kit.py, baths_kit.py; measured on the built model: tools/render/DESIGN.md, "Eighteenth round"):
BATH_GLASS_TOP = 6.6                # the top edge of the shower's glass panel (GY1), where the stay's clamp grips it
BATH_CEILING_BEAM_EAST = 6.1325     # the east face of the ceiling beam (BEAM_X 5.881, as hewn)
BATH_WC_SEAT_IN = '16 1/2'          # the wall-hung bowl's seat above the floor tile (baths_kit.wall_hung_wc: 16.44 in)
BATH_WC_REACH = 1.765               # ... and how far the bowl with its seat reaches out from the ledge's face
BATH_VANITY_TOP = 2.83              # the top of the vanity's marble (VAN_TOP_Y): 34 in
BATH_WIN_SILL_UNDER = 3.936         # the underside of the window's stone sill
BATH_EXHAUST_HALF = 0.39            # half the side of the exhaust grille's plate (baths_kit.exhaust_grille, 9 3/8 in)
BATH_BASIN_W = 19.0 / 12            # a basin's width along the vanity (its opening in the marble: 19 in)
BATH_CACTUS_MOVED_IN = 3            # how far east the cactus was moved on the vanity's top, in inches (2.98)
# The thirteenth round (2026-12-02) did two things in one release: it laid out the primary bath again (the vanity on
# the far wall, a low wall beside the door, a smaller tub) and turned the closet's door to the bedroom. The next day
# the owner asked for the previous version back, the whole of it, and the round was taken back completely (the tour
# returned to the twelfth-round release): nothing of its bath is in the data, and the closet's door is in it as the
# fourteenth round's, which the owner asked for by itself. The thirteenth stays in the list as one line, like the
# eighth (ROUND_8): the rounds are numbered without a gap.
ROUND_13 = {'date': '2026-12-02', 'changes': [
    'Withdrawn at the owner\'s request. This round had laid out the primary bathroom again, with the vanity on the '
    'far wall, a low wall beside the door and a smaller tub, and had turned the walk-in closet\'s door to the '
    'bedroom. The tour went back to the twelfth round, and the bathroom is as that round built it; the closet\'s '
    'door was turned to the bedroom again in the fourteenth round, the bathroom\'s vanity unit was replaced in '
    'the fifteenth, and the bathroom\'s fixtures were laid out again in the seventeenth']}
# existing SCENE objects the round reshapes in place, besides the suite's walls (ninth round, below): the wall below /
# above W11 and its frame, and the two old leaves
BED3_BATH_WIN_WALLS = ('Ensuite privacy window sill wall', 'Ensuite privacy window head wall')
BED3_BATH_WIN_PARTS = ('Ensuite privacy window frame', 'Ensuite privacy window mullion',
                       'Ensuite privacy window glazing')
BED3_BATH_WIN_RAIL = 0.1            # bl/revisions.bedroom3_bath_window: this much above the sill / below the head keeps
#                                     its section when the frame is stretched onto the new opening
BED3_BATH_WIN_GLASS_IN = 0.01       # ... and the pane ends this far inside the opening's jambs
SUITE_ENTRY_OLD_LEAF = 'Primary suite entrance door — south hinged, open inward'
BATH_DOOR_OLD_LEAF = 'Primary bathroom privacy door — shown open'
FACES = ('x0', 'x1', 'y0', 'y1', 'z0', 'z1')
SAME = 1e-4                         # ft: a face this near its new place has been moved already (a re-run)

# ---------------------------------------------------------------------------------------------------------------------
# Seventh round (2026-11-21): white windows with grid lines (bl/revision_spec.py WINDOW_*; Blender side:
# bl/revisions.white_windows), the visible refrigerator beside the microwave (bl/zones/kitchen_dining_kitchen.py), the
# primary bath's white walls (bl/zones/baths_primary.py), the living room without its fireplace (bl/zones/living.py)
# and the sky turned to the sun (bl/lighting.py). Nothing in it moves a wall or an opening.
#
# The grid of each window and glazed door: (lites wide, lites high) of each sash, in the order of the build log (along
# the wall, the lower tier before the transom). It repeats what white_windows lays out on the built model and prints
# as `grids` on the build log's `revisions:` line, where the bay's three sashes are W09a, W09b, W09c;
# `--check-grids BUILD_LOG` compares the two.
WINDOW_GRIDS_V7 = {
    'W01': ((3, 5), (3, 5)), 'W02': ((2, 4), (2, 4)), 'W03': ((4, 5),), 'W04': ((4, 5),),
    'W05': ((1, 3), (1, 3)), 'W06': ((1, 3), (1, 3)), 'W07': ((2, 3), (2, 3)), 'W08': ((2, 4), (2, 4), (2, 4)),
    'W09': ((2, 5), (3, 5), (2, 5)), 'W10': ((2, 3), (2, 3)), 'W11': ((1, 3), (1, 3)), 'W12': ((2, 3), (2, 3)),
    'W13': ((3, 2),), 'W14': ((2, 3),), 'W15': ((2, 3),), 'W17': ((3, 2),),
    'D14': ((2, 5),),
}       # W13, W14, W15: the ninth round's windows (one sash each; until then two sashes each, W13 under a transom)
GARDEN_DOOR = 'D14'                 # the living room's glazed door to the deck: white with a grid, like the windows
#                                     (until the nineteenth round, which makes it a blank white leaf: no glass, no grid)
# Nineteenth round: grid bars only where sheet A3.0 draws them. (lites wide, lites high) of each pane with bars, from
# bl/revision_spec.py V19_WINDOWS: the kitchen window W08 (2 x 3 in each of its two sashes) and the bay's centre unit
# (W09, 3 x 3; the build log calls it W09b). `--check-grids BUILD_LOG` compares this table with a build.
WINDOW_GRIDS = V19.WINDOW_GRIDS
WINDOW_FINISH = 'white frame, white grid bars'
# The primary bath's walls (a sentence of the room's note): the board wainscot, its cap rail and the plaster are gone.
# The stone is on the wall the vanity stands on: the south wall until the ninth round, the east wall in the ninth,
# the north wall in the tenth and eleventh, the east wall again from the twelfth to the sixteenth, the north wall
# again since the seventeenth.
PRIMARY_BATH_WALLS = (f'Walls: natural stacked stone on the vanity wall ({RV.BATH_STONE_WALL}); every other wall plain '
                      'white from the floor to the ceiling above a white tile base; matte white tile in the shower; '
                      'white ceiling.')
# The concept's fireplace on the living room's east wall (names in scene.objects), and the groups of scene.objects
# that the web side reads: tools/web/dimension_plan.py (walls, door leaves, foundations) and
# tools/web/build_site_data.py (walls, foundations).
FIREPLACE = r'fireplace|hearth|mantel|painted brick'
DRAWN_GROUPS = ('walls', 'door', 'garageDoor', 'base')

# ---------------------------------------------------------------------------------------------------------------------
# Ninth round (2026-11-29): the primary suite as the architect's Option B draws it (sizes/optionB.pdf, sheet SKA005;
# the owner: "Primary suite only"). bl/revision_spec.py "v8 suite" and "v8 bath"; Blender side: bl/revisions.py
# suite_rooms, primary_bedroom_windows, bath_window, primary_bath_skylight, primary_bath_fit_out and the zones
# primary_suite*, baths_primary*. Nothing outside the suite moves.
OPTION_B = 'sizes/optionB.pdf, sheet SKA005'
SUITE_NOOK_NAMES = ('Primary vestibule', 'Entry nook', 'Vestibule')    # room M14: sixth, ninth, tenth round (the last is written)
HALL_CLOSET_ROOM, HALL_CLOSET_DOOR = 'M15', 'D19'            # the ninth round's hall closet; gone in the tenth (below)
NOOK_REGION = 'entry_nook'          # new room region of scene_classification.json: the entry nook (its id in the tour)
# The hall closet's door is shown closed and nobody stands in the closet: "Visit in 3D" and a click on the room go to
# the hall's stop that looks at the door. H3 stands 4.6 ft east of the wall the door is in and sees the whole leaf
# (rays on the built model); T2, nearer, stands 1.3 ft off that wall and sees the leaf at a flat angle. The stop stays
# the hall's: tools/web/build_site_data.py gives a room nobody stands in only a stop that carries the room's name.
HALL_CLOSET_NODE = 'H3'
# Tenth round: the hall closet is gone (its place is the primary bath's linen niche, its door opening is closed);
# the tags M15 and D19 stay retired. What the ninth round built and the tenth replaces, as the change lists quote
# it (ft): bl/revision_spec.py's SUITE_* / BATH_* constants are the tenth round's now.
NINTH = {'closet': (7.5, 5.0), 'nook': 3.166}       # (the ninth round's entries themselves: changes_9())
# The skylights of the house since the tenth round, in the order of the schedule: tag -> (name, the clear well's
# rectangle x0, x1, z0, z1 or None when the house has no such skylight, height of the glass's centre as built, the
# stop "Visit in 3D" goes to, where it is). W20 was the primary bath's skylight from the second round to the eighth
# release; W16 (kitchen, over the sink) and W18 / W19 (foyer) are removed and their tags stay retired.
# The tags: the primary bath's skylight is W20 as it always was (the ninth round's code said it would come back by
# itself); the dining area's and the foyer's one are new things and take the next free tags.
# The heights are measured on the built model (the middle of each pane: 8.894..9.846, 10.557..12.663, 10.476..11.801;
# bl/skylights.py lays the pane on the roof plane, and the web side has no roof to read them from). The stop is the
# one of the skylight's room that sees most of its glass (rays from the eye through a 7 x 7 grid over the well's
# mouth: A0 20 of 49 and S1 5; D1 8, straight ahead in its opening view; H1 10, the foyer's own stop). `{off}`: how
# far the bath's well is from the west wall.
BATH_SKYLIGHT = 'W20'
SKYLIGHTS_V10 = {
    BATH_SKYLIGHT: ('Primary bathroom skylight', RV.PRIMARY_BATH_SKY, 9.37, 'A0',
                    'Roof glazing on the west roof plane, {size}, in a white well through the ceiling beside the west '
                    'window W13, {off} in off the west wall'),
    'W21': ('Dining skylight', RV.DINING_SKY, 11.61, 'D1',
            'Roof glazing on the east plane of the main roof, {size}, in a white well through the ceiling over the '
            'open floor north of the kitchen island'),
    'W22': ('Foyer skylight', RV.FOYER_SKY[0] if RV.FOYER_SKY else None, 11.14, 'H1',
            'Roof glazing on the entry roof\'s east slope, {size}, in a white well through the ceiling halfway '
            'along the foyer'),
}
SKYLIGHTS_GONE = ('W16', 'W18', 'W19')
# Nineteenth round: the house's four skylights are the rows of bl/revision_spec.py V19_SKYLIGHTS (W20 primary bath,
# W21 dining, W22 and W23 foyer; the schedule quotes the roof unit's size and states the well in the text), written
# by revisions_web_v19.skylights(). The windows W06 and W10 are gone and their tags stay retired, like the three above.
SKYLIGHTS = RV.V19_SKYLIGHTS
WINDOWS_GONE = tuple(RV.V19_WINDOWS_RETIRED)
# What the sixth round built and the ninth replaces, as the change lists quote it (ft). bl/revision_spec.py held these
# numbers until the ninth round; its SUITE_* / BATH_* / PRIMARY_BATH_SKY constants are Option B's now.
SIXTH = {'closet': (6.083, 8.0), 'vestibule': (4.583, 8.0), 'closet door': (2.5, 6.67, 'south'), 'entry': 2.667,
         'entry south of the sheet': 1.667, 'shower': (5.0, 3.0), 'vanity': 6.5, 'window': 3.0, 'skylight': (2.0, 2.5)}
# The eighth round (2026-11-24) rebuilt the whole model on the architect's first sheet. The owner did not want it and
# it was taken back completely (the tour returned to the seventh-round release), so no number of it is in the data.
# It stays in the list as one line: the rounds are numbered without a gap, and the next one is the ninth.
ROUND_8 = {'date': '2026-11-24', 'changes': [
    'Withdrawn at the owner\'s request. This round had rebuilt the whole model on the architect\'s first sheet '
    '(sizes/sizes.pdf, sheet SKA002); none of it is in the tour, which went back to the seventh round']}
# The suite's west wall in scene.objects, north to south, by index (three pieces share the name "Primary — west wall";
# indices are fixed and the name is checked): solid wall, wall below a window (sill wall), wall above it (header).
WEST_WALL = {'W15 north': (1824, 'Primary — west wall'), 'W15 sill': (1825, 'Primary — west wall'),
             'W15 head': (1826, 'Primary — west wall'),
             'between': (3180, 'Primary west wall — north of added window'),
             'W14 sill': (3182, 'Primary west wall — added window sill wall'),
             'W14 head': (3183, 'Primary west wall — added window header'),
             'W14 south': (3181, 'Primary west wall — south of added window'),
             'closet': (1833, 'Walk-in closet — west wall'),
             'W13 sill': (3165, 'Primary bathroom west wall — north solid'),
             'W13 head': (3168, 'Primary bathroom west wall — above privacy window'),
             'bath south': (3166, 'Primary bathroom west wall — south solid'),
             'old W13 sill': (3167, 'Primary bathroom west wall — below privacy window')}
# ... its three panes (group 'glass'; W14 was two sashes, one above the other: its two panes share the one pane now)
WEST_PANES = {'W15': ((1832, 'Primary — west wall'),),
              'W14': ((3198, 'Primary added west window — clear insulated glazing'),
                      (3199, 'Primary added west window — clear insulated glazing')),
              'W13': ((3178, 'Primary bathroom obscured privacy glazing — awning window'),)}
# how far inside the wall opening the glass begins, as built: (at each jamb, at the sill and the head). The liners and
# the sash of bl/revision_spec.py SUITE_WIN_LINERS / SUITE_WIN_SASH, less the pane's lap into the sash
# (bl/revisions.primary_bedroom_windows, bath_window).
WEST_GLASS_IN = {'W15': (0.150, 0.175), 'W14': (0.150, 0.175), 'W13': (0.147, 0.175)}
BATH_FLOOR = (1764, 'Primary ensuite porcelain floor')      # the bath's floor slab: carried north with the room
SHARED_BATH_NORTH = 'Shared bathroom north / walk-in south'  # of this wall only the west end belongs to the suite
NORTH_HEADER = (1901, 'Retained overhead header at open primary bedroom connection')    # gone: see suite_walls()


def ft(v):
    """Feet-inches to the nearest 1/8 inch (tools/web/dimension_plan.py ft())."""
    n = round(v * 96)
    return '%d′%d%s″' % (n // 96, n % 96 // 8, ['', '⅛', '¼', '⅜', '½', '⅝', '¾', '⅞'][n % 8])


def fi(v):
    """Feet-inches as the change lists write them, to the nearest 1/8 inch: 2'-10", 3'-4 3/8"."""
    n = round(v * 96)
    return '%d\'-%d%s"' % (n // 96, n % 96 // 8, ['', ' 1/8', ' 1/4', ' 3/8', ' 1/2', ' 5/8', ' 3/4', ' 7/8'][n % 8])


def size_labels(meas):
    """Tour-stop size captions from the Dimensions sheet's clear room sizes (so they follow the plan)."""
    rooms = {r['id']: r for r in meas['rooms']}

    def wd(mid, extra=''):
        r = rooms[mid]
        return f"{ft(r['width_ft'])} × {ft(r['depth_ft'])}{extra} · {r.get('basis', 'P')}"
    f = rooms['M11']
    door = RV.V19_DOORS['D01']['leaf'][0]
    return {
        'P0': wd('M01'), 'B2': wd('M02'),
        'A0': wd('M03') + ' · skylight over the tub', 'A1': wd('M04'),
        SUITE_CLOSET_NODE: wd(SUITE_CLOSET_ROOM), SUITE_VESTIBULE_NODE: wd(SUITE_VESTIBULE_ROOM),
        'B4': wd(BEDROOM_4, ' overall, L-shaped + separate reach-in closet'), 'B3': wd('M08', ' + bay'),
        'A3': wd('M09'), 'L0': f'{ft(LIVING_W)} living-room width · R',
        'E0': f"{ft(door)} entrance · {ft(f['width_ft'])} × {ft(f['depth_ft'])} foyer · P",
        'K0': 'island with four stools · dining table toward the living room',
        'G0': f'{ft(GARAGE_W)} × {ft(GARAGE_D)} · R',
    }


def r4(v):
    return round(float(v), 4)


def inches(feet):
    """Inches to the nearest quarter, as '27', '30¼'."""
    n = round(feet * 48)
    return '%d%s' % (n // 4, ['', '¼', '½', '¾'][n % 4])


def upsert(rows, entry, key='id'):
    """Replace the row of `rows` with the same `key` in place, else append; returns the row's index."""
    for i, r in enumerate(rows):
        if r.get(key) == entry[key]:
            rows[i] = entry
            return i
    rows.append(entry)
    return len(rows) - 1


def laundry_room():
    """Room M13: the closet's clear inside. Its width is the north-south size, across the doors, and its depth the
    east-west size, from the door wall to the back wall (the owner's 2'-10" x 3'-0"); bounds_ft stays x0 x1 z0 z1."""
    x0, x1, z0, z1 = RV.LAUNDRY_CLEAR
    w, d = z1 - z0, x1 - x0
    uw, ud, uh = (inches(v) for v in (RV.LAUNDRY_UNIT_W, RV.LAUNDRY_UNIT_D, RV.LAUNDRY_UNIT_H))
    return {'id': LAUNDRY_ROOM, 'kind': 'room', 'basis': 'P', 'name': 'Laundry closet',
            'bounds_ft': [r4(x0), r4(x1), r4(z0), r4(z1)], 'width_ft': r4(w), 'depth_ft': r4(d),
            'area_sqft': round(w * d, 2),
            'note': f'Clear interior size: {ft(w)} wide (north to south, across the doors) and {ft(d)} deep (door wall '
                    'to back wall). Carved out of Bedroom 4\'s north-east corner; it opens east onto the foyer through '
                    f'the doors {LAUNDRY_DOOR}. Stacked front-load washer and dryer, each {uw} × {ud} × {uh} in (width '
                    f'× depth × height), facing the foyer, under the {RV.LAUNDRY_CEILING:g} ft ceiling.',
            'node': LAUNDRY_NODE}


def bedroom_4(room):
    """Bedroom 4 (M07) after the cut, in place: the overall clear size stays; the area leaves out the corner the
    closet takes with its two new walls (east-west from the closet's west wall face to the room's east wall,
    north-south from the room's north wall to the closet's south wall face). Returns that corner's size."""
    bx0, bx1, bz0, bz1 = room['bounds_ft']
    cut_w, cut_d = bx1 - RV.LAUNDRY_OUTER[0], RV.LAUNDRY_OUTER[3] - bz0
    if not (0 < cut_w < bx1 - bx0 and 0 < cut_d < bz1 - bz0):
        raise SystemExit('the laundry closet (bl/revision_spec.py LAUNDRY_OUTER) does not lie in the north-east corner '
                         'of %s %s' % (room['id'], room['bounds_ft']))
    room['area_sqft'] = round(room['width_ft'] * room['depth_ft'] - cut_w * cut_d, 2)
    room['note'] = ('Clear interior size overall; excludes walls. L-shaped: the laundry closet is taken out of the '
                    f'north-east corner, and the area leaves out {ft(cut_w)} × {ft(cut_d)} for the closet and its two '
                    'walls. Flat 8 ft ceiling (no vault).')
    return cut_w, cut_d


def laundry_door():
    """Door D17 in the host wall (axis 'z': the opening runs along z on the wall line x = c)."""
    d0, d1 = RV.LAUNDRY_DOOR_Z
    north, south = RV.LAUNDRY_DOOR_HINGES
    return {'id': LAUNDRY_DOOR, 'name': 'Laundry closet doors (pair)', 'axis': RV.LAUNDRY_DOOR_AXIS,
            'c': r4(RV.LAUNDRY_DOOR_C), 'start': r4(d0), 'end': r4(d1), 'width': r4(d1 - d0),
            'height': RV.LAUNDRY_DOOR_HEAD, 'sill': 0, 'head': RV.LAUNDRY_DOOR_HEAD,
            'type': f'Pair of hinged leaves, one on the {north} jamb and one on the {south} jamb, opening '
                    f'{RV.LAUNDRY_DOOR_SWING} into the foyer; shown open {RV.LAUNDRY_DOOR_OPEN_DEG:g} degrees',
            'node': LAUNDRY_NODE, 'kind': 'door', 'basis': 'P'}


def laundry_objects():
    """SCENE boxes to append: the closet's wall pieces (the header over the doors included) and its two open leaves."""
    out = []
    for name, x0, x1, y0, y1, z0, z1 in RV.laundry_walls():
        out.append(dict({'name': name, 'p': [r4((x0 + x1) / 2), r4((y0 + y1) / 2), r4((z0 + z1) / 2)],
                         's': [r4(x1 - x0), r4(y1 - y0), r4(z1 - z0)]}, **WALL_LOOK, rot=0, **BOX_LOOK))
    for leaf in RV.laundry_leaves():    # at run time: the leaf boxes follow the hinge geometry of the spec
        out.append(dict({'name': leaf['name'], 'p': [r4(v) for v in leaf['center']], 's': [r4(v) for v in leaf['size']]},
                        **LEAF_LOOK, rot=round(leaf['rot'], 6), **BOX_LOOK))
    return out


def cut_host_wall(objs):
    """The door opening: shorten the host wall, an existing SCENE object (Bedroom 4's east wall north of the bedroom
    door), to the part the opening leaves of it, from the south jamb to the bedroom door. Only its z extent changes;
    index, name, thickness and look stay. The return north of the opening and the header are among the appended
    boxes. Refuses when the object is not where the spec expects the wall. Returns the object's index."""
    name, x0, x1, _, _, z0, z1 = RV.laundry_host_wall()
    found = [i for i, o in enumerate(objs) if o.get('name') == name and o.get('group') == 'walls']
    if len(found) != 1 or RV.LAUNDRY_DOOR_AXIS != 'z':
        raise SystemExit('laundry closet: expected one wall object named %r running along z, found %d'
                         % (name, len(found)))
    o = objs[found[0]]
    oz0, oz1 = o['p'][2] - o['s'][2] / 2, o['p'][2] + o['s'][2] / 2
    uncut = abs(oz0 - RV.LAUNDRY_HOST_WALL_Z[0]) <= HOST_TOL      # as apply_relayout.py leaves it
    if (abs(o['p'][0] - (x0 + x1) / 2) > HOST_TOL or abs(oz1 - z1) > HOST_TOL
            or not (uncut or abs(oz0 - z0) <= HOST_TOL) or abs(o.get('rot') or 0) > 1e-6):
        raise SystemExit('laundry closet: wall %r is at x %.4f, z %.4f..%.4f in the scene; bl/revision_spec.py expects '
                         'x %.4f, z %.4f..%.4f' % (name, o['p'][0], oz0, oz1, (x0 + x1) / 2,
                                                   RV.LAUNDRY_HOST_WALL_Z[0], z1))
    o['p'] = [o['p'][0], o['p'][1], r4((z0 + z1) / 2)]
    o['s'] = [o['s'][0], o['s'][1], r4(z1 - z0)]
    return found[0]


def changes_5(bed4, cut):
    """The fifth round (2026-11-20), with the closet's and Bedroom 4's numbers from the spec and the schedule."""
    x0, x1, z0, z1 = RV.LAUNDRY_CLEAR
    return [
        'Laundry closet moved out of the kitchen: it is carved out of Bedroom 4\'s north-east corner and opens east '
        'onto the foyer, on the foyer\'s west side next to the bedroom door. '
        f'{fi(z1 - z0)} wide x {fi(x1 - x0)} deep clear, the stacked front-load washer and dryer behind a pair of doors '
        f'in a {fi(RV.LAUNDRY_DOOR_W)} x {fi(RV.LAUNDRY_DOOR_HEAD)} opening, shown open',
        f'Bedroom 4 is L-shaped after the cut: {fi(bed4["width_ft"])} x {fi(bed4["depth_ft"])} overall as before, less '
        f'{fi(cut[0])} x {fi(cut[1])} for the closet and its two walls ({bed4["area_sqft"]:.1f} sq ft); the desk stands '
        'in the niche between the nightstand and the closet\'s back wall',
        'Dining table moved from the family-room side of the island to the island\'s west end, the shared-bathroom '
        f'side, in line with the island: {DINING_TABLE_V5}, three chairs on each long side, none at the ends, no rug; the '
        'floor between the island and the family room is open',
        'Kitchen south wall back to its third-round layout: refrigerator and oven tower at the west (hall) end, then '
        'the counter under three glass-front uppers and the cooktop under the hood (until the seventh round the '
        'refrigerator stood behind cabinet panels and the tower held two wall ovens)',
    ]


# ------------------------------------------------------------------- sixth and ninth round (the suite): SCENE objects
def box_of(o):
    """(x0, x1, y0, y1, z0, z1) of a SCENE box that is not turned."""
    p, s = o['p'], o['s']
    return (p[0] - s[0] / 2, p[0] + s[0] / 2, p[1] - s[1] / 2, p[1] + s[1] / 2, p[2] - s[2] / 2, p[2] + s[2] / 2)


def named(objs, name, group):
    """Indices of the SCENE boxes of `group` called `name`."""
    return [i for i, o in enumerate(objs)
            if o.get('name') == name and o.get('group') == group and o.get('shape') == 'box']


def reshape(objs, name, at=None, group='walls', index=None, **faces):
    """Move faces of an existing SCENE box IN PLACE: `faces` (x0=..., z1=...) are the faces the round moves, `at` the
    faces the spec says it must already have (within HOST_TOL; else the scene is not the one bl/revision_spec.py
    describes and the change is refused). Index, name and look stay, and so does every axis whose faces are where
    they should be already, so a re-run writes nothing new. The box is found by its name, which must be the only one
    of its group, or, where several pieces share a name, by `index` (indices are fixed; the name is checked).
    Returns the object's index."""
    found = named(objs, name, group) if index is None else \
        [index] if index < len(objs) and index in named(objs, name, group) else []
    if len(found) != 1:
        raise SystemExit('expected one %s box named %r%s in the scene, found %d'
                         % (group, name, '' if index is None else ' at index %d' % index, len(found)))
    o = objs[found[0]]
    old = dict(zip(FACES, box_of(o)))
    off = ['%s %.4f (spec %.4f)' % (f, old[f], v) for f, v in (at or {}).items() if abs(old[f] - v) > HOST_TOL]
    if off or abs(o.get('rot') or 0) > 1e-6:
        raise SystemExit('%r is not where bl/revision_spec.py expects it: %s'
                         % (name, ', '.join(off) or 'it is turned'))
    for k, ax in enumerate('xyz'):
        lo, hi = faces.get(ax + '0', old[ax + '0']), faces.get(ax + '1', old[ax + '1'])
        if abs(lo - old[ax + '0']) < SAME and abs(hi - old[ax + '1']) < SAME:
            continue
        if hi - lo < 0.01:
            raise SystemExit('%r would be %.4f ft long along %s' % (name, hi - lo, ax))
        o['p'][k], o['s'][k] = r4((lo + hi) / 2), r4(hi - lo)
    return found[0]


def wall_box(row):
    """A new SCENE wall box from a row (name, x0, x1, y0, y1, z0, z1) of bl/revision_spec.py."""
    name, x0, x1, y0, y1, z0, z1 = row
    return dict({'name': name, 'p': [r4((x0 + x1) / 2), r4((y0 + y1) / 2), r4((z0 + z1) / 2)],
                 's': [r4(x1 - x0), r4(y1 - y0), r4(z1 - z0)]}, **WALL_LOOK, rot=0, **BOX_LOOK)


def leaf_box(leaf):
    """A new SCENE door-leaf box from a leaf of bl/revision_spec.py (`name`, `center`, `size`, `rot`)."""
    return dict({'name': leaf['name'], 'p': [r4(v) for v in leaf['center']], 's': [r4(v) for v in leaf['size']]},
                **LEAF_LOOK, rot=round(leaf['rot'], 6) or 0, **BOX_LOOK)


def suite_walls(objs):
    """The partitions of the primary suite as the ninth round has them (bl/revision_spec.py "v8 suite"). Existing
    pieces are reshaped in place, each keeping its height: the bedroom's south wall stands 9 in further south and
    runs on to the nook face of the closet's east wall; the closet / bath wall (west of its door, and the header
    over it) stands 2'-3" further north; the suite entry wall's three pieces close on the hinged door's opening,
    the southern one being the pier between the two doors now; the shared bath's north wall ends in the bath's east
    wall. The header the concept had over the bedroom opening is gone from the build (the bedroom is open to the
    nook up to the ceiling) and an object may not be removed: what is left of it lies inside the bedroom's south
    wall, from its old west end to that wall's new east end, so that nothing spans the opening. The closet's east
    wall (one plain piece since the fourteenth round) and the two pieces of the bedroom's south wall at the closet's
    door (the header over it, the wall east of it; the wall west of it is the existing piece, shortened in place)
    are appended, at the indices the tenth round's three east-wall pieces had; on a scene that still holds those
    three they are replaced in place (SUITE_CLOSET_WALLS_V10). Returns (indices reshaped, indices appended)."""
    done, new = [], []
    for name, box in RV.suite_existing_walls().items():
        found = named(objs, name, 'walls')
        if len(found) != 1:
            raise SystemExit('expected one walls box named %r in the scene, found %d' % (name, len(found)))
        old, full = dict(zip(FACES, box_of(objs[found[0]]))), dict(zip(FACES, box))
        run = 'x' if box[1] - box[0] >= box[5] - box[4] else 'z'
        # the ends along the wall take the spec's numbers, the faces across it only where the wall itself moved;
        # of the shared bath's wall only the west end is the suite's (its east end keeps the relaid plan's number)
        moves = {f: v for f, v in full.items() if f[0] == run or (f[0] != 'y' and abs(old[f] - v) > HOST_TOL)}
        if name == SHARED_BATH_NORTH:
            moves = {'x0': full['x0']}
        done.append(reshape(objs, name, at={f: v for f, v in full.items() if f not in moves}, **moves))
    n0, n1 = RV.SUITE_NORTH_WALL_Z
    index, name = NORTH_HEADER
    done.append(reshape(objs, name, index=index, at={'y1': RV.SUITE_CEILING}, x1=RV.SUITE_NORTH_WALL_X1, z0=n0, z1=n1))
    rows = RV.suite_closet_walls()
    if len(rows) != len(SUITE_CLOSET_WALLS_V10):
        raise SystemExit('the closet\'s walls: bl/revision_spec.py suite_closet_walls() returns %d pieces, the scene '
                         'has %d places for them (SUITE_CLOSET_WALLS_V10): an index would shift'
                         % (len(rows), len(SUITE_CLOSET_WALLS_V10)))
    for gone, row in zip(SUITE_CLOSET_WALLS_V10, rows):
        stale = named(objs, gone, 'walls') if gone != row[0] else []
        if len(stale) == 1 and not named(objs, row[0], 'walls'):
            objs[stale[0]] = wall_box(row)             # a re-run on the tenth round's scene: same index, new piece
            new.append(stale[0])
        else:
            new.append(upsert(objs, wall_box(row), key='name'))
    left = [name for name in SUITE_CLOSET_WALLS_V10 if name not in [r[0] for r in rows] and named(objs, name, 'walls')]
    if left:
        raise SystemExit('the scene still has the closet\'s old east-wall pieces %s' % ', '.join(left))
    return done, new


def move_leaf(objs, name, leaf):
    """An existing door leaf of the scene (group 'door') takes the place of its successor `leaf` (a dict of
    bl/revision_spec.py with `center`, `size` and `rot`), in place: the plan draws every box of that group, so the
    old leaf may not stay where its door was. Returns the object's index."""
    found = named(objs, name, 'door')
    if len(found) != 1:
        raise SystemExit('expected one door leaf named %r in the scene, found %d' % (name, len(found)))
    o = objs[found[0]]
    o['p'], o['s'] = [r4(v) for v in leaf['center']], [r4(v) for v in leaf['size']]
    o['rot'] = round(leaf['rot'], 6) or 0
    return found[0]


def suite_leaves(objs):
    """Door leaves: the suite entry's old leaf is the hinged leaf of the ninth round (on the south jamb, open into
    the nook: what its concept name says again), the old bath door's leaf is the pocket leaf of the bath's only door,
    in the closet / bath wall; the closet's pocket leaf is appended. Returns (indices moved, index appended)."""
    moved = [move_leaf(objs, SUITE_ENTRY_OLD_LEAF, RV.suite_entry_leaf()),
             move_leaf(objs, BATH_DOOR_OLD_LEAF, RV.suite_bath_leaf())]
    return moved, upsert(objs, leaf_box(RV.suite_closet_leaf()), key='name')


def suite_additions(objs):
    """What the ninth round adds to the suite's walls, appended after the closet's pieces (which keep their
    indices): the closet / bath wall east of the bath door, up to the hall wall; the piece that carries the bath's
    east wall north to it; the header over the hall closet's door and the return south of it; and that door's leaf,
    shown closed. Returns the indices."""
    rows = RV.suite_bath_walls()[2:] + RV.suite_hall_walls()[3:]
    # tenth round: the bath's revision opens the piece that carries the bath's east wall north for the linen niche
    # (bl/revisions._bath_linen_niche): what stands is the stub south of the niche, and one block from the niche's
    # head to the ceiling over the whole niche. The hall closet's header, return and leaf are gone with its door.
    nx0, nx1, nz0, nz1 = RV.BATH_LINEN_NICHE
    rows = [(row[:5] + (nz1, row[6]) if row[0] == RV.SUITE_BATH_EAST_WALL_EXT else row) for row in rows]
    rows.append(('Primary bath linen niche head', nx0, nx1, RV.BATH_LINEN_NICHE_HEAD, RV.SUITE_CEILING, nz0, nz1))
    return [upsert(objs, wall_box(row), key='name') for row in rows]


def suite_west_wall(objs):
    """The suite's west wall round its three windows (SUITE_WIN_*, BATH_WIN_*), in place: the bedroom's two "2640
    CASE" windows W15 and W14 (solid wall, sill wall and header each) and the bath's window W13 (over the tub in the
    ninth round and from the twelfth to the sixteenth; over open floor since the seventeenth), whose sill wall and
    header are the two pieces the concept had north of and above its own bath window. The solid wall between W14 and
    W13 is two pieces that meet on the centre line of the bedroom's south wall. The wall below the sixth round's tall
    bath window has no counterpart (the build closed that window): it keeps the box that round gave it, which lies
    inside the solid wall now. Returns the indices."""
    (a0, a1), (b0, b1) = RV.SUITE_WIN_Z['W15'], RV.SUITE_WIN_Z['W14']
    sill, head = RV.SUITE_WIN_Y
    (t0, t1), (tsill, thead) = RV.BATH_WIN_Z, RV.BATH_WIN_Y
    o0, o1 = RV.BATH_WIN_OLD_Z
    mid = sum(RV.SUITE_NORTH_WALL_Z) / 2
    top = RV.SUITE_CEILING
    boxes = {'W15 north': dict(y0=0.0, y1=top, z1=a0), 'W15 sill': dict(y0=0.0, y1=sill, z0=a0, z1=a1),
             'W15 head': dict(y0=head, y1=top, z0=a0, z1=a1), 'between': dict(y0=0.0, y1=top, z0=a1, z1=b0),
             'W14 sill': dict(y0=0.0, y1=sill, z0=b0, z1=b1), 'W14 head': dict(y0=head, y1=top, z0=b0, z1=b1),
             'W14 south': dict(y0=0.0, y1=top, z0=b1, z1=mid), 'closet': dict(y0=0.0, y1=top, z0=mid, z1=t0),
             'W13 sill': dict(y0=0.0, y1=tsill, z0=t0, z1=t1), 'W13 head': dict(y0=thead, y1=top, z0=t0, z1=t1),
             'bath south': dict(y0=0.0, y1=top, z0=t1),
             'old W13 sill': dict(y0=0.0, y1=RV.TALL_SILL, z0=o0, z1=o1)}
    if set(boxes) != set(WEST_WALL):
        raise SystemExit('WEST_WALL and suite_west_wall() do not list the same pieces')
    face = {'x0': -RV.SUITE_BEDROOM_CLEAR[0], 'x1': RV.SUITE_BEDROOM_CLEAR[0]}      # the outer wall, about x = 0
    return [reshape(objs, WEST_WALL[key][1], index=WEST_WALL[key][0], at=face, **box) for key, box in boxes.items()]


def suite_panes(objs):
    """The panes of the suite's three west windows (group 'glass'), in place: each window has one pane now, the
    wall opening less WEST_GLASS_IN on every side, on the glass line of bl/revision_spec.py SUITE_WIN_GLASS_X. W14
    was two sashes, one above the other: its two panes are the lower and the upper half of the one pane. (The frame
    pieces of the concept's windows stay as they are, like those of every other window: nothing reads them.)
    Eighteenth round: W13's glass is two pieces in the built model, `W13 glass upper` (clear) and `W13 glass lower`
    (frosted), each 3.706 x 1.325, which meet on the middle grid bar (RV.BATH_WIN_GLASS). Decided: this function and
    the schedule's `panes` row keep the ONE glazed opening of the sash, 3.706 x 2.65, which is what the row gives;
    the scene's one box of W13 (3178) stays one box. Which lites are frosted is in the window's `type`.
    Returns {window id: (width, height) of its one pane}."""
    x0, x1 = RV.SUITE_WIN_GLASS_X
    span = dict(RV.SUITE_WIN_Z, W13=RV.BATH_WIN_Z)
    high = {'W15': RV.SUITE_WIN_Y, 'W14': RV.SUITE_WIN_Y, 'W13': RV.BATH_WIN_Y}
    out = {}
    for wid, parts in WEST_PANES.items():
        dz, dy = WEST_GLASS_IN[wid]
        z0, z1 = span[wid][0] + dz, span[wid][1] - dz
        y0, y1 = high[wid][0] + dy, high[wid][1] - dy
        for k, (index, name) in enumerate(parts):
            ya, yb = y0 + (y1 - y0) * k / len(parts), y0 + (y1 - y0) * (k + 1) / len(parts)
            reshape(objs, name, group='glass', index=index, x0=x0, x1=x1, y0=ya, y1=yb, z0=z0, z1=z1)
        out[wid] = (r4(z1 - z0), r4(y1 - y0))
    return out


def bath_floor(objs):
    """The primary bath's floor slab, in place: it runs north to the centre line of the closet / bath wall, as the
    room does (bl/revisions.primary_bath_fit_out). Returns its index."""
    index, name = BATH_FLOOR
    return reshape(objs, name, group='floor', index=index, at={'y0': 0.0}, z0=RV.SUITE_BATH_DOOR_C)


def bed3_bath_window(objs):
    """Bedroom 3 bathroom, shower window W11 (BED3_BATH_WIN_*): the wall below ends at the new sill, the wall above
    starts at the new head, and frame, mullions and pane are stretched onto the new opening as
    bl/revisions.bedroom3_bath_window does it (the rails keep their section; the pane runs into the jamb sections).
    Returns the pane's (width, height)."""
    z0, z1 = RV.BED3_BATH_WIN_Z
    (s, h), (so, ho) = RV.BED3_BATH_WIN_Y, RV.BED3_BATH_WIN_OLD_Y
    line = {'z0': z0, 'z1': z1}
    low, high = BED3_BATH_WIN_WALLS
    reshape(objs, low, at=dict(line, y0=0.0), y1=s)
    reshape(objs, high, at=line, y0=h)
    a, b = so + BED3_BATH_WIN_RAIL, ho - BED3_BATH_WIN_RAIL

    def up(y):          # the concept's height -> the new one: sill and head move, in between the frame stretches
        if y <= a:
            return y + s - so
        if y >= b:
            return y + h - ho
        return s + BED3_BATH_WIN_RAIL + (y - a) * (h - s - 2 * BED3_BATH_WIN_RAIL) / (b - a)
    pane = None
    for o in objs:
        if o.get('name') not in BED3_BATH_WIN_PARTS or o.get('shape') != 'box':
            continue
        _, _, y0, y1, _, _ = box_of(o)
        if y0 >= so - HOST_TOL and y1 <= ho + HOST_TOL:         # still the concept's 5'-0" .. 7'-0" window
            y0, y1 = up(y0), up(y1)
            o['p'][1], o['s'][1] = r4((y0 + y1) / 2), r4(y1 - y0)
        if o.get('group') == 'glass':
            g0, g1 = z0 + BED3_BATH_WIN_GLASS_IN, z1 - BED3_BATH_WIN_GLASS_IN
            o['p'][2], o['s'][2] = r4((g0 + g1) / 2), r4(g1 - g0)
            pane = (o['s'][2], o['s'][1])
    if pane is None:
        raise SystemExit('sixth round: the scene has no pane %r' % BED3_BATH_WIN_PARTS[2])
    return pane


# ------------------------------------------------------------------- sixth and ninth round (the suite): the schedule
def room_row(rid, name, clear, node, note):
    """A room of the schedule from its clear rectangle (x0, x1, z0, z1): width along x, depth along z."""
    x0, x1, z0, z1 = clear
    return {'id': rid, 'kind': 'room', 'basis': 'P', 'name': name, 'bounds_ft': [r4(x0), r4(x1), r4(z0), r4(z1)],
            'width_ft': r4(x1 - x0), 'depth_ft': r4(z1 - z0), 'area_sqft': round((x1 - x0) * (z1 - z0), 2),
            'note': note, 'node': node}


def move_room(row, clear, **faces):
    """A room of the schedule that keeps its rectangle except the faces named (x0, x1, z0, z1 of bounds_ft), in
    place: its width, depth and area follow, and the design target where the row has one. The faces that stay are
    checked against `clear`, the room's rectangle in bl/revision_spec.py."""
    b = dict(zip(('x0', 'x1', 'z0', 'z1'), row['bounds_ft']))
    want = dict(zip(('x0', 'x1', 'z0', 'z1'), clear))
    off = ['%s %.4f (spec %.4f)' % (f, b[f], want[f]) for f in b if f not in faces and abs(b[f] - want[f]) > HOST_TOL]
    off += ['%s %.4f is not the spec\'s %.4f' % (f, v, want[f]) for f, v in faces.items() if abs(v - want[f]) > 1e-9]
    if off:
        raise SystemExit('measurements.json: room %s is not where bl/revision_spec.py has it: %s'
                         % (row['id'], ', '.join(off)))
    b.update(faces)
    row['bounds_ft'] = [r4(b[f]) for f in ('x0', 'x1', 'z0', 'z1')]
    if 'x0' in faces or 'x1' in faces:
        row['width_ft'] = r4(b['x1'] - b['x0'])
    if 'z0' in faces or 'z1' in faces:
        row['depth_ft'] = r4(b['z1'] - b['z0'])
    row['area_sqft'] = round(row['width_ft'] * row['depth_ft'], 2)
    if 'target_ft' in row:
        row['target_ft'] = [row['width_ft'], row['depth_ft']]


def suite_rooms(rooms):
    """The rooms of the primary suite. The bedroom (M01) and the bath (M03) keep the rectangles the ninth round gave
    them (each by the one face that round moved); M05 is the walk-in closet and M14 the vestibule (the entry nook of
    the ninth round) at the tenth round's rectangles; M15, the ninth round's hall closet, is gone: its place is the
    bath's linen niche, which the bath's note names. Their notes, and the note of the Bedroom 3 bathroom (sixth
    round). Returns the rows that changed, by id."""
    by_id = {r['id']: r for r in rooms}
    old = by_id.get(SUITE_CLOSET_ROOM)
    if old is None or old['name'] not in SUITE_CLOSET_NAMES:
        raise SystemExit('measurements.json: room %s is %r, expected the primary suite\'s dressing area or walk-in '
                         'closet' % (SUITE_CLOSET_ROOM, old and old['name']))
    for tag, names in ((SUITE_VESTIBULE_ROOM, SUITE_NOOK_NAMES),):
        taken = by_id.get(tag)
        if taken is not None and taken['name'] not in names:
            raise SystemExit('measurements.json: room tag %s is taken by %r' % (tag, taken['name']))
    if by_id.get(HALL_CLOSET_ROOM) is not None:         # tenth round: the hall closet is gone (a re-run on old data)
        rooms[:] = [r for r in rooms if r['id'] != HALL_CLOSET_ROOM]
    for need in (PRIMARY_BEDROOM, PRIMARY_BATH, BEDROOM_3_BATH):
        if need not in by_id:
            raise SystemExit('measurements.json has no room %s' % need)
    bed, bath = by_id[PRIMARY_BEDROOM], by_id[PRIMARY_BATH]
    move_room(bed, RV.SUITE_BEDROOM_CLEAR, z1=RV.SUITE_BEDROOM_CLEAR[3])
    move_room(bath, RV.PRIMARY_BATH_CLEAR, z0=RV.PRIMARY_BATH_CLEAR[2])
    hx0, hx1, hz0, hz1 = RV.SUITE_ATTIC_HATCH
    hatch = ' × '.join(str(round(v * 12)) for v in sorted((hx1 - hx0, hz1 - hz0), reverse=True))
    bx0, bx1 = RV.SUITE_BED_OPENING_X
    tx0, tx1, tz0, tz1 = RV.BATH_TUB
    sx0, sx1, sz0, sz1 = RV.BATH_SHOWER
    vx0, vx1, vz0, vz1 = RV.BATH_VANITY             # seventeenth round: on the north wall, its length runs along x
    rx0, rx1, rz0, rz1 = RV.PRIMARY_BATH_CLEAR
    frame = RV.BATH_FIT_DOOR_FRAME[0]               # the west edge of the bath door's frame
    bowl = RV.BATH_WC_FRONT_Z                       # the front edge of the wall-hung bowl (z; eighteenth round)
    lx0, lx1, lz0, lz1 = RV.BATH_WC_LEDGE           # eighteenth round: the low ledge behind the bowl, ...
    kz0, kz1, ky = RV.BATH_TOWEL_RAIL[:3]           # ... and the towel rail under the window (its ends, its height)
    (ws, wh), (wz0, wz1) = RV.BED3_BATH_WIN_Y, RV.BED3_BATH_WIN_Z
    if RV.BATH_STONE_WALL != 'north' or abs(vx0 - rx0) > 0.01 or abs(vz0 - rz0) > 0.01 or not vx1 < frame \
            or RV.BATH_TOILET_WALL != 'south' or RV.BATH_TUB_AXIS != 'z' \
            or not rx0 < RV.BATH_TOILET_X < tx0 < tx1 < sx0 \
            or abs(sx1 - rx1) > 0.01 or abs(sz1 - rz1) > 0.01 or sx1 - sx0 >= sz1 - sz0 \
            or RV.BATH_SHOWER_NICHE_WALL != 'south' \
            or not (sx0 <= RV.SUITE_BATH_DOOR_X[0] and RV.SUITE_BATH_DOOR_X[1] <= sx1) \
            or not (vz1 < RV.BATH_WIN_Z[0] and RV.BATH_WIN_Z[1] < bowl and tx0 - rx0 > 2.5):
        raise SystemExit('seventeenth round: the note of room %s describes the vanity on the north wall from the west '
                         'wall to short of the door\'s frame, and the toilet, the tub and the walk-in shower in a row '
                         'along the south wall, each lengthwise, the toilet at the west end, the shower in the '
                         'south-east corner ahead of the door, with open floor under the west window; '
                         'bl/revision_spec.py has it differently' % PRIMARY_BATH)
    if abs(lx0 - rx0) > 0.01 or abs(lz1 - rz1) > 0.01 or not lx0 < RV.BATH_TOILET_X < lx1 <= tx0 \
            or not lz0 - 2.0 < bowl < lz0 or RV.BATH_WC_LEDGE_Y >= 3.0 \
            or tuple(RV.BATH_WIN_GLASS) != ('glass_clear', 'glass_frosted') or WINDOW_GRIDS_V7['W13'] != ((3, 2),) \
            or not (RV.BATH_WIN_Z[0] <= kz0 < kz1 <= RV.BATH_WIN_Z[1] and ky < RV.BATH_WIN_Y[0]):
        raise SystemExit('eighteenth round: the note of room %s describes a wall-hung bowl on a low ledge against the '
                         'south wall, from the west wall to short of the tub, the three lower lites of the west '
                         'window frosted and a towel rail on the wall under that window; bl/revision_spec.py has it '
                         'differently' % PRIMARY_BATH)
    if RV.SUITE_CLOSET_DOOR_WALL != 'north' or RV.SUITE_CLOSET_DOOR_AXIS != 'x':
        raise SystemExit('fourteenth round: the notes of rooms %s, %s and %s describe the closet\'s door in its north '
                         'wall, the bedroom\'s south wall; bl/revision_spec.py has it differently'
                         % (SUITE_CLOSET_ROOM, SUITE_VESTIBULE_ROOM, PRIMARY_BEDROOM))
    pocket = f'{ft(RV.SUITE_CLOSET_DOOR_W)} × {ft(RV.SUITE_CLOSET_DOOR_HEAD)}'
    bath_door = f'{ft(RV.SUITE_BATH_DOOR_W)} × {ft(RV.SUITE_BATH_DOOR_HEAD)}'
    nx0, nx1, nz0, nz1 = RV.BATH_LINEN_NICHE
    sky = RV.PRIMARY_BATH_SKY
    closet = room_row(
        SUITE_CLOSET_ROOM, 'Walk-in closet', RV.SUITE_CLOSET_CLEAR, SUITE_CLOSET_NODE,
        'Clear interior size; excludes walls. Entered from the primary bedroom through the sliding pocket door '
        f'{SUITE_CLOSET_DOOR} ({pocket}) in its north wall, the bedroom\'s south wall, its only door: the door faces '
        'the bedroom and the garden beyond it, and the closet is no longer the way to the primary bathroom. Hanging '
        'rods and shelves on the west and south walls (two tiers of rods on the west wall) and a drawer and shelf '
        'tower with a bay of open shelves on the east wall; no window; flush ceiling light.')
    nook = room_row(
        SUITE_VESTIBULE_ROOM, SUITE_NOOK_NAMES[-1], RV.SUITE_VESTIBULE_CLEAR, SUITE_VESTIBULE_NODE,
        'Clear interior size; excludes walls. The entry of the primary suite: entered from the hall through the hinged '
        f'door {SUITE_ENTRY} in its east wall, which swings out into the hall; open to the bedroom over its full width '
        f'({BED_OPENING}, {ft(bx1 - bx0)}, up to the ceiling, no door); the primary bathroom\'s hinged door '
        f'{BATH_DOOR} is in its south wall, shown open along the closet wall. Its west wall, the walk-in closet\'s '
        'east wall, is plain: the closet is entered from the bedroom. Attic access hatch '
        f'({hatch} in) in the ceiling.')
    upsert(rooms, closet)
    upsert(rooms, nook)
    bed['note'] = (
        'Clear interior size; excludes walls. King bed with a low headboard on the west wall, between the two west '
        'windows (W15 and W14, one casement sash each), with a nightstand on each side; the rear sliding door W01 '
        f'opens to the garden. Open to the vestibule at the south-east corner ({BED_OPENING}, {ft(bx1 - bx0)} wide, '
        f'up to the ceiling, no door). The walk-in closet\'s sliding pocket door {SUITE_CLOSET_DOOR} is in the south '
        'wall, west of that opening, facing the bed.')
    skylight = (f', and the skylight {BATH_SKYLIGHT} ({ft(sky[1] - sky[0])} × {ft(sky[3] - sky[2])}) is in the ceiling '
                'beside it. ' if sky else '. No skylight. ')
    bath['note'] = (
        'Clear interior size; excludes walls and the open linen niche at the north end of the east wall, where the hall '
        f'closet was ({ft(nz1 - nz0)} wide, {ft(nx1 - nx0)} deep, head {ft(RV.BATH_LINEN_NICHE_HEAD)}, with shelves). '
        f'The only door is the hinged door {BATH_DOOR} ({bath_door}) from the vestibule, at the east end of the '
        'north wall. The fixtures stand as the owner laid them out (seventeenth round). The '
        f'{ft(vx1 - vx0)} double vanity runs west to east along the north wall, the wall shared with the walk-in '
        'closet: on the right as one walks in, from the west wall, the wall with the window, to '
        f'{in8(frame - vx1)} in short of the door\'s frame. The toilet, the tub and the shower stand in a row along '
        'the south wall, the wall shared with Bedroom 4, each lengthwise north to south: the toilet at the west end, '
        'by the window wall, a wall-hung bowl on a low white ledge that holds its cistern (eighteenth round), facing '
        'north; the freestanding tub '
        f'({ft(nominal(tx1 - tx0))} × {ft(nominal(tz1 - tz0))}) in the middle; the '
        f'{ft(nominal(sx1 - sx0))} × {ft(nominal(sz1 - sz0))} walk-in shower in the south-east corner, straight '
        'ahead of the door, with no door: its north end is open toward the room\'s door, and one fixed panel of '
        'frameless glass stands on its west side, toward the tub. The window W13 is in the west wall, over the open '
        'floor between the vanity and the toilet, its three lower lites frosted and a towel rail on the wall under it '
        '(eighteenth round)' + skylight + PRIMARY_BATH_WALLS)       # the walls: seventh round
    by_id[BEDROOM_3_BATH]['note'] = (
        f'Clear interior size; excludes walls. The shower window W11 on the west wall is {ft(wz1 - wz0)} wide and runs '
        f'from a {ft(ws)} sill to a {ft(wh)} head ({ft(wh - ws)} tall), in obscured glass with a white frame and '
        'white grid bars.')
    return {r['id']: r for r in (closet, nook, bed, bath, by_id[BEDROOM_3_BATH])}


def suite_doors(doors):
    """The doors of the primary suite as the tenth round has them: D09 (suite entry, hinged, swinging out into the
    hall), D10 (bedroom / vestibule, open to the ceiling), D18 (the closet's pocket door, its only door: since the
    fourteenth round in the closet's north wall, the bedroom's south wall, between the bedroom and the closet),
    D08 (the bath's only door: a hinged door from the vestibule); the ninth round's hall closet door D19 is gone.
    Returns D18."""
    by_id = {d['id']: d for d in doors}
    for need in (BATH_DOOR, SUITE_ENTRY, BED_OPENING):
        if need not in by_id:
            raise SystemExit('measurements.json has no door %s' % need)
    names = {SUITE_CLOSET_DOOR: 'Walk-in closet pocket door'}
    for tag, name in names.items():
        taken = by_id.get(tag)
        if taken is not None and taken['name'] != name:
            raise SystemExit('measurements.json: door tag %s is taken by %r' % (tag, taken['name']))
    if by_id.get(HALL_CLOSET_DOOR) is not None:         # tenth round: the hall closet's door is gone
        doors[:] = [d for d in doors if d['id'] != HALL_CLOSET_DOOR]

    def span(d, c, a, b, head, kind):
        d.update(c=r4(c), start=r4(a), end=r4(b), width=r4(b - a), height=head, sill=0, head=head, type=kind)

    def slides(way):
        return f'the leaf slides {way} into the wall; shown open'
    d0, d1 = RV.SUITE_BATH_DOOR_X
    span(by_id[BATH_DOOR], RV.SUITE_BATH_DOOR_C, d0, d1, RV.SUITE_BATH_DOOR_HEAD,
         f'Hinged door between the vestibule and the bathroom, the bathroom\'s only door, on the '
         f'{RV.SUITE_BATH_DOOR_HINGE} jamb, opening {RV.SUITE_BATH_DOOR_SWING} into the vestibule; shown open '
         f'{RV.SUITE_BATH_DOOR_OPEN_DEG:g} degrees, along the closet wall')
    e0, e1 = RV.SUITE_ENTRY_Z
    span(by_id[SUITE_ENTRY], RV.SUITE_ENTRY_C, e0, e1, RV.SUITE_ENTRY_HEAD,
         f'Hinged door on the {RV.SUITE_ENTRY_HINGE} jamb, opening {RV.SUITE_ENTRY_SWING} into the hall; shown '
         f'open {RV.SUITE_ENTRY_OPEN_DEG:g} degrees, folded back against the hall wall')
    b0, b1 = RV.SUITE_BED_OPENING_X
    span(by_id[BED_OPENING], RV.SUITE_NORTH_WALL_Z[0], b0, b1, RV.SUITE_BED_OPENING_HEAD,
         'Open connection between the bedroom and the vestibule, the vestibule\'s full width and open to the ceiling; '
         'no door and no header')
    # fourteenth round: the opening ALONG its wall is SUITE_CLOSET_DOOR_SPAN (SUITE_CLOSET_DOOR_Z is the wall's two
    # faces now), and the wall is the closet's north wall, the bedroom's south wall
    c0, c1 = RV.SUITE_CLOSET_DOOR_SPAN
    n0, n1 = RV.SUITE_NORTH_WALL_Z
    if RV.SUITE_CLOSET_DOOR_WALL != 'north' or RV.SUITE_CLOSET_DOOR_AXIS != 'x' \
            or not n0 < RV.SUITE_CLOSET_DOOR_C < n1 or abs((c1 - c0) - RV.SUITE_CLOSET_DOOR_W) > 1e-6:
        raise SystemExit('fourteenth round: door %s is written as the pocket door in the closet\'s north wall, the '
                         'bedroom\'s south wall (SUITE_CLOSET_DOOR_WALL / _AXIS / _C / _SPAN); bl/revision_spec.py '
                         'has it differently' % SUITE_CLOSET_DOOR)
    pocket = {'id': SUITE_CLOSET_DOOR, 'name': names[SUITE_CLOSET_DOOR], 'axis': RV.SUITE_CLOSET_DOOR_AXIS}
    span(pocket, RV.SUITE_CLOSET_DOOR_C, c0, c1, RV.SUITE_CLOSET_DOOR_HEAD,
         'Sliding pocket door between the primary bedroom and the walk-in closet, the closet\'s only door, in the '
         'bedroom\'s south wall (the closet\'s north wall), facing the bedroom and the garden; '
         + slides(RV.SUITE_CLOSET_DOOR_POCKET))
    pocket.update(node=SUITE_CLOSET_NODE, kind='door', basis='P')
    upsert(doors, pocket)
    if by_id[BATH_DOOR]['axis'] != RV.SUITE_BATH_DOOR_AXIS or by_id[SUITE_ENTRY]['axis'] != RV.SUITE_ENTRY_AXIS \
            or by_id[BED_OPENING]['axis'] != 'x':
        raise SystemExit('measurements.json: doors %s / %s / %s do not run along the walls bl/revision_spec.py puts '
                         'them in' % (BATH_DOOR, SUITE_ENTRY, BED_OPENING))
    return pocket


def suite_windows(win, panes):
    """The three west windows of the suite as the ninth round has them: W15 and W14, the bedroom's "2640 CASE"
    (SUITE_WIN_*), and W13, the bath's window over the tub (BATH_WIN_*), each with its one pane as built (`panes`:
    {window id: (width, height)}, from suite_panes()). Since the eighteenth round W13's glass is built as two pieces
    in the one sash, the upper clear and the lower frosted; its `panes` row stays the sash's ONE glazed opening,
    3.706 x 2.65 (the two pieces are 3.706 x 1.325 each and meet on the middle grid bar): see suite_panes()."""
    for wid in ('W15', 'W14', 'W13'):
        if wid not in win:
            raise SystemExit('measurements.json has no window %s' % wid)
        (z0, z1), (sill, head) = (RV.BATH_WIN_Z, RV.BATH_WIN_Y) if wid == 'W13' \
            else (RV.SUITE_WIN_Z[wid], RV.SUITE_WIN_Y)
        w = win[wid]
        w.update(start=z0, end=z1, width=round(z1 - z0, 4), sill=sill, head=head, height=round(head - sill, 4),
                 panes=[{'width': panes[wid][0], 'height': panes[wid][1]}])


def suite_regions(cls):
    """Room regions of scene_classification.json (meta.rooms; place_sweeps.py and tools/web/build_site_data.py read
    them): the primary bedroom's reaches its new south face and the primary bath's begins at the closet / bath
    wall. The dressing zone between them was one region (closet and vestibule, the seed S0): it is the walk-in
    closet now (`primary_dressing`, the id the closet has in the tour, seed C0), and the entry nook beside it is
    the new region NOOK_REGION (seed S0), so that a sweep placed in one of the two rooms can be told from one in
    the other. The faces that did not move keep the relaid plan's numbers. Returns {region: bounds}."""
    rooms = cls['meta']['rooms']
    for key in ('primary', 'primary_dressing', 'ensuite'):
        if len((rooms.get(key) or {}).get('bounds_ft_x0x1z0z1') or []) != 4:
            raise SystemExit('scene_classification.json has no region %r with bounds' % key)
    rooms['primary']['bounds_ft_x0x1z0z1'][3] = r4(RV.SUITE_BEDROOM_CLEAR[3])
    rooms['ensuite']['bounds_ft_x0x1z0z1'][2] = r4(RV.PRIMARY_BATH_CLEAR[2])
    zone = rooms['primary_dressing']
    east = zone['bounds_ft_x0x1z0z1'][1]                # the hall wall's face, as the relaid plan has it
    if NOOK_REGION in rooms:                            # a re-run: the zone is the closet already
        east = rooms[NOOK_REGION]['bounds_ft_x0x1z0z1'][1]
    cx0, cx1, cz0, cz1 = RV.SUITE_CLOSET_CLEAR
    nx0, nx1, nz0, nz1 = RV.SUITE_NOOK_CLEAR
    if abs(east - nx1) > HOST_TOL or abs(zone['bounds_ft_x0x1z0z1'][0] - cx0) > HOST_TOL:
        raise SystemExit('scene_classification.json: region primary_dressing is not where bl/revision_spec.py has '
                         'the walk-in closet and the entry nook')
    zone['bounds_ft_x0x1z0z1'][1:] = [r4(cx1), r4(cz0), r4(cz1)]
    zone['nodes'] = [SUITE_CLOSET_NODE]
    nook = {'nodes': [SUITE_VESTIBULE_NODE], 'bounds_ft_x0x1z0z1': [r4(nx0), east, r4(nz0), r4(nz1)],
            'source': 'audit %s' % SUITE_VESTIBULE_ROOM}
    if NOOK_REGION in rooms:
        rooms[NOOK_REGION] = nook
    else:                                   # right after the closet's region; the other keys keep their order
        after = {'primary_dressing': ((NOOK_REGION, nook),)}
        cls['meta']['rooms'] = rooms = {k: v for key, val in rooms.items()
                                        for k, v in ((key, val),) + after.get(key, ())}
    return {k: list(rooms[k]['bounds_ft_x0x1z0z1']) for k in ('primary', 'primary_dressing', NOOK_REGION, 'ensuite')}


def nominal(v):
    """Feet to the nearest inch (a nominal size: the shower's rectangle is measured to its glass lines)."""
    return round(v * 12) / 12


def changes_6(rows):
    """The sixth round (2026-11-20) in the owner's terms. Its suite is replaced by the ninth round and again by the
    tenth, so its numbers are the ones it built (SIXTH), no longer the spec's, and the entries those rounds overtake
    say so (the ninth round's numbers: NINTH; the tenth's: the schedule's rows); the Bedroom 3 bathroom's window
    still follows the spec. `rows`: the suite's rooms as they are now, by id."""
    (ws, wh), (wso, who), (wz0, wz1) = RV.BED3_BATH_WIN_Y, RV.BED3_BATH_WIN_OLD_Y, RV.BED3_BATH_WIN_Z
    cw, cd = SIXTH['closet']
    vw, vd = SIXTH['vestibule']
    dw, dh, pocket = SIXTH['closet door']
    sx, sz = SIXTH['shower']
    kx, kz = SIXTH['skylight']
    now_closet, now_nook = rows[SUITE_CLOSET_ROOM], rows[SUITE_VESTIBULE_ROOM]
    return [
        'Front bedroom suite bathroom (tour: Bedroom 3 bathroom): the window in the shower is vertically larger, '
        f'from a {fi(ws)} sill to a {fi(wh)} head ({fi(wh - ws)} tall; it was {fi(who - wso)} tall above a {fi(wso)} '
        f'sill). Its {fi(wz1 - wz0)} width and the obscured glass stay (the frame, black in this round, is white with '
        'grid bars since the seventh)',
        'Primary walk-in closet: a small room with a door, as on the last page of sizes.pdf (sheet SKA002). '
        f'{fi(cw)} x {fi(cd)} clear behind a new wall, entered from the suite\'s '
        f'vestibule through a sliding pocket door ({fi(dw)} x {fi(dh)}, the '
        f'leaf slides {pocket} into the wall, shown open), with hanging rods and shelves on three '
        'sides. The open dressing area with its wardrobes is gone. Superseded by the ninth round (a closet of '
        f'{fi(NINTH["closet"][0])} x {fi(NINTH["closet"][1])} that led on to the bathroom) and by the tenth, where it '
        f'is {fi(now_closet["width_ft"])} x {fi(now_closet["depth_ft"])} with one door',
        f'Primary suite as on the sheet: a vestibule between the closet and the hall, {fi(vw)} x '
        f'{fi(vd)} clear, open to the bedroom over its full width (no door), with the attic access hatch '
        f'in its ceiling. The suite entry from the hall is a {fi(SIXTH["entry"])} opening with a sliding panel on '
        'the hall side, shown open'
        f'; it stands {fi(SIXTH["entry south of the sheet"])} south of its place on the sheet, where this model '
        'has Bedroom 2\'s entry alcove on the hall side. Superseded by the ninth round (an entry nook '
        f'{fi(NINTH["nook"])} wide behind a hinged suite door) and by the tenth, where the vestibule is '
        f'{fi(now_nook["width_ft"])} wide again and the hinged suite door swings out into the hall',
        'Primary bedroom as on the sheet: king bed on the west wall, centred between the two west windows, with a '
        'nightstand on each side; both west windows are kept (the sheet draws only the north one), and so is the rear '
        'sliding door',
        f'Primary bathroom laid out as on the sheet: a {fi(sx)} x {fi(sz)} curbless '
        f'shower in the north-west corner, the toilet in the south-west corner, a {fi(SIXTH["vanity"])} double vanity '
        'along the south wall, the door at the east end of the north wall. The west window is at the sheet\'s '
        f'position, {fi(SIXTH["window"])} wide from the {fi(RV.TALL_SILL)} sill to the ceiling, its mullion on the '
        f'shower\'s glass line, and the {fi(kx)} x {fi(kz)} skylight moved with the shower. Superseded by the ninth '
        'round, which lays the bathroom out as the architect\'s Option B draws it, and by the tenth (the owner\'s '
        'hand-marked plan)',
        'Primary bathroom in the style of the owner\'s image "primary bathroom wall style" (styles/): natural stacked '
        'stone on the vanity wall, behind the floating oak vanity with its two wooden troughs and the oak-framed '
        'mirrors, under a dark timber beam with enamel lamps; a quiet grey stone floor; brushed nickel fittings. The '
        'green shower tile and the blue patterned floor are gone. The grey-green board wainscot with cream plaster '
        'above it on the other walls and the cream shower tile of this round are superseded by the seventh round '
        '(white walls, white tile), and the floating oak vanity by the fifteenth (a floor-standing painted cabinet '
        'under a marble top)',
    ]


# ------------------------------------------------------------------------------------------------- seventh round
def in8(feet):
    """Inches to the nearest eighth, as the change lists write them: 7/8, 14, 16 1/2."""
    n = round(feet * 96)
    whole, frac = n // 8, ['', '1/8', '1/4', '3/8', '1/2', '5/8', '3/4', '7/8'][n % 8]
    return ' '.join(s for s in (str(whole) if whole or not frac else '', frac) if s)


def in4(feet):
    """Inches to the nearest quarter, as the eighteenth round's entries write them (its as-built numbers are given
    to the quarter inch): 3/4, 7, 5 1/2, 12 3/4."""
    n = round(feet * 48)
    whole, frac = n // 4, ['', '1/4', '1/2', '3/4'][n % 4]
    return ' '.join(s for s in (str(whole) if whole or not frac else '', frac) if s)


def lites(cell):
    """One sash's grid in words: '3 lites wide × 5 high'."""
    c, r = cell
    return f'{c} {"lite" if c == 1 else "lites"} wide × {r} high'


def grid_words(wid, unit='sash'):
    """The grid of a window or glazed door in words, from WINDOW_GRIDS_V7: one sash, equal sashes, the bay (a centre
    sash between two equal side sashes) or equal sashes under undivided transom lites."""
    g = WINDOW_GRIDS_V7[wid]
    if len(set(g)) == 1:
        return lites(g[0]) + (f' in each {unit}' if len(g) > 1 else '')
    if len(g) == 3 and g[0] == g[2]:
        return f'{lites(g[1])} in the centre {unit} and {lites(g[0])} in each side {unit}'
    half = len(g) // 2
    if len(g) % 2 == 0 and len(set(g[:half])) == 1 and set(g[half:]) == {(1, 1)}:
        return f'{lites(g[0])} in each {unit} below the transom, one lite in each above it'
    raise SystemExit('seventh round: WINDOW_GRIDS_V7[%r] = %r has no wording in grid_words()' % (wid, g))


def window_types(meas):
    """The `type` text of every window and of the glazed garden door: what it is, then the white frame and the grid
    (the owner: "Set all windows to white color, and it should have grid line for these windows"). The sizes are the
    schedule's numbers and stay as they are; the skylights keep their texts. A text ends without a full stop (the
    page adds one). Stops when the schedule has a window without a text here, or the other way round. Returns the
    ids written."""
    def fin(wid, unit='sash'):
        return f'{WINDOW_FINISH}, {grid_words(wid, unit)}'
    two = 'Clear glazing, two sashes; '
    one = 'Clear glazing, one casement sash; '
    if tuple(RV.BATH_WIN_GLASS) != ('glass_clear', 'glass_frosted') or len(WINDOW_GRIDS_V7['W13']) != 1 \
            or WINDOW_GRIDS_V7['W13'][0][1] != 2 or WINDOW_GRIDS_V7['W13'][0][0] not in (2, 3, 4):
        raise SystemExit('eighteenth round: the text of W13 describes one sash with two rows of lites, the upper row '
                         'clear and the lower row frosted; bl/revision_spec.py BATH_WIN_GLASS or WINDOW_GRIDS_V7 has it '
                         'differently')
    w13_row = {2: 'two', 3: 'three', 4: 'four'}[WINDOW_GRIDS_V7['W13'][0][0]]      # the lites in each of its two rows
    text = {
        'W01': f'Two-panel sliding glass door to the garden (one fixed, one sliding); {fin("W01", "panel")}; landing '
               'outside',
        'W02': f'Tall glazing, two sashes, from a {fi(RV.TALL_SILL)} sill to the ceiling; {fin("W02")}',
        'W03': f'Fixed glazing; {fin("W03")}',
        'W04': f'Fixed glazing; {fin("W04")}',
        'W05': two + fin('W05'), 'W06': two + fin('W06'), 'W07': two + fin('W07'),
        # the concept's text was a segmental arch; bl/shell.py has built a flat-headed three-sash window since the
        # first restyle (black steel with a grid in the third round), and its sizes are the schedule's
        'W08': 'Three-sash window with a flat head, over the sink; white frame, casing and stool, white grid bars, '
               f'{grid_words("W08")}',
        'W09': f'Three-sided canted bay glazed to the floor; 8 ft wall opening; 2 ft projection; {fin("W09")}',
        'W10': two + fin('W10'),
        'W11': f'Obscured privacy glazing, two sashes; {fin("W11")}',
        'W12': two + fin('W12'),
        # ninth round: the bath's window and the bedroom's two casements, as the architect's Option B draws them (one
        # sash each); the bath's stood over the tub then. Tenth round: it stands further south, over open floor.
        # Eighteenth round: its lower row of lites is frosted glass, its upper row clear (RV.BATH_WIN_GLASS; the two
        # pieces of glass meet on the middle grid bar); still one fixed sash in the same frame
        'W13': f'Fixed glazing, one sash, from a {fi(RV.BATH_WIN_Y[0])} sill to a {fi(RV.BATH_WIN_Y[1])} head, the '
               f'{w13_row} upper lites clear, the {w13_row} lower lites frosted; {fin("W13")}',
        'W14': one + fin('W14'),
        'W15': one + fin('W15'),
        'W17': f'High window above the front door, 3 ft × 2 ft 3 in; {fin("W17")}; height coordinated with the '
               'lowered entry roof. Proposed; reference front.PNG',
        GARDEN_DOOR: f'Glazed hinged door; {fin(GARDEN_DOOR)}',
    }
    rows = {w['id']: w for w in meas['windows'] if w.get('kind') != 'skylight'}
    rows.update({d['id']: d for d in meas['doors'] if d['id'] == GARDEN_DOOR})
    if set(rows) != set(text) or set(text) != set(WINDOW_GRIDS_V7):
        odd = sorted((set(rows) ^ set(text)) | (set(text) ^ set(WINDOW_GRIDS_V7)))
        raise SystemExit('seventh round: every window and the garden door %s get a white frame and a grid, but the '
                         'schedule, window_types() and WINDOW_GRIDS_V7 do not list the same ones: %s'
                         % (GARDEN_DOOR, ', '.join(odd)))
    for wid, words in text.items():
        rows[wid]['type'] = words
    return sorted(text)


def fireplace_objects(objs):
    """The concept's fireplace in scene.objects (the owner had the fireplace sealed). Its objects stay where they
    are: an index may not shift (extract_scene.py checks it), and they are furniture and decor like the rest of
    the concept's furnishing, which neither the plan drawing nor the page's data reads. Stops when one of them is
    in a group that is drawn or measured: there it would show. Returns their indices."""
    found = [i for i, o in enumerate(objs) if re.search(FIREPLACE, o.get('name', ''), re.I)]
    drawn = [i for i in found if objs[i].get('group') in DRAWN_GROUPS]
    if drawn:
        o = objs[drawn[0]]
        raise SystemExit('seventh round: fireplace object %d %r is in group %r, which the plan drawing or the site '
                         'data reads; the fireplace is gone' % (drawn[0], o.get('name'), o.get('group')))
    return found


def changes_7():
    """The seventh round (2026-11-21) in the owner's terms: the five items, and the exterior the owner set aside."""
    lw, lh = RV.WINDOW_LITE
    return [
        'Refrigerator next to the microwave: the refrigerator stood behind cabinet panels and read as a pantry. It is '
        'now a visible stainless-steel French-door refrigerator with a bottom freezer drawer, in the same bay at the '
        'hall end of the kitchen\'s tall wall, under a two-door cabinet. The unit directly beside it, above the wall '
        'oven, is a built-in microwave (it was a second wall oven). Nothing else in the kitchen changes',
        'All windows white, with grid lines: every window frame, sash, mullion and transom bar is white, inside and '
        f'outside, and every window and glazed door has white grid bars ({in8(RV.WINDOW_BAR_W)} in wide, on both '
        f'faces of the glass) with lites as near {in8(lw)} x {in8(lh)} in as each sash allows, the bars in line '
        'across sashes and transoms. That includes the primary bedroom\'s sliding door, the living room\'s rear '
        'glazing and garden door, the bay, the tall windows of Bedroom 2 and the primary bathroom, the obscured '
        'bathroom window, the window above the front door and the kitchen window, which was a black steel grid '
        f'window and keeps its {" x ".join(str(v) for v in WINDOW_GRIDS_V7["W08"][0])} lites per sash, now white. The '
        'skylights, the shower glass, the garage door and the front door are as they were, shades and curtains stay '
        'in front of the grids, and no window opening changes its place or size',
        'Primary bathroom walls coherent and white: the grey-green board wainscot, its cap rail and the cream plaster '
        'are removed. Every wall except the vanity wall is plain white from the floor to the ceiling, above a white '
        'tile base; the ceiling is white and the shower tile is matte white (it was cream). The stacked stone on the '
        'vanity wall stays as the one feature wall, with the timber beams, the oak vanity and mirrors, the lamps, '
        'the shelf, the grey stone floor, the fittings and the layout (the oak vanity until the fifteenth round, '
        'which replaced the vanity unit)',
        'Fireplace sealed, sofa on that side, television opposite: the living room\'s fireplace is removed with its '
        'stone surround, firebox and hearth ledge, and the east wall is a plain white wall with its baseboard; the '
        'east windows are untouched. The sofa stands against that wall, facing west, with a side table and a lamp at '
        'each end, a round rug and a round coffee table in front of it and an armchair to the north-west, as the '
        'architect\'s sheet draws it. A 75 in television hangs on the opposite wall, the west wall shared with '
        'Bedroom 2, centred on the sofa, over a low oak media console. The way from the dining area to the rear '
        'glass and the garden door stays open',
        'Daylight corrected for the yard, which faces north: the sun was already in the south-east (late morning), '
        'but the sky was turned half a circle, with its bright side over the garden. The sky\'s glow now stands at '
        'the sun, over the street side, and its deep-blue side over the garden. The rear of the house, the deck by '
        'the house and the near lawn are in the house\'s shade; no direct sun comes in through the north-facing '
        'glass (the primary bedroom\'s sliding door, Bedroom 2\'s rear window, the living room\'s rear glazing), and '
        'sun patches fall only through the east windows, the front bay, the window above the front door and the '
        'skylights',
        'Exterior: the redesign of the exterior that the owner raised with this round was set aside by the owner. '
        'Roof, massing, entry and facade are as they were; only the white window frames and grid bars show outside',
    ]


# --------------------------------------------------------------------------------------------------- ninth round
def changes_9(rows, doors, win):
    """The ninth round (2026-11-29) in the owner's terms: the primary suite as the architect's Option B drew it. The
    tenth round planned the suite again, so the entries about the entry, the closet, the bathroom, its window and the
    hall closet are that round's own words and numbers (literals: bl/revision_spec.py's SUITE_* / BATH_* constants
    hold the tenth round's now), and each says what the tenth round made of it, from the schedule as it is now. The
    bedroom is as the ninth round left it and its entry is still written from the schedule. `rows`: the suite's
    rooms by id; `doors`, `win`: the schedule's doors and windows by id."""
    bed, closet, nook = rows[PRIMARY_BEDROOM], rows[SUITE_CLOSET_ROOM], rows[SUITE_VESTIBULE_ROOM]
    w15, w14 = win['W15'], win['W14']
    if (w15['width'], w15['sill'], w15['head']) != (w14['width'], w14['sill'], w14['head']):
        raise SystemExit('ninth round: the two bedroom windows are no longer alike; changes_9() describes them together')
    bed_was = RV.SUITE_NORTH_WALL_OLD_Z[0] - RV.SUITE_BEDROOM_CLEAR[2]           # 12'-3" deep
    (o15a, o15b), (o14a, o14b) = RV.SUITE_WIN_OLD_Z['W15'], RV.SUITE_WIN_OLD_Z['W14']
    south = fi(RV.BATH_WIN_Z[0] - RV.BATH_WIN_V8_Z[0])
    return [
        f'Primary suite as the architect\'s Option B draws it ({OPTION_B}): the primary bedroom, its entry, the '
        'walk-in closet and the primary bathroom follow that sheet, and a small closet is added off the hall. Every '
        'other room and the exterior are as they were, and the suite keeps its furniture, fittings and finishes, '
        'arranged for the new plan. Superseded in part by the tenth round: the bedroom is as this round left it; the '
        'entry, the walk-in closet and the bathroom are planned again on the owner\'s hand-marked plan, and the hall '
        'closet is gone',
        f'Primary bedroom: {fi(bed["depth_ft"])} deep (it was {fi(bed_was)}) and '
        f'{fi(bed["width_ft"])} wide as before; the bed, the nightstands and the rear sliding door stay where they '
        f'are. The two west windows are the sheet\'s "2640 CASE": one casement sash each, {fi(w15["width"])} wide '
        f'from a {fi(w15["sill"])} sill to a {fi(w15["head"])} head, in white frames with white grid bars (they were '
        f'{fi(o15b - o15a)} and {fi(o14b - o14a)} wide above {fi(RV.SUITE_WIN_OLD_Y[0])} sills)',
        'Entry nook, where the vestibule was: 3\'-2" x 5\'-4 3/8" clear, open to the bedroom over its full width and up '
        'to the ceiling (no door, no header), with the attic access hatch in its ceiling. The suite door from the hall '
        'is a hinged door in a 2\'-8" opening, hinged on the south jamb and opening into the nook, shown open; the '
        'sliding panel on the hall side is gone. Superseded by the tenth round: the nook is the vestibule again, '
        f'{fi(nook["width_ft"])} wide, and the suite door swings out into the hall',
        'Walk-in closet: 7\'-6" x 5\'-0" clear (it was 6\'-1" x 8\'-0"), with hanging rods and shelves on the north and '
        'west walls and the drawer and shelf tower in the corner between them. It is entered from the entry nook '
        'through a sliding pocket door (2\'-6" x 6\'-8", the leaf slides north into the wall) and it is the only way '
        'into the bathroom: a second pocket door of the same size in its south wall (the leaf slides west) leads '
        'there. Both are shown open. Superseded by the tenth round: the closet is '
        f'{fi(closet["width_ft"])} x {fi(closet["depth_ft"])} with one door, and no longer leads to the bathroom',
        'Primary bathroom: 9\'-6" x 9\'-5" clear (it was 9\'-6" x 7\'-2"), entered only from the walk-in closet. A '
        'freestanding tub (2\'-7" x 4\'-10") stands in the north-west corner under the window; the shower, '
        '3\'-0" x 4\'-0", is in the south-west corner behind frameless glass; the 6\'-5" double vanity is on the east '
        'wall, and the stacked stone, the timber beam, the mirrors and the lamps have moved to that wall with it; the '
        'toilet is in the south-east corner. The other walls stay white and the floor grey stone. Superseded by the '
        'tenth round, which lays the room out as the owner\'s hand-marked plan draws it; its size stays',
        'Primary bathroom window and skylight: the window is over the tub, 4\'-0" wide and 3\'-0" high above a 4\'-0" '
        'sill, one fixed sash in a white frame with white grid bars; the tall window further south is closed. Option B '
        'draws no skylight in this room, so the skylight of the second round is removed. Superseded by the tenth '
        f'round: the window stands {south} further south, clear of the vanity, and the room has a skylight again',
        'Hall closet, new: 1\'-2 5/8" x 1\'-10 5/8" clear, off the hall between the primary bathroom and the hall wall, '
        'with shelves behind a 1\'-8" hinged door, shown closed. Superseded by the tenth round: its place is an open '
        'linen niche of the primary bathroom, and its door in the hall is closed up',
    ]


# ---------------------------------------------------------------------------------------------------- tenth round
def changes_10(rows, doors, win):
    """The tenth round (2026-11-30) in the owner's terms: the owner's hand-marked plan sizes/newOptionB.jpg, with the
    numbers of the schedule as it is now (`rows`: the suite's rooms by id; `doors`, `win`: the schedule's doors and
    windows by id) and of bl/revision_spec.py. What the suite was before the round is the ninth round's (NINTH).
    The bath's shower and tub are quoted where this round built them (BATH_SHOWER_V9, BATH_TUB_V9): the eleventh
    round moved them, and the entry about them says so. The vanity and its stone wall likewise (BATH_VANITY_V10,
    BATH_STONE_WALL_V10): the twelfth round moved them, and the seventeenth brought them back to this round's wall;
    the entry says both. The closet's door and tower too (TENTH): the fourteenth round moved the door to the
    closet's north wall, and the entries about the closet and the vestibule say so."""
    closet, nook, bath = rows[SUITE_CLOSET_ROOM], rows[SUITE_VESTIBULE_ROOM], rows[PRIMARY_BATH]
    door_place, door_slides = TENTH['closet door']
    entry, pocket, bath_door = doors[SUITE_ENTRY], doors[SUITE_CLOSET_DOOR], doors[BATH_DOOR]
    tx0, tx1, tz0, tz1 = RV.BATH_TUB_V9             # BATH_TUB / BATH_SHOWER are the seventeenth round's now; this
    sx0, sx1, sz0, sz1 = RV.BATH_SHOWER_V9          # entry keeps the places and sizes the tenth round built
    vx0, vx1, _, _ = RV.BATH_VANITY_V10             # BATH_VANITY / BATH_STONE_WALL are the seventeenth round's now
    nx0, nx1, nz0, nz1 = RV.BATH_LINEN_NICHE
    kx0, kx1, kz0, kz1 = RV.KITCHEN_SKY_OLD
    w13 = win['W13']
    cw, cd = NINTH['closet']
    missing = [wid for wid in SKYLIGHTS_V10 if wid not in win]
    if missing or RV.KITCHEN_SKY is not None:
        raise SystemExit('tenth round: changes_10() describes the three skylights of the owner\'s plan and no kitchen '
                         'skylight; bl/revision_spec.py has it differently (%s)' % (', '.join(missing) or 'KITCHEN_SKY'))

    def size(wid):
        return f'{fi(win[wid]["width"])} x {fi(win[wid]["height"])}'
    cans = '' if RV.KITCHEN_SKY_OLD_CANS_OUT else \
        ', and the two ceiling lights the kitchen skylight had displaced are back in the closed ceiling'
    return [
        'Primary suite planned again on the owner\'s hand-marked plan (sizes/newOptionB.jpg, the architect\'s Option B '
        'sheet with the owner\'s marks): the walk-in closet, the vestibule and the primary bathroom are re-arranged, '
        'and the house\'s skylights are the three the owner drew. The primary bedroom, every other room, the furniture '
        'outside the suite and the exterior, apart from the roof openings and the bathroom window\'s place, are as '
        'they were; the suite keeps its materials, fittings and furniture, arranged for the new plan',
        f'Walk-in closet: {fi(closet["width_ft"])} x {fi(closet["depth_ft"])} clear (it was {fi(cw)} x {fi(cd)}): its '
        f'east wall stands {fi(cw - closet["width_ft"])} further west. It has one door, a sliding pocket door '
        f'({fi(pocket["width"])} x {fi(pocket["head"])}) {door_place}; the '
        f'leaf slides {door_slides} into the wall and is shown open. Hanging rods and shelves are on '
        f'the west and south walls, the drawer and shelf tower on the {TENTH["closet tower"]} wall. The closet is no '
        'longer the way into the bathroom: the pocket door between the two is gone. Superseded in part by the '
        'fourteenth round: the same door is in the closet\'s north wall and faces the bedroom, the east wall is '
        'plain, and the tower stands on the east wall; the closet\'s size is as this round left it',
        f'Vestibule, the entry nook of the ninth round: {fi(nook["width_ft"])} x {fi(nook["depth_ft"])} clear (it was '
        f'{fi(NINTH["nook"])} wide), open to the bedroom over its full width and up to the ceiling. From it the '
        'bedroom is to the north, the closet\'s sliding door to the west and the bathroom\'s door to the south. '
        'Superseded in part by the fourteenth round: the closet\'s door is in the bedroom\'s south wall, and the '
        'vestibule\'s west wall is plain',
        f'Suite door: the same {fi(entry["width"])} opening in the hall wall, hinged on the {RV.SUITE_ENTRY_HINGE} '
        f'jamb at the {RV.SUITE_ENTRY_FACE} face and swinging out into the hall, as the owner drew it (it opened into '
        'the nook); shown folded back flat against the hall wall',
        f'Primary bathroom: {fi(bath["width_ft"])} x {fi(bath["depth_ft"])} clear as before, entered from the '
        f'vestibule through a hinged door ({fi(bath_door["width"])} x {fi(bath_door["head"])}) at the east end of its '
        f'north wall, hinged on the {RV.SUITE_BATH_DOOR_HINGE} jamb and opening into the vestibule, shown open along '
        f'the closet wall. The {fi(vx1 - vx0)} double vanity is on the {RV.BATH_STONE_WALL_V10} wall, and the stacked '
        'stone, the timber beam, the mirrors and the lamps are on that wall with it; the east wall is white again. '
        f'The toilet is on the east wall, facing west; the shower, {fi(nominal(sx1 - sx0))} x '
        f'{fi(nominal(sz1 - sz0))}, runs along the south wall in the south-west corner behind frameless glass; a '
        f'compact freestanding tub ({fi(nominal(tx1 - tx0))} x {fi(nominal(tz1 - tz0))}) stands in the south-east '
        'corner. Superseded in part by the eleventh round, which stood the shower, the toilet and the tub in a row '
        'along the south wall, by the twelfth, which laid the fixtures out again (the vanity with its stone wall '
        'on the east wall, the toilet on the north wall, the tub and the shower along the window wall), and by the '
        'seventeenth, which lays them out as they stand now: the vanity with its stone wall on the north wall again, '
        'as in this round, and the toilet, the tub and a walk-in shower in a row along the south wall; the room and '
        'its door are as this round left them',
        f'Linen niche: the small hall closet of the ninth round is an open niche of the bathroom, {fi(nz1 - nz0)} wide '
        f'and {fi(nx1 - nx0)} deep under a {fi(RV.BATH_LINEN_NICHE_HEAD)} head, with the closet\'s shelves. Its door '
        'in the hall is closed up and the hall wall is plain there',
        f'Primary bathroom window: the same {fi(w13["width"])} x {fi(w13["height"])} window (sill {fi(w13["sill"])}, '
        f'head {fi(w13["head"])}) stands {fi(RV.BATH_WIN_Z[0] - RV.BATH_WIN_V8_Z[0])} further south, clear of the '
        'vanity and beside the new skylight; the wall is made good where it was, inside and outside',
        f'Skylights, exactly the three the owner drew. Added: one over the primary bathroom ({size(BATH_SKYLIGHT)}, '
        f'beside the west window, {in8(RV.PRIMARY_BATH_SKY[0] - RV.PRIMARY_BATH_CLEAR[0])} in off the wall), one over '
        f'the dining area ({size("W21")}, over the open floor north of the island) and one in the foyer '
        f'({size("W22")}, on the entry roof\'s east slope; the roof ridge runs through the place the owner drew, so it '
        f'sits just east of it). Removed: the kitchen skylight over the sink ({fi(kx1 - kx0)} x {fi(kz1 - kz0)}) and '
        'both earlier foyer skylights; the ceiling and the roof are closed there. Each new skylight has a white well '
        'through the ceiling; the two ceiling lights that stood in the dining skylight\'s place are re-laid just south '
        f'of it and the foyer\'s slot diffuser is moved clear of the new well{cans}',
    ]


# ------------------------------------------------------------------------------------------------- eleventh round
def changes_11():
    """The eleventh round (2026-11-30, afternoon) in the owner's terms: the primary bath's shower, toilet and tub in a
    row along the south wall, quoted where that round built them (bl/revision_spec.py BATH_SHOWER_V10, BATH_TUB_V10:
    the twelfth round moved them, and each entry says so). What they were before is the tenth round's
    (BATH_SHOWER_V9, BATH_TUB_V9). The seventeenth round returned to a row on that wall, with the toilet and the tub
    changed over and the shower open toward the door (the live BATH_* names); each entry ends with what that round
    made of it, and the check holds the two rows against each other. The eighteenth round replaced the toilet with
    a wall-hung bowl and put the exhaust grille back where this round had it (RV.BATH_EXHAUST; from the twelfth round
    to the seventeenth: RV.BATH_EXHAUST_V12): the toilet's entry and the last entry say so."""
    tx0, tx1, tz0, tz1 = RV.BATH_TUB_V10            # BATH_TUB / BATH_SHOWER are the seventeenth round's now; these
    sx0, sx1, sz0, sz1 = RV.BATH_SHOWER_V10         # entries keep the places and sizes the eleventh round built
    ox0, ox1, oz0, oz1 = RV.BATH_TUB_V9
    nx0, nx1, nz0, nz1 = RV.BATH_SHOWER_V12         # ... and say where the twelfth round put the shower
    lx0, lx1, lz0, lz1 = RV.BATH_SHOWER             # ... and where the seventeenth has it (l: live)
    ux0, ux1 = RV.BATH_TUB[0], RV.BATH_TUB[1]
    if sz1 - sz0 <= sx1 - sx0 or not tx1 < RV.BATH_TOILET_V12_X < sx0:
        raise SystemExit('eleventh round: changes_11() describes a tub in the south-west corner, a toilet in the '
                         'middle and a shower in the south-east corner, both lengthwise (BATH_TUB_V10, '
                         'BATH_SHOWER_V10); bl/revision_spec.py has it differently')
    if tuple(RV.BATH_EXHAUST) != (7.58, 24.53) or tuple(RV.BATH_EXHAUST_V12) == tuple(RV.BATH_EXHAUST) \
            or not (sx0 < RV.BATH_EXHAUST[0] < sx1 and sz0 < RV.BATH_EXHAUST[1] < sz1) \
            or not RV.BATH_WC_LEDGE[0] < RV.BATH_TOILET_X < RV.BATH_WC_LEDGE[1]:
        raise SystemExit('eleventh round: two entries of changes_11() end with what the eighteenth round made of the '
                         'toilet and of the exhaust fan: a wall-hung bowl on a ledge, and the fan\'s grille over the '
                         'shower again, at (7.58, 24.53), where the tenth and eleventh rounds had it; '
                         'bl/revision_spec.py has it differently')
    if RV.BATH_TOILET_WALL != 'south' or RV.BATH_STONE_WALL != 'north' or (lx0, lx1, lz0, lz1) != (sx0, sx1, sz0, sz1) \
            or not RV.BATH_TOILET_X < ux0 < ux1 < lx0 or not tx0 < RV.BATH_TOILET_X < tx1 \
            or not ux0 < RV.BATH_TOILET_V12_X < ux1:
        raise SystemExit('eleventh round: the entries of changes_11() end with what the seventeenth round made of the '
                         'row: the shower in the same corner at the same size, the toilet where this round had the '
                         'tub and the tub where it had the toilet, the vanity on the north wall; bl/revision_spec.py '
                         'has it differently')
    return [
        'Primary bathroom, the shower, the toilet and the tub only: they stand in a row along the far wall, the south '
        'wall, as the owner asked: "when we enter the primary bath, the left most one is shower, the right most one '
        'is bath tub, and in between we have toilet", with the shower and the tub placed lengthwise so that all three '
        'fit. Left is the owner\'s left walking in. The room, its door, the vanity on its stone wall, the linen '
        'niche, the window, the skylight, the finishes and every other room are as they were. Superseded by the '
        'twelfth round, which laid the bathroom\'s fixtures out again: the vanity on the east wall, the toilet on '
        'the north wall, the tub and the shower along the window wall. The seventeenth round returned to a row on '
        'this wall, with the toilet and the tub changed over and the shower open toward the door',
        f'Shower, on the left (the south-east corner): {fi(nominal(sx1 - sx0))} x {fi(nominal(sz1 - sz0))}, its long '
        'side on the east wall, behind frameless glass on its west and north sides. The glass door, '
        f'{fi(RV.BATH_SHOWER_DOOR_W)} wide, is in the north side and faces the room\'s door; it is hinged at the east '
        'wall and shown closed. The rain shower set is on the east wall, the niche in the south wall, the drain in '
        'the middle of the mosaic floor; the walls are tiled in the same matte white. Superseded by the twelfth '
        f'round, which put the shower in the south-west corner, {fi(nominal(nx1 - nx0))} x {fi(nominal(nz1 - nz0))}; '
        f'since the seventeenth round it stands in the south-east corner again, {fi(nominal(sx1 - sx0))} x '
        f'{fi(nominal(sz1 - sz0))}, as a walk-in shower: the glass '
        'door and the glass of the north side are gone, and that end is open toward the room\'s door',
        'Toilet, in the middle: the same toilet, its tank on the south wall, facing north, half way between the tub '
        'and the shower\'s glass, with the paper stand on its west side and the timber shelf on the wall above it. '
        'Superseded by the twelfth round, which put the toilet on the north wall, facing south; since the '
        'seventeenth round it stands on the south wall again, facing north, at the window end of the row, where '
        'this round had the tub. The eighteenth round replaced it there with a wall-hung bowl without a tank, on a '
        'low ledge, and hung the paper on the window wall',
        f'Tub, on the right (the south-west corner, by the window): the freestanding oval tub at full size again, '
        f'{fi(nominal(tx1 - tx0))} x {fi(nominal(tz1 - tz0))} (the compact one was {fi(nominal(ox1 - ox0))} x '
        f'{fi(nominal(oz1 - oz0))}), lengthwise, its north end under the window, with the floor-standing filler on '
        'its room side. Superseded by the twelfth round, which stood the same tub further north along the west '
        'wall, under the window; since the seventeenth round it stands on the south wall again, lengthwise, in the '
        'middle of the row, where this round had the toilet',
        'Where the shower, the compact tub and the toilet stood, the stone floor, the white wall and the tile base '
        'are made good. Added: two robe hooks on the east wall beside the shower door and a bath mat in front of it. '
        'The ceiling lights and the exhaust fan are where they were. Superseded by the twelfth round, which put the '
        'hooks and the mat at the shower\'s new door and moved one ceiling light and the exhaust fan; since the '
        'seventeenth round the hooks are on the east wall again and the mat lies in front of the shower\'s open '
        'end, and the ceiling lights are where the twelfth round put them. The exhaust fan stayed where the twelfth '
        'round put it until the eighteenth, which moved its grille back over the shower, where it was in this round',
    ]


# -------------------------------------------------------------------------------------------------- twelfth round
def changes_12():
    """The twelfth round (2026-12-01) in the owner's terms: the primary bath's fixtures laid out again, from
    the spec's numbers of that round (bl/revision_spec.py, the *_V12 names: BATH_TUB_V12, BATH_SHOWER_V12,
    BATH_VANITY_V12, BATH_STONE_WALL_V12, BATH_TOILET_V12_X, BATH_TOILET_V12_WALL, BATH_SHOWER_NICHE_V12_WALL; the
    live BATH_* names hold the seventeenth round's layout). What they were before is the eleventh round's (the *_V10
    names). The vanity's entry keeps the unit that round turned, the floating oak slab, and says that the fifteenth
    round replaced it (changes_15()). The ceiling lights are the live BATH_CANS: no later round moved one. Every
    entry ends with what the seventeenth round made of it (changes_17()). The toilet's entry and the last entry
    also say what the eighteenth made of the toilet, the paper and the exhaust fan (changes_18()): the fan's place
    of this round is RV.BATH_EXHAUST_V12 now."""
    tx0, tx1, tz0, tz1 = RV.BATH_TUB_V12
    sx0, sx1, sz0, sz1 = RV.BATH_SHOWER_V12
    vx0, vx1, vz0, vz1 = RV.BATH_VANITY_V12
    ox0, ox1, oz0, oz1 = RV.BATH_SHOWER_V10
    lx0, lx1, lz0, lz1 = RV.BATH_SHOWER             # the seventeenth round's walk-in shower (l: live)
    (wz0, wz1), (bx0, bx1, bz0, bz1) = RV.BATH_WIN_Z, RV.PRIMARY_BATH_CLEAR
    cans_moved = sum(1 for c in RV.BATH_CANS if sx0 < c[0] < sx1 and sz0 < c[1] < sz1)
    if RV.BATH_STONE_WALL_V12 != 'east' or abs(vx1 - bx1) > 0.01 or abs(vz1 - bz1) > 0.01 \
            or RV.BATH_TOILET_V12_WALL != 'north' or not tx1 < RV.BATH_TOILET_V12_X < RV.SUITE_BATH_DOOR_X[0] \
            or RV.BATH_TUB_AXIS != 'z' or not (tz0 < wz0 and wz1 < sz0) or abs(sx0 - bx0) > 0.01 \
            or abs(sz1 - bz1) > 0.01 or sx1 - sx0 <= sz1 - sz0 or RV.BATH_SHOWER_NICHE_V12_WALL != 'west' \
            or cans_moved != 1:
        raise SystemExit('twelfth round: changes_12() describes the vanity on the east wall from the south wall, the '
                         'toilet on the north wall west of the door, the tub under the west window, the shower in the '
                         'south-west corner with its long side on the south wall and its niche in the west wall, and '
                         'one ceiling light over the shower; bl/revision_spec.py has it differently')
    if RV.BATH_STONE_WALL != 'north' or RV.BATH_TOILET_WALL != 'south' or RV.BATH_SHOWER_NICHE_WALL != 'south' \
            or abs(lx1 - bx1) > 0.01 or abs(lz1 - bz1) > 0.01 or lz1 - lz0 <= lx1 - lx0 \
            or not RV.BATH_TOILET_X < RV.BATH_TUB[0] < RV.BATH_TUB[1] < lx0 or RV.BATH_TUB[0] - bx0 < 2.5:
        raise SystemExit('twelfth round: the entries of changes_12() end with what the seventeenth round made of the '
                         'layout: the vanity and the stone on the north wall, the toilet, the tub and a walk-in shower '
                         'in a row along the south wall, the shower in the south-east corner with its niche in the '
                         'south wall, the tub clear of the window; bl/revision_spec.py has it differently')
    if tuple(RV.BATH_EXHAUST_V12) != (4.18, 24.53) or tuple(RV.BATH_EXHAUST_V12) == tuple(RV.BATH_EXHAUST) \
            or not (lx0 < RV.BATH_EXHAUST[0] < lx1 and lz0 < RV.BATH_EXHAUST[1] < lz0 + 1.5) \
            or not RV.BATH_WC_LEDGE[0] < RV.BATH_TOILET_X < RV.BATH_WC_LEDGE[1]:
        raise SystemExit('twelfth round: two entries of changes_12() end with what the eighteenth round made of the '
                         'toilet and of the exhaust fan: a wall-hung bowl on a ledge where the seventeenth round put '
                         'the toilet, and the fan\'s grille, which this round put at (4.18, 24.53), over the '
                         'shower\'s entrance; bl/revision_spec.py has it differently')
    return [
        'Primary bathroom, the fixtures only, laid out again on the owner\'s new design: "the double sinks sits right '
        'next to the wall shared with the shared bathroom", "On the right hand side, there is the toilet", next to the '
        'wall shared with the walk-in closet, and "The shower and the bathtub are next to the wall with the window". '
        'Right is the owner\'s right walking in. The same vanity, toilet, tub and shower fittings are re-arranged; '
        'the room, its door, the linen niche, the window, the skylight, the finishes and every other room are as '
        'they were. Superseded by the seventeenth round, which lays the bathroom\'s fixtures out again: the vanity on '
        'the north wall, and the toilet, the tub and a walk-in shower in a row along the south wall',
        f'Double vanity, on the east wall (the wall shared with the shared bathroom): the same {fi(vz1 - vz0)} '
        'floating oak vanity with its two basins, turned to run north to south, on the left as one walks in, from the '
        f'south wall to {fi(vz0 - bz0)} short of the door\'s wall. The stacked stone, the timber beam, the two '
        'mirrors and the lamps are on that wall with it, the stone from the linen niche to the south wall; the north '
        'wall, where they were, is plain white above a tile base. Superseded in part by the fifteenth round: the '
        'vanity unit is replaced by a floor-standing painted cabinet under a marble top, in the same place and of '
        'the same length; the stone and the beam are as this round left them, and the mirrors and the lamps moved '
        'about 2 3/4 in with the basins. Superseded by the seventeenth round: that cabinet, the stone, the beam, the '
        'mirrors and the lamps are on the north wall, and the east wall is plain white above a tile base',
        'Toilet, on the north wall (the wall shared with the walk-in closet): on the right as one walks in, west of '
        'the door, its tank on the wall, facing south, with the timber shelf on the wall above it and the paper stand '
        'on its west side. Superseded by the seventeenth round, which put the toilet on the south wall, at the '
        'window end of the row, facing north, with its paper on a floor stand against the window wall in front '
        'of it; since the eighteenth round the toilet there is a wall-hung bowl without a tank, and the paper hangs '
        'on a holder on the window wall',
        f'Tub, on the west wall (the wall with the window): the same freestanding oval tub, '
        f'{fi(nominal(tx1 - tx0))} x {fi(nominal(tz1 - tz0))}, lengthwise under the window and the skylight, with the '
        'floor-standing filler on its room side. Superseded by the seventeenth round: the same tub stands on the '
        'south wall, lengthwise, in the middle of the row, and the floor under the window is open',
        f'Shower, on the west wall beyond the window, in the south-west corner: {fi(nominal(sx1 - sx0))} x '
        f'{fi(nominal(sz1 - sz0))} (it was {fi(nominal(ox1 - ox0))} x {fi(nominal(oz1 - oz0))}), its long side on '
        'the south wall, behind frameless glass on its north and east sides. The glass door, '
        f'{fi(RV.BATH_SHOWER_DOOR_W)} wide, is in the east side, toward the vanity; it is hinged at the south wall '
        'and shown closed. The rain shower set is on the south wall, the niche in the west wall, the drain in the '
        'middle of the mosaic floor; the walls are tiled in the same matte white. Superseded by the seventeenth '
        f'round: a walk-in shower in the south-east corner, {fi(nominal(lx1 - lx0))} x {fi(nominal(lz1 - lz0))}, '
        'without a door, its niche in the south wall; the niche in the west wall is closed',
        'Where the row stood along the south wall, the stone floor, the white wall and the tile base are made good, '
        'and the shower niche in that wall is closed. Placed where they are used: the two robe hooks on the south '
        'wall beside the shower door and the bath mat in front of it, the towel bar on the north wall at the end of '
        'the tub, the light switch on the north wall beside the door, the outlet at the vanity. One ceiling light is '
        'moved over the shower and the exhaust fan stands between the toilet and the shower. Superseded by the '
        'seventeenth round: a row stands along the south wall again, with the shower niche in that wall; the hooks '
        'are on the east wall, the towel bar on the south wall over the tub, the light switch on the east wall '
        'beside the linen niche. The ceiling lights are where this round put them; the exhaust fan stayed where '
        'this round put it until the eighteenth, which moved its grille over the shower\'s entrance',
    ]


# ----------------------------------------------------------------------------------------------- fourteenth round
# (the thirteenth round is withdrawn and has no entries of its own: ROUND_13, above)
def changes_14(doors):
    """The fourteenth round (2026-12-03) in the owner's terms: the walk-in closet's door faces the bed. From
    bl/revision_spec.py (SUITE_CLOSET_DOOR_*, marked "v11 closet": the design was previewed under that name, and the
    withdrawn thirteenth round had built it) and the schedule's door D18 (`doors`: by id). What the door was before
    is the tenth round's (TENTH). The primary bath is not in this round: it is as the twelfth round built it
    (changes_12()), and the first entry says so. That is true of this round and stays; the fifteenth round replaced
    the bath's vanity unit afterwards (changes_15()) and the seventeenth laid its fixtures out again (changes_17()),
    and the entry ends with a clause that says so."""
    pocket = doors[SUITE_CLOSET_DOOR]
    x0, x1 = RV.SUITE_CLOSET_DOOR_SPAN
    if RV.SUITE_CLOSET_DOOR_WALL != 'north' or RV.SUITE_CLOSET_DOOR_POCKET != 'west' or pocket['axis'] != 'x' \
            or abs(pocket['start'] - x0) > 1e-3 or abs(pocket['end'] - x1) > 1e-3:
        raise SystemExit('fourteenth round: changes_14() describes the closet\'s pocket door in its north wall, '
                         'the leaf sliding west; bl/revision_spec.py or the schedule has it differently')
    return [
        'Walk-in closet, its door only: "update the layout of the walkin closet so that the walkin closet in primary '
        'bedroom is facing the bed". '
        f'The closet\'s one door, the same white sliding pocket door ({fi(pocket["width"])} x {fi(pocket["head"])}), '
        'is in the closet\'s north wall now, which is the bedroom\'s south wall: it faces the bed and, across the '
        'bedroom, the rear sliding door and the garden. One walks into the closet from the bedroom, along the south '
        f'side of the bed. The leaf slides {RV.SUITE_CLOSET_DOOR_POCKET} into the wall and is shown open. It is the '
        'design that was shown as a preview and that the withdrawn thirteenth round had built. The closet\'s size, '
        'the bedroom and its furniture, the vestibule and every other room are as they were, and the primary '
        'bathroom is as the twelfth round built it (its vanity unit was replaced afterwards, in the fifteenth '
        'round, and its fixtures were laid out again in the seventeenth)',
        'Where the door was, at the north end of the closet\'s east wall, the wall is closed: one plain white wall '
        'on the closet side and on the vestibule side, with the baseboards run through. From the vestibule the '
        'bedroom is to the north and the bathroom\'s door to the south, as before; the bathroom\'s door still '
        'stands open along that wall',
        'Inside the closet: the hanging rods and shelves on the west and south walls are as they were. The drawer '
        'and shelf tower moves from the north wall to the east wall, beside the door, with a bay of open shelves '
        'next to it; the north wall holds nothing but the door, and the floor in front of the door is free. The '
        'flush ceiling light is over the free floor',
    ]


# ------------------------------------------------------------------------------------------------ fifteenth round
def changes_15():
    """The fifteenth round (2026-12-04) in the owner's terms: the primary bath's vanity unit, rebuilt after the
    owner's three photos of a sink (styles/primarybathSink1.PNG .. 3.PNG: reference only, never copied). From
    bl/revision_spec.py ("v15 vanity"), as that round built it on the east wall: BATH_VANITY_V12 (the rectangle, which
    that round left as it was), BATH_VANITY_BAYS_V15_Z, BATH_BASINS_V15_Z and BATH_VANITY_SETBACK; the basins'
    centres from the twelfth round to the fourteenth are BATH_BASINS_V12_Z. (The live BATH_VANITY, BATH_VANITY_BAYS_X
    and BATH_BASINS_X are the seventeenth round's: the same cabinet on the north wall.) The heights
    and sections are bl/zones/baths_primary.py's (VAN_*), written here as built: the top at 34 in, 5 in fronts over
    the sink bays, a 1 1/4 in edge over the drawer bay, a 4 in upstand, basins 19 x 12 1/2 x 5 1/2 in, 9 in spouts,
    seven knobs. Only the vanity unit is in this round: the third entry says what went, the last what stayed. The
    first and the last entry end with what the seventeenth round made of the place (changes_17()), and the check
    holds that round's cabinet against this one: the same length, the same bays. The third and the last entry end
    with what the eighteenth round did there (changes_18()): the cactus stands 3 in further east, clear of a second
    outlet in the marble upstand (RV.BATH_VANITY_OUTLET_X), and the toilet is a wall-hung bowl."""
    vx0, vx1, vz0, vz1 = RV.BATH_VANITY_V12
    b0, b1, b2, b3 = RV.BATH_VANITY_BAYS_V15_Z
    (s_now, n_now), (s_was, n_was) = RV.BATH_BASINS_V15_Z, RV.BATH_BASINS_V12_Z
    bz0, bz1 = RV.PRIMARY_BATH_CLEAR[2], RV.PRIMARY_BATH_CLEAR[3]
    moved = in8(n_was - n_now)                          # how far each basin stands further out, in inches
    lx0, lx1 = RV.BATH_VANITY[0], RV.BATH_VANITY[1]     # the seventeenth round's cabinet along the north wall (l: live)
    c0, c1, c2, c3 = RV.BATH_VANITY_BAYS_X
    if not c1 < RV.BATH_VANITY_OUTLET_X < c2:
        raise SystemExit('fifteenth round: the last entry of changes_15() ends with the eighteenth round\'s second '
                         'outlet in the upstand between the two basins, behind the drawer bay; bl/revision_spec.py '
                         'has it differently')
    if RV.BATH_STONE_WALL != 'north' or abs((lx1 - lx0) - (vz1 - vz0)) > 1e-3 or abs(c3 - lx1) > 1e-3 \
            or abs((c1 - c0) - (b1 - b0)) > 1e-3 or abs((c2 - c1) - (b2 - b1)) > 1e-3 \
            or abs((c3 - c2) - (b3 - b2)) > 1e-3 \
            or abs((c0 - lx0) - (vz1 - b3)) > 1e-3:
        raise SystemExit('fifteenth round: the entries of changes_15() end with what the seventeenth round made of the '
                         'vanity: the same cabinet, of the same length and with the same bays, on the north wall, its '
                         'filler at the west wall; bl/revision_spec.py has it differently')
    if RV.BATH_STONE_WALL_V12 != 'east' or abs(vz1 - bz1) > 0.01 or abs(b0 - vz0) > 1e-3 \
            or not b0 < b1 < b2 < b3 < vz1 \
            or abs((b1 - b0) - (b3 - b2)) > 1e-3 or abs(n_now - (b0 + b1) / 2) > 1e-3 \
            or abs(s_now - (b2 + b3) / 2) > 1e-3 or not n_now < n_was < s_was < s_now or in8(s_now - s_was) != moved:
        raise SystemExit('fifteenth round: changes_15() describes a vanity on the east wall from the south wall, with '
                         'two equal sink bays, a drawer bay between them and a filler at the south wall, a basin in '
                         'the middle of each sink bay, each basin the same distance further out than the twelfth '
                         'round\'s; bl/revision_spec.py has it differently')
    return [
        'Primary bathroom, the vanity only, after the owner\'s three photos of a sink: "there are 3 images for the '
        'primary bath sink, you should update the 3D model based on that primary bath sink". The double vanity is '
        'now a floor-standing cabinet painted a warm off-white, under a white marble top. It stands where the vanity '
        f'stood and has its size: {fi(vz1 - vz0)} long on the east wall, the wall shared with the shared bathroom, '
        f'from the south wall to {fi(vz0 - bz0)} short of the door\'s wall, {fi(vx1 - vx0)} from the wall to the '
        f'front of its sink bays, its top at 2\'-10". It has three bays. The two sink bays, {fi(b1 - b0)} wide, '
        'stand forward, each with a pair of framed panel doors; the drawer bay between them, '
        f'{fi(b2 - b1)} wide, stands {in8(RV.BATH_VANITY_SETBACK)} in back, with a reeded top drawer over two '
        f'framed drawers. Seven round knobs in aged bronze, a recessed plinth, and a {in8(vz1 - b3)} in filler '
        'strip that closes the cabinet to the south wall. Superseded in part by the seventeenth round: the same '
        'cabinet stands on the north wall, the wall shared with the walk-in closet, and its filler strip closes it '
        'to the window wall',
        'The top and the basins: one slab of white marble with soft grey veins lies over all three bays. Over the '
        'sink bays its front is 5 in tall; over the drawer bay it shows a 1 1/4 in edge, and a 4 in upstand runs '
        'along the stone wall. Two white rectangular basins, 19 x 12 1/2 in and 5 1/2 in deep, are mounted under the marble, '
        f'one in the middle of each sink bay: {fi(s_now - n_now)} between their centres, '
        f'{in8((s_now - n_now) - (s_was - n_was))} in more than before, each basin about {moved} in further '
        'out. Each has a three-piece tap set on the marble, in the bathroom\'s brushed nickel: a 9 in curved spout '
        'between two lever valves',
        'Gone: the floating oak slab with its two basins carved into the wood and its two taps, and the seagrass '
        'basket with rolled towels that stood under it. The cactus, the two hand towels and the soap bottle that '
        'stood on the slab stand on the marble. Since the eighteenth round the cactus stands '
        f'{BATH_CACTUS_MOVED_IN} in further east on the marble',
        'What stays: the stacked stone wall and its timber beam are untouched. The two oak-framed mirrors and the '
        'two enamel lamps are the same; each is centred over its basin as before, and so moved about 2 3/4 in with '
        'it. The mat in front of the vanity, the outlet, the toilet, the tub, the shower, the linen niche, the door, '
        'the window, the skylight, the finishes and every other room are as they were. Superseded in part by the '
        'seventeenth round, which lays the bathroom\'s fixtures out again: the vanity with its stone wall, its beam, '
        'the mirrors and the lamps on the north wall, the toilet, the tub and the shower in a row along the south '
        'wall. The eighteenth round added a second outlet, in the marble upstand between the two basins, and '
        'replaced the toilet with a wall-hung bowl',
    ]


# ---------------------------------------------------------------------------------------------- seventeenth round
def changes_17(rows):
    """The seventeenth round (2026-12-08) in the owner's terms: the primary bath's fixtures laid out again to the
    owner's words, from bl/revision_spec.py ("v17 bath": BATH_VANITY, BATH_VANITY_BAYS_X, BATH_BASINS_X,
    BATH_STONE_WALL, BATH_TOILET_X, BATH_TOILET_WALL, BATH_TOILET_CLEAR, BATH_TUB, BATH_TUB_FILLER, BATH_SHOWER,
    BATH_SHOWER_DRAIN_V17, BATH_SHOWER_NICHE, BATH_SHOWER_NICHE_WALL, BATH_CANS, BATH_EXHAUST_V12: the drain and the
    exhaust grille as that round had them; the live BATH_SHOWER_DRAIN and BATH_EXHAUST are the eighteenth round's)
    and the schedule's room M03 (`rows`: the suite's rooms by id). Where the fixtures stood before is the twelfth
    round's (the *_V12 names).
    The check holds every statement of the entries against the spec's live constants and stops the tool when the
    spec has the layout differently, so that a later change of the spec does not leave a false text. What the spec
    has no constant for is written as built (BATH_WC_BOWL_CLEAR, BATH_SHOWER_TILE, BATH_TOWEL_BAR_IN; the stone's
    extent, the hooks, the mats, the switch and the outlet: bl/zones/baths_primary.py). What is seen of the toilet,
    and from where, is measured on the built model by rays (tools/render/DESIGN.md, "Seventeenth round"): from the
    middle of the doorway 63 % of its outline (91 % before), from the vestibule's stop 30 % with the top of its
    tank (none before), from the hall's stop none (46 % before); the fourth entry tells it in plain words. No entry
    says that the toilet is hidden. The last entry says what stays. Those figures are of that round's toilet with
    its tank (its bowl's front: `bowl`, from BATH_WC_BOWL_CLEAR). The eighteenth round replaced four pieces in this
    layout (changes_18()): the third, fourth and fifth entry keep their words and end with what it made of the
    toilet, the paper, the drain, the exhaust grille, the window's glass and the outlets."""
    bath = rows[PRIMARY_BATH]
    tx0, tx1, tz0, tz1 = RV.BATH_TUB
    sx0, sx1, sz0, sz1 = RV.BATH_SHOWER
    vx0, vx1, vz0, vz1 = RV.BATH_VANITY
    b0, b1, b2, b3 = RV.BATH_VANITY_BAYS_X
    ox0, ox1, oz0, oz1 = RV.BATH_SHOWER_V12
    px0, px1, pz0, pz1 = RV.BATH_TUB_V12
    wx0, wx1, wz0, wz1 = RV.BATH_VANITY_V12
    nx0, nx1 = RV.BATH_SHOWER_NICHE[0], RV.BATH_SHOWER_NICHE[1]
    bx0, bx1, bz0, bz1 = RV.PRIMARY_BATH_CLEAR
    dx0, dx1 = RV.SUITE_BATH_DOOR_X
    frame = RV.BATH_FIT_DOOR_FRAME[0]                   # the west edge of the door's frame
    bowl = RV.BATH_TOILET_CLEAR[2] + BATH_WC_BOWL_CLEAR     # the front edge of that round's toilet bowl (z)
    cans = ((4.18, 22.2), (7.58, 22.2), (3.25, 26.86), (7.58, 26.86))   # as the twelfth round left them
    if RV.BATH_STONE_WALL != 'north' or abs(vx0 - bx0) > 0.01 or abs(vz0 - bz0) > 0.01 or not vx1 < frame <= dx0 \
            or abs(b3 - vx1) > 1e-3 or not vx0 < b0 < b1 < b2 < b3 or abs((b1 - b0) - (b3 - b2)) > 1e-3 \
            or abs(RV.BATH_BASINS_X[0] - (b0 + b1) / 2) > 1e-3 or abs(RV.BATH_BASINS_X[1] - (b2 + b3) / 2) > 1e-3 \
            or abs((vx1 - vx0) - (wz1 - wz0)) > 1e-3 or abs((vz1 - vz0) - (wx1 - wx0)) > 1e-3 \
            or RV.BATH_TOILET_WALL != 'south' or not bx0 < RV.BATH_TOILET_X < tx0 or RV.BATH_TUB_AXIS != 'z' \
            or abs((tx1 - tx0) - (px1 - px0)) > 1e-3 or abs((tz1 - tz0) - (pz1 - pz0)) > 1e-3 or not tx1 < sx0 \
            or not tx1 < RV.BATH_TUB_FILLER[0] < sx0 or abs(sx1 - bx1) > 0.01 or abs(sz1 - bz1) > 0.01 \
            or sz1 - sz0 <= sx1 - sx0 or not (sx0 <= dx0 and dx1 <= sx1) or RV.BATH_SHOWER_NICHE_WALL != 'south' \
            or not sx0 < nx0 < nx1 < sx1 or RV.BATH_SHOWER_DRAIN_V17[1] - sz0 < 3.0 \
            or not (vz1 < RV.BATH_WIN_Z[0] and RV.BATH_WIN_Z[1] < bowl and tx0 - bx0 > 2.5) \
            or tuple(RV.BATH_CANS) != cans or tuple(RV.BATH_EXHAUST_V12) != (4.18, 24.53) \
            or abs(wx1 - bx1) > 0.01 or abs(wz1 - bz1) > 0.01 or not dx0 < wx0 < dx1 \
            or abs(bath['width_ft'] - (bx1 - bx0)) > 0.01 or abs(bath['depth_ft'] - (bz1 - bz0)) > 0.01:
        raise SystemExit('seventeenth round: changes_17() describes the vanity on the north wall from the west wall to '
                         'short of the door\'s frame, the same cabinet as on the east wall before; on the south wall, '
                         'west to east and each lengthwise, the toilet, the same tub with its filler on the shower\'s '
                         'side and a walk-in shower in the south-east corner, as wide as the door or wider and '
                         'straight ahead of it, with its niche in the south wall and its drain 3 ft or more from the '
                         'open end; open floor under the west window; the ceiling lights where they are and the '
                         'exhaust grille where it was until the eighteenth round (BATH_EXHAUST_V12; the drain: '
                         'BATH_SHOWER_DRAIN_V17); the vanity\'s end ahead of the door before; room %s as the schedule '
                         'has it. '
                         'bl/revision_spec.py or the schedule has it differently' % PRIMARY_BATH)
    return [
        'Primary bathroom, the fixtures only, laid out again as the owner asked: "when we enter the primary '
        'bathroom, the right hand side we have sinks, and the on the opposite wall, we have tubs, walking shower and '
        'toilet, they are all placed vertically. The toilet is close to the window, the tub is in between, and we '
        'can see the shower directly from the door". The double vanity is on the right as one walks in, on the wall '
        'shared with the walk-in closet. On the opposite wall, the far wall, the toilet, the tub and a walk-in '
        'shower stand in a row, each lengthwise: the toilet at the window end, the tub in the middle, the shower '
        'straight ahead of the door. Right is the owner\'s right walking in, and the "walking shower" is a walk-in '
        'shower, one that is entered without a door. The same vanity, toilet, tub and shower fittings are '
        're-arranged',
        'Double vanity, on the north wall (the wall shared with the walk-in closet), on the right as one walks in: '
        f'the same {fi(vx1 - vx0)} floor-standing painted cabinet with its marble top, its two basins and their '
        f'taps, turned to run along that wall from the window wall to {in8(frame - vx1)} in short of the door\'s '
        'frame, its doors and drawers facing the room and its filler strip at the window wall. The two oak-framed '
        'mirrors and the two enamel lamps hang over the basins as they did. The stacked stone and the timber beam '
        'are on that wall behind the vanity, the stone from the window wall to the door\'s frame and from the floor '
        'to the ceiling; the east wall, where they were, is plain white above a tile base as far as the shower',
        'The row on the far wall, the south wall (the wall shared with Bedroom 4), each piece lengthwise, north to '
        'south. The toilet at the window end: the same toilet, its tank on the south wall, facing the vanity wall, '
        f'its centre line {in8(RV.BATH_TOILET_X - bx0)} in from the window wall, with '
        f'{fi(nominal(bowl - vz1))} of floor before the bowl; the timber shelf is on the wall above it, and the '
        'paper stand stands against the window wall in front of the toilet. The tub in the middle: the same '
        f'freestanding oval tub, {fi(nominal(tx1 - tx0))} x {fi(nominal(tz1 - tz0))}, with its floor-standing filler '
        'on the shower\'s side and the towel bar on the far wall over its far end, '
        f'{BATH_TOWEL_BAR_IN} in above the floor. The walk-in shower in the far left corner (the south-east '
        f'corner), straight ahead of the door: {fi(nominal(sx1 - sx0))} x {fi(nominal(sz1 - sz0))} (it was '
        f'{fi(nominal(ox1 - ox0))} x {fi(nominal(oz1 - oz0))}), with no door: its whole north end is open toward the '
        'room\'s door, and one fixed panel of frameless glass stands on its west side, toward the tub. The rain '
        'shower set is on the left wall, the east wall, the niche in the far wall, the drain under the rain head; '
        'the walls are tiled in the same matte white and the floor in the same mosaic. Superseded in part by the '
        'eighteenth round: the toilet is a wall-hung bowl without a tank now, in the same place, on a low ledge that '
        f'holds its cistern, with {fi(nominal(RV.BATH_WC_FRONT_Z - vz1))} of floor before the bowl; the paper hangs '
        'on a holder on the window wall and the floor stand is gone; the shower\'s drain is a slot drain along the '
        'foot of the far wall',
        f'What one sees: from the door the floor is clear for {fi(nominal(bz1 - BATH_SHOWER_TILE - bz0))} straight '
        'ahead, through the open end of the shower to its back wall; until this round the end of the vanity stood '
        f'{fi(wz0 - bz0)} ahead of the door. The toilet is in view from the bathroom\'s door, in the far right '
        'corner beyond the tub, and through the open door the top of its tank shows from the vestibule; it no '
        'longer shows from the hall. Superseded in part by the eighteenth round: the toilet has no tank now. It is '
        'still in view from the bathroom\'s door, a sliver of its seat still shows from the vestibule, and a low '
        'white ledge, larger than the tank was, stands where the tank stood',
        f'What stays: the room and its size, {fi(bath["width_ft"])} x {fi(bath["depth_ft"])}, its door, the linen '
        'niche, the window, the skylight, the ceiling beam, the ceiling lights and the exhaust grille, the floor '
        'and wall finishes, and every piece itself except the shower\'s glass: only the shower\'s glass door, with '
        'the narrow fixed pane beside it, is gone, and the one fixed panel that remains is a new, longer pane on '
        'the tub\'s side. Where the vanity, the toilet, the tub and the shower stood, the stone floor, the white wall '
        'and the tile base are made good, and the shower niche in the window wall is closed. Placed where they are '
        'used: the two robe hooks on the east wall between the linen niche and the shower, the bath mat in front '
        'of the shower\'s open end, the mat in front of the vanity, the light switch on the east wall beside the '
        'linen niche, the outlet on the window wall at the end of the vanity. Every other room is as it was. In '
        'the tour the bathroom\'s second stop stands by the window now, between the vanity and the toilet. Since '
        'the eighteenth round the exhaust grille is over the shower\'s entrance, the window\'s three lower lites '
        'are frosted, and a second outlet lies in the vanity\'s marble upstand',
    ]


# ---------------------------------------------------------------------------------------------- eighteenth round
def changes_18(rows):
    """The eighteenth round (2026-12-09) in the owner's terms: nine small refinements of the primary bath, built at
    the owner's word after a design review of the finished room. The seventeenth round's layout stays; each of the
    nine is a fitting or a fixture. From bl/revision_spec.py ("v18 bath": BATH_GLASS_STAY, BATH_WC_LEDGE,
    BATH_WC_LEDGE_Y, BATH_WC_FRONT_Z, BATH_PAPER, BATH_TOWEL_RAIL, BATH_WIN_GLASS, BATH_SHOWER_DRAIN,
    BATH_SHOWER_DRAIN_SIZE, BATH_NICHE_LIGHT, BATH_EXHAUST, BATH_VANITY_OUTLET_X; what the drain and the grille
    replaced: BATH_SHOWER_DRAIN_V17, BATH_EXHAUST_V12) and the schedule's room M03 (`rows`: the suite's rooms by id).
    The check holds every statement of the entries against the spec's live constants and stops the tool when the
    spec has a piece differently, so that a later change of the spec does not leave a false text. What the spec has
    no constant for is written as built (BATH_GLASS_TOP, BATH_CEILING_BEAM_EAST, BATH_WC_SEAT_IN, BATH_WC_REACH,
    BATH_VANITY_TOP, BATH_WIN_SILL_UNDER, BATH_EXHAUST_HALF, BATH_BASIN_W, BATH_CACTUS_MOVED_IN). Inches are to the
    quarter (in4()), as the round's as-built numbers are given.
    What is seen, and from where, is measured on the built model by rays (tools/render/DESIGN.md, "Eighteenth
    round"): the toilet itself takes 59 % less of the picture from the middle of the doorway, 57 % less from the
    stop inside the door and 88 % less from the vestibule's stop, where a sliver of its seat remains; the ledge
    stands where the tank stood and is larger than the tank was, so that toilet and ledge together take about
    twice the picture area the toilet with its tank took; the slot drain's frame and slots take about half of the
    square grate's. The last entry tells it in plain words. No entry says that the toilet is hidden, that less
    white shows in that corner, or that nothing shows from the vestibule. The same entry says what stays."""
    bath = rows[PRIMARY_BATH]
    bx0, bx1, bz0, bz1 = RV.PRIMARY_BATH_CLEAR
    tx0, tx1, tz0, tz1 = RV.BATH_TUB
    sx0, sx1, sz0, sz1 = RV.BATH_SHOWER
    vz1 = RV.BATH_VANITY[3]                             # the vanity's front (z)
    b0, b1, b2, b3 = RV.BATH_VANITY_BAYS_X
    basins = RV.BATH_BASINS_X
    lx0, lx1, lz0, lz1 = RV.BATH_WC_LEDGE
    bowl = RV.BATH_WC_FRONT_Z                           # the front edge of the wall-hung bowl (z)
    (wz0, wz1), (wsill, whead) = RV.BATH_WIN_Z, RV.BATH_WIN_Y
    pz, py = RV.BATH_PAPER
    kz0, kz1, ky = RV.BATH_TOWEL_RAIL[:3]
    dx, dz = RV.BATH_SHOWER_DRAIN
    dlen, dwid = RV.BATH_SHOWER_DRAIN_SIZE
    ox, oz = RV.BATH_SHOWER_DRAIN_V17
    stay_in, stay_d = RV.BATH_GLASS_STAY
    nlen, nkelvin = RV.BATH_NICHE_LIGHT[0], RV.BATH_NICHE_LIGHT[1]
    nx0, nx1 = RV.BATH_SHOWER_NICHE[0], RV.BATH_SHOWER_NICHE[1]
    ex, ez = RV.BATH_EXHAUST
    fx, fz = RV.BATH_EXHAUST_V12
    east = sorted(c[1] for c in RV.BATH_CANS if abs(c[0] - ex) < 1e-3)      # the two east ceiling lights (z)
    outlet = RV.BATH_VANITY_OUTLET_X
    to_basin = [round((outlet - (basins[0] + BATH_BASIN_W / 2)) * 12),      # the plate's middle from each basin, inches
                round((basins[1] - BATH_BASIN_W / 2 - outlet) * 12)]
    tile = bz1 - BATH_SHOWER_TILE                       # the face of the far wall's tile (z)
    if RV.BATH_TOILET_WALL != 'south' or abs(lx0 - bx0) > 0.01 or abs(lz1 - bz1) > 0.01 \
            or not lx0 < RV.BATH_TOILET_X < lx1 <= tx0 or abs(bowl - (lz0 - BATH_WC_REACH)) > 0.01 \
            or abs((RV.BATH_TOILET_X - bx0) - (tx0 - RV.BATH_TOILET_X)) > 0.01 \
            or abs(RV.BATH_WC_LEDGE_Y - BATH_VANITY_TOP) > 0.005 \
            or not (wz1 < pz < bowl and py < RV.BATH_WC_LEDGE_Y) \
            or not (vz1 < wz0 <= kz0 < kz1 <= wz1 < pz and ky < BATH_WIN_SILL_UNDER < wsill) \
            or tuple(RV.BATH_WIN_GLASS) != ('glass_clear', 'glass_frosted') or WINDOW_GRIDS_V7['W13'] != ((3, 2),) \
            or abs(dx - (sx0 + sx1) / 2) > 0.01 or not 0.1 < tile - dz < 0.5 or not dlen < sx1 - sx0 \
            or abs(ox - dx) > 0.01 or not sz0 + 3.0 < oz < dz - 1.0 \
            or not (0.0 < stay_in < 0.2 and 0.0 < stay_d < 0.1) or abs(RV.SUITE_CEILING - 8.0) > 1e-6 \
            or not BATH_CEILING_BEAM_EAST < sx0 \
            or not (nx0 < nx1 and nlen < nx1 - nx0 and 2700 <= nkelvin <= 3500) \
            or len(east) != 2 or abs(ez - sum(east) / 2) > 0.01 or not sx0 < ex - BATH_EXHAUST_HALF \
            or not sz0 < ez < sz0 + 1.5 or not (tx0 < fx < tx1 and tz0 < fz < tz1) \
            or not (b1 < outlet < b2 and to_basin[0] == to_basin[1]) \
            or abs(bath['width_ft'] - (bx1 - bx0)) > 0.01 or abs(bath['depth_ft'] - (bz1 - bz0)) > 0.01:
        raise SystemExit('eighteenth round: changes_18() describes, in the seventeenth round\'s layout: a wall-hung '
                         'bowl on the toilet\'s centre line, half way between the window wall and the tub, on a ledge '
                         'against the south wall from the west wall to short of the tub, its cap level with the '
                         'vanity\'s top; the paper on the west wall between the window and the bowl\'s front; a towel '
                         'rail on the west wall under the window, south of the vanity; the window\'s upper lites '
                         'clear and its lower lites frosted, three in each row; a slot drain along the foot of the '
                         'shower\'s south wall, on the middle of its width, where the point drain was in the middle '
                         'of the floor; a stay at the free corner of the shower glass, east of the ceiling beam, to '
                         'the 8 ft ceiling; a warm light shorter than the niche; the exhaust grille east of the glass '
                         'line, midway between the two east ceiling lights, within 1.5 ft of the shower\'s open end, '
                         'where it was above the tub; a second outlet behind the drawer bay, as far from one basin as '
                         'from the other; room %s as the schedule has it. bl/revision_spec.py or the schedule has it '
                         'differently' % PRIMARY_BATH)
    return [
        'Primary bathroom, nine small refinements built at the owner\'s word ("ok put these optimization into it") '
        'after a design review of the finished room; the seventeenth round\'s layout stays as it is: the vanity, the '
        'toilet\'s place, the tub, the shower, the door, the window and the skylight are where they were. The nine: '
        'a toilet without a tank, the paper on the wall, a towel rail under the window, frosted lower lites in the '
        'window, a stay for the shower\'s glass, a slot drain in the shower, a light in the shower niche, the '
        'exhaust grille over the shower\'s entrance, and a second outlet at the vanity',
        'Toilet, in the same place: a wall-hung bowl now, without a tank. Its centre line is '
        f'{in4(RV.BATH_TOILET_X - bx0)} in from the window wall and from the tub, as it was; the seat is '
        f'{BATH_WC_SEAT_IN} in above the floor, and {fi(nominal(bowl - vz1))} of floor lie before the bowl. The '
        'cistern is inside a low white ledge against the far wall, behind the bowl: '
        f'{fi(lx1 - lx0)} long from the window wall, {in4(lz1 - lz0)} in deep and {in4(RV.BATH_WC_LEDGE_Y)} in high, '
        'with a cap of white stone level with the vanity\'s top, and the flush plate with its two buttons lies on '
        'the cap. The timber shelf is on the wall above the ledge, where it was. The paper roll hangs on a holder on '
        f'the window wall, {in4(py)} in above the floor and {in4(bowl - pz)} in in front of the bowl. Gone: the '
        'floor-standing toilet with its tank, and the floor stand for the paper',
        'Window and towel rail: the window\'s three lower lites are frosted glass now and its three upper lites stay '
        'clear; its frame, its grid bars, its stone sill and its size are as they were, and it is still fixed. On '
        f'the wall under it hangs a {fi(kz1 - kz0)} towel rail in '
        f'brushed nickel, {in4(ky)} in above the floor and {in4(BATH_WIN_SILL_UNDER - ky)} in under the sill, '
        f'beginning {in4(kz0 - vz1)} in south of the vanity\'s front, with two off-white bath towels, each folded in '
        'half lengthwise, side by side over it. The floor before the window stays open. The towel bar on the far '
        'wall with its striped towel and the two robe hooks stay',
        'Shower, four things; its glass panel, tile, niche, mosaic floor, thresholds and rain shower set are as '
        f'they were. A slim stay in brushed nickel, {in4(stay_d)} in thick, holds the glass panel at its free top '
        f'corner: it runs from the top of the glass, {fi(nominal(BATH_GLASS_TOP))} above the floor, straight up to '
        f'the {fi(RV.SUITE_CEILING)} ceiling, {in4(sx0 - BATH_CEILING_BEAM_EAST)} in east of the ceiling beam, and '
        'nothing stands in or across the shower\'s open end. The drain is a slot drain along the foot of the far '
        f'wall, {fi(dlen)} long and {in4(dwid)} in wide, {in4(tile - dz)} in off that wall\'s tile, with a strip of '
        'the floor\'s own mosaic set into its cover between two thin slots; it replaces the square grate in the '
        'middle of the floor, where the mosaic runs through now. A warm light, a '
        f'{fi(nlen)} strip under the head of the niche, lights the niche. The exhaust grille is in the ceiling over '
        f'the shower\'s entrance, {in4(ex - BATH_EXHAUST_HALF - sx0)} in east of the glass line and midway between '
        'the two east ceiling lights; it was above the tub. The four ceiling lights are where they were',
        'Vanity: a second outlet, a white plate lying on its side in the marble upstand between the two basins, its '
        f'middle {to_basin[0]} in from each basin. The cactus on the top stands {BATH_CACTUS_MOVED_IN} in further '
        'east, clear of the plate. The outlet on the window wall at the end of the vanity stays, and the cabinet, '
        'its top, the basins, the taps, the mirrors and the lamps are as they were',
        'What one sees and what stays: the toilet is still in view from the bathroom\'s door, in the far right '
        'corner beyond the tub. It has no tank now, so less of the toilet itself shows from the door; from the '
        'vestibule a sliver of its seat still shows. The low white ledge stands where the tank stood and is larger '
        'than the tank was: it shows from the door and from the vestibule, white on the white wall, and reads as '
        'wall. The slot drain\'s frame and slots take about half as much of the view from the door as the square '
        'grate did. '
        f'What stays: the layout and the room\'s size, {fi(bath["width_ft"])} x {fi(bath["depth_ft"])}; the place '
        'of every fixture, and the size of the vanity, the tub and the shower; the shower\'s glass panel itself; '
        'the shower set, the niche, the ceiling lights, the finishes, the door and the skylight. Every other room '
        'is as it was, and so is every stop and every opening view of the tour',
    ]


# ------------------------------------------------------------------------------------------------ sixteenth round
def bed3_bath_door(doors):
    """Door D05, the Bedroom 3 bathroom's sliding pocket door (sixteenth round), in place: its opening along the
    wall is RV.BED3_BATH_DOOR_X, 2'-6" wide; the relaid plan has RV.BED3_BATH_DOOR_OLD_X, 2'-11 1/4". Only start, end
    and width are written. The door's line (`c`), axis, head and type are the schedule's and are checked against the
    spec; a door that is neither where the relaid plan has it nor where this round puts it stops the tool. Returns
    the row."""
    d = next((x for x in doors if x['id'] == BED3_BATH_DOOR), None)
    if d is None:
        raise SystemExit('measurements.json has no door %s' % BED3_BATH_DOOR)
    (d0, d1), (o0, o1) = RV.BED3_BATH_DOOR_X, RV.BED3_BATH_DOOR_OLD_X
    relaid = abs(d['start'] - o0) <= HOST_TOL and abs(d['end'] - o1) <= HOST_TOL
    done = abs(d['start'] - d0) < SAME and abs(d['end'] - d1) < SAME
    if d['axis'] != RV.BED3_BATH_DOOR_AXIS or abs(d['c'] - RV.BED3_BATH_DOOR_C) > HOST_TOL \
            or abs(d['head'] - RV.BED3_BATH_DOOR_HEAD) > HOST_TOL or 'pocket' not in d['type'].lower() \
            or RV.BED3_BATH_DOOR_POCKET != 'west' or not (relaid or done):
        raise SystemExit('sixteenth round: door %s is %s %.4f, %.4f..%.4f, head %.2f, %r in the schedule; '
                         'bl/revision_spec.py expects a pocket door on %s %.4f, at %.4f..%.4f (the relaid plan) or '
                         '%.4f..%.4f (this round), head %.2f'
                         % (BED3_BATH_DOOR, d['axis'], d['c'], d['start'], d['end'], d['head'], d['type'],
                            RV.BED3_BATH_DOOR_AXIS, RV.BED3_BATH_DOOR_C, o0, o1, d0, d1, RV.BED3_BATH_DOOR_HEAD))
    d.update(start=r4(d0), end=r4(d1), width=r4(d1 - d0))
    return d


def bed3_bath_door_wall(objs):
    """The door wall of the Bedroom 3 bathroom in scene.objects (sixteenth round), IN PLACE: each of the fourteen
    pieces takes the faces RV.bed3_bath_door_wall() gives it (None there: the face stays as the scene has it), as
    bl/revisions.bedroom3_bath_door reshapes the built pieces. Index, name, group and look stay; nothing is appended
    and nothing removed. Before the first piece is touched every face that moves is checked: it stands where the
    relaid plan has it, at the old opening RV.BED3_BATH_DOOR_OLD_X (a wall's end, a jamb, the casing and the leaf's
    edge at the pocket jamb within HOST_TOL; the leaf's far end as much further as the leaf was wider; a skirting's
    end within BED3_BATH_SKIRT_TOL), or where this round puts it (a re-run). Returns the indices."""
    (d0, d1), (o0, o1) = RV.BED3_BATH_DOOR_X, RV.BED3_BATH_DOOR_OLD_X
    rows = RV.bed3_bath_door_wall()
    if set(rows) != set(BED3_BATH_DOOR_WALL):
        raise SystemExit('sixteenth round: bl/revision_spec.py bed3_bath_door_wall() and BED3_BATH_DOOR_WALL do not '
                         'list the same pieces: %s' % sorted(set(rows) ^ set(BED3_BATH_DOOR_WALL)))

    def was(index, face, now):
        """Where a face stood at the old opening: it keeps its distance from its edge of the opening."""
        if index == BED3_BATH_LEAF and face == 'x0':
            return now + (o0 - d0) - ((o1 - o0) - (d1 - d0))
        return now + ((o0 - d0) if abs(now - d0) <= abs(now - d1) else (o1 - d1))
    todo = []
    for index, row in sorted(rows.items()):
        name, group = row[0], BED3_BATH_DOOR_WALL[index]
        if index >= len(objs) or index not in named(objs, name, group):
            raise SystemExit('sixteenth round: scene object %d is not the %s box %r' % (index, group, name))
        old = dict(zip(FACES, box_of(objs[index])))
        faces = {f: v for f, v in zip(FACES, row[1:]) if v is not None}
        tol = BED3_BATH_SKIRT_TOL if index in BED3_BATH_SKIRTINGS else HOST_TOL
        off = ['%s %.4f (the relaid plan %.4f, this round %.4f)' % (f, old[f], was(index, f, v), v)
               for f, v in faces.items()
               if abs(old[f] - v) >= SAME and abs(old[f] - (was(index, f, v) if f[0] == 'x' else v)) > tol]
        if off:
            raise SystemExit('sixteenth round: %d %r is not where bl/revision_spec.py expects it: %s'
                             % (index, name, ', '.join(off)))
        todo.append((index, name, group, faces))
    return [reshape(objs, name, group=group, index=index, **faces) for index, name, group, faces in todo]


def changes_16(doors, rooms):
    """The sixteenth round (2026-12-07) in the owner's terms: the Bedroom 3 bathroom re-arranged so that its open
    door shows the vanity and not the toilet (the owner chose "A: the vanity faces the door" from three drawn
    layouts). From bl/revision_spec.py ("v16", BED3_BATH_*) and the schedule's door D05 and room M09 (`doors`: the
    schedule's doors by id; `rooms`: its rooms). The pan's reach is the kit's as built (BED3_BATH_WC_OUT). What is
    seen of the toilet, and from where, is measured on the built model by rays (tools/render/DESIGN.md, "Sixteenth
    round"): nothing from the bedroom's five stops, the bedroom door, the desk chair and from 3 ft and more in front
    of the bathroom door; 35 % of the pan's width from the pillow nearer the bathroom (none before) and 18 % from the
    other (38 % before), which the third entry tells in plain words. The last entry says what stays."""
    d = doors[BED3_BATH_DOOR]
    room = next(r for r in rooms if r['id'] == BEDROOM_3_BATH)
    (d0, d1), (o0, o1) = RV.BED3_BATH_DOOR_X, RV.BED3_BATH_DOOR_OLD_X
    bx0, bx1, bz0, bz1 = RV.BED3_BATH_CLEAR
    vw = RV.BED3_BATH_VANITY[0]
    east = bx1 - RV.BED3_BATH_TILE_EAST                     # the east wall's finished face
    wc = RV.BED3_BATH_TILE_SOUTH_Z - RV.BED3_BATH_WC_Z      # the toilet's centre line from the door wall's tile
    if abs(d['start'] - d0) > 1e-3 or abs(d['end'] - d1) > 1e-3 or RV.BED3_BATH_DOOR_POCKET != 'west' \
            or not (o0 > d0 and o1 > d1 and o1 - o0 > d1 - d0) or abs(RV.BED3_BATH_VANITY_X - (d0 + d1) / 2) > 1e-6 \
            or not RV.BED3_BATH_WET_X < RV.BED3_BATH_VANITY_X - vw / 2 < RV.BED3_BATH_VANITY_X + vw / 2 < d1 \
            or not bz1 - 2.0 < RV.BED3_BATH_WC_Z < bz1 or not d1 < east - BED3_BATH_WC_OUT \
            or abs(room['bounds_ft'][0] - bx0) > HOST_TOL or abs(room['bounds_ft'][1] - bx1) > HOST_TOL \
            or abs(room['bounds_ft'][2] - bz0) > HOST_TOL or abs(room['bounds_ft'][3] - bz1) > HOST_TOL:
        raise SystemExit('sixteenth round: changes_16() describes a narrower pocket door that slides west and stands '
                         'further west, the vanity on the north wall on the door\'s axis, and the toilet on the east '
                         'wall beside the door, behind the wall east of the door, in room %s as the schedule has it; '
                         'bl/revision_spec.py or the schedule has it differently' % BEDROOM_3_BATH)
    return [
        'Bedroom 3 bathroom, re-arranged so that its open door shows the vanity and not the toilet: "I don\'t think '
        'it\'s a good idea to view the front suite to see the toilet direct in that suite, I mean, bedroom 3, can you '
        'redesign that part?" (the front suite is Bedroom 3 with its bathroom). The vanity now faces the door: the '
        f'same floating vanity, {in8(vw)} in wide, with its walnut front, white top, one basin and black tap, hangs '
        'on the far wall, the north wall (the wall shared with Bedroom 4), centred on the door and '
        f'{in8(RV.BED3_BATH_VANITY_X - vw / 2 - RV.BED3_BATH_WET_X)} in clear of the shower glass, and the same '
        'backlit pill-shaped mirror is centred above it. The black fluted tile is on that wall now, behind the '
        'vanity and the mirror, from the shower to the east wall and from the floor to the ceiling. The two hand '
        'towels and the soap bottle are on the top; the outlet and the towel bar with the bath towel are on the '
        'same wall, east of the vanity. From the bedroom the open door frames the vanity and the lit mirror on the '
        'black wall',
        'Toilet, on the east wall beside the door: the same wall-hung toilet hangs on the east wall (the wall shared '
        'with the closets of Bedroom 3 and Bedroom 4), in the corner beside the door, facing the shower. Its centre '
        f'line is {in8(wc)} in from the door wall, the pan reaches {fi(BED3_BATH_WC_OUT)} out from the wall, and '
        f'{fi(east - BED3_BATH_WC_OUT - RV.BED3_BATH_WET_X)} of floor lie between its front and the line of the '
        'shower glass. Its black flush plate is on the wall above it, and the paper holder is on the door wall, '
        'between the door and the toilet. The east wall, where the black fluted tile was, has the room\'s large '
        'light porcelain tile over its whole length',
        'Door: still a sliding pocket door that slides west into the wall and stands open, '
        f'{fi(d1 - d0)} wide now (it was {fi(o1 - o0)}) and {fi(d["head"])} high as before. Its east edge, the '
        f'right-hand edge seen from the bedroom, stands {in8(o1 - d1)} in further west, and its west edge '
        f'{in8(o0 - d0)} in further west. The wall east of the door is {in8(o1 - d1)} in longer, a plain white wall '
        'with its baseboard run through on the bedroom side and tiled on the bathroom side, and it covers the '
        'toilet: with the door open, nothing of the toilet or its flush plate is seen from the bedroom\'s five '
        'stops in the tour, from the bedroom door, from the chair at the desk, or from 3 ft and more straight in '
        'front of the bathroom door. What the round does not achieve: from the bed the front of the toilet shows at '
        'an angle past the door\'s edge, about a third of its width from the pillow nearer the bathroom, where none '
        'of it showed before, and about a fifth from the other pillow, where more of it showed',
        'What stays: the shower with its glass, niche, rain head, valve and drain, and the shower window; the '
        'vanity, the mirror, the toilet and the fittings, which are the same pieces in new places; the floor, the '
        'ceiling, the exhaust grille and every light; the room\'s four walls and its size, '
        f'{fi(room["width_ft"])} x {fi(room["depth_ft"])}. Bedroom 3, its closet and every other room are as they '
        'were',
    ]


def build_grids(log):
    """{window id: grid} as bl/revisions.white_windows printed it (`grids`) on the `revisions:` line of a build log.
    The sashes of a window the build lists in parts (the bay: W09a, W09b, W09c) are joined in that order."""
    with open(log, encoding='utf-8', errors='replace') as f:
        found = re.search(r"'white_windows': \{.*?'grids': \{(.*?)\}", f.read(), re.S)
    if not found:
        raise SystemExit('%s: no `grids` of white_windows on a `revisions:` line (not a build log, or the revision '
                         'failed)' % log)
    out = {}
    for tag, words in re.findall(r"'([^']+)': '([^']*)'", found.group(1)):
        wid = re.sub(r'(?<=\d)[a-h]$', '', tag)
        cells = re.findall(r'(\d+)x(\d+)', words.split(' lites')[0])
        out[wid] = out.get(wid, ()) + tuple((int(c), int(r)) for c, r in cells)
    return out


def check_grids(log):
    """--check-grids: WINDOW_GRIDS against the grids of a build. Prints the differences; returns the exit code."""
    built = build_grids(log)
    odd = [k for k in sorted(set(built) | set(WINDOW_GRIDS)) if built.get(k) != WINDOW_GRIDS.get(k)]
    for k in odd:
        print('DIFFERENT %s: the build has %s, WINDOW_GRIDS has %s'
              % (k, built.get(k, 'no such window'), WINDOW_GRIDS.get(k, 'no entry')))
    print('window grids: %d in the build log, %d in WINDOW_GRIDS: %s'
          % (len(built), len(WINDOW_GRIDS), 'DIFFERENT. Bring WINDOW_GRIDS in %s in line and run the sequence again'
             % os.path.basename(__file__) if odd else 'the same'))
    return 1 if odd else 0


def laundry_view():
    """The Design window's view of the closet (tools/render/data/hero_cameras.json key LC)."""
    x0, x1, z0, z1 = RV.LAUNDRY_CLEAR
    uw, ud, uh = (inches(v) + '″' for v in (RV.LAUNDRY_UNIT_W, RV.LAUNDRY_UNIT_D, RV.LAUNDRY_UNIT_H))
    return {
        'label': 'Laundry closet',
        'title': 'A stacked washer and dryer off the foyer, next to Bedroom 4.',
        'text': 'The laundry closet is carved out of Bedroom 4\'s north-east corner and opens onto the foyer, on its '
                'west side right next to the bedroom door. A front-load washer with the dryer stacked on top stands '
                f'centred behind a pair of narrow doors in a {ft(RV.LAUNDRY_DOOR_W)} × {ft(RV.LAUNDRY_DOOR_HEAD)} '
                'opening; the doors are hinged on the two jambs and shown wide open against the foyer wall. The closet '
                f'is {ft(z1 - z0)} wide and {ft(x1 - x0)} deep inside, under the {RV.LAUNDRY_CEILING:g} ft ceiling; the '
                'oak floor runs in from the foyer, a recessed outlet box and the dryer vent are on the back wall, and a '
                'flush light sits in the ceiling. Bedroom 4 keeps its overall size and is L-shaped around the closet. '
                f'The units are generic models of a typical stacked pair ({uw} wide, {ud} deep, {uh} high each), not a '
                'selected product: connections, vent route and clearances need to be confirmed for the appliances you '
                'choose.',
        'refs': [],
        'node': LAUNDRY_NODE,
        'opening': LAUNDRY_ROOM,
        'image': f'assets/design/{LAUNDRY_VIEW}.webp',
    }


def update_design(design):
    """Notes about Design views that still carry words of a superseded layout or finish. Nothing in design.json is
    changed and the tool does not write the file (since the nineteenth round the Design sheet's texts are edited by
    hand for every view; the fifth round's laundry_view() is kept above as that round's text)."""
    notes = []
    for key, v in design.get('views', {}).items():
        for words in SUPERSEDED:
            if words in '%s %s' % (v.get('title', ''), v.get('text', '')):
                notes.append('design view %s still says "%s" (a layout or finish the owner replaced): edit '
                             'tools/render/data/design.json' % (key, words))
    return notes


def installed(tour):
    """True when the scene's tour is the sweeps apply_sweeps.py installed (they carry `floor` and `outdoor`), not the
    concept's stops as apply_relayout.py leaves them. Installed sweeps stand where place_sweeps.py put them and
    their panoramas are rendered there: NODE_MOVES and NODES_GONE are for the seeds only."""
    return any('floor' in n or 'outdoor' in n for n in tour.get('nodes', []))


def history():
    """The change lists of rounds 1 to 18, {key: {'date', 'changes'}}, each entry in its own words and numbers as the
    eighteenth round published it. The lists that quote sizes of the schedule read the eighteenth round's rows, which
    are frozen in ROUND18_ROWS; every other number is a constant of bl/revision_spec.py that no round has changed
    since (each changes_N() checks the constants it quotes). The nineteenth round adds its closing sentences
    afterwards (revisions_web_v19.AFTER)."""
    with open(ROUND18_ROWS, encoding='utf-8') as f:
        meas = json.load(f)
    rooms = {r['id']: r for r in meas['rooms']}
    doors = {d['id']: d for d in meas['doors']}
    win = {w['id']: w for w in meas['windows']}
    bed4 = copy.deepcopy(rooms[BEDROOM_4])
    cut = bedroom_4(bed4)
    suite = {i: rooms[i] for i in (SUITE_CLOSET_ROOM, SUITE_VESTIBULE_ROOM, PRIMARY_BEDROOM, PRIMARY_BATH,
                                   BEDROOM_3_BATH)}
    rows = (('2026-11-18', CHANGES), ('2026-11-19', CHANGES_2), ('2026-11-19', CHANGES_3), ('2026-11-19', CHANGES_4),
            ('2026-11-20', changes_5(bed4, cut)), ('2026-11-20', changes_6(suite)), ('2026-11-21', changes_7()),
            (ROUND_8['date'], ROUND_8['changes']), ('2026-11-29', changes_9(suite, doors, win)),
            ('2026-11-30', changes_10(suite, doors, win)), ('2026-11-30', changes_11()), ('2026-12-01', changes_12()),
            (ROUND_13['date'], ROUND_13['changes']), (ROUND_14_DATE, changes_14(doors)),
            (ROUND_15_DATE, changes_15()), (ROUND_16_DATE, changes_16(doors, meas['rooms'])),
            (ROUND_17_DATE, changes_17(suite)), (ROUND_18_DATE, changes_18(suite)))
    return {'owner_changes' if k == 0 else 'owner_changes_%d' % (k + 1): {'date': date, 'changes': list(changes)}
            for k, (date, changes) in enumerate(rows)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--html', help=argparse.SUPPRESS)
    ap.add_argument('--check-grids', metavar='BUILD_LOG',
                    help='compare the window grids of the schedule\'s texts (WINDOW_GRIDS) with the `grids` a build '
                         'printed on its `revisions:` line; writes nothing; exit code 1 when they differ')
    a = ap.parse_args()
    if a.html:
        ap.error('--html is gone: the data lives in tools/render/data/*.json (see tools/web/sitedata.py)')
    if a.check_grids:
        raise SystemExit(check_grids(a.check_grids))
    meas = sitedata.load_measurements()
    scene = sitedata.load_scene()
    cls = sitedata.load_classification()
    with open(CONCEPT_SCENE, encoding='utf-8') as f:
        concept_names = [o['name'] for o in json.load(f)['objects']]
    # rounds 1 to 18: their change lists, in their own words; then the nineteenth round writes the schedule, the
    # scene's boxes, the regions and its own list, and closes the earlier entries it overrides
    lists = history()
    rep = V19.apply(meas, scene, cls, concept_names, lists)
    objs = scene['objects']
    fire = fireplace_objects(objs)      # the concept's fireplace stays in the scene undrawn (seventh round)
    tour = scene.setdefault('tour', {})
    tour['highlights'] = list(HIGHLIGHTS)
    seeds = not installed(tour)         # (never a sweep apply_sweeps.py installed: a re-run leaves the tour alone)
    if seeds:
        gone = set(NODES_GONE)
        tour['nodes'] = [n for n in tour.get('nodes', []) if n.get('id') not in gone]
        tour['edges'] = [e for e in tour.get('edges', []) if not (set(e) & gone)]
        scene['rooms'] = [n for n in scene.get('rooms', []) if n.get('id') not in gone]
        for n in tour['nodes'] + scene['rooms']:
            for key in ('neighbors', 'visible'):
                if isinstance(n.get(key), list):
                    n[key] = [i for i in n[key] if i not in gone]
    # Apply the open suite after the architectural baseline and before computing size labels.
    from study.openbath.web import apply as open_suite
    design = sitedata.load_design()
    open_suite(scene, meas, design, cls)
    labels = size_labels(meas)
    for n in scene['tour']['nodes'] + scene.get('rooms', []):
        if n.get('id') in labels:
            n['size'] = labels[n['id']]
        if n.get('id') in NODE_NAMES:
            n['label'] = n['name'] = NODE_NAMES[n['id']]
        if n.get('id') in NODE_MOVES and seeds:
            x, z = NODE_MOVES[n['id']]
            dx, dz = x - n['p'][0], z - n['p'][2]
            if abs(dx) > 1e-4 or abs(dz) > 1e-4:     # the look point travels with the stop: same yaw and pitch
                n['p'] = [x, n['p'][1], z]
                if len(n.get('look') or []) == 3:
                    n['look'] = [n['look'][0] + dx, n['look'][1], n['look'][2] + dz]
    notes = update_design(design)
    sitedata.save_design(design)
    for name, changed in (('measurements', sitedata.save_measurements(meas)), ('scene', sitedata.save_scene(scene)),
                          ('classification', sitedata.save_classification(cls))):
        print('updated' if changed else 'unchanged', sitedata.rel(sitedata.path(name)))
    dr = scene['design_revision']
    o = rep['objects']
    print('nineteenth round: schedule %d rooms, %d doors, %d windows and skylights (%s), %d spaces; retired %s'
          % (len(meas['rooms']), len(meas['doors']), len(meas['windows']),
             ' '.join(w['id'] for w in meas['windows']), len(meas['spaces']),
             ' '.join(t for group in meas['retired'].values() for t in sorted(group))))
    print('               built shell %s (%d objects): %d wall pieces, %d leaves and panels; %d points of the '
          'schedules of bl/revision_spec.py tested on it' % (rep['shell']['blend'], rep['shell']['objects'],
                                                           len(rep['shell']['walls']), len(rep['shell']['leaves']),
                                                           rep['points']))
    print('               scene objects: %d in place, %d marked removed, %d door leaves with the vehicle door, '
          '%d floor and ceiling slabs, %d appended (%d..%d), %d prism meshes, %d meshes of built pieces that are '
          'not prisms (%s); %d leaves renamed in place (%s); %d objects'
          % (len(o['in place']), len(o['removed']), len(o['leaves']), len(o['slabs']), len(o['appended']),
             o['appended'][0], o['appended'][-1], len(o['mesh']), len(o['built mesh']),
             ' '.join(str(i) for i in o['built mesh']), len(o['renamed']), ' '.join(str(i) for i in o['renamed']),
             len(objs)))
    print('               removed: %s' % ' '.join(str(i) for i in o['removed']))
    print('               twentieth round: the nineteenth round\'s appended objects keep their indices; %d of them, '
          'pieces the build no longer has, are marked removed (%s); new pieces appended after them: %s'
          % (len(o['gone']), ' '.join(str(i) for i in o['gone']) or 'none',
             ' '.join('%d %r' % (i, objs[i]['name']) for i in o['new']) or 'none'))
    print('               written to the wall\'s full height, below a recess: %s' % '; '.join(o['recess']))
    print('               regions: %s' % ', '.join('%s x %.3f..%.3f z %.3f..%.3f' % (k, *b)
                                                   for k, b in rep['regions'].items()))
    print('               seeds %s; gone %s; reel %s%s'
          % (', '.join('%s (%.3f, %.3f)' % (k, *NODE_MOVES[k]) for k in NODE_MOVES), ' '.join(NODES_GONE),
             ' '.join(HIGHLIGHTS), '' if seeds else ' (the tour is installed: its stops are left where they stand)'))
    print('               change lists: %s' % ', '.join(
        'round %s (%d)' % (k.replace('owner_changes', '').lstrip('_') or '1', len(v['changes']))
        for k, v in dr.items() if k.startswith('owner_changes')))
    print('               the concept\'s fireplace, scene objects %s (%d), stays in the scene: groups %s, which the '
          'plan drawing and the site data do not read'
          % ('%d..%d' % (fire[0], fire[-1]) if fire else 'none', len(fire),
             ' / '.join(sorted({objs[i].get('group') for i in fire})) or '-'))
    for line in notes:
        print('note:', line)


if __name__ == '__main__':
    main()
