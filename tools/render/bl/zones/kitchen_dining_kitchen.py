"""Warm vintage-American kitchen for the kitchen_dining zone (owner's style images: "kitchen
closet / cloest style", "kitchen island and style", "kitchen window (style)"), laid out as sheet A2.1 of
sizes/latestDesign.pdf draws it (nineteenth round, specification items V19-GREAT-14 to -22).

Along the south (garage) wall, from the wall stub at the hall: a stainless-steel French-door refrigerator in
its bay under a two-door cabinet; the 2'-6" tall unit with a built-in microwave over three drawers (the wall
oven is gone: the range has the oven); 3'-6" of counter; the 36in range under the cream plaster hood; 3'-6" of
counter; the corner. Along the east wall, from the island's north edge line: a drawer base, the dishwasher, the
fireclay apron sink under the kitchen window, a drawer base, the corner. Glass-front uppers between the tall
unit and the hood, walnut open shelves with brass gallery rails from the hood to the east wall, honed marble
worktops 2'-0" deep with a scalloped marble slab and a brass pot filler behind the range, whitewashed brick
tile on the shelf wall and the sink wall. The island: a white-oak drawer body under an 8'-0" x 4'-0" honed
quartzite top that overhangs 1'-0" on the dining side, where four leather counter stools stand.

ALL NUMBERS ARE FEET ON THE ARCHITECT'S PLAN (the built house): south wall face z 31.058, east wall face
x 39.195, flat ceiling y 8.0. The zone is built before bl/warp.py runs, so kitchen_dining.build() carries
everything this file builds back onto the concept plan when it is done (kitchen_dining_geo.plan_to_concept),
and the warp returns each piece to the place and size written here.

Warp classes (bl/warp.py goes by name): run fronts, carcasses, crowns, splashes, tile, worktops, the hood
('... soffit ...'), the refrigerator, the range's body, door, handle and decks, knobs and cup pulls ('...
hardware panel') are fitted pieces: every vertex returns to its place whatever stands near. The microwave
('... oven ...'), the dishwasher's front and pull, the range's grates, burners and knobs, the faucet, the pot
filler and the stools are loose: the warp moves them rigidly in the clusters they form with what touches them.
"""
import math

import bmesh

from .. import revision_spec as RS
from . import kitchen_dining_cabs as C
from . import kitchen_dining_mats as KM
from .kitchen_dining_geo import Geo, P, principled, srgb

# ----------------------------------------------------------------------------- constants
_ROOM = RS.V19_ROOMS['great_room']
WALL_S = _ROOM['z'][1]    # 31.058: room face of the kitchen / garage wall
WALL_E = _ROOM['x'][1]    # 39.195: room face of the east wall
STUB_E = RS.V19_ROOMS['fridge_stub']['x'][1]    # 21.635: east face of the wall stub the tall wall starts at
CEIL = 8.0
TOP = 3.0                 # finished counter height (36in)
CT_T = 0.104              # perimeter marble (1-1/4in)
CT_UNDER = TOP - CT_T
SPL = 0.06                # backsplash slab / thin-brick thickness
FT_T = 0.0625             # 3/4in fronts
GAP = 0.011               # reveal between fronts (~1/8in)
RECESS = 0.022            # shaker centre-panel recess (kitchen_dining_cabs.Acc.shaker default)
TOE_H = 0.333             # toe kick height (4in)
TOE_D = 0.25              # toe kick recess (3in)
COUNTER_D = 2.0           # worktop front to the wall face, both runs: 2'-0"
LIP = 0.08                # worktop past the base fronts (1in)
CT_FRONT_S = WALL_S - COUNTER_D           # 29.058: front edge of the south worktop
FRONT_S = CT_FRONT_S + LIP                # 29.138: face of the south-run base fronts
CT_FRONT_E = WALL_E - COUNTER_D           # 37.195: front edge of the east worktop
FRONT_E = CT_FRONT_E + LIP                # 37.275: face of the east-run base fronts
TALL_FRONT = CT_FRONT_S                   # face of the tall wall's fronts: on the 2'-0" line
FRIDGE = (STUB_E, 24.711)                 # refrigerator bay, from the stub to the tall unit
TALL = (24.711, 27.211)                   # the tall unit: 2'-6"
RUN_X0 = TALL[1]                          # west end of the south counter
RANGE = (30.706, 33.695)                  # the 36in range (2'-11 7/8"), 3'-6" of counter on each side
RANGE_C = 32.200                          # centre line of the range wall: hood, pot filler, task light
RANGE_TOP_Z = (29.037, 30.975)            # its cooking surface, from 2'-0 1/4" to 1in off the wall
RANGE_FACE_Z = 28.820                     # face of its oven door and control panel (2'-2 7/8" off the wall)
RANGE_HANDLE_Z = 28.617                   # front of its oven handle (2'-5 5/16" off the wall)
RANGE_BURNER_X = (31.248, 33.150)         # burner centres, a pair on each side of the griddle
RANGE_BURNER_Z = (29.56, 30.41)
RANGE_GRIDDLE_X = (31.725, 32.677)        # centre griddle, 11 7/16in wide
RANGE_GRATE_Y = 0.135                     # top of the cast-iron grates above the cooking surface
HOOD_W = 3.077                            # the plaster hood's body, the size it has had since the third round
HOOD_X = (RANGE_C - HOOD_W / 2, RANGE_C + HOOD_W / 2)     # 30.662 .. 33.739
HOOD_FRONT = 29.465                       # face of the hood's body
HOOD_LIGHT_Z = 30.097                     # the task light under it
UPPER_Y0 = 4.75
UPPER_TOP = 7.53          # top of the upper / tall doors (crown above)
CROWN_Y = 7.55
CROWN_H = 0.44
UPPER_FRONT = 29.927      # face of the upper doors
UPPER_DOORS = 2           # glass doors between the tall unit and the hood (x 27.211 .. 30.662)
SHELF_FRONT = 30.207      # face of the walnut open-shelf bay
SHELF_Y = (4.86, 6.18)    # undersides of its two shelves (0.1 thick)
ISLAND_TOP = (25.695, 33.695, 21.058, 25.058)   # island worktop (x0, x1, z0, z1): 8'-0" x 4'-0"
ISLAND_END = 0.25         # worktop past the end panels (3in)
ISLAND_LIP_S = 0.09       # worktop past the drawer faces on the kitchen side (1in)
ISLAND_LIP_N = 1.0        # worktop past the panelled back on the dining side: the 1'-0" seating strip
ISLAND_STACKS = 4         # drawer stacks (22in each) / back panels
AISLE_E = CT_FRONT_E - ISLAND_TOP[1]      # 3'-6" between the island and the east counter
AISLE_S = CT_FRONT_S - ISLAND_TOP[3]      # 4'-0" between the island and the south counter
RUN_E0 = ISLAND_TOP[2]    # north face of the east run's end panel: in line with the island's north edge
RUN_OVER = 0.015          # the worktop's north end past that face
DW = (23.071, 25.032)     # dishwasher, along the east run (z)
SINK_Z = 26.225           # centre of the sink = centre of the kitchen window W08
SINK_APRON = 0.046        # the apron's face in front of the cabinet fronts
SINK = (FRONT_E - SINK_APRON, 38.867, SINK_Z - 1.0, SINK_Z + 1.0)   # fireclay apron sink (x0, x1, z0, z1): 2'-0" wide
SINK_BOT = 2.16           # bottom of the apron (10in apron)
FAUCET_X = 39.0           # bridge faucet's risers, between the sink's back edge and the window
Y_B0 = TOE_H + 0.012      # bottom of base fronts
Y_B1 = CT_UNDER - 0.012   # top of base fronts
Y_DR = Y_B1 - 0.5         # top drawer bottom (6in drawers)
POT_FILLER = (RANGE_C, 4.55)             # (x, y) on the wall inside the slab's scallop
# Seat centres (ruling A of Part 0 section 0.8): the two end stools on their drawn x (26.956, 32.634), the two middle
# ones evenly between them (1.893 ft apart), all four on one line z 20.991 (the drawn z of the two middle stools; the
# sheet's hand-drawn block had x 28.821 / 30.866 and z 21.004 / 20.991 / 20.991 / 21.058)
STOOLS = ((26.956, 20.991), (28.849, 20.991), (30.741, 20.991), (32.634, 20.991))
STOOL_R = 0.70            # seat radius (1'-4 7/8" across)
STOOL_SEAT_Y = 2.085      # seat top: 2'-1", for the 3'-0" top


# Appliances of the tall wall. West -> east: the wall stub | refrigerator bay | tall unit.
APPL_HANDLE = 'brass'     # handles of the refrigerator, the microwave and the range: 'brass' (the kitchen's
                          # hardware) or 'stainless'
TOPCAB_Y0 = 6.03          # bottom of the top doors, one line across the refrigerator bay and the tall unit
TALL_DRAWER_Y = (Y_B0, 1.54, 2.66, 3.78)   # the tall unit's three drawer fronts (the upper two where the wall oven was)
MW_Y = (3.92, 5.50)       # built-in microwave above them: 27in trim kit, 19in high
MW_W = 2.25               # its trim, centred in the tall unit (x 24.836 .. 27.086)
# Refrigerator: 36in-class counter-depth French-door with a bottom freezer drawer. It fills the bay between
# the wall stub and the tall unit.
RF_SIDE = 0.012           # reveal between the appliance and the bay's sides (1/8in)
RF_FOOT = 0.085           # underside of the case above the floor (rollers, behind the base grille)
RF_CASE_TOP = 5.76        # top of the case: 69-1/8in
RF_DOOR_TOP = 5.80        # top of the doors: 69-5/8in
RF_CAP_TOP = 5.885        # top of the hinge covers: 70-5/8in over all
RF_SPLIT = 2.385          # centre of the reveal between the freezer drawer and the doors
RF_REVEAL = 0.03          # that reveal (3/8in)
RF_MID = 0.02             # reveal between the two doors (1/4in)
RF_PROUD = 0.167          # door faces in front of the cabinet fronts (2in): z 28.891, 2'-2" off the wall
RF_DOOR_T = 0.193         # door / drawer-front thickness (2-5/16in, the sheet's door line)
RF_GASKET = 0.03          # gasket zone between the doors and the case
RF_BACK = 0.085           # air space between the case and the wall (1in)
RF_GRIP = (0.033, 0.248)  # handles: bar radius (a 13/16in tube), its axis in front of the door face: the bars'
                          # fronts stand 3-3/8in in front of the doors (z 28.61)

COLL = 'kd_kitchen'


class _Mats:
    def __init__(self, g):
        self.cream = KM.paint_cream()
        self.greige = KM.paint_greige()
        self.brass = KM.brass()
        self.marble = KM.marble_honed()
        self.quartzite = KM.quartzite()
        self.oak = KM.oak_island()
        self.brick = KM.brick()
        self.plaster = KM.plaster_hood()
        self.fireclay = KM.fireclay()
        self.iron = KM.cast_iron()
        self.enamel = KM.enamel_black()
        self.glass = KM.glass_cabinet()
        self.black_glass = principled('black_glass', srgb('#060607'), 0.04)
        self.rubber = principled('rubber', srgb('#0d0d0d'), 0.6)
        # appliances: brushed stainless is the house material 'stainless' (the range, the hood liner)
        self.steel = g._mat('stainless')
        self.handle = self.brass if APPL_HANDLE == 'brass' else self.steel
        self.appl_case = principled('appliance_case', srgb('#3a3c3f'), 0.55)        # painted steel case
        self.appl_dark = principled('appliance_dark', srgb('#161719'), 0.5)         # base grille, vent slots
        self.appl_grey = principled('appliance_grey', srgb('#85888c'), 0.38)        # hinge covers
        self.screen = principled('appliance_screen', srgb('#191b1e'), 0.28)         # microwave window mesh
        self.keys = principled('appliance_keys', srgb('#2e3034'), 0.45)             # touch-pad legends
        self.display = principled('appliance_display', srgb('#070d10'), 0.06)
        self.digits = principled('appliance_digits', srgb('#9fdcff'), 0.4, emission=srgb('#8fd6ff'), strength=3.0)


def build(ctx, g: Geo):
    M = _Mats(g)
    col = g.sub(COLL)
    hw = g.sub('kd hardware')
    lights = g.sub('kd_lights')
    notes = []
    _tall_wall(g, M, col, hw)
    _refrigerator(g, M, col, hw)
    _microwave(g, M, col)
    _base_runs(g, M, col, hw, lights)
    _worktop_and_splash(g, M, col)
    _uppers(g, M, col, hw, lights)
    _open_shelves(g, M, col)
    _hood(g, M, col, lights)
    _range(g, M, col, hw)
    _pot_filler(g, M, col)
    _sink(g, M, col)
    _bridge_faucet(g, M, col)
    isl = g.sub('kd island')
    _island(g, M, isl, hw)
    _stools(g, M)
    notes.append('kitchen: greige pantry wall from the wall stub (stainless French-door refrigerator in its bay, '
                 'tall unit with a built-in microwave over three drawers), cream shaker L runs 2ft deep, 36in range, '
                 'glass uppers, walnut open shelves, plaster hood, fireclay sink, oak island 8ft x 4ft with quartzite '
                 'top and four stools')
    notes.append(appliance_plan())
    notes.append(island_plan())
    return notes


def _soft_edge(g, ob, width, seg):
    """Eased stone edge: a fine bevel on a FLAT-shaded slab. (Smooth normals on the slab's large quads
    interpolate across whole triangles and showed as faceted triangles at the corners in the glossy
    stone; 4-5 flat facets on a 1/4in round are invisible.)"""
    m = ob.modifiers.new('Bevel', 'BEVEL')
    m.width = width * 0.3048
    m.segments = seg + 1
    m.limit_method = 'ANGLE'
    m.harden_normals = False
    ob.data.shade_flat()


# ======================================================================== shaker helpers
def _hw_door(g, M, F, u0, u1, v0, v1, hinge, hw, upper=False):
    """Knob on the door's free stile, 2.5in in from the edge, near the top (base) / bottom (upper)."""
    u = u1 - 0.12 if hinge == 'l' else u0 + 0.12
    v = v0 + 0.3 if upper else v1 - 0.28
    C.knob(g, M.brass, F, u, v, hw)


def _hw_drawer(g, M, F, u0, u1, v0, v1, hw, kind='cup', sw=0.19, rw=0.19):
    """Short drawers (6in): pull centred on the recessed centre panel, seated on the panel. Deeper
    drawers: cup pull centred on the top rail (as in the closet reference), seated on the rail face.
    (Hardware placed at the outer face over a recessed panel floated 1/4in off it.)"""
    w, h = u1 - u0, v1 - v0
    slab = w < 2 * sw + 0.12 or h < 2 * rw + 0.08          # Acc.shaker falls back to a slab
    if h < 0.75:
        v, depth = (v0 + v1) / 2, (0.0 if slab else -RECESS)
    else:
        v, depth = v1 - rw / 2 - 0.011, 0.0                  # cup spans v-0.035 .. v+0.057
    us = [(u0 + u1) / 2] if w < 2.2 else [u0 + w * 0.27, u1 - w * 0.27]
    for u in us:
        if kind == 'cup':
            C.cup_pull(g, M.brass, F, u, v, hw, w=depth)
        else:
            C.knob(g, M.brass, F, u, v, hw, w=depth)


def _base_unit(acc, g, M, F, u0, u1, kind, hw, hinge='l'):
    """One base cabinet's fronts between u0 and u1 (face frame F). kinds: 'doors2', 'door1',
    'drawers3', 'drawers2', 'panel'."""
    a, b = u0 + GAP / 2, u1 - GAP / 2
    if kind == 'panel':
        acc.shaker(F, a, b, Y_B0, Y_B1)
        return
    if kind in ('drawers3', 'drawers2'):
        if kind == 'drawers3':
            cuts = [Y_B0, Y_B0 + 1.0, Y_DR, Y_B1]
        else:
            cuts = [Y_B0, Y_DR, Y_B1]
        for i in range(len(cuts) - 1):
            v0 = cuts[i] + (GAP / 2 if i else 0.0)
            v1 = cuts[i + 1] - (GAP / 2 if i < len(cuts) - 2 else 0.0)
            small = v1 - v0 < 0.6
            sw, rw = (0.15, 0.11) if small else (0.19, 0.19)
            acc.shaker(F, a, b, v0, v1, sw=sw, rw=rw)
            _hw_drawer(g, M, F, a, b, v0, v1, hw, sw=sw, rw=rw)
        return
    # top drawer over door(s)
    acc.shaker(F, a, b, Y_DR + GAP / 2, Y_B1, sw=0.15, rw=0.11)
    _hw_drawer(g, M, F, a, b, Y_DR + GAP / 2, Y_B1, hw, sw=0.15, rw=0.11)
    if kind == 'doors2':
        m = (a + b) / 2
        acc.shaker(F, a, m - GAP / 2, Y_B0, Y_DR - GAP / 2)
        acc.shaker(F, m + GAP / 2, b, Y_B0, Y_DR - GAP / 2)
        _hw_door(g, M, F, a, m - GAP / 2, Y_B0, Y_DR - GAP / 2, 'l', hw)
        _hw_door(g, M, F, m + GAP / 2, b, Y_B0, Y_DR - GAP / 2, 'r', hw)
    else:
        acc.shaker(F, a, b, Y_B0, Y_DR - GAP / 2)
        _hw_door(g, M, F, a, b, Y_B0, Y_DR - GAP / 2, hinge, hw)


# ============================================================================= tall wall
def appliance_plan():
    """The tall wall's appliances and the range, feet on the architect's plan: what the build log and the
    notes report."""
    b0, b1 = FRIDGE
    depth = WALL_S - TALL_FRONT
    oc = (TALL[0] + TALL[1]) / 2
    r = lambda v: round(v, 3)                                            # noqa: E731
    return {'refrigerator': {'bay_x': [r(b0), r(b1)], 'body_x': [r(b0 + RF_SIDE), r(b1 - RF_SIDE)],
                             'width_in': r((b1 - b0 - 2 * RF_SIDE) * 12), 'height_in': r(RF_CAP_TOP * 12),
                             'case_depth_in': r((depth - RF_BACK - RF_GASKET - (RF_DOOR_T - RF_PROUD)) * 12),
                             'depth_with_doors_in': r((depth - RF_BACK + RF_PROUD) * 12),
                             'cabinet_fronts_z': r(TALL_FRONT), 'door_face_z': r(TALL_FRONT - RF_PROUD),
                             'handle_front_z': r(TALL_FRONT - RF_PROUD - RF_GRIP[1] - RF_GRIP[0]),
                             'doors_y': [RF_SPLIT + RF_REVEAL / 2, RF_DOOR_TOP],
                             'drawer_y': [r(Y_B0), RF_SPLIT - RF_REVEAL / 2]},
            'tall_unit': {'x': list(TALL), 'front_z': r(TALL_FRONT), 'drawers_y': [r(v) for v in TALL_DRAWER_Y]},
            'microwave': {'x': [r(oc - MW_W / 2), r(oc + MW_W / 2)], 'y': list(MW_Y),
                          'height_in': r((MW_Y[1] - MW_Y[0]) * 12)},
            'range': {'x': list(RANGE), 'width_in': r((RANGE[1] - RANGE[0]) * 12), 'cooking_surface_z': list(RANGE_TOP_Z),
                      'front_face_z': RANGE_FACE_Z, 'handle_front_z': RANGE_HANDLE_Z, 'hood_x': [r(v) for v in HOOD_X]},
            'top_doors_y': [TOPCAB_Y0, UPPER_TOP]}


def _tall_wall(g, M, col, hw):
    """The greige 'pantry wall' of the closet references, from the wall stub at the hall to the counter: the
    refrigerator's bay (a two-door cabinet over the appliance) and the tall unit (three drawers, the microwave's
    niche, a top door) under one frieze and crown. The frieze and the crown start on the stub's east face; the
    crown returns to the wall at the counter end. The tall unit's side toward the counter is its carcass.
    The appliances themselves: _refrigerator, _microwave."""
    F = C.Face('mz', TALL_FRONT)
    acc = C.Acc()
    # tall unit: three drawers, niche backing (the microwave is loose, in front of it; it shows as the flat face
    # frame round the appliance), top door
    o0, o1 = TALL
    cuts = TALL_DRAWER_Y
    drawers = []
    for i in range(len(cuts) - 1):
        v0 = cuts[i] + (GAP / 2 if i else 0.0)
        v1 = cuts[i + 1] - (GAP / 2 if i < len(cuts) - 2 else 0.0)
        acc.shaker(F, o0 + GAP / 2, o1 - GAP / 2, v0, v1)
        drawers.append((v0, v1))
    acc.shaker(F, o0 + GAP / 2, o1 - GAP / 2, TOPCAB_Y0, UPPER_TOP)
    acc.done(g, 'kd tall wall door panel run', M.greige, col)
    niche = C.Acc()
    niche.box(F, o0, o1, cuts[-1] + 0.01, TOPCAB_Y0 - 0.01, -FT_T, -0.02)
    niche.done(g, 'kd tall niche panel', M.greige, col, bevel=0.0)
    # cabinet over the refrigerator: two doors on the bay's centre line (the reveal between the doors stands
    # over the reveal between the refrigerator's doors)
    b0, b1 = FRIDGE
    um = (b0 + b1) / 2
    top = C.Acc()
    top.shaker(F, b0 + GAP / 2, um - GAP / 2, TOPCAB_Y0, UPPER_TOP)
    top.shaker(F, um + GAP / 2, b1 - GAP / 2, TOPCAB_Y0, UPPER_TOP)
    top.done(g, 'kd tall top door panel run', M.greige, col)
    # The refrigerator stands on the floor in an open bay (no toe kick, no carcass behind it: its side and top
    # reveals are real gaps); the carcass is the tall unit and the cabinet over the bay.
    g.box('kd tall plinth', o0, o1, 0.0, TOE_H, TALL_FRONT + 0.10, WALL_S - 0.02, M.greige, coll=col)
    g.box('kd tall carcass', o0, o1, TOE_H, CEIL - 0.006, TALL_FRONT + FT_T + 0.01, WALL_S, M.greige, coll=col)
    g.box('kd tall carcass over refrigerator', b0, b1, TOPCAB_Y0 - 0.008, CEIL - 0.006,
          TALL_FRONT + FT_T + 0.01, WALL_S, M.greige, coll=col)
    # frieze behind the crown; the crown from the stub to the counter end, with a mitred return there
    g.box('kd tall carcass frieze', b0, o1, UPPER_TOP, CEIL - 0.006, TALL_FRONT + 0.004, TALL_FRONT + FT_T + 0.012,
          M.greige, coll=col)
    C.sweep(g, 'kd tall crown cove', [(b0, TALL_FRONT), (o1, TALL_FRONT), (o1, WALL_S - 0.004)],
            C.crown_profile(0.24, CROWN_H), CROWN_Y, M.greige, col)
    # hardware: cups on the tall unit's drawers, a knob on each top door (the pair over the refrigerator on its
    # meeting stiles, the tall unit's on its east stile), all at one height
    for v0, v1 in drawers:
        _hw_drawer(g, M, F, o0, o1, v0, v1, hw)
    for u in (um - GAP / 2 - 0.12, um + GAP / 2 + 0.12):
        C.knob(g, M.brass, F, u, 6.3, hw)
    C.knob(g, M.brass, F, o1 - 0.12, 6.3, hw)


def _refrigerator(g, M, col, hw):
    """Stainless-steel French-door refrigerator with a bottom freezer drawer, 36in class, counter depth, about
    70in high, standing in the bay between the wall stub and the tall unit (x 21.647 .. 24.699: 36-5/8in wide,
    with 1/8in to each side). The case stands flush behind the cabinet fronts with 1in of air behind it; the
    doors' and the drawer's faces stand RF_PROUD in front of the fronts (z 28.891, 2'-2" off the wall); the base
    grille stands in the plane of the tall unit's toe kick. Every part is named '... panel' (fitted). Seen from
    the room (looking south) the viewer's left is +x."""
    b0, b1 = FRIDGE
    depth = WALL_S - TALL_FRONT
    F = C.Face('mz', TALL_FRONT)                 # w=0: the cabinet fronts
    Fd = C.Face('mz', TALL_FRONT - RF_PROUD)     # w=0: the door faces
    u0, u1, um = b0 + RF_SIDE, b1 - RF_SIDE, (b0 + b1) / 2
    w_door = RF_PROUD - RF_DOOR_T        # back of the doors
    w_case = w_door - RF_GASKET          # front of the case
    y_dr0, y_dr1 = Y_B0, RF_SPLIT - RF_REVEAL / 2
    y_d0, y_d1 = RF_SPLIT + RF_REVEAL / 2, RF_DOOR_TOP
    N = 'kd refrigerator'
    case = C.Acc()
    case.box(F, u0, u1, RF_FOOT, RF_CASE_TOP, -(depth - RF_BACK), w_case)
    case.done(g, f'{N} case panel', M.appl_case, col, bevel=0.006)
    gasket = C.Acc()                     # dark behind every reveal between the doors and the drawer
    gasket.box(F, u0 + 0.035, u1 - 0.035, y_dr0 + 0.035, y_d1 - 0.035, w_case - 0.004, w_door + 0.004)
    gasket.done(g, f'{N} gasket panel', M.rubber, col, bevel=0.0)
    doors = C.Acc()
    doors.box(F, u0, um - RF_MID / 2, y_d0, y_d1, w_door, RF_PROUD)
    doors.box(F, um + RF_MID / 2, u1, y_d0, y_d1, w_door, RF_PROUD)
    doors.box(F, u0, u1, y_dr0, y_dr1, w_door, RF_PROUD)
    doors.done(g, f'{N} door panel', M.steel, col, bevel=0.014, seg=3)
    # base grille: a louvred kick plate in the plane of the tall unit's toe kick
    gr = C.Acc()
    gr.box(F, u0 + 0.012, u1 - 0.012, 0.015, TOE_H, -0.135, -0.118)
    n = 6
    for i in range(n):
        v = 0.052 + i * (TOE_H - 0.09) / (n - 1)
        gr.box(F, u0 + 0.05, u1 - 0.05, v - 0.013, v + 0.013, -0.12, -0.10)
    gr.done(g, f'{N} base grille panel', M.appl_dark, col, bevel=0.003)
    # hinge covers on the case's top corners, reaching forward over the doors' hinge pins
    caps = C.Acc()
    prof = [(-0.42, RF_CASE_TOP), (-0.42, RF_CAP_TOP), (RF_PROUD - 0.10, RF_CAP_TOP),
            (RF_PROUD - 0.10, RF_DOOR_TOP + 0.008), (w_door, RF_DOOR_TOP + 0.008), (w_door, RF_CASE_TOP)]
    caps.poly_u(F, prof, u0 + 0.012, u0 + 0.40)
    caps.poly_u(F, prof, u1 - 0.40, u1 - 0.012)
    caps.done(g, f'{N} top cap panel', M.appl_grey, col, bevel=0.008)
    # maker's badge, top corner of the left-hand door as one stands before it (no lettering)
    badge = C.Acc()
    badge.box(Fd, u1 - 0.36, u1 - 0.16, y_d1 - 0.30, y_d1 - 0.252, 0.0, 0.005)
    badge.done(g, f'{N} badge panel', g._mat('chrome'), col, bevel=0.0015)
    # handles: a vertical bar on each door's meeting edge, a horizontal bar across the top of the drawer
    names = (f'{N} grip panel', f'{N} grip mount panel', f'{N} grip foot panel')
    r, so = RF_GRIP
    for u in (um - RF_MID / 2 - 0.115, um + RF_MID / 2 + 0.115):
        C.tube_handle(g, M.handle, Fd, u, y_d0 + 0.20, u, y_d0 + 2.60, hw, names, r=r, standoff=so)
    C.tube_handle(g, M.handle, Fd, u0 + 0.27, y_dr1 - 0.17, u1 - 0.27, y_dr1 - 0.17, hw, names, r=r, standoff=so)


# seven-segment digits of the microwave's clock: segments a (top), b, c (right), d (bottom), e, f (left), g
_SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged'}


def _microwave(g, M, col):
    """Built-in microwave in the tall unit, centred in it: a 27in stainless trim kit (vent slots in its top and
    bottom rails) around a black-glass door hinged on the left with a vertical handle on its right edge, and a
    black-glass control strip with a small clock display and a touch pad on the right, the refrigerator's
    side. 19in high. Loose appliance (every part is named '... oven ...': 'microwave' alone contains
    bl/warp.py's fitted word 'wave'). Seen from the room (looking south) the viewer's right is -x."""
    oc = (TALL[0] + TALL[1]) / 2
    y0, y1 = MW_Y
    ox0, ox1 = oc - MW_W / 2, oc + MW_W / 2
    N = 'kd microwave oven'
    zt = TALL_FRONT - 0.035               # face of the trim kit, 3/8in in front of the cabinet fronts
    zd = zt - 0.05                        # face of the door and the control strip
    LAYER = 0.003                         # printed / applied layers stand 1mm proud
    g.box(f'{N} trim', ox0, ox1, y0, y1, zt, TALL_FRONT + 0.012, 'stainless', 0.01, coll=col)
    ix0, ix1, iy0, iy1 = ox0 + 0.10, ox1 - 0.10, y0 + 0.16, y1 - 0.16
    slots = C.Acc()
    for yy in (y0 + 0.058, y0 + 0.100, y1 - 0.100, y1 - 0.058):
        slots.wbox(ix0 + 0.12, ix1 - 0.12, yy - 0.008, yy + 0.008, zt - LAYER, zt + 0.004)
    slots.done(g, f'{N} vent slots', M.appl_dark, col, bevel=0.0)
    cs = 0.50                             # control strip width
    dx0 = ix0 + cs + 0.012                # the door's right (west) edge
    g.box(f'{N} door', dx0, ix1, iy0, iy1, zd, zt + 0.004, M.black_glass, 0.006, coll=col)
    g.box(f'{N} door window', dx0 + 0.22, ix1 - 0.11, iy0 + 0.13, iy1 - 0.13, zd - LAYER, zd + 0.003, M.screen, coll=col)
    g.box(f'{N} control strip', ix0, ix0 + cs, iy0, iy1, zd, zt + 0.004, M.black_glass, 0.006, coll=col)
    # clock display at the top of the strip, digits 12:00 read from the room (viewer's right = -x)
    cx = ix0 + cs / 2
    g.box(f'{N} display', cx - 0.19, cx + 0.19, iy1 - 0.215, iy1 - 0.085, zd - LAYER, zd + 0.003, M.display, coll=col)
    dig = C.Acc()
    dw, dh, t = 0.034, 0.064, 0.0075
    yc = iy1 - 0.150
    za, zb = zd - 1.5 * LAYER, zd - 0.5 * LAYER

    def seg(s0, s1, v0, v1):              # s: to the viewer's right from the display's centre
        dig.wbox(cx - s1, cx - s0, v0, v1, za, zb)
    for ch, s in zip('1200', (-0.118, -0.066, 0.032, 0.084)):
        a, b = s, s + dw
        segs = {'a': (a, b, yc + dh / 2 - t, yc + dh / 2), 'g': (a, b, yc - t / 2, yc + t / 2),
                'd': (a, b, yc - dh / 2, yc - dh / 2 + t),
                'f': (a, a + t, yc, yc + dh / 2), 'e': (a, a + t, yc - dh / 2, yc),
                'b': (b - t, b, yc, yc + dh / 2), 'c': (b - t, b, yc - dh / 2, yc)}
        for k in _SEG[ch]:
            seg(*segs[k])
    for v in (yc + 0.014, yc - 0.014 - t):
        seg(-0.004, 0.004, v, v + t)      # colon
    dig.done(g, f'{N} display digits', M.digits, col, bevel=0.0)
    # touch pad: two rows of function keys, a number pad, start / stop
    keys = C.Acc()
    kz0, kz1 = zd - LAYER, zd + 0.003
    for row, v in enumerate((0.30, 0.40, 0.535, 0.635, 0.735, 0.835)):
        for i in (-1, 0, 1):
            keys.wbox(cx + i * 0.135 - 0.052, cx + i * 0.135 + 0.052, iy1 - v - 0.062, iy1 - v, kz0, kz1)
    for i in (-1, 1):
        keys.wbox(cx + i * 0.10 - 0.085, cx + i * 0.10 + 0.085, iy1 - 1.085, iy1 - 0.985, kz0, kz1)
    keys.done(g, f'{N} control keys', M.keys, col, bevel=0.0)
    # handle on the door's right edge: a round bar on two posts, upright
    hx = dx0 + 0.105
    bar = g.cyl_axis(f'{N} handle', (hx, iy0 + 0.10, TALL_FRONT - 0.17), (hx, iy1 - 0.10, TALL_FRONT - 0.17), 0.028,
                     M.handle, 20, col)
    g.bevel_mod(bar, 0.008, 3)
    for yy in (iy0 + 0.24, iy1 - 0.24):
        g.cyl_axis(f'{N} handle post', (hx, yy, zd), (hx, yy, TALL_FRONT - 0.17), 0.017, M.handle, 16, col)


# ============================================================================= base runs
def _base_runs(g, M, col, hw, lights):
    """Cream shaker base cabinets. South run: 3'-6" on each side of the range (a two-door base and a drawer bank,
    the drawers next to the range). East run from its end panel on the island's north edge line: a drawer bank,
    the dishwasher (its own piece), the sink base, a drawer bank. The runs meet in the corner: each ends just
    short of the other's worktop front."""
    Fs = C.Face('mz', FRONT_S)
    Fe = C.Face('mx', FRONT_E)
    acc = C.Acc()
    S_END, E_END = CT_FRONT_E - 0.005, CT_FRONT_S - 0.01
    r0, r1 = RANGE
    for (x0, x1), kind in (((RUN_X0, RUN_X0 + 2.0), 'doors2'), ((RUN_X0 + 2.0, r0), 'drawers3'),
                           ((r1, S_END - 2.0), 'drawers3'), ((S_END - 2.0, S_END), 'doors2')):
        _base_unit(acc, g, M, Fs, x0, x1, kind, hw)
    # blind corner fillers
    acc.box(Fs, S_END, FRONT_E + FT_T, Y_B0, Y_B1, -FT_T, 0.0)
    acc.box(Fe, E_END, FRONT_S + FT_T, Y_B0, Y_B1, -FT_T, 0.0)
    # east run (u = z): drawers | dishwasher | sink base | drawers
    _base_unit(acc, g, M, Fe, RUN_E0 + FT_T, DW[0], 'drawers3', hw)
    s0, s1 = DW[1], 2 * SINK_Z - DW[1]                                                # sink base, centred on the sink
    za, zb = SINK[2], SINK[3]
    acc.box(Fe, s0 + GAP / 2, za - 0.006, SINK_BOT, Y_B1, -FT_T, 0.0)                  # stiles beside the apron
    acc.box(Fe, zb + 0.006, s1 - GAP / 2, SINK_BOT, Y_B1, -FT_T, 0.0)
    acc.shaker(Fe, s0 + GAP / 2, SINK_Z - GAP / 2, Y_B0, SINK_BOT - GAP)
    acc.shaker(Fe, SINK_Z + GAP / 2, s1 - GAP / 2, Y_B0, SINK_BOT - GAP)
    _hw_door(g, M, Fe, s0, SINK_Z - GAP / 2, Y_B0, SINK_BOT - GAP, 'l', hw)
    _hw_door(g, M, Fe, SINK_Z + GAP / 2, s1, Y_B0, SINK_BOT - GAP, 'r', hw)
    _base_unit(acc, g, M, Fe, s1, E_END, 'drawers3', hw)
    acc.done(g, 'kd base door panel run', M.cream, col)
    # dishwasher: a panel front in the plane of the cabinet fronts, its brass pull centred on it
    dw = C.Acc()
    dw.shaker(Fe, DW[0] + GAP / 2, DW[1] - GAP / 2, Y_B0, Y_B1)
    dw.done(g, 'kd dishwasher front panel', M.cream, col)
    dc = (DW[0] + DW[1]) / 2
    C.bar_pull(g, M.brass, Fe, dc - 0.515, Y_B1 - 0.095, dc + 0.515, Y_B1 - 0.095, hw, name='kd dishwasher pull', standoff=0.1)
    # exposed end panel of the east run (faces north, toward the dining area)
    ep = C.Acc()
    ep.shaker(C.Face('mz', RUN_E0), FRONT_E, WALL_E, 0.0, CT_UNDER, sw=0.22)
    ep.done(g, 'kd east end panel', M.cream, col)
    # carcasses (hidden): the south run's on each side of the range, the east run's split around the apron sink
    # so nothing shows inside the bowl
    cz = FRONT_S + FT_T + 0.012
    g.box('kd south carcass w', RUN_X0, r0, TOE_H, CT_UNDER, cz, WALL_S, M.cream, coll=col)
    g.box('kd south carcass e', r1, WALL_E, TOE_H, CT_UNDER, cz, WALL_S, M.cream, coll=col)
    ex0, ez0 = FRONT_E + FT_T + 0.012, RUN_E0 + FT_T
    g.box('kd east carcass n', ex0, WALL_E, TOE_H, CT_UNDER, ez0, SINK[2] - 0.01, M.cream, coll=col)
    g.box('kd east carcass s', ex0, WALL_E, TOE_H, CT_UNDER, SINK[3] + 0.01, cz, M.cream, coll=col)
    g.box('kd east carcass sink deck', ex0, WALL_E, TOE_H, SINK_BOT - 0.03, SINK[2] - 0.01, SINK[3] + 0.01, M.cream, coll=col)
    g.box('kd east carcass sink back', SINK[1] + 0.01, WALL_E, SINK_BOT - 0.03, CT_UNDER, SINK[2] - 0.01, SINK[3] + 0.01,
          M.cream, coll=col)
    # painted toe kicks (recessed)
    g.box('kd south plinth w', RUN_X0, r0, 0.0, TOE_H, FRONT_S + TOE_D, WALL_S, M.cream, coll=col)
    g.box('kd south plinth e', r1, WALL_E, 0.0, TOE_H, FRONT_S + TOE_D, WALL_S, M.cream, coll=col)
    g.box('kd east plinth', FRONT_E + TOE_D, WALL_E, 0.0, TOE_H, RUN_E0 + FT_T, FRONT_S + TOE_D, M.cream, coll=col)


# ====================================================================== worktop + splash
def _worktop_and_splash(g, M, col):
    """Honed marble worktops 2'-0" deep: one west of the range, one from the range round the corner and along the
    east run to 0.015 past its end panel, cut out for the apron sink; at the kitchen window, whose sill is at
    the worktop's height, it runs on into the reveal to the unit's frame and is the window's stool. Marble slab
    on the south wall from the tall unit to the hood's east side, scalloped under the pot filler; whitewashed
    brick tile from there to the east wall and on the east wall from the run's north end to the corner, cut to
    the kitchen window's arched opening."""
    from . import kitchen_dining_window as KW
    sx0, sx1, sz0, sz1 = SINK
    c = 0.005
    r0, r1 = RANGE
    back_s, back_e, zn = WALL_S - SPL, WALL_E - SPL, RUN_E0 - RUN_OVER
    west = g.poly_prism('kd worktop w', [(RUN_X0, CT_FRONT_S), (r0, CT_FRONT_S), (r0, back_s), (RUN_X0, back_s)],
                        CT_UNDER, TOP, M.marble, coll=col)
    _soft_edge(g, west, 0.014, 3)
    pts = [(r1, CT_FRONT_S), (CT_FRONT_E, CT_FRONT_S), (CT_FRONT_E, sz1 + c), (sx1 + c, sz1 + c),
           (sx1 + c, sz0 - c), (CT_FRONT_E, sz0 - c), (CT_FRONT_E, zn), (back_e, zn),
           (back_e, KW.Z0), (KW.FRAME_X, KW.Z0), (KW.FRAME_X, KW.Z1), (back_e, KW.Z1),      # into the window's reveal
           (back_e, back_s), (r1, back_s)]
    top = g.poly_prism('kd worktop', pts, CT_UNDER, TOP, M.marble, coll=col)
    _soft_edge(g, top, 0.014, 3)
    # marble slab behind the counter under the uppers and the range, scalloped under the pot filler
    px, _ = POT_FILLER
    r = 0.5
    arc = [(px + r * math.cos(-math.pi * k / 20), UPPER_Y0 + r * math.sin(-math.pi * k / 20)) for k in range(21)]
    poly = [(RUN_X0, TOP), (HOOD_X[1], TOP), (HOOD_X[1], UPPER_Y0)] + arc + [(RUN_X0, UPPER_Y0)]
    acc = C.Acc()
    acc.poly_z(poly, back_s, WALL_S)
    acc.done(g, 'kd splash marble', M.marble, col, bevel=0.006, seg=2)
    # whitewashed thin brick: the open-shelf bay and the sink wall (counter to ceiling), round the window's hole
    yt = CEIL - 0.004
    acc = C.Acc()
    acc.wbox(HOOD_X[1], back_e, TOP, yt, back_s, WALL_S)
    acc.wbox(back_e, WALL_E, TOP, yt, zn, KW.Z0)
    acc.wbox(back_e, WALL_E, TOP, yt, KW.Z1, WALL_S)
    head = KW.arch(24)                                    # the opening's arched head, north spring to south spring
    for (za, ya), (zb, yb) in zip(head, head[1:]):
        acc.poly_x([(za, ya), (zb, yb), (zb, yt), (za, yt)], back_e, WALL_E)
    acc.done(g, 'kd brick tile splash', M.brick, col, bevel=0.0)


# ================================================================================ uppers
def _uppers(g, M, col, hw, lights):
    """Glass-front upper cabinets between the tall unit and the hood (UPPER_DOORS doors) with painted
    interiors, shelves and dishes, crown moulding to the ceiling, warm under-cabinet light."""
    ux0, ux1 = RUN_X0, HOOD_X[0]
    zf = UPPER_FRONT + FT_T + 0.006            # carcass front
    t = 0.06
    acc = C.Acc()
    acc.wbox(ux0, ux1, UPPER_Y0, UPPER_Y0 + t, zf, WALL_S)                     # bottom
    acc.wbox(ux0, ux1, UPPER_TOP - t, CEIL - 0.006, zf, WALL_S)                # top + frieze block
    acc.wbox(ux0, ux1, UPPER_Y0 + t, UPPER_TOP - t, WALL_S - t, WALL_S)        # back
    n = UPPER_DOORS
    w = (ux1 - ux0) / n
    xs = [ux0 + i * w for i in range(n + 1)]
    for i, x in enumerate(xs):                                                  # sides + partitions
        a = x if i == 0 else (x - t if i == n else x - t / 2)
        acc.wbox(a, a + t, UPPER_Y0 + t, UPPER_TOP - t, zf, WALL_S - t)
    for ys in (5.66, 6.58):                                                     # shelves
        for i in range(n):
            a = xs[i] + (t if i == 0 else t / 2)
            b = xs[i + 1] - (t if i == n - 1 else t / 2)
            acc.wbox(a, b, ys, ys + 0.055, zf + 0.04, WALL_S - t)
    acc.done(g, 'kd upper carcass', M.cream, col, bevel=0.002)
    # glazed shaker doors, hinged on the outer sides
    F = C.Face('mz', UPPER_FRONT)
    doors = C.Acc()
    panes = C.Acc()
    for i in range(n):
        a, b = xs[i] + GAP / 2, xs[i + 1] - GAP / 2
        doors.shaker(F, a, b, UPPER_Y0, UPPER_TOP, sw=0.2, glass=True)
        panes.box(F, a + 0.17, b - 0.17, UPPER_Y0 + 0.17, UPPER_TOP - 0.17, -0.036, -0.028)
        _hw_door(g, M, F, a, b, UPPER_Y0, UPPER_TOP, 'l' if 2 * i < n else 'r', hw, upper=True)
    doors.done(g, 'kd upper door panel run', M.cream, col)
    panes.done(g, 'kd upper door pane', M.glass, col, bevel=0.0)
    # frieze in the door plane above the doors, crown to the ceiling (dies into the tall-wall return
    # and the hood)
    g.box('kd upper carcass frieze', ux0, ux1, UPPER_TOP + 0.004, CEIL - 0.006, UPPER_FRONT + 0.004, zf, M.cream, coll=col)
    C.sweep(g, 'kd upper crown cove', [(ux0, UPPER_FRONT), (ux1, UPPER_FRONT)], C.crown_profile(0.2, CROWN_H), CROWN_Y,
            M.cream, col)
    # warm under-cabinet light (fixture hidden under the bottom), on the middle of the run
    g.area_light('kd under-upper light', (ux0 + ux1) / 2, UPPER_Y0 - 0.02, UPPER_FRONT + 0.344, ux1 - ux0 - 0.3, 0.06, 5.0,
                 2900, lights)


def upper_bays():
    """(x0, x1) of each glass upper's inside, west to east; cabinet floor and shelf tops (y): for the dishes."""
    t = 0.06
    w = (HOOD_X[0] - RUN_X0) / UPPER_DOORS
    xs = [RUN_X0 + i * w for i in range(UPPER_DOORS + 1)]
    return [(xs[i] + (t if i == 0 else t / 2), xs[i + 1] - (t if i == UPPER_DOORS - 1 else t / 2))
            for i in range(UPPER_DOORS)], (UPPER_Y0 + t, 5.66 + 0.055, 6.58 + 0.055)


# ========================================================================= open shelves
def _open_shelves(g, M, col):
    """Walnut open-shelf bay between the hood and the east wall (closet reference): side panels
    with a curved corbel foot, two shelves and a top, walnut cornice, brass gallery rails."""
    x0, x1 = HOOD_X[1] + 0.02, WALL_E - SPL
    zf, zb = SHELF_FRONT, WALL_S - SPL
    st = 0.08
    foot = 4.30
    prof = [(zb, foot), (zb, CROWN_Y), (zf, CROWN_Y), (zf, foot + 0.55)]
    for k in range(1, 12):                        # concave corbel curve from the front down to the back
        a = math.pi / 2 * k / 12
        prof.append((zf + (zb - zf) * 0.62 * (1 - math.cos(a)), foot + 0.55 - 0.55 * math.sin(a)))
    prof.append((zf + (zb - zf) * 0.62, foot))
    sides = C.Acc()
    sides.poly_x(prof, x0, x0 + st)
    sides.poly_x(prof, x1 - st, x1)
    sides.done(g, 'kd shelf side panel', 'walnut_door', col, bevel=0.006)
    shelves = C.Acc()
    for ys in SHELF_Y:
        shelves.wbox(x0 + st, x1 - st, ys, ys + 0.1, zf + 0.02, zb)
    shelves.wbox(x0 + st, x1 - st, CROWN_Y - 0.1, CROWN_Y, zf, zb)
    shelves.wbox(x0, x1, CROWN_Y, CEIL - 0.006, zf + 0.004, zb)              # frieze behind the cornice
    shelves.done(g, 'kd shelf walnut', 'walnut_slab', col, bevel=0.006)
    C.sweep(g, 'kd shelf crown cove', [(x0, zf), (x1, zf)], C.crown_profile(0.16, CROWN_H), CROWN_Y, 'walnut_slab', col)
    # brass gallery rails 2.5in above each shelf, with uprights
    for k, ys in enumerate(v + 0.1 for v in SHELF_Y):
        yr = ys + 0.21
        g.cyl_axis(f'kd shelf rail {k}', (x0 + st, yr, zf + 0.08), (x1 - st, yr, zf + 0.08), 0.014, M.brass, 16, col)
        for xx in (x0 + st + 0.12, (x0 + x1) / 2, x1 - st - 0.12):
            g.cyl_axis(f'kd shelf rail upright {k}', (xx, ys, zf + 0.08), (xx, yr, zf + 0.08), 0.011, M.brass, 12, col)


# ================================================================================== hood
def _hood(g, M, col, lights):
    """Cream plaster hood to the ceiling with a projecting moulded band and a dentil course, centred on the
    range."""
    hx0, hx1 = HOOD_X
    zf = HOOD_FRONT
    yb, yt = 5.52, 5.86
    g.box('kd hood soffit body', hx0, hx1, yt, CEIL - 0.004, zf, WALL_S, M.plaster, 0.008, 2, coll=col)
    g.box('kd hood soffit band', hx0, hx1, yb, yt, zf, WALL_S, M.plaster, 0.004, 2, coll=col)
    prof = [(0.0, 0.0), (0.05, 0.0), (0.06, 0.012), (0.06, 0.05), (0.03, 0.065), (0.03, 0.17)]
    prof += C.cyma(0.03, 0.12, 0.17, 0.31, 10)[1:]
    prof += [(0.13, 0.31), (0.13, 0.34), (0.0, 0.34)]
    path = [(hx0, UPPER_FRONT - 0.006), (hx0, zf), (hx1, zf), (hx1, UPPER_FRONT - 0.006)]
    C.sweep(g, 'kd hood soffit moulding', path, prof, yb, M.plaster, col)
    # dentils: 0.055 wide, 0.07 tall, every 0.1 ft along the front and the returns
    acc = C.Acc()
    dy0, dy1 = yb + 0.085, yb + 0.16
    Ff = C.Face('mz', zf)
    n = int((hx1 - hx0 + 0.06) / 0.1)
    off = (hx1 - hx0 + 0.06 - (n - 1) * 0.1) / 2
    for i in range(n):
        u = hx0 - 0.03 + off + i * 0.1
        acc.box(Ff, u - 0.0275, u + 0.0275, dy0, dy1, 0.02, 0.075)
    for side, Fx in ((-1, C.Face('mx', hx0)), (1, C.Face('px', hx1))):
        z = zf + 0.07
        while z < UPPER_FRONT - 0.05:
            acc.box(Fx, z - 0.0275, z + 0.0275, dy0, dy1, 0.02, 0.075)
            z += 0.1
    acc.done(g, 'kd hood soffit dentils', M.plaster, col, bevel=0.003)
    g.box('kd hood soffit liner', hx0 + 0.14, hx1 - 0.14, yb - 0.012, yb, zf + 0.14, WALL_S - 0.14, 'stainless', 0.004, coll=col)
    g.area_light('kd hood task light', (hx0 + hx1) / 2, yb - 0.03, HOOD_LIGHT_Z, 2.4, 0.8, 6.0, 2900, lights)


# ================================================================================= range
def _range(g, M, col, hw):
    """36in range standing on the floor in the south run: stainless body, oven door with a black-glass window
    and a brass bar handle, a control panel with six knobs whose top rolls back to the cooking surface; a black
    enamel cooking surface at counter height with two cast-iron grates over four brass-capped burners and a
    steel griddle between them; a slim stainless trim at the back, against the marble slab. From the wall: the
    cooking surface from 1in to 2'-0 1/4", the front face at 2'-2 7/8", the handle's front at 2'-5 5/16"."""
    x0, x1 = RANGE
    zt0, zt1 = RANGE_TOP_Z
    zf = RANGE_FACE_Z
    N = 'kd range'
    F = C.Face('mz', zf)                 # w=0: the face of the oven door and the control panel
    door_t = 0.14
    y_door = (0.42, 2.44)
    y_ctl = (2.50, TOP)
    deck_y = TOP - 0.045
    # body: from the toe space to under the cooking surface, behind the door and the control panel
    body = C.Acc()
    body.wbox(x0, x1, 0.30, deck_y, zf + door_t + 0.012, zt1)
    body.wbox(x0 + 0.03, x1 - 0.03, 0.30, y_door[0] - 0.012, zf + 0.02, zf + door_t + 0.012)   # rail under the door
    body.done(g, f'{N} body panel', M.steel, col, bevel=0.006)
    kick = C.Acc()                       # recessed dark toe space; two leg feet stand in front of it
    kick.wbox(x0 + 0.04, x1 - 0.04, 0.0, 0.30, zf + 0.30, zt1 - 0.05)
    kick.done(g, f'{N} toe panel', M.appl_dark, col, bevel=0.0)
    for k, (fx, fz) in enumerate(((x0 + 0.12, zf + 0.16), (x1 - 0.12, zf + 0.16))):
        g.cyl(f'{N} leg {k}', fx, 0.0, 0.30, fz, 0.055, M.steel, 24, col)
    # oven door with its window
    door = C.Acc()
    door.box(F, x0 + 0.012, x1 - 0.012, y_door[0], y_door[1], -door_t, 0.0)
    door.done(g, f'{N} door panel', M.steel, col, bevel=0.012, seg=3)
    win = C.Acc()
    win.box(F, x0 + 0.52, x1 - 0.52, y_door[0] + 0.52, y_door[1] - 0.50, -0.004, 0.003)
    win.done(g, f'{N} door window panel', M.black_glass, col, bevel=0.002)
    # control panel: front face in the door's plane, its top rolling back to the cooking surface's front edge
    d = zt0 - zf
    ctl = C.Acc()
    ctl.poly_u(F, [(0.0, y_ctl[0]), (0.0, y_ctl[1] - 0.10), (-0.012, y_ctl[1] - 0.045), (-0.04, y_ctl[1] - 0.012),
                   (-0.08, y_ctl[1]), (-d, y_ctl[1]), (-d, y_ctl[0])], x0, x1)
    ctl.done(g, f'{N} control panel', M.steel, col, bevel=0.004)
    # handle: brass bar across the door, its front at RANGE_HANDLE_Z (fitted names, as the refrigerator's grips:
    # it stays on its fitted door)
    r = 0.035
    hy = y_door[1] - 0.20
    C.tube_handle(g, M.handle, F, x0 + 0.20, hy, x1 - 0.20, hy, hw,
                  (f'{N} grip panel', f'{N} grip mount panel', f'{N} grip foot panel'),
                  r=r, standoff=zf - RANGE_HANDLE_Z - r, inset=0.22)
    # six knobs on the control panel (four burners, the griddle, the oven), cast iron on brass collars
    n = 6
    ky = (y_ctl[0] + y_ctl[1] - 0.10) / 2
    for i in range(n):
        kx = x0 + 0.36 + i * (x1 - x0 - 0.72) / (n - 1)
        g.cyl_axis(f'{N} knob', (kx, ky, zf), (kx, ky, zf - 0.095), 0.062, M.iron, 28, col)
        g.cyl_axis(f'{N} knob collar', (kx, ky, zf), (kx, ky, zf - 0.016), 0.082, M.brass, 28, col)
    # cooking surface at counter height, and the trim behind it
    deck = C.Acc()
    deck.wbox(x0, x1, deck_y, TOP, zt0, zt1)
    deck.done(g, f'{N} top deck', M.enamel, col, bevel=0.006)
    rear = C.Acc()
    rear.wbox(x0, x1, 2.30, TOP + 0.03, zt1, WALL_S - SPL - 0.002)
    rear.done(g, f'{N} rear trim panel', M.steel, col, bevel=0.003)
    # burners: brass caps on the four drawn centres
    for i, (bx, bz, br) in enumerate(((RANGE_BURNER_X[0], RANGE_BURNER_Z[0], 0.15), (RANGE_BURNER_X[0], RANGE_BURNER_Z[1], 0.12),
                                      (RANGE_BURNER_X[1], RANGE_BURNER_Z[0], 0.12), (RANGE_BURNER_X[1], RANGE_BURNER_Z[1], 0.15))):
        g.lathe(f'{N} burner {i}', [(0.0, 0.0), (br + 0.03, 0.0), (br + 0.03, 0.02), (br, 0.035), (br * 0.75, 0.06),
                                    (br * 0.72, 0.075), (0.0, 0.08)], bx, bz, M.brass, 40, col, y_base=TOP)
    # grates: a cast-iron grid over each pair of burners, fingers RANGE_GRATE_Y high
    gx0, gx1 = RANGE_GRIDDLE_X
    gy0, gy1 = TOP, TOP + RANGE_GRATE_Y
    za, zb = zt0 + 0.07, zt1 - 0.05
    acc = C.Acc()
    for a, b in ((x0 + 0.04, gx0 - 0.02), (gx1 + 0.02, x1 - 0.04)):
        for (u0, u1, w0, w1) in ((a, b, za, za + 0.05), (a, b, zb - 0.05, zb), (a, a + 0.05, za, zb), (b - 0.05, b, za, zb)):
            acc.wbox(u0, u1, gy1 - 0.035, gy1, w0, w1)
        xm, zm = (a + b) / 2, (za + zb) / 2
        acc.wbox(xm - 0.02, xm + 0.02, gy1 - 0.035, gy1, za, zb)
        acc.wbox(a, b, gy1 - 0.035, gy1, zm - 0.02, zm + 0.02)
        for bz in RANGE_BURNER_Z:                      # a finger across each burner
            acc.wbox(a, b, gy1 - 0.035, gy1, bz - 0.018, bz + 0.018)
        for (px, pz) in ((a + 0.025, za + 0.025), (b - 0.025, za + 0.025), (a + 0.025, zb - 0.025), (b - 0.025, zb - 0.025),
                         (a + 0.025, zm), (b - 0.025, zm)):
            acc.wbox(px - 0.02, px + 0.02, gy0, gy1 - 0.035, pz - 0.02, pz + 0.02)
    acc.done(g, f'{N} grate', M.iron, col, bevel=0.008)
    # griddle: a steel plate with a raised rim on three sides and a grease trough along the front
    gr = C.Acc()
    gr.wbox(gx0, gx1, TOP, TOP + 0.06, za, zb)
    gr.wbox(gx0, gx0 + 0.03, TOP + 0.06, TOP + 0.115, za + 0.12, zb)
    gr.wbox(gx1 - 0.03, gx1, TOP + 0.06, TOP + 0.115, za + 0.12, zb)
    gr.wbox(gx0, gx1, TOP + 0.06, TOP + 0.115, zb - 0.03, zb)
    gr.done(g, f'{N} griddle', M.steel, col, bevel=0.006)
    tr = C.Acc()
    tr.wbox(gx0 + 0.05, gx1 - 0.05, TOP + 0.058, TOP + 0.062, za + 0.02, za + 0.10)
    tr.done(g, f'{N} griddle trough', M.appl_dark, col, bevel=0.0)


def _pot_filler(g, M, col):
    """Wall-mounted articulated brass pot filler, folded against the wall inside the scallop."""
    x, y = POT_FILLER
    zw = WALL_S
    b = M.brass
    g.cyl_axis('kd pot filler flange', (x, y, zw), (x, y, zw - 0.04), 0.1, b, 32, col)
    g.cyl_axis('kd pot filler stem', (x, y, zw - 0.04), (x, y, zw - 0.26), 0.035, b, 20, col)
    g.cyl('kd pot filler elbow', x, y - 0.05, y + 0.07, zw - 0.28, 0.05, b, 24, col)
    zc = zw - 0.28
    # first arm runs east along the wall, knuckle, second arm folds back west, spout drops
    g.cyl_axis('kd pot filler arm a', (x, y + 0.03, zc), (x + 0.62, y + 0.03, zc), 0.032, b, 20, col)
    g.cyl('kd pot filler knuckle', x + 0.62, y - 0.04, y + 0.1, zc, 0.048, b, 24, col)
    g.cyl_axis('kd pot filler arm b', (x + 0.62, y - 0.01, zc - 0.075), (x - 0.18, y - 0.01, zc - 0.075), 0.03, b, 20, col)
    g.cyl('kd pot filler knuckle b', x + 0.62, y - 0.05, y + 0.04, zc - 0.075, 0.042, b, 24, col)
    g.cyl_axis('kd pot filler link', (x + 0.62, y - 0.01, zc), (x + 0.62, y - 0.01, zc - 0.075), 0.028, b, 16, col)
    g.cyl_axis('kd pot filler spout', (x - 0.18, y - 0.01, zc - 0.075), (x - 0.18, y - 0.16, zc - 0.075), 0.026, b, 16, col)
    g.cyl('kd pot filler aerator', x - 0.18, y - 0.19, y - 0.155, zc - 0.075, 0.032, b, 20, col)
    for (xx, zz) in ((x + 0.12, zc), (x + 0.45, zc - 0.075)):
        g.cyl_axis('kd pot filler lever', (xx, y + 0.06, zz), (xx, y + 0.16, zz - 0.06), 0.014, b, 12, col)


# ================================================================================== sink
def _sink(g, M, col):
    """White fireclay apron-front sink, 2'-0" wide on the kitchen window's centre line, its back edge 3 15/16in
    off the wall, its apron 0.046 in front of the cabinet fronts; 10in apron, 1in walls, 9in bowl, brass
    strainer."""
    x0, x1, z0, z1 = SINK
    yt, yb = TOP - 0.004, SINK_BOT
    wall = 0.08
    floor_y = yb + 0.085
    bm = bmesh.new()

    def ring(xa, xb, za, zb, r, y):
        return [bm.verts.new(P(x, y, z)) for x, z in _rrect(xa, xb, za, zb, r, 6)]
    ob = ring(x0, x1, z0, z1, 0.02, yb)
    ot = ring(x0, x1, z0, z1, 0.02, yt)
    it = ring(x0 + wall, x1 - wall, z0 + wall, z1 - wall, 0.11, yt)
    ib = ring(x0 + wall, x1 - wall, z0 + wall, z1 - wall, 0.11, floor_y)
    n = len(ob)
    for A, B in ((ob, ot), (ot, it), (it, ib)):
        for k in range(n):
            k2 = (k + 1) % n
            bm.faces.new((A[k], A[k2], B[k2], B[k]))
    bm.faces.new(ib)
    bm.faces.new(list(reversed(ob)))
    s = g.from_bmesh('kd fireclay sink tub', bm, M.fireclay, col, smooth=True, sharp_deg=50)
    g.bevel_mod(s, 0.008, 2)
    dx, dz = (x0 + x1) / 2 + 0.1, (z0 + z1) / 2
    g.lathe('kd sink drain', [(0.0, 0.0), (0.14, 0.0), (0.15, 0.006), (0.0, 0.006)], dx, dz, M.brass, 32, col, y_base=floor_y)
    g.lathe('kd sink drain basket', [(0.0, 0.0), (0.085, 0.0)], dx, dz, M.rubber, 24, col, y_base=floor_y + 0.0065)


def _rrect(x0, x1, z0, z1, r, n=8):
    pts = []
    corners = ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for cx, cz, a0 in corners:
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def _bridge_faucet(g, M, col):
    """Brass bridge faucet on the worktop between the sink and the window, on the sink's centre line: two risers
    with cross handles, a bridge and a tall gooseneck spout reaching over the bowl."""
    b = M.brass
    x = FAUCET_X
    zc = SINK_Z
    for s in (-1, 1):
        z = zc + s * 0.33
        g.lathe('kd bridge faucet base', [(0.0, 0.0), (0.075, 0.0), (0.075, 0.025), (0.05, 0.06), (0.0, 0.06)], x, z, b, 32, col,
                y_base=TOP)
        g.cyl('kd bridge faucet riser', x, TOP + 0.05, TOP + 0.36, z, 0.032, b, 24, col)
        g.cyl('kd bridge faucet bonnet', x, TOP + 0.36, TOP + 0.46, z, 0.045, b, 24, col)
        g.cyl('kd bridge faucet stem', x, TOP + 0.46, TOP + 0.52, z, 0.018, b, 16, col)
        hy = TOP + 0.53
        for ang in (0.0, math.pi / 2):
            dx, dz = 0.11 * math.cos(ang + 0.6), 0.11 * math.sin(ang + 0.6)
            g.cyl_axis('kd bridge faucet handle', (x - dx, hy, z - dz), (x + dx, hy, z + dz), 0.014, b, 12, col)
        g.cyl_axis('kd bridge faucet bridge arm', (x, TOP + 0.28, z), (x, TOP + 0.28, zc), 0.028, b, 20, col)
    g.cyl('kd bridge faucet hub', x, TOP + 0.24, TOP + 0.32, zc, 0.045, b, 24, col)
    # gooseneck spout: up 0.55 from the hub, then a 180 deg arc reaching toward the bowl
    R = 0.28
    pts = [(x, TOP + 0.3, zc), (x, TOP + 0.95, zc)]
    for k in range(1, 19):
        a = math.pi * k / 18
        pts.append((x - R + R * math.cos(a), TOP + 0.95 + R * math.sin(a), zc))
    pts.append((x - 2 * R, TOP + 0.80, zc))
    g.tube('kd bridge faucet spout', pts, 0.03, b, col)
    g.cyl('kd bridge faucet aerator', x - 2 * R, TOP + 0.76, TOP + 0.81, zc, 0.034, b, 20, col)


# ================================================================================ island
def island_plan():
    """The island, its aisles and the counter lines, feet on the architect's plan: what the build log and the
    notes report."""
    x0, x1, z0, z1 = ISLAND_TOP
    r = lambda v: round(v, 3)                                            # noqa: E731
    return {'east_run_north_end_z': {'worktop': r(RUN_E0 - RUN_OVER), 'end_panel': r(RUN_E0)},
            'island': {'top_x': [r(x0), r(x1)], 'top_z': [r(z0), r(z1)],
                       'body_x': [r(x0 + ISLAND_END), r(x1 - ISLAND_END)],
                       'body_z': [r(z0 + ISLAND_LIP_N), r(z1 - ISLAND_LIP_S)],
                       'aisle_east': r(AISLE_E), 'aisle_south': r(AISLE_S),
                       'stacks': ISLAND_STACKS, 'stools': [list(s) for s in STOOLS]},
            'counter_front': {'east_x': r(CT_FRONT_E), 'south_z': r(CT_FRONT_S), 'tall_fronts_z': r(TALL_FRONT)}}


def _island(g, M, col, hw):
    """White-oak drawer island under a 2in honed quartzite top with an eased edge, 8'-0" x 4'-0" at the sheet's
    place. Four 22in drawer stacks to the kitchen, a panelled back toward the dining area under the 1'-0"
    seating overhang (its face on z 22.058), furniture end panels with a centre stile 3in inside the top's
    ends. The stools: _stools."""
    x0, x1, z0, z1 = ISLAND_TOP
    t = 0.167
    top = g.box('kd island top', x0, x1, TOP - t, TOP, z0, z1, M.quartzite, coll=col)
    _soft_edge(g, top, 0.022, 3)
    bx0, bx1 = x0 + ISLAND_END, x1 - ISLAND_END       # outer faces of the end panels
    zf = z1 - ISLAND_LIP_S                            # drawer faces
    zb = z0 + ISLAND_LIP_N                            # back panel faces
    bz0, bz1 = zb + FT_T, zf - FT_T                   # carcass back / front
    yt = TOP - t - 0.002
    # end panels: one frame over the whole depth with a centre stile (two upright panels: the body is 35in deep)
    ends = C.Acc()
    zm = (zb + zf) / 2
    for F in (C.Face('mx', bx0), C.Face('px', bx1)):
        ends.shaker(F, zb, zf, 0.0, yt, sw=0.22, rw=0.24)
        ends.box(F, zm - 0.11, zm + 0.11, 0.24, yt - 0.24, -RECESS, 0.0)
    ends.done(g, 'kd island end panel', M.oak, col)
    g.box('kd island carcass', bx0 + FT_T, bx1 - FT_T, TOE_H, yt, bz0, bz1, M.oak, coll=col)
    g.box('kd island plinth', bx0 + FT_T, bx1 - FT_T, 0.0, TOE_H, bz0 + 0.15, bz1 - 0.15, M.oak, coll=col)
    Ff = C.Face('pz', zf)
    Fb = C.Face('mz', zb)
    fronts = C.Acc()
    a0, a1 = bx0 + FT_T, bx1 - FT_T
    n = ISLAND_STACKS
    w = (a1 - a0) / n
    cuts = [Y_B0, Y_B0 + 0.98, yt - 0.012 - 0.52, yt - 0.012]
    for i in range(n):
        a, b = a0 + i * w + GAP / 2, a0 + (i + 1) * w - GAP / 2
        for j in range(3):
            v0 = cuts[j] + (GAP / 2 if j else 0.0)
            v1 = cuts[j + 1] - (GAP / 2 if j < 2 else 0.0)
            small = v1 - v0 < 0.6
            fronts.shaker(Ff, a, b, v0, v1, sw=0.16 if small else 0.2, rw=0.12 if small else 0.2)
            # knob on the recessed centre panel (seated on it, not floating at the frame plane)
            C.knob(g, M.brass, Ff, (a + b) / 2, (v0 + v1) / 2 if small else v1 - 0.26, hw,
                   name='kd island hardware panel', w=-RECESS)
        fronts.shaker(Fb, a, b, Y_B0, yt - 0.012, sw=0.2, rw=0.22)
    fronts.done(g, 'kd island drawer panel run', M.oak, col)


def _stools(g, M):
    """Four saddle-tan leather swivel counter stools on black pedestal bases with a foot ring, in one even row
    on the island's dining side (STOOLS): seat 1'-4 7/8" across, its top at 2'-1", a low back toward the
    dining area. Half of each seat stands under the island top's overhang. Loose pieces: each stool is one
    cluster in the warp."""
    col = g.sub('kd stools')
    seat_y = STOOL_SEAT_Y - 0.005
    R = STOOL_R
    # build one stool at the origin, then place a copy on each centre
    parts = []
    parts.append(g.lathe('kd stool base', [(0.0, 0.0), (R - 0.04, 0.0), (R - 0.02, 0.012), (R - 0.035, 0.035), (0.50, 0.058),
                                           (0.12, 0.085), (0.0, 0.09)], 0, 0, 'black_metal', 64, col, sharp_deg=70))
    parts.append(g.cyl('kd stool column', 0, 0.08, 1.86, 0, 0.085, 'black_metal', 32, col))
    parts.append(g.torus('kd stool footring', 0, 0.80, 0, 0.53, 0.032, 'black_metal', 64, 12, col))
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        parts.append(g.cyl_axis('kd stool spoke', (0.08 * math.cos(a), 0.80, 0.08 * math.sin(a)),
                                (0.51 * math.cos(a), 0.80, 0.51 * math.sin(a)), 0.022, 'black_metal', 12, col))
    parts.append(g.lathe('kd stool plate', [(0.0, 0.0), (0.32, 0.0), (0.32, 0.04), (0.25, 0.07), (0.0, 0.07)], 0, 0,
                         'black_metal', 48, col, y_base=1.84))
    # seat cushion: soft rounded disc
    prof = [(0.0, 0.0), (R - 0.12, 0.0), (R - 0.04, 0.015), (R, 0.06), (R, 0.11), (R - 0.03, 0.155), (R - 0.10, 0.175),
            (0.3, 0.18), (0.0, 0.18)]
    parts.append(g.lathe('kd stool seat', prof, 0, 0, 'leather_tan', 64, col, y_base=STOOL_SEAT_Y - 0.18))

    # low bucket back wrapping the rear (north side) of the seat
    def ytop(a):
        return seat_y + 0.10 + 0.40 * max(math.cos(a), 0.0) ** 0.8
    back = g.arc_wall('kd stool back', R - 0.13, R - 0.01, -2.05, 2.05, seat_y - 0.07, ytop, 'leather_tan', 48, col)
    g.bevel_mod(back, 0.035, 3)
    g.subsurf(back, 1)
    parts.append(back)
    for i, (x, z) in enumerate(STOOLS):
        last = i == len(STOOLS) - 1
        for p in parts:
            q = p if last else p.copy()
            if not last:
                g._link(q, col)
            q.name = f'{p.name} {i}'
            q.location = (x * 0.3048 + p.location.x, -z * 0.3048 + p.location.y, p.location.z)
