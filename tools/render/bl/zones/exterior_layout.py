"""Site plan of the exterior zone (plan feet: x west -> east, z garden (north, -) -> street (south, +)).

Nineteenth round: the site follows the architect's set (sizes/latestDesign.pdf; since the twentieth round
sizes/lastEdition.pdf, which changes the bay's outline; sheets A2.0 site / roof plan and A3.0 elevations) where the set draws it, and stays as built where the specification leaves it (the house's place
on the lot, fences, side yards, the driveway's width and joints, the planter strip, the street).

  * the house's outer faces are the finished faces of the built model: west x -0.225, rear z -0.225, east x 39.645,
    the garage's stucco face z 52.850, the entry wall's face z 46.672 at the back of the open recess; the wing's
    street end is Bedroom 3's bay, whose stucco runs from the west wall's face (z 52.447) round its front (z 54.070,
    1'-6" in front of the wing gable's face z 52.570) to the recess's west face (z 52.447);
  * the ground (sheet A3.0): 11 in below the house floor at the street, 1'-2" at the rear, a straight fall along
    both sides between z 11.608 and the rear wall (grade());
  * the entry: an open recess with a slab 5 in below the floor, and in front of it a concrete landing joined to
    the driveway (no canopy, no piers, no walk to the street);
  * two rear landings, 7'-0" x 3'-0" and 4'-6" x 3'-0", tops 7 in below the floor, no step round them.

The exterior is not warped (bl/warp.py skips it). Rectangles are (x0, x1, z0, z1). The fences, the planting, the
street and the neighbourhood are modelled on a LEVEL site at GRADE (-0.60, as since the first round) and set down
on the ground by exterior_site.settle(); everything else is built on the ground line itself.
"""
from .. import garage_spec as GS
from .. import revision_spec as RS
from .. import roof as RF                # plain numbers: the bay's outlines (BAY_OUT, BAY_WALL)
from .exterior_util import GRADE

# ---- property lines / fences (as built) ------------------------------------------------------
FW, FE, FN = -5.808, 46.192, -23.225    # west / east side lot lines (fences), rear lot line (fence)
GATE_WZ = 50.5                           # west side-yard return fence + gate
GATE_EZ = 48.0                           # east side-yard return fence + gate (~4'-10" behind the garage face)
FENCE_TOP = 5.6                          # top of the 6'-2" slat fence on the level site (GRADE -0.6)
FRONT_FENCE_X1 = 15.145                  # east end of the low front fence (as built: it ended at the old walk)

# ---- house outer faces ------------------------------------------------------------------------
HX0, HX1, HZ0 = -0.225, 39.645, -0.225  # west, east, rear wall outer faces
GARAGE_FRONT = GS.FRONT_STUCCO           # 52.850: garage stucco face (wall 52.335 .. 52.785 + skin)
BED3_FRONT = RS.V19_WALLS['wing_street']['box'][5] + RS.V19_STUCCO     # 52.570: the wing's street line (the face
#                                          of its gable above 8 ft; the porch slab, the landing and the front bed
#                                          are set out from it)
ENTRY_FACE = RS.V19_WALLS['entry']['box'][5]                           # 46.672: the entry wall's outer face
# the open entry recess between the wing and the garage: west face, east face, back face, the wing's street line
RECESS = (15.535, 21.218, ENTRY_FACE, BED3_FRONT)
PORCH = RECESS                           # (the name the other exterior modules know it by)
PORCH_TOP = RS.V19_LEVELS['porch']       # -0.417: the recess slab, 5 in below the floor
# Bedroom 3's bay, the wing's whole street end (spec V19-OUTSIDE-13). BAY: its outside (stucco) outline from the
# west wall's outer face round its front to the recess's west face: (-0.225, 52.447), (4.570, 54.070),
# (10.740, 54.070), (15.535, 52.447). BAY_BOX: the same four corners of its wall boxes, 3/4 in behind the stucco
BAY = [tuple(p) for p in RF.BAY_OUT]
BAY_BOX = [tuple(p) for p in RF.BAY_WALL]
CHIMNEY = (HX1, 41.562, 11.642, 16.642)  # the chimney's foot on the east wall (spec V19-OUTSIDE-12; bl/roof.py)
VEHICLE_DOOR = GS.VEHICLE_RO_X           # 22.828 .. 37.828: the vehicle door's wall opening
SIDE_DOOR_Z = GS.SIDE_DOOR_Z             # 35.585 .. 38.251: the garage's side door in the east wall
GARAGE_DOOR = GS.VEHICLE_DOOR_X          # 22.911 .. 37.745: the 14'-10" door between its jamb boards
GARAGE_WALL_IN = GS.FRONT_WALL[0]        # 52.335: inside face of the garage front wall

# ---- levels (sheet A3.0; the house floor is y 0) ------------------------------------------------
GRADE_FRONT = RS.V19_LEVELS['grade_street']      # -0.917: the ground at the street and the garage floor
GRADE_REAR = RS.V19_LEVELS['grade_rear']         # -1.167: the ground at the rear
GRADE_BREAK_Z = RS.V19_GRADE_BREAK_Z             # 11.608: south of it the ground is level at GRADE_FRONT
GRADE_REAR_Z = RS.V19_GRADE_REAR_Z               # -0.225: north of it the ground is level at GRADE_REAR
SCREED_Y = RS.V19_LEVELS['screed']               # -0.417: the stucco's foot; the concrete band shows below it
FLAT = GRADE                                     # -0.60: the level site that settle() sets down on the ground


def grade(z):
    """The ground line (y) at plan z: level behind the rear wall, a straight rise of 3 in along both sides of the
    house to z 11.608, level from there to the street."""
    t = (z - GRADE_REAR_Z) / (GRADE_BREAK_Z - GRADE_REAR_Z)
    return GRADE_REAR + (GRADE_FRONT - GRADE_REAR) * min(max(t, 0.0), 1.0)


# ---- shifts against the original (concept) site, for the context / far-neighbourhood modules -----
FRONT_DZ = 76.559 - 66.5                 # street side moved south: old sidewalk z 66.5 -> new property line
REAR_DZ = FN - (-12.4)                   # rear lot line moved north: old rear fence z -12.4

# ---- back garden ---------------------------------------------------------------------------------
# The two rear landings (A2.1 "(N) LANDING", numbers of V19-SUITE-07 and V19-GREAT-13 = revision_spec.V19_FLOORS):
# platforms against the rear wall, tops 7 in below the floor, their three free sides closed down to the ground,
# no step round them. DECK is the living room's (it was the long ipe deck), LANDING the primary bedroom's.
_FLOORS = {name: (y, rect) for name, y, rect in RS.V19_FLOORS}
DECK = _FLOORS['rear landing, living'][1]        # 23.299 .. 27.799, -3.225 .. -0.225
LANDING = _FLOORS['rear landing, primary'][1]    # 2.106 .. 9.106, -3.225 .. -0.225
DECK_TOP = _FLOORS['rear landing, living'][0]    # -0.583
PEB_W = 0.75                             # 9 in river-pebble border on the three free sides of each landing
REAR_BED = (FW + 0.12, FE - 0.12, FN + 0.12, FN + 2.4)
DECK_BORDER = (DECK[0] - PEB_W, DECK[1] + PEB_W, DECK[2] - PEB_W, HZ0)
LANDING_BORDER = (LANDING[0] - PEB_W, LANDING[1] + PEB_W, LANDING[2] - PEB_W, HZ0)
DRIPS = [(-1.225, LANDING_BORDER[0], -1.23, HZ0),                     # pebble drip strips along the rear wall,
         (LANDING_BORDER[1], DECK_BORDER[0], -1.23, HZ0),             # from 1 ft west of the house to 1 ft east
         (DECK_BORDER[1], HX1 + 1.0, -1.23, HZ0)]                     # of it, between and beside the landings

LAWNS_REAR = [
    (FW + 0.12, LANDING_BORDER[0], REAR_BED[3], DRIPS[0][2]),                     # west lawn (L-shaped with next)
    (FW + 0.12, DRIPS[0][0], DRIPS[0][2], HZ0),
    (LANDING_BORDER[0], LANDING_BORDER[1], REAR_BED[3], LANDING_BORDER[2]),        # north of the primary landing
    (LANDING_BORDER[1], DECK_BORDER[0], REAR_BED[3], DRIPS[1][2]),               # between the two landings
    (DECK_BORDER[0], DECK_BORDER[1], REAR_BED[3], DECK_BORDER[2]),               # north of the living landing
    (DECK_BORDER[1], FE - 0.12, REAR_BED[3], DRIPS[2][2]),                       # east lawn (L-shaped with next)
    (DRIPS[2][1], FE - 0.12, DRIPS[2][2], HZ0),
]

# ---- side yards (fence bed | pebble zone with pavers | house): as built -----------------------------
W_BED = (FW + 0.12, -4.05, HZ0, GATE_WZ - 0.12)
W_PEB = (-4.05, HX0, HZ0, GATE_WZ - 0.12)
W_PAVERS_X = (-3.75, -1.15)
E_PEB = (HX1, 43.45, HZ0, GATE_EZ - 0.12)
E_BED = (43.45, FE - 0.12, HZ0, GATE_EZ - 0.12)
E_PAVERS_X = (40.24, 42.59)

# ---- front ---------------------------------------------------------------------------------------
SIDEWALK = (76.559, 81.059)              # z band from the front property line
PARK = (SIDEWALK[1], SIDEWALK[1] + 4.5)  # planting strip between sidewalk and curb
CURB = (PARK[1], PARK[1] + 0.5)
GUTTER = (CURB[1], CURB[1] + 1.5)
STREET = (GUTTER[1], GUTTER[1] + 34.0)
FAR_GUTTER = (STREET[1], STREET[1] + 1.5)
FAR_CURB = (FAR_GUTTER[1], FAR_GUTTER[1] + 0.5)
FAR_PARK = (FAR_CURB[1], FAR_CURB[1] + 4.5)
FAR_WALK = (FAR_PARK[1], FAR_PARK[1] + 4.5)
WALK_TOP = -0.55                         # sidewalk and street on the level site (FLAT): the street and the
STREET_TOP = -1.0                        # neighbourhood modules build to these and settle() sets them down
# the real levels: the sidewalk lies on the front ground line, so the driveway is level from the garage slab to the
# sidewalk; the street right-of-way and everything south of it keeps its height against the sidewalk
WALK_Y = GRADE_FRONT                     # sidewalk top, -0.917
ROW_DROP = WALK_Y - WALK_TOP             # -0.367: how far settle() lowers the right-of-way and what lies south of it
STREET_Y = STREET_TOP + ROW_DROP         # gutter line of the street, -1.367
FRONT_FENCE_Z = SIDEWALK[0] - 0.45       # low front fence line (west front lawn only)


def settle_dy(z):
    """How far a point of the level site (FLAT) at plan z is lowered onto the real ground."""
    if z > SIDEWALK[0] + 1e-3:
        return ROW_DROP
    return grade(z) - FLAT


# the driveway: width, six panels and gravel joints as built (x 22.755 .. 39.456, from the garage slab's street
# edge on the front wall's centre line to the sidewalk); level on the front ground line now
DRIVE = (22.755, 39.456, GS.SLAB_Z[1], SIDEWALK[0])
DRIVE_TOP0, DRIVE_TOP1 = GRADE_FRONT, WALK_Y     # at the garage slab / at the sidewalk: level, -0.917
# the concrete landing in front of the recess (A2.0), top flush with the driveway; plan corners clockwise from its
# north-west corner: west edge x 16.277, south edge 3'-0" in front of the garage's street face, then the diagonal
# to the driveway's west edge
LANDING_SLAB = [(16.277, BED3_FRONT), (RECESS[1], BED3_FRONT), (RECESS[1], GARAGE_FRONT), (DRIVE[0], GARAGE_FRONT),
                (DRIVE[0], 58.400), (19.677, GARAGE_FRONT + 3.0), (16.277, GARAGE_FRONT + 3.0)]
WALKWAY = (16.082, 20.581)               # where the paver walk lay (it is gone; the mailbox still stands at its
#                                          street end, 0.35 ft west of this line)
STRIP = (20.981, DRIVE[0], 58.6, SIDEWALK[0])    # planted gravel strip beside the driveway, south of the landing
FRONT_BED_D = 5.04                       # depth of the planting bed in front of the wing's street face
W_FRONT_BED = (FW + 0.12, -0.26, GATE_WZ + 0.12, BED3_FRONT)
FRONT_BED = (FW + 0.12, LANDING_SLAB[0][0], BED3_FRONT, BED3_FRONT + FRONT_BED_D)   # with the strip beside the landing
# ... and the two small triangles between that bed's house edge (the wing's street line) and the bay's canted walls,
# which leave the wing's corners 1 1/2 in behind that line: the mulch runs on to the walls' feet there (rectangles
# that end under the walls; the west one starts on the west front bed's edge, the east one ends on the porch slab)
_BAY_AT_LINE = [p[0] + (BED3_FRONT - p[1]) * (q[0] - p[0]) / (q[1] - p[1]) for p, q in ((BAY[0], BAY[1]), (BAY[3], BAY[2]))]
FRONT_BED_CORNERS = [(W_FRONT_BED[1], _BAY_AT_LINE[0] + 0.05, BAY[0][1] - 0.05, BED3_FRONT),
                     (_BAY_AT_LINE[1] - 0.05, RECESS[0], BAY[3][1] - 0.05, BED3_FRONT)]
FRONT_LAWN = (FW + 0.12, RECESS[0], BED3_FRONT + FRONT_BED_D, FRONT_FENCE_Z - 0.2)
FRONT_STRIP = (FW + 0.12, RECESS[0], FRONT_FENCE_Z + 0.12, SIDEWALK[0])
# the lawn where the walk and its gravel lay: from the bed and the landing to the sidewalk, east to the gravel strip
# (plan polygons; the landing's diagonal edge is its north-east side)
_LS, _XS, _ZD = GARAGE_FRONT + 3.0, STRIP[0], 58.400
_ZX = _LS + (_XS - 19.677) * (_ZD - _LS) / (DRIVE[0] - 19.677)       # where the diagonal crosses x 20.981: 56.930
FRONT_LAWN_EAST = [
    [(RECESS[0], FRONT_BED[3]), (LANDING_SLAB[0][0], FRONT_BED[3]), (LANDING_SLAB[0][0], SIDEWALK[0]),
     (RECESS[0], SIDEWALK[0])],
    [(LANDING_SLAB[0][0], _LS), (19.677, _LS), (19.677, SIDEWALK[0]), (LANDING_SLAB[0][0], SIDEWALK[0])],
    [(19.677, _LS), (_XS, _ZX), (_XS, SIDEWALK[0]), (19.677, SIDEWALK[0])],
    [(_XS, _ZX), (DRIVE[0], _ZD), (DRIVE[0], STRIP[2]), (_XS, STRIP[2])],
]
E_FRONT_BED1 = (HX1 + 0.04, FE - 0.12, GATE_EZ + 0.12, GARAGE_FRONT)
E_FRONT_BED2 = (DRIVE[1], FE - 0.12, GARAGE_FRONT, SIDEWALK[0])
E_BANK_X = DRIVE[1] + 2.7                # (the east bed's bank began here while the driveway rose to the floor)

# Surfaces that run on under a fence. The rectangles above stop 0.2 / 0.12 ft short of the low front fence (the
# planting is laid out in them); built so, a strip of the bare ground plane showed under that fence, which lies
# 0.09 ft below the ground line in front of the house. exterior_site.soft_surfaces builds each surface over
# SURFACE_TO_FENCE.get(its name, its rectangle). The side yards' surfaces keep their rectangles (as built).
SURFACE_TO_FENCE = {
    'lawn front': (FRONT_LAWN[0], FRONT_LAWN[1], FRONT_LAWN[2], FRONT_FENCE_Z),
    'pebbles front strip': (FRONT_STRIP[0], FRONT_STRIP[1], FRONT_FENCE_Z, FRONT_STRIP[3]),
}

# ---- what the planting was laid out on until the eighteenth round -------------------------------------
# exterior_plants draws every position from one random sequence. So that the plants the specification leaves
# keep their places, the rows are still laid out on these rectangles (the same count of draws) and a plant is then
# moved, or left out, where the plan changed.
V18_BED3_FRONT = 53.96                   # the wing's old stucco face
V18_FRONT_BED = (FW + 0.12, 15.445, V18_BED3_FRONT, 59.0)
V18_PIER_W_X0 = 14.028                   # west edge of the old porch's west pier (the front bed's row ended here)
V18_STRIP = (20.981, DRIVE[0], 54.915, SIDEWALK[0])


def drive_top(z):
    """Top of the driveway at plan z: level on the front ground line."""
    return DRIVE_TOP0


def bank_top(x, z, x_low, x_high):
    """Bed level beside the driveway ON THE LEVEL SITE (FLAT; settle() sets the plants down): the driveway lies
    on the ground now (it rose to the house floor before), so the beds beside it are level."""
    return FLAT + (0.04 if x > DRIVE[1] else 0.03)       # the east bed's mulch / the gravel strip west of it
