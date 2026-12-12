"""The roof of the architect's set of 09 DEC 2026 (sizes/lastEdition.pdf), built in plan feet after the warp.

Items V19-OUTSIDE-01 to -08 and -12 to -14 (the nineteenth round's numbers; the twentieth round's set moved the
wing's rake and made the foyer roof's street end a gable). rebuild(ctx) takes the concept's roof off (its planes,
caps, flashings, fascia, the old entry gable, the bay's canopy and cornice) and builds what the sheets draw:

  A2.0 (site / roof plan), A3.0 (elevations)
    every plane 5 in 12; the roof surface on the eave line 8'-1 1/2", 1'-0" outside the walls' faces; a plumb
    fascia 6 1/2 in deep (7'-7" .. 8'-1 1/2") and a level soffit at 7'-7" on the west, rear and east eaves;
    hip over the main block, ridge 14'-7" on z 14.275; the west plane runs on as the wing's west plane and the
    east plane as the garage's east plane, both to a street gable: the garage's rake 1'-0" in front of its
    stucco, the wing's 2'-0" in front of its gable's stucco, which is 6 in in front of Bedroom 3's bay (the
    bay stands under that overhang; its underside is the roof's own sloping underside, no level soffit);
    the wing's ridge on x 7.655 (11'-9 7/8"), the garage's on x 30.432 (12'-4 9/16"); between the main hip and
    the garage ridge the two short planes of the existing roof (ridge 13'-8 3/4" on x 27.195);
    the foyer's raised roof: ridge 12'-4 1/8" on the foyer's centre line, eaves 1'-6" outside the raised walls
    at 10'-4 5/8", and a gable over the front door: the ridge runs on, level, to a rake 2'-0" in front of the
    entry wall. Eaves and rake are the slab's plain edge, a plumb cut 6 1/2 in deep; no boxed eave and no level
    soffit: the roof's own sloping underside shows, up to the raised walls and the gable wall. Its two planes
    run straight from eave to ridge, which is 4.96 in 12 (the drawn heights are held; A2.0 tags them 5/12);
    under that gable the entry wall rises, plain, to the roof's underside. The set draws no finish on it: the
    entry's wood cladding runs on up it over the recess's width, with stucco on the narrow strip each side;
    the two gables' entry sides: the roof ends 6 in outside the recess walls in a plumb cut, no level soffit;
    shingles on every plane, plain charcoal sheet metal in the valleys; the chimney on the east wall to
    11'-0"; the garage gable's four courses of painted boards with four joints;
    the wing's street end: Bedroom 3's bay, three stucco walls from the west wall's outer face round to the
    recess's west face, ending at 8'-0" in a flat stucco top; behind and above it the wing's plain gable, on
    the line of the bay's mouth (stucco face z 52.570, 1'-6" behind the bay's front). The bay's stucco ends
    flush with both side walls (a plain arris at each street corner, as at the garage's east corner and at the
    two rear corners, which bl/garage.py builds).
  One line of A3.0 is not built: its west elevation draws the main roof's south-west hip running on from the
  wing's ridge down to the west eave (at z about 29.8) with a joint in the fascia there. A2.0, which governs the
  roof, has no such hip: the main roof's west plane and its fascia run on unbroken as the wing's.

How a plane is built: a thin roofing layer (`Roof plane ..`, the shingles: its top is the plane, so its box is
the plane's box) on a deck (`Roof deck ..`) 6 1/2 in thick measured plumb, whose underside lands on the walls'
outer top corner and is the closed white underside of the rakes, of the two 6 in eaves and of the foyer roof's
eaves. Fascias, rake boards, soffits, caps and flashings are objects of their own. Where two pieces meet, one
runs a little into the other instead of ending in the other's face, so that no two faces a ray can reach share
a plane.

The numbers below are plain Python (the data tools read them without Blender): P, EAVE_Y, the eave lines, the
plan points where planes meet, PL (the planes) and PLANES (each plane's outline).

Names: `Roof plane <key> ..`, `Roof deck <key> ..`, `Roof ridge cap ..`, `Roof hip cap ..`, `Roof valley
flashing ..`, `Eave fascia ..`, `Eave soffit ..`, `Eave return ..`, `Rake board ..`, `Foyer roof fascia ..`,
`Foyer raised wall stucco ..`, `Foyer front corner stucco ..`, `Entry wall stucco ..` (the gable wall over the
front door), `Chimney ..`, `Bay ..`, `Garage gable ..`. Everything lives in `exterior_shell`. A
name with "stucco" is a wall to bl/skylights.py and bl/revisions.roof_y (the garage gable's painted boards are
named `Garage gable stucco board course ..` for that reason); every other piece here is roof.
"""
import math
import re

try:
    import bmesh
    import bpy
    from .common import FT, ft2bl
except ImportError:                 # plain Python: the numbers below are read without Blender
    bmesh = bpy = None

from . import revision_spec as S

# ------------------------------------------------------------------------------------------------ the sheets
P = 5.0 / 12.0                      # every plane but the foyer roof's two (A2.0 "(E) 5/12", "(N) 5/12")
EAVE_Y = 8.125                      # 8'-1 1/2": the roof surface on the eave line (A3.0 measures 8.122)
FASCIA = 6.5 / 12.0                 # plumb depth of fascia and rake board = of the deck (A3.0: 7'-7" .. 8'-1 1/2")
OVH = 1.0                           # eaves and rakes, from the walls' faces (A2.0 string 1'-0")
OVH_WING = 2.0                      # twentieth round: the wing's street rake, from its gable's stucco face (A2.0's
#                                     roof edge, A3.0 west and east: 6 in in front of the bay's street face)
OVH_RECESS = 0.5                    # the two gables' entry sides (A3.0 south: plumb cut 6 in outside the wall)
# the walls' faces the roof is set out from (bl/revision_spec.py V19_ROOM_TABLE, spec_outside 1.3)
XW_OUT, ZN_OUT, XE_OUT = -0.225, -0.225, 39.645
Z_WING_FACE = S.V19_WALLS['wing_street']['box'][5] + S.V19_STUCCO      # 52.570: the wing gable's stucco face
Z_GAR_FACE = 52.785 + S.V19_STUCCO                                     # 52.850: the garage's street stucco face
X_REC_W = S.V19_WALLS['wing_recess']['box'][1]                         # 15.535: the recess's west face
X_REC_E = S.V19_WALLS['foyer_garage']['box'][0]                        # 21.218: the recess's east face
Z_ENTRY_OUT = S.V19_WALLS['entry']['box'][5]                           # 46.672: the entry wall's outer face
XB_W = S.V19_WALLS['foyer_west_raised']['box'][:2]                     # 15.085, 15.445: the raised west wall
XB_E = S.V19_WALLS['foyer_east_raised']['box'][:2]                     # 21.218, 21.578: the raised east wall
Z_RAISED_N = S.V19_WALLS['foyer_west_raised']['box'][4]                # 28.362: where the 10 ft ceiling begins
WALL_TOP = S.V19_FOYER_WALL_TOP                                        # 10.12: the foyer team's walls end here
# eave and rake lines
XW_E, ZN_E, XE_E = XW_OUT - OVH, ZN_OUT - OVH, XE_OUT + OVH            # -1.225, -1.225, 40.645
ZW_R, ZG_R = Z_WING_FACE + OVH_WING, Z_GAR_FACE + OVH                  # 54.570, 53.850: the two street rakes
XWR_E, XGR_E = X_REC_W + OVH_RECESS, X_REC_E - OVH_RECESS              # 16.035, 20.718: the two 6 in eaves
# main hip
MAIN_Y = 14.0 + 7.0 / 12.0          # 14'-7" TOP OF ROOF (the string)
_HALF = (MAIN_Y - EAVE_Y) / P       # 15.500: eave line to ridge
ZR = ZN_E + _HALF                   # 14.275: the main ridge
ZS_E = ZN_E + 2 * _HALF             # 29.775: the south plane's eave line (no roof exposes it)
M1, M2 = (XW_E + _HALF, ZR), (XE_E - _HALF, ZR)                        # the ridge's ends, x 14.275 and 25.145
# wing gable
WING_X = S.V19_WING_CENTRE_X        # 7.655: ridge on the wing's centre line
WING_Y = EAVE_Y + (WING_X - XW_E) * P                                  # 11.825
XWE_E = 2 * WING_X - XW_E           # 16.535: where the wing's east plane would reach the eave height
A_W = (WING_X, ZR + (M1[0] - WING_X))                                  # (7.655, 20.895): the ridge's north end
# garage gable
GAR_X = (X_REC_E + XE_OUT) / 2      # 30.4315: ridge on the middle of the garage front
GAR_Y = EAVE_Y + (XE_E - GAR_X) * P                                    # 12.381
XGW_E = 2 * GAR_X - XE_E            # 20.218: where the garage's west plane would reach the eave height
# the two short planes between the main hip and the garage ridge (A2.0, A3.0 east and west)
SHORT_Y = 13.0 + 8.75 / 12.0        # 13'-8 3/4": the short level ridge
XR2 = XE_E - (SHORT_Y - EAVE_Y) / P                                    # 27.195: that ridge
XWB_E = 2 * XR2 - XE_E              # 13.745: the short west-facing plane's eave line (never exposed)
B1 = (XR2, ZR + (XR2 - M2[0]))      # (27.195, 16.325): the ridge's north end, on the main south-east hip
B2 = (XR2, 19.168)                  # its south end: the ridge is 2'-10 1/8" long
ZSB_E = B2[1] + (SHORT_Y - EAVE_Y) / P                                 # 32.618: the short south-facing plane's eave line
B3 = (GAR_X, B2[1] + (GAR_X - XR2))                                    # (30.432, 22.405): north end of the garage ridge
# foyer roof
ENTRY_C = S.V19_FOYER_CENTRE_X      # 18.3315: ridge on the foyer's centre line
ENTRY_Y = 12.345                    # 12'-4 1/8": the ridge, level (A3.0 south and west)
ENTRY_EAVE_Y = 10.384               # 10'-4 5/8": the roof surface on the foyer roof's eave lines
ENTRY_OVH = 1.5                     # its eaves, from the raised walls' outer faces
ENTRY_RAKE = 2.0                    # twentieth round: its street rake, from the entry wall's outer face (A2.0's roof
#                                     edge; A3.0 west: the ridge runs level to it)
ENTRY_X = (XB_W[0] - ENTRY_OVH, XB_E[1] + ENTRY_OVH)                   # 13.585, 23.078
ENTRY_FRONT = Z_ENTRY_OUT + ENTRY_RAKE                                 # 48.672: the rake's face over the front door
PF = (ENTRY_Y - ENTRY_EAVE_Y) / (ENTRY_C - ENTRY_X[0])                 # 0.41315 = 4.96 in 12
TP = (ENTRY_C, ZS_E - (ENTRY_Y - EAVE_Y) / P)                          # (18.331, 19.647): the ridge's north end
V_W = (ENTRY_X[0], ZS_E - (ENTRY_EAVE_Y - EAVE_Y) / P)                 # (13.585, 24.353): west valley meets the eave
_XT = (ENTRY_EAVE_Y + ENTRY_X[1] * PF - EAVE_Y + XWB_E * P) / (PF + P)  # 21.114: foyer east plane meets plane WB
_YT = EAVE_Y + (_XT - XWB_E) * P                                       # 11.195
T1 = (_XT, ZS_E - (_YT - EAVE_Y) / P)                                  # (21.114, 22.406): planes S, WB, EnE meet
T2 = (_XT, ZSB_E - (_YT - EAVE_Y) / P)                                 # (21.114, 25.249): planes WB, SB, EnE meet
T3 = (ENTRY_X[1], ZSB_E - (ENTRY_EAVE_Y - EAVE_Y) / P)                 # (23.078, 27.196): east eave leaves plane SB
# the lower roofs end against the foyer's raised walls: on the walls' outer faces, inside the stucco that
# stands on those faces (SKIN_T thick), so that no end face of a roof lies in the wall's face
SKIN_T = 0.008                      # stucco on the outside of the foyer's raised walls, proud of the wall boxes
XCW, XCE = XB_W[0] - SKIN_T / 2, XB_E[1] + SKIN_T / 2                  # 15.081, 21.582
Q_W = (XCW, TP[1] + (TP[0] - XCW) * (V_W[1] - TP[1]) / (TP[0] - V_W[0]))    # the foyer's west valley over that face (z 22.866)
R_W = (XCW, A_W[1] + (XCW - WING_X))                                   # (15.085, 28.325): valley S / WE reaches the west wall
C_E = (XCE, B3[1] + (GAR_X - XCE))                                     # (21.578, 31.258): valley SB / GW reaches the east wall
Q_E = (XCE, T2[1] + (XCE - T2[0]) * (T3[1] - T2[1]) / (T3[0] - T2[0]))      # valley EnE / SB over the east face (z 25.709)
# chimney (V19-OUTSIDE-12)
CH_X = (38.862, XE_OUT, 41.562)     # the breast's room face, the wall's outer face, the chimney's outer face
CH_Z = S.V19_WALLS['chimney']['box'][4:6]                              # 11.642, 16.642
CH_TOP = S.V19_WALLS['chimney']['box'][3]                              # 11.000
CH_FOOT = -1.667                    # below the lowest ground line (-1.167)
CH_RIM, CH_CAP_DOWN = 5.0 / 12.0, 1.0 / 12.0                           # the top's rim; the cap lies this far below it
# bay (V19-OUTSIDE-13, -14): the outer corners of its three wall boxes (west cant, front, east cant), from the
# west wall's outer face round to the recess's west face: (-0.225, 52.378), (4.581, 54.005), (10.729, 54.005),
# (15.535, 52.378); and the outside corners of the stucco on them: (-0.225, 52.447), (4.570, 54.070),
# (10.740, 54.070), (15.535, 52.447)
BAY_WALL = (S.V19_WALLS['bay_cant_west']['outside'][0], S.V19_WALLS['bay_cant_west']['outside'][1],
            S.V19_WALLS['bay_cant_east']['outside'][1], S.V19_WALLS['bay_cant_east']['outside'][0])


def _cant_skin(a, b, t=S.V19_STUCCO):
    """The two outside corners of the stucco on a canted wall of the bay whose box's outer face runs from `a` (on
    a side wall's outer face, which carries no stucco skin) to `b` (the front wall box's outer corner): the skin's
    corner on that side wall's face, and its corner with the skin of the front."""
    m = (b[1] - a[1]) / (b[0] - a[0])                       # the cant's run toward the street per ft of x
    dz = t * math.hypot(1.0, m)                             # the skin's face stands this far south of the box's
    return (a[0], a[1] + dz), (a[0] + (b[1] + t - a[1] - dz) / m, b[1] + t)


BAY_OUT = _cant_skin(BAY_WALL[0], BAY_WALL[1]) + _cant_skin(BAY_WALL[3], BAY_WALL[2])[::-1]
BAY_TOP_Y = 8.0
# garage gable (V19-OUTSIDE-08): the four joints' centre heights, each 3/8 in high and 1/4 in deep
GABLE_JOINTS = (8.027, 8.974, 9.921, 10.867)
JOINT_H, JOINT_D = 0.375 / 12.0, 0.25 / 12.0

# planes of the roof's top surface: y = c + ax x + az z
PL = {
    'N': (EAVE_Y - ZN_E * P, 0.0, P),                   # main, rear
    'W': (EAVE_Y - XW_E * P, P, 0.0),                   # main and wing, west
    'E': (EAVE_Y + XE_E * P, -P, 0.0),                  # main and garage, east
    'S': (EAVE_Y + ZS_E * P, 0.0, -P),                  # main, south
    'WB': (EAVE_Y - XWB_E * P, P, 0.0),                 # short west-facing plane
    'SB': (EAVE_Y + ZSB_E * P, 0.0, -P),                # short south-facing plane
    'GW': (EAVE_Y - XGW_E * P, P, 0.0),                 # garage, west
    'WE': (EAVE_Y + XWE_E * P, -P, 0.0),                # wing, east
    'EnW': (ENTRY_EAVE_Y - ENTRY_X[0] * PF, PF, 0.0),   # foyer roof, west
    'EnE': (ENTRY_EAVE_Y + ENTRY_X[1] * PF, -PF, 0.0),  # foyer roof, east
}
# each plane's outline in plan (x, z). The east plane is cut round the chimney's shaft.
PLANES = {
    'N main rear': ('N', [(XW_E, ZN_E), (XE_E, ZN_E), M2, M1]),
    'W main and wing west': ('W', [(XW_E, ZN_E), M1, A_W, (WING_X, ZW_R), (XW_E, ZW_R)]),
    'E main and garage east': ('E', [(XE_E, ZN_E), (XE_E, CH_Z[0]), (CH_X[0], CH_Z[0]), (CH_X[0], CH_Z[1]),
                                     (XE_E, CH_Z[1]), (XE_E, ZG_R), (GAR_X, ZG_R), B3, B2, B1, M2]),
    'S main south': ('S', [M1, M2, B1, T1, TP, Q_W, R_W, A_W]),
    'WB short west': ('WB', [B1, B2, T2, T1]),
    'SB short south': ('SB', [B2, B3, C_E, Q_E, T2]),
    'GW garage west': ('GW', [B3, (GAR_X, ZG_R), (XGR_E, ZG_R), (XGR_E, Z_ENTRY_OUT), (XCE, Z_ENTRY_OUT), C_E]),
    'WE wing east': ('WE', [A_W, R_W, (XCW, Z_ENTRY_OUT), (XWR_E, Z_ENTRY_OUT), (XWR_E, ZW_R), (WING_X, ZW_R)]),
    'EnW foyer west': ('EnW', [TP, V_W, (ENTRY_X[0], ENTRY_FRONT), (ENTRY_C, ENTRY_FRONT)]),
    'EnE foyer east': ('EnE', [TP, (ENTRY_C, ENTRY_FRONT), (ENTRY_X[1], ENTRY_FRONT), T3, T2, T1]),
}
# the edges of each plane that end in a fascia or a rake board, as half planes (axis, limit, sign): the deck
# stops inside the board there
EXPOSED = {
    'N main rear': [('z', ZN_E, 1)],
    'W main and wing west': [('x', XW_E, 1), ('z', ZN_E, 1), ('z', ZW_R, -1)],
    'E main and garage east': [('x', XE_E, -1), ('z', ZN_E, 1), ('z', ZG_R, -1)],
    'GW garage west': [('x', XGR_E, 1), ('z', ZG_R, -1)],
    'WE wing east': [('x', XWR_E, -1), ('z', ZW_R, -1)],
    'EnW foyer west': [('x', ENTRY_X[0], 1), ('z', ENTRY_FRONT, -1)],
    'EnE foyer east': [('x', ENTRY_X[1], -1), ('z', ENTRY_FRONT, -1)],
}

# ------------------------------------------------------------------------------------------------ the make
ROOFING_T = 0.006                   # the roofing layer under the plane (the shingles)
DECK_IN = 0.003                     # the deck's top, inside the roofing layer
BOARD_T = 0.0625                    # fascia and rake boards, 3/4 in
BOARD_TOP = ROOFING_T + 0.0005      # a board's top below the plane on the eave line: just under the roofing
SOFFIT_T = 0.04                     # soffit boards
SINK = 0.03                         # how far a piece that ends against a roof runs in under its surface
WALL_IN = 0.004                     # how far the top of a wall face that is seen runs into the deck it ends under
COLL = 'exterior_shell'

# the points the specification names (spec_outside.md, V19-OUTSIDE-02 to -06), checked when the module loads
for _name, _got, _want, *_tol in (
        ('main ridge west end', M1, (14.275, 14.275)), ('main ridge east end', M2, (25.145, 14.275)),
        ('wing ridge north end', A_W, (7.655, 20.895)), ('short ridge north end', B1, (27.195, 16.325)),
        ('garage ridge north end', B3, (30.432, 22.405)), ('foyer ridge north end', TP, (18.331, 19.647)),
        ('foyer west valley at the eave', V_W, (13.585, 24.353)), ('S / WB / EnE', T1, (21.114, 22.406)),
        ('WB / SB / EnE', T2, (21.114, 25.249)), ('foyer east eave leaves SB', T3, (23.078, 27.196)),
        ('foyer ridge street end', (ENTRY_C, ENTRY_FRONT), (18.331, 48.672)), ('heights', (WING_Y, GAR_Y), (11.825, 12.381)),
        ('valley S / WE at the west wall', R_W, (15.085, 28.325), 0.006), ('valley SB / GW at the east wall', C_E, (21.578, 31.258), 0.006)):
    assert all(abs(a - b) < (_tol[0] if _tol else 0.0025) for a, b in zip(_got, _want)), \
        f'roof: {_name} is {_got}, the specification has {_want}'


def top(pl, x, z):
    """Height of the plane `pl` (a key of PL, or (c, ax, az)) over (x, z)."""
    c, ax, az = PL[pl] if isinstance(pl, str) else pl
    return c + ax * x + az * z


def under(pl, x, z):
    """The deck's underside under the plane."""
    return top(pl, x, z) - FASCIA


def wing_under(x):
    return min(top('W', x, 0.0), top('WE', x, 0.0)) - FASCIA


def garage_under(x):
    return min(top('GW', x, 0.0), top('E', x, 0.0)) - FASCIA


def foyer_under(x):
    """Underside of the foyer roof's deck over the line x (what the raised walls and the gable wall run up to)."""
    return min(top('EnW', x, 0.0), top('EnE', x, 0.0)) - FASCIA


def clip(poly, axis, limit, sign):
    """The part of a plan polygon [(x, z), ...] where sign * (coordinate - limit) >= 0."""
    k = 0 if axis == 'x' else 1
    out = []
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        da, db = sign * (a[k] - limit), sign * (b[k] - limit)
        if da >= 0:
            out.append(a)
        if (da > 0 > db) or (da < 0 < db):
            t = da / (da - db)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


def deck_outline(name):
    """A plane's outline, drawn back BOARD_T - 0.01 from the edges that end in a fascia or a rake board."""
    poly = PLANES[name][1]
    for axis, limit, sign in EXPOSED.get(name, ()):
        poly = clip(poly, axis, limit + sign * (BOARD_T - 0.01), sign)
    out = []                                                # a corner cut twice leaves two points in one place
    for p in poly:
        if not out or math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 1e-3:
            out.append(p)
    if len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) <= 1e-3:
        out.pop()
    return out


# ------------------------------------------------------------------------------------------------ mesh helpers
def _find(pattern, coll=None):
    rx = re.compile(pattern)
    return [ob for ob in bpy.data.objects if rx.search(ob.name)
            and (coll is None or any(c.name == coll for c in ob.users_collection))]


def _remove(obs):
    n = 0
    for ob in list(obs):
        bpy.data.objects.remove(ob, do_unlink=True)
        n += 1
    return n


def _fill(me, verts, faces, face_mat=None):
    """Closed mesh from plan-feet vertices (x, y, z) and faces; normals outward; face_mat(normal, centre) gives a
    face's material slot (both in plan axes)."""
    bm = bmesh.new()
    vs = [bm.verts.new(ft2bl(*p)) for p in verts]
    for f in faces:
        try:
            bm.faces.new([vs[i] for i in f])
        except ValueError:
            pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    if face_mat:
        for f in bm.faces:
            n = f.normal
            c = f.calc_center_median()
            f.material_index = face_mat((n.x, n.z, -n.y), (c.x / FT, c.z / FT, -c.y / FT))
    bm.to_mesh(me)
    bm.free()
    me.update()


def _solid(ctx, name, verts, faces, mats, face_mat=None, coll=COLL):
    me = bpy.data.meshes.new(name)
    _fill(me, verts, faces, face_mat)
    for m in mats:
        me.materials.append(ctx.mat(m))
    ob = bpy.data.objects.new(name, me)
    ctx.coll(coll).objects.link(ob)
    return ob


def _prism_faces(n):
    """Faces of a prism whose vertices are a first ring 0..n-1 and a second ring n..2n-1."""
    f = [list(range(n - 1, -1, -1)), list(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        f.append([i, j, n + j, n + i])
    return f


def slab(ctx, name, poly, lo, hi, mats, face_mat=None):
    """A piece over the plan polygon `poly` between the heights lo(x, z) and hi(x, z)."""
    a = [(x, lo(x, z), z) for x, z in poly]
    b = [(x, hi(x, z), z) for x, z in poly]
    return _solid(ctx, name, a + b, _prism_faces(len(poly)), mats, face_mat)


def along_z(ctx, name, prof, z0, z1, mats, face_mat=None):
    """A piece whose elevation `prof` [(x, y), ...] is extruded from z0 to z1."""
    a = [(x, y, z0) for x, y in prof]
    b = [(x, y, z1) for x, y in prof]
    return _solid(ctx, name, a + b, _prism_faces(len(prof)), mats, face_mat)


def along_x(ctx, name, prof, x0, x1, mats, face_mat=None):
    """A piece whose side view `prof` [(z, y), ...] is extruded from x0 to x1."""
    a = [(x0, y, z) for z, y in prof]
    b = [(x1, y, z) for z, y in prof]
    return _solid(ctx, name, a + b, _prism_faces(len(prof)), mats, face_mat)


def box(ctx, name, x0, x1, y0, y1, z0, z1, mat):
    return along_z(ctx, name, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, [mat])


def _remesh(ob, verts, faces, face_mat=None):
    """Replace an object's mesh and keep the object (name, collection, materials, scene index)."""
    ob.matrix_world.identity()
    ob.location = (0, 0, 0)
    ob.rotation_euler = (0, 0, 0)
    ob.scale = (1, 1, 1)
    me = ob.data if ob.data.users == 1 else ob.data.copy()
    ob.data = me
    me.clear_geometry()
    _fill(me, verts, faces, face_mat)


def _stucco_slot(ctx, ob):
    """The object's material slot that holds the stucco (added when it has none)."""
    si = next((i for i, sl in enumerate(ob.material_slots) if sl.material and 'stucco' in sl.material.name.lower()), None)
    if si is None:
        ob.data.materials.append(ctx.mat('stucco'))
        si = len(ob.material_slots) - 1
    return si


def _deck_face(n, c):
    return 0 if n[1] < -0.5 else 1


# ------------------------------------------------------------------------------------------------ the roof
OLD_ROOF = (r'^\d+ (Main house hip|Garage gable|Bedroom addition gable|Entry gable|Rear tie-in drainage cricket) '
            r'joined plane|^\d+ Continuous white perimeter fascia|^\d+ Shingle ridge / hip cap|'
            r'^\d+ Recessed metal valley flashing|^\d+ Entry stucco gable / roof cheek|'
            r'^\d+ Entry white gable bargeboard|^\d+ Bay hip canopy plane|^\d+ Bay white cornice')
# skins of the street-facing walls that are taken off: the wing's two (the bay is the wing's whole street end, so
# no wall stands beside it; bay() builds the bay's own), the entry wall's three (no skin on the entry wall: its
# outer face is the wall box's face, z 46.672) and the wing's two corner returns. A return is a box 0.52 thick round the
# side wall's last 2'-3": it stood 0.035 proud of the west wall outside and 0.04 / 0.09 proud inside Bedroom 3,
# and its recess face lay inside the wall. A3.0 draws the corners plain: the street stucco ends flush with both
# side walls' faces, where its own 3/4 in edge is the return. (The third return, 5352 at the garage's east
# street corner, is taken out by bl/garage.street_corners, which builds that corner flush as well.)
OLD_SKINS = (r'^\d+ Front stucco · Bedroom 3 front wall beside bay|'
             r'^\d+ Front stucco · (Centered front entrance|Entry transom)|'
             r'^535[01] stucco front corner return')


def planes(ctx):
    """Every plane as a roofing layer on a deck."""
    out = {}
    for name, (pl, poly) in PLANES.items():
        slab(ctx, f'Roof plane {name}', poly, lambda x, z, pl=pl: top(pl, x, z) - ROOFING_T,
             lambda x, z, pl=pl: top(pl, x, z), ['roof_shingle'])
        slab(ctx, f'Roof deck {name}', deck_outline(name), lambda x, z, pl=pl: top(pl, x, z) - FASCIA,
             lambda x, z, pl=pl: top(pl, x, z) - DECK_IN, ['stucco', 'fascia_charcoal'], _deck_face)
        out[name] = pl
    return out


def strip(ctx, name, a, b, pa, pb, half, lift_c, lift_s, mat, valley=False, trim=(0.0, 0.0)):
    """A ridge or hip cap (a low tent over the joint of the planes pa and pb from a to b) or, with valley=True,
    the flashing lying in a valley. trim = how far it stops short of a and of b (where it would run into another
    cap, or past an eave corner). The object's origin lies on the joint at a and its local x runs along the
    joint, which is what the cap shingles' courses are laid out by."""
    from mathutils import Matrix
    dx, dz = b[0] - a[0], b[1] - a[1]
    ln = math.hypot(dx, dz)
    a = (a[0] + dx / ln * trim[0], a[1] + dz / ln * trim[0])
    b = (b[0] - dx / ln * trim[1], b[1] - dz / ln * trim[1])
    nx, nz = -dz / ln * half, dx / ln * half
    env = max if valley else min

    def pt(p, s, lift):
        x, z = p[0] + s * nx, p[1] + s * nz
        return (x, env(top(pa, x, z), top(pb, x, z)) + lift, z)
    v = [pt(a, -1, lift_s), pt(a, 0, lift_c), pt(a, 1, lift_s), pt(b, -1, lift_s), pt(b, 0, lift_c), pt(b, 1, lift_s),
         pt(a, 0, -0.01), pt(b, 0, -0.01)]                 # the joint itself under each end: the ends are closed
    m = Matrix.Translation(ft2bl(*v[1])) @ Matrix.Rotation(math.atan2(-dz, dx), 4, 'Z')
    inv = m.inverted()
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vs = [bm.verts.new(inv @ ft2bl(*p)) for p in v]
    for f in ((0, 1, 4, 3), (1, 2, 5, 4)) + (() if valley else ((0, 6, 2, 1), (3, 4, 5, 7))):
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.faces.ensure_lookup_table()
    bm.normal_update()
    if bm.faces[0].normal.z < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(ctx.mat(mat))
    ob = bpy.data.objects.new(name, me)
    ob.matrix_world = m
    ctx.coll(COLL).objects.link(ob)
    return ob


def caps(ctx):
    """Shingle caps on ridges and hips; a narrow flashing of plain charcoal sheet metal (no seams) in every valley."""
    rc = dict(half=0.22, lift_c=0.03, lift_s=0.01, mat='roof_shingle_cap')
    fc = dict(rc, half=0.14, lift_s=0.016)                  # the foyer ridge: its cap runs between two skylights, over
    #                                                         the ends of their flashing aprons
    vc = dict(half=0.125, lift_c=0.008, lift_s=0.008, mat='flashing_charcoal', valley=True)      # 3 in of metal each side
    j = 0.26                                                # a hip's cap stops short of the ridge cap it meets
    ridges = [('Roof ridge cap main', M1, M2, 'N', 'S', (0, 0), rc),
              ('Roof ridge cap wing', A_W, (WING_X, ZW_R), 'W', 'WE', (0, 0), rc),
              ('Roof ridge cap garage', B3, (GAR_X, ZG_R), 'GW', 'E', (0, 0), rc),
              ('Roof ridge cap short', B1, B2, 'WB', 'E', (0, 0), rc),
              ('Roof ridge cap foyer', TP, (ENTRY_C, ENTRY_FRONT), 'EnW', 'EnE', (0, 0), fc),
              ('Roof hip cap north-west', (XW_E, ZN_E), M1, 'N', 'W', (0.34, j), rc),    # ... and of the eave's corner
              ('Roof hip cap north-east', (XE_E, ZN_E), M2, 'N', 'E', (0.34, j), rc),
              ('Roof hip cap south-west', M1, A_W, 'W', 'S', (j, j), rc),
              ('Roof hip cap south-east', M2, B1, 'S', 'E', (j, j), rc),
              ('Roof hip cap garage', B2, B3, 'SB', 'E', (j, j), rc),
              ('Roof hip cap short', B2, T2, 'WB', 'SB', (j, 0.45), rc)]
    v = 0.45
    valleys = [('Roof valley flashing wing', A_W, R_W, 'S', 'WE', (v, 0)),
               ('Roof valley flashing short', B1, T1, 'S', 'WB', (v, v)),
               ('Roof valley flashing garage', B3, C_E, 'SB', 'GW', (v, 0)),
               ('Roof valley flashing foyer west', TP, V_W, 'S', 'EnW', (v, 0)),
               ('Roof valley flashing foyer east', TP, T1, 'S', 'EnE', (v, v)),
               ('Roof valley flashing foyer short west', T1, T2, 'EnE', 'WB', (v, v)),
               ('Roof valley flashing foyer short south', T2, T3, 'EnE', 'SB', (v, 0))]
    for name, a, b, pa, pb, tr, kw in ridges:
        strip(ctx, name, a, b, pa, pb, trim=tr, **kw)
    for name, a, b, pa, pb, tr in valleys:
        strip(ctx, name, a, b, pa, pb, trim=tr, **vc)
    return len(ridges) + len(valleys)


def eaves(ctx):
    """Fascias, level soffits and their closed ends on the west, rear and east eaves; the fascias of the two 6 in
    eaves beside the entry recess; the two street rakes' boards."""
    y0, y1 = EAVE_Y - FASCIA, EAVE_Y - BOARD_TOP
    t = BOARD_T
    n = 0
    # the three long eaves. The rear fascia runs through both corners; the side fascias run on to the rakes' faces
    box(ctx, 'Eave fascia north', XW_E, XE_E, y0, y1, ZN_E, ZN_E + t, 'fascia_charcoal')
    box(ctx, 'Eave fascia west', XW_E, XW_E + t, y0, y1, ZN_E + t, ZW_R, 'fascia_charcoal')
    box(ctx, 'Eave fascia east north of the chimney', XE_E - t, XE_E, y0, y1, ZN_E + t, CH_Z[0], 'fascia_charcoal')
    box(ctx, 'Eave fascia east south of the chimney', XE_E - t, XE_E, y0, y1, CH_Z[1], ZG_R, 'fascia_charcoal')
    # level soffits from the fascia to the wall, underside at the fascia's foot. Past the two street corners they
    # run on to the rake board, as wide as beside the wall
    s0, s1 = y0, y0 + SOFFIT_T
    box(ctx, 'Eave soffit west', XW_E + t, XW_OUT, s0, s1, ZN_E + t, ZW_R - t, 'stucco')
    box(ctx, 'Eave soffit north', XW_OUT, XE_OUT, s0, s1, ZN_E + t, ZN_OUT, 'stucco')
    box(ctx, 'Eave soffit east north of the chimney', XE_OUT, XE_E - t, s0, s1, ZN_E + t, CH_Z[0], 'stucco')
    box(ctx, 'Eave soffit east south of the chimney', XE_OUT, XE_E - t, s0, s1, CH_Z[1], ZG_R - t, 'stucco')
    n += 8
    # where an eave runs past the street corner, the space between soffit and deck is open toward the gable wall:
    # a white wedge closes it (its foot stands in the soffit board, its top in the deck). The wing's west wall ends
    # where the bay's canted wall leaves it, north of the gable's face: its wedge starts there, a little behind
    # the corner of the bay's stucco
    for tag, xa, xb, pl, za, zb in (('wing west', XW_E + t, XW_OUT, 'W', BAY_OUT[0][1] - 0.01, ZW_R - t),
                                    ('garage east', XE_E - t, XE_OUT, 'E', Z_GAR_FACE, ZG_R - t)):
        prof = [(xa, s0 + SOFFIT_T / 2), (xb, s0 + SOFFIT_T / 2), (xb, under(pl, xb, 0.0) + 0.004),
                (xa, under(pl, xa, 0.0) + 0.004)]
        along_z(ctx, f'Eave return {tag}', prof, za, zb, ['stucco'])
        n += 1
    # the two 6 in eaves beside the entry recess: the deck's plumb end is the fascia; no soffit (the deck's
    # underside runs up to the wall's top corner)
    for tag, xo, sgn, pl, zr in (('wing recess side', XWR_E, -1.0, 'WE', ZW_R), ('garage recess side', XGR_E, 1.0, 'GW', ZG_R)):
        ye = top(pl, xo, 0.0)
        box(ctx, f'Eave fascia {tag}', min(xo, xo + sgn * t), max(xo, xo + sgn * t), ye - FASCIA, ye - BOARD_TOP,
            Z_ENTRY_OUT, zr, 'fascia_charcoal')
        n += 1
    # rake boards: 6 1/2 in deep measured plumb, the top edge under the roofing, between the two eaves' fascias.
    # At a long eave the board carries the closed end of the eave's box (the triangle between the soffit line and
    # the board's lower edge). A fascia's top is level and the roof rises behind its face, so at each of the four
    # street corners the board's top runs on over the fascia's end to the eave line, as a tip that stands on the
    # fascia's top (without it a wedge 3/4 in wide and 5/16 in high stayed open there, dark against the sky)
    e, f = BOARD_TOP, FASCIA + 0.004                         # (the lower edge a hair below the deck's white underside,
    xa, xb = XW_E + t, XWR_E - t                            # so that the two do not share a plane)
    yr = top('WE', XWR_E, 0.0) - e                          # the recess-side fascia's top
    prof = [(xa, s0), (XW_OUT, s0), (XW_OUT, top('W', XW_OUT, 0.0) - f), (WING_X, WING_Y - f),
            (xb, top('WE', xb, 0.0) - f), (xb, yr), (XWR_E, yr), (xb, top('WE', xb, 0.0) - e), (WING_X, WING_Y - e),
            (xa, top('W', xa, 0.0) - e), (XW_E, y1), (xa, y1)]
    along_z(ctx, 'Rake board wing', prof, ZW_R - t, ZW_R, ['fascia_charcoal'])
    xa, xb = XGR_E + t, XE_E - t
    yr = top('GW', XGR_E, 0.0) - e
    prof = [(xa, top('GW', xa, 0.0) - f), (GAR_X, GAR_Y - f), (XE_OUT, top('E', XE_OUT, 0.0) - f), (XE_OUT, s0), (xb, s0),
            (xb, y1), (XE_E, y1), (xb, top('E', xb, 0.0) - e), (GAR_X, GAR_Y - e), (xa, top('GW', xa, 0.0) - e),
            (XGR_E, yr), (xa, yr)]
    along_z(ctx, 'Rake board garage', prof, ZG_R - t, ZG_R, ['fascia_charcoal'])
    return n + 2


def _against(z_to, y_lo, y_hi, pl, x):
    """Side view [(z, y), ...] of a board between the heights y_lo and y_hi that runs north from z_to into the
    roof plane `pl` over the line x: it is cut on that plane, SINK under the plane's surface."""
    def z_at(y):                                            # where the plane, less SINK, is at height y
        c, _ax, az = PL[pl]
        return (y + SINK - c - _ax * x) / az
    return [(z_to, y_lo), (z_to, y_hi), (z_at(y_hi), y_hi), (z_at(y_lo), y_lo)]


def foyer_roof(ctx):
    """The foyer roof's edges, plain slab edges like the two 6 in eaves and the two street rakes. Each side eave is
    the deck's plumb end: a fascia 6 1/2 in deep with its top under the roofing, which runs from the rake's face
    north until it dies into the roof it crosses. The street end is the gable's rake board, between the two
    fascias; its top runs on over their ends to the eave lines (as at the other rakes' corners). No soffit: behind
    the boards the deck's own white underside shows, sloping up to the raised walls and to the gable wall."""
    f0, f1 = ENTRY_EAVE_Y - FASCIA, ENTRY_EAVE_Y - BOARD_TOP
    t = BOARD_T
    zr = ENTRY_FRONT
    for tag, xo, sgn, pl in (('west', ENTRY_X[0], 1.0, 'S'), ('east', ENTRY_X[1], -1.0, 'SB')):
        xa, xb = sorted((xo, xo + sgn * t))
        along_x(ctx, f'Foyer roof fascia {tag}', _against(zr, f0, f1, pl, xo), xa, xb, ['fascia_charcoal'])
    e, f = BOARD_TOP, FASCIA + 0.004                         # (the lower edge a hair below the deck's white underside)
    xa, xb = ENTRY_X[0] + t, ENTRY_X[1] - t
    prof = [(xa, top('EnW', xa, 0.0) - f), (ENTRY_C, ENTRY_Y - f), (xb, top('EnE', xb, 0.0) - f), (xb, f1),
            (ENTRY_X[1], f1), (xb, top('EnE', xb, 0.0) - e), (ENTRY_C, ENTRY_Y - e), (xa, top('EnW', xa, 0.0) - e),
            (ENTRY_X[0], f1), (xa, f1)]
    along_z(ctx, 'Rake board foyer', prof, zr - t, zr, ['fascia_charcoal'])
    return {'fascia y': [round(f0, 4), round(f1, 4)], 'eaves x': [round(ENTRY_X[0], 3), round(ENTRY_X[1], 3)],
            'rake z': round(zr, 3), 'rake board underside at the eave lines, under the ridge':
                [round(ENTRY_EAVE_Y - FASCIA, 3), round(ENTRY_Y - FASCIA, 3)],
            'fascias die into the roofs at z': [round(_against(zr, f0, f1, 'S', ENTRY_X[0])[3][0], 3),
                                                round(_against(zr, f0, f1, 'SB', ENTRY_X[1])[3][0], 3)]}


def raised_walls(ctx):
    """The foyer's raised walls where they are the outside's (V19-OUTSIDE-06), all up to the foyer roof's underside
    (10'-5 9/16" over the box's outer faces, 11'-9 5/8" under the ridge): what stands above 10.12 on the lines of
    the two side walls, of the entry wall and of the box's two street corners; each side wall's stretch north of
    the 10 ft ceiling's line, above the roof plane it rises out of; and the stucco on every outside face above
    the lower roofs (the foyer team's wall boxes stand behind it up to 10.12).
    The entry wall's piece is the gable wall over the front door. Its street face lies in the face of the wall
    boxes below it and carries the entry's wood cladding like them, so the boards run through from the porch slab
    to the roof; the stucco on the box's two street corners covers it outside the recess's width."""
    n = 0
    zc = (S.V19_WALLS['entry']['box'][4] + Z_ENTRY_OUT) / 2          # 46.447: the entry wall's centre line
    for tag, (x0, x1) in (('west', XB_W), ('east', XB_E)):
        prof = [(x0, WALL_TOP), (x1, WALL_TOP), (x1, foyer_under(x1)), (x0, foyer_under(x0))]
        along_z(ctx, f'Foyer raised wall stucco {tag} above the ceiling line', prof, Z_RAISED_N, zc, ['stucco'])
        n += 1
    ex0, ex1 = S.V19_WALLS['entry']['box'][:2]
    ez0 = S.V19_WALLS['entry']['box'][4]
    prof = [(ex0, WALL_TOP), (ex1, WALL_TOP)] + [(x, foyer_under(x) + WALL_IN) for x in (ex1, ENTRY_C, ex0)]
    along_z(ctx, 'Entry wall stucco above the ceiling line', prof, ez0, Z_ENTRY_OUT, ['stucco', 'wood_cladding'],
            lambda nr, cc: 1 if nr[2] > 0.9 or nr[1] < -0.9 else 0)     # the street face: cladding; the underside
    #                                                         too (it stands 0.0004 ft in front of the piers below
    #                                                         and would show as a light hairline from the porch)
    n += 1
    # the box's two street corners above 10.12, between the side walls' ends (on the entry wall's centre line) and
    # the gable wall's ends (on theirs), as the foyer team's corner pieces close them below
    for tag, xa, xb in (('west', XB_W[0], ex0), ('east', ex1, XB_E[1])):
        prof = [(xa, WALL_TOP), (xb, WALL_TOP), (xb, foyer_under(xb)), (xa, foyer_under(xa))]
        along_z(ctx, f'Foyer front corner stucco above the ceiling line ({tag})', prof, zc, Z_ENTRY_OUT, ['stucco'])
        n += 1
    # each side wall north of z 28.362: from inside the roof plane it rises out of (the main roof's south plane on
    # the west, the short south-facing plane on the east) up to the foyer roof's underside. It begins where that
    # plane has come down to that underside over the wall's outer face (z 24.166 and 27.009), a little north of it
    north = {}
    for tag, (x0, x1), xf, pl in (('west', XB_W, XB_W[0], 'S'), ('east', XB_E, XB_E[1], 'SB')):
        za, zb = wall_north(pl, xf) - 0.14, Z_RAISED_N
        ring = ((x0, za), (x1, za), (x1, zb), (x0, zb))
        lo = [(x, top(pl, x, z) - 0.1, z) for x, z in ring]
        hi = [(x, foyer_under(x), z) for x, z in ring]
        _solid(ctx, f'Foyer raised wall stucco {tag} north of the ceiling line', lo + hi, _prism_faces(4), ['stucco'])
        north[tag] = za
        n += 1
    # stucco on the outside faces, from under the lower roofs' surfaces up into the foyer roof's deck
    for tag, xf, sgn, pl_n, pl_s in (('west', XB_W[0], -1.0, 'S', 'WE'), ('east', XB_E[1], 1.0, 'SB', 'GW')):
        zn = north[tag]
        ys = foyer_under(xf) + WALL_IN
        yl = top(pl_s, xf, 0.0) - 0.1                       # under the gable's plane along the wall
        c, _ax, az = PL[pl_n]
        zk = (yl + 0.1 - c - _ax * xf) / az                 # where the plane north of it takes over
        prof = [(zn, top(pl_n, xf, zn) - 0.1), (zk, yl), (Z_ENTRY_OUT + SKIN_T, yl), (Z_ENTRY_OUT + SKIN_T, ys), (zn, ys)]
        xa, xb = sorted((xf, xf + sgn * SKIN_T))
        along_x(ctx, f'Foyer raised wall stucco skin {tag}', prof, xa, xb, ['stucco'])
        n += 1
    # ... and on the street face beside the recess, above the two gables' planes: the two stucco strips beside the
    # gable wall's cladding, each cut on the foyer roof's underside
    for tag, xa, xb, pl in (('west', XB_W[0], X_REC_W, 'WE'), ('east', X_REC_E, XB_E[1], 'GW')):
        yl = min(top(pl, xa, 0.0), top(pl, xb, 0.0)) - 0.1
        prof = [(xa, yl), (xb, yl), (xb, foyer_under(xb) + WALL_IN), (xa, foyer_under(xa) + WALL_IN)]
        along_z(ctx, f'Foyer raised wall stucco skin street {tag}', prof, Z_ENTRY_OUT, Z_ENTRY_OUT + SKIN_T, ['stucco'])
        n += 1
    return {'pieces': n, 'west wall shows from z': round(wall_north('S', XB_W[0]), 3),
            'east wall shows from z': round(wall_north('SB', XB_E[1]), 3),
            'roof underside over the walls\' outer faces': round(foyer_under(XB_W[0]), 3),
            'gable wall': {'x': [ex0, ex1], 'face z': Z_ENTRY_OUT, 'cladding seen x': [X_REC_W, X_REC_E],
                           'top at the box\'s corners, under the ridge': [round(foyer_under(XB_W[0]), 3),
                                                                         round(foyer_under(ENTRY_C), 3)]}}


def wall_north(pl, x):
    """Where the plane `pl` over the line x has come down to the foyer roof's underside: north of it the raised
    wall is under that plane."""
    c, ax, az = PL[pl]
    return (foyer_under(x) - c - ax * x) / az


def chimney(ctx):
    """V19-OUTSIDE-12: the brick chimney on the east wall. Outside the wall from the ground up; above the roof the
    whole shaft, from the breast's room face to the outer face, to a flat top at 11'-0" with a rim round a closed
    opening. Painted brick."""
    xi, xw, xo = CH_X
    z0, z1 = CH_Z
    ystep = S.V19_CEILING + 0.13                            # the shaft's inner part begins above the ceiling slab
    ytop = CH_TOP - CH_CAP_DOWN - 0.02                      # the solid ends under the cap; the rim stands on it
    along_z(ctx, 'Chimney shaft painted brick', [(xw, CH_FOOT), (xo, CH_FOOT), (xo, ytop), (xi, ytop), (xi, ystep), (xw, ystep)],
            z0, z1, ['brick_painted'])
    r = CH_RIM
    for tag, q in (('north', (xi, xo, z0, z0 + r)), ('south', (xi, xo, z1 - r, z1)),
                   ('west', (xi, xi + r, z0 + r, z1 - r)), ('east', (xo - r, xo, z0 + r, z1 - r))):
        along_z(ctx, f'Chimney rim {tag} painted brick', [(q[0], ytop), (q[1], ytop), (q[1], CH_TOP), (q[0], CH_TOP)], q[2], q[3],
                ['brick_painted', 'stucco'], lambda nr, cc: 1 if nr[1] > 0.5 else 0)      # the rim's top: a plain painted wash
    box(ctx, 'Chimney cap', xi + r - 0.01, xo - r + 0.01, ytop - 0.01, CH_TOP - CH_CAP_DOWN, z0 + r - 0.01, z1 - r + 0.01,
        'fascia_charcoal')
    return {'below the roof x': [xw, xo], 'above the roof x': [xi, xo], 'z': [z0, z1], 'top': CH_TOP,
            'opening x, z': [round(xi + r, 3), round(xo - r, 3), round(z0 + r, 3), round(z1 - r, 3)],
            'roof meets the west face at': round(top('E', xi, 0.0), 3)}


def bay(ctx):
    """V19-OUTSIDE-13 and the bay's share of -14: the old hip canopy and cornice are gone (OLD_ROOF); stucco on
    the bay's three walls, round the three window openings, from the west wall's outer face to the recess's west
    face, where its 3/4 in edge shows flush with those faces; and the bay's flat top at 8'-0", in front of the
    gable's face under the roof's overhang, in the same stucco (a ledge, no roofing)."""
    A, B, C, D = BAY_OUT
    a, b, c, d = BAY_WALL
    w = S.V19_WINDOWS['W09']
    sill, head = w['y']
    n = 0

    def piece(name, quad, y0, y1):
        slab(ctx, name, quad, lambda x, z: y0, lambda x, z: y1, ['stucco'])

    def along(o0, o1, p):                                   # how far p lies along the line o0 -> o1
        ln = math.hypot(o1[0] - o0[0], o1[1] - o0[1])
        return ((p[0] - o0[0]) * (o1[0] - o0[0]) + (p[1] - o0[1]) * (o1[1] - o0[1])) / ln

    def face(tag, o0, o1, i0, i1, s0, s1):
        """One wall's stucco round its window opening. o0 -> o1 is the stucco's outer line, i0 -> i1 the wall
        box's; the opening runs from s0 to s1 along the outer line and is cut square to the wall."""
        nonlocal n
        ln = math.hypot(o1[0] - o0[0], o1[1] - o0[1])
        t = ((o1[0] - o0[0]) / ln, (o1[1] - o0[1]) / ln)
        k = (i0[0] - o0[0]) * t[0] + (i0[1] - o0[1]) * t[1]
        inward = (i0[0] - o0[0] - k * t[0], i0[1] - o0[1] - k * t[1])      # square from the outer line to the wall's

        def po(s):
            return (o0[0] + s * t[0], o0[1] + s * t[1])

        def pi(s):
            return (o0[0] + s * t[0] + inward[0], o0[1] + s * t[1] + inward[1])
        full = [i0, o0, o1, i1]
        piece(f'Bay stucco skin {tag} below the sill', full, 0.0, sill)
        piece(f'Bay stucco skin {tag} above the head', full, head, BAY_TOP_Y)
        piece(f'Bay stucco skin {tag} first pier', [i0, o0, po(s0), pi(s0)], sill, head)
        piece(f'Bay stucco skin {tag} second pier', [pi(s1), po(s1), o1, i1], sill, head)
        n += 4
    cw, ce = w['cants']['west']['opening'], w['cants']['east']['opening']
    face('west cant', A, B, a, b, along(A, B, cw[0]), along(A, B, cw[1]))
    face('front', B, C, b, c, along(B, C, (w['range'][0], B[1])), along(B, C, (w['range'][1], B[1])))
    face('east cant', C, D, c, d, along(C, D, ce[1]), along(C, D, ce[0]))
    # the flat top: stucco over the bay's outline in front of the gable, just above the walls' and the stucco's
    # tops. Its back edge lies 0.01 ft inside the gable's face. (At the wing's two corners the bay's stucco stands
    # behind the gable's face over the first 0.365 ft: there the gable's own underside is the top.)
    zg = Z_WING_FACE - 0.01

    def at_z(p, q):                                         # the point of the line p -> q on the line zg
        return (p[0] + (zg - p[1]) * (q[0] - p[0]) / (q[1] - p[1]), zg)
    ledge = [at_z(A, B), B, C, at_z(D, C)]
    slab(ctx, 'Bay flat top', ledge, lambda x, z: BAY_TOP_Y + 0.0005, lambda x, z: BAY_TOP_Y + 0.004, ['stucco'])
    return {'stucco pieces': n, 'outline': [tuple(round(v, 3) for v in p) for p in BAY_OUT],
            'wall lines': [tuple(round(v, 3) for v in p) for p in BAY_WALL], 'top': BAY_TOP_Y,
            'top outline': [tuple(round(v, 3) for v in p) for p in ledge], 'openings y': [sill, head]}


def wing_face(ctx):
    """V19-OUTSIDE-14: the wing's street face above the plate: the plain gable from 8'-0" up to the roof's
    underside, on the street wall's line. Below it the wing's street end is the bay (bay()): that line is the
    bay's mouth there, and no wall and no stucco stand on it under 8 ft."""
    out = {'stucco face z': round(Z_WING_FACE, 3), 'x': [XW_OUT, X_REC_W], 'apex': round(WING_Y - FASCIA, 3)}
    # the gable: the concept's piece on the new outline (it keeps its index), stucco on every face. Its top runs a
    # hair into the deck
    prof = [(XW_OUT, 8.0), (X_REC_W, 8.0), (X_REC_W, wing_under(X_REC_W) + 0.004), (WING_X, wing_under(WING_X) + 0.004),
            (XW_OUT, wing_under(XW_OUT) + 0.004)]
    za, zb = Z_WING_FACE - 0.175, Z_WING_FACE
    verts = [(x, y, za) for x, y in prof] + [(x, y, zb) for x, y in prof]
    old = _find(r'^\d+ Bedroom 3 solid white stucco front gable', COLL)
    if old:
        ob = old[0]
        si = _stucco_slot(ctx, ob)
        _remesh(ob, verts, _prism_faces(len(prof)), lambda nr, cc: si)
        _remove(old[1:])
        out['gable'] = ob.name
    else:
        ob = _solid(ctx, 'Wing stucco street gable', verts, _prism_faces(len(prof)), ['stucco'])
        out['gable'] = ob.name
    return out


def garage_gable(ctx):
    """V19-OUTSIDE-08: the garage's street gable above the plate as four courses of flat horizontal boards with a
    joint at the foot and three between them, each joint a groove 3/8 in high and 1/4 in deep from rake to rake.
    The boards and the grooves' backs are smooth and painted the stucco's warm white (`board_painted`); the strip
    1/8 in high under the lowest groove is the top of the stucco wall below. The concept's gable piece is the wall
    behind the boards (it keeps its index); every joint is an object of its own, the strip at the back of its
    groove. (The courses keep "stucco" in their names: by that word bl/skylights.py and bl/revisions.roof_y tell
    a wall piece of `exterior_shell` from a roof piece.)"""
    x0, x1 = X_REC_E, XE_OUT

    def xl(y):                                              # the gable's two sloping sides at height y: the deck's
        return x0 + (y - 8.004) / P                         # underside, a hair inside it

    def xr(y):
        return x1 - (y - 8.004) / P
    apex = garage_under(GAR_X) + 0.004

    def band(y0, y1):
        """Elevation of the gable between two heights (a trapezoid, or the triangle under the apex)."""
        if y1 >= apex - 1e-6:
            return [(xl(y0), y0), (xr(y0), y0), (GAR_X, apex)]
        return [(xl(y0), y0), (xr(y0), y0), (xr(y1), y1), (xl(y1), y1)]
    zf = Z_GAR_FACE                                         # the boards' face = the stucco face of the wall below
    zb = zf - JOINT_D                                       # the back of the grooves
    out = {}
    back = band(8.0, apex)
    verts = [(x, y, zb - 0.125) for x, y in back] + [(x, y, zb - 0.004) for x, y in back]
    old = _find(r'^\d+ Garage stucco front gable', COLL)
    if old:
        si = _stucco_slot(ctx, old[0])
        _remesh(old[0], verts, _prism_faces(len(back)), lambda nr, cc: si)
        _remove(old[1:])
        out['wall behind the boards'] = old[0].name
    else:
        _solid(ctx, 'Garage stucco street gable', verts, _prism_faces(len(back)), ['stucco'])
    edges = [8.0]
    for yc in GABLE_JOINTS:
        edges += [yc - JOINT_H / 2, yc + JOINT_H / 2]
    edges.append(apex)
    k = 0
    for i in range(0, len(edges), 2):                       # the boards between the grooves; under the lowest
        y0, y1 = edges[i], edges[i + 1]                     # groove a strip 1/8 in high stands on the plate line
        name = 'Garage gable stucco foot strip' if i == 0 else f'Garage gable stucco board course {k}'
        along_z(ctx, name, band(y0, y1), zb - 0.01, zf, ['stucco' if i == 0 else 'board_painted'])
        k += 0 if i == 0 else 1
    for i, yc in enumerate(GABLE_JOINTS):                   # the grooves' backs
        pr = band(yc - JOINT_H / 2, yc + JOINT_H / 2)
        along_z(ctx, f'Garage gable joint {i}', pr, zb - 0.02, zb, ['board_painted'])
    out.update({'face z': round(zf, 3), 'joints y': list(GABLE_JOINTS), 'joint': [round(JOINT_H, 4), round(JOINT_D, 4)],
                'apex': round(apex, 3), 'boards': k, 'boards\' finish': 'board_painted'})
    return out


def rebuild(ctx):
    """Take the concept's roof off and build the set's (the module text says what)."""
    out = {'removed': _remove(_find(OLD_ROOF, COLL)), 'old skins removed': _remove(_find(OLD_SKINS, COLL))}
    out['planes'] = planes(ctx)
    out['caps'] = caps(ctx)
    out['eaves'] = eaves(ctx)
    out['foyer roof'] = foyer_roof(ctx)
    out['raised walls'] = raised_walls(ctx)
    out['chimney'] = chimney(ctx)
    out['bay'] = bay(ctx)
    out['wing face'] = wing_face(ctx)
    out['garage gable'] = garage_gable(ctx)
    out['ridges'] = {'main': (round(MAIN_Y, 3), round(ZR, 3), round(M1[0], 3), round(M2[0], 3)),
                     'wing': (round(WING_Y, 3), round(WING_X, 3)), 'garage': (round(GAR_Y, 3), round(GAR_X, 3)),
                     'short': (round(SHORT_Y, 3), round(XR2, 3), round(B1[1], 3), round(B2[1], 3)),
                     'foyer': (ENTRY_Y, round(ENTRY_C, 3), round(TP[1], 3), round(ENTRY_FRONT, 3))}
    out['pitch'] = {'all': '5 in 12', 'foyer roof': f'{PF * 12:.2f} in 12'}
    return out
