"""Living zone: the living room at the rear of the open plan (runs inside Blender).

Seventh round (2026-11-21), the owner: "Seal off the fireplace so that we could put sofa on the fireplace side, and
put a TV on the other side of the wall so that we could watch TV." The fireplace that stood in front of the east
wall (stone mass, firebox, flames, the walnut hearth ledge and everything on it) is no longer built. The wall behind
it was never cut: it is the plain painted wall with its baseboard. Since then the sofa stands on the east wall and
the television on the west wall opposite it. (From that round to the eighteenth the room followed sheet SKA002: a
round table at each end of the sofa, the armchair to the north-west, a white-oak console under the television.)

Nineteenth round (2026-12-10), the owner: "make it same to what is shown in the pdf". The room is furnished as
sheet A2.1 of sizes/latestDesign.pdf (08 DEC 2026) draws it; every drawn piece stands at its drawn size and place
(spec items V19-GREAT-24 to -28; lights -29). What the sheet does not draw stays and moves to suit (rug, canvas,
tree, pillows, throw, the things on the tables); the television console and the second side table, which the
sheet does not draw, are not built any more.

PLAN FEET. Unlike the zones written on the concept plan, every number here is SCENE feet on the architect's plan
(x west->east, y up, z rear->street), measured on the built model. bl/warp.py must therefore leave the room alone:
everything hangs under one root Empty (ROOT, at the SCENE origin). The warp skips objects named 'TG ...' and objects
that have a parent, so nothing here is moved or reshaped.

Room as built: west wall face x 22.528 (the Bedroom 2 divider, z 0.225..15.151; the hall opens south of it), east
wall face x 39.195, rear wall face z 0.225, ceiling 8.0, open to the dining area in the south.
  rear wall   the blank door D14, frame x 23.695..26.695 (its leaf stands open into the room along the west jamb,
              x 23.86..23.99, z 0.225..2.892); the fixed windows W03 x 26.945..31.945 and W04 x 32.528..37.528,
              floor to 6.667, glass over a white slatted panel from y 1.25
  east wall   the high slider W05, z 0.368..6.368, sill 4.667, head 6.667; solid from z 6.368 to 17.314, with the
              chimney breast 4 in proud of it over z 11.642..16.642 (face x 38.862)
(The openings and the breast are built after the warp by bl/rev19/great.py.)

Layout:
  sofa        three seats, x 35.769..38.726, z 3.194..10.611 (2'-11 1/2" x 7'-5"), 5 5/8 in off the east wall,
              faces west; arms 4 1/2 in; seat and back cushions divided at z 5.791 and z 8.014. The tall pillows
              lie at its north end, a low lumbar and the throw at its south end (the throw hangs over the south
              arm: the side table stands 1 1/2 in off the north one)
  side table  one, square, 2'-0", x 36.559..38.559, z 1.069..3.069, in the corner north of the sofa; the table
              lamp stands on its centre (37.559, 2.069)
  art         canvas z 7.005..11.005, y 3.55..5.95 on the east wall, centred between the high window's south jamb
              (6.368) and the breast (11.642)
  rug         round, r 4.6, centre (33.59, 6.383): it keeps its offset from the coffee table
  coffee tbl  round, 3'-0" across, centre (33.490, 6.983), top 15 9/16 in (it stands on the rug)
  armchair    barrel chair, 2'-8" across, centre (33.555, 2.363), turned 45 degrees: its back to the north-east,
              its seat open to the south-west; its back comes to 9 1/2 in from the rear wall, in front of W04
  television  on the west wall, the panel 5'-2 1/2" wide (a 71 in picture), z 4.306..9.514, centre y 3.885,
              screen face x 22.681; nothing under it
  tree        money tree, 4.6 ft, in the fluted planter at (23.7, 11.1): on the west wall south of the
              television, 1'-11" north of where it stood, clear of the west dining chair (back x 25.415)
  lights      the 3 x 3 grid of 4 in cans as before (CANS_X / CANS_Z, in line with the dining area's cans) and
              three cans over the sofa side on the old wall-wash column, on the grid's rows (SOFA_CANS): one even
              4 x 3 field; the lamp on the side table
Kept clear (build() measures them on the built meshes): 0.78 ft between the sofa and the coffee table and 9.46 ft
between the coffee table and the television wall, as drawn; 1.03 ft between the sofa's south end and the breast;
0.8 ft between the armchair's back and the rear wall. build() also lists the tour stops of data/sweeps.json that
stand closer than 1.2 ft to a piece of furniture (the stops are placed again by the data stage) and what crosses a
line from a sofa seat to the screen.

Helpers: living_geo (mesh primitives), living_furniture (sofa, armchair, tables, lamps, throw, rug),
living_media (television, console), living_decor (art, planter + tree, vases).
"""
import json
import math
import os
import time

import bpy
import numpy as np

from .. import lighting
from ..common import DATA_DIR, FT, place
from . import living_decor as DEC
from . import living_furniture as F
from . import living_geo as G
from . import living_media as M

COLL = 'zone_living'
LIGHTS = 'zone_living_lights'
ROOT = 'TG living root'

# ---- the room as built (plan feet); the openings are those of the nineteenth round (bl/revision_spec.py,
# V19_DOORS['D14'], V19_WINDOWS['W03' / 'W04' / 'W05'], V19_ROOMS['chimney_breast'])
WEST_X, EAST_X = 22.528, 39.195
REAR_Z = 0.225
WEST_WALL_END_Z = 15.151
EAST_WINDOW = (0.368, 6.368)                         # W05, the high slider: z extent; sill 4.667, head 6.667
EAST_SILL = 4.667
REAR_GLASS = ((26.945, 31.945), (32.528, 37.528))    # W03, W04: x extents of the two fixed units
REAR_DOOR = (23.695, 26.695)                         # D14: x extent of the frame
BREAST_Z = (11.642, 16.642)                          # the chimney breast on the east wall, face x 38.862

# ---- layout: the drawn pieces at their drawn outlines (spec_great.md, V19-GREAT-24 to -28)
RUG_T = 0.045
SOFA = dict(x0=35.769, x1=38.726, z0=3.194, z1=10.611, arm=0.375, seats=3)     # 2'-11 1/2" x 7'-5", arms 4 1/2 in
SIDE = dict(x0=36.559, x1=38.559, z0=1.069, z1=3.069)                           # the one side table, 2'-0" square
SIDE_H = 1.85
LAMP_SHADE_R = 0.45
TABLE = dict(x=33.490, z=6.983, r=1.5, top=1.25)     # coffee table, 3'-0" across; top 1.25 above the rug = y 1.295
RUG = dict(x=TABLE['x'] + 0.1, z=TABLE['z'] - 0.6, r=4.6)        # (33.59, 6.383): its old offset from the table
CHAIR = dict(x=33.555, z=2.363, face=(-1.0, 1.0), across=2.68)   # barrel chair, 2'-8", open to the south-west
TV = dict(z0=4.306, z1=9.514, yc=3.885)              # the panel over its bezel: 5'-2 1/2" wide, centre z 6.910
ART_Z, ART_Y = (7.005, 11.005), (3.55, 5.95)         # centred between W05's south jamb and the breast
TREE = (23.7, 11.1)                                  # on the west wall south of the television
TREE_ROT = math.radians(215.0)                       # the crown's fuller side toward the room
TREE_H = 4.6
CANS_X = (25.338, 29.184, 33.030)                    # the concept's 26.2 / 30.2 / 34.2 on the plan (kitchen zone's too)
CANS_Z = (2.969, 7.517, 12.064)                      # the concept's 3.0 / 7.6 / 12.2
# The concept's wall-wash column x 38.45, on the grid's three rows: with the 3 x 3 grid the ceiling carries one
# even 4 x 3 field of cans (two cans here left the north-east corner of the field empty).
SOFA_CANS = ((37.116, 2.969), (37.116, 7.517), (37.116, 12.064))

EYE_Y = 3.6                                          # seated eye height for the sightline check
STOP_CLEAR = 1.2


def _zone_points(coll, skip=('can ', 'living rug')):
    """World vertices (plan feet: x, y, z) of the zone's meshes, per object name."""
    out = {}
    for o in coll.all_objects:
        if o.type != 'MESH' or o.name.startswith(skip) or not len(o.data.vertices):
            continue
        co = np.empty(len(o.data.vertices) * 3, np.float32)
        o.data.vertices.foreach_get('co', co)
        mw = np.array(o.matrix_world)
        w = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
        out[o.name] = np.stack([w[:, 0] / FT, w[:, 2] / FT, -w[:, 1] / FT], 1)
    return out


def _checks(coll, tv):
    """Clearances of the layout in plan feet, from the built meshes; `notes` lists what does not hold."""
    notes = []
    pts = _zone_points(coll)
    res = {}
    # nothing pokes through a wall or stands in front of the rear glass line
    for name, p in pts.items():
        if p[:, 0].min() < WEST_X - 0.01 or p[:, 0].max() > EAST_X + 0.01 or p[:, 2].min() < REAR_Z - 0.01:
            notes.append(f'{name} leaves the room: x {p[:, 0].min():.2f}..{p[:, 0].max():.2f}, z min {p[:, 2].min():.2f}')
    low = {n: p[(p[:, 1] > 0.1) & (p[:, 1] < 6.5)] for n, p in pts.items()}
    low = {n: p for n, p in low.items() if len(p)}

    def box(prefixes):
        q = np.concatenate([p for n, p in pts.items() if n.startswith(prefixes)])
        return [float(q[:, 0].min()), float(q[:, 0].max()), float(q[:, 2].min()), float(q[:, 2].max())]

    r3 = lambda b: [round(v, 3) for v in b]                             # noqa: E731
    table_w = TABLE['x'] - TABLE['r']
    res['coffee_table_to_tv_wall_ft'] = round(table_w - WEST_X, 2)
    res['sofa_to_coffee_table_ft'] = round(SOFA['x0'] - (TABLE['x'] + TABLE['r']), 2)
    # the frame of the sofa (no cushion, pillow or throw) against its drawn outline
    frame = box(('sofa plinth', 'sofa base', 'sofa arm', 'sofa back'))
    back = box(('sofa back',))
    res['sofa_frame_xz'] = r3(frame)
    want = [SOFA['x0'], SOFA['x1'], SOFA['z0'], SOFA['z1']]
    if max(abs(a - b) for a, b in zip(frame, want)) > 0.02 or back[1] > SOFA['x1'] + 0.02:
        notes.append(f'sofa frame {r3(frame)} is not the drawn outline {want}')
    res['sofa_to_breast_ft'] = round(BREAST_Z[0] - frame[3], 2)
    side = box(('side table',))
    res['side_table_xz'] = r3(side)
    res['sofa_to_side_table_ft'] = round(frame[2] - side[3], 3)
    chair = box(('chair ',))                                             # 'chair pillow' too
    res['armchair_xz'] = r3(chair)
    res['armchair_centre'] = [round((chair[0] + chair[1]) / 2, 3), round((chair[2] + chair[3]) / 2, 3)]
    res['armchair_to_rear_wall_ft'] = round(chair[2] - REAR_Z, 2)
    res['armchair_to_side_table_ft'] = round(side[0] - chair[1], 2)
    res['armchair_to_coffee_table_ft'] = round(math.hypot(TABLE['x'] - CHAIR['x'], TABLE['z'] - CHAIR['z'])
                                               - TABLE['r'] - CHAIR['across'] / 2, 2)
    res['armchair_before_rear_glass_x'] = [[round(max(a, chair[0]), 2), round(min(b, chair[1]), 2)] for a, b in REAR_GLASS
                                           if min(b, chair[1]) > max(a, chair[0])]
    crown = box(('pachira',))
    res['tree_xz'] = r3(crown)
    res['tree_to_hall_corner_ft'] = round(WEST_WALL_END_Z - crown[3], 2)
    res['tree_to_tv_ft'] = round(crown[2] - tv['z1'], 2)
    # the sofa stands under the high east window: nothing on it may rise into the glass (0.1 ft above the sill)
    under = [p[p[:, 2] < EAST_WINDOW[1]] for n, p in pts.items() if n.startswith(('sofa', 'pillow'))]
    top = max(float(p[:, 1].max()) for p in under if len(p))
    res['sofa_top_under_window_ft'] = round(top, 2)
    if top > EAST_SILL + 0.1:
        notes.append(f'sofa reaches y {top:.2f} under the east window (glass from {EAST_SILL + 0.1:.2f})')
    # sightlines: from the three seats on the sofa to the screen's corners and centre, against everything below them
    seat_x = SOFA['x1'] - 1.6
    axis = (SOFA['z0'] + SOFA['z1']) / 2
    half = (SOFA['z1'] - SOFA['z0']) / 2 - SOFA['arm']
    tvc = (tv['z0'] + tv['z1']) / 2
    hw = (tv['z1'] - tv['z0']) / 2 - 0.02
    targets = [(tv['face_x'], y, tvc + s * hw) for y in (tv['y0'] + 0.04, (tv['y0'] + tv['y1']) / 2, tv['y1'] - 0.02)
               for s in (-1, 0, 1)]
    blocked = set()
    for sz in (axis - half + 0.75, axis, axis + half - 0.75):
        eye = np.array([seat_x, EYE_Y, sz])
        for tgt in targets:
            d = np.array(tgt) - eye
            for n, p in low.items():
                if n.startswith(('living tv', 'sofa', 'pillow')):
                    continue
                t = (p[:, 0] - eye[0]) / d[0]                    # where the object's vertices sit along the line
                m = (t > 0.02) & (t < 0.98)
                if not m.any():
                    continue
                dz = np.abs(p[m, 2] - (eye[2] + t[m] * d[2]))
                above = p[m, 1] - (eye[1] + t[m] * d[1])
                if ((dz < 0.15) & (above > 0.0)).any():
                    blocked.add(n)
    res['tv_sightline_blocked_by'] = sorted(blocked)
    if blocked:
        notes.append('television sightline crossed by ' + ', '.join(sorted(blocked)))
    # the tour's stops (plan feet) against the furniture
    path = os.path.join(DATA_DIR, 'sweeps.json')
    stops = {}
    if os.path.exists(path):
        for s in json.load(open(path)).get('sweeps', []):
            x, _, z = s['p']
            if WEST_X < x < EAST_X and REAR_Z < z < 17.0:
                d, who = min((float(np.min(np.hypot(p[:, 0] - x, p[:, 2] - z))), n) for n, p in low.items())
                stops[s['id']] = round(d, 2)
                if d < STOP_CLEAR:
                    notes.append(f"stop {s['id']} ({x:.2f}, {z:.2f}): {d:.2f} ft to {who}")
    res['stop_clearance_ft'] = stops
    return res, notes


def build(ctx):
    t0 = time.time()
    coll = ctx.coll(COLL)
    ctx.coll(LIGHTS, COLL)
    root = G.group(ctx, ROOT)                    # at the SCENE origin: see the module docstring

    # ---------------------------------------------------------------- rug
    F.rug(ctx, RUG['x'], RUG['z'], RUG['r'], t=RUG_T)

    # ---------------------------------------------------------------- sofa + soft goods
    # (the sofa is built facing +x and turned half round: its local +z end is the north end, its local x = 0 the
    # back at SOFA['x1']). The tall pillows lie at the north end; the lumbar and the throw at the south end, where
    # the throw can hang over the arm (the side table stands 1 1/2 in off the north arm).
    sg = G.group(ctx, 'living sofa')
    L, D = SOFA['z1'] - SOFA['z0'], SOFA['x1'] - SOFA['x0']
    F.sofa(ctx, sg, L=L, D=D, arm_t=SOFA['arm'], n_seat=SOFA['seats'])
    inner = L / 2 - SOFA['arm']
    F.sofa_pillow(ctx, sg, 1.62, inner - 0.95, 1.72, 'fabric_mustard', tilt_deg=18, yaw=math.radians(-10), name='pillow ochre N', chop=0.1)
    F.sofa_pillow(ctx, sg, 1.55, inner - 2.45, 1.8, 'fabric_linen_white', tilt_deg=16, yaw=math.radians(5), name='pillow cream N', chop=0.08)
    F.sofa_pillow(ctx, sg, 1.5, -inner + 1.95, 1.9, 'fabric_linen_white', tilt_deg=14, thick=0.42, name='pillow lumbar S', h=1.0)
    F.throw_over_arm(ctx, sg, L=L, D=D, side=-1, ta=SOFA['arm'], x_range=(1.25, 2.75))
    place(sg, SOFA['x1'], 0, (SOFA['z0'] + SOFA['z1']) / 2, math.pi)

    # ---------------------------------------------------------------- the side table + its lamp
    sx, sz = (SIDE['x0'] + SIDE['x1']) / 2, (SIDE['z0'] + SIDE['z1']) / 2
    stg = G.group(ctx, 'living side table')
    F.side_table_square(ctx, stg, w=SIDE['x1'] - SIDE['x0'], h=SIDE_H)
    F.table_lamp(ctx, stg, (sx, sz), SIDE_H, LIGHTS, shade_r=LAMP_SHADE_R)
    place(stg, sx, 0, sz, 0)

    # ---------------------------------------------------------------- coffee table + styling
    tg = G.group(ctx, 'living coffee table')
    ty = TABLE['top'] + RUG_T
    F.coffee_table(ctx, tg, r=TABLE['r'], top_y=ty, base_y=RUG_T)
    F.book(ctx, tg, -0.2, ty, 0.4, 1.0, 1.3, 0.12, F.BOOK_COLORS[0], yaw=0.05, name='book 1')
    F.book(ctx, tg, -0.17, ty + 0.12, 0.37, 0.85, 1.12, 0.1, F.BOOK_COLORS[3], yaw=-0.12, name='book 2')
    F.book(ctx, tg, -0.15, ty + 0.22, 0.35, 0.7, 0.95, 0.08, F.BOOK_COLORS[1], yaw=0.2, name='book 3')
    place(tg, TABLE['x'], 0, TABLE['z'], 0)
    DEC.vase(ctx, 'ceramic_vase_02', TABLE['x'] + 0.3, ty, TABLE['z'] - 0.6, 0.82, rot=0.6)
    bowl_prof = [(0.0, 0.0), (0.18, 0.0), (0.32, 0.06), (0.42, 0.17), (0.40, 0.18), (0.30, 0.09), (0.0, 0.05)]
    v, f = G.lathe([(r, y + ty + 0.30) for r, y in bowl_prof], n=48, cap_bottom=False)
    G.obj(ctx, 'living bowl', G.translate(v, TABLE['x'] - 0.15, 0, TABLE['z'] + 0.35), f, F.mat_ceramic_white(), COLL)

    # ---------------------------------------------------------------- armchair
    # turned 45 degrees: its back to the north-east, its seat open to the south-west. The turn is in the meshes
    # (F.barrel_chair's yaw), the group itself is not turned: the chair's plan box is then square, 2'-8" across,
    # and centred on the drawn centre.
    cg = G.group(ctx, 'living armchair')
    yaw = G.facing(*CHAIR['face'])
    k = CHAIR['across'] / 2.4                            # the chair first built was 2.4 ft across
    F.barrel_chair(ctx, cg, R_out=CHAIR['across'] / 2, yaw=yaw)
    (px, _, pz), = G.rot_y([(-0.38 * k, 0.0, 0.0)], yaw)  # the pillow leans in the back of the seat
    F.sofa_pillow(ctx, cg, px, pz, 1.45, 'fabric_mustard', tilt_deg=22, seat_top=1.46, thick=0.4, yaw=yaw,
                  name='chair pillow', h=0.95)
    place(cg, CHAIR['x'], 0, CHAIR['z'], 0)

    # ---------------------------------------------------------------- television on the west wall
    # (sheet A2.1 draws nothing under it: the white-oak console of the seventh round and what stood on it are gone)
    mg = G.group(ctx, 'living media wall')
    tv = M.tv(ctx, mg, WEST_X, (TV['z0'] + TV['z1']) / 2, TV['yc'], width_ft=TV['z1'] - TV['z0'])

    # ---------------------------------------------------------------- art over the sofa
    DEC.wall_art(ctx, EAST_X, ART_Z[0], ART_Z[1], ART_Y[0], ART_Y[1], face=-1)

    # ---------------------------------------------------------------- tree on the west wall
    DEC.planter_with_tree(ctx, TREE[0], TREE[1], rot=TREE_ROT, tree_h_ft=TREE_H)

    # ---------------------------------------------------------------- lights
    n_cans = 0
    for x in CANS_X:
        for z in CANS_Z:
            lighting.can(ctx, x, z, coll=LIGHTS)
            n_cans += 1
    for x, z in SOFA_CANS:
        lighting.can(ctx, x, z, coll=LIGHTS, beam_deg=55.0)
        n_cans += 1

    # ---------------------------------------------------------------- one root, so the warp leaves the room alone
    for o in list(coll.all_objects):
        if o is not root and o.parent is None:
            o.parent = root

    # ---------------------------------------------------------------- checks
    bpy.context.view_layer.update()
    tris = 0
    nobj = 0
    for o in coll.all_objects:
        nobj += 1
        if o.type == 'MESH':
            tris += sum(len(p.vertices) - 2 for p in o.data.polygons)
    clear, notes = _checks(coll, tv)
    clear['tv'] = {'z': [round(tv['z0'], 3), round(tv['z1'], 3)], 'y': [round(tv['y0'], 3), round(tv['y1'], 3)],
                   'picture_in': round(tv['diag_in'], 1)}
    ctx.stats['living'] = {'objects': nobj, 'base_tris': tris, 'cans': n_cans}
    return {'objects': nobj, 'base_tris': tris, 'cans': n_cans, 'clearances': clear, 'notes': notes[:16],
            'seconds': round(time.time() - t0, 1)}
