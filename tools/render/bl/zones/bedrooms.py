"""Bedrooms zone: Bedroom 2, Bedroom 3 (+ bay), Bedroom 4 and their closets (runs inside Blender).

Design (1077 W McKinley language, three cohesive but distinct rooms):
  * Bedroom 2  - queen bed with a cream boucle channel headboard against the solid east wall,
                 white-oak drawer nightstands with stoneware lamps, charcoal knit throw, abstract
                 charcoal/ochre diptych, ceiling-track linen drapes at the garden window, leaning
                 floor mirror; closet with a white shelf tower, a top shelf and a rail behind flush
                 white bypass panels (the panels are built with the wall, bl/rev19/north.py). The
                 bed and the nightstands have the sizes and places sheet A2.1 draws; the room is
                 written in PLAN feet and not warped (see the Bedroom 2 section).
  * Bedroom 3  - the largest room, vaulted: low wrap-around grey linen bed on the solid west wall
                 between two cream lacquer nightstands, at the sizes and places sheet A2.1 draws;
                 the built-in window seat (white, oak top at 1'-6") across the mouth of the canted
                 bay W09, roller shades in the bay's three windows; colour-field painting on the
                 east wall, a sansevieria in the corner, LED ring pendant hung from the ridge, cans
                 in the vault's slopes. Written in PLAN feet and not warped (see the Bedroom 3 section).
  * Bedroom 4  - the office (flat 8 ft ceiling, revisions.bedroom4_flat; the laundry closet stands in
                 its north-east corner): one white-oak desk 6'-0" x 3'-0" on black steel sled legs in
                 the room, as sheet A2.1 draws it, with a white-oak armchair (rounded back, short
                 arms, sage seat) on its north side; lamp, plant and books on the desk, a heathered
                 rug under both, a brush print on the north wall, a roller shade at W12, opal globe
                 pendant over the desk; a slim line print and an oak peg rail on the laundry closet's
                 two walls (bed4_closet_faces). Written in PLAN feet and not warped.
  * Closets    - Bedroom 3 reach-in: double hang (real shirts / a jacket / folded trousers, see
                 bedrooms_garments), a white drawer and shelf tower, a black-framed mirror, an open
                 shelf tower, disk light; Bedroom 4 reach-in: shelf + rod. Both behind bypass panels
                 that are built with their walls (bl/rev19/south.py).

Layout positions follow the original scene's anchors (beds, nightstands, desks, closet storage)
except Bedroom 2's bed, which moves from under the garden window to the solid east wall so the
window stays clear and the headboard gets art above it (classic listing composition).
"""
import math
import sys
import time

import bpy

from . import bedrooms_furniture as F
from . import bedrooms_kit as K
from .bedrooms_kit import Frame
from ..common import FT, RENDER_DIR
from ..revision_spec import LAUNDRY_CLEAR, LAUNDRY_WALL_T

if RENDER_DIR not in sys.path:
    sys.path.insert(0, RENDER_DIR)
import relayout as R  # noqa: E402  (the concept -> architect's plan maps that bl/warp.py applies to this zone)

PI = math.pi

# Interior light levels (Blender watts / emission strength). Daylight must dominate: the render
# pipeline white-balances for daylight (render_panos.WB_KELVIN), so warm sources read strongly
# orange and are kept low, lowest in the north/west rooms (B2, B4) that get little daylight.
LIGHTS = {
    'B2': dict(can=0.15, lamp=0.15, closet=0.25, lens=6.0, bulb=3.0),
    'B3': dict(slope=0.8, lamp=0.5, ring=3.5, bay=0.8, lens=6.0, bulb=3.0),
    'B4': dict(lamp=0.12, desk=0.1, slope=0.15, globe=0.9, globe_w=12.0, lens=6.0, bulb=3.0),
    'C3': dict(disk=4.0),
}
WEST, EAST, NORTH, SOUTH = PI / 2, -PI / 2, 0.0, PI     # yaw so local +z points away from that wall


def _anchor(ctx, room, name):
    """AABB [x0,x1,y0,y1,z0,z1] of the first original object in `room` whose name matches."""
    ids = ctx.find(room=room, role=('furniture', 'decor', 'fixture'), name=name)
    return ctx.aabb(ids[0]) if ids else None


# ================================================================================== Bedroom 2
# PLAN FEET. Since the nineteenth round (2026-12-10; spec items V19-NORTH-01, -02, -04, -06, -07, -08) every number
# of Bedroom 2 and its closet is SCENE feet on the built plan (x west -> east, y up, z rear -> street), as sheet A2.1
# of sizes/latestDesign.pdf draws the room and bl/rev19/north.py builds its walls, doors and window. bl/warp.py must
# leave the room alone: everything build_bed2() makes hangs under one root Empty (B2_ROOT, at the SCENE origin); the
# warp skips objects that have a parent. (Bedroom 3 and Bedroom 4 below are written on the concept plan and warped.)
#
# The room as built: inside x 11.668 .. 22.168, z 0.225 .. 12.475 (10'-6" x 12'-3"), ceiling 8.0.
#   rear wall   the window W02, wall opening x 13.866 .. 19.866, y 1.0 .. 7.0 (two casements over two fixed lites)
#   south wall  z 12.475 .. 12.835, with the door D12 (opening x 12.001 .. 14.668; its leaf stands open along the
#               west wall, x 12.048 .. 12.163, z 9.836 .. 12.423) and the closet's opening D13 (x 15.751 .. 21.751;
#               its two bypass panels stand inside the wall, both at the west: bl/rev19/north.py builds them)
#   closet      inside x 15.335 .. 22.168, z 12.835 .. 14.750
#   hall leg    x 11.668 .. 14.918, z 12.835 .. 15.110, in front of D12; its recessed light is built here (it was
#               the light of the room's entry alcove, which the leg and the longer closet replaced)
# What stands on the floor is what the sheet draws: the bed and the two nightstands, at the drawn sizes and places.
# Rug, art, mirror, plant, drapes and lights are not drawn; they stand where they stood, moved only to suit.
from ..revision_spec import V19_ROOMS, V19_WINDOWS  # noqa: E402  (the nineteenth round's room table and windows)

B2_ROOT = 'TG bedroom 2 root'
B2_X, B2_Z = V19_ROOMS['bedroom2']['x'], V19_ROOMS['bedroom2']['z']     # inside faces: west, east; rear, south
B2_OFF = 0.06                                      # the bed and the nightstands stand this far off the east wall
B2_BED = (7.25, 5.5)                               # the bed as drawn: its foot 7'-3" from the east wall, 5'-6" wide,
B2_BED_Z = (B2_Z[0] + B2_Z[1]) / 2                 # centred between the rear and the south wall (z 6.350)
B2_NIGHT = dict(w=2.0, front=1.667, gap=1.062)     # nightstands as drawn: 2'-0" wide, fronts 1'-8" from the east wall,
#                                                    1'-0 3/4" from the rear / the south wall (z 1.287 .. 3.287, 9.412 .. 11.412)
B2_RUG = (13.139, 20.400, 2.750, 9.950)            # centred on the bed; clear of the nightstands' fronts and 0.10 ft
#                                                    outside the swing of D12's leaf
B2_W02 = V19_WINDOWS['W02']['range']               # the rear window's wall opening, x 13.866 .. 19.866
B2_DRAPE = dict(stack=1.35, over=0.33, past=0.10,  # each stack's width, how far it covers the opening from the jamb,
                z=0.596, track_z=(0.497, 0.667))   # the track's reach past the stacks; the folds' middle plane and the
#                                                    track. The folds' backs (z 0.433) hang 0.02 ft in front of the nose
#                                                    of W02's stone sill (z 0.415); they are 0.21 ft off the rear wall
B2_CANS = ((14.155, 3.238), (14.155, 9.216), (18.850, 3.177), (18.850, 9.277))     # where the four cans stood
_LEG = V19_ROOMS['hall_leg']
B2_LEG_CAN = ((_LEG['x'][0] + _LEG['x'][1]) / 2, (_LEG['z'][0] + _LEG['z'][1]) / 2)   # the hall leg's centre (13.293, 13.973)
B2_CLOSET = V19_ROOMS['bedroom2_closet']['x'] + V19_ROOMS['bedroom2_closet']['z']    # inside faces: west, east; north, south
B2_ROD_Z = 13.866                                  # the hanging rod's axis: the line the clothes hung on


def build_bed2(ctx, kit, M):
    before = set(bpy.data.objects.keys())
    kit.use('bed2')
    wall = B2_X[1]
    zc = B2_BED_Z
    # bed: headboard on the east wall; frame and headboard fill the drawn outline x 14.918 .. 22.168,
    # z 3.600 .. 9.100. The mattress is the 5.0 x 6.67 it was and the bedding lies on the frame as it did (the
    # duvet 2 in past the frame's foot and sides, the throw 3 5/16 in past its sides).
    fb = Frame(wall - B2_OFF, zc, EAST)
    info = F.bed(kit, M, fb, 'B2 bed', 'channel', 5.0, 6.67, upholstery=M['boucle'], bedding=dict(
        duvet=M['linen_white'], throw=M['knit_charcoal'], throw_len=1.6,
        pillows=[('euro', M['linen_ivory'], 2, 80, 2.15, 2.15, 0.55),
                 ('std', M['linen_white'], 2, 64, 2.45, 1.6, 0.48),
                 ('accent', M['linen_charcoal'], 2, 66, 1.55, 1.55, 0.42),
                 ('lumbar', M['velvet_ochre'], 1, 58, 2.0, 1.0, 0.38)]))
    if abs(B2_OFF + info['rail_z1'] - B2_BED[0]) > 0.005 or abs(info['hb_w'] - B2_BED[1]) > 0.005:
        raise ValueError(f"Bedroom 2's bed is not the drawn 7'-3\" x 5'-6\": foot {B2_OFF + info['rail_z1']:.3f} ft "
                         f"from the east wall, headboard {info['hb_w']:.3f} ft wide (bedrooms_furniture.BED_STYLES)")
    # nightstands + lamps: body and drawer fronts are the drawn 2'-0" x 1'-8" (the fronts' face on the drawn line,
    # the back 0.07 ft off the wall, against the baseboard); lamp, books and vase stand on them as they did
    d_ns = B2_NIGHT['front'] - B2_OFF + 0.0125
    for side, z in (('n', B2_Z[0] + B2_NIGHT['gap'] + B2_NIGHT['w'] / 2),
                    ('s', B2_Z[1] - B2_NIGHT['gap'] - B2_NIGHT['w'] / 2)):
        fr = Frame(wall - B2_OFF, z, EAST)
        h = F.nightstand(kit, M, fr, f'B2 nightstand {side}', 'oak', B2_NIGHT['w'], 1.95, d_ns)
        away = -1 if side == 'n' else 1          # local +x points south here
        F.table_lamp(kit, M, fr.sub(0.25 * away, 0.555, 0, h), f'B2 lamp {side}', 'stoneware', 1.0, LIGHTS['B2']['lamp'], LIGHTS['B2']['bulb'])
        if side == 'n':
            F.book_stack(kit, M, fr.sub(0.36, 0.975, 0.15, h), 'B2 books',
                         [(0.6, 0.82, 0.08, 'cover_sand'), (0.55, 0.78, 0.06, 'cover_charcoal')])
        else:
            F.bud_vase(kit, M, fr.sub(-0.4, 1.045, 0, h), 'B2 vase', 'stoneware_dark', 0.5, 3)
    # (no bench at the foot of the bed: the sheet draws the bed and the two nightstands, nothing else on the floor)
    # rug under the lower two thirds of the bed and out to its foot, centred on the bed
    # pale warm-grey heathered wool with a narrow tonal border (reads as an area rug, lighter than the bed)
    F.rug(kit, 'B2 rug', *B2_RUG, K.rug_material(
        'Z_bedrooms_rug_heather_grey', ['#cbc7bf', '#d7d3cb', '#e2ded6'], 70.0, 'heather',
        border=((B2_RUG[1] - B2_RUG[0]) / 2, (B2_RUG[3] - B2_RUG[2]) / 2, '#b3ada2', ((0.22, 0.30),))))
    # diptych above the headboard, centred on the bed
    art = K.art_brush(1100, 720, seed=3)
    half = art.shape[1] // 2
    fa = Frame(wall, zc, EAST)
    F.canvas_art(kit, fa.sub(-1.07, 0), 'B2 art left', 1.9, 2.45, art[:, :half], y_c=5.78)
    F.canvas_art(kit, fa.sub(1.07, 0), 'B2 art right', 1.9, 2.45, art[:, half:], y_c=5.78)
    # ceiling-track linen drapes either side of the garden window W02, from the ceiling to the floor: each stack
    # covers the opening's first 0.33 ft from its jamb (left x 12.846 .. 14.196, right x 19.536 .. 20.886) and
    # hangs in front of the window's stone sill, whose ends it hides
    w0, w1 = B2_W02
    dr = B2_DRAPE
    s0, s1 = w0 + dr['over'], w1 - dr['over']
    kit.wbox('B2 drape track', s0 - dr['stack'] - dr['past'], s1 + dr['stack'] + dr['past'], 7.9, 8.0,
             dr['track_z'][0], dr['track_z'][1], 'paint_trim', 0.01, 1)
    F.ripplefold(kit, M, 'B2 drape left', s0 - dr['stack'], s0, dr['z'], seed=2)
    F.ripplefold(kit, M, 'B2 drape right', s1, s1 + dr['stack'], dr['z'], seed=5)
    # leaning floor mirror on the west wall; snake plant in the NW corner (its planter ends 0.04 ft west of the
    # left drape stack)
    _leaning_mirror(kit, B2_X[0], 2.896, 2.2, 6.1)
    F.snake_plant(kit, M, Frame(12.2575, 0.8575, 0.3), 'B2 plant', 'stoneware', 0.44, 1.15, 14, 3)
    # large print on the west wall opposite the bed (it ends 0.27 ft north of D12's open leaf)
    F.framed_print(kit, Frame(B2_X[0], 8.139, WEST), 'B2 print west', 2.1, 2.7, K.art_fields(
        600, 770, 17, [(0.06, 0.52, (0.36, 0.35, 0.33)), (0.55, 0.78, (0.78, 0.73, 0.65)), (0.81, 0.94, (0.73, 0.55, 0.30))]),
        0.32, 5.0)
    # recessed cans: the room's four, and the hall leg's in the leg's centre
    for x, z in B2_CANS + (B2_LEG_CAN,):
        kit.can(x, z, watts=LIGHTS['B2']['can'], lens=LIGHTS['B2']['lens'])
    _bed2_closet(ctx, kit, M)
    _b2_adopt(ctx, before)
    return info


def _b2_adopt(ctx, before):
    """Hang every object made since `before` (a set of object names) under Bedroom 2's root Empty, so that
    bl/warp.py leaves the room where it is written: the warp skips objects that have a parent and objects named
    'TG ...'. The root stands at the SCENE origin, so no object moves."""
    root = bpy.data.objects.new(B2_ROOT, None)
    ctx.coll('zone_bedrooms_bed2').objects.link(root)
    n = 0
    for ob in bpy.data.objects:
        if ob.name not in before and ob is not root and ob.parent is None:
            ob.parent = root
            n += 1
    return n


def _leaning_mirror(kit, wall_x, zc, w, h, lean_deg=6.0):
    fr_yaw = WEST
    a = math.radians(lean_deg)
    t = 0.09
    # origin: bottom-centre of the frame, pushed off the wall so the top touches it
    x = wall_x + 0.06 + h * math.sin(a) + t * math.cos(a) / 2
    v = []
    f = []
    fw = 0.09
    parts = [(-w / 2, -w / 2 + fw, 0, h), (w / 2 - fw, w / 2, 0, h), (-w / 2 + fw, w / 2 - fw, 0, fw), (-w / 2 + fw, w / 2 - fw, h - fw, h)]
    for (x0, x1, y0, y1) in parts:
        base = len(v)
        for (xx, yy, zz) in ((x0, y0, -t / 2), (x1, y0, -t / 2), (x1, y0, t / 2), (x0, y0, t / 2),
                             (x0, y1, -t / 2), (x1, y1, -t / 2), (x1, y1, t / 2), (x0, y1, t / 2)):
            v.append((xx, yy, zz))
        for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
            f.append(tuple(base + i for i in q))
    fr = kit.mesh('B2 mirror frame', v, f, 'black_metal', (x, 0.01, zc), fr_yaw, -a)
    K.Kit.soften(fr, 0.012, 2, 0)
    gv = [(-w / 2 + fw, fw, 0.0), (w / 2 - fw, fw, 0.0), (w / 2 - fw, h - fw, 0.0), (-w / 2 + fw, h - fw, 0.0)]
    gl = kit.mesh('B2 mirror glass', gv, [(0, 1, 2, 3)], 'mirror', (x, 0.01, zc), fr_yaw, -a)
    return gl


def _bed2_closet(ctx, kit, M):
    """The closet behind D13, plan feet (inside x 15.335 .. 22.168, z 12.835 .. 14.750: 6'-10" x 1'-11"). Its
    opening, the two bypass panels parked at the west half, their track, guide and pull are built with the wall
    (bl/rev19/north.py); the east half stands open onto the white shelf tower and the hanging rod.
    Here: the top shelf over the closet's whole length, the rod from the west wall to the tower, the tower at the
    east end with what lies in it, the clothes, the light. The clothes hang where they hung (the east end of the
    row is what the open half shows); the 2'-1" the closet grew by is behind the parked panels."""
    kit.use('bed2_closet')
    cx0, cx1, _, cz1 = B2_CLOSET
    mel = M['melamine']
    # shelf tower at the east end
    tx0, tx1, tz0, tz1, tt = 20.650, 22.151, 13.333, 14.730, 0.057
    # top shelf + rod (the rod's cups stand on the west wall and on the tower's side)
    kit.wbox('B2 closet shelf', cx0 + 0.011, tx1, 5.86, 5.94, 13.221, cz1 - 0.011, mel, 0.008, 1)
    F.closet_rod(kit, 'B2 closet', cx0, tx0, B2_ROD_Z, 5.55, 'x')
    for x in (tx0, tx1 - tt):
        kit.wbox('B2 closet tower side', x, x + tt, 0.0, 5.86, tz0, tz1, mel, 0.006, 1)
    for i, y in enumerate((0.0, 1.1, 2.2, 3.3, 4.4)):
        kit.wbox(f'B2 closet tower shelf {i}', tx0 + tt, tx1 - tt, y, y + 0.06 if i else 0.2, tz0, tz1, mel, 0.005, 1)
    F.folded_stack(kit, M, Frame(21.360, 13.969, 0, 1.16), 'B2 closet stack a', 4, 1.1, 0.95, 0.17, 2)
    F.folded_stack(kit, M, Frame(21.360, 13.969, 0, 2.26), 'B2 closet stack b', 3, 1.1, 0.95, 0.2, 5)
    F.folded_stack(kit, M, Frame(21.360, 13.969, 0, 3.36), 'B2 closet stack c', 2, 1.1, 0.95, 0.24, 8)
    _basket(kit, M, Frame(21.360, 14.019, 0, 0.2), 'B2 closet basket', 1.25, 0.75, 1.15)
    F.folded_stack(kit, M, Frame(18.446, 14.012, 0, 5.94), 'B2 closet top stack', 3, 1.2, 1.0, 0.2, 4)
    S, J = F.SHIRTS, F.JACKETS
    F.hanger_row(kit, M, cx0 + 0.007, 20.651, B2_ROD_Z, 5.55, 'B2 closet', 'x', seed=3, start='a1', subsurf=0, items=[
        ('shirt', S[0]), ('shirt', S[1]), ('shirt', S[2]), ('shirt', S[3]), ('shirt', S[4]), ('jacket', J[2]),
        ('shirt', S[5]), ('jacket', J[0]), ('shirt', S[7]), ('jacket', J[1]), ('shirt', S[8])])
    kit.can(19.688, 13.763, watts=LIGHTS['B2']['closet'], lens=LIGHTS['B2']['lens'])


def _basket(kit, M, fr, tag, w, h, d):
    F.storage_box(kit, M, fr, tag, w, h, d)


# ================================================================================== Bedroom 3
# PLAN FEET. Since the nineteenth round (2026-12-10; spec items V19-SOUTH-11, -18, -20, -21, -22, -24, -25) every
# number of Bedroom 3, its bay and its closet is SCENE feet on the built plan (x west -> east, y up, z rear ->
# street), as sheet A2.1 of sizes/latestDesign.pdf draws the room and bl/rev19/south.py builds its walls, bay,
# windows, doors and vault. bl/warp.py must leave these pieces alone: everything build_bed3() and _bed3_closet() make
# hangs under a root Empty (B3_ROOT, B3_CLOSET_ROOT, at the SCENE origin); the warp skips objects that have a parent.
#
# The room as built: inside x 0.225 .. 15.085, z 42.055 .. 52.055 (14'-10 3/8" x 10'-0").
#   west wall    solid (the window W10 is closed); the bed's head stands on it
#   north wall   z 41.639 .. 42.055, with the bath door D05 (x 5.808 .. 8.142; its leaf opens into the bath) and the
#                closet's opening D06 (x 9.627 .. 14.293; two bypass panels inside the wall, both parked at the east)
#   east wall    the room door D03 at its north end (z 42.389 .. 45.055; its leaf stands open along the north
#                wall, x 12.446 .. 15.033, z 42.436 .. 42.551)
#   street side  z 52.055: open to the bay over the room's whole width, under a header at 7.60 (the set of
#                09 DEC 2026, sizes/lastEdition.pdf: no wall stands beside the bay)
#   bay          inside outline (0.225, 52.055), (4.655, 53.555), (10.655, 53.555), (15.085, 52.055): 1'-6" deep,
#                a front of 6'-0" and two canted walls that start on the room's street corners; a fixed unit 5'-0"
#                wide in the middle of the front and a casement 3'-0" wide in the middle of each cant, from a
#                2'-0" sill to a 7'-0" head, with stone sills (top 2.011); a flat ceiling at 7.60
#   ceiling      a vault: 8.000 on the west and east walls, 11.096 on the ridge x 7.655 (B3_VAULT)
#   closet       inside x 8.835 .. 15.085, z 39.347 .. 41.639 (6'-3" x 2'-3 1/2"), behind D06
# What stands on the floor is what the sheet draws: the bed and the two nightstands, at the drawn sizes and places
# (the desk and its chair are gone, and what stood on the desk with them), and in the bay the built-in window seat.
# Rug, art, plant, shades and lights are not drawn; they stay and are moved to suit.
from ..revision_spec import V19_WALLS, V19_WING_CENTRE_X  # noqa: E402  (the bay's walls; the wing's centre line,
#                                                             x 7.655: bay, vault ridge)

B3_ROOT = 'TG bedroom 3 root'
B3_CLOSET_ROOT = 'TG bedroom 3 closet root'
B3_X, B3_Z = V19_ROOMS['bedroom3']['x'], V19_ROOMS['bedroom3']['z']     # inside faces: west, east; north, street
B3_VAULT = (B3_X[0], V19_WING_CENTRE_X, B3_X[1], 8.0, 11.096)      # the vault's underside: F.vault_y's arguments after x
B3_OFF = 0.06                                      # the bed stands this far off the west wall (the baseboard)
B3_BED = (7.25, 5.5)                               # the bed as drawn: its foot 7'-3" from the west wall, 5'-6" wide,
B3_BED_Z = (44.073, 49.573)                        # 2'-0 3/16" from the north wall, 2'-5 13/16" from the bay's mouth
B3_NIGHT = dict(w=2.0, d=1.667, h=1.78, off=0.01)  # nightstands as drawn: 2'-0" wide, 1'-8" deep, against the west wall:
#                                                    the north one in the corner (z 42.055 .. 44.055), the south one at
#                                                    the bed's south edge (z 49.573 .. 51.573); 1/8 in clear of wall and bed
B3_DUVET_TUCK = (1.97, 0.50)                       # the nightstands stand 0.10 ft from the bed's frame, so the duvet
#                                                    cannot hang there: from its head end to x 1.97 (the nightstands'
#                                                    fronts with their knobs end at 1.917) its sides are tucked in
#                                                    beside the mattress; they hang in full from x 2.47 on
B3_RUG = (3.134, 11.506, 42.637, 51.009)           # 8.372 ft square, centred on the bed's axis (z 46.823)
B3_ART_Z = 48.638                                  # the canvas on the east wall: the middle of the wall between the
#                                                    frame of D03 (z 45.222) and the bay's mouth (z 52.055)
B3_PLANT = (14.478, 51.4365)                       # the planter in the south-east corner (box x 13.888 .. 15.068, z 50.846 .. 52.027)
B3_PENDANT = (V19_WING_CENTRE_X, 47.291, 8.35)     # the ring pendant: its place under the ridge, the ring's height
B3_SLOPE_CANS = ((3.568, 11.669), (44.338, 49.741))    # four cans in the vault's slopes: x of the west and the east
#                                                    pair, z of the north and the south pair (2.283 / 2.314 from the walls)
B3_BAY_X, B3_BAY_Z = V19_ROOMS['bay']['x'], V19_ROOMS['bay']['z']       # the mouth x 0.225 .. 15.085; z 52.055 .. 53.555
B3_BAY_FRONT_X = tuple(V19_WALLS[f'bay_cant_{k}']['inside'][1][0] for k in ('west', 'east'))    # the bay's front
#                                                    between its inside corners, x 4.655 .. 10.655
B3_BAY_CAN = (V19_WING_CENTRE_X, 53.03)            # the can in the middle of the bay's ceiling (7.60), which runs
#                                                    from the header's street face z 52.505 to the front wall
B3_SEAT = dict(top=1.5, top_t=0.075, nose=0.03)    # the window seat: top at 1'-6"; the oak top's thickness and its
#                                                    nosing into the room
# The bay's three roller shades hang inside the window openings (the centre unit's 5'-0", the casements' 3'-0")
# under the head liners (underside 6.921). The reveals are only 0.075 ft deep (the units' frames are 0.30 deep on
# the walls' centre lines), so a cassette stands with its back on the frame and 0.045 ft proud of the wall's face.
# `side` = what a cassette clears at each jamb liner (0.079 wide); `drop` = the fabric below the cassette. The
# three shades are staged ROLLED UP (ruling B of
# Part 0 section 0.8): 1/2 in of fabric shows and the hem bar hangs directly under the cassette (cassette 6.701 ..
# 6.921, fabric 6.661 .. 6.701, hem bar 6.601 .. 6.661), so that the street sees the centre unit's 3 x 3 lites.
B3_SHADE = dict(depth=0.12, reveal=0.075, head=6.921, liner=0.079, side=0.02, drop=0.04)
B3_CLOSET = V19_ROOMS['bed3_closet']['x'] + V19_ROOMS['bed3_closet']['z']    # inside faces: west, east; north, south
B3_CLOSET_LIGHT = (12.188, 40.493)                 # the closet's disk light


def _adopt(ctx, before, root_name, coll):
    """Hang every object made since `before` (a set of object names) under a root Empty `root_name` linked to
    collection `coll`, so that bl/warp.py leaves a room written in plan feet where it is written: the warp skips
    objects that have a parent and objects named 'TG ...'. The root stands at the SCENE origin, so no object moves."""
    root = bpy.data.objects.new(root_name, None)
    ctx.coll(coll).objects.link(root)
    n = 0
    for ob in bpy.data.objects:
        if ob.name not in before and ob is not root and ob.parent is None:
            ob.parent = root
            n += 1
    return n


def _bay_outline(nose=0.0):
    """Plan polygon of the bay's inside outline, from the mouth's west corner (the room's south-west corner) round
    the front to its east corner; with `nose` the mouth's edge stands that far in front of the room's street face
    (the seat top's nosing)."""
    (m0, m1), (z0, z1), (f0, f1) = B3_BAY_X, B3_BAY_Z, B3_BAY_FRONT_X
    poly = [(m0, z0), (f0, z1), (f1, z1), (m1, z0)]
    if nose:
        poly = [(m0, z0 - nose)] + poly + [(m1, z0 - nose)]
    return poly


def build_bed3(ctx, kit, M):
    before = set(bpy.data.objects.keys())
    kit.use('bed3')
    wall = B3_X[0]
    zc = (B3_BED_Z[0] + B3_BED_Z[1]) / 2
    # bed: headboard on the west wall; frame and headboard fill the drawn outline x 0.225 .. 7.475,
    # z 44.073 .. 49.573. The mattress is the 5.0 x 6.67 it was and the bedding lies on the frame as it did (the
    # duvet 2 in past the frame's foot and sides, the throw 3 5/16 in past its sides), except beside the two
    # nightstands, which the sheet draws tight against the bed: there the duvet's sides are tucked in beside the
    # mattress (B3_DUVET_TUCK). The headboard stays low, as it was under the window that is closed now: no euro
    # shams; the standards lie back against the headboard and the sage lumbar leans on them
    fb = Frame(wall + B3_OFF, zc, WEST)
    info = F.bed(kit, M, fb, 'B3 bed', 'low_linen', 5.0, 6.67, upholstery=M['linen_grey'], bedding=dict(
        duvet=M['linen_white'], throw=M['knit_oat'], throw_len=1.7,
        duvet_tuck=(B3_DUVET_TUCK[0] - (wall + B3_OFF), B3_DUVET_TUCK[1]),
        pillows=[('std', M['linen_white'], 2, 34, 2.45, 1.6, 0.46),
                 ('lumbar', M['linen_sage'], 1, 52, 2.2, 1.05, 0.38)]))
    if (abs(B3_OFF + info['rail_z1'] - B3_BED[0]) > 0.005 or abs(info['hb_w'] - B3_BED[1]) > 0.005
            or abs(info['hb_w'] - (B3_BED_Z[1] - B3_BED_Z[0])) > 0.005):
        raise ValueError(f"Bedroom 3's bed is not the drawn 7'-3\" x 5'-6\": foot {B3_OFF + info['rail_z1']:.3f} ft "
                         f"from the west wall, headboard {info['hb_w']:.3f} ft wide (bedrooms_furniture.BED_STYLES)")
    # nightstands + lamps: the drawn 2'-0" x 1'-8" less 1/8 in on the side that meets the wall or the bed and at
    # the back; each lamp on the middle of the drawn outline
    ns = B3_NIGHT
    w, d = ns['w'] - ns['off'], ns['d'] - ns['off']
    for side, z0, z1 in (('n', B3_Z[0] + ns['off'], B3_Z[0] + ns['w']),
                         ('s', B3_BED_Z[1] + ns['off'], B3_BED_Z[1] + ns['w'])):
        fr = Frame(wall + ns['off'], (z0 + z1) / 2, WEST)
        h = F.nightstand(kit, M, fr, f'B3 nightstand {side}', 'lacquer', w, ns['h'], d)
        F.table_lamp(kit, M, Frame(wall + ns['d'] / 2, z1 - ns['w'] / 2, WEST, h), f'B3 lamp {side}', 'stoneware', 0.92,
                     LIGHTS['B3']['lamp'], LIGHTS['B3']['bulb'])
    F.rug(kit, 'B3 rug', *B3_RUG, K.rug_material(
        'Z_bedrooms_rug_lattice', ['#cdc3b1', '#e8e1d4', '#ece6da'], 3.2, 'lattice'))
    # sansevieria in the room's south-east corner, in front of the east end of the bay's window seat
    F.snake_plant(kit, M, Frame(B3_PLANT[0], B3_PLANT[1], 0.9), 'B3 plant', 'stoneware_dark', 0.42, 1.2, 13, 8)
    # colour-field painting on the east wall, centred between the room door's frame and the bay's mouth (it hung
    # over the desk; it keeps its name)
    F.canvas_art(kit, Frame(B3_X[1], B3_ART_Z, EAST), 'B3 art desk', 3.0, 2.25, K.art_fields(900, 680, 7), y_c=4.85)
    # (no art on the west wall where the window W10 was, and none on the north wall between the two doors)
    _bay_window_seat(ctx, kit, M)
    # lighting: LED ring pendant from the ridge + 4 cans in the vault's slopes + a can in the bay's ceiling
    kit.use('bed3_lights')
    px, pz, py = B3_PENDANT
    F.ring_pendant(kit, M, px, pz, py, 'B3', 1.25, LIGHTS['B3']['ring'], vault=B3_VAULT)
    for x in B3_SLOPE_CANS[0]:
        for z in B3_SLOPE_CANS[1]:
            F.slope_can(kit, x, z, LIGHTS['B3']['slope'], lens=LIGHTS['B3']['lens'], vault=B3_VAULT)
    kit.can(B3_BAY_CAN[0], B3_BAY_CAN[1], ceil=7.6, watts=LIGHTS['B3']['bay'], lens=LIGHTS['B3']['lens'])
    _adopt(ctx, before, B3_ROOT, 'zone_bedrooms_bed3')
    return info


def _bay_window_seat(ctx, kit, M):
    """The bay's built-in window seat (V19-SOUTH-21) and its three roller shades.
    Seat: a white body on the bay's inside outline, its front on the room's street face (z 52.055) from the west
    wall to the east wall (14'-10 3/8"; 1'-6" deep at the front's 6'-0", running out to nothing at the room's two
    corners), and an oak top with its upper face at 1'-6", nosed 3/8 in into the room. No cushion, no pillows. It
    stands on the deck bl/rev19/south.py lays in the bay (top 0.000, the house floor's level, since
    bl/revisions.floor_seam levels Bedroom 3's street-side slab); the room's baseboard runs across its front (the
    kit's board `Plinth block — Bedroom 3 bay seat front`). The windows' stone sills (underside 1.936) are 0.436 ft
    above the top."""
    kit.use('bed3_bay')
    fr0 = Frame(0, 0, 0)
    st = B3_SEAT
    y1 = st['top'] - st['top_t']
    kit.prism('B3 seat body', fr0, (0, 0, 0), _bay_outline(), 0.0, y1, 'paint_trim')
    kit.prism('B3 seat top', fr0, (0, 0, 0), _bay_outline(st['nose']), y1, st['top'], 'white_oak_veneer', bevel=0.012, seg=2)
    # roller shades: one in each of the three openings, under its head, rolled up (see B3_SHADE)
    sh = B3_SHADE
    off = sh['depth'] + 0.02 - sh['reveal']              # F.roller_shade's origin, in front of the wall's inside face
    y_head, clear = sh['head'], sh['liner'] + sh['side']
    c0, c1 = V19_WINDOWS['W09']['range']                 # the centre unit's opening in the front wall
    F.roller_shade(kit, M, Frame((c0 + c1) / 2, B3_BAY_Z[1] - off, SOUTH), 'B3 bay shade c', c1 - c0 - 2 * clear,
                   y_head, sh['drop'], sh['depth'])
    for key in ('west', 'east'):
        (ax, az), (bx, bz) = V19_WINDOWS['W09']['cants'][key]['opening']     # along the cant's inside face
        ln = math.hypot(bx - ax, bz - az)
        nx, nz = (bz - az) / ln, -(bx - ax) / ln         # square to the cant, into the room (toward the north)
        if nz > 0:
            nx, nz = -nx, -nz
        rot = math.atan2(nx, nz)                         # the yaw whose local +z is that direction
        fr = Frame((ax + bx) / 2, (az + bz) / 2, rot)
        x, _, z = fr.p(0.0, 0.0, off)
        F.roller_shade(kit, M, Frame(x, z, rot), f'B3 bay shade {key[0]}', ln - 2 * clear, y_head, sh['drop'],
                       sh['depth'])


def _bed3_closet(ctx, kit, M):
    """Bedroom 3's closet (V19-SOUTH-11), plan feet: a reach-in closet 6'-3" x 2'-3 1/2" (inside x 8.835 .. 15.085,
    z 39.347 .. 41.639) behind the two bypass panels of D06 (opening x 9.627 .. 14.293 in the wall z 41.639 ..
    42.055; the panels stand inside the wall, parked at the east, so the west 1'-11 3/8" stands open:
    bl/rev19/south.py builds them). Its fit-out is what the closet held before, fitted to the reach-in depth: every
    unit stands against the back wall (z 39.347) and faces the room, and nothing is deeper than 1.6 ft, so 0.69 ft
    stay free in front. West to east:
      * the double-hang bay under a shelf (shirts and a jacket over folded trousers), in the open part of the
        doorway and behind the wall west of it;
      * the drawer and shelf tower;
      * the full-length mirror in its slim black frame on the back wall, behind the parked panels;
      * the open shelf tower with boxes and shoes at the east end.
    The disk light on the ceiling. Everything hangs under B3_CLOSET_ROOT (the warp leaves it alone).
    The back wall's baseboard runs only in the two open bays (under the rods and under the mirror):
    bl/rev19/south.py reads where these units stand against the wall at the floor and leaves the board out there."""
    before = set(bpy.data.objects.keys())
    kit.use('bed3_closet')
    mel = M['melamine']
    cx0, cx1, zb, zf = B3_CLOSET
    d = 1.60                                    # the units' depth off the back wall
    side = 0.065                                # the end units stand clear of the side walls' baseboards
    z0, z1 = zb + 0.02, zb + d
    hx0, hx1 = cx0 + side, cx0 + side + 2.0     # the double-hang bay
    tx0, tx1 = hx1, hx1 + 1.50                  # the drawer and shelf tower
    ex0, ex1 = cx1 - side - 1.48, cx1 - side    # the open shelf tower
    mx0, mx1 = tx1 + 0.12, ex0 - 0.10           # the mirror between the two towers
    # ---- the double-hang bay: an end panel on the west, the tower's side on the east, a shelf over the rods
    kit.wbox('C3 hang side', hx0, hx0 + 0.06, 0.0, 6.81, z0, z1, mel, 0.006, 1)
    kit.wbox('C3 hang shelf', hx0 + 0.06, hx1, 6.75, 6.81, zb + 0.002, z1, mel, 0.005, 1)
    zr = zb + 1.0                               # the rods' axis, 12 in off the back wall
    for y in (6.58, 3.48):
        F.closet_rod(kit, f'C3 {y:.2f}', hx0 + 0.06, hx1, zr, y, 'x')
    S, T, J = F.SHIRTS, F.TROUSERS, F.JACKETS
    # packed from the east end, which stands in the open part of the doorway; fronts face east, toward the room
    F.hanger_row(kit, M, hx0 + 0.06, hx1, zr, 6.58, 'C3 upper', 'x', seed=6, start='a1', front=1, floor_y=3.7,
                 items=[('shirt', S[0]), ('stripe', S[0]), ('shirt', S[4]), ('jacket', J[2]), ('shirt', S[2]), ('shirt', S[6])])
    F.hanger_row(kit, M, hx0 + 0.06, hx1, zr, 3.48, 'C3 lower', 'x', seed=9, start='a1', front=1, floor_y=0.3,
                 items=[('trousers', T[i]) for i in (1, 3, 0, 5, 2, 4, 1)])
    # ---- the tower: three drawers, shelves above; fronts to the room
    kit.wbox('C3 plinth', tx0 + 0.05, tx1 - 0.05, 0.0, 0.15, z0, z1 - 0.08, 'paint_black', 0.0)
    kit.wbox('C3 back', tx0, tx1, 0.15, 7.42, zb + 0.002, z0, mel, 0.0)
    for x in (tx0, tx1 - 0.06):
        kit.wbox('C3 side', x, x + 0.06, 0.15, 7.42, z0, z1, mel, 0.006, 1)
    kit.wbox('C3 top', tx0, tx1, 7.42, 7.5, zb + 0.002, z1, mel, 0.006, 1)
    kit.wbox('C3 drawer deck', tx0 + 0.06, tx1 - 0.06, 0.15, 0.175, z0, z1 - 0.06, mel, 0.0)
    for i in range(3):
        y = 0.18 + i * 0.66
        kit.wbox(f'C3 drawer {i}', tx0 + 0.075, tx1 - 0.075, y, y + 0.62, z1 - 0.06, z1, mel, 0.008, 2)
        kit.wbox(f'C3 drawer pull {i}', tx0 + 0.42, tx1 - 0.42, y + 0.5, y + 0.53, z1, z1 + 0.03, 'black_metal', 0.005, 1)
    for i, y in enumerate((2.2, 3.35, 4.5, 5.65, 6.75)):
        kit.wbox(f'C3 shelf {i}', tx0 + 0.06, tx1 - 0.06, y, y + 0.06, z0, z1 - 0.02, mel, 0.005, 1)
    xc, zc = (tx0 + tx1) / 2, zb + 0.86
    F.folded_stack(kit, M, Frame(xc, zc, 0.0, 2.26), 'C3 stack a', 3, 1.0, 0.95, 0.2, 1)
    F.folded_stack(kit, M, Frame(xc, zc, 0.0, 3.41), 'C3 stack b', 4, 1.0, 0.95, 0.17, 4)
    _basket(kit, M, Frame(xc, zc + 0.05, 0.0, 4.56), 'C3 basket', 1.0, 0.7, 1.05)
    F.folded_stack(kit, M, Frame(xc, zc, 0.0, 5.71), 'C3 stack c', 2, 1.0, 0.95, 0.22, 6)
    # ---- full-length mirror on the back wall between the two towers: slim matte-black frame (like the other
    # mirrors in the house) so it reads as a mirror, not as a doorway into another room
    my0, my1, fw, fd = 1.0, 6.65, 0.06, 0.08
    kit.wbox('C3 mirror', mx0 + fw - 0.01, mx1 - fw + 0.01, my0 + fw - 0.01, my1 - fw + 0.01, zb, zb + fd - 0.025,
             'mirror', 0.0)
    for nm, a, b, c, e in (('top', mx0, mx1, my1 - fw, my1), ('bottom', mx0, mx1, my0, my0 + fw),
                           ('W', mx0, mx0 + fw, my0 + fw, my1 - fw), ('E', mx1 - fw, mx1, my0 + fw, my1 - fw)):
        kit.wbox(f'C3 mirror frame {nm}', a, b, c, e, zb, zb + fd, 'black_metal', 0.008, 2)
    # ---- the east tower: open shelves
    ez1 = zb + 1.32
    kit.wbox('C3 east back', ex0, ex1, 0.0, 7.0, zb + 0.002, z0, mel, 0.0)
    for x in (ex0, ex1 - 0.06):
        kit.wbox('C3 east side', x, x + 0.06, 0.0, 7.0, z0, ez1, mel, 0.006, 1)
    for i, y in enumerate((0.0, 1.3, 2.6, 3.9, 5.2, 6.5)):
        kit.wbox(f'C3 east shelf {i}', ex0 + 0.06, ex1 - 0.06, y, y + (0.15 if i == 0 else 0.06), z0, ez1 - 0.02, mel, 0.005, 1)
    exc, ezc = (ex0 + ex1) / 2, zb + 0.70
    F.folded_stack(kit, M, Frame(exc, ezc, 0.0, 1.36), 'C3 east stack a', 3, 0.85, 0.75, 0.2, 3)
    F.folded_stack(kit, M, Frame(exc, ezc, 0.0, 2.66), 'C3 east stack b', 2, 0.85, 0.75, 0.24, 7)
    _basket(kit, M, Frame(exc, ezc, 0.0, 3.96), 'C3 east box', 0.95, 0.65, 0.8)
    _shoes(kit, M, exc, ezc + 0.05, 0.15)
    F.disk_light(kit, B3_CLOSET_LIGHT[0], B3_CLOSET_LIGHT[1], 'C3', 8.0, 0.32, LIGHTS['C3']['disk'])
    # nothing may leave the closet or stand in the doorway's wall
    bpy.context.view_layer.update()
    from ..revisions import bbox
    bs = [bbox(o) for o in ctx.coll('zone_bedrooms_bed3_closet').all_objects if o.type == 'MESH']
    lo_x, hi_x = min(b[0] for b in bs), max(b[1] for b in bs)
    lo_z, hi_z = min(b[4] for b in bs), max(b[5] for b in bs)
    if lo_x < cx0 - 1e-4 or hi_x > cx1 + 1e-4 or lo_z < zb - 1e-4 or hi_z > zf - 0.2:
        raise RuntimeError(f"Bedroom 3's closet fit-out leaves its room: x {lo_x:.3f} .. {hi_x:.3f}, z {lo_z:.3f} .. "
                           f'{hi_z:.3f} in x {cx0} .. {cx1}, z {zb} .. {zf}')
    _adopt(ctx, before, B3_CLOSET_ROOT, 'zone_bedrooms_bed3_closet')


def _shoes(kit, M, x, z, y):
    """Two pairs of shoes side by side on a shelf whose middle is (x, z), toes to the room (south)."""
    tan = K.principled('Z_bedrooms_leather_tan', '#9a6a3e', 0.45)
    canvas = K.principled('Z_bedrooms_canvas_white', '#ecebe6', 0.8)
    for i, (dx, m) in enumerate(((-0.34, tan), (0.30, canvas))):
        for s in (-0.12, 0.12):
            kit.soft(f'C3 shoe {i}{s > 0}', Frame(x + dx + s, z, 0.0), (0, y + 0.13, 0), (0.33, 0.26, 0.9), m, 0.09, 3, 1)


# ================================================================================== Bedroom 4
# PLAN FEET. Since the nineteenth round (2026-12-10; spec items V19-SOUTH-07, -10) every number of Bedroom 4 and its
# closet is SCENE feet on the built plan, as sheet A2.1 of sizes/latestDesign.pdf draws "(N) BEDROOM #2 / OFFICE"
# and bl/rev19/south.py and foyer.py build its walls, window and doors. bl/warp.py must leave the room alone:
# everything build_bed4() makes hangs under a root Empty (B4_ROOT, at the SCENE origin).
#
# The room as built: inside x 0.225 .. 15.085, z 28.722 .. 36.222 (14'-10 3/8" x 7'-6"), flat ceiling at 8.0
# (bl/revisions.bedroom4_flat, which also hangs the pendant built here under that ceiling).
#   north-east   the laundry closet (3'-0" x 3'-0") stands in the corner: its west wall's room face is x 11.725, its
#                south wall's room face z 32.139 (the slim print and the peg rail on those two faces are built
#                after the warp by bed4_closet_faces)
#   west wall    the window W12: opening z 30.222 .. 35.222, y 1.0 .. 7.0 (two casements over a fixed lite)
#   east wall    the room door D04 at its south end (z 33.264 .. 35.930; the leaf stands open along the south
#                wall, x 12.446 .. 15.033, z 35.768 .. 35.883)
#   south wall   z 36.222 .. 36.639, with the closet's opening D16 (x 9.627 .. 14.293; two bypass panels inside the
#                wall, both parked at the east)
#   closet       inside x 8.835 .. 15.085, z 36.639 .. 38.930 (6'-3" x 2'-3 1/2")
# What stands on the floor is what the sheet draws: one desk 6'-0" x 3'-0" in the room and its chair on the desk's
# north side, the sitter facing south. The bed, its nightstand and the wall desk are gone. Rug, desk things, print,
# shade and pendant are not drawn; they stay and are moved to suit.
B4_ROOT = 'TG bedroom 4 root'
B4_X, B4_Z = V19_ROOMS['bedroom4']['x'], V19_ROOMS['bedroom4']['z']     # inside faces: west, east; north, south
B4_DESK = (3.957, 9.957, 31.746, 34.746)           # the desk top as drawn: 6'-0" x 3'-0", 3'-8 13/16" from the west
#                                                    wall, 3'-0 5/16" from the north wall
B4_DESK_H = 2.48                                   # its top surface
B4_CHAIR = (5.987, 7.927, 30.337, 32.030)          # the chair's outline as drawn (1'-11 5/16" x 1'-8 5/16"): centred
#                                                    on the desk, its front 3 3/8 in under the desk's north edge
B4_RUG = (3.152, 10.763, 29.862, 35.222)           # 7.61 x 5.36, centred under desk and chair together
B4_PENDANT = (6.957, 33.246)                       # over the desk's centre
B4_PRINT_X = 9.925                                 # the brush print on the north wall, where it hangs
B4_W12 = V19_WINDOWS['W12']['range']               # the west window's wall opening, z 30.222 .. 35.222
# W12's roller shade hangs inside the opening under the head liner (underside 6.921), between the jamb liners
# (0.079 wide). The reveal is only 0.075 ft deep (the unit's frame is 0.30 deep on the wall's centre line), so the
# cassette stands with its back on the frame (x 0.150) and 0.085 ft proud of the wall's face.
B4_SHADE = dict(depth=0.16, frame_x=0.150, head=6.921, liner=0.079, side=0.02, drop=0.45)
B4_CLOSET = V19_ROOMS['bed4_closet']['x'] + V19_ROOMS['bed4_closet']['z']    # inside faces: west, east; north, south
B4_CLOSET_SHELF = (6.25, 6.33, 37.501, 38.916)     # the closet's shelf: y0, y1, z0, z1 (it follows the back wall)
B4_CLOSET_ROD = (5.88, 37.733)                     # its hanging rod's axis: y, z
B4_CLOSET_HANG = (9.0, 11.4)                       # the clothes on the rod: x0, x1 (the open part of D16 is x 9.627 ..
#                                                    11.577; the row is packed from its east end)
B4_CLOSET_BOXES = ((9.975, 1.05, 0.72, 1.05), (11.075, 0.95, 0.62, 0.95))   # two storage boxes on the floor under
#                                                    them: centre x, width, height, depth; backs 0.03 off the baseboard


def _concept(f, v):
    """Concept coordinate that the piecewise-linear relayout map `f` carries to the new-plan value v."""
    ps = f.pairs
    if v <= ps[0][1]:
        return ps[0][0] + (v - ps[0][1])
    if v >= ps[-1][1]:
        return ps[-1][0] + (v - ps[-1][1])
    for (a0, b0), (a1, b1) in zip(ps, ps[1:]):
        if b0 <= v <= b1:
            return a0 + (v - b0) / (b1 - b0) * (a1 - a0)


def build_bed4(ctx, kit, M):
    before = set(bpy.data.objects.keys())
    kit.use('bed4')
    dx0, dx1, dz0, dz1 = B4_DESK
    xc = (dx0 + dx1) / 2
    # the desk as drawn, in the room: white-oak top on black steel sled legs, as the wall desk was. Its front (the
    # drawer line) is the north side, where the chair stands; the sitter looks south, across the desk
    fd = Frame(xc, dz1, SOUTH)                  # origin on the desk's south edge, local +z north, local +x west
    F.desk(kit, M, fd, 'B4 desk', dx1 - dx0, dz1 - dz0, B4_DESK_H, 'sled')
    # the desk chair as drawn: a white-oak armchair with a rounded back and short arms, the sage seat pad and the
    # 18 in seat of the side chair it replaces, built to the drawn outline
    cx0, cx1, cz0, cz1 = B4_CHAIR
    F.desk_armchair(kit, M, Frame((cx0 + cx1) / 2, (cz0 + cz1) / 2, NORTH), 'B4 chair', M['linen_sage'],
                    w=cx1 - cx0, d=cz1 - cz0)
    # ivory heathered flat-weave with a woven warm-grey border so it reads as an area rug, not carpet: under the
    # desk and the chair, all four of the chair's legs on it. The border's two bands run 0.30 and 0.52 ft inside
    # the rug's four edges
    F.rug(kit, 'B4 rug', *B4_RUG, K.rug_material(
        'Z_bedrooms_rug_heather', ['#d3cdc2', '#e0dbd1', '#e9e5dc'], 60.0, 'heather',
        border=((B4_RUG[1] - B4_RUG[0]) / 2, (B4_RUG[3] - B4_RUG[2]) / 2, '#8a877e', ((0.3, 0.42), (0.52, 0.55)))))
    # on the desk, along its south edge, each piece at least 0.15 ft inside the top: the lamp at the west end, the
    # potted plant between, the books at the east end
    F.table_lamp(kit, M, Frame(dx0 + 0.60, dz1 - 0.60, 0.0, B4_DESK_H), 'B4 desk lamp', 'stoneware', 0.72,
                 LIGHTS['B4']['desk'], LIGHTS['B4']['bulb'])
    succ, _ = K.import_asset(kit, 'potted_plant_04', '1k')
    succ.location = ((xc + 0.40) * FT, -(dz1 - 0.58) * FT, B4_DESK_H * FT)
    succ.rotation_euler.z = 0.7
    F.book_stack(kit, M, Frame(dx1 - 0.78, dz1 - 0.66, PI / 2 + 0.1, B4_DESK_H), 'B4 desk books',
                 [(0.8, 1.05, 0.08, 'cover_sage'), (0.72, 0.98, 0.07, 'cover_white')])
    # the brush print on the north wall, where it hangs
    F.framed_print(kit, Frame(B4_PRINT_X, B4_Z[0], NORTH), 'B4 print', 1.7, 2.2, K.art_brush(560, 720, 21), 0.28, 5.05)
    # W12's roller shade, partly lowered (see B4_SHADE)
    sh = B4_SHADE
    w0, w1 = B4_W12
    F.roller_shade(kit, M, Frame(sh['frame_x'] + sh['depth'] + 0.02, (w0 + w1) / 2, WEST), 'B4 W12 shade',
                   w1 - w0 - 2 * (sh['liner'] + sh['side']), sh['head'], sh['drop'], sh['depth'])
    # (the closet's bypass panels and their pull are built with the wall, bl/rev19/south.py)
    # reach-in closet behind D16: a shelf wall to wall along the back and a round hanging rod under it, also wall
    # to wall, with a flange cup on each side wall
    kit.use('bed4_closet')
    qx0, qx1, _qz0, _qz1 = B4_CLOSET
    sy0, sy1, sz0, sz1 = B4_CLOSET_SHELF
    kit.wbox('B4 closet shelf', qx0 + 0.011, qx1 - 0.011, sy0, sy1, sz0, sz1, M['melamine'], 0.006, 1)
    ry, rz = B4_CLOSET_ROD
    kit.ctx.cylinder('B4 closet rail', ((qx0 + qx1) / 2, ry, rz), 0.03, qx1 - qx0, 'chrome', kit.cname, verts=24, axis='X')
    for x in (qx0 + 0.012, qx1 - 0.012):
        kit.ctx.cylinder('B4 closet rail cup', (x, ry, rz), 0.065, 0.024, 'chrome', kit.cname, verts=24, axis='X')
    # what the open west half of D16 shows (both panels are parked at the east, as drawn, so that half stands open
    # onto the closet): a short row of shirts and two jackets on the rod, fronts to the east, and two linen storage
    # boxes on the floor under them, their pull tabs to the room. Makes of Bedroom 3's closet. Nothing stands
    # behind the parked panels
    S, J = F.SHIRTS, F.JACKETS
    F.hanger_row(kit, M, B4_CLOSET_HANG[0], B4_CLOSET_HANG[1], rz, ry, 'B4 closet hang', 'x', seed=5, rod_r=0.03,
                 start='a1', front=1, items=[('shirt', S[0]), ('stripe', S[0]), ('shirt', S[3]), ('jacket', J[1]),
                                             ('shirt', S[4]), ('shirt', S[6]), ('jacket', J[0]), ('shirt', S[1])])
    back = _qz1 - 0.052 - 0.03                  # in front of the back wall's baseboard (0.052 proud)
    for i, (bx, bw, bh, bd) in enumerate(B4_CLOSET_BOXES):
        _basket(kit, M, Frame(bx, back - bd / 2, SOUTH), f'B4 closet basket {"ab"[i]}', bw, bh, bd)
    # lighting: the opal globe over the desk's centre, under the room's flat ceiling: the canopy at 8.0, the globe's
    # top 0.35 below it (where bl/revisions.bedroom4_flat hangs a pendant of this name; it finds this one in place)
    kit.use('bed4_lights')
    F.globe_pendant(kit, M, B4_PENDANT[0], B4_PENDANT[1], 7.995 - 0.35 - 0.45, 'B4', 0.45, LIGHTS['B4']['globe'],
                    LIGHTS['B4']['globe_w'], vault=(B4_X[0], (B4_X[0] + B4_X[1]) / 2, B4_X[1], 8.0, 8.0))
    _adopt(ctx, before, B4_ROOT, 'zone_bedrooms_bed4')
    return None


def bed4_closet_faces(ctx):
    """Bedroom 4's side of the laundry closet's two walls. Called by bl/revisions.laundry_fit_out AFTER the warp
    (the walls exist only then), so everything here is in built-plan feet, from revision_spec:

    * west wall (its bedroom face, x 11.725): a slim black-framed line print, where it has hung since the fourth
      round;
    * south wall (the pocket between the closet and the door D04): an oak peg rail with black pegs and a canvas
      tote, the usual thing behind a bedroom door, on the wall's bedroom face as the nineteenth round builds it
      (z 32.139, V19-SOUTH-08). Nothing reaches into the door's swing (south of z 33.26)."""
    from ..revision_spec import V19_WALLS
    kit = K.Kit(ctx)
    kit.use('bed4')
    M = F.mats()
    xw = V19_WALLS['laundry_west']['box'][0]            # the west wall's bedroom face (11.725)
    zs = V19_WALLS['laundry_south']['box'][5]           # the south wall's bedroom face (32.139)
    out = {}
    # ---- slim print: it stays where it hangs (the fourth round centred it on the wall as it then was, 0.2 south)
    zc = (LAUNDRY_CLEAR[2] + LAUNDRY_CLEAR[3] + LAUNDRY_WALL_T) / 2 + 0.2      # 30.517
    F.framed_print(kit, Frame(xw, zc, EAST), 'B4 print slim', 0.9, 1.85, K.art_line(380, 780, 5), 0.2, 5.0)
    out['print'] = {'z': round(zc, 3), 'frame w x h': (round(0.9 + 0.4 + 0.12, 2), round(1.85 + 0.4 + 0.12, 2))}
    # ---- peg rail on the south face
    x0, x1 = xw, LAUNDRY_CLEAR[1]                       # the face runs from the corner to the room's east wall
    fr = Frame((x0 + x1) / 2 - 0.15, zs, NORTH)         # local +x east, +z south (out of the wall)
    yr, rail_w, rail_h, rail_t = 5.55, 2.5, 0.3, 0.07
    kit.box('B4 peg rail', fr, (0, yr, rail_t / 2), (rail_w, rail_h, rail_t), 'white_oak_veneer', 0.012, 2)
    pegs = [-0.9, -0.3, 0.3, 0.9]
    for i, lx in enumerate(pegs):
        kit.cyl(f'B4 peg rail peg {i}', fr, (lx, yr, rail_t + 0.10), 0.028, 0.20, 'black_metal', 20, axis='Z')
        kit.cyl(f'B4 peg rail peg {i} cap', fr, (lx, yr, rail_t + 0.205), 0.045, 0.025, 'black_metal', 24, axis='Z')
    # canvas tote on the second peg: body hanging on two straps that loop over the peg
    lx, zb = pegs[1], rail_t + 0.105                    # the bag hangs under the peg's middle
    bw, bh, bd = 1.0, 1.1, 0.13
    top = yr - 0.62
    kit.soft('B4 peg rail tote', fr, (lx, top - bh / 2, zb), (bw, bh, bd), M['linen_sage'], 0.035, 3, 1, wrinkle=0.004)
    for k, dz in enumerate((-0.045, 0.045)):
        pts = []
        for j in range(13):
            a = math.pi * j / 12                        # over the peg: from the west attachment round to the east one
            pts.append(fr.p(lx - 0.27 * math.cos(a), top - 0.02 + (yr + 0.03 - top + 0.02) * math.sin(a) ** 0.6, zb + dz))
        v, f = K.tube_geo(pts, 0.018, 8)
        kit.mesh(f'B4 peg rail tote strap {k}', v, f, M['leather'], smooth=True)
    out['peg rail'] = {'x': [round(fr.p(-rail_w / 2, 0, 0)[0], 3), round(fr.p(rail_w / 2, 0, 0)[0], 3)], 'y': yr}
    return out


# ================================================================================== entry point
def _tri_count(coll):
    dg = bpy.context.evaluated_depsgraph_get()
    tris = 0
    for ob in coll.all_objects:
        if ob.type != 'MESH':
            continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        ev.to_mesh_clear()
    return tris


def build(ctx):
    t0 = time.time()
    kit = K.Kit(ctx)
    M = F.mats()
    build_bed2(ctx, kit, M)
    build_bed3(ctx, kit, M)
    _bed3_closet(ctx, kit, M)
    build_bed4(ctx, kit, M)
    bpy.context.view_layer.update()
    root = ctx.coll('zone_bedrooms')
    per_room = {c.name.replace('zone_bedrooms_', ''): len(c.all_objects) for c in root.children}
    res = {'objects': len(root.all_objects), 'lights': kit.lights, 'triangles': _tri_count(root),
           'per_collection': per_room, 'seconds': round(time.time() - t0, 1)}
    ctx.stats['bedrooms'] = res
    return res
