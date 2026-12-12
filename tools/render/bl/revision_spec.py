"""Owner's design changes: plan positions shared by bl/revisions.py (Blender) and
apply_revisions_web.py (web data). SCENE feet on the architect's plan (x west->east, z rear->street)."""

# v9 skylights (tenth round, 2026-11-30): the owner's marked plan sizes/newOptionB.jpg shows exactly three skylights
# (primary bath, dining area, foyer) and erases every other one. bl/skylights.py builds them (called by
# bl/revisions.kitchen_skylight, foyer_skylights, primary_bath_skylight); a skylight that is not cut leaves its
# ceiling and roof whole. Clear wells in plan, (x0, x1, z0, z1):
# 7. kitchen skylight over the sink / dishwasher run (first round, W16, 3'-6" x 4'-0"): REMOVED. None = no skylight.
KITCHEN_SKY = None                               # v9 skylights (was (34.9, 38.4, 23.6, 27.6))
KITCHEN_SKY_OLD = (34.9, 38.4, 23.6, 27.6)       # v9 skylights: where W16 was until the ninth release
# The well of W16 had displaced two of the kitchen zone's cans (east aisle and sink run; they stand at plan
# (35.15, 26.10) and (38.08, 23.83)). True keeps them out (the kitchen's lights are then exactly those of the ninth
# release); False lets the zone's two cans come back into the closed ceiling. (v9 repair: this comment brought in
# line with the value below; the final build has the two cans.)
KITCHEN_SKY_OLD_CANS_OUT = False                 # v9 skylights; orchestrator: the two cans the old sink skylight had displaced come back, so the closed ceiling over the sink run is lit like the rest of the kitchen
# the dining skylight, 6'-0" x 4'-0", north of the island on the east plane of the main hip: ADDED
DINING_SKY = (27.67, 33.67, 14.15, 18.15)        # v9 skylights
# the two cans of the open strip that stood in its footprint (plan (29.18, 17.40) and (33.03, 17.40)) are re-laid on
# this row, south of the well, each in its own column of the living room's grid: the row of the can by the east
# wall, (37.04, 19.57)
DINING_SKY_CAN_ROW_Z = 19.571                    # v9 skylights
# 3. foyer: ONE skylight, 2'-0" x 4'-0", on the entry roof's east slope (the ridge runs down the middle of the foyer,
#    x 18.35, through the place the owner drew, so the unit sits 1'-4" east of it). The first round's two (W18 over
#    the hall end, W19 in the vaulted entry) are REMOVED.
FOYER_SKY = [(18.75, 20.75, 35.8, 39.8)]         # v9 skylights (was the two of FOYER_SKY_OLD)
FOYER_SKY_OLD = [(18.75, 20.75, 31.4, 34.4), (18.75, 20.75, 41.9, 44.7)]     # v9 skylights: W18, W19
# the foyer's slot diffuser (z 36.58..36.80, across the ceiling) crossed the new well: its centre line moves here, on
# the ceiling's centre line between the smoke detector and the middle can, 1.77 ft north of the well's rim
FOYER_DIFFUSER_Z = 33.80                         # v9 skylights
# v9 repair (reviewers' findings P3 / L1): the foyer can beside the new well, `can 17.4,38.8` at plan (18.33, 38.64)
# on the ceiling's centre line, stood with its trim 1 5/8 in from the well's ceiling hole: no can housing fits
# against a well's framing, and it read crowded from every foyer view. A can whose trim is nearer to the hole than
# FOYER_SKY_CAN_CLEAR moves FOYER_SKY_CAN_SHIFT_W west (6 in: its trim then ends 7 5/8 in from the hole). It cannot
# stay on the centre line: that line runs 0.30 ft from the hole along the well's whole length, and south of the well
# the vault begins. Lamp, lens and trim are moved, nothing else. FOYER_SKY_CAN_CLEAR = None leaves the can where it was.
FOYER_SKY_CAN_CLEAR = 0.5                        # v9 repair
FOYER_SKY_CAN_SHIFT_W = 0.5                      # v9 repair
# 1. Bedroom 4 (office) flat ceiling: west wall centre .. foyer-side wall centre, north .. south wall centre
OFFICE_CEILING = (0.0, 15.265, 28.54, 36.90)
# 4. primary bedroom sliding door (the old window W01 opening)
SLIDER_X = (2.45, 9.10)
SLIDER_HEAD = 7.0
# 6. primary bathroom window W13. Sixth round (2026-11-20): at the architect's position (sheet SKA002: 3'-0" wide,
#    read off the 300 dpi sheet as z 22.89..25.89), with a mullion on the shower's south glass line (BATH_WIN_MULLION_Z):
#    the north lite is inside the shower, the south lite in the room. (Rounds one to five: z 22.85..24.85, between a
#    vanity on the north wall and a shower in the south-west corner, the layout the owner replaced.)
#    v8 bath (ninth round, 2026-11-29, the owner: "use the design in the optionB pdf"): Option B (sizes/optionB.pdf, sheet
#    SKA005 / SKA006) draws ONE window in the primary bath's west wall, over the freestanding tub and centred on it:
#    4'-0" wide x 3'-0" high, sill 4'-0", head 7'-0", one fixed lite. Sheet z 19.591..23.591; in the model's frame, where
#    the bath's partitions are 0.36 ft, 0.113 less (DESIGN_V8 / DELTA 1.1). The sixth round's tall window
#    (z 22.89..25.89, 2'-0" sill to the ceiling, mullion on the old shower's glass line, transom at 6 ft) is closed.
#    v9 bath (tenth round, 2026-11-30, the owner's hand-marked plan sizes/newOptionB.jpg): the same 4'-0" x 3'-0" unit
#    (sill 4'-0", head 7'-0", one fixed lite, white with grid bars) stands 1'-4 1/2" further south, z 20.85..24.85: clear
#    of the vanity, which is on the north wall now, and beside the new skylight. The wall is whole where it stood.
#    v18 bath (eighteenth round, 2026-12-09): the same unit in the same place. Its glass is two pieces in the one sash,
#    meeting on the middle grid bar: the three upper lites clear, the three lower lites frosted (BATH_WIN_GLASS).
BATH_WIN_Z = (20.85, 24.85)               # v9 bath (ninth round: 19.478, 23.478; sixth round: 22.89, 25.89)
BATH_WIN_Y = (4.0, 7.0)                   # v8 bath: sill, head of the opening
BATH_WIN_GLASS = ('glass_clear', 'glass_frosted')     # v18 bath: the glass of the upper lites, of the lower lites (bl/materials.py keys; until the seventeenth round ONE pane of clear glass)
BATH_WIN_OLD_Z = (22.89, 25.89)           # v8 bath: the sixth round's opening, for the web data (W13 as it was)
BATH_WIN_V8_Z = (19.478, 23.478)          # v9 bath: the ninth round's opening (W13 as it stood until this round)
# owner's change 2026-11-19 (third round): Bedroom 2's rear window and the primary bath window no longer run to the
# floor; both stop at a 2'-0" sill and keep their heads at the 8 ft ceiling
TALL_SILL = 2.0
# the concept bath window opening the shell builds (sill 5'-0", head 7'-0"); bl/revisions.bath_window removes it.
# (Until the fifth round the bath's wall finish was built around this hole and re-cut; since the sixth round the room
# is fitted out after the warp, straight around BATH_WIN_Z, and nothing reads this number any more.)
BATH_OLD_HOLE_Y = (5.0, 7.0)
# owner's change 2026-11-19: a skylight "over the shower", 2'-0" x 2'-6" (W20). Sixth round: it moves with the shower
# into the north-west corner (BATH_SHOWER), on the single west roof plane of the bedroom wing, clear of the rain head
# (x <= 1.70) and of the shower's glass. (Rounds two to five: x 2.7..4.7, z 25.55..28.05, over the old shower.)
# v8 bath (ninth round): Option B draws no skylight in the primary bath, and the owner said "use the design in the
# optionB pdf": W20 is REMOVED. bl/revisions.primary_bath_skylight cuts nothing, so the shell's ceiling and the west
# roof plane stay whole. None = no skylight; PRIMARY_BATH_SKY_OLD is where it was until the eighth release.
# v9 skylights (tenth round): the owner draws a skylight in the primary bath again, 2'-0" x 3'-6", beside the west
# window and 6 in in from the wall face (the roof is only 6 1/2 in above the ceiling at the wall). ADDED.
PRIMARY_BATH_SKY = (0.725, 2.725, 21.05, 24.55)  # v9 skylights (ninth round: None; until then (2.2, 4.2, 21.5, 24.0))
PRIMARY_BATH_SKY_OLD = (2.2, 4.2, 21.5, 24.0)      # v8 bath

# ---------------------------------------------------------------------------------------------------------------------
# Sixth round (2026-11-20), the owner: "Refer to the sizes and floor plans for the primary bedroom, bathroom and the
# walk in closet to make it more accurate", and, asked directly: "follow the sheet (shower north-west, toilet
# south-west, double vanity on the south wall, door at the east end of the north wall; skylight moves with the shower;
# west window to the sheet's position, 3 ft wide)". The primary bath (room M03, sweep A0) on sheet SKA002, read off the
# 300 dpi sheet (75 px per foot in the suite crop). Until the fifth round the room was mirrored north-south (vanity on
# the north wall, shower in the south-west corner, door D08 0.98 ft further west).
# bl/revisions.py (bath_door, bath_window, primary_bath_skylight, primary_bath_fit_out) and
# bl/zones/baths_primary.py read these numbers; the web data (apply_revisions_web.py) should read them too.
# v8 bath (ninth round, Option B): the room grows 2'-3" north, to the new closet / bath wall (z 18.585 / 18.945, built
# by the suite's revision): 9'-6" x 9'-5". (Sixth to eighth release: z0 21.195, 9'-6" x 7'-2".)
PRIMARY_BATH_CLEAR = (0.225, 9.725, 18.945, 28.362)   # x0, x1, z0, z1 between the wall faces: 9'-6" x 9'-5"   (v8 bath)
# v8 integrate: NOT BUILT ANY MORE. PRIMARY_BATH_NORTH_WALL_Z, BATH_DOOR_*, BATH_NICHE and bath_door_leaf() below
# describe the sixth round's bath wall, its hinged door from the vestibule and the niche in that wall. Since the ninth
# round the bath's north wall is SUITE_BATH_WALL_Z (18.585 / 18.945), its only door is the pocket door SUITE_BATH_DOOR_*,
# and the niche is BATH_SHOWER_NICHE in the west wall; nothing under bl/ reads these names. They stay only because
# apply_revisions_web.py still imports them: the data stage should switch it to the SUITE_* names and then delete them.
PRIMARY_BATH_NORTH_WALL_Z = (20.835, 21.195)          # the wall the door is in: vestibule / closet face, bath face
# door D08: the opening in the north wall, hinged on the EAST jamb, swinging into the bath, shown open at 90 degrees
# against the east wall. (The shell builds the concept opening at x 5.914..8.516.)
BATH_DOOR_X = (6.89, 9.45)                # west jamb, east jamb: 2'-6 3/4"
BATH_DOOR_OLD_X = (5.914, 8.516)          # the opening as the shell builds it (bl/revisions.bath_door checks it)
BATH_DOOR_HEAD = 6.67
BATH_DOOR_AXIS = 'x'                      # the opening runs along x in the wall z = BATH_DOOR_C
BATH_DOOR_C = (PRIMARY_BATH_NORTH_WALL_Z[0] + PRIMARY_BATH_NORTH_WALL_Z[1]) / 2      # the wall's centre line, z 21.015
BATH_DOOR_HINGE = 'east'
BATH_DOOR_SWING = 'south'                 # into the bath
BATH_DOOR_OPEN_DEG = 90.0                 # 0 = closed, 90 = square to the wall = parallel to the east wall
BATH_DOOR_LINER = 0.03                    # painted jamb liner: this far into the opening (and into the wall) on each side
BATH_DOOR_LINER_PROUD = (0.035, 0.085)    # liners / head trim proud of the wall: vestibule face (the house's casing), bath
#                                           face (in front of the bath's 0.065 ft wainscot and its plaster)
BATH_DOOR_HINGE_GAP = 0.01
BATH_DOOR_HINGE_PIN = 0.012
BATH_DOOR_LEAF_W = BATH_DOOR_X[1] - BATH_DOOR_X[0] - 2 * BATH_DOOR_LINER - 2 * BATH_DOOR_HINGE_GAP     # 2.48: a 2'-6" leaf
BATH_DOOR_LEAF_T = 0.115                  # 1 3/8" flush slab like the other interior doors
BATH_DOOR_LEAF_Y = (0.045, 6.625)         # as the shell's leaf: clear of the bath's tile floor (y 0.028) and the saddle
BATH_DOOR_HINGE_Y = (0.75, 3.30, 5.85)
BATH_DOOR_LEVER = (0.23, 3.0)             # lever handle: inset from the free edge, height
BATH_DOOR_SADDLE_Y = 0.04                 # oak saddle across the opening (the bath's tile floor is 0.028 above the oak)
# shower in the north-west corner, 5'-0" x 3'-0": x0, x1 (centre line of the east glass), z0, z1 (centre line of the
# south glass = the window mullion)
BATH_SHOWER_OLD = (0.225, 5.225, 21.195, 24.21)       # v8 bath: where it was (sixth to eighth release)
# ---- v8 bath (ninth round, 2026-11-29): the primary bath as Option B draws it (sheet SKA005; DESIGN_V8, DELTA 1.6).
# Build numbers: x as on the sheet, z = sheet z - 0.113. Everything below this line up to FOYER_CORNER_INFILL is read
# by bl/revisions.py (bath_window, primary_bath_fit_out) and bl/zones/baths_primary.py.
# shower 3'-0" x 4'-0" in the SOUTH-west corner: x0 (west wall), x1 (centre line of the east glass), z0 (centre line of
# the north glass), z1 (south wall). Frameless glass on its north and east sides, the door in the east side.
# v9 bath (tenth round, 2026-11-30): the owner's hand-marked plan sizes/newOptionB.jpg (DESIGN_V9; every number from
# the reconciled reading newB/READING.md, section 2.5). The room keeps its walls (9'-6" x 9'-5") and is re-laid:
# double vanity, stone and wall beam on the NORTH wall; an open linen niche in the east wall (the former hall closet);
# toilet on the east wall; shower 5'-0" x 3'-0" in the south-west corner along the south wall; a compact freestanding
# tub in the south-east corner; window 1'-4 1/2" further south; a skylight beside it (the skylights' revision); the
# door, hinged, from the vestibule at the east end of the north wall (the suite's revision).
# shower 5'-0" x 3'-0" in the SOUTH-west corner, its long side on the south wall: x0 (west wall), x1 (centre line of the
# east glass), z0 (centre line of the north glass), z1 (south wall). Frameless glass on its north side (the door, hinged
# on the west wall, and a fixed panel) and on its east side (one fixed panel).
# v10 bath (eleventh round, 2026-11-30 afternoon; DESIGN_V10): the owner: "when we enter the primary bath, the left
# most one is shower, the right most one is bath tub, and in between we have toilet ... put the shower and the bathtub
# vertically". Standing in the doorway facing the south wall: the shower on the left (EAST), the toilet in the middle,
# the tub on the right (WEST, by the window); shower and tub lengthwise (north-south). Only these three fixtures and
# what hangs on them move; the room, the door, the vanity wall, the linen niche, the window and the skylight stay.
# shower 3'-0" x 5'-0" in the SOUTH-EAST corner, its long side on the east wall: x0 (centre line of the WEST glass),
# x1 (east wall), z0 (centre line of the north glass), z1 (south wall). Frameless glass on its west side (one fixed
# panel) and on its north side (a short fixed strip at the corner and the door, hinged on the east wall's tile).
# v12 bath (twelfth round, 2026-12-01; DESIGN_V12), the owner: "when we enter the primary bath, the double sink is
# vertically there ... right next to the wall shared with the shared bathroom. On the right hand side, there is the
# toilet ... next to the wall shared with the walkin closet. The shower and the bathtub are next to the wall with the
# window." The same pieces, re-arranged inside the same room: the double vanity (with stone, beam, mirrors, lamps) on
# the EAST wall running north-south, the toilet on the NORTH wall west of the door, the tub under the window on the
# WEST wall, the shower in the SOUTH-WEST corner. The room, its door, the linen niche, the window and the skylight stay.
# shower 4'-0" x 3'-0" in the SOUTH-WEST corner, its long side on the south wall: x0 (west wall), x1 (centre line of
# the EAST glass), z0 (centre line of the north glass), z1 (south wall): the meaning of the ninth and tenth rounds
# again (in the eleventh round x0 was the west glass and x1 the east wall). Frameless glass on its north side (one
# fixed panel from a channel on the west wall's tile) and on its east side (a short fixed strip at the glass corner
# and the 2'-4" door, hinged on the south wall's tile, opening out east).
# v17 bath (seventeenth round, 2026-12-08; DESIGN_V17), the owner: "when we enter the primary bathroom, the right hand
# side we have sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all placed
# vertically. The toilet is close to the window, the tub is in between, and we can see the shower directly from the
# door". The same pieces, re-arranged inside the same room: the double vanity (with stone, beam, mirrors, lamps) on
# the NORTH wall (the closet wall) west of the door, as in the tenth and eleventh rounds; on the SOUTH wall a row,
# each piece lengthwise north-south: the toilet at the west end by the window wall, the tub in the middle, a WALK-IN
# shower in the south-east corner straight ahead of the door. This is the eleventh round's row with the toilet and
# the tub changed over and the shower's north side open. The room, its door, the linen niche, the window, the
# skylight and the ceiling lights stay.
# shower 3'-0" x 5'-0" in the SOUTH-EAST corner, its long side on the east wall: x0 (centre line of the WEST glass),
# x1 (east wall), z0 (the line of its OPEN north end: the middle of the threshold across it), z1 (south wall): the
# eleventh round's meaning and numbers. ONE fixed frameless glass panel on its west side, from a channel on the
# south wall's tile to z0, where its free polished edge stands; no door, no glass and no hardware across the north
# end, which faces the room's door.
# v18 bath (eighteenth round, 2026-12-09; DESIGN_V18), the owner, of the refinements offered on paper: "ok put these
# optimization into it" (seven, the fan and the outlet; for the window "Frosted lower panes"). NINE fittings and
# fixtures in the seventeenth round's layout, which does not move: a stay from the shower glass's free top corner to
# the ceiling (BATH_GLASS_STAY); a wall-hung toilet on a low ledge that holds the cistern, in place of the toilet with
# a tank (BATH_WC_LEDGE, BATH_WC_LEDGE_Y, BATH_WC_LEDGE_CAP, BATH_FLUSH_PLATE, BATH_WC_FRONT_Z); the paper on a wall
# holder in place of the floor stand (BATH_PAPER); a towel rail with two folded towels under the window
# (BATH_TOWEL_RAIL); the window's three lower lites in frosted glass (BATH_WIN_GLASS above); a tile-in slot drain along
# the foot of the shower's back wall in place of the square grate (BATH_SHOWER_DRAIN, BATH_SHOWER_DRAIN_SIZE); a warm
# light under the head of the shower niche (BATH_NICHE_LIGHT); the fan grille over the shower's entrance
# (BATH_EXHAUST); a second outlet in the vanity's marble upstand (BATH_VANITY_OUTLET_X). Each constant stands below
# with its piece. The glass panel, the set, the tile, the niche, the mosaic and the thresholds are as they were.
BATH_SHOWER = (6.725, 9.725, 23.362, 28.362)          # v17 bath (twelfth to sixteenth round: 0.225, 4.225, 25.362, 28.362)
BATH_SHOWER_V12 = (0.225, 4.225, 25.362, 28.362)      # v17 bath: where it stood from the twelfth to the sixteenth round (x0 = the west wall, x1 = its east glass)
BATH_SHOWER_V10 = (6.725, 9.725, 23.362, 28.362)      # v12 bath: where it stood in the eleventh round (x0 = its west glass, x1 = the east wall)
BATH_SHOWER_V9 = (0.225, 5.225, 25.362, 28.362)       # v10 bath: where it stood in the tenth round (x1 = its east glass)
BATH_SHOWER_V8 = (0.225, 3.225, 24.362, 28.362)       # v9 bath: where it stood in the ninth round
BATH_SHOWER_DOOR_W = 2.333                            # v17 bath: NOT BUILT ANY MORE (the walk-in shower has no door; nothing under bl/ reads it). The glass door's width, 2'-4", of the eleventh round (in the north side) and of the twelfth to sixteenth rounds (in the east side), kept for their change-list texts
BATH_SHOWER_DRAIN = (8.225, 28.047)                   # v18 bath: the drain (x, z): the middle of the LINEAR drain along the foot of the south (niche) wall, on the middle of the 3 ft width, its centre line 3 in off that wall's tile face (z 28.297), 4.69 ft from the open end (seventeenth round: a square point drain at 8.225, 26.50, under the rain head; twelfth to sixteenth round: 2.225, 26.862; eleventh round: 8.225, 25.862)
BATH_SHOWER_DRAIN_SIZE = (2.667, 0.229)               # v18 bath: the linear drain's length along the wall, 2'-8" (x 6.892..9.558), and its width over all, 2 3/4 in. Its cover is tile-in: a strip of the floor's mosaic between two thin dark slots in a slim nickel frame, flush with the floor
BATH_SHOWER_DRAIN_V17 = (8.225, 26.50)                # v18 bath: where the seventeenth round's square point drain was (x, z), under the rain head
BATH_SHOWER_DRAIN_V12 = (2.225, 26.862)               # v17 bath: where it was from the twelfth to the sixteenth round
BATH_SHOWER_SET_Z = 26.50                             # v18 bath: the z of the exposed set on the east wall (its riser and the rain head) and of that wall's one tile joint, 3.14 ft from the open end. Until the seventeenth round bl/zones/baths_primary.py took it from the point drain under the rain head (BATH_SHOWER_DRAIN[1]); the set and the tile did not move
BATH_GLASS_STAY = (0.058, 0.0625)                     # v18 bath: the round nickel stay that holds the west glass at its free top corner, from the glass's top edge (y 6.60) straight up to the ceiling: how far its axis stands from the glass's free north edge (z 23.362 + 0.058 = 23.42, on the glass line x 6.725), its thickness (3/4 in). A small clamp on the glass, a small rose at the ceiling; nothing to a wall, nothing across the open end
# recessed niche in the shower's WEST wall (the outer wall, 0.45 thick): z0, z1, y0, y1, depth into the wall from its
# bath face; centred on the shower's 4 ft, its sill on a tile joint (two 24 in courses above the floor).
# (BATH_NICHE below is the sixth round's niche in the old north wall; bl/revisions.bath_door, which read it, is gone.)   v8 integrate
# v10 bath: the niche is in the shower's SOUTH wall now (the wall to Bedroom 4, 0.36 thick), centred on the shower's
# 3 ft: x0, x1, y0, y1, depth into the wall from its bath face. BATH_SHOWER_NICHE_WALL names the wall; with 'south'
# bl/revisions.bath_window leaves the west wall whole and bl/zones/baths_primary.py cuts the recess.
# v12 bath: the niche is in the shower's WEST wall again (the outer wall), at the tenth round's place, centred on the
# shower's 3 ft: z0, z1, y0, y1, depth (the tuple's first two numbers are z again; in the eleventh round they were x).
# With 'west' bl/revisions.bath_window cuts the recess and the south wall stays whole.
# v17 bath: the niche is in the shower's SOUTH wall again (the wall to Bedroom 4), at the eleventh round's place,
# centred on the shower's 3 ft and facing the room's door: x0, x1, y0, y1, depth (the tuple's first two numbers are x
# again). With 'south' bl/revisions.bath_window left the west wall whole and
# bl/zones/baths_primary._niche_recess cut the recess.
# v19 bath: these four names are the eighteenth round's and are not built from any more. The niche is in the west
# wall, at the twelfth round's place: V19_BATH_SHOWER_NICHE and V19_BATH_SHOWER_NICHE_WALL below;
# bl/revisions.bath_window cuts the recess, and nothing cuts the south wall.
BATH_SHOWER_NICHE = (7.525, 8.925, 4.03, 5.23, 0.25)           # v17 bath (twelfth to sixteenth round, west wall: z 26.162..27.562)
BATH_SHOWER_NICHE_WALL = 'south'                                # v17 bath (twelfth to sixteenth round: 'west'; eleventh: 'south')
BATH_NICHE_LIGHT = (1.333, 3500, 0.5)                           # v18 bath: the warm LED strip tucked under the niche's head: its length (1'-4", centred on the niche), its colour in kelvin (the house's LED accents), the watts of the one area lamp that stands for it (light only: no tape is modelled, the lamp shows neither to the camera nor in reflections)
BATH_SHOWER_NICHE_V12 = (26.162, 27.562, 4.03, 5.23, 0.25)      # v17 bath: the twelfth to sixteenth rounds' niche in the west wall (z0, z1, ...)
BATH_SHOWER_NICHE_V12_WALL = 'west'                             # v17 bath: ... and its wall then
BATH_SHOWER_NICHE_V10 = (7.525, 8.925, 4.03, 5.23, 0.25)        # v12 bath: the eleventh round's niche in the south wall (x0, x1, ...)
BATH_SHOWER_NICHE_V9 = (26.162, 27.562, 4.03, 5.23, 0.25)       # v10 bath: the tenth round's niche in the west wall (z0, z1, ...)
# freestanding tub, a rounded oval 2'-7" x 4'-10" in the north-west corner, long axis north-south, 1 in off the west
# wall and 1 3/8 in off the north wall, under the window: x0, x1, z0, z1 of its outline at the rim
# v9 bath: a COMPACT freestanding soaking tub, a rounded oval 4'-0" x 2'-4", in the SOUTH-east corner, long axis
# east-west, 3 in off the shower's east glass and the east wall, 4 in off the south wall (the ninth round's 2'-7" x
# 4'-10" tub under the window is not built any more).
# v10 bath: the FULL-SIZE freestanding tub again (the ninth round's rounded oval, 2'-7" x 4'-10", 23 in to the rim),
# in the SOUTH-WEST corner, long axis north-south, 1 in off the west wall and the south wall, under the south part of
# the window (the tenth round's compact 4'-0" x 2'-4" tub in the south-east corner is not built any more).
# v12 bath: the same full-size tub along the WEST wall under the window and the skylight, long axis north-south,
# 1 in off the west wall, centred between the north wall (18.945) and the shower's north glass (25.362).
# v17 bath: the same full-size tub in the MIDDLE of the south wall's row, long axis north-south, 1 in off the south
# wall, between the toilet (its centre line 18 in west of the tub's box) and the shower (10 7/8 in clear of its glass).
BATH_TUB = (3.225, 5.802, 23.445, 28.278)             # v17 bath (twelfth to sixteenth round: 0.302, 2.879, 19.737, 24.570)
BATH_TUB_V12 = (0.302, 2.879, 19.737, 24.570)         # v17 bath: where it stood from the twelfth to the sixteenth round (under the window)
BATH_TUB_V10 = (0.302, 2.879, 23.445, 28.278)         # v12 bath: where it stood in the eleventh round
BATH_TUB_V9 = (5.475, 9.475, 25.695, 28.028)          # v10 bath: where the tenth round's compact tub stood
BATH_TUB_V8 = (0.302, 2.879, 19.062, 23.895)          # v9 bath: where the ninth round's tub stood
BATH_TUB_AXIS = 'z'                                   # v10 bath: its long axis (tenth round: 'x')
BATH_TUB_RIM_Y = 23.0 / 12.0                          # v10 bath: 23 in to the rim, the ninth round's tub (tenth round: 24 in)
BATH_TUB_BASIN = (3.667, 5.359, 24.532, 27.191)       # v17 bath: the flat bottom's oval (drain at its centre), moved with the tub (twelfth to sixteenth round: 0.744, 2.436, 20.824, 23.483)
# floor-standing filler on the room (north) side of the tub, at mid-length: (x, z) of its column; the spout reaches
# south over the rim. (Ninth round: east of the tub under the window, 3.11, 21.4785.)
# v10 bath: on the tub's EAST (room) side, 0.23 ft off the rim, 0.86 ft north of mid-length: north of the toilet's
# clear floor space, the spout reaching west over the rim.
# v12 bath: on the tub's EAST (room) side, 0.23 ft off the rim, 0.85 ft SOUTH of mid-length: outside the toilet's
# clear floor space (x 3.30..6.30, z to 23.02) and north of the way to the shower door; the spout reaches west.
# v17 bath: on the tub's EAST side near its north end, in the space between the rim and the shower's glass, where it
# is reached from the floor north of the tub: 0.23 ft off the rim (as it has stood since the eleventh round), 0.88 ft
# from the glass; the spout reaches west over the rim.
BATH_TUB_FILLER = (5.83, 24.25)                       # v17 bath (twelfth to sixteenth round: 3.07, 23.0)
BATH_TUB_FILLER_V12 = (3.07, 23.0)                    # v17 bath: where it stood from the twelfth to the sixteenth round
# v9 bath: the bath's door is a hinged door from the vestibule in the north wall, clear opening x 6.925..9.425, hinged
# on the west jamb and swinging north into the vestibule. The door, its frame and the wall are the suite's revision
# (their constants govern the door); this is the opening as DESIGN_V9 gives it, around which the bath's stone, tile
# base and switch are laid out. BATH_FIT_DOOR_FRAME = the outer edges of its jamb liners as the house builds them
# (0.03 ft each side): the stone stops at the west one. (Ninth round: a pocket door from the closet, x 5.022..7.522,
# BATH_OPTB_DOOR_X / BATH_OPTB_POCKET_X: removed.)
BATH_FIT_DOOR_X = (6.925, 9.425)                      # v9 bath
BATH_FIT_DOOR_FRAME = (6.895, 9.455)                  # v9 bath
BATH_FIT_DOOR_HEAD = 6.67                             # v9 bath: 6'-8"
# v9 bath: the open linen niche in the bath's east wall, the former hall closet (the owner's "}" mark): x0 (the east
# wall's bath face), x1 (the hall wall's west face), z0 (the bath's north wall), z1 (the shared bath's north wall):
# 1'-7" deep x 1'-10 11/16" wide, open front, head 6'-8", white, the hall closet's four shelves, the bath's floor and
# tile base carried in. bl/revisions.primary_bath_fit_out takes the stretch z0..z1 out of the bath's east wall.
BATH_LINEN_NICHE = (9.725, 11.308, 18.945, 20.835)    # v9 bath
BATH_LINEN_NICHE_HEAD = 6.67                          # v9 bath
BATH_LINEN_SHELVES_Y = (1.45, 2.85, 4.25, 5.65)       # v9 bath: shelf tops less 0.06 (the hall closet's four)
# v9 bath: the well of the bath's new skylight (the skylights' revision builds it: PRIMARY_BATH_SKY), repeated here so
# the bath's ceiling lights and exhaust can be laid out clear of it: no light within BATH_LIGHT_CLEAR of the well.
BATH_SKY_WELL = (0.725, 2.725, 21.05, 24.55)          # v9 bath: x0, x1, z0, z1
BATH_LIGHT_CLEAR = 1.0                                # v9 bath
# v12 bath: the south-west can stood on the new shower's east glass line (x 4.225): it moves 0.93 ft west, into the
# shower (east of the rain head); the fan grille moves from the east row (now over the floor before the vanity) to
# the west row, between the toilet and the shower. The other three cans stay.
# v17 bath: nothing on the ceiling moves. The third can stands over the floor between the toilet and the tub, the
# fourth inside the walk-in shower 0.855 ft east of its glass line, the grille over the tub between the toilet and
# the shower.
# v18 bath: the fan grille goes back over the shower's entrance: on the shower's side of the ceiling beam (x 5.631..
# 6.132), in line with the two east cans and midway between them, 0.465 ft east of the glass line (the tenth and
# eleventh rounds' place). The four cans stay.
BATH_CANS = ((4.18, 22.2), (7.58, 22.2), (3.25, 26.86), (7.58, 26.86))    # v12 bath: the four cans (x, z) (tenth / eleventh round: the third at 4.18, 26.86)
BATH_EXHAUST = (7.58, 24.53)                          # v18 bath: the fan grille (twelfth to seventeenth round: 4.18, 24.53, over the tub; tenth / eleventh round: 7.58, 24.53)
BATH_EXHAUST_V12 = (4.18, 24.53)                      # v18 bath: where it was from the twelfth to the seventeenth round
# recessed niche in the shower's north wall (the wall between bath and walk-in closet, 0.36 thick):
# x0, x1, y0, y1, depth into the wall from its bath face
BATH_NICHE = (2.55, 3.95, 4.03, 5.23, 0.25)      # its sill on a tile joint (two 24 in courses above the floor)
# toilet in the south-west corner, its back to the south wall, facing north; the sheet's dashed box (x 0.225..3.225)
# is its clear floor space
# v8 bath (ninth round, Option B): the toilet stands in the SOUTH-east corner, its tank on the east wall, facing west;
# centre line z (1'-6" from the south wall and from the vanity's end); the sheet's dashed box is its clear floor
# space (x0, x1, z0, z1). (Sixth to eighth release: south-west corner, centre line x 1.48, facing north.)
# v9 bath (tenth round): the toilet stands on the EAST wall between the niche and the tub, tank on the wall, facing
# west; centre line z 23.80. (Ninth round: south-east corner, z 26.860.)
# v10 bath (eleventh round): the toilet stands on the SOUTH wall between the tub and the shower, tank on the wall,
# facing north; centre line x 4.80, midway between the tub's rim (2.879) and the shower's west glass (6.709).
# BATH_TOILET_Z, the tenth round's centre line on the east wall, is gone (only bl/zones/baths_primary.py read it).
# v12 bath (twelfth round): the toilet stands on the NORTH wall (the closet wall) west of the door, tank on the wall,
# facing SOUTH; centre line x 4.80 as in the eleventh round, but on the opposite wall (BATH_TOILET_WALL).
# v17 bath (seventeenth round): the toilet stands on the SOUTH wall at the west end of the row, by the window wall,
# tank on the wall, facing NORTH; centre line x 1.725: 18 in from the west wall's face and 18 in from the tub's box.
BATH_TOILET_X = 1.725                                 # v17 bath: centre line x, on the SOUTH wall (twelfth to sixteenth round: 4.80 on the north wall; eleventh: 4.80 on the south wall)
BATH_TOILET_WALL = 'south'                            # v17 bath (twelfth to sixteenth round: 'north'; eleventh: 'south'; tenth: 'east')
BATH_TOILET_V12_X = 4.80                              # v17 bath: its centre line from the twelfth to the sixteenth round ...
BATH_TOILET_V12_WALL = 'north'                        # v17 bath: ... and its wall then
BATH_TOILET_V9_Z = 23.80                              # v10 bath: where it stood in the tenth round
BATH_TOILET_CLEAR = (0.225, 3.225, 24.287, 28.362)    # v17 bath: its clear floor space, 3 ft wide on the centre line (west wall to the tub's box), from the south wall to 21 in in front of the bowl (twelfth to sixteenth round: 3.30, 6.30, 18.945, 23.02). v18 bath: unchanged; the wall-hung bowl's front stands 0.06 ft further south (BATH_WC_FRONT_Z), so the box ends 21 3/4 in in front of it
# v18 bath (eighteenth round): the toilet with a tank is replaced by a WALL-HUNG bowl (the house's own,
# bl/zones/baths_kit.wall_hung_wc) on the same centre line, facing north, hung on the face of a low LEDGE that holds
# the cistern: against the south wall behind the bowl, from the west wall to 2'-9 1/4" (x0, x1), 6 in deep (z0 = its
# face, z1 = the south wall), to 34 in (BATH_WC_LEDGE_Y: the top of its stone cap, level with the vanity's marble).
# Painted like the walls, the white tile base carried round its face and its east return, a thin cap of the window
# sill's white stone, the flush plate lying on the cap. It stands behind the bowl, beside nothing. The paper hangs on
# the west wall, and a towel rail hangs under the window on the same wall.
BATH_WC_LEDGE = (0.225, 3.0, 27.862, 28.362)          # v18 bath: x0 (the west wall), x1 (its east return, 2.7 in short of the tub's box), z0 (its face), z1 (the south wall)
BATH_WC_LEDGE_Y = 2.83                                # v18 bath: the top of the ledge's cap: 34 in
BATH_WC_LEDGE_CAP = (0.0625, 0.02)                    # v18 bath: the cap: its thickness (3/4 in), its nose beyond the ledge's face and east return (1/4 in)
BATH_FLUSH_PLATE = (8.0 / 12, 5.5 / 12)               # v18 bath: the matt white flush plate with two buttons, lying on the cap, centred on BATH_TOILET_X: along the wall (8 in), front to back (5 1/2 in)
BATH_WC_FRONT_Z = 26.097                              # v18 bath: the front edge of the wall-hung bowl as built: the ledge's face less the bowl's 1.765 ft (the seventeenth round's toilet: 26.037)
BATH_PAPER = (25.20, 2.17)                            # v18 bath: the paper on a wall holder on the WEST wall: z of the roll's middle (10 3/4 in in front of the bowl, 4 in south of the window's jamb), height of its axis (26 in); the holder's rose is 0.24 ft north of the roll's middle (z 24.96). (Seventeenth round: a floor stand at x 0.60, z 25.30)
BATH_TOWEL_RAIL = (21.75, 24.25, 3.33, 0.25)          # v18 bath: the towel rail on the WEST wall under the window: the bar's two ends (z; 2'-6"), its axis' height (40 in), its axis' distance from the wall (3 in). Two bath towels, each folded in half lengthwise, hang on it side by side
# v9 bath: double vanity on the NORTH wall from the west wall, 6'-5" x 1'-9" (x0, x1, z0 = the wall's face, z1), basins
# centred at x. (Ninth round: east wall, x 7.975..9.725, z 18.945..25.362, basins at z 20.355 / 23.776: BATH_BASINS_Z,
# removed. Sixth to eighth release: south wall, x 3.225..9.725, z 26.62..28.362, basins at x 4.57 / 8.40.)
# v12 bath: the same 6'-5" x 1'-9" double vanity on the EAST wall (the wall shared with the shared bathroom), running
# north-south from the SOUTH wall (the end that stood against the west wall stands against the south wall): x0 (its
# front), x1 (the wall's face), z0 (its free north end, 3'-0" south of the door's wall), z1 (the south wall). Basins
# centred at z (BATH_BASINS_Z: the first is the one by the wall end, as BATH_BASINS_X's first was).
# BATH_BASINS_X is gone (only bl/zones/baths_primary.py read it); BATH_BASINS_V10_X keeps its numbers. (The name
# BATH_BASINS_X is used again since the seventeenth round, with other numbers: below.)
# v15 vanity (fifteenth round, 2026-12-04), the owner's three photos styles/primarybathSink1..3.PNG: the vanity UNIT
# is rebuilt in the same place and envelope (BATH_VANITY is unchanged; nothing of it stands west of its front,
# x 7.975): a floor-standing painted break-front cabinet under a white marble top. Along the wall, from the free
# north end (BATH_VANITY_BAYS_Z): a sink bay 28 1/2 in, a drawer bay 18 in that stands BATH_VANITY_SETBACK behind
# the sink bays, a sink bay 28 1/2 in, and a 2 in filler to the south wall. Each basin sits in the middle of its
# sink bay, so each basin stands about 2 3/4 in further out than the twelfth round's (the north one 0.2245 ft north,
# the south one 0.2305 ft south): 3'-10 1/2" between their centres, 5 1/2 in more (it was 3'-5"); the mirrors and
# the lamps follow them (bl/zones/baths_primary.py places them from BATH_BASINS_Z). BATH_BASINS_V12_Z keeps the
# twelfth round's centres: the mat before the vanity still lies on their middle (it did not move); the web data's
# change list can quote them.
# v17 bath (seventeenth round): the SAME cabinet, turned onto the NORTH wall (the closet wall) in the tenth / eleventh
# round's envelope: x0 (the west wall's face, where its 2 in filler stands), x1 (its free, finished east end, 3 in
# west of the door's frame), z0 (the wall's face), z1 (its front; the fronts and the break-front face south). Along
# the wall from the west wall (BATH_VANITY_BAYS_X): the filler, a sink bay 28 1/2 in, the drawer bay 18 in standing
# BATH_VANITY_SETBACK back, a sink bay 28 1/2 in to the free end; a basin in the middle of each sink bay
# (BATH_BASINS_X: the first is the one by the wall end, as BATH_BASINS_V15_Z's first was), the mirrors and the lamps
# on the basins' centre lines. BATH_VANITY_BAYS_Z and BATH_BASINS_Z are gone (their axis is; only
# bl/zones/baths_primary.py and the web data's texts read them): BATH_VANITY_BAYS_V15_Z, BATH_BASINS_V15_Z and
# BATH_VANITY_V12 keep the numbers of the cabinet as it stood on the east wall.
BATH_VANITY = (0.225, 6.642, 18.945, 20.695)          # v17 bath (twelfth to sixteenth round: 7.975, 9.725, 21.945, 28.362; tenth / eleventh round: the same as now)
BATH_VANITY_V12 = (7.975, 9.725, 21.945, 28.362)      # v17 bath: where it stood from the twelfth to the sixteenth round (east wall: x0 = its front, z0 = its free north end)
BATH_BASINS_X = (1.5795, 5.4545)                      # v17 bath: basin centres (x): by the west wall, by the free end
BATH_VANITY_OUTLET_X = 3.52                           # v18 bath: the second outlet, a duplex lying on its side in the marble upstand between the two basins: its centre (x); the plate is centred in the upstand's height. (The outlet on the west wall stays.)
BATH_VANITY_BAYS_X = (0.392, 2.767, 4.267, 6.642)     # v17 bath: filler from the west wall (x 0.225) | west sink bay | drawer bay | east sink bay, to the free east end
BATH_BASINS_V15_Z = (27.0075, 23.1325)                # v17 bath: the basin centres (z) of the fifteenth and sixteenth rounds: by the south wall, by the free end (the live name BATH_BASINS_Z until this round)
BATH_BASINS_V12_Z = (26.777, 23.357)                  # v15 vanity: where the basins were from the twelfth to the fourteenth round
BATH_VANITY_BAYS_V15_Z = (21.945, 24.320, 25.820, 28.195) # v17 bath: the bays (z) of the fifteenth and sixteenth rounds: north sink bay | drawer bay | south sink bay | filler to the south wall (z 28.362) (the live name BATH_VANITY_BAYS_Z until this round)
BATH_VANITY_SETBACK = 0.25                            # v15 vanity: the drawer bay (its top's edge and its fronts) stands this far behind the sink bays: 3 in
BATH_VANITY_V10 = (0.225, 6.642, 18.945, 20.695)      # v12 bath: where it stood in the tenth and eleventh rounds (north wall)
BATH_BASINS_V10_X = (1.81, 5.23)                      # v12 bath: its basin centres (x) then
BATH_VANITY_OLD = (3.225, 9.725, 26.62, 28.362)       # v8 bath: where it was
BATH_VANITY_V8 = (7.975, 9.725, 18.945, 25.362)       # v9 bath: where it stood in the ninth round
# v9 bath: the stacked stone and its timber beam follow the vanity (the owner's rule since the sixth round): the NORTH
# wall, full height, from the west wall to the bath door's frame (BATH_FIT_DOOR_FRAME[0]); the east wall is white.
# v12 bath: the vanity is on the EAST wall: the stone, full height, from a white stop at the linen niche's south jamb
# (z 20.835) to the south wall, with the wall beam; the north wall is plain white.
# v17 bath: the vanity is on the NORTH wall again: the stone, full height, from the west wall to a white stop at the
# bath door's frame, with the wall beam, as in the tenth and eleventh rounds; the east wall is plain white.
BATH_STONE_WALL = 'north'                             # v17 bath: the vanity's wall (twelfth to sixteenth round: 'east'; tenth / eleventh round: 'north'; ninth round: 'east')
BATH_STONE_WALL_V12 = 'east'                          # v17 bath: where the stone was from the twelfth to the sixteenth round
BATH_STONE_WALL_V10 = 'north'                         # v12 bath: where the stone was in the tenth and eleventh rounds
# ---------------------------------------------------------------------------------------------------------------------
# Nineteenth round (2026-12-10, "v19 bath"; DESIGN_V19 section 0.4 "Primary bathroom"; items V19-SUITE-14 to -21 of
# v19/spec_suite.md). The owner: "update the model and the design based on that design layout exactly", and, asked
# what wins over the earlier rounds: "The PDF everywhere". The primary bath is laid out as sheet A2.1 of
# sizes/latestDesign.pdf draws it: the twelfth round's arrangement with the sheet's own numbers. Every place is the
# sheet's offset from the bath's own inside faces (PRIMARY_BATH_CLEAR, which stays: 9'-6" x 9'-5").
#   * east wall: the double vanity 6'-5" x 1'-9" from the south wall, its free north end 3'-0" from the north wall,
#     on the stacked stone under the timber beam; the fifteenth round's cabinet with its bays re-spaced under the
#     basins, which stand at the drawn centres (1'-7" and 5'-0" from the south wall);
#   * north-east corner: the closed box the sheet draws (1'-7" x 1'-10") is a built-in linen cabinet with a flush
#     white front in the plane of the east wall (the open niche of the tenth to eighteenth rounds is closed);
#   * north wall, west of the door: a floor-standing one-piece toilet with a tank, facing south, its centre line
#     4'-7 9/16" from the west wall; the shelf over it, the paper holder east of the tank, the switch at the door;
#   * north-west corner: the freestanding tub, 2'-7" x 4'-10", lengthwise along the west wall, 2 1/2 in off it and
#     3 1/2 in off the north wall, under the window W13 ("3050 CASE": 3'-0" x 5'-0" from a 2'-0" sill, one casement
#     hinged on its north jamb, satin obscure glass, no bars) and the skylight W20, both centred on the tub;
#   * south-west corner: the shower, 3'-0" x 4'-0", with a centre point drain, frameless glass on its two drawn
#     lines (north: one fixed panel; east: a fixed panel and a 2'-4" glass door hung on that panel), the exposed set
#     on the south wall, the lit niche in the west wall, the fan grille over it;
#   * south wall, between the shower and the vanity: the towel rail with two folded bath towels and two robe hooks.
# Of the eighteenth round's fittings the wall paper holder, the towel rail, the niche's light, the fan grille over
# the shower and the outlet in the vanity's upstand are kept, each at its place in this layout; the cistern ledge
# with the wall-hung bowl, the rail under the window, the frosted lower lites, the glass stay and the slot drain are
# not built.
# bl/revisions.py (bath_window, _bath_linen_niche, primary_bath_fit_out) and bl/zones/baths_primary.py build from the
# V19_BATH_* names below. The BATH_* constants above this block hold the eighteenth round's layout and the history
# before it; they are left as they are for the data tools (apply_revisions_web.py, place_sweeps.py), which quote them
# in the earlier rounds' texts until the data stage has rewritten those. Still read by the build because this round
# does not change them: PRIMARY_BATH_CLEAR, BATH_TUB_AXIS, BATH_TUB_RIM_Y, BATH_VANITY_SETBACK, BATH_NICHE_LIGHT,
# BATH_LIGHT_CLEAR. (The cans are V19_BATH_CANS below: one of the four of BATH_CANS has moved.)
# The door D08 (the suite's rooms build it: V19_DOORS['D08'] below, repeated here because this block stands before the
# schedules): the wall cut, the outer edges of its jamb liners (0.03 ft each side of the cut: the tile base ends
# there), and the staged leaf, hung on the east jamb at the bath face and open 90 degrees into the bath.
V19_BATH_DOOR_X = (6.856, 9.356)                      # the cut: 2'-6", 6'-7 9/16" from the west face, 4 7/16 in from the east wall line
V19_BATH_DOOR_FRAME = (6.826, 9.386)                  # outer edges of its jamb liners (west, east)
V19_BATH_DOOR_LEAF = (9.194, 9.309, 0.055, 6.600, 19.047, 21.467)   # the staged leaf's box: x0, x1, y0, y1, z0, z1
V19_BATH_DOOR_PIVOT = (9.321, 19.042)                 # the hinge pins' axis (x, z): the liner's edge less half the hinge joint; the tiled face's liner (0.085 proud) plus the pin's 0.012
V19_BATH_SWITCH_OFF = 0.35                            # the light switch on the north wall, on the latch side: its middle this far west of the door's frame (plate x 6.286..6.666, y 4.000..4.380)
# The window W13 (V19_WINDOWS['W13']): the wall opening along the west wall, sill and head, the glass, the hinge jamb.
V19_BATH_WIN_Z = (20.157, 23.157)                     # 3'-0": 1'-2 9/16" to 4'-2 9/16" south of the bath's north face
V19_BATH_WIN_Y = (2.0, 7.0)                           # sill 2'-0", head 7'-0"
V19_BATH_WIN_GLASS = 'glass_frosted'                  # one pane of satin obscure glass (bl/materials.py key)
V19_BATH_WIN_HINGE = 'north'
# The linen cabinet's recess (V19_ROOMS['linen_recess']): x0 (the east wall's bath face), x1 (the hall wall's west
# face), z0 (the bath's north wall), z1 (the shared bath's north wall, which the north area builds 5 in thick on this
# face: z 20.778..21.195, so the recess is 1'-10" and not the 1'-10 11/16" of BATH_LINEN_NICHE). Its mouth is closed
# in the plane x0 by a white front from the floor to the head: a pair of flush doors without handles that meet in
# the middle of the mouth, over a flush plinth.
V19_BATH_LINEN = (9.725, 11.308, 18.945, 20.778)
V19_BATH_LINEN_HEAD = 6.67                            # 6'-8": the underside of the wall piece over the mouth
V19_BATH_LINEN_PLINTH_Y = 0.36                        # top of the flush plinth: 4 in above the floor (the vanity's plinth height)
V19_BATH_LINEN_JOINT = 0.125 / 12                     # 1/8 in: between the two doors and between the doors and the plinth
V19_BATH_LINEN_SCRIBE = 0.005                         # 1/16 in: the shadow joint to the two walls and to the head
V19_BATH_LINEN_FRONT_T = 0.0625                       # 3/4 in fronts, their bath-side faces in the plane x0
# The vanity wall. V19_BATH_VANITY = x0 (its front), x1 (the east wall), z0 (its free north end), z1 (the south wall).
# V19_BATH_VANITY_BAYS_Z = the cabinet's bay lines from the free end: north sink bay | drawer bay (1'-0 1/2", standing
# BATH_VANITY_SETBACK back) | south sink bay (2'-4 1/2") | a 4 3/4 in filler to the south wall. Each pair of doors is
# centred on its basin and as wide as in the fifteenth round, so the north bay's stile at the free end is 2 3/4 in
# wider than the others. V19_BATH_BASINS_Z = the basin centres: by the south wall, by the free end.
V19_BATH_STONE_WALL = 'east'                          # the stone and the wall beam are on the vanity's wall
V19_BATH_VANITY = (7.975, 9.725, 21.945, 28.362)
V19_BATH_VANITY_BAYS_Z = (21.945, 24.549, 25.591, 27.966)
V19_BATH_BASINS_Z = (26.779, 23.362)                  # 1'-7" and 5'-0" from the south wall
V19_BATH_VANITY_OUTLET_Z = 25.070                     # the outlet lying on its side in the marble upstand, midway between the basins (centre z; y 2.997)
V19_BATH_OUTLET = (8.770, 3.60)                       # the outlet on the south wall over the top's south end: its centre (x, y); plate x 8.655..8.885, y 3.41..3.79
V19_BATH_RUG_IN = 0.15                                # the woven rug's east edge lies this far behind the vanity's front line, in the toe space (x 6.225..8.125)
# The toilet: centre line (x) on the north wall; the bowl's front stands no further south than V19_BATH_TOILET_FRONT_Z
# (the drawn outline is 2'-4" deep). The paper: a wall holder on the north wall east of the tank: the roll's middle
# (x) and its axis' height; the bar's open end points west, toward the bowl.
V19_BATH_TOILET_X = 4.854                             # 4'-7 9/16" from the west face
V19_BATH_TOILET_WALL = 'north'
V19_BATH_TOILET_LENGTH = 2.25                         # baths_kit.skirted_wc's length, from the tile base
V19_BATH_TOILET_FRONT_Z = 21.280                      # 2'-4" from the north wall
V19_BATH_PAPER = (5.900, 2.17)
# The tub: x0, x1, z0, z1 at the rim; the flat bottom's oval (the drain at its centre, x 1.7225, z 21.655); the
# floor-standing filler on its east side toward its south end (the twelfth round's offsets: 0.191 ft off the rim,
# 0.847 ft south of mid-length), the spout reaching west; the towel bar on the north wall over its north end,
# centred on the tub: the bar's height (50 in: the towel's hem hangs above the rim).
V19_BATH_TUB = (0.434, 3.011, 19.238, 24.072)
V19_BATH_TUB_BASIN = (0.876, 2.568, 20.325, 22.985)
V19_BATH_TUB_FILLER = (3.202, 22.502)
V19_BATH_TOWEL_BAR_Y = 50.0 / 12
# The shower: x0 (the west wall), x1 (the centre line of its east glass), z0 (the centre line of its north glass), z1
# (the south wall). The glass door in the east side: its width; it hangs on the fixed panel north of it and closes
# on the south wall's tile. The drain: the house's 5 in square point drain at the drawn centre. The niche: z0, z1,
# y0, y1 and its depth from the west wall's bath face. The fan grille: over the drain.
V19_BATH_SHOWER = (0.225, 3.225, 24.362, 28.362)      # 3'-0" x 4'-0"
V19_BATH_SHOWER_DOOR_W = 2.333                        # 2'-4": z 25.914..28.247
V19_BATH_SHOWER_DRAIN = (1.725, 26.362)               # 1'-6" from the west wall, 2'-0" from the south wall
V19_BATH_SHOWER_NICHE = (26.162, 27.562, 4.03, 5.23, 0.25)
V19_BATH_SHOWER_NICHE_WALL = 'west'
V19_BATH_EXHAUST = (1.725, 26.362)
# The south wall between the shower and the vanity: the towel rail (the bar's two ends in x, its axis' height, 3'-4",
# and its axis' distance from the wall, 3 in) with two bath towels folded in half lengthwise; the two robe hooks (x
# of each, their height).
# The rail stands clear of the shower's glass door at every angle of its swing. The door's free edge turns on a
# radius of 2.333 ft about its hinge edge (x 3.225, z 25.914) and, 3 in off the south wall where the bar is, comes
# to x 4.077. The rail is centred on the wall between the glass line and the vanity's front line (x 3.225 .. 7.975,
# middle 5.600): the bar starts at x 4.350, 1 3/8 in outside the arc, and the west towel hangs 1 1/4 in outside it
# (measured on the built towel; the corner of its box is 5/8 in outside). v19/spec_suite.md, item 20, wrote the bar
# at x 3.950 .. 6.450 and the hooks at x 6.800 and 7.400 and said that both are clear of the door at every angle;
# with those numbers the door met the bar's west end at 18 degrees. So the rail is 0.400 ft further east than
# written, and the two hooks stand in the 1.125 ft of wall between the rail's end and the vanity's front line,
# 5 3/8 in apart.
# V19_BATH_SHOWER_DOOR_CLEAR = how near the arc of the door's free edge a piece's box may stand (1/2 in; the south
# wall's tile, on which the door closes, is 0.050 ft from it): baths_primary._fit_check holds the built room to it.
V19_BATH_TOWEL_RAIL = (4.350, 6.850, 3.33, 0.25)
V19_BATH_HOOKS = ((7.150, 7.600), 5.6)
V19_BATH_SHOWER_DOOR_CLEAR = 0.04
# The four ceiling cans (x, z). Three are where BATH_CANS has them since the twelfth round. The third stood at
# (3.25, 26.86), just outside the glass over the shower door: from there the rain head (x 1.725, z 26.817, y 6.66)
# threw its shadow on the west wall right over the niche's head, where it read as an arched top to the niche. It
# stands inside the shower now, on the shower's centre line (the drain's, the grille's and the riser's x) over the
# pan's north half, 0.94 ft south of the north glass and 1.06 ft north of the grille's middle: the rain head's
# shadow falls on the south wall behind the riser. BATH_CANS above is left as it is for the data tools.
V19_BATH_CANS = ((4.18, 22.2), (7.58, 22.2), (1.725, 25.30), (7.58, 26.86))
# Repair, not a design change: the garage's west wall (x 21.218..21.578) starts at z 31.238 and the kitchen / garage
# wall (z 31.058..31.418) at x 21.398, each on the other's centre line, which leaves a 0.18 x 0.18 ft notch, floor to
# ceiling, in the outside corner where the foyer's east wall turns into the kitchen's south wall (beside the
# refrigerator's end panel; the two baseboards bridge it with nothing behind them). x0, x1, z0, z1 of the infill
# (bl/revisions.foyer_corner builds it from the two walls as built and checks them against these numbers):
FOYER_CORNER_INFILL = (21.218, 21.398, 31.058, 31.238)
# Sixth round (2026-11-20), the owner: "the bathroom in the front bedroom suite, the window in the shower is too small,
# make it vertically larger". Window W11 (tour: Bedroom 3 bathroom; the shell's "Ensuite privacy window") on the west
# wall, inside the shower. Its width and place stay (3'-0", the jambs as built on the architect's plan), and so do the
# frosted glazing and the black frame with a centre mullion; the sill drops from 5'-0" to 3'-0" and the head rises from
# 7'-0" to 7'-6" (heights confirmed by the owner, above the house's floor datum y = 0; the bath's tile floor is 0.1 ft
# higher). bl/revisions.bedroom3_bath_window reshapes the wall, the frame and the pane; bl/zones/baths.py (build_suite3)
# builds the wall tile, the tiled jamb returns and the quartz sill around the opening from the same heights.
BED3_BATH_WIN_Z = (38.089, 41.087)      # north jamb, south jamb
BED3_BATH_WIN_Y = (3.0, 7.5)            # sill, head of the opening (the frame stands inside it)
BED3_BATH_WIN_OLD_Y = (5.0, 7.0)        # the concept window the shell builds (bl/shell.py)

# Sixteenth round (2026-12-07, "v16"; DESIGN_V16), the owner: "I don't think it's a good idea to view the front suite to
# see the toilet direct in that suite, I mean, bedroom 3, can you redesign that part?" The owner was shown three drawn
# layouts and chose "A: vanity faces the door". The Bedroom 3 bathroom (room M09, tour stop A3) keeps its walls, its
# shower, the shower's window, floor, ceiling, fan grille and cans; these move:
#   * the sliding pocket door (D05) is 2'-6" wide (it was 2'-11 1/4") and its east (strike) edge stands 0.576 ft
#     further west, so that the wall covers the toilet; its west edge stands 0.1425 ft further west;
#   * the vanity with its mirror, and the black fluted tile behind them, go to the NORTH wall, on the door's axis;
#   * the toilet goes to the EAST wall, into the corner beside the door, facing the shower; the east wall gets the
#     room's light tile;
#   * the towel bar goes to the north wall beside the vanity, the paper holder to the door wall beside the toilet.
# bl/revisions.bedroom3_bath_door changes the door wall, bl/revisions.bedroom3_bath_fit_out calls
# bl/zones/baths_suite3.build_room for the finishes and fixtures, both after the warp, in plan feet; the web data
# (apply_revisions_web.py) should read these numbers too.
BED3_BATH_CLEAR = (0.225, 8.475, 37.0817, 42.0817)  # v16: x0, x1, z0, z1 between the wall faces, as built: 8'-3" x 5'-0"
BED3_BATH_DOOR_WALL_Z = (42.0817, 42.4417)          # v16: the door wall's faces, as built: bath, Bedroom 3
BED3_BATH_DOOR_X = (3.630, 6.130)                   # v16: the opening, west (pocket) edge, east (strike) edge: 2'-6"
BED3_BATH_DOOR_OLD_X = (3.7725, 6.7058)             # v16: the opening until the fifteenth round (as the shell builds it): 2'-11 1/4"
BED3_BATH_DOOR_HEAD = 6.67                          # v16: unchanged
BED3_BATH_DOOR_AXIS = 'x'                           # v16: the opening runs along x in the wall z = BED3_BATH_DOOR_C
BED3_BATH_DOOR_C = (BED3_BATH_DOOR_WALL_Z[0] + BED3_BATH_DOOR_WALL_Z[1]) / 2     # v16: the wall's centre line, z 42.2617 (D05's c in the data, unchanged)
BED3_BATH_DOOR_POCKET = 'west'                      # v16: unchanged: the leaf slides west, into the wall x 0.7475..3.630
BED3_BATH_DOOR_JAMB = 0.066                         # v16: the two jambs' width along the wall (the shell's section), each centred on its edge of the opening
BED3_BATH_DOOR_CASING_Y = (6.60, 6.72)              # v16: the head casing (the shell's section); the south tile's hole ends on its top
# the leaf, as the shell stands it: 0.03 narrower than the opening, its east edge 0.0275 west of the opening's west
# edge (the whole leaf in its pocket, its edge in the pocket jamb)
BED3_BATH_LEAF_W = BED3_BATH_DOOR_X[1] - BED3_BATH_DOOR_X[0] - 0.03                # v16: 2.47 (it was 2.904)
BED3_BATH_LEAF_X = (BED3_BATH_DOOR_X[0] - 0.0275 - BED3_BATH_LEAF_W, BED3_BATH_DOOR_X[0] - 0.0275)     # v16: 1.1325..3.6025 (it was 0.841..3.745)
# skirtings: on the bedroom face each run stops on its jamb's outer face; on the bath face each run stops this far
# behind the tile's edge at the door (the tile covers it); in the pocket the two inner runs stop this far short of
# the cavity faces' end, as the shell's did
BED3_BATH_SKIRT_BATH_BACK = 0.02                    # v16
BED3_BATH_SKIRT_POCKET_BACK = 0.022                 # v16
# finishes. The east wall's tile is as thick as the west wall's (the plan's 0.0715); the door wall's tile keeps its
# face. The fluted tile on the north wall has the section the east wall's had as built (bed, rib depth) and the
# tile's own 0.10 ft rib pitch, which is also the mean of the east wall's built ribs (0.116 / 0.100 / 0.088 in three
# stretches); its ribs are laid out in whole numbers between the wet wall's return and the east tile.
BED3_BATH_WET_X = 3.5305                            # v16: the east end (return) of the shower's wet wall, on the glass line: the fluted tile starts here (unchanged)
BED3_BATH_TILE_EAST = 0.0715                        # v16: thickness of the east wall's tile; its face is x 8.4035
BED3_BATH_TILE_SOUTH_Z = 42.025                     # v16: the finished face of the door wall's tile (42.0246 as the warp left it until the fifteenth round)
BED3_BATH_FLUTED = (0.0605, 0.0385, 0.10)           # v16: bed, rib depth, rib pitch; the rib crests are z 37.181
# vanity: on the north wall, on the door's axis; width along the wall, depth from the fluted tile's rib crests
BED3_BATH_VANITY_X = (BED3_BATH_DOOR_X[0] + BED3_BATH_DOOR_X[1]) / 2               # v16: 4.880, the axis of vanity, basin, tap and mirror
BED3_BATH_VANITY = (2.125, 1.557)                   # v16: width, depth (25 1/2 x 18 11/16 in, as built before on the east wall)
BED3_BATH_OUTLET_X = 6.12                           # v16: the outlet's centre on the north wall, east of the vanity
# towel bar: the plan's bar is x 6.30..7.85; the kit's bar (posts 1.50 apart, the bar 0.03 past each) stands 0.036 ft
# east of the plan's middle, inside the plan's 1/2 in. Centred on the plan's middle, the bath towel showed from tour
# stop Y3 as a strip 0.04 ft wide along the door's strike jamb, a pale line on the black wall; here its west edge
# stands behind the jamb from Y3 (but for 0.003 ft at the hem), and both posts stand on a rib's crest (x 6.3648, 7.8565)
BED3_BATH_TOWEL_BAR_X = (6.361, 7.861)              # v16: the towel bar's two posts on the north wall; the bar is x 6.331..7.891
# toilet: wall-hung on the east wall's tile; its centre line 1.2525 ft (15 in and 1/32) from the door wall's tile face.
# 15 in is the least distance allowed, and every inch more shows more of the pan to the bed.
BED3_BATH_WC_Z = BED3_BATH_TILE_SOUTH_Z - 1.2525    # v16: 40.7725
# paper holder on the door wall east of the door: x of its rose; the arm, bar and roll reach 0.44 ft west of it, so
# the whole holder is x 6.33..6.84, 0.167 ft clear of the strike jamb's face (x 6.163)
BED3_BATH_PAPER_X = 6.77                            # v16


def bed3_bath_door_wall():
    """v16. The pieces of the Bedroom 3 bathroom's door wall that bl/revisions.bedroom3_bath_door reshapes, as they
    are afterwards: {shell id: (name, x0, x1, y0, y1, z0, z1)}, None where the revision keeps what the piece has
    (the shell's sections). Ids and names are the SCENE's; nothing is added and nothing removed. The revision checks
    its result against this list, so the web data can be written from it."""
    d0, d1 = BED3_BATH_DOOR_X
    j = BED3_BATH_DOOR_JAMB / 2
    cy0, cy1 = BED3_BATH_DOOR_CASING_Y
    return {3355: ('Suite service wall middle', d1, None, None, None, None, None),          # the fill: the wall itself, carried west
            3357: ('Ensuite pocket cavity face', None, d0, None, None, None, None),
            3358: ('Ensuite pocket cavity face', None, d0, None, None, None, None),
            3359: ('Ensuite pocket header', None, d1, None, None, None, None),
            3360: ('Ensuite 32 inch pocket door open', BED3_BATH_LEAF_X[0], BED3_BATH_LEAF_X[1], None, None, None, None),
            3361: ('Ensuite pocket jamb', d0 - j, d0 + j, None, None, None, None),
            3362: ('Ensuite pocket jamb', d1 - j, d1 + j, None, None, None, None),
            3363: ('Ensuite head casing', d0, d1, cy0, cy1, None, None),
            4024: ('Painted skirting — Suite service wall middle', d1 + j + BED3_BATH_SKIRT_BATH_BACK, None, None, None, None, None),
            4025: ('Painted skirting — Suite service wall middle', d1 + j, None, None, None, None, None),
            4028: ('Painted skirting — Ensuite pocket cavity face', None, d0 - j - BED3_BATH_SKIRT_BATH_BACK, None, None, None, None),
            4029: ('Painted skirting — Ensuite pocket cavity face', None, d0 - BED3_BATH_SKIRT_POCKET_BACK, None, None, None, None),
            4030: ('Painted skirting — Ensuite pocket cavity face', None, d0 - BED3_BATH_SKIRT_POCKET_BACK, None, None, None, None),
            4031: ('Painted skirting — Ensuite pocket cavity face', None, d0 - j, None, None, None, None)}


# ---------------------------------------------------------------------------------------------------------------------
# Fourth round, as corrected by the owner on 2026-11-20: the laundry closet. (The first attempt, 2026-11-19, built it in
# the kitchen's south-west corner after the architect's sheet SKA002; the owner rejected that. Nothing of it is left.)
# "Put washer and dryer right next to bedroom 4 ... take a space of bedroom 4 out ... on the left side of the passway":
# the closet is carved out of Bedroom 4's north-east corner and opens EAST onto the foyer, on the foyer's west side.
#   * north side = Bedroom 4's existing north wall, east side = the existing Bedroom 4 / foyer wall (the "host" wall,
#     shell piece 3338) with the door opening cut into it;
#   * two new full-height walls: a WEST wall (the units' back wall) and a SOUTH wall;
#   * door D17: a PAIR of narrow leaves in a 2'-6" x 6'-8" opening, hinged on the two jambs, swung out into the foyer
#     and standing wide open (LAUNDRY_DOOR_OPEN_DEG), nearly flat against the foyer wall on each side;
#   * the stacked pair faces east, its back to the west wall.
# Blender geometry (bl/revisions.laundry_closet, bl/laundry.py) and the web data (apply_revisions_web.py: room M13,
# door D17, wall boxes, leaves) all read these numbers. Everything is SCENE feet on the architect's plan.
import math

LAUNDRY_CLEAR = (12.085, 15.085, 28.72, 31.553)    # x0, x1, z0, z1 inside: 3'-0" deep (east-west) x 2'-10" wide (north-south)
LAUNDRY_WALL_T = 0.36                              # the two new walls (and the existing ones)
LAUNDRY_CEILING = 8.0                              # flat ceiling above (Bedroom 4's flat ceiling, OFFICE_CEILING)
# the host wall: Bedroom 4's east wall = the foyer's west wall north of the bedroom door D04 (relayout.FOYER_WALL)
LAUNDRY_HOST_WALL = 'Bedroom 4 revised 32 inch entry north jamb'   # SCENE / shell name (object 3338)
LAUNDRY_HOST_WALL_X = (15.085, 15.445)             # its faces: Bedroom 4 / closet side, foyer side
LAUNDRY_HOST_WALL_Z = (28.5423, 33.4317)           # its ends before the cut (the south end is D04's north jamb)
# over the walls: x from the new west wall's Bedroom 4 face to the host wall's foyer face, z from the north wall's
# far face to the new south wall's Bedroom 4 face (11.725..15.445 x 28.36..31.913)
LAUNDRY_OUTER = (LAUNDRY_CLEAR[0] - LAUNDRY_WALL_T, LAUNDRY_HOST_WALL_X[1],
                 LAUNDRY_CLEAR[2] - LAUNDRY_WALL_T, LAUNDRY_CLEAR[3] + LAUNDRY_WALL_T)
# door D17: the opening in the host wall, 2'-6" x 6'-8", centred on the closet's width (= on the units)
LAUNDRY_DOOR_W = 2.5
LAUNDRY_DOOR_HEAD = 6.67
LAUNDRY_DOOR_AXIS = 'z'                            # the opening runs along z in the wall x = LAUNDRY_DOOR_C
_LCZ = (LAUNDRY_CLEAR[2] + LAUNDRY_CLEAR[3]) / 2   # 30.1365
LAUNDRY_DOOR_Z = (_LCZ - LAUNDRY_DOOR_W / 2, _LCZ + LAUNDRY_DOOR_W / 2)     # 28.8865..31.3865 (north jamb, south jamb)
LAUNDRY_DOOR_C = (LAUNDRY_HOST_WALL_X[0] + LAUNDRY_HOST_WALL_X[1]) / 2      # the host wall's centre line x (15.265)
LAUNDRY_DOOR_HINGES = ('north', 'south')           # one leaf on each jamb
LAUNDRY_DOOR_SWING = 'east'                        # out into the foyer
# Shown wide open, nearly flat on the foyer wall (0 = closed, 180 = flat). The owner's brief says "about 150 degrees";
# at 160 the leaves stand 0.58 ft into the foyer instead of 0.76 and hide less of the units from the foyer's two ends
# (seen from the foyer's centre line 7 ft away, 150 leaves 4 % of the unit fronts in view, 160 a third).
LAUNDRY_DOOR_OPEN_DEG = 160.0
LAUNDRY_DOOR_LINER = 0.03          # painted jamb liner: this far into the opening (and into the wall) on each side
LAUNDRY_DOOR_LINER_PROUD = 0.035   # the liners and the head trim stand this far off both wall faces (the house's casing)
LAUNDRY_HINGE_GAP = 0.01           # between a leaf's hinge edge and its liner (the hinge pins sit on this joint)
LAUNDRY_HINGE_PIN = 0.012          # the pins' axis stands this far off the leaf's outer (foyer) face
LAUNDRY_MEET_GAP = 0.012           # between the two leaves' meeting edges when closed
LAUNDRY_LEAF_W = (LAUNDRY_DOOR_W - 2 * LAUNDRY_DOOR_LINER - 2 * LAUNDRY_HINGE_GAP - LAUNDRY_MEET_GAP) / 2   # 1.204 each
LAUNDRY_LEAF_T = 0.115             # 1 3/8" flush slab like the other interior doors
LAUNDRY_LEAF_Y = (0.02, 6.60)
LAUNDRY_HINGE_Y = (0.75, 3.30, 5.85)               # three knuckle hinges per leaf (centre heights)
LAUNDRY_PULL = (0.16, 3.0, 3.5)                    # bar pull on each leaf's outer face: inset from the meeting edge, y0, y1
LAUNDRY_THRESHOLD_Y = 0.018                        # oak threshold strip across the opening (under the closed leaves)
# stacked front-load pair (washer below, dryer above), centred in the closet's width, facing east
LAUNDRY_UNIT_W, LAUNDRY_UNIT_D, LAUNDRY_UNIT_H = 2.25, 2.52, 3.25   # 27 x 30 1/4 x 39 in each (bodies)
LAUNDRY_UNIT_FRONT = 'east'
LAUNDRY_UNIT_BACK_GAP = 0.38       # hoses and the 4 in vent duct between the bodies and the back (west) wall
LAUNDRY_STACK_TRIM = 0.04          # stacking kit between the two bodies
LAUNDRY_LIGHT = (LAUNDRY_CLEAR[1] - 0.45, _LCZ)    # (x, z) of the flush ceiling light, just inside the door head
# recessed washer outlet box in the back (west) wall: z0, z1, y0, y1, depth into the wall from its closet face.
# It sits behind the stack's north edge, above the washer.
LAUNDRY_HOOKUP_RECESS = (LAUNDRY_CLEAR[2] + 0.12, LAUNDRY_CLEAR[2] + 0.78, 3.50, 4.10, 0.24)


def laundry_walls():
    """Wall boxes of the closet [(name, x0, x1, y0, y1, z0, z1)], floor to the flat ceiling:
    the two NEW walls (west = the back wall, full length; south, butting into it) and the two pieces of the HOST wall
    around the door opening (the return north of it and the header above it). The host wall itself
    (LAUNDRY_HOST_WALL) keeps its part south of the opening: see laundry_host_wall(). The opening is LAUNDRY_DOOR_Z
    up to LAUNDRY_DOOR_HEAD."""
    cx0, cx1, cz0, cz1 = LAUNDRY_CLEAR
    t, top = LAUNDRY_WALL_T, LAUNDRY_CEILING
    hx0, hx1 = LAUNDRY_HOST_WALL_X
    d0, d1 = LAUNDRY_DOOR_Z
    return [('Laundry closet west wall', cx0 - t, cx0, 0.0, top, cz0, cz1 + t),
            ('Laundry closet south wall', cx0, cx1, 0.0, top, cz1, cz1 + t),
            ('Laundry closet door wall north return', hx0, hx1, 0.0, top, LAUNDRY_HOST_WALL_Z[0], d0),
            ('Laundry closet door header', hx0, hx1, LAUNDRY_DOOR_HEAD, top, d0, d1)]


def laundry_host_wall():
    """What is left of the host wall after the cut: (name, x0, x1, y0, y1, z0, z1), from the opening's south jamb to
    the bedroom door D04. In the web SCENE the existing object of that name is shortened to this box."""
    hx0, hx1 = LAUNDRY_HOST_WALL_X
    return (LAUNDRY_HOST_WALL, hx0, hx1, 0.0, LAUNDRY_CEILING, LAUNDRY_DOOR_Z[1], LAUNDRY_HOST_WALL_Z[1])


def laundry_leaf(side='north', open_deg=None):
    """One leaf of the pair, `side` = the jamb it is hinged on ('north' | 'south'), at `open_deg` (default
    LAUNDRY_DOOR_OPEN_DEG; 0 = closed, 90 = square to the wall, 180 = flat on the foyer wall).

    The leaf turns about its hinge pins: closed, its outer face is flush with the jamb liners' outer (foyer) edge and
    its hinge edge stands LAUNDRY_HINGE_GAP off the liner; the pins' axis is on that joint, LAUNDRY_HINGE_PIN proud of
    the leaf's face, so the knuckles stay in the corner between the leaf and the jamb at every angle.
    Returns a dict: `side`, `name`, the pin axis `pivot` (x, z), unit vectors in plan `along` (hinge -> free edge) and
    `through` (outer face -> inner face), `corner` (x, z) = the leaf's hinge-edge / outer-face corner, `rot` (radians
    about +Y, the SCENE object / ctx.box_c convention), the leaf box as `center` (x, y, z) + `size` (width, height,
    thickness) and its axis-aligned bounds `aabb` (x0, x1, y0, y1, z0, z1)."""
    a = math.radians(LAUNDRY_DOOR_OPEN_DEG if open_deg is None else open_deg)
    s = 1.0 if side == 'north' else -1.0            # the closed leaf runs from its hinge toward the other jamb
    jamb = LAUNDRY_DOOR_Z[0] + LAUNDRY_DOOR_LINER if side == 'north' else LAUNDRY_DOOR_Z[1] - LAUNDRY_DOOR_LINER   # liner face
    px = LAUNDRY_HOST_WALL_X[1] + LAUNDRY_DOOR_LINER_PROUD + LAUNDRY_HINGE_PIN
    pz = jamb + s * LAUNDRY_HINGE_GAP / 2
    along = (math.sin(a), s * math.cos(a))
    through = (-math.cos(a), s * math.sin(a))
    u0, v0 = LAUNDRY_HINGE_GAP / 2, LAUNDRY_HINGE_PIN     # the leaf's corner, measured from the pin axis
    w, th = LAUNDRY_LEAF_W, LAUNDRY_LEAF_T
    y0, y1 = LAUNDRY_LEAF_Y

    def at(u, v):
        return px + along[0] * (u0 + u) + through[0] * (v0 + v), pz + along[1] * (u0 + u) + through[1] * (v0 + v)
    cx, cz = at(w / 2, th / 2)
    cs = [at(u, v) for u in (0.0, w) for v in (0.0, th)]
    xs, zs = [c[0] for c in cs], [c[1] for c in cs]
    return {'side': side, 'name': f'Laundry closet door leaf {side} (open)',
            'pivot': (px, pz), 'corner': at(0.0, 0.0), 'along': along, 'through': through,
            'rot': math.atan2(-along[1], along[0]), 'center': (cx, (y0 + y1) / 2, cz), 'size': (w, y1 - y0, th),
            'aabb': (min(xs), max(xs), y0, y1, min(zs), max(zs))}


def laundry_leaves(open_deg=None):
    """Both leaves of door D17 (north-hinged, south-hinged), each as laundry_leaf() returns it."""
    return [laundry_leaf(side, open_deg) for side in LAUNDRY_DOOR_HINGES]


def laundry_units():
    """Body boxes (x0, x1, y0, y1, z0, z1) of the stacked pair. The fronts are the x1 faces and look east
    (LAUNDRY_UNIT_FRONT); the round doors stand about 0.09 ft proud of x1."""
    cz = (LAUNDRY_CLEAR[2] + LAUNDRY_CLEAR[3]) / 2
    z0, z1 = cz - LAUNDRY_UNIT_W / 2, cz + LAUNDRY_UNIT_W / 2
    x0 = LAUNDRY_CLEAR[0] + LAUNDRY_UNIT_BACK_GAP
    x1 = x0 + LAUNDRY_UNIT_D
    h, tr = LAUNDRY_UNIT_H, LAUNDRY_STACK_TRIM
    return {'washer': (x0, x1, 0.0, h, z0, z1), 'dryer': (x0, x1, h + tr, 2 * h + tr, z0, z1)}


def bath_door_leaf(open_deg=None):
    """The leaf of the primary bath door D08 at `open_deg` (default BATH_DOOR_OPEN_DEG; 0 = closed, 90 = square to
    the north wall, lying along the east wall), hinged on the east jamb and swinging south into the bath.

    Like laundry_leaf(): the leaf turns about its hinge pins, which stand on the joint between its hinge edge and the
    east jamb liner, BATH_DOOR_HINGE_PIN proud of its bath-side face; closed, that face is flush with the liners'
    bath-side edge. Returns a dict: `name`, the pin axis `pivot` (x, z), unit vectors in plan `along` (hinge -> free
    edge) and `through` (bath-side face -> vestibule-side face), `corner` (x, z) = the leaf's hinge-edge / bath-face
    corner, `rot` (radians about +Y, the SCENE object / ctx.box_c convention), the leaf box as `center` (x, y, z) +
    `size` (width, height, thickness) and its axis-aligned bounds `aabb` (x0, x1, y0, y1, z0, z1)."""
    a = math.radians(BATH_DOOR_OPEN_DEG if open_deg is None else open_deg)
    px = BATH_DOOR_X[1] - BATH_DOOR_LINER - BATH_DOOR_HINGE_GAP / 2
    pz = PRIMARY_BATH_NORTH_WALL_Z[1] + BATH_DOOR_LINER_PROUD[1] + BATH_DOOR_HINGE_PIN
    along = (-math.cos(a), math.sin(a))             # closed: west, toward the other jamb; open: south, into the bath
    through = (-math.sin(a), -math.cos(a))          # closed: north, into the wall; open: west, into the room
    u0, v0 = BATH_DOOR_HINGE_GAP / 2, BATH_DOOR_HINGE_PIN
    w, th = BATH_DOOR_LEAF_W, BATH_DOOR_LEAF_T
    y0, y1 = BATH_DOOR_LEAF_Y

    def at(u, v):
        return px + along[0] * (u0 + u) + through[0] * (v0 + v), pz + along[1] * (u0 + u) + through[1] * (v0 + v)
    cx, cz = at(w / 2, th / 2)
    cs = [at(u, v) for u in (0.0, w) for v in (0.0, th)]
    xs, zs = [c[0] for c in cs], [c[1] for c in cs]
    return {'name': 'Primary bath door leaf (open)', 'pivot': (px, pz), 'corner': at(0.0, 0.0), 'along': along,
            'through': through, 'rot': math.atan2(-along[1], along[0]), 'center': (cx, (y0 + y1) / 2, cz),
            'size': (w, y1 - y0, th), 'aabb': (min(xs), max(xs), y0, y1, min(zs), max(zs))}


# ---------------------------------------------------------------------------------------------------------------------
# v9 suite. Tenth round (2026-11-30), the owner: "there is a new file newOptionB.jpg, I want you to update the floor plan
# based on that image entirely, you should pay more attention to the primary bath and the walkin closet part"; asked
# how much of it: "What I drew by hand"; asked where the closet's door is: "east side of that new wall". The image is
# sheet SKA005 (Option B) with the owner's hand marks (sizes/newOptionB.jpg; DESIGN_V9, READING.md). These numbers
# replace the ninth round's SUITE_* (closet 7'-6" x 5'-0" as the passage to the bath, a 3'-2" entry nook, pocket door
# closet -> bath, suite leaf swinging into the nook, a hall closet with its own door).
#
# Sheet and build (unchanged since the ninth round). The sheet draws every wall 5 in thick; this model's partitions are
# 0.36 ft, only the walk-in closet's east wall is 5 in. The outer walls, the hall wall (x 11.308 / 11.668), the bath's
# east wall (x 9.725 / 10.085) and the old front wall (z 28.362 / 28.722) stay where they are, so: x as on the sheet;
# z as on the sheet up to 13.225; sheet z - 0.057 from the bedroom's south wall to the closet / bath wall; sheet z -
# 0.113 in the bath. 13'-0" + 0.36 + 5'-0" + 0.36 + 9'-5" = 28.362 - 0.225.
#   * PRIMARY BEDROOM 11'-1" x 13'-0": z 0.225..13.225, its furniture where it stood.
#   * WALK-IN CLOSET 6'-1" x 5'-0" (was 7'-6"): its east wall moved 1'-5" west to x 6.308 / 6.725. It is no longer a
#     passage: ONE door, a sliding pocket door at the NORTH end of its east wall (the owner: "east side of that new
#     wall"), whose leaf slides SOUTH into the wall.
#     (v11 closet, the fourteenth round: that door is in the closet's NORTH wall now, facing the bed, and the east
#     wall is plain, so the open bath door no longer stands in front of a pocket: SUITE_CLOSET_DOOR_* below.)
#   * VESTIBULE 4'-7" x 5'-4 5/16" (the ninth round's "entry nook", 3'-2"): open to the bedroom at full height over
#     its whole width: no door, jamb or header. 6'-1" + 5 in + 4'-7" = 11'-1".
#   * BATH DOOR (D08): a hinged door from the vestibule in the bath's north wall, x 6.925..9.425 (2'-6"), hinge on the
#     WEST jamb at the vestibule face, swinging NORTH into the vestibule; shown open at 90 degrees, standing along the
#     closet wall, on the stretch of wall that holds the closet door's pocket. The ninth round's pocket door
#     closet -> bath (x 5.022..7.522) is gone and the wall is solid there.
#   * SUITE ENTRY (D09), same opening in the hall wall: the leaf hangs on the SOUTH jamb at the HALL face and swings
#     EAST into the hall (the owner drew it so); shown folded back against the hall wall (175 degrees) on a stop.
#   * The HALL CLOSET's door (D19) is closed up: the hall wall is plain from the suite entry to the shared bath's
#     north wall. The space behind it becomes an open linen niche of the bath (the bath's revision).
# bl/zones/primary_suite_rooms.py (walls, doors, baseboards, hatch: bl/revisions.suite_rooms) and
# bl/zones/primary_suite.py (furniture, closet fit-out, vestibule) read these numbers; the web data
# (apply_revisions_web.py, place_sweeps.py) should read them too. The primary bath's inside (PRIMARY_BATH_*, BATH_*),
# its window and the skylights are the constants above. Everything is SCENE feet on the architect's plan.
#
# FOR THE BATH'S REVISION (what the suite's revision builds around the bath, and under which names):
#   * the bath's north wall z 18.585 / 18.945 as three plain shell pieces: `<n> Ensuite north / closet south`
#     (x 0..6.925), `<n> Ensuite entry` (the header over the bath door, y from 6.67) and `Primary bath north wall east
#     of the door` (x 9.425..11.318); the door opening is SUITE_BATH_DOOR_X, its liners SUITE_BATH_DOOR_LINER wide
#     either side of each jamb line and SUITE_BATH_DOOR_LINER_PROUD[1] proud of the bath face, head trim to
#     SUITE_BATH_DOOR_HEAD + 0.06; an oak saddle lies in the opening (top SUITE_BATH_SADDLE_Y);
#   * `Primary bath east wall north extension` (x 9.725..10.085, z 18.935..21.015, floor to ceiling) is STILL BUILT
#     exactly as in the ninth round, with the painted baseboards on its two faces: the stretch z 18.945..20.835 of it
#     is the bath's to take out for the niche (cut it down to a header, reshape or remove it; bl/revisions.
#     skirting_trim, which runs last, removes the baseboard pieces that lose their wall). The shared bath's north wall
#     (shell 1845) still ends inside it at x 10.075;
#   * behind it, the former hall closet x 10.085..11.308, z 18.945..20.835: its door opening in the hall wall is closed
#     (the wall is whole, painted), oak floor, a painted baseboard on its north, east and south sides, nothing else
#     (no shelves: the niche's fit-out is the bath's);
#   * every bath-side wall face carries the shell's painted baseboard section (0.05 ft), as before.
SUITE_CEILING = 8.0
SUITE_BEDROOM_CLEAR = (0.225, 11.308, 0.225, 13.225)     # x0, x1, z0, z1: 11'-1" x 13'-0"
SUITE_CLOSET_CLEAR = (0.225, 6.308, 13.585, 18.585)      # inside the walk-in closet: 6'-1" x 5'-0"   (v9 suite; was x1 7.725)
SUITE_ZONE_Z = SUITE_CLOSET_CLEAR[2:]                    # between the bedroom's south wall and the closet / bath wall
SUITE_CLOSET_WALL_X = (6.308, 6.725)                     # the closet's east wall (5 in): closet face, vestibule face   (v9 suite)
SUITE_VESTIBULE_CLEAR = (6.725, 11.308, 13.225, 18.585)  # the vestibule: 4'-7" wide, open to the bedroom at z 13.225   (v9 suite)
SUITE_NOOK_CLEAR = SUITE_VESTIBULE_CLEAR                 # (the ninth round's name of the same room, M14)
# the former hall closet (ninth round), now behind a plain hall wall: the east part of the bath's linen niche, whose
# clear box x 9.725..11.308 and fit-out are the bath's
SUITE_HALL_CLOSET_OLD_CLEAR = (10.085, 11.308, 18.945, 20.835)      # v9 suite (was SUITE_HALL_CLOSET_CLEAR)
SUITE_HALL_CLOSET_OLD_DOOR_Z = (18.945, 20.612)          # v9 suite: where its door D19 was; the hall wall is whole there now
# the bedroom's south wall = the closet's north wall: shell piece 1836, built by the shell at z 12.475..12.835 from
# the west wall to x 5.922; it stands 9 in further south and runs to the closet east wall's vestibule face. The header
# the shell builds over the bedroom opening (1901) goes: the bedroom is open into the vestibule up to the ceiling.
SUITE_NORTH_WALL = 'Retained wall over primary closet'
SUITE_NORTH_HEADER = 'Retained overhead header at open primary bedroom connection'
SUITE_NORTH_WALL_Z = (SUITE_BEDROOM_CLEAR[3], SUITE_CLOSET_CLEAR[2])     # 13.225 / 13.585: bedroom face, closet face
SUITE_NORTH_WALL_OLD_Z = (12.475, 12.835)                # where the shell builds it (the sixth round's place)
SUITE_NORTH_WALL_OLD_X1 = 5.922
SUITE_NORTH_WALL_X1 = SUITE_CLOSET_WALL_X[1]             # 6.725: its east end   (v9 suite; was 8.142)
# the open connection bedroom <-> vestibule (D10, no leaf, no header): x0, x1 on the line z = 13.225
SUITE_BED_OPENING_X = (SUITE_CLOSET_WALL_X[1], SUITE_VESTIBULE_CLEAR[1])     # 6.725..11.308 = 4'-7"
SUITE_BED_OPENING_HEAD = SUITE_CEILING                   # no header: open to the ceiling
# the closet / bath wall: one straight wall from the west wall to the hall wall, solid but for the bath door
SUITE_BATH_WALL_Z = (SUITE_CLOSET_CLEAR[3], 18.945)      # closet / vestibule face, bath face (0.36)
SUITE_BATH_WALL_X1 = SUITE_VESTIBULE_CLEAR[1]            # 11.308: it ends on the hall wall's vestibule face
SUITE_BATH_WALL_OLD_Z = (20.835, 21.195)                 # the bath's north wall until the eighth release: the shell's
SUITE_BATH_WALL_OLD = ('Ensuite north / closet south', 'Ensuite entry', 'Shared bathroom north / walk-in south')
SUITE_BATH_WALL_OLD_X = (5.914, 8.516)                   # ... pieces 1885 | 1903 (header) | 1845 and their two joints
# the bath's east wall (shell piece 1851, from z 21.015). The ninth round's piece that carried it north to the closet /
# bath wall is still built by the suite's revision; the bath's revision opens it for the linen niche (see above).
SUITE_BATH_EAST_WALL = 'Original bath / ensuite divider'
SUITE_BATH_EAST_WALL_X = (9.725, 10.085)                 # bath face, niche / shared bath face
SUITE_BATH_EAST_WALL_OLD_Z0 = 21.015
SUITE_BATH_EAST_WALL_EXT = 'Primary bath east wall north extension'     # v9 suite: the name of that piece
# v9 integrate: decided, and checked on the combined build: this piece stays the suite's to BUILD (whole, as in the
# ninth round) and is the bath's alone to OPEN (bl/revisions._bath_linen_niche cuts it to the stub z 20.835..21.015).
# One owner for the opening: the niche's numbers (BATH_LINEN_NICHE) are not repeated in the suite's constants.
# closet door (D18), vestibule -> closet: a sliding pocket door at the NORTH end of the closet's east wall, 2'-4"; the
# leaf slides SOUTH into the wall (pocket z 15.983..18.40, behind where the open bath door stands). 3/4 in of wall
# between its north (strike) jamb and the closet's north wall.                                              (v9 suite)
#
# v11 closet (first a PREVIEW for the owner, 2026-11-30 evening, DESIGN_V11; live for a day in the withdrawn
# thirteenth round; built for good as the FOURTEENTH round, 2026-12-03), the owner: "can you redesign the
# walkin closet to make it facing north? in other words, it should be facing the bed in the primary bedroom". The
# three lines above describe the tenth and eleventh rounds. Now the closet's one door (D18) is in its NORTH wall, the
# bedroom's south wall (z 13.225 / 13.585, 0.36 thick): bedroom -> closet, the same 2'-4" sliding pocket door, clear
# opening x 3.000..5.333, used from the bedroom side; the leaf slides WEST into the wall (fully open it lies at
# x 0.607..3.000, in the stretch of wall behind the south nightstand). The closet's east wall is one plain wall: the
# opening z 13.650..15.983 is closed and the pocket taken out. Names that CHANGED MEANING with the wall (each marked):
# SUITE_CLOSET_DOOR_AXIS, _C, _Z, _POCKET, suite_closet_walls(), suite_closet_leaf(); new: SUITE_CLOSET_DOOR_WALL,
# _X, _SPAN, _OLD_Z, _OLD_C. Width, head, liners, leaf, slot, staging and pulls are the door's as before.
SUITE_CLOSET_DOOR_W = 2.333
SUITE_CLOSET_DOOR_HEAD = 6.67
SUITE_CLOSET_DOOR_WALL = 'north'                         # v11 closet (new): the closet wall that holds the door ('east' in the tenth and eleventh rounds)
SUITE_CLOSET_DOOR_AXIS = 'x'                             # v11 closet (was 'z'): the opening runs along x in the wall z = SUITE_CLOSET_DOOR_C
SUITE_CLOSET_DOOR_C = (SUITE_NORTH_WALL_Z[0] + SUITE_NORTH_WALL_Z[1]) / 2            # v11 closet (was 6.5165, the east wall's centre line x): 13.405, the north wall's centre line z
SUITE_CLOSET_DOOR_X = (3.000, 3.000 + SUITE_CLOSET_DOOR_W)              # v11 closet (new): 3.000..5.333: pocket jamb (west), strike jamb (east)
SUITE_CLOSET_DOOR_SPAN = SUITE_CLOSET_DOOR_X             # v11 closet (new): the opening ALONG the wall (low jamb, high jamb), whatever SUITE_CLOSET_DOOR_AXIS is
SUITE_CLOSET_DOOR_Z = SUITE_NORTH_WALL_Z                 # v11 closet (was 13.650, 15.983 = the opening along the east wall): now the door's extent in z, ACROSS its wall (bedroom face 13.225, closet face 13.585); the opening is SUITE_CLOSET_DOOR_X
SUITE_CLOSET_DOOR_OLD_Z = (13.650, 13.650 + SUITE_CLOSET_DOOR_W)        # v11 closet (new): 13.650..15.983, where the door was in the east wall; that wall is solid there now
SUITE_CLOSET_DOOR_OLD_C = (SUITE_CLOSET_WALL_X[0] + SUITE_CLOSET_WALL_X[1]) / 2      # v11 closet (new): 6.5165, the east wall's centre line x (the old SUITE_CLOSET_DOOR_C)
SUITE_CLOSET_DOOR_POCKET = 'west'                        # v11 closet (was 'south'): the leaf slides west, into the wall x 0.607..3.000
SUITE_CLOSET_DOOR_LINER = 0.03          # painted jamb liners: this far into the opening (and into the wall) on each side
SUITE_CLOSET_DOOR_LINER_PROUD = 0.035   # liners and head trim stand this far off both wall faces (the house's casing)
SUITE_CLOSET_LEAF_W = 2.393             # 2'-4 3/4" leaf for the 2'-4" opening: closed, it laps 0.09 into the pocket
SUITE_CLOSET_LEAF_T = 0.115             # 1 3/8"
SUITE_CLOSET_LEAF_Y = (0.02, 6.60)
SUITE_CLOSET_SLOT = 0.0695              # half width of the pocket slot between the split jambs (leaf + 0.012 each side)
# The door is shown open with this much of the leaf out of its pocket: 2.00 ft between the leaf's edge and the strike
# jamb's liner. Fully open (flush with the pocket jamb) the leaf ends at z 18.376, 0.21 ft short of the bath wall.
# v11 closet: in the north wall the leaf shows at the opening's WEST side (x 3.000..3.300); fully open its far edge is
# at x 0.607, 0.38 ft short of the west wall's inside face.
SUITE_CLOSET_LEAF_SHOWN = 0.30
SUITE_CLOSET_PULL = (0.14, 2.95, 3.55)  # flush pull on both faces: its centre's inset from the leading edge, y0, y1
# bath door (D08), vestibule -> bath: a hinged door in the closet / bath wall, 2'-6", its west jamb 0.2 ft east of
# the closet wall's vestibule face. Hinge on the WEST jamb at the vestibule face, swinging NORTH into the vestibule.
# (Ninth round: a pocket door from the closet, x 5.022..7.522. Sixth to eighth release: a hinged door from the
# vestibule in the wall z 20.835 / 21.195, x 6.89..9.45, hinged east, swinging into the bath: BATH_DOOR_* above.)
SUITE_BATH_DOOR_W = 2.5
SUITE_BATH_DOOR_HEAD = 6.67
SUITE_BATH_DOOR_AXIS = 'x'                               # the opening runs along x in the wall z = SUITE_BATH_DOOR_C
SUITE_BATH_DOOR_C = (SUITE_BATH_WALL_Z[0] + SUITE_BATH_WALL_Z[1]) / 2                # 18.765
SUITE_BATH_DOOR_X = (6.925, 6.925 + SUITE_BATH_DOOR_W)   # 6.925..9.425: west (hinge) jamb, east jamb   (v9 suite)
SUITE_BATH_DOOR_OLD_X = (5.022, 7.522)                   # v9 suite: the ninth round's pocket-door opening, closed up
SUITE_BATH_DOOR_HINGE = 'west'                           # v9 suite
SUITE_BATH_DOOR_SWING = 'north'                          # v9 suite: into the vestibule
SUITE_BATH_DOOR_OPEN_DEG = 90.0         # v9 suite: 0 = closed, 90 = square to the wall, along the closet wall, 3 in off it
SUITE_BATH_DOOR_LINER = 0.03
SUITE_BATH_DOOR_LINER_PROUD = (0.035, 0.085)             # liners / head trim proud of the wall: vestibule face (the
#                                                          house's casing), bath face (in front of the bath's wall finish)
SUITE_BATH_LEAF_Y = (0.055, 6.60)       # clear of the saddle
SUITE_BATH_SADDLE_Y = 0.04              # oak saddle across the opening (the bath's tile floor is 0.028 above the oak)
SUITE_BATH_LEVER = (0.23, 3.0)          # lever handle on each face: inset from the free edge, height
SUITE_BATH_WALL_STOP = (0.085, 0.06)    # v9 suite: rubber bumper on the closet wall where the open leaf's lever meets it: radius, depth
# door D09, the suite entry: opening in the wall x 11.308..11.668 (shell pieces 3153 north, 3155 header, 3154 south)
SUITE_ENTRY_WALL_X = (11.308, 11.668)                    # vestibule face, hall face
SUITE_ENTRY_SHEET_Z = (15.485, 18.152)                   # the opening on sheet SKA005; built 0.057 further north
SUITE_ENTRY_OLD_Z = (14.752, 18.888)                     # the concept's 4.1 ft opening the shell builds
SUITE_ENTRY_W = 2.667                                    # 2'-8"
SUITE_ENTRY_Z = (15.428, 15.428 + SUITE_ENTRY_W)         # 15.428..18.095: north jamb, south (hinge) jamb
SUITE_ENTRY_HEAD = 6.67
SUITE_ENTRY_AXIS = 'z'
SUITE_ENTRY_C = (SUITE_ENTRY_WALL_X[0] + SUITE_ENTRY_WALL_X[1]) / 2                  # 11.488
SUITE_ENTRY_LINER = 0.03
SUITE_ENTRY_LINER_PROUD = 0.035
SUITE_ENTRY_HINGE = 'south'
SUITE_ENTRY_FACE = 'hall'                                # v9 suite: the wall face the leaf hangs on (was the nook face)
SUITE_ENTRY_SWING = 'east'                               # v9 suite: out into the hall (was 'west', into the nook)
# v9 suite: 0 = closed, 90 = square to the wall (across the hall's end), 180 = flat on the hall wall. Shown folded back
# onto a baseboard stop: the leaf covers the hall wall z 18.07..20.66 and blocks nothing (the lever on its wall side
# stands 0.09 ft off the wall).
SUITE_ENTRY_OPEN_DEG = 175.0
SUITE_ENTRY_STOP = (2.30, 0.24)         # v9 suite: the baseboard stop: distance along the leaf from its hinge edge, height
SUITE_DOOR_HINGE_GAP = 0.01             # the suite's two hinged doors: joint between the leaf's hinge edge and its liner
SUITE_DOOR_HINGE_PIN = 0.012            # the pins' axis stands this far off the leaf's face on the swing side
SUITE_DOOR_LEAF_T = 0.115               # 1 3/8" flush slabs like the other interior doors
SUITE_DOOR_LEAF_Y = (0.02, 6.60)
SUITE_DOOR_HINGE_Y = (0.75, 3.30, 5.85)                  # three butt hinges per leaf (centre heights)
SUITE_ENTRY_LEAF_W = SUITE_ENTRY_W - 2 * SUITE_ENTRY_LINER - 2 * SUITE_DOOR_HINGE_GAP       # 2.587
SUITE_BATH_LEAF_W = SUITE_BATH_DOOR_W - 2 * SUITE_BATH_DOOR_LINER - 2 * SUITE_DOOR_HINGE_GAP   # 2.42   (v9 suite)
SUITE_ENTRY_LEVER = (0.23, 3.0)         # lever handle on each face: inset from the free edge, height
# Repair at the hall face of the suite entry wall (not a design change): Bedroom 2's doorless entry D12 (header shell
# piece 'Bedroom 2 entry', z 14.75..15.11) has no west jamb; its opening runs to this wall's hall face, but the
# header stopped 0.113 ft short of it (x 11.781), a slot from the head to the ceiling. The header is carried to the
# wall, and the wall's hall-side baseboard, which the shell builds in two pieces with a 0.04 ft joint at z 14.93, is
# closed.
SUITE_BED2_HEADER = 'Bedroom 2 entry'                    # shell piece 1902: its west end goes to SUITE_ENTRY_WALL_X[1]
SUITE_BED2_HEADER_OLD_X0 = 11.781
# attic access hatch (sheet SKA002: "(E) 30X22 ATTIC ACCESS"; Option B and the owner's marks are silent): x0, x1, z0,
# z1. It lies inside the vestibule's ceiling and stays where it is.
SUITE_ATTIC_HATCH = (8.65, 10.49, 13.33, 15.82)
# the bedroom's two west windows, "2640 CASE" on sheet SKA005: one casement sash each, 2'-6" x 4'-0". W15 (north of
# the bed; until the eighth release z 1.107..3.937, sill 2'-6") and W14 (south of it; z 9.197..12.071, sill 2'-6").
SUITE_WIN_Z = {'W15': (0.694, 3.194), 'W14': (10.257, 12.757)}
SUITE_WIN_Y = (3.0, 7.0)                                 # sill, head (scaled from SKA006's west elevation)
SUITE_WIN_OLD_Z = {'W15': (1.107, 3.937), 'W14': (9.197, 12.071)}       # the openings the shell builds
SUITE_WIN_OLD_Y = (2.5, 7.0)
# Both are built in the manner of the shell's W14 (and of the bath's W13): painted liners through the wall, a white
# stone sill that projects into the room, a slim sash and one pane; bl/revisions.white_windows makes the sash white
# and lays out the grid bars (2 x 3 lites).
SUITE_WIN_LINERS = (0.09, 0.11)         # painted liners: jambs, head / sill
SUITE_WIN_SASH_X = (-0.04, 0.07)        # the sash, as the shell's: depth through the wall
SUITE_WIN_SASH = (0.059, 0.075)         # its stiles, its rails
SUITE_WIN_GLASS_X = (-0.042, -0.007)
SUITE_WIN_HINGE = {'W15': 'north', 'W14': 'south'}       # the casement's hinge stile: each sash opens away from the bed


def suite_closet_walls():
    """v11 closet (MEANING CHANGED; in the tenth and eleventh rounds: the three pieces of the east wall round the door
    in it). The wall pieces the suite's revision ADDS round the walk-in closet [(name, x0, x1, y0, y1, z0, z1)]: its
    east wall, one plain piece (it butts on the bedroom's south wall, whose east end is flush with this wall's
    vestibule face), and the two new pieces of its NORTH wall, which holds the door now: the header over the door and
    the wall east of it. The wall WEST of the door, into which the leaf slides, is the shell piece SUITE_NORTH_WALL
    itself, cut back to the pocket jamb: suite_existing_walls()."""
    x0, x1 = SUITE_CLOSET_WALL_X
    z0, z1 = SUITE_CLOSET_CLEAR[2:]
    n0, n1 = SUITE_NORTH_WALL_Z                                                                    # v11 closet
    d0, d1 = SUITE_CLOSET_DOOR_X                                                                   # v11 closet (was SUITE_CLOSET_DOOR_Z)
    return [('Primary closet east wall', x0, x1, 0.0, SUITE_CEILING, z0, z1),                      # v11 closet (was three pieces)
            ('Primary closet north wall door header', d0, d1, SUITE_CLOSET_DOOR_HEAD, SUITE_CEILING, n0, n1),         # v11 closet (new)
            ('Primary closet north wall east of the door', d1, SUITE_NORTH_WALL_X1, 0.0, SUITE_CEILING, n0, n1)]      # v11 closet (new)


def suite_bath_walls():
    """v9 suite. The closet / bath wall [(name, x0, x1, y0, y1, z0, z1)]: the wall west of the bath door (shell piece
    1885, moved; it is solid where the ninth round's pocket door was), the header over the door (1903, moved), the
    wall east of it to the hall wall, and the ninth round's piece that carries the bath's east wall north to it,
    which the bath's revision opens for the linen niche."""
    z0, z1 = SUITE_BATH_WALL_Z
    d0, d1 = SUITE_BATH_DOOR_X
    top = SUITE_CEILING
    ex0, ex1 = SUITE_BATH_EAST_WALL_X
    return [(SUITE_BATH_WALL_OLD[0], 0.0, d0, 0.0, top, z0, z1),
            (SUITE_BATH_WALL_OLD[1], d0, d1, SUITE_BATH_DOOR_HEAD, top, z0, z1),
            ('Primary bath north wall east of the door', d1, SUITE_BATH_WALL_X1, 0.0, top, z0, z1),
            (SUITE_BATH_EAST_WALL_EXT, ex0, ex1, 0.0, top, z1, SUITE_BATH_EAST_WALL_OLD_Z0)]


def suite_hall_walls():
    """v9 suite. The suite / hall wall x 11.308..11.668 around the suite entry [(name, x0, x1, y0, y1, z0, z1)]:
    north of it (shell piece 3153), its header (3155) and the wall south of it (3154), which is whole again to the
    shared bath's north wall's centre line: the hall closet's door opening is closed up."""
    x0, x1 = SUITE_ENTRY_WALL_X
    e0, e1 = SUITE_ENTRY_Z
    top = SUITE_CEILING
    return [('Aligned primary-suite east wall — north', x0, x1, 0.0, top, 12.655, e0),
            ('Aligned primary-suite entry header', x0, x1, SUITE_ENTRY_HEAD, top, e0, e1),
            ('Aligned primary-suite east wall — south', x0, x1, 0.0, top, e1, SUITE_BATH_EAST_WALL_OLD_Z0)]


def suite_existing_walls():
    """Existing shell / SCENE wall objects the suite's revision reshapes: {name: (x0, x1, y0, y1, z0, z1)} as they are
    afterwards. (The header SUITE_NORTH_HEADER is removed; the bath's east wall SUITE_BATH_EAST_WALL keeps its box.)
    v11 closet: SUITE_NORTH_WALL ends at the closet door's pocket jamb (x 3.000; it ran to SUITE_NORTH_WALL_X1); the
    header over the door and the wall east of it are new pieces: suite_closet_walls()."""
    n0, n1 = SUITE_NORTH_WALL_Z
    out = {SUITE_NORTH_WALL: (0.0, SUITE_CLOSET_DOOR_X[0], 0.0, SUITE_CEILING, n0, n1),      # v11 closet (x1 was SUITE_NORTH_WALL_X1)
           'Shared bathroom north / walk-in south': (SUITE_BATH_EAST_WALL_X[1], 12.237, 0.0, SUITE_CEILING) + SUITE_BATH_WALL_OLD_Z}
    for row in suite_bath_walls()[:2] + suite_hall_walls():
        out[row[0]] = row[1:]
    return out


def _suite_pocket_leaf(name, axis, c, t, jamb, into, shown, w, y):
    """A pocket door leaf: it lies in the wall whose centre line is `c` (the opening runs along `axis`), `shown` ft
    of it out of the pocket whose mouth is at `jamb`; `into` = +1 when the pocket lies on the + side of the mouth.
    Dict with `name`, `center` (x, y, z), `size` (along x, height, along z), `rot` 0 and `aabb`."""
    lead = jamb - into * shown
    a0, a1 = sorted((lead, lead + into * w))
    b0, b1 = c - t / 2, c + t / 2
    x0, x1, z0, z1 = (a0, a1, b0, b1) if axis == 'x' else (b0, b1, a0, a1)
    return {'name': name, 'center': ((x0 + x1) / 2, (y[0] + y[1]) / 2, (z0 + z1) / 2), 'size': (x1 - x0, y[1] - y[0], z1 - z0),
            'rot': 0.0, 'aabb': (x0, x1, y[0], y[1], z0, z1), 'lead': lead}


def suite_closet_leaf(shown=None):
    """The closet's pocket door leaf with `shown` ft of it out of the pocket (default SUITE_CLOSET_LEAF_SHOWN; the
    opening's width = closed, 0 = flush with the pocket jamb). v11 closet: the leaf lies in the closet's NORTH wall
    and its pocket is WEST of the opening (tenth and eleventh rounds: in the east wall, the pocket south)."""
    s = SUITE_CLOSET_LEAF_SHOWN if shown is None else shown
    return _suite_pocket_leaf('Primary closet pocket door leaf (open)', SUITE_CLOSET_DOOR_AXIS, SUITE_CLOSET_DOOR_C,      # v11 closet
                              SUITE_CLOSET_LEAF_T, SUITE_CLOSET_DOOR_X[0], -1.0, s, SUITE_CLOSET_LEAF_W, SUITE_CLOSET_LEAF_Y)   # v11 closet (was _Z[1], +1: the pocket south)


def _suite_swing_leaf(name, pivot, along0, through0, w, open_deg, y=None):
    """v9 suite. A hinged leaf, like laundry_leaf(): it turns about its hinge pins, which stand at `pivot` (x, z) on
    the joint between its hinge edge and the jamb liner, SUITE_DOOR_HINGE_PIN proud of its face on the swing side;
    closed, that face is flush with the liners' edge. `along0` = unit vector in plan from the hinge edge to the free
    edge of the CLOSED leaf, `through0` = from its swing-side face into the wall. Returns a dict: `name`, `pivot`,
    unit vectors `along` and `through` at `open_deg`, `corner` (x, z) = the leaf's hinge-edge / swing-side-face
    corner, `rot` (radians about +Y, the SCENE object / ctx.box_c convention), the leaf box as `center` (x, y, z) +
    `size` (width, height, thickness), its axis-aligned bounds `aabb` (x0, x1, y0, y1, z0, z1) and `deg`."""
    px, pz = pivot
    # the leaf opens toward -through0: the sense of rotation that takes along0 there
    s = 1.0 if (-along0[1] * -through0[0] + along0[0] * -through0[1]) > 0 else -1.0
    a = s * math.radians(open_deg)
    ca, sa = math.cos(a), math.sin(a)

    def turn(v):
        return (v[0] * ca - v[1] * sa, v[0] * sa + v[1] * ca)
    along, through = turn(along0), turn(through0)
    u0, v0 = SUITE_DOOR_HINGE_GAP / 2, SUITE_DOOR_HINGE_PIN
    th = SUITE_DOOR_LEAF_T
    y0, y1 = SUITE_DOOR_LEAF_Y if y is None else y

    def at(u, v):
        return px + along[0] * (u0 + u) + through[0] * (v0 + v), pz + along[1] * (u0 + u) + through[1] * (v0 + v)
    cx, cz = at(w / 2, th / 2)
    cs = [at(u, v) for u in (0.0, w) for v in (0.0, th)]
    xs, zs = [c[0] for c in cs], [c[1] for c in cs]
    return {'name': name, 'pivot': (px, pz), 'corner': at(0.0, 0.0), 'along': along, 'through': through,
            'rot': math.atan2(-along[1], along[0]), 'center': (cx, (y0 + y1) / 2, cz), 'size': (w, y1 - y0, th),
            'aabb': (min(xs), max(xs), y0, y1, min(zs), max(zs)), 'deg': open_deg,
            'along0': along0, 'through0': through0,         # the closed leaf's frame (the door frame's)
            'corner0': (px + along0[0] * u0 + through0[0] * v0, pz + along0[1] * u0 + through0[1] * v0)}


def suite_entry_leaf(open_deg=None):
    """v9 suite. The suite entry's leaf (D09) at `open_deg` (default SUITE_ENTRY_OPEN_DEG; 0 = closed, 90 = square to
    the wall, across the hall's end, 180 = flat on the hall wall): hinged on the south jamb at the HALL face,
    swinging east into the hall."""
    a = SUITE_ENTRY_OPEN_DEG if open_deg is None else open_deg
    pivot = (SUITE_ENTRY_WALL_X[1] + SUITE_ENTRY_LINER_PROUD + SUITE_DOOR_HINGE_PIN,
             SUITE_ENTRY_Z[1] - SUITE_ENTRY_LINER - SUITE_DOOR_HINGE_GAP / 2)
    leaf = _suite_swing_leaf('Primary suite entry door leaf (open)' if a else 'Primary suite entry door leaf', pivot,
                             (0.0, -1.0), (-1.0, 0.0), SUITE_ENTRY_LEAF_W, a)
    leaf['out'] = 1.0
    return leaf


def suite_bath_leaf(open_deg=None):
    """v9 suite. The bath door's leaf (D08) at `open_deg` (default SUITE_BATH_DOOR_OPEN_DEG; 0 = closed, 90 = square
    to the wall, standing along the closet wall): hinged on the west jamb at the vestibule face, swinging north
    into the vestibule."""
    a = SUITE_BATH_DOOR_OPEN_DEG if open_deg is None else open_deg
    pivot = (SUITE_BATH_DOOR_X[0] + SUITE_BATH_DOOR_LINER + SUITE_DOOR_HINGE_GAP / 2,
             SUITE_BATH_WALL_Z[0] - SUITE_BATH_DOOR_LINER_PROUD[0] - SUITE_DOOR_HINGE_PIN)
    return _suite_swing_leaf('Primary bath door leaf (open)' if a else 'Primary bath door leaf', pivot,
                             (1.0, 0.0), (0.0, 1.0), SUITE_BATH_LEAF_W, a, y=SUITE_BATH_LEAF_Y)


# ---------------------------------------------------------------------------------------------------------------------
# Seventh round (2026-11-21), the owner: "Set all windows to white color, and it should have grid line for these
# windows". bl/revisions.white_windows reads these numbers and works on every window and glazed door of the built
# model (W01..W15, W17 and the living room's garden door D14; the skylights W16, W18..W20 are left alone).
WINDOW_WHITE = 'window_white'             # bl/materials.py: satin white frames, sashes and grid bars
WINDOW_FRAME_WAS = 'black_aluminum'       # the frame material until the sixth round (the skylights keep it)
WINDOW_GLASS = ('M_glass_clear', 'M_glass_frosted')      # a window pane: an upright piece of this glass in `openings`
# v18 bath (eighteenth round): a pane made of two pieces of glass in ONE sash, one above the other with no frame member
# between them (the primary bath's W13: clear above the middle grid bar, frosted below it). The pieces are laid out
# as the one pane they make, so that the grid is the whole sash's. Pane names; group 1 names the pane.
WINDOW_PANE_PARTS = (r'^(W13 glass) (upper|lower)$',)
WINDOW_SKIP = r'skylight'                 # objects of `openings` that are no window (names)
# Grid bars (simulated divided lites): 7/8 in wide, on both faces of the glass and 0.03 ft proud of each (less where
# a sash is shallower than that, e.g. the slider's panels), with a small chamfer.
WINDOW_BAR_W = 0.073
WINDOW_BAR_PROUD = 0.03
WINDOW_BAR_BEVEL = 0.006
# The house's lite: 14 in wide x 16 1/2 in tall (width : height = 0.85). Every sash is divided into the whole number
# of columns and rows that brings its lites closest to it; no lite may be wider than 1.2 x its height. An upper tier
# lower than 0.6 x the tier under it is a transom: one row, the columns of the sash below.
WINDOW_LITE = (14.0 / 12.0, 16.5 / 12.0)
WINDOW_LITE_MAX_RATIO = 1.2
WINDOW_TRANSOM_RATIO = 0.6
# The kitchen's W08 keeps the grid it had as a black steel window, 2 x 4 lites in each of its three sashes: the
# owner's own kitchen-window picture (styles/kitchen window.jpg), and the house's proportion at a smaller size
# (10.5 x 12.8 in). Pane name -> (columns, rows) per sash.
WINDOW_GRID_KEEP = {r'^W08 glass$': (2, 4)}
# The black bars the kitchen zone built until the sixth round (removed if an old zone still builds them).
WINDOW_OLD_BARS = r'^kd W08 muntin panel'
# Window pieces of the room zones that take the frames' white: the primary bath's stool under W13's dry lite (oak
# until the sixth round) and the post on W13's mullion that carries the shower glass. Also the pull bar on the
# primary bedroom slider's meeting stile (1.6 ft of matte black metal until the review of the seventh round: on the
# white door it read, from across the room and from the garden, as one frame piece left black).
WINDOW_WHITE_ALSO = (r'^A0 window stool', r'^A0 window mullion post$', r'^Primary slider pull$')
# Centre mullions that bl/warp.py left off centre (it maps each piece with the room its own centre lies in): Bedroom
# 2's rear window W02 (0.13 ft east of the middle) and the Bedroom 3 bathroom's W11 (0.18 ft south). Pane names.
WINDOW_MULLION_CENTRE = (r'^\d+ Bedroom 2 — rear wall$', r'^\d+ Ensuite privacy window glazing$')
# Roller shades: "<tag> cassette / fabric / hem bar / bar". A shade that stands in or beyond its window's bars is put
# back square to the pane, 0.01 ft on the room side of the bars (the bay's three shades stood outside the glass and
# 2.4 degrees off its canted sides since the conversion; W10's and W12's cassettes reached 0.003 ft into the bars).
WINDOW_SHADES = r'^(.*\bshade\b.*?) (cassette|fabric|hem bar|bar)$'
WINDOW_HOUSE_CENTRE = (20.0, 27.0)        # a point inside the house (plan x, z): tells a pane's room side


# =====================================================================================================================
# nineteenth round (sizes/latestDesign.pdf)
#
# The whole house on the architect's set of 08 DEC 2026 (HW Architecture, "FOR DESIGN DEVELOPMENT": A2.0 site / roof
# plan, A2.1 floor plan, A3.0 elevations, SKA004 perspective). The owner, 2026-12-10: "update the model and the
# design based on that design layout exactly"; asked what wins over earlier requests: "The PDF everywhere".
#
# This block is the round's numbers as data: the room table, the walls the round builds or moves, the schedules of
# doors, windows and skylights, and the levels. Plain tuples and dicts, no bpy; every name starts with V19_.
# The build reads it (bl/rev19/, bl/revisions.white_windows, the suite's and the outside's code); check_holes.py
# reads V19_FLOORS and V19_CEILINGS; the data stage will read it for the web data. Nothing above this block was
# renamed or removed: place_sweeps.py and apply_revisions_web.py still read the earlier rounds' constants.
#
# Plan feet in the model's frame: x west to east, y up (0 = the house floor), z north (rear, garden) to south
# (street). A BOX is (x0, x1, y0, y1, z0, z1). A plan RECTANGLE is (x0, x1, z0, z1). A pair like (20.778, 21.195) is
# two faces, the lower coordinate first.
#
# MEANS, the one way a face or a wall reaches its place (keys `means` and `area` below):
#   'stays'  the live model has it there already (relayout.py's maps as they were, or an earlier revision that still
#            runs); nothing is built or moved for it
#   'map'    relayout.py's maps carry it there since this round (Z_LEFT for the wing's chain, Z_MID for the entry
#            wall): shell, zones written in concept feet and the web data move together
#   'after'  built after the warp, in plan feet, by the area named in `area` ('suite', 'north', 'great', 'south',
#            'outside'): a copy of a wall reshaped (bl/rev19/kit.py), a hole, a ceiling
# A room row's `means` tells how its faces that MOVE reach their place; faces that stay are not named again.

V19_WALL_NEW = 5.0 / 12.0           # 0.4167: a partition this round builds or moves (the sheet draws every wall 5 in)
V19_WALL_OUTER = 0.45               # an outer wall, also one this round builds or moves
V19_WALL_OLD = 0.36                 # a partition that stays keeps this
V19_STUCCO = 0.065                  # the stucco skin outside the wall box on the street-facing walls
V19_CEILING = 8.0                   # the house's flat ceiling, underside
V19_FOYER_CEILING = 10.0            # the foyer's, underside (slab 10.00 .. 10.12)
V19_FOYER_WALL_TOP = 10.12          # the foyer's side walls and the entry wall rise to here inside (outside builds on)
V19_DOOR_HEAD = 6.67                # every interior door's head, 6'-8"
# The house's interior door kit (Part 6 rule 4), as the suite's and the laundry closet's doors are built: painted
# liners this far into the cut, proud of a plain wall face and of a tiled one; the joint between the leaf's hinge
# edge and its liner; the hinge pins' axis proud of the leaf's face on the swing side; the flush slab leaf.
V19_DOOR_KIT = dict(liner=0.03, liner_proud=0.035, liner_proud_tiled=0.085, hinge_gap=0.01, hinge_pin=0.012,
                    leaf_t=0.115, leaf_y=(0.02, 6.60), hinge_y=(0.75, 3.30, 5.85), lever=(0.23, 3.0))
# The house's one-sash casement kit (rule 5: W11, W13, W14, W15): its glass stands this far inside the wall opening
# at the jambs, and at sill and head (liners and sash: SUITE_WIN_LINERS, SUITE_WIN_SASH above).
V19_CASEMENT_KIT_GLASS = (0.150, 0.175)

# ---- levels (Part 6 section 6, last paragraph). y of the surface a person stands on.
V19_LEVELS = {
    'house': 0.0,                   # the house floor
    'garage': -0.917,               # the garage floor, -0'-11"
    'garage_step': -0.458,          # the step at the foyer door, -0'-5 1/2"
    'porch': -0.417,                # the porch slab in the entry recess, -0'-5"
    'landing': -0.583,              # both rear landings, -0'-7"
    'grade_street': -0.917,         # the ground for z at or south of V19_GRADE_BREAK_Z
    'grade_rear': -1.167,           # the ground at the rear wall's outer face and beyond
    'screed': -0.417,               # the stucco ends on this line; the concrete band shows below it
}
V19_GRADE_BREAK_Z = 11.608          # south of it the ground is level at grade_street; north of it it falls in a
V19_GRADE_REAR_Z = -0.225           # straight line to grade_rear at this z (the rear wall's outer face)
# The floors that are not at the house's level: (name, y of the top, plan rectangle). The first rectangle that
# holds a point gives its level; elsewhere the floor is at 0. check_holes.py reads this.
V19_FLOORS = (
    ('garage step', -0.458, (21.578, 22.578, 31.418, 35.085)),
    ('garage', -0.917, (21.578, 39.195, 31.418, 52.335)),
    ('porch slab', -0.417, (15.535, 21.218, 46.672, 52.570)),
    ('rear landing, primary', -0.583, (2.106, 9.106, -3.225, -0.225)),
    ('rear landing, living', -0.583, (23.299, 27.799, -3.225, -0.225)),
)
# The ceilings that are not flat at 8 ft: (name, kind, plan rectangle, heights). kind 'flat': heights = (underside,);
# kind 'vault': heights = (springing at the two long walls, ridge), the ridge along z on the rectangle's middle x.
# check_holes.py accepts a ceiling surface at these heights over these rectangles.
V19_CEILINGS = (
    ('foyer', 'flat', (15.445, 21.218, 28.362, 46.222), (10.0,)),
    ('bedroom 3', 'vault', (0.225, 15.085, 42.055, 52.055), (8.0, 11.096)),
    ('bedroom 3 bay', 'flat', (0.225, 15.085, 52.055, 53.555), (7.6,)),     # twentieth round: the bay's new outline
)

# ---- room table (Part 6 section 6 with Part 0 section 0.7: the hall is z 15.110 .. 20.778). Inside faces.
# One dict per row, in the table's order. Keys:
#   key      short name used by the code          kind   'room', 'space' (open floor without a tour room) or 'wall'
#   id       the tour's room id, or None          name   the tour's name       sheet  the label on A2.1, or None
#   x, z     the inside faces (x0, x1), (z0, z1); for a wall its two faces and its length
#   size     the inside size as the sheet's string reads          ceiling  underside in ft, or a word
#   means, area   see MEANS above                 how    which faces move and by what
#   t        (walls) thickness
V19_ROOM_TABLE = (
    dict(key='primary_bedroom', kind='room', id='M01', name='Primary bedroom', sheet='(N) PRI. BEDROOM',
         x=(0.225, 11.308), z=(0.225, 13.225), size='11\'-1" x 13\'-0"', ceiling=8.0, means='stays', area='suite',
         how='as built since the ninth round: the suite\'s step suite_rooms moves the south wall after the warp'),
    dict(key='walk_in_closet', kind='room', id='M05', name='Walk-in closet', sheet='(N) W.I.C',
         x=(0.225, 6.225), z=(13.585, 18.585), size='6\'-0" x 5\'-0"', ceiling=8.0, means='after', area='suite',
         how='the east face moves 1 in west with the wall beside it'),
    dict(key='closet_vestibule_wall', kind='wall', id=None, name='Closet / vestibule wall', sheet=None,
         x=(6.225, 6.642), z=(13.585, 18.585), t=V19_WALL_NEW, means='after', area='suite',
         how='suite_rooms builds it 1 in further west (SUITE_CLOSET_WALL_X)'),
    dict(key='vestibule', kind='room', id='M14', name='Vestibule', sheet=None,
         x=(6.642, 11.308), z=(13.225, 18.585), size='4\'-8" x 5\'-4 5/16"', ceiling=8.0, means='after', area='suite',
         how='the west face moves with the wall; no attic hatch'),
    dict(key='primary_bath', kind='room', id='M03', name='Primary bathroom', sheet='(N) PRI. BATH',
         x=(0.225, 9.725), z=(18.945, 28.362), size='9\'-6" x 9\'-5"', ceiling=8.0, means='stays', area='suite',
         how='as built'),
    dict(key='linen_recess', kind='space', id=None, name='Linen cabinet recess of the primary bath', sheet=None,
         x=(9.725, 11.308), z=(18.945, 20.778), size='1\'-7" x 1\'-10"', ceiling=6.67, means='after', area='suite',
         how='the south face moves 11/16 in north with the shared bath\'s north wall; closed by a front at x 9.725'),
    dict(key='bedroom2', kind='room', id='M02', name='Bedroom 2', sheet='(E) BEDROOM #1',
         x=(11.668, 22.168), z=(0.225, 12.475), size='10\'-6" x 12\'-3"', ceiling=8.0, means='after', area='north',
         how='the south wall runs the room\'s full width; the entry alcove leaves the room'),
    dict(key='bedroom2_closet', kind='room', id=None, name='Bedroom 2 closet', sheet='(E) CLO. #1',
         x=(15.335, 22.168), z=(12.835, 14.750), size='6\'-10" x 1\'-11"', ceiling=8.0, means='after', area='north',
         how='the west face moves 2\'-1" west with its wall'),
    dict(key='bedroom2_closet_west_wall', kind='wall', id=None, name='Bedroom 2 closet, west wall', sheet=None,
         x=(14.918, 15.335), z=(12.835, 15.110), t=V19_WALL_NEW, means='after', area='north',
         how='the map X_REAR still carries the concept\'s wall to x 17.058 .. 17.418; north takes that one away'),
    dict(key='hall_leg', kind='space', id=None, name='Hall leg in front of the Bedroom 2 door', sheet=None,
         x=(11.668, 14.918), z=(12.835, 15.110), size='3\'-3" x 2\'-3 5/16"', ceiling=8.0, means='after', area='north',
         how='open to the hall: the header 1902 goes'),
    dict(key='hall', kind='room', id=None, name='Hall', sheet=None,
         x=(11.668, 22.528), z=(15.110, 20.778), size='10\'-10 5/16" x 5\'-8"', ceiling=8.0, means='after',
         area='north', how='the south face moves 11/16 in north: the shared bath\'s north wall is built thicker on '
                           'its hall face; the maps\' breakpoint 20.835 stays'),
    dict(key='hall_south_run', kind='space', id=None, name='Hall, south run to the foyer', sheet=None,
         x=(15.445, 22.528), z=(20.778, 28.362), size=None, ceiling=8.0, means='stays', area='north',
         how='as built; it starts on the hall\'s new south line'),
    dict(key='shared_bath_north_wall', kind='wall', id=None, name='Shared bath north wall', sheet=None,
         x=(9.725, 15.445), z=(20.778, 21.195), t=V19_WALL_NEW, means='after', area='north',
         how='north: shell 1845, 1846, 1850 from x 10.075 to 15.445; suite: the stub x 9.725 .. 10.075'),
    dict(key='shared_bath', kind='room', id='M04', name='Shared bathroom', sheet='(E) BATH #1',
         x=(10.085, 15.085), z=(21.195, 28.362), size='5\'-0" x 7\'-2"', ceiling=8.0, means='stays', area='north',
         how='as built'),
    dict(key='great_room', kind='room', id=None, name='Great room', sheet='(E) LIVING ROOM, (N) DINING ROOM, (N) KITCHEN',
         x=(22.528, 39.195), z=(0.225, 31.058), size='16\'-8" x 30\'-10"', ceiling=8.0, means='stays', area='great',
         how='as built; its openings are cut again after the warp'),
    dict(key='chimney_breast', kind='wall', id=None, name='Chimney breast', sheet=None,
         x=(38.862, 39.195), z=(11.642, 16.642), t=0.333, means='after', area='great', how='new, floor to ceiling'),
    dict(key='fridge_stub', kind='wall', id=None, name='Wall stub at the refrigerator', sheet=None,
         x=(21.218, 21.635), z=(28.362, 31.058), t=V19_WALL_NEW, means='after', area='great', how='new, to 8 ft'),
    dict(key='bedroom4', kind='room', id='M07', name='Bedroom 4', sheet='(N) BEDROOM #2 / OFFICE',
         x=(0.225, 15.085), z=(28.722, 36.222), size='14\'-10 3/8" x 7\'-6"', ceiling=8.0, means='map', area='south',
         how='the south face: Z_LEFT 37.472 -> 36.222. Less the laundry closet and its walls, x 11.725 .. 15.085, '
             'z 28.722 .. 32.139'),
    dict(key='laundry', kind='room', id='M13', name='Laundry closet', sheet='W / D',
         x=(12.085, 15.085), z=(28.722, 31.722), size='3\'-0" x 3\'-0"', ceiling=8.0, means='after', area='south',
         how='the south face moves 2 in south; its south wall is 5 in, z 31.722 .. 32.139'),
    dict(key='partition_b4', kind='wall', id=None, name='Partition, Bedroom 4 to the bath / closet band', sheet=None,
         x=(0.0, 15.265), z=(36.222, 36.639), t=V19_WALL_NEW, means='map', area='south',
         how='Z_LEFT 37.472 / 37.832 -> 36.222 / 36.639; its holes and the niche recess: south, after the warp'),
    dict(key='bed3_bath', kind='room', id='M09', name='Bedroom 3 bathroom', sheet='(N) BATH #2',
         x=(0.225, 8.475), z=(36.639, 41.639), size='8\'-3" x 5\'-0"', ceiling=8.0, means='map', area='south',
         how='both faces by Z_LEFT'),
    dict(key='bed4_closet', kind='room', id='M12', name='Bedroom 4 reach-in closet', sheet='(N) CLO. #2',
         x=(8.835, 15.085), z=(36.639, 38.930), size='6\'-3" x 2\'-3 1/2"', ceiling=8.0, means='map', area='south',
         how='both faces by Z_LEFT'),
    dict(key='closet_divider', kind='wall', id=None, name='Divider between the two closets', sheet=None,
         x=(8.835, 15.085), z=(38.930, 39.347), t=V19_WALL_NEW, means='map', area='south',
         how='Z_LEFT 39.832 / 40.192 -> 38.930 / 39.347'),
    dict(key='bed3_closet', kind='room', id='M10', name='Bedroom 3 closet', sheet='(N) CLO. #3',
         x=(8.835, 15.085), z=(39.347, 41.639), size='6\'-3" x 2\'-3 1/2"', ceiling=8.0, means='map', area='south',
         how='both faces by Z_LEFT'),
    dict(key='partition_b3', kind='wall', id=None, name='Partition, the bath / closet band to Bedroom 3', sheet=None,
         x=(0.0, 15.265), z=(41.639, 42.055), t=V19_WALL_NEW, means='map', area='south',
         how='Z_LEFT 42.832 / 43.192 -> 41.639 / 42.055; its holes: south, after the warp'),
    dict(key='bedroom3', kind='room', id='M08', name='Bedroom 3', sheet='(N) BEDROOM #3',
         x=(0.225, 15.085), z=(42.055, 52.055), size='14\'-10 3/8" x 10\'-0"', ceiling='vault', means='map',
         area='south', how='both faces by Z_LEFT; the vault (8.000 at the walls, 11.096 at the ridge on x 7.655): '
                           'south, after the warp'),
    # twentieth round (sizes/lastEdition.pdf, A2.1): the bay is the whole street end of the wing. Its mouth is the
    # room's width, its two canted walls start on the room's two street corners, its front stands 1'-6" out
    dict(key='bay', kind='space', id=None, name='Bay of Bedroom 3', sheet=None,
         x=(0.225, 15.085), z=(52.055, 53.555), size='mouth 14\'-10 3/8", front 6\'-0", 1\'-6" deep', ceiling=7.6,
         means='after', area='south', how='the concept\'s glazed bay is taken away and the bay built new; front '
                                           'x 4.655 .. 10.655'),
    dict(key='wing_street_wall', kind='wall', id=None, name='Wing street wall', sheet=None,
         x=(-0.225, 15.535), z=(52.055, 52.505), t=V19_WALL_OUTER, means='map', area='south',
         how='Z_LEFT 53.832 / 54.282 -> 52.055 / 52.505 (stucco face 52.570); below 8 ft it is the bay\'s mouth '
             'under a header, above 8 ft the gable: south'),
    dict(key='foyer', kind='room', id='M11', name='Foyer', sheet='(N) FOYER',
         x=(15.445, 21.218), z=(28.722, 46.222), size='5\'-9 1/4" x 17\'-6"', ceiling=10.0, means='map', area='south',
         how='the south face: Z_MID 46.722 -> 46.222; the 10 ft ceiling from z 28.362: south, after the warp'),
    dict(key='entry_wall', kind='wall', id=None, name='Entry wall', sheet=None,
         x=(15.265, 21.398), z=(46.222, 46.672), t=V19_WALL_OUTER, means='map', area='south',
         how='Z_MID 46.722 / 47.082 -> 46.222 / 46.672; its openings and its height to 10.12: south, after the warp'),
    dict(key='wing_recess_wall', kind='wall', id=None, name='Wing\'s east wall beside the entry recess', sheet=None,
         x=(15.085, 15.535), z=(46.447, 52.280), t=V19_WALL_OUTER, means='after', area='south',
         how='shell 3352: x stays, the south end comes by Z_LEFT (52.280); the north end is cut back to 46.447 by south'),
    dict(key='entry_recess', kind='space', id=None, name='Entry recess', sheet=None,
         x=(15.535, 21.218), z=(46.672, 52.570), size='5\'-8 3/16" wide', ceiling='open', means='after',
         area='outside', how='open to z 52.570 on the west side and 52.850 on the east; slab at -0.417'),
    dict(key='garage', kind='room', id=None, name='Garage', sheet='(E) GARAGE',
         x=(21.578, 39.195), z=(31.418, 52.335), size='17\'-7 3/8" x 20\'-11"', ceiling=8.0, means='after',
         area='outside', how='the walls stay; the floor drops to -0.917'),
)
V19_ROOMS = {r['key']: r for r in V19_ROOM_TABLE}       # the same rows by key

# ---- the walls this round builds or moves, as boxes (x0, x1, y0, y1, z0, z1). A hole in a wall is in V19_DOORS /
# V19_WINDOWS; `shell` names the live shell pieces the wall is made of or replaces (index and name's start).
# Keys: box, t (thickness), means, area, item, shell, note.
# A box is the wall's OUTLINE, as its item writes it. Where two of these walls meet, both boxes hold the corner
# (bedroom2_closet_west and hall_north share x 14.918 .. 15.335, z 14.750 .. 15.110; laundry_south and laundry_west
# share x 11.725 .. 12.085, z 31.722 .. 32.139). Build one piece up to the other's face, as the live build does;
# two full boxes in one corner would put coplanar faces on top of each other.
V19_WALLS = {
    # suite
    'closet_vestibule': dict(box=(6.225, 6.642, 0.0, 8.0, 13.585, 18.585), t=V19_WALL_NEW, means='after', area='suite',
                             item='V19-SUITE-02', shell=('Primary closet east wall',), note='1 in west of the live wall'),
    'shared_bath_north_stub': dict(box=(9.725, 10.075, 0.0, 8.0, 20.778, 21.195), t=V19_WALL_NEW, means='after',
                                   area='suite', item='V19-SUITE-21', shell=('Primary bath east wall north extension',),
                                   note='the west end of the shared bath\'s north wall; its north face on z 20.778'),
    # north
    'bedroom2_south': dict(box=(11.668, 22.168, 0.0, 8.0, 12.475, 12.835), t=V19_WALL_OLD, means='after', area='north',
                           item='V19-NORTH-02', shell=('1837', '1838', '1842'),
                           note='the live wall (x 17.238 .. 22.168) carried west on its two faces; solid x 11.668 .. '
                                '12.001, 14.668 .. 15.751, 21.751 .. 22.168; over D12 and D13 from 6.67'),
    'bedroom2_closet_west': dict(box=(14.918, 15.335, 0.0, 8.0, 12.835, 15.110), t=V19_WALL_NEW, means='after',
                                 area='north', item='V19-NORTH-04', shell=('1843',),
                                 note='was x 17.058 .. 17.418, z 12.655 .. 14.930'),
    'hall_north': dict(box=(14.918, 22.348, 0.0, 8.0, 14.750, 15.110), t=V19_WALL_OLD, means='after', area='north',
                       item='V19-NORTH-02', shell=('1884', '1844', '1902'),
                       note='shortened at its west end (was from x 14.618); the header 1902 on x 11.668 .. 14.618 goes '
                            'or is re-used over D12'),
    'shared_bath_north': dict(box=(10.075, 15.445, 0.0, 8.0, 20.778, 21.195), t=V19_WALL_NEW, means='after',
                              area='north', item='V19-NORTH-09', shell=('1845', '1846', '1850'),
                              note='5 in on its hall face (was z 20.835); the bath face 21.195 stays; D07\'s hole; the '
                                   'notch at x 15.265 .. 15.445 closed'),
    # great
    'fridge_stub': dict(box=(21.218, 21.635, 0.0, 8.0, 28.362, 31.058), t=V19_WALL_NEW, means='after', area='great',
                        item='V19-GREAT-04', shell=(), note='new'),
    'chimney_breast': dict(box=(38.862, 39.195, 0.0, 8.0, 11.642, 16.642), t=0.333, means='after', area='great',
                           item='V19-GREAT-08', shell=(), note='new; plain, painted like the wall'),
    # south: the wing's chain (the maps carry the faces; south cuts the holes)
    'partition_b4': dict(box=(0.0, 15.265, 0.0, 8.0, 36.222, 36.639), t=V19_WALL_NEW, means='map', area='south',
                         item='V19-SOUTH-01', shell=('4045', '4046', '4047'),
                         note='solid x 0.0 .. 9.627 and 14.293 .. 15.265; D16; the shower niche\'s recess on its bath '
                              'face, x 1.067 .. 2.383, y 4.30 .. 5.25, 0.250 deep'),
    'closet_divider': dict(box=(8.835, 15.085, 0.0, 8.0, 38.930, 39.347), t=V19_WALL_NEW, means='map', area='south',
                           item='V19-SOUTH-01', shell=('4048',), note=''),
    'partition_b3': dict(box=(0.0, 15.265, 0.0, 8.0, 41.639, 42.055), t=V19_WALL_NEW, means='map', area='south',
                         item='V19-SOUTH-01', shell=('3354', '3355', '3356', '3357', '3358', '3359', '3364', '3365', '3366'),
                         note='solid x 0.0 .. 5.808, 8.142 .. 9.627, 14.293 .. 15.265; D05 and D06'),
    'wing_street': dict(box=(-0.225, 15.535, 0.0, 8.0, 52.055, 52.505), t=V19_WALL_OUTER, means='map', area='south',
                        item='V19-SOUTH-01', shell=('4137', '4138', '4139'),
                        note='twentieth round: the line of the gable above 8 ft (stucco face z 52.570) and of the '
                             'header y 7.60 .. 8.00 over the bay\'s mouth, x 0.225 .. 15.085 on the room face; no '
                             'wall stands on it below the header. 4137 and 4138 close the wing\'s two street '
                             'corners, in the side walls\' lines, between those walls\' ends and the cants\' outer '
                             'faces'),
    'bath_closet_partition': dict(box=(8.475, 8.835, 0.0, 8.0, 36.639, 41.639), t=V19_WALL_OLD, means='map',
                                  area='south', item='V19-SOUTH-01', shell=('3353',), note='x stays; it follows the band'),
    'wing_recess': dict(box=(15.085, 15.535, 0.0, 8.0, 46.447, 52.280), t=V19_WALL_OUTER, means='after', area='south',
                        item='V19-SOUTH-01', shell=('3352',),
                        note='from the entry wall\'s centre line to the street wall\'s; its Bedroom 3 baseboard 4018 '
                             'runs z 46.447 .. 52.055; the skirting 4019 on the recess face goes'),
    'entry': dict(box=(15.265, 21.398, 0.0, 10.12, 46.222, 46.672), t=V19_WALL_OUTER, means='map', area='south',
                  item='V19-SOUTH-02', shell=('3300', '3301', '4136', '5308', '5309', '5310', '5311'),
                  note='piers x 15.265 .. 16.186 and 20.477 .. 21.398; bands y 7.0625 .. 7.50 and 9.50 .. 10.12 over '
                       'x 16.186 .. 20.477 (twentieth round: the transom between them is 2\'-0" high); the maps '
                       'give its z faces, south its openings and its height. Above 10.12 it rises as the gable '
                       'wall under the foyer roof (bl/roof.py)'),
    'laundry_south': dict(box=(11.725, 15.085, 0.0, 8.0, 31.722, 32.139), t=V19_WALL_NEW, means='after', area='south',
                          item='V19-SOUTH-08', shell=('Laundry closet south wall',), note='was z 31.553 .. 31.913'),
    'laundry_west': dict(box=(11.725, 12.085, 0.0, 8.0, 28.722, 32.139), t=V19_WALL_OLD, means='after', area='south',
                         item='V19-SOUTH-08', shell=('Laundry closet west wall',), note='0.226 longer at its south end'),
    # twentieth round (sizes/lastEdition.pdf, A2.1): the bay 1'-6" deep over the wing's whole street end. Inside
    # outline (0.225, 52.055) - (4.655, 53.555) - (10.655, 53.555) - (15.085, 52.055), symmetric about x 7.655
    'bay_front': dict(box=(4.581, 10.729, 0.0, 8.0, 53.555, 54.005), t=V19_WALL_OUTER, means='after', area='south',
                      item='V19-SOUTH-19', shell=(), note='inside face x 4.655 .. 10.655 on z 53.555; solid below 2.00 '
                                                          'and above 7.00 and 0.500 each side of the centre unit; '
                                                          'stucco face z 54.070'),
    'bay_cant_west': dict(inside=((0.225, 52.055), (4.655, 53.555)), outside=((-0.225, 52.378), (4.581, 54.005)),
                          y=(0.0, 8.0), t=V19_WALL_OUTER, means='after', area='south', item='V19-SOUTH-19', shell=(),
                          note='18.7 degrees off the street line (1.500 in 4.430), 4.677 long inside; plan points '
                               '(x, z) of the inside face, from the room\'s street corner to the front\'s inside '
                               'corner, and of the outside face, from the west wall\'s outer face to the front\'s '
                               'outer corner'),
    'bay_cant_east': dict(inside=((15.085, 52.055), (10.655, 53.555)), outside=((15.535, 52.378), (10.729, 54.005)),
                          y=(0.0, 8.0), t=V19_WALL_OUTER, means='after', area='south', item='V19-SOUTH-19', shell=(),
                          note='the mirror image about x 7.655; its outside face starts on the recess\'s west face'),
    # south: the foyer above 8 ft
    'foyer_west_raised': dict(box=(15.085, 15.445, 8.0, 10.12, 28.362, 46.447), t=V19_WALL_OLD, means='after',
                              area='south', item='V19-SOUTH-26', shell=(), note='on the wall below; foyer face x 15.445'),
    'foyer_east_raised': dict(box=(21.218, 21.578, 8.0, 10.12, 28.362, 46.447), t=V19_WALL_OLD, means='after',
                              area='south', item='V19-SOUTH-26', shell=(),
                              note='on the wall below and, north of z 31.058, over the stub; foyer face x 21.218'),
    'foyer_drop': dict(box=(15.445, 21.218, 8.0, 10.0, 28.362, 28.362), t=0.0, means='after', area='south',
                       item='V19-SOUTH-26', shell=(), note='a plain wall face on z 28.362 looking south, between the '
                                                           'hall\'s 8 ft ceiling and the foyer\'s 10 ft ceiling'),
    'foyer_garage': dict(box=(21.218, 21.578, 0.0, 8.0, 31.058, 46.447), t=V19_WALL_OLD, means='after', area='south',
                         item='V19-SOUTH-30', shell=('3312', '3313', '3314'),
                         note='the wall stays; D02 is cut at z 31.718 .. 34.718 and the old opening z 36.937 .. 40.229 '
                              'is closed'),
    # outside (its own files; listed so that every wall is in one place)
    'chimney': dict(box=(39.645, 41.562, None, 11.0, 11.642, 16.642), t=None, means='after', area='outside',
                    item='V19-OUTSIDE-12', shell=(), note='outside the east wall, from the ground to 11\'-0"'),
}

# ---- schedule of doors (Part 6 section 3). One dict per id. Keys:
#   between  the two sides (room keys of V19_ROOMS, or words)
#   kind     'hinged' (the house's interior door kit), 'unit' (an outside door in its drawn frame), 'bypass' (two
#            sliding panels inside the wall's thickness), 'open' (no door, no header), 'sectional' (the vehicle door)
#   axis     the axis the opening runs along: 'x' (the wall lies on a z line) or 'z' (the wall lies on an x line)
#   wall     the wall's two faces across the opening, lower first; c = its centre line
#   cut      the wall opening along `axis`. Interior doors: the cut is the leaf's nominal width (Part 6 rule 1: the
#            kit's liners stand 0.03 inside it). Outside doors D01, D14, D15, D20: the cut is the outer edge of the
#            drawn frame (rule 2)
#   y        (foot, head) of the wall opening
#   leaf     (width, height) of one leaf or panel, nominal
#   hinge    the jamb the leaf hangs on ('north', 'south', 'east', 'west'), or None
#   face     (side, coordinate): the wall face the leaf hangs on and swings from
#   swing    the compass direction the leaf swings to (into the room named in `into`)
#   deg      the angle the leaf is staged at (90; 45 for D17; 170 for D02, folded back along the wall north of it so
#            that the foyer is open to the eye, Part 0 section 0.8 ruling F; 0 = shown closed; None = no leaf)
#   staged   plan rectangle (x0, x1, z0, z1) of the staged leaf: for 'hinged' the door kit's box (rule 4: 0.08 shorter
#            than the cut, 0.047 .. 0.162 inside the cut's hinge-side edge, 0.052 off a plain wall face, 0.102 off a
#            tiled one); for 'unit' the leaf its item gives
#   tiled    True where the leaf hangs on a tiled face (the liners stand 0.085 proud there, the leaf 0.102 off it)
#   panels   ('bypass') ((side, (a0, a1)), ...): each panel's range along the wall, the panel's track side
#   was      what the live model has there, in words
#   item, area   the build item and the area that builds the door
V19_DOORS = {
    'D01': dict(between=('foyer', 'entry_recess'), kind='unit', tag='3070 DOOR +1070 SIDELITE', axis='x',
                wall=(46.222, 46.672), c=46.447, cut=(16.186, 20.477), y=(0.0, 7.0625), leaf=(3.0, 7.0),
                leaf_range=(17.415, 20.415), hinge='east', face=('foyer', 46.222), swing='north', into='foyer',
                deg=90.0, staged=(20.269, 20.415, 43.305, 46.305), tiled=False, sidelite='W24',
                was='a 3\'-0" door centred between the walls', item='V19-SOUTH-28', area='south'),
    'D02': dict(between=('foyer', 'garage'), kind='hinged', axis='z', wall=(21.218, 21.578), c=21.398,
                cut=(31.718, 34.718), y=(0.0, 6.67), leaf=(3.0, 6.667), hinge='north', face=('foyer', 21.218),
                swing='west', into='foyer', deg=170.0, staged=(20.538, 21.158, 28.875, 31.770), tiled=False,
                was='an opening at z 36.937 .. 40.229, swinging into the garage', item='V19-SOUTH-30', area='south'),
    'D03': dict(between=('foyer', 'bedroom3'), kind='hinged', axis='z', wall=(15.085, 15.445), c=15.265,
                cut=(42.389, 45.055), y=(0.0, 6.67), leaf=(2.667, 6.667), hinge='north', face=('bedroom3', 15.085),
                swing='west', into='bedroom3', deg=90.0, staged=(12.446, 15.033, 42.436, 42.551), tiled=False,
                was='moved in place', item='V19-SOUTH-23', area='south'),
    'D04': dict(between=('foyer', 'bedroom4'), kind='hinged', axis='z', wall=(15.085, 15.445), c=15.265,
                cut=(33.264, 35.930), y=(0.0, 6.67), leaf=(2.667, 6.667), hinge='south', face=('bedroom4', 15.085),
                swing='west', into='bedroom4', deg=90.0, staged=(12.446, 15.033, 35.768, 35.883), tiled=False,
                was='moved in place', item='V19-SOUTH-06', area='south'),
    'D05': dict(between=('bedroom3', 'bed3_bath'), kind='hinged', axis='x', wall=(41.639, 42.055), c=41.847,
                cut=(5.808, 8.142), y=(0.0, 6.67), leaf=(2.333, 6.667), hinge='east', face=('bed3_bath', 41.639),
                swing='north', into='bed3_bath', deg=90.0, staged=(7.980, 8.095, 39.284, 41.537), tiled=True,
                was='a pocket door', item='V19-SOUTH-14', area='south'),
    'D06': dict(between=('bedroom3', 'bed3_closet'), kind='bypass', axis='x', wall=(41.639, 42.055), c=41.847,
                cut=(9.627, 14.293), y=(0.0, 6.67), leaf=(2.5, 6.667), hinge=None, face=None, swing=None, into=None,
                deg=None, staged=None, tiled=False,
                panels=(('bed3_closet', (11.577, 14.077)), ('bedroom3', (11.794, 14.294))),
                was='a pocket door', item='V19-SOUTH-11', area='south'),
    'D07': dict(between=('hall', 'shared_bath'), kind='hinged', axis='x', wall=(20.778, 21.195), c=20.987,
                cut=(12.418, 14.752), y=(0.0, 6.67), leaf=(2.333, 6.667), hinge='east', face=('shared_bath', 21.195),
                swing='south', into='shared_bath', deg=90.0, staged=(14.590, 14.705, 21.297, 23.550), tiled=True,
                was='a framed opening x 12.237 .. 14.588', item='V19-NORTH-09', area='north'),
    'D08': dict(between=('vestibule', 'primary_bath'), kind='hinged', axis='x', wall=(18.585, 18.945), c=18.765,
                cut=(6.856, 9.356), y=(0.0, 6.67), leaf=(2.5, 6.667), hinge='east', face=('primary_bath', 18.945),
                swing='south', into='primary_bath', deg=90.0, staged=(9.194, 9.309, 19.047, 21.467), tiled=True,
                was='hinged on the west jamb, swinging into the vestibule', item='V19-SUITE-14', area='suite'),
    'D09': dict(between=('hall', 'vestibule'), kind='hinged', axis='z', wall=(11.308, 11.668), c=11.488,
                cut=(15.428, 18.095), y=(0.0, 6.67), leaf=(2.667, 6.667), hinge='south', face=('vestibule', 11.308),
                swing='west', into='vestibule', deg=90.0, staged=(8.669, 11.256, 17.933, 18.048), tiled=False,
                was='the same cut; the leaf on the hall face', item='V19-SUITE-12', area='suite'),
    'D10': dict(between=('primary_bedroom', 'vestibule'), kind='open', axis='x', wall=(13.225, 13.225), c=13.225,
                cut=(6.642, 11.308), y=(0.0, 8.0), leaf=None, hinge=None, face=None, swing=None, into=None, deg=None,
                staged=None, tiled=False, was='4\'-7" wide', item='V19-SUITE-02', area='suite'),
    'D12': dict(between=('hall_leg', 'bedroom2'), kind='hinged', axis='x', wall=(12.475, 12.835), c=12.655,
                cut=(12.001, 14.668), y=(0.0, 6.67), leaf=(2.667, 6.667), hinge='west', face=('bedroom2', 12.475),
                swing='north', into='bedroom2', deg=90.0, staged=(12.048, 12.163, 9.836, 12.423), tiled=False,
                was='a framed opening on the line z 14.750 .. 15.110', item='V19-NORTH-03', area='north'),
    'D13': dict(between=('bedroom2', 'bedroom2_closet'), kind='bypass', axis='x', wall=(12.475, 12.835), c=12.655,
                cut=(15.751, 21.751), y=(0.0, 6.67), leaf=(3.0, 6.667), hinge=None, face=None, swing=None, into=None,
                deg=None, staged=None, tiled=False,
                panels=(('bedroom2_closet', (15.751, 18.751)), ('bedroom2', (16.052, 19.052))),
                was='', item='V19-NORTH-05', area='north'),
    'D14': dict(between=('great_room', 'rear landing'), kind='unit', tag='2868 DOOR', axis='x', wall=(-0.225, 0.225),
                c=0.0, cut=(23.695, 26.695), y=(0.0, 6.833), leaf=(2.667, 6.667), hinge='west',
                face=('great_room', 0.225), swing='south', into='great_room', deg=90.0,
                staged=(23.861, 23.986, 0.225, 2.892), tiled=False, was='a glazed hinged door',
                item='V19-GREAT-05', area='great'),
    'D15': dict(between=('garage', 'driveway'), kind='sectional', axis='x', wall=(52.335, 52.785), c=52.560,
                cut=(22.828, 37.828), y=(-0.917, 6.083), leaf=(14.833, 6.917), hinge=None, face=None, swing=None,
                into=None, deg=0.0, staged=None, tiled=False, was='x 22.958 .. 37.815, head 7.000',
                item='V19-OUTSIDE-21', area='outside'),
    'D16': dict(between=('bedroom4', 'bed4_closet'), kind='bypass', axis='x', wall=(36.222, 36.639), c=36.431,
                cut=(9.627, 14.293), y=(0.0, 6.67), leaf=(2.5, 6.667), hinge=None, face=None, swing=None, into=None,
                deg=None, staged=None, tiled=False,
                panels=(('bedroom4', (11.577, 14.077)), ('bed4_closet', (11.794, 14.294))),
                was='', item='V19-SOUTH-10', area='south'),
    'D17': dict(between=('foyer', 'laundry'), kind='hinged', axis='z', wall=(15.085, 15.445), c=15.265,
                cut=(29.055, 31.389), y=(0.0, 6.67), leaf=(2.333, 6.667), hinge='south', face=('foyer', 15.445),
                swing='east', into='foyer', deg=45.0, staged=(15.406, 17.081, 29.667, 31.342), tiled=False,
                free_edge=((17.000, 29.667), (17.081, 29.748)), was='a pair of leaves',
                item='V19-SOUTH-09', area='south'),
    'D18': dict(between=('primary_bedroom', 'walk_in_closet'), kind='hinged', axis='x', wall=(13.225, 13.585),
                c=13.405, cut=(3.272, 5.772), y=(0.0, 6.67), leaf=(2.5, 6.667), hinge='east',
                face=('walk_in_closet', 13.585), swing='south', into='walk_in_closet', deg=90.0,
                staged=(5.610, 5.725, 13.637, 16.057), tiled=False, was='a pocket door', item='V19-SUITE-09',
                area='suite'),
    'D20': dict(between=('garage', 'east side yard'), kind='unit', tag='2868 DOOR', axis='z', wall=(39.195, 39.645),
                c=39.420, cut=(35.585, 38.251), y=(-0.917, 5.750), leaf=(2.333, 6.5), hinge='south',
                face=('garage', 39.195), swing='west', into='garage', deg=90.0,
                staged=(36.862, 39.195, 37.94, 38.085), tiled=False, was='new', item='V19-OUTSIDE-20',
                area='outside'),
}
V19_DOORS_RETIRED = ('D19',)        # the ninth round's hall closet door; D11 was never used

# ---- schedule of windows and glazed doors (Part 6 section 4). One dict per id. Keys:
#   room     room key           tag    the sheet's tag
#   axis     the axis the unit runs along: 'x' (rear wall, entry wall, bay front) or 'z' (west and east walls)
#   wall     the wall's two faces across the unit, lower first; c = its centre line
#   range    the wall opening along `axis` = the outer edge of the drawn frame (Part 6 rule 2)
#   y        (sill, head) of the wall opening
#   kind     'slider_door', 'casements_over_fixed', 'fixed_over_panel', 'slider', 'fixed', 'arched_over_slider',
#            'bay', 'casement_kit' (rule 5: W11, W13, W14, W15, the house's one-sash casement), 'transom', 'sidelite'
#   division the unit in words, as A3.0 draws it
#   glass    the panes: ((name, a0, a1, y0, y1), ...), a0 .. a1 along `axis`, in the wall's plane
#   hinge    the hinge jamb of each casement: {pane name: jamb}; {} when nothing is hinged
#   bars     None, or the grid bars as drawn: dict(name=<the bars' object name>, panes=<pane names>, cols, rows,
#            verticals=<centre lines along `axis`>, horizontals=<centre lines in y>). Only W08 and W09 have bars
#   glass_kind  'clear' or 'obscure' (satin obscure glass: W11, W13)
#   sections the member widths A3.0 draws where the unit is built new (rule 5): frame, sash (W01: stile and
#            bottom_rail); None for the casement kit and for the sidelite inside D01's frame
#   item, area
V19_WINDOWS = {
    'W01': dict(room='primary_bedroom', tag='6068 SLD DOOR', axis='x', wall=(-0.225, 0.225), c=0.0,
                range=(2.439, 8.772), y=(0.0, 6.833), clear=(2.606, 8.606, 0.0, 6.667), kind='slider_door',
                division='two panels 3\'-2": the east panel fixed on the outer track, the west panel slides east on '
                         'the inner track; shown closed',
                glass=(('west', 2.939, 5.439, 0.500, 6.333), ('east', 5.772, 8.272, 0.500, 6.333)), hinge={},
                bars=None, glass_kind='clear', sections=dict(frame=0.167, stile=0.333, bottom_rail=0.5),
                item='V19-SUITE-05', area='suite'),
    'W02': dict(room='bedroom2', tag='6060 CASE', axis='x', wall=(-0.225, 0.225), c=0.0, range=(13.866, 19.866),
                y=(1.0, 7.0), kind='casements_over_fixed',
                division='two casements (y 3.000 .. 7.000) over two fixed lites (y 1.000 .. 3.000), meeting on '
                         'x 16.866',
                glass=(('casement west', 14.116, 16.699, 3.250, 6.750), ('casement east', 17.033, 19.616, 3.250, 6.750),
                       ('fixed west', 14.116, 16.699, 1.250, 2.750), ('fixed east', 17.033, 19.616, 1.250, 2.750)),
                hinge={'casement west': 'west', 'casement east': 'east'}, bars=None, glass_kind='clear',
                sections=dict(frame=0.083, sash=0.167), meet=16.866, transom_y=3.0,
                item='V19-NORTH-01', area='north'),
    'W03': dict(room='great_room', tag='5054 FIXED', axis='x', wall=(-0.225, 0.225), c=0.0, range=(26.945, 31.945),
                y=(0.0, 6.667), kind='fixed_over_panel',
                division='a fixed lite over a closed white slatted panel (y 0.083 .. 1.125) and a rail '
                         '(y 1.125 .. 1.250)',
                glass=(('lite', 27.028, 31.862, 1.250, 6.583),), hinge={}, bars=None, glass_kind='clear',
                sections=dict(frame=0.083), panel_y=(0.083, 1.125), rail_y=(1.125, 1.250),
                item='V19-GREAT-06', area='great'),
    'W04': dict(room='great_room', tag='5054 FIXED', axis='x', wall=(-0.225, 0.225), c=0.0, range=(32.528, 37.528),
                y=(0.0, 6.667), kind='fixed_over_panel',
                division='the same as W03',
                glass=(('lite', 32.611, 37.445, 1.250, 6.583),), hinge={}, bars=None, glass_kind='clear',
                sections=dict(frame=0.083), panel_y=(0.083, 1.125), rail_y=(1.125, 1.250),
                item='V19-GREAT-06', area='great'),
    'W05': dict(room='great_room', tag='6020 SLD', axis='z', wall=(39.195, 39.645), c=39.420, range=(0.368, 6.368),
                y=(4.667, 6.667), kind='slider',
                division='two sashes 3\'-0": the north one fixed on the outer track, the south one slides on the '
                         'room-side track; shown closed',
                glass=(('north', 0.619, 3.285, 4.917, 6.417), ('south', 3.452, 6.119, 4.917, 6.417)), hinge={},
                bars=None, glass_kind='clear', sections=dict(frame=0.083, sash=0.167),
                item='V19-GREAT-07', area='great'),
    'W07': dict(room='great_room', tag='3070 FULL HEIGHT FIXED', axis='z', wall=(39.195, 39.645), c=39.420,
                range=(17.314, 20.314), y=(0.0, 7.0), kind='fixed', division='one fixed lite',
                glass=(('lite', 17.564, 20.064, 0.250, 6.750),), hinge={}, bars=None, glass_kind='clear',
                sections=dict(frame=0.083, sash=0.167), item='V19-GREAT-09', area='great'),
    'W08': dict(room='great_room', tag='5040 CASE (drawn arched)', axis='z', wall=(39.195, 39.645), c=39.420,
                range=(23.725, 28.725), y=(3.0, 7.0), kind='arched_over_slider',
                division='a fixed arched lite over a rail at 6\'-0" and a two-sash slider: the north sash fixed on the '
                         'outer track, the south one slides; shown closed. The jambs run to 6\'-0"; the head is an arc '
                         'with its crown at 7\'-0"',
                arch=dict(jamb_top=6.0, crown=7.0, radius=3.625, centre=(26.225, 3.375), glass_radius=3.375,
                          glass_crown=6.750),
                glass=(('sash north', 23.975, 26.142, 3.250, 5.792), ('sash south', 26.308, 28.475, 3.250, 5.792)),
                arched_glass='arched lite', hinge={},
                bars=dict(name='W08 window grid bars', panes=('sash north', 'sash south'), cols=2, rows=3,
                          verticals=(25.058, 27.392), horizontals=(4.099, 4.948)),
                glass_kind='clear', sections=dict(frame=0.083, sash=0.167), item='V19-GREAT-10', area='great'),
    # twentieth round (sizes/lastEdition.pdf, A2.1 and A3.0 south): 3050 CASE / 5050 FIXED / 3050 CASE. The centre
    # unit stands in the middle of the front wall (0.500 of wall each side inside), each casement in the middle of
    # its cant (0.839 of wall each side), hung on the jamb nearest the wing's corner. The centre unit's bars stand
    # on the thirds of its glass (nine lites of 1'-6"; the sheet draws them 1 in off the thirds)
    'W09': dict(room='bay', tag='3050 CASE, 5050 FIXED, 3050 CASE', axis='x', wall=(53.555, 54.005), c=53.780,
                range=(5.155, 10.155), y=(2.0, 7.0), kind='bay',
                division='the centre unit fixed, 5\'-0" x 5\'-0", in the middle of the bay\'s front wall; a casement '
                         '3\'-0" x 5\'-0" in the middle of each cant, shown closed. `range`, `glass` and `bars` are '
                         'the centre unit\'s',
                glass=(('centre', 5.405, 9.905, 2.250, 6.750),),
                cants=dict(west=dict(opening=((1.019, 52.324), (3.861, 53.286)), glass_w=2.5, glass_y=(2.250, 6.750),
                                     hinge_at=(1.019, 52.324)),
                           east=dict(opening=((14.291, 52.324), (11.449, 53.286)), glass_w=2.5, glass_y=(2.250, 6.750),
                                     hinge_at=(14.291, 52.324))),
                hinge={'west': 'corner-side jamb', 'east': 'corner-side jamb'},
                bars=dict(name='W09b window grid bars', panes=('centre',), cols=3, rows=3,
                          verticals=(6.905, 8.405), horizontals=(3.750, 5.250)),
                glass_kind='clear', sections=dict(frame=0.083, sash=0.167), item='V19-SOUTH-20', area='south'),
    'W11': dict(room='bed3_bath', tag='3050 CASE', axis='z', wall=(-0.225, 0.225), c=0.0, range=(37.639, 40.639),
                y=(2.0, 7.0), kind='casement_kit', division='one casement, shown closed',
                glass=(('sash', 37.789, 40.489, 2.175, 6.825),), hinge={'sash': 'south'}, bars=None,
                glass_kind='obscure', sections=None, item='V19-SOUTH-13', area='south'),
    'W12': dict(room='bedroom4', tag='5060 CASE', axis='z', wall=(-0.225, 0.225), c=0.0, range=(30.222, 35.222),
                y=(1.0, 7.0), kind='casements_over_fixed',
                division='two casements (y 3.000 .. 7.000) over one fixed lite (y 1.000 .. 3.000), meeting on '
                         'z 32.722',
                glass=(('casement north', 30.472, 32.555, 3.250, 6.750), ('casement south', 32.889, 34.972, 3.250, 6.750),
                       ('fixed', 30.472, 34.972, 1.250, 2.750)),
                hinge={'casement north': 'north', 'casement south': 'south'}, bars=None, glass_kind='clear',
                sections=dict(frame=0.083, sash=0.167), meet=32.722, transom_y=3.0,
                item='V19-SOUTH-05', area='south'),
    'W13': dict(room='primary_bath', tag='3050 CASE', axis='z', wall=(-0.225, 0.225), c=0.0, range=(20.157, 23.157),
                y=(2.0, 7.0), kind='casement_kit', division='one casement, shown closed',
                glass=(('sash', 20.307, 23.007, 2.175, 6.825),), hinge={'sash': 'north'}, bars=None,
                glass_kind='obscure', sections=None, item='V19-SUITE-15', area='suite'),
    'W14': dict(room='primary_bedroom', tag='2640 CASE', axis='z', wall=(-0.225, 0.225), c=0.0, range=(10.257, 12.757),
                y=(3.0, 7.0), kind='casement_kit', division='one casement, shown closed (it stays)',
                glass=(('sash', 10.407, 12.607, 3.175, 6.825),), hinge={'sash': 'south'}, bars=None,
                glass_kind='clear', sections=None, item='V19-SUITE-04', area='suite'),
    'W15': dict(room='primary_bedroom', tag='2640 CASE', axis='z', wall=(-0.225, 0.225), c=0.0, range=(0.694, 3.194),
                y=(3.0, 7.0), kind='casement_kit', division='one casement, shown closed (it stays)',
                glass=(('sash', 0.844, 3.044, 3.175, 6.825),), hinge={'sash': 'north'}, bars=None,
                glass_kind='clear', sections=None, item='V19-SUITE-04', area='suite'),
    # twentieth round (sizes/lastEdition.pdf, A3.0 south): the transom is 2'-0" high, 7'-6" .. 9'-6" (it was
    # 1'-6"); its width and its place over the front door's frame are unchanged
    'W17': dict(room='foyer', tag='transom over the front door', axis='x', wall=(46.222, 46.672), c=46.447,
                range=(16.186, 20.477), y=(7.5, 9.5), kind='transom', division='one fixed lite',
                glass=(('lite', 16.436, 20.227, 7.750, 9.250),), hinge={}, bars=None, glass_kind='clear',
                sections=dict(frame=0.083, sash=0.167), item='V19-SOUTH-29', area='south'),
    'W24': dict(room='foyer', tag='+1070 SIDELITE', axis='x', wall=(46.222, 46.672), c=46.447, range=(16.248, 17.248),
                y=(0.0, 7.0), kind='sidelite', division='one fixed lite inside D01\'s frame, west of the leaf',
                glass=(('lite', 16.290, 17.206, 0.104, 6.958),), hinge={}, bars=None, glass_kind='clear',
                sections=None, item='V19-SOUTH-28', area='south'),
}
V19_WINDOWS_RETIRED = {'W06': 'it and W05 are the one high slider that keeps the id W05 (V19-GREAT-07)',
                       'W10': 'Bedroom 3\'s west wall is solid (V19-SOUTH-18)',
                       'W16': 'retired earlier', 'W18': 'retired earlier', 'W19': 'retired earlier'}
# The only grid bars of the house: object name -> window id. bl/revisions.white_windows builds exactly these.
V19_GRID_BARS = {w['bars']['name']: k for k, w in V19_WINDOWS.items() if w['bars']}

# ---- schedule of skylights (Part 6 section 5). Plan rectangles (x0, x1, z0, z1). Keys:
#   over     room key
#   frame    the roof unit's frame, outer edge: the rectangle A2.1 draws in blue dashes
#   well     the pane and the clear well, 2 in inside the frame all round: what bl/skylights.py is given
#   ceiling  the underside of the ceiling the well starts at
#   roof     the roof plane, in words; roof_y = the roof surface over the well's two edges across the slope,
#            (west edge, east edge)
#   items    (the well's item, the roof unit's item); areas = (who sets the well and the lights, who cuts and builds)
V19_SKYLIGHTS = {
    'W20': dict(over='primary_bath', frame=(0.806, 2.639, 20.405, 22.905), well=(0.972, 2.472, 20.572, 22.738),
                ceiling=8.0, roof='main roof, west plane (5 in 12)', roof_y=(9.040, 9.665),
                items=('V19-SUITE-16', 'V19-OUTSIDE-09'), areas=('suite', 'outside')),
    'W21': dict(over='great_room', frame=(28.945, 32.778, 16.225, 20.058), well=(29.111, 32.611, 16.392, 19.892),
                ceiling=8.0, roof='main roof, east plane (5 in 12)', roof_y=(12.931, 11.472),
                items=('V19-GREAT-12', 'V19-OUTSIDE-10'), areas=('great', 'outside')),
    'W22': dict(over='foyer', frame=(18.503, 20.337, 37.139, 40.972), well=(18.670, 20.170, 37.305, 40.805),
                ceiling=10.0, roof='foyer roof, east plane (4.96 in 12)', roof_y=(12.205, 11.585),
                items=('V19-SOUTH-27', 'V19-OUTSIDE-11'), areas=('south', 'outside')),
    'W23': dict(over='foyer', frame=(16.326, 18.160, 37.139, 40.972), well=(16.493, 17.993, 37.305, 40.805),
                ceiling=10.0, roof='foyer roof, west plane (4.96 in 12)', roof_y=(11.585, 12.205),
                items=('V19-SOUTH-27', 'V19-OUTSIDE-11'), areas=('south', 'outside')),
}
# The wells of the earlier rounds, which are not cut any more (bath, dining, foyer).
V19_SKYLIGHTS_OLD_WELLS = ((0.725, 2.725, 21.05, 24.55), (27.67, 33.67, 14.15, 18.15), (18.75, 20.75, 35.8, 39.8))
# Things centred on a room (Part 6 rule 10): the bay, Bedroom 3's vault ridge and the wing roof's ridge; the front
# door's frame, the pair of foyer skylights and the foyer roof's ridge.
V19_WING_CENTRE_X = 7.655
V19_FOYER_CENTRE_X = 18.3315

# ---- nineteenth round, the south-west wing's walls (bl/rev19/south.py). Numbers the tables above do not hold.
# The shower niche of the Bedroom 3 bathroom (V19-SOUTH-17): a recess in the bath face (z 36.639) of the partition
# between Bedroom 4 and the bath, V19_WALLS['partition_b4']. x and y are the opening in the wall's face; `depth` is
# how far it goes into the 5 in wall, `back_z` the face of the 2 in of wall left to Bedroom 4. bl/rev19/south.py
# builds the recess in the wall; the tile, the lining, the light and the bottles are the bath's fit-out.
V19_BED3_SHOWER_NICHE = dict(x=(1.067, 2.383), y=(4.30, 5.25), depth=0.250, back_z=36.389)

# ---- nineteenth round, the Bedroom 3 bathroom's fit-out (V19-SOUTH-12 to -17; bl/zones/baths_suite3.py builds it
# after the warp, called by the step bedroom3_bath_fit_out of bl/revisions.py). Plan feet.
# The room moved north with the band and is laid out as sheet A2.1 draws it: the shower over the west 3'-0", the
# toilet on the north wall in the middle of the 2'-6" strip, the vanity 2'-9" x 1'-9" in the north-east corner, the
# hinged door D05 at the east end of the south wall. The BED3_BATH_* constants further up hold the sixteenth
# round's room (z 37.082 .. 42.082, the vanity on the pocket door's axis, a wall-hung toilet on the east wall) for
# the data tools; the build does not read them any more.
V19_BED3_BATH_CLEAR = V19_ROOMS['bed3_bath']['x'] + V19_ROOMS['bed3_bath']['z']     # 0.225 8.475 36.639 41.639: 8'-3" x 5'-0"
V19_BED3_BATH_FLOOR_Y = 0.10                         # the wall finishes start here (the stone floor's top is 0.0975)
V19_BED3_BATH_TILE = 0.0715                          # the light porcelain on the west, north (in the shower) and east walls: tile faces x 0.2965, z 36.7105, x 8.4035
V19_BED3_BATH_TILE_SOUTH = 0.065                     # the same tile on the door wall: face z 41.574; D05's liners stand 0.085 proud of the wall
V19_BED3_BATH_FLUTED = (0.0605, 0.0385, 0.10)        # the black fluted tile on the north wall east of the glass line: bed, rib depth, rib pitch; rib crests z 36.738
V19_BED3_BATH_WIN_Z = V19_WINDOWS['W11']['range']    # 37.639 .. 40.639: W11's wall opening (it was BED3_BATH_WIN_Z 38.089 .. 41.087)
V19_BED3_BATH_WIN_Y = V19_WINDOWS['W11']['y']        # 2.0 .. 7.0 (it was BED3_BATH_WIN_Y 3.0 .. 7.5)
V19_BED3_BATH_WIN_LINER = (0.09, 0.11)               # the unit's painted liners inside that opening: at the jambs, at sill and head (bl/rev19/kit.py)
V19_BED3_BATH_WIN_RETURN_X = (0.12, 0.17)            # the tiled returns start here, clear of the sash's lock; the stone sill here, clear of its crank
V19_BED3_BATH_DOOR_X = V19_DOORS['D05']['cut']       # 5.808 .. 8.142: the wall's cut (it was BED3_BATH_DOOR_X 3.630 .. 6.130)
V19_BED3_BATH_DOOR_TRIM_Y = 6.73                     # top of D05's head trim: the door wall's tile is cut to the liners' outer faces and to this
V19_BED3_BATH_SHOWER = (0.225, 3.225, 36.639, 41.639)   # the shower's floor, wall face to wall face: 3'-0" x 5'-0"; x1 is the glass line
V19_BED3_BATH_DRAIN = (1.725, 39.139)                # the point drain: the middle of that rectangle
V19_BED3_BATH_FITTINGS_X = 1.725                     # niche, valve and rain head: the middle of the 3'-0", on the drain's line
V19_BED3_BATH_VALVE_Y = 3.65
V19_BED3_BATH_RAIN = (6.72, 1.1, 0.70)               # the rain head's arm: height, length off the tile; the head's diameter
V19_BED3_BATH_GLASS = dict(x=3.207, z=(36.920, 39.117), y=(0.135, 6.75))    # the fixed panel: its middle plane, 2.197 long, beginning 0.18 off the fluted tile
V19_BED3_BATH_TOILET_X = 4.475                       # centre line: 4'-3" from the west face, the middle of the 2'-6" strip
V19_BED3_BATH_TOILET_FRONT_Z = 38.972                # the bowl's front: 2'-4" from the north wall's face
# The paper holder stands between toilet and vanity. `on` = 'vanity': its rose on the vanity's west side panel (face
# x 5.725) at `at` = z, the bar and the roll running south from it, beside the seat; it ends 0.02 ft behind the
# vanity's front, so the roll slides off toward the user. `on` = 'north wall' with `at` = 5.235 is the place
# V19-SOUTH-15 wrote (the rose on the north wall at x 5.235, the roll hanging east of it, 0.07 ft from the vanity's
# side and behind the seated user): the south wing's review found it out of reach (finding SW-03).
V19_BED3_BATH_PAPER = dict(on='vanity', at=37.85, y=2.25)
V19_BED3_BATH_VANITY = (5.725, 8.475, 36.639, 38.389)    # 2'-9" x 1'-9" in the north-east corner: x0, x1 (the wall), z0 (the wall), z1 (the front)
V19_BED3_BATH_VANITY_Y = (1.30, 2.675, 2.80)         # the floating body's underside, the top's underside, the top
V19_BED3_BATH_BASIN = (7.100, 1.51, 36.925, 38.107)  # the basin's opening in the top: centre x, width; z0, z1 (1.18 front to back)
V19_BED3_BATH_MIRROR = (7.100, 5.0, 1.55, 2.6)       # the pill mirror: centre x, centre y, width, height
V19_BED3_BATH_OUTLET = (37.79, 3.55)                 # the outlet on the east wall over the counter: z (1.15 from the north face), y
V19_BED3_BATH_TOWEL_BAR = (3.624, 5.244, 3.95)       # the towel bar on the south wall between the glass line and the door: x0, x1 of the bar, y
V19_BED3_BATH_CANS = ((1.725, 37.84), (5.850, 39.477))   # the two ceiling cans: over the rain head, over the room
V19_BED3_BATH_EXHAUST = (4.818, 40.381)              # the exhaust grille's centre (0.78 square: x 4.428 .. 5.208, z 39.991 .. 40.771)


# ---- nineteenth round, the laundry closet's contents and the foyer's fit-out (V19-SOUTH-08, -27, -32). Plan feet.
# Read by bl/laundry.py (fit_out) and bl/zones/hall_entry_garage_foyer.py (fit_out); the step laundry_fit_out of
# bl/revisions.py runs both after the warp. The LAUNDRY_* and FOYER_* constants further up hold the earlier rounds'
# numbers (a closet 2'-10" wide behind a pair of leaves; one foyer skylight) for the data tools. Of them the build
# still reads what did not change: the stacked pair's make (LAUNDRY_UNIT_W / _D / _H, LAUNDRY_STACK_TRIM) and the
# recess for the washer's outlet box in the closet's back wall (LAUNDRY_HOOKUP_RECESS).
#
# The laundry closet (V19-SOUTH-08; inside V19_ROOMS['laundry'], x 12.085 .. 15.085, z 28.722 .. 31.722). The stacked
# washer and dryer stand at the drawn place: their backs 2 1/8 in off the back (west) wall, their sides 4 3/4 in off
# the closet's north face and 4 1/4 in off its south face, fronts to the east.
V19_LAUNDRY_UNIT_BACK_X = 12.264
V19_LAUNDRY_UNIT_Z = (29.118, 31.368)
# the flush ceiling light (x, z): 0.45 ft inside the door wall, on the closet's north-south middle
V19_LAUNDRY_LIGHT = (14.635, 30.222)


def v19_laundry_units():
    """Nineteenth round. Body boxes (x0, x1, y0, y1, z0, z1) of the stacked pair at the drawn place: washer below,
    dryer above. The fronts are the x1 faces and look east; the cabinets end 0.045 ft behind them (x 14.739) and the
    round doors stand about 0.09 ft proud of them."""
    x0 = V19_LAUNDRY_UNIT_BACK_X
    x1 = x0 + LAUNDRY_UNIT_D
    z0, z1 = V19_LAUNDRY_UNIT_Z
    h, tr = LAUNDRY_UNIT_H, LAUNDRY_STACK_TRIM
    return {'washer': (x0, x1, 0.0, h, z0, z1), 'dryer': (x0, x1, h + tr, 2 * h + tr, z0, z1)}


# The foyer (V19-SOUTH-32, -27; inside V19_ROOMS['foyer'], x 15.445 .. 21.218, z 28.722 .. 46.222). The sheet draws
# no furniture, art or light there: what stood in the foyer stays, and moves only as far as the new doors and the
# 10 ft ceiling ask.
# The console on the west wall, 4.50 long, 1.25 deep, 0.06 off the wall: centred on the free wall between the
# sheet's frames of D04 and D03 (z 36.097 .. 42.222). The round mirror hangs over its middle; the vases, the
# branches, the books and the bowl stand on it where they stood, measured from its middle.
V19_FOYER_CONSOLE_X = (15.505, 16.755)
V19_FOYER_CONSOLE_Z = (36.910, 41.410)
V19_FOYER_MIRROR = (39.160, 4.78, 1.30)                # centre z, centre y, radius
# Art on the east wall: (centre z, centre y, canvas width, canvas height). Each canvas stands in a floater frame
# that is 0.07 ft wider all round.
V19_FOYER_ART_ARCHES = (37.564, 4.90, 2.20, 2.90)      # over all z 36.394 .. 38.734 (it hung where D02 is now)
V19_FOYER_ART_SCRIBBLE = (41.513, 4.90, 2.40, 3.30)    # over all z 40.243 .. 42.783 (where it hung)
# Switch plates, 4'-0" to their middle. The garage door's on the east wall on D02's latch (south) side, 0.76 ft
# south of its casing: z 35.510 .. 35.755. The front door's two-gang plate on the entry wall's west pier, beside
# the sidelite: x 15.625 .. 16.005.
V19_FOYER_SWITCH_Y = 4.0
V19_FOYER_SWITCH_GARAGE_Z = 35.6325
V19_FOYER_SWITCH_FRONT_X = 15.815
# Ceiling fittings, all on the 10 ft ceiling (V19_FOYER_CEILING). Three 4 in cans (x, z): the two north ones where
# they were, the third south of the two skylight wells (the strip of ceiling between the wells is 0.437 wide).
V19_FOYER_CANS = ((18.330, 30.847), (18.330, 34.745), (18.331, 41.730))
V19_FOYER_DIFFUSER = (18.303, 33.80, 3.40)             # the slot diffuser: centre x, centre z, length across the foyer
V19_FOYER_DETECTOR = (18.330, 32.796)                  # the smoke detector (x, z)
V19_FOYER_PENDANT = (18.351, 43.787)                   # the three-ring pendant (x, z); its canopy sits on the ceiling
V19_FOYER_LIGHT_CLEAR = 0.30                           # a ceiling fitting stands at least this far off a well's lining


# ---------------------------------------------------------------------------------------------------------------------
# nineteenth round, the primary suite's rooms (V19-SUITE-01 to -14): primary bedroom, walk-in closet, vestibule, the
# three doors D08 / D09 / D18, the open connection D10 and the sliding door W01. Read by bl/zones/primary_suite_rooms.py
# (walls, doors, baseboards), bl/zones/primary_suite.py (bed, closet fit-out, vestibule, shades) and
# bl/revisions.primary_slider. Every number is taken from the tables above where they hold it.
#
# The SUITE_* and SLIDER_* constants further up keep the eighteenth round's values (the closet 6'-1" wide behind a
# wall at x 6.308 / 6.725, a pocket door at x 3.000 .. 5.333, the bath door at x 6.925 .. 9.425 swinging into the
# vestibule, the suite entry's leaf on the hall face, the slider x 2.45 .. 9.10 to a 7'-0" head): place_sweeps.py and
# apply_revisions_web.py still read them, and the build does not read them for these things any more. What did not
# change is still read from them: the walls that stay (SUITE_NORTH_WALL_Z, SUITE_BATH_WALL_Z, SUITE_ENTRY_WALL_X,
# SUITE_ENTRY_Z), the door kit's numbers (SUITE_*_LINER, SUITE_*_LINER_PROUD, SUITE_DOOR_*, SUITE_*_LEVER, the heads)
# and the two west casements (SUITE_WIN_*).
V19_SUITE_CLOSET_CLEAR = V19_ROOMS['walk_in_closet']['x'] + V19_ROOMS['walk_in_closet']['z']     # 0.225 6.225 13.585 18.585: 6'-0" x 5'-0"
V19_SUITE_CLOSET_WALL_X = V19_ROOMS['closet_vestibule_wall']['x']      # 6.225 / 6.642: the closet's east wall (5 in), 1 in west of where it stood
V19_SUITE_VESTIBULE_CLEAR = V19_ROOMS['vestibule']['x'] + V19_ROOMS['vestibule']['z']            # 6.642 11.308 13.225 18.585: 4'-8" x 5'-4 5/16"
V19_SUITE_BED_OPENING_X = V19_DOORS['D10']['cut']                      # 6.642 .. 11.308 on the line z 13.225: open to the ceiling, no header
# D18, bedroom -> closet: a hinged door in the bedroom's south wall (it was a pocket door at x 3.000 .. 5.333)
V19_SUITE_CLOSET_DOOR_X = V19_DOORS['D18']['cut']                      # 3.272 .. 5.772 (2'-6"): west (latch) jamb, east (hinge) jamb
V19_SUITE_CLOSET_DOOR_HINGE = V19_DOORS['D18']['hinge']                # 'east'
V19_SUITE_CLOSET_DOOR_FACE = 'closet'                                  # the leaf hangs on the wall's closet face, z 13.585
V19_SUITE_CLOSET_DOOR_SWING = V19_DOORS['D18']['swing']                # 'south', into the closet
V19_SUITE_CLOSET_DOOR_OPEN_DEG = V19_DOORS['D18']['deg']               # 90: the leaf stands along the closet's east wall, 6 in off it
V19_SUITE_CLOSET_LEAF_W = (V19_SUITE_CLOSET_DOOR_X[1] - V19_SUITE_CLOSET_DOOR_X[0] - 2 * SUITE_CLOSET_DOOR_LINER
                           - 2 * SUITE_DOOR_HINGE_GAP)                 # 2.42
V19_SUITE_CLOSET_LEVER = V19_DOOR_KIT['lever']                         # a lever on each face: inset from the free edge, height
# D08, vestibule -> bath: the same 2'-6" door, 13/16 in further west, hung the other way round
V19_SUITE_BATH_DOOR_X = V19_DOORS['D08']['cut']                        # 6.856 .. 9.356: west (latch) jamb, east (hinge) jamb
V19_SUITE_BATH_DOOR_HINGE = V19_DOORS['D08']['hinge']                  # 'east'
V19_SUITE_BATH_DOOR_FACE = 'bath'                                      # the leaf hangs on the wall's bath face, z 18.945 (tiled: liners 0.085 proud)
V19_SUITE_BATH_DOOR_SWING = V19_DOORS['D08']['swing']                  # 'south', into the bath
V19_SUITE_BATH_DOOR_OPEN_DEG = V19_DOORS['D08']['deg']                 # 90: the leaf stands 5 in before the linen cabinet's front
# D09, hall -> vestibule: the cut stays (SUITE_ENTRY_Z), the leaf hangs on the other face of the wall
V19_SUITE_ENTRY_FACE = 'vestibule'                                     # x 11.308 (it was the hall face)
V19_SUITE_ENTRY_SWING = V19_DOORS['D09']['swing']                      # 'west', into the vestibule
V19_SUITE_ENTRY_OPEN_DEG = V19_DOORS['D09']['deg']                     # 90: the leaf stands along the bath wall, 0.54 ft off it
# the vestibule's mirror on the closet wall's vestibule face (it hung on the south wall, where the suite entry's
# leaf now stands open): centred on the suite entry's axis; (z0, z1), (y0, y1)
V19_SUITE_MIRROR_Z = ((SUITE_ENTRY_Z[0] + SUITE_ENTRY_Z[1]) / 2 - 0.625, (SUITE_ENTRY_Z[0] + SUITE_ENTRY_Z[1]) / 2 + 0.625)    # 16.137 .. 17.387
V19_SUITE_MIRROR_Y = (0.60, 6.90)
V19_SUITE_VESTIBULE_CAN = (9.0165, 17.2)                               # the vestibule's ceiling can (x, z): where it was
# the bed as A2.1 draws it (x0, x1, z0, z1): the frame (the upholstered platform rail) to the drawn outline, 6'-9 1/2"
# wide, its foot 7'-0 7/8" from the west wall; the mattress inside it, 0.100 from each long side and 0.050 from the
# foot, as it lay in the frame before. Headboard and nightstands stay.
V19_SUITE_BED_FRAME = (0.660, 7.298, 2.954, 9.746)
V19_SUITE_MATTRESS = (0.700, 7.248, 3.054, 9.646)
# the closet's hanging: rod axes. The west rods stay; the south rod stands 11 in off the south wall (it was 17.485).
# The south run's east upright (x 6.163 .. 6.223) and the fronts of its shelves (z 17.200) stay where they were:
# the upright stands against the moved wall now, and the wall's closet-face baseboard ends on it.
V19_SUITE_CLOSET_ROD_WEST_X = 1.325
V19_SUITE_CLOSET_ROD_SOUTH_Z = V19_SUITE_CLOSET_CLEAR[3] - 11.0 / 12.0  # 17.668
V19_SUITE_CLOSET_SOUTH_RUN_X1 = 6.223
V19_SUITE_CLOSET_SOUTH_RUN_Z0 = 17.200
# W01, the rear sliding door "6068 SLD DOOR": the wall opening is the frame's outer edge (Part 6 rule 2)
V19_SLIDER_X = V19_WINDOWS['W01']['range']                             # 2.439 .. 8.772 (6'-4")
V19_SLIDER_HEAD = V19_WINDOWS['W01']['y'][1]                           # 6.833 (6'-10"): the wall's header starts here
V19_SLIDER_FRAME = 2.0 / 12.0                                          # frame members: jambs and head, 2 in (clear 6'-0" x 6'-8")
V19_SLIDER_STILE = 4.0 / 12.0                                          # the panels' stiles and top rails, 4 in
V19_SLIDER_BOTTOM_RAIL_Y = 0.5                                         # the panels' bottom rails end 6 in above the floor
V19_SLIDER_SILL_Y = 0.06                                               # the threshold's top
V19_SLIDER_LAP = 4.0 / 12.0                                            # the two panels lap by one stile at the middle
V19_SLIDER_OUTER = 'east'                                              # the panel on the outer track: the fixed one. The west one slides east, on the inner track
V19_SLIDER_PULL_Y = (3.0, 4.6)                                         # the pull on the sliding panel's west stile, room face
V19_SLIDER_SHADE_HEAD = 0.12                                           # the roller shade's cassette: its top this far under the wall opening's head


def v19_suite_closet_walls():
    """Nineteenth round. The wall pieces the suite's revision ADDS round the walk-in closet [(name, x0, x1, y0, y1,
    z0, z1)]: its east wall (one plain piece, 5 in, 1 in west of the eighteenth round's) and the two pieces of its
    north wall beside the hinged door D18: the header over the door and the wall east of it. The wall WEST of the
    door is the shell piece SUITE_NORTH_WALL itself, cut back to the door's west jamb: v19_suite_existing_walls()."""
    x0, x1 = V19_SUITE_CLOSET_WALL_X
    z0, z1 = V19_SUITE_CLOSET_CLEAR[2:]
    n0, n1 = SUITE_NORTH_WALL_Z
    d0, d1 = V19_SUITE_CLOSET_DOOR_X
    return [('Primary closet east wall', x0, x1, 0.0, SUITE_CEILING, z0, z1),
            ('Primary closet north wall door header', d0, d1, SUITE_CLOSET_DOOR_HEAD, SUITE_CEILING, n0, n1),
            ('Primary closet north wall east of the door', d1, x1, 0.0, SUITE_CEILING, n0, n1)]


def v19_suite_bath_walls():
    """Nineteenth round. The closet / bath wall [(name, x0, x1, y0, y1, z0, z1)]: the wall west of the bath door
    D08 (shell piece 1885), the header over the door (1903), the wall east of it to the hall wall, and the piece
    that carries the bath's east wall north to it (the bath's step _bath_linen_niche cuts that one to its stub)."""
    z0, z1 = SUITE_BATH_WALL_Z
    d0, d1 = V19_SUITE_BATH_DOOR_X
    top = SUITE_CEILING
    ex0, ex1 = SUITE_BATH_EAST_WALL_X
    return [(SUITE_BATH_WALL_OLD[0], 0.0, d0, 0.0, top, z0, z1),
            (SUITE_BATH_WALL_OLD[1], d0, d1, SUITE_BATH_DOOR_HEAD, top, z0, z1),
            ('Primary bath north wall east of the door', d1, SUITE_BATH_WALL_X1, 0.0, top, z0, z1),
            (SUITE_BATH_EAST_WALL_EXT, ex0, ex1, 0.0, top, z1, SUITE_BATH_EAST_WALL_OLD_Z0)]


def v19_suite_existing_walls():
    """Nineteenth round. Existing shell wall objects the suite's revision reshapes: {name: (x0, x1, y0, y1, z0, z1)}
    as they are afterwards. SUITE_NORTH_WALL ends at D18's west jamb. The suite / hall wall's three pieces are as
    suite_hall_walls() gives them (the cut of D09 did not move). The shared bath's north wall is given as the suite
    leaves it; the north area then builds it 5 in thick on its hall face."""
    n0, n1 = SUITE_NORTH_WALL_Z
    out = {SUITE_NORTH_WALL: (0.0, V19_SUITE_CLOSET_DOOR_X[0], 0.0, SUITE_CEILING, n0, n1),
           'Shared bathroom north / walk-in south': (SUITE_BATH_EAST_WALL_X[1] - 0.01, 12.237, 0.0, SUITE_CEILING) + SUITE_BATH_WALL_OLD_Z}
    for row in v19_suite_bath_walls()[:2] + suite_hall_walls():
        out[row[0]] = row[1:]
    return out


def v19_suite_closet_leaf(open_deg=None):
    """Nineteenth round. The closet door's leaf (D18) at `open_deg` (default 90; 0 = closed): hinged on the east
    jamb at the closet face of the bedroom's south wall, swinging south into the closet. Open, it stands along the
    closet's east wall. The dict of _suite_swing_leaf."""
    a = V19_SUITE_CLOSET_DOOR_OPEN_DEG if open_deg is None else open_deg
    pivot = (V19_SUITE_CLOSET_DOOR_X[1] - SUITE_CLOSET_DOOR_LINER - SUITE_DOOR_HINGE_GAP / 2,
             SUITE_NORTH_WALL_Z[1] + SUITE_CLOSET_DOOR_LINER_PROUD + SUITE_DOOR_HINGE_PIN)
    return _suite_swing_leaf('Primary closet door leaf (open)' if a else 'Primary closet door leaf', pivot,
                             (-1.0, 0.0), (0.0, -1.0), V19_SUITE_CLOSET_LEAF_W, a)


def v19_suite_bath_leaf(open_deg=None):
    """Nineteenth round. The bath door's leaf (D08) at `open_deg` (default 90; 0 = closed): hinged on the east jamb
    at the bath face of the closet / bath wall (a tiled face: the liners stand 0.085 proud of it), swinging south
    into the bath. Open, it stands in front of the linen cabinet. The dict of _suite_swing_leaf."""
    a = V19_SUITE_BATH_DOOR_OPEN_DEG if open_deg is None else open_deg
    pivot = (V19_SUITE_BATH_DOOR_X[1] - SUITE_BATH_DOOR_LINER - SUITE_DOOR_HINGE_GAP / 2,
             SUITE_BATH_WALL_Z[1] + SUITE_BATH_DOOR_LINER_PROUD[1] + SUITE_DOOR_HINGE_PIN)
    return _suite_swing_leaf('Primary bath door leaf (open)' if a else 'Primary bath door leaf', pivot,
                             (-1.0, 0.0), (0.0, -1.0), SUITE_BATH_LEAF_W, a, y=SUITE_BATH_LEAF_Y)


def v19_suite_entry_leaf(open_deg=None):
    """Nineteenth round. The suite entry's leaf (D09) at `open_deg` (default 90; 0 = closed): hinged on the south
    jamb at the VESTIBULE face of the suite / hall wall, swinging west into the vestibule. Open, it stands along
    the bath wall. The dict of _suite_swing_leaf."""
    a = V19_SUITE_ENTRY_OPEN_DEG if open_deg is None else open_deg
    pivot = (SUITE_ENTRY_WALL_X[0] - SUITE_ENTRY_LINER_PROUD - SUITE_DOOR_HINGE_PIN,
             SUITE_ENTRY_Z[1] - SUITE_ENTRY_LINER - SUITE_DOOR_HINGE_GAP / 2)
    return _suite_swing_leaf('Primary suite entry door leaf (open)' if a else 'Primary suite entry door leaf', pivot,
                             (0.0, -1.0), (1.0, 0.0), SUITE_ENTRY_LEAF_W, a)


def v19_suite_staged():
    """Nineteenth round. The three staged leaves against the schedule: {door id: (the kit's plan box (x0, x1, z0,
    z1), the schedule's `staged` box, the largest difference in ft)}. The suite's revision raises when a leaf is
    more than 0.02 ft off (Part 6 rule 4)."""
    out = {}
    for sid, leaf in (('D18', v19_suite_closet_leaf()), ('D08', v19_suite_bath_leaf()), ('D09', v19_suite_entry_leaf())):
        b = leaf['aabb']
        box = (b[0], b[1], b[4], b[5])
        want = V19_DOORS[sid]['staged']
        out[sid] = (tuple(round(v, 3) for v in box), want, round(max(abs(p - q) for p, q in zip(box, want)), 4))
    return out


# Twentieth round (sizes/lastEdition.pdf, sheet A2.1 "(N) SHOWER"; DESIGN_V20 S1 to S5): the shared bathroom's
# walk-in shower, PLAN feet. One table for the build (bl/zones/baths_shared.py) and for the web data
# (tools/render/revisions_web_v19.py). The drawn rectangle is the room's whole 5'-0" (x 10.085 .. 15.085) by 3'-0"
# (z 25.362 .. 28.362: V19_ROOMS 'shared_bath').
V20_SHARED_BATH_SHOWER = dict(
    front_z=25.362,                 # the drawn front line: 4'-2" from the north wall's face, 3'-0" from the south wall's
    drain=(12.585, 26.862),         # the drawn drain, in the middle of the rectangle (x, z)
    drain_side=0.42,                # the house's square point drain (bl/zones/baths_kit.py)
    tile_x=(10.147, 15.023),        # the wall tile's faces at the shower's west and east sides, as the build lands them
    glass_x=(10.153, 12.531),       # the fixed panel on the front line, from the wood wall's tile to its free end
    #                                 (2'-4 1/2"); east of it the walk-in opening, 2'-5 7/8"
    glass_z=25.380,                 # the glass's middle plane: its room-side face 1/32 in inside the drawn line
    chase_z1=25.340,                # the WC chase's south face: the chase ends at the glass
    towel_bar_z=(23.72, 25.32),     # the bath towel bar's two posts on the east wall, north of the shower's open end
    floor_joint_z=25.652,           # an east-west joint of the room's 48 in floor tile (it lies under the mosaic)
)
