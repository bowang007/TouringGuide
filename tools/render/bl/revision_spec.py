"""Owner's design changes: plan positions shared by bl/revisions.py (Blender) and
apply_revisions_web.py (web data). SCENE feet on the architect's plan (x west->east, z rear->street)."""

# 7. kitchen skylight opening (plan's 3'-6" x 4'-0", next to the dishwasher) on the east roof plane
KITCHEN_SKY = (34.9, 38.4, 23.6, 27.6)
# 3. foyer skylights on the entry roof's east slope (its ridge runs down the middle of the foyer, x ~18.33
#    since the foyer-side wall lines up with the shared bath, relayout.FOYER_WALL)
FOYER_SKY = [(18.75, 20.75, 31.4, 34.4), (18.75, 20.75, 41.9, 44.7)]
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
BATH_WIN_Z = (19.478, 23.478)             # v8 bath (was 22.89, 25.89)
BATH_WIN_Y = (4.0, 7.0)                   # v8 bath: sill, head of the opening
BATH_WIN_OLD_Z = (22.89, 25.89)           # v8 bath: the sixth round's opening, for the web data (W13 as it was)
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
PRIMARY_BATH_SKY = None                   # v8 bath (was (2.2, 4.2, 21.5, 24.0))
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
BATH_SHOWER = (0.225, 3.225, 24.362, 28.362)          # v8 bath (was the north-west corner, see BATH_SHOWER_OLD)
BATH_SHOWER_DRAIN = (1.725, 26.362)                   # v8 bath: the sheet's centre drain (x, z)
# recessed niche in the shower's WEST wall (the outer wall, 0.45 thick): z0, z1, y0, y1, depth into the wall from its
# bath face; centred on the shower's 4 ft, its sill on a tile joint (two 24 in courses above the floor).
# (BATH_NICHE below is the sixth round's niche in the old north wall; bl/revisions.bath_door, which read it, is gone.)   v8 integrate
BATH_SHOWER_NICHE = (25.662, 27.062, 4.03, 5.23, 0.25)          # v8 bath
# freestanding tub, a rounded oval 2'-7" x 4'-10" in the north-west corner, long axis north-south, 1 in off the west
# wall and 1 3/8 in off the north wall, under the window: x0, x1, z0, z1 of its outline at the rim
BATH_TUB = (0.302, 2.879, 19.062, 23.895)             # v8 bath (new)
BATH_TUB_RIM_Y = 23.0 / 12.0                          # v8 bath: 23 in to the rim
BATH_TUB_BASIN = (0.744, 2.436, 20.149, 22.808)       # v8 bath: the flat bottom's oval as drawn (drain at its centre)
# floor-standing filler on the room (east) side of the tub, on the tub's and the window's centre line: (x, z) of its
# column. It stands free of every wall, 5.6 ft from the door pocket in the north wall (x 2.522..5.022).
BATH_TUB_FILLER = (3.11, 21.4785)                     # v8 bath (new)
# the bath's only door: the pocket door from the walk-in closet in the north wall (clear opening x0, x1; the leaf
# slides west into x 2.522..5.022). The door, its liners and the wall are the suite's revision; the room's tile base
# stops at the opening and nothing is mounted on the wall over the pocket.
BATH_OPTB_DOOR_X = (5.022, 7.522)                     # v8 bath
BATH_OPTB_POCKET_X = (2.522, 5.022)                   # v8 bath
# recessed niche in the shower's north wall (the wall between bath and walk-in closet, 0.36 thick):
# x0, x1, y0, y1, depth into the wall from its bath face
BATH_NICHE = (2.55, 3.95, 4.03, 5.23, 0.25)      # its sill on a tile joint (two 24 in courses above the floor)
# toilet in the south-west corner, its back to the south wall, facing north; the sheet's dashed box (x 0.225..3.225)
# is its clear floor space
# v8 bath (ninth round, Option B): the toilet stands in the SOUTH-east corner, its tank on the east wall, facing west;
# centre line z (1'-6" from the south wall and from the vanity's end); the sheet's dashed box is its clear floor
# space (x0, x1, z0, z1). (Sixth to eighth release: south-west corner, centre line x 1.48, facing north.)
BATH_TOILET_Z = 26.860                                # v8 bath
BATH_TOILET_CLEAR = (5.725, 9.725, 25.362, 28.362)    # v8 bath
# v8 bath: double vanity on the EAST wall from the north wall down, 1'-9" x 6'-5" (x0, x1 to the wall's face, z0, z1),
# basins centred at z (sheet 20.468 / 23.889). (Sixth to eighth release: south wall, x 3.225..9.725, z 26.62..28.362,
# basins at x 4.57 / 8.40.)
BATH_VANITY = (7.975, 9.725, 18.945, 25.362)          # v8 bath
BATH_BASINS_Z = (20.355, 23.776)                      # v8 bath
BATH_VANITY_OLD = (3.225, 9.725, 26.62, 28.362)       # v8 bath: where it was
# v8 bath: the stacked stone and its timber beam follow the vanity: the EAST wall, whole length, full height.
BATH_STONE_WALL = 'east'                              # v8 bath (was the south wall)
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
# v8 suite. Ninth round (2026-11-29), the owner: "there is a new file optionB.pdf in sizes folder, I want you to update
# the model of the house based on the optionB.pdf, you should pay more attention to the primary bathroom and the walkin
# closet next to it", and, asked how far: "Primary suite only". The suite south of the bed is re-planned as the
# architect's Option B draws it (sizes/optionB.pdf, sheet SKA005). These numbers replace the sixth round's SUITE_*
# (the 8 ft zone divided after sheet SKA002: closet 6'-1" x 8'-0", vestibule 4'-7" x 8'-0", sliding suite entry).
#
# Sheet and build. The sheet draws every wall 5 in thick; this model's partitions are 0.36 ft (4.32 in), only the
# walk-in closet's east wall is 5 in. The printed clear sizes are kept and the outer walls, the hall wall
# (x 11.308 / 11.668), the bath's east wall (x 9.725 / 10.085) and the old front wall (z 28.362 / 28.722) stay where
# they are, so: x as on the sheet; z as on the sheet up to 13.225; sheet z - 0.057 from the bedroom's south wall to
# the closet / bath wall; sheet z - 0.113 in the bath. 13'-0" + 0.36 + 5'-0" + 0.36 + 9'-5" = 28.362 - 0.225.
#   * PRIMARY BEDROOM 11'-1" x 13'-0": z 0.225..13.225 (9 in deeper).
#   * ENTRY NOOK 3'-2" x 5'-4 5/16": open to the bedroom at full height over its whole width: no door, jamb or header.
#   * WALK-IN CLOSET 7'-6" x 5'-0", the passage to the bath: a pocket door from the nook in its east wall (the leaf
#     slides NORTH) and a pocket door to the bath in its south wall (the leaf slides WEST), both in its south-east
#     corner. The bath has no other door.
#   * SUITE ENTRY (D09), hall -> nook: a hinged leaf on the SOUTH jamb at the nook face, swinging WEST into the nook,
#     shown open at 90 degrees along the nook's south wall. (Sixth round: a sliding panel on the hall face.)
#   * HALL CLOSET (new) between the bath's east wall and the hall wall, north of the shared bath: a 1'-8" hinged door
#     to the hall on the SOUTH jamb at the hall face, swinging east; shown closed.
#   * The bath's east wall runs on north to the new closet / bath wall.
#   * The bedroom's two west windows are the sheet's "2640 CASE" (2'-6" x 4'-0", sill 3'-0", head 7'-0").
# bl/zones/primary_suite_rooms.py (walls, doors, baseboards, hatch: bl/revisions.suite_rooms),
# bl/revisions.primary_bedroom_windows and bl/zones/primary_suite.py (furniture, closet fit-out) read these numbers;
# the web data (apply_revisions_web.py) should read them too. The primary bath's inside (PRIMARY_BATH_*, BATH_*), its
# window and the skylight are the bath's own constants above. Everything is SCENE feet on the architect's plan.
SUITE_CEILING = 8.0
SUITE_BEDROOM_CLEAR = (0.225, 11.308, 0.225, 13.225)     # x0, x1, z0, z1: 11'-1" x 13'-0"
SUITE_CLOSET_CLEAR = (0.225, 7.725, 13.585, 18.585)      # inside the walk-in closet: 7'-6" x 5'-0"
SUITE_ZONE_Z = SUITE_CLOSET_CLEAR[2:]                    # between the bedroom's south wall and the closet / bath wall
SUITE_CLOSET_WALL_X = (7.725, 8.142)                     # the closet's east wall (5 in): closet face, nook face
SUITE_NOOK_CLEAR = (8.142, 11.308, 13.225, 18.585)       # the entry nook: 3'-2" wide, open to the bedroom at z 13.225
SUITE_VESTIBULE_CLEAR = SUITE_NOOK_CLEAR                 # (the sixth round's name of the room at the suite entry, M14)
SUITE_HALL_CLOSET_CLEAR = (10.085, 11.308, 18.945, 20.835)   # the new closet off the hall: 1'-2 11/16" x 1'-10 11/16"
# the bedroom's south wall = the closet's north wall: shell piece 1836, built by the shell at z 12.475..12.835 from
# the west wall to x 5.922; it now stands 9 in further south and runs to the closet east wall's nook face. The header
# the shell builds over the bedroom opening (1901) goes: the bedroom is open into the nook up to the ceiling.
SUITE_NORTH_WALL = 'Retained wall over primary closet'
SUITE_NORTH_HEADER = 'Retained overhead header at open primary bedroom connection'
SUITE_NORTH_WALL_Z = (SUITE_BEDROOM_CLEAR[3], SUITE_CLOSET_CLEAR[2])     # 13.225 / 13.585: bedroom face, closet face
SUITE_NORTH_WALL_OLD_Z = (12.475, 12.835)                # where the shell builds it (the sixth round's place)
SUITE_NORTH_WALL_OLD_X1 = 5.922
SUITE_NORTH_WALL_X1 = SUITE_CLOSET_WALL_X[1]             # 8.142: its east end
# the open connection bedroom <-> nook (D10, no leaf, no header): x0, x1 on the line z = 13.225
SUITE_BED_OPENING_X = (SUITE_CLOSET_WALL_X[1], SUITE_NOOK_CLEAR[1])     # 8.142..11.308 = 3'-2"
SUITE_BED_OPENING_HEAD = SUITE_CEILING                   # no header: open to the ceiling
# the closet / bath wall: one straight wall from the west wall to the hall wall, solid across the nook's south end
SUITE_BATH_WALL_Z = (SUITE_CLOSET_CLEAR[3], 18.945)      # closet / nook face, bath / hall closet face (0.36)
SUITE_BATH_WALL_X1 = SUITE_NOOK_CLEAR[1]                 # 11.308: it ends on the hall wall's nook face
SUITE_BATH_WALL_OLD_Z = (20.835, 21.195)                 # the bath's north wall until the eighth release: the shell's
SUITE_BATH_WALL_OLD = ('Ensuite north / closet south', 'Ensuite entry', 'Shared bathroom north / walk-in south')
SUITE_BATH_WALL_OLD_X = (5.914, 8.516)                   # ... pieces 1885 | 1903 (header) | 1845 and their two joints
# the bath's east wall (shell piece 1851, from z 21.015): a new piece carries it north to the closet / bath wall
SUITE_BATH_EAST_WALL = 'Original bath / ensuite divider'
SUITE_BATH_EAST_WALL_X = (9.725, 10.085)                 # bath face, hall closet / shared bath face
SUITE_BATH_EAST_WALL_OLD_Z0 = 21.015
# closet door (D18), nook -> closet: a pocket door in the closet's east wall, at the wall's south end
SUITE_CLOSET_DOOR_W = 2.5
SUITE_CLOSET_DOOR_HEAD = 6.67
SUITE_CLOSET_DOOR_AXIS = 'z'                             # the opening runs along z in the wall x = SUITE_CLOSET_DOOR_C
SUITE_CLOSET_DOOR_C = (SUITE_CLOSET_WALL_X[0] + SUITE_CLOSET_WALL_X[1]) / 2          # 7.9335
SUITE_CLOSET_DOOR_Z = (15.915, 15.915 + SUITE_CLOSET_DOOR_W)            # 15.915..18.415: pocket jamb, strike jamb
SUITE_CLOSET_DOOR_POCKET = 'north'                       # the leaf slides north, into the wall z 13.415..15.915
SUITE_CLOSET_DOOR_LINER = 0.03          # painted jamb liners: this far into the opening (and into the wall) on each side
SUITE_CLOSET_DOOR_LINER_PROUD = 0.035   # liners and head trim stand this far off both wall faces (the house's casing)
SUITE_CLOSET_LEAF_W = 2.56              # 2'-6 3/4" leaf for the 2'-6" opening: closed, it laps 0.09 into the pocket
SUITE_CLOSET_LEAF_T = 0.115             # 1 3/8"
SUITE_CLOSET_LEAF_Y = (0.02, 6.60)
SUITE_CLOSET_SLOT = 0.0695              # half width of the pocket slot between the split jambs (leaf + 0.012 each side)
# Both pocket doors are shown open with this much of the leaf out of its pocket (the sheet draws 3 in), which leaves
# 2.17 ft between the leaf's edge and the strike jamb's liner (place_sweeps.py needs about 2.05 ft to walk through).
SUITE_CLOSET_LEAF_SHOWN = 0.30
SUITE_CLOSET_PULL = (0.14, 2.95, 3.55)  # flush pull on both faces: its centre's inset from the leading edge, y0, y1
# bath door (D08), closet -> bath: a pocket door in the closet / bath wall, at the east end of the closet's south
# wall. The bath's only door. (Until the eighth release D08 was a hinged door from the vestibule, x 6.89..9.45 in
# the wall z 20.835 / 21.195: BATH_DOOR_* above, which nothing in the build reads any more.)
SUITE_BATH_DOOR_W = 2.5
SUITE_BATH_DOOR_HEAD = 6.67
SUITE_BATH_DOOR_AXIS = 'x'                               # the opening runs along x in the wall z = SUITE_BATH_DOOR_C
SUITE_BATH_DOOR_C = (SUITE_BATH_WALL_Z[0] + SUITE_BATH_WALL_Z[1]) / 2                # 18.765
SUITE_BATH_DOOR_X = (5.022, 5.022 + SUITE_BATH_DOOR_W)   # 5.022..7.522: pocket jamb, strike jamb
SUITE_BATH_DOOR_POCKET = 'west'                          # the leaf slides west, into the wall x 2.522..5.022
SUITE_BATH_DOOR_LINER = 0.03
SUITE_BATH_DOOR_LINER_PROUD = (0.035, 0.085)             # liners / head trim proud of the wall: closet face (the house's
#                                                          casing), bath face (in front of the bath's 0.065 ft tile base)
SUITE_BATH_LEAF_W = 2.56
SUITE_BATH_LEAF_T = 0.115
SUITE_BATH_LEAF_Y = (0.055, 6.60)       # clear of the saddle
SUITE_BATH_SLOT = 0.0695
SUITE_BATH_LEAF_SHOWN = 0.30
SUITE_BATH_SADDLE_Y = 0.04              # oak saddle across the opening (the bath's tile floor is 0.028 above the oak)
# door D09, the suite entry: opening in the wall x 11.308..11.668 (shell pieces 3153 north, 3155 header, 3154 south)
SUITE_ENTRY_WALL_X = (11.308, 11.668)                    # nook face, hall face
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
SUITE_ENTRY_SWING = 'west'                               # into the nook
SUITE_ENTRY_OPEN_DEG = 90.0             # 0 = closed, 90 = square to the wall: along the nook's south wall, 6 in off it
SUITE_DOOR_HINGE_GAP = 0.01             # the suite's two hinged doors: joint between the leaf's hinge edge and its liner
SUITE_DOOR_HINGE_PIN = 0.012            # the pins' axis stands this far off the leaf's face on the swing side
SUITE_DOOR_LEAF_T = 0.115               # 1 3/8" flush slabs like the other interior doors
SUITE_DOOR_LEAF_Y = (0.02, 6.60)
SUITE_DOOR_HINGE_Y = (0.75, 3.30, 5.85)                  # three butt hinges per leaf (centre heights)
SUITE_ENTRY_LEAF_W = SUITE_ENTRY_W - 2 * SUITE_ENTRY_LINER - 2 * SUITE_DOOR_HINGE_GAP       # 2.587
SUITE_ENTRY_LEVER = (0.23, 3.0)         # lever handle on each face: inset from the free edge, height
# door D19 (new), the hall closet: opening in the same wall, its north jamb on the closet's north wall face
SUITE_HALL_CLOSET_DOOR_W = 1.667                         # 1'-8"
SUITE_HALL_CLOSET_DOOR_Z = (SUITE_HALL_CLOSET_CLEAR[2], SUITE_HALL_CLOSET_CLEAR[2] + SUITE_HALL_CLOSET_DOOR_W)   # 18.945..20.612
SUITE_HALL_CLOSET_DOOR_HEAD = 6.67
SUITE_HALL_CLOSET_DOOR_AXIS = 'z'
SUITE_HALL_CLOSET_DOOR_HINGE = 'south'
SUITE_HALL_CLOSET_DOOR_SWING = 'east'                    # out into the hall
SUITE_HALL_CLOSET_DOOR_OPEN_DEG = 0.0                    # shown closed (the sheet draws it at 45 degrees)
SUITE_HALL_CLOSET_LEAF_W = SUITE_HALL_CLOSET_DOOR_W - 2 * SUITE_ENTRY_LINER - 2 * SUITE_DOOR_HINGE_GAP   # 1.587
SUITE_HALL_CLOSET_PULL = (0.16, 3.0, 3.5)                # bar pull on the hall face: inset from the free edge, y0, y1
# v8 repair: the hall closet's leaf is shown CLOSED, flush with the hall-side casing, so its top needs the joint its
# sides have (0.01 ft): with the open doors' 6.60 it lay 0.01 ft inside the head trim (from y 6.59), faces coplanar.
SUITE_HALL_CLOSET_LEAF_Y = (0.02, SUITE_HALL_CLOSET_DOOR_HEAD - 0.08 - SUITE_DOOR_HINGE_GAP)       # 0.02 .. 6.58
# Repair at the hall face of the suite entry wall (not a design change): Bedroom 2's doorless entry D12 (header shell
# piece 'Bedroom 2 entry', z 14.75..15.11) has no west jamb; its opening runs to this wall's hall face, but the
# header stopped 0.113 ft short of it (x 11.781), a slot from the head to the ceiling. The header is carried to the
# wall, and the wall's hall-side baseboard, which the shell builds in two pieces with a 0.04 ft joint at z 14.93, is
# closed.
SUITE_BED2_HEADER = 'Bedroom 2 entry'                    # shell piece 1902: its west end goes to SUITE_ENTRY_WALL_X[1]
SUITE_BED2_HEADER_OLD_X0 = 11.781
# attic access hatch (sheet SKA002: "(E) 30X22 ATTIC ACCESS"; Option B is silent): x0, x1, z0, z1. It lies inside
# the entry nook's ceiling and stays where it is.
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
    """The three pieces of the walk-in closet's east wall [(name, x0, x1, y0, y1, z0, z1)]: the pocket wall north
    of the door (the leaf slides into it; it butts on the bedroom's south wall, whose east end is flush with this
    wall's nook face), the header over the door, and the return south of it."""
    x0, x1 = SUITE_CLOSET_WALL_X
    z0, z1 = SUITE_CLOSET_CLEAR[2:]
    d0, d1 = SUITE_CLOSET_DOOR_Z
    return [('Primary closet east wall door pocket', x0, x1, 0.0, SUITE_CEILING, z0, d0),
            ('Primary closet east wall door header', x0, x1, SUITE_CLOSET_DOOR_HEAD, SUITE_CEILING, d0, d1),
            ('Primary closet east wall south of the door', x0, x1, 0.0, SUITE_CEILING, d1, z1)]


def suite_bath_walls():
    """The closet / bath wall [(name, x0, x1, y0, y1, z0, z1)]: the pocket wall west of the bath door (shell piece
    1885, moved), the header over the door (1903, moved), the wall east of it to the hall wall (new), and the piece
    that carries the bath's east wall north to it (new)."""
    z0, z1 = SUITE_BATH_WALL_Z
    d0, d1 = SUITE_BATH_DOOR_X
    top = SUITE_CEILING
    ex0, ex1 = SUITE_BATH_EAST_WALL_X
    return [(SUITE_BATH_WALL_OLD[0], 0.0, d0, 0.0, top, z0, z1),
            (SUITE_BATH_WALL_OLD[1], d0, d1, SUITE_BATH_DOOR_HEAD, top, z0, z1),
            ('Primary bath north wall east of the door', d1, SUITE_BATH_WALL_X1, 0.0, top, z0, z1),
            ('Primary bath east wall north extension', ex0, ex1, 0.0, top, z1, SUITE_BATH_EAST_WALL_OLD_Z0)]


def suite_hall_walls():
    """The suite / hall wall x 11.308..11.668 around its two doors [(name, x0, x1, y0, y1, z0, z1)]: north of the
    suite entry (shell piece 3153), the entry's header (3155), the pier between the two doors (3154), the hall
    closet door's header (new) and the return south of that door (new), which ends on the shared bath's north wall's
    centre line as 3154 did."""
    x0, x1 = SUITE_ENTRY_WALL_X
    e0, e1 = SUITE_ENTRY_Z
    h0, h1 = SUITE_HALL_CLOSET_DOOR_Z
    top = SUITE_CEILING
    return [('Aligned primary-suite east wall — north', x0, x1, 0.0, top, 12.655, e0),
            ('Aligned primary-suite entry header', x0, x1, SUITE_ENTRY_HEAD, top, e0, e1),
            ('Aligned primary-suite east wall — south', x0, x1, 0.0, top, e1, h0),
            ('Hall closet door header', x0, x1, SUITE_HALL_CLOSET_DOOR_HEAD, top, h0, h1),
            ('Hall closet door wall south return', x0, x1, 0.0, top, h1, SUITE_BATH_EAST_WALL_OLD_Z0)]


def suite_existing_walls():
    """Existing shell / SCENE wall objects the round reshapes: {name: (x0, x1, y0, y1, z0, z1)} as they are afterwards.
    (The header SUITE_NORTH_HEADER is removed; the bath's east wall SUITE_BATH_EAST_WALL keeps its box and gets the
    new piece 'Primary bath east wall north extension'.)"""
    n0, n1 = SUITE_NORTH_WALL_Z
    out = {SUITE_NORTH_WALL: (0.0, SUITE_NORTH_WALL_X1, 0.0, SUITE_CEILING, n0, n1),
           'Shared bathroom north / walk-in south': (SUITE_BATH_EAST_WALL_X[1], 12.237, 0.0, SUITE_CEILING) + SUITE_BATH_WALL_OLD_Z}
    for row in suite_bath_walls()[:2] + suite_hall_walls()[:3]:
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
    opening's width = closed, 0 = flush with the pocket jamb). The pocket is north of the opening."""
    s = SUITE_CLOSET_LEAF_SHOWN if shown is None else shown
    return _suite_pocket_leaf('Primary closet pocket door leaf (open)', 'z', SUITE_CLOSET_DOOR_C, SUITE_CLOSET_LEAF_T,
                              SUITE_CLOSET_DOOR_Z[0], -1.0, s, SUITE_CLOSET_LEAF_W, SUITE_CLOSET_LEAF_Y)


def suite_bath_leaf(shown=None):
    """The bath's pocket door leaf, `shown` ft out of its pocket (default SUITE_BATH_LEAF_SHOWN), which is west of
    the opening."""
    s = SUITE_BATH_LEAF_SHOWN if shown is None else shown
    return _suite_pocket_leaf('Primary bath pocket door leaf (open)', 'x', SUITE_BATH_DOOR_C, SUITE_BATH_LEAF_T,
                              SUITE_BATH_DOOR_X[0], -1.0, s, SUITE_BATH_LEAF_W, SUITE_BATH_LEAF_Y)


def _suite_hinged_leaf(name, liner_z, face_x, out, w, open_deg, y=None):
    """A leaf in the suite / hall wall hinged on its SOUTH jamb. `liner_z` = the south liner's face toward the
    opening, `face_x` = the liners' edge on the side the leaf swings to, `out` = -1 (swings west, into the nook) or
    +1 (east, into the hall). Like laundry_leaf(): the leaf turns about its hinge pins, which stand on the joint
    between its hinge edge and the liner, SUITE_DOOR_HINGE_PIN proud of its face on the swing side; closed, that
    face is flush with the liners' edge. Returns a dict: `name`, the pin axis `pivot` (x, z), unit vectors in plan
    `along` (hinge -> free edge) and `through` (swing-side face -> the other face), `corner` (x, z) = the leaf's
    hinge-edge / swing-side-face corner, `rot` (radians about +Y, the SCENE object / ctx.box_c convention), the leaf
    box as `center` (x, y, z) + `size` (width, height, thickness) and its axis-aligned bounds `aabb`."""
    a = math.radians(open_deg)
    px = face_x + out * SUITE_DOOR_HINGE_PIN
    pz = liner_z - SUITE_DOOR_HINGE_GAP / 2
    along = (out * math.sin(a), -math.cos(a))        # closed: north, toward the other jamb; open: out of the wall
    through = (-out * math.cos(a), -math.sin(a))     # closed: into the wall; open 90: north
    u0, v0 = SUITE_DOOR_HINGE_GAP / 2, SUITE_DOOR_HINGE_PIN
    th = SUITE_DOOR_LEAF_T
    y0, y1 = SUITE_DOOR_LEAF_Y if y is None else y          # v8 repair: `y` (the hall closet's closed leaf)

    def at(u, v):
        return px + along[0] * (u0 + u) + through[0] * (v0 + v), pz + along[1] * (u0 + u) + through[1] * (v0 + v)
    cx, cz = at(w / 2, th / 2)
    cs = [at(u, v) for u in (0.0, w) for v in (0.0, th)]
    xs, zs = [c[0] for c in cs], [c[1] for c in cs]
    return {'name': name, 'pivot': (px, pz), 'corner': at(0.0, 0.0), 'along': along, 'through': through,
            'rot': math.atan2(-along[1], along[0]), 'center': (cx, (y0 + y1) / 2, cz), 'size': (w, y1 - y0, th),
            'aabb': (min(xs), max(xs), y0, y1, min(zs), max(zs)), 'out': out}


def suite_entry_leaf(open_deg=None):
    """The suite entry's leaf (D09) at `open_deg` (default SUITE_ENTRY_OPEN_DEG; 0 = closed, 90 = square to the wall,
    lying along the nook's south wall): hinged on the south jamb at the nook face, swinging west into the nook."""
    a = SUITE_ENTRY_OPEN_DEG if open_deg is None else open_deg
    return _suite_hinged_leaf('Primary suite entry door leaf (open)' if a else 'Primary suite entry door leaf',
                              SUITE_ENTRY_Z[1] - SUITE_ENTRY_LINER, SUITE_ENTRY_WALL_X[0] - SUITE_ENTRY_LINER_PROUD, -1.0,
                              SUITE_ENTRY_LEAF_W, a)


def suite_hall_closet_leaf(open_deg=None):
    """The hall closet's leaf (D19) at `open_deg` (default SUITE_HALL_CLOSET_DOOR_OPEN_DEG = closed): hinged on the
    south jamb at the hall face, swinging east into the hall."""
    a = SUITE_HALL_CLOSET_DOOR_OPEN_DEG if open_deg is None else open_deg
    return _suite_hinged_leaf('Hall closet door leaf (open)' if a else 'Hall closet door leaf',
                              SUITE_HALL_CLOSET_DOOR_Z[1] - SUITE_ENTRY_LINER, SUITE_ENTRY_WALL_X[1] + SUITE_ENTRY_LINER_PROUD,
                              1.0, SUITE_HALL_CLOSET_LEAF_W, a, y=SUITE_HALL_CLOSET_LEAF_Y)      # v8 repair


# ---------------------------------------------------------------------------------------------------------------------
# Seventh round (2026-11-21), the owner: "Set all windows to white color, and it should have grid line for these
# windows". bl/revisions.white_windows reads these numbers and works on every window and glazed door of the built
# model (W01..W15, W17 and the living room's garden door D14; the skylights W16, W18..W20 are left alone).
WINDOW_WHITE = 'window_white'             # bl/materials.py: satin white frames, sashes and grid bars
WINDOW_FRAME_WAS = 'black_aluminum'       # the frame material until the sixth round (the skylights keep it)
WINDOW_GLASS = ('M_glass_clear', 'M_glass_frosted')      # a window pane: an upright piece of this glass in `openings`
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
