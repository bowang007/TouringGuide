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
# again). With 'south' bl/revisions.bath_window leaves the west wall whole and
# bl/zones/baths_primary._niche_recess cuts the recess.
BATH_SHOWER_NICHE = (7.525, 8.925, 4.03, 5.23, 0.25)            # v17 bath (twelfth to sixteenth round, west wall: z 26.162..27.562)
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
