"""Nineteenth round (sizes/latestDesign.pdf): the garage and the ground-level pieces round it, as numbers.

Pure Python (no bpy), plan feet (x west -> east, y up with the house floor at 0, z rear -> street). Read by
bl/garage.py (after the warp), bl/zones/exterior_layout.py, exterior_site.py, exterior_garage.py and
bl/zones/hall_entry_garage.py (build_garage). The numbers are those of the specification's items
V19-OUTSIDE-15 to -25; the levels and the two doors' rows are taken from bl/revision_spec.py (V19_LEVELS,
V19_DOORS), so that a number lives in one place.

  the room        inside x 21.578 .. 39.195, z 31.418 .. 52.335: no wall moves
  FLOOR_Y         the garage floor, 11 in below the house floor (-0.917); the ceiling stays at 8.000
  STEP            the step at the foyer door D02: 1'-0" x 3'-8" in the north-west corner, top -0.458 (two risers)
  SIDE_DOOR       D20, the "2868 DOOR" in the east wall: wall opening z 35.585 .. 38.251, y -0.917 .. 5.750
  VEHICLE_*       D15: wall opening x 22.828 .. 37.828, y -0.917 .. 6.083; the door 14'-10" x 6'-11" in 3 x 4 panels
  WATER_HEATER_*  the floor tank in the north-east corner, on an 18 in stand
  CABINET_RUN     the north cabinet run that stays: x 26.049 .. 35.424
  CHARGER_Z, ..   where the charger hangs now; the slat wall stays in plan
  SCREED_Y        the stucco's foot on every outside wall (-0.417); the concrete band shows below it
"""
from . import revision_spec as RS

IN = 1.0 / 12.0

# ---- the room (inside faces; V19-OUTSIDE-23: they stay)
GX0, GX1, GZ0, GZ1 = 21.578, 39.195, 31.418, 52.335
WEST_WALL = (21.218, 21.578)                     # the foyer / garage wall (0.36)
NORTH_WALL = (31.058, 31.418)                    # the kitchen / garage wall (0.36)
EAST_WALL = (39.195, 39.645)                     # outer wall (0.45), no stucco skin
FRONT_WALL = (52.335, 52.785)                    # outer wall (0.45); its stucco skin's face is at 52.850
FRONT_STUCCO = FRONT_WALL[1] + RS.V19_STUCCO     # 52.850
SLAB_X = (21.398, 39.420)                        # the slab as the shell builds it: to the walls' centre lines
SLAB_Z = (31.238, 52.560)
# the house's two other outer walls that meet the east wall's line at the rear (they stay; bl/garage.rear_corners
# closes the two rear corners, where the rear wall and the side walls end on each other's centre lines)
REAR_WALL = (-0.225, 0.225)                      # the rear wall (0.45), z
HOUSE_WEST_WALL = (-0.225, 0.225)                # the house's west wall (0.45), x; the east wall's line is EAST_WALL

# ---- levels (house floor = 0)
FLOOR_Y = RS.V19_LEVELS['garage']                # -0.917
STEP_Y = RS.V19_LEVELS['garage_step']            # -0.458
CEILING_Y = RS.V19_CEILING                       # 8.000: the room is 8'-11" high
SCREED_Y = RS.V19_LEVELS['screed']               # -0.417
PORCH_Y = RS.V19_LEVELS['porch']                 # -0.417
SLAB_T = 4 * IN                                  # the slab, 4 in thick, on the lowered foundation

# ---- V19-OUTSIDE-18: the step at the foyer door (x0, x1, z0, z1)
STEP = (GX0, GX0 + 1.0, GZ0, GZ0 + 3.0 + 8 * IN)                    # 21.578 .. 22.578, 31.418 .. 35.085

# ---- V19-OUTSIDE-20: the side door D20 (the schedule's row; built by the shared kit)
D20 = RS.V19_DOORS['D20']
SIDE_DOOR_Z = D20['cut']                         # 35.585 .. 38.251: the wall opening = the frame's outer edge
SIDE_DOOR_Y = D20['y']                           # -0.917 .. 5.750
SIDE_DOOR_CLEAR = (SIDE_DOOR_Z[0] + 2 * IN, SIDE_DOOR_Z[1] - 2 * IN)   # 35.751 .. 38.085 between the 2 in frames

# ---- V19-OUTSIDE-21: the vehicle door D15
D15 = RS.V19_DOORS['D15']
VEHICLE_RO_X = D15['cut']                        # 22.828 .. 37.828: the wall opening, 15'-0"
VEHICLE_Y = D15['y']                             # -0.917 .. 6.083
VEHICLE_HEAD_Y = VEHICLE_Y[1]
VEHICLE_JAMB = 1 * IN                            # jamb boards between the wall's ends and the door
VEHICLE_DOOR_X = (VEHICLE_RO_X[0] + VEHICLE_JAMB, VEHICLE_RO_X[1] - VEHICLE_JAMB)     # 22.911 .. 37.745: 14'-10"
VEHICLE_DOOR_Y = (FLOOR_Y, 6.000)                # 6'-11" high
VEHICLE_DOOR_T = 1.5 * IN                        # 1 1/2 in thick
VEHICLE_DOOR_Z = (FRONT_WALL[0] - VEHICLE_DOOR_T, FRONT_WALL[0])    # 52.210 .. 52.335: on the wall's inside face
VEHICLE_OLD_X = (22.958, 37.815)                 # the opening as the warp leaves it, head 7.000
# 3 panels wide by 4 high, each 4'-8 1/2" x 1'-6 1/8", 2 in between them, 2 1/4 in round the outside
VEHICLE_PANELS_X = ((23.099, 27.807), (27.974, 32.682), (32.849, 37.557))
VEHICLE_PANELS_Y = ((-0.729, 0.781), (0.948, 2.458), (2.625, 4.135), (4.302, 5.812))
VEHICLE_PANEL_REC = 0.375 * IN                   # the panels sit 3/8 in back from stiles and rails
VEHICLE_SECTIONS_Y = (0.8645, 2.5415, 4.2185)    # the joints between the four sections, in the middle of the rails

# ---- V19-OUTSIDE-19: the water heater
WATER_HEATER_C = (GX1 - 1.287, GZ0 + 1.438)      # 37.908, 32.856
WATER_HEATER_D = 20 * IN                         # 1'-8"
WATER_HEATER_STAND = 1.5                         # an 18 in stand: its top at 0.583
WATER_HEATER_TANK = 4.75                         # the tank: its top at about 5.363
WATER_HEATER_STAND_HALF = 0.95                   # half the stand's side

# ---- V19-OUTSIDE-22: the fit-out that stays (plan feet)
CABINET_RUN = (26.049, 35.424)                   # three base and three wall cabinets under one worktop
CHARGER_Z = (48.500, 49.040)                     # the charger's body on the east wall
CHARGER_HOLSTER_Z = (49.462, 49.702)
CHARGER_SHIFT = 12.711                           # how far south of its old place that is
SLAT_WALL_Z = (38.473, 47.252)
# the garage's light switch and the opener's button: on the garage face of the west wall, on the latch (south)
# side of D02, at their height above the HOUSE floor; so far past the opening's edge (as before)
SWITCH_OFF, BUTTON_OFF, SWITCH_Y = 0.42, 0.95, 4.0

# ---- the walls' feet: inside, a base under each wall carries the paint down to the slab
BASE_IN = 0.2                                    # the bases reach this far into the wall from its inside face


def panel_boxes():
    """The twelve panels of the vehicle door, (row from the foot, column from the west, x0, x1, y0, y1)."""
    return [(r, c, x0, x1, y0, y1) for r, (y0, y1) in enumerate(VEHICLE_PANELS_Y)
            for c, (x0, x1) in enumerate(VEHICLE_PANELS_X)]


if __name__ == '__main__':
    print('floor', FLOOR_Y, 'step', STEP, STEP_Y)
    print('D20', SIDE_DOOR_Z, SIDE_DOOR_Y, 'clear', SIDE_DOOR_CLEAR)
    print('D15 opening', VEHICLE_RO_X, VEHICLE_Y, 'door', VEHICLE_DOOR_X, VEHICLE_DOOR_Y, VEHICLE_DOOR_Z)
    print('water heater', WATER_HEATER_C, 'stand top', FLOOR_Y + WATER_HEATER_STAND)
