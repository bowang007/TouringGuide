"""Zone: kitchen + dining (the south half of the great room, x 22.528-39.195 on the architect's plan; the
kitchen z 21.06-31.058, the dining table north of the island). Camera stops K0-K4, D0, D1 (also seen from
H2, L2, L3).

Warm vintage-American kitchen from the owner's style images (styles/kitchen *.jpg), laid out as sheet A2.1 of
sizes/latestDesign.pdf draws it (nineteenth round): from the wall stub at the hall, a stainless-steel
French-door refrigerator in its bay, a tall unit with a built-in microwave, 3'-6" of counter, a 36in range
under a cream plaster hood, 3'-6" of counter; on the east wall a drawer base, the dishwasher, a fireclay apron
sink and brass bridge faucet under the arched kitchen window W08 (white casing, brass gooseneck sconces, cafe
curtains); cream painted shaker cabinets with unlacquered-brass pulls, glass-front uppers, walnut open shelves
on whitewashed brick tile, honed marble worktops 2'-0" deep; a white-oak island under an 8'-0" x 4'-0"
quartzite top with a 1'-0" seating overhang and four leather stools on its dining side, two brass-and-glass
bell pendants over it; a madder-red Persian runner in the work aisle. The dining table with its chairs and
lantern stands between the island and the living room (kitchen_dining_dining).

Two kinds of files build this zone. The kitchen's (kitchen_dining_kitchen, _window, _kitchen_decor, and the
lights, runner and cans below) are written in feet on the ARCHITECT'S plan; build() carries what they built
back onto the concept plan (kitchen_dining_geo.plan_to_concept) so that bl/warp.py returns every piece to its
number. The dining set's and the table centrepiece's (kitchen_dining_dining, _decor) are written in concept
feet and are built after that.

build(ctx) -> dict of counts / notes.
"""
import math
import time

import bpy

from .. import lighting
from . import kitchen_dining_decor as decor
from . import kitchen_dining_dining as dining
from . import kitchen_dining_kitchen as kitchen
from . import kitchen_dining_kitchen_decor as kitchen_decor
from . import kitchen_dining_lights as kd_lights
from . import kitchen_dining_mats as kd_mats
from . import kitchen_dining_window as window
from .kitchen_dining_geo import ZONE, Geo, plan_to_concept

# Recessed 4in cans (x, z), feet on the architect's plan. A can is named after these numbers.
CANS_KITCHEN = [
    (23.357, 27.191), (26.001, 27.191),    # walkway hall -> kitchen, in front of the refrigerator and the tall unit
    (35.145, 22.347), (35.145, 26.104),    # east aisle (island <-> sink run)
    (28.991, 29.218),                      # south counter under the uppers
    (35.445, 29.218),                      # south counter east of the range, on its middle
    (37.260, 29.218),                      # south-east counter / shelves
    (38.078, 23.830), (38.078, 28.279),    # over the sink run, flanking the window
]
# Open strip between the dining table and the island: one row, the two middle cans 9in clear of the dining
# skylight's well (x 29.111-32.611, z 16.392-19.892) on either side of it.
CANS_OPEN = [(25.338, 17.403), (28.195, 19.571), (33.528, 19.571), (37.035, 19.571)]
CAN_R = 2.0 / 12.0                         # a can's trim

# The rectangular dining table with eight chairs and its lantern: kitchen_dining_dining.build_rect().
DINING_RECT = True


def _tri_count(coll):
    dg = bpy.context.evaluated_depsgraph_get()
    tris, seen = 0, set()
    for ob in coll.all_objects:
        if ob.type != 'MESH':
            continue
        key = (ob.data.name, tuple(m.type for m in ob.modifiers))
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        tris += sum(len(p.vertices) - 2 for p in me.polygons)
        ev.to_mesh_clear()
        seen.add(key)
    return tris


# Island pendants (x, z) over the island's long centre line, 2'-8 3/8" apart about its middle; glass rim
# 3'-2" above the 36in worktop.
PENDANTS = ((28.346, 23.058), (31.044, 23.058))
PENDANT_BOTTOM = 6.15
# Persian runner in the work aisle, centred between the island and the south counter and on the island's length.
RUNNER = (25.849, 33.541, 25.822, 28.294)


def _pendants_and_runner(ctx, g):
    lc = g.sub('kd_lights')
    col = g.sub('kd pendant')
    for i, (x, z) in enumerate(PENDANTS):
        kd_lights.bell_pendant(g, f'kd island pendant {i}', x, z, PENDANT_BOTTOM, col, lc)
    x0, x1, z0, z1 = RUNNER
    L, W = (x1 - x0) * 12, (z1 - z0) * 12
    rug = g.box('kd aisle runner', x0, x1, 0.001, 0.034, z0, z1, kd_mats.rug_persian(L, W), coll=g.sub('kd decor'))
    g.bevel_mod(rug, 0.01, 2)


def _clearances(ctx, objs):
    """Clearances of the kitchen in feet on the architect's plan, from the constants and from the pieces just
    built (called before plan_to_concept, while they stand in plan feet). Returns (report, notes); `notes`
    lists what does not hold."""
    from .. import revision_spec as RS
    from ..common import FT
    K = kitchen
    notes, out = [], {}
    ix0, ix1, iz0, iz1 = K.ISLAND_TOP
    out['aisle_island_to_east_counter_ft'] = round(K.CT_FRONT_E - ix1, 3)
    out['aisle_island_to_south_counter_ft'] = round(K.CT_FRONT_S - iz1, 3)
    out['aisle_island_to_range_handle_ft'] = round(K.RANGE_HANDLE_Z - iz1, 3)
    out['aisle_island_to_refrigerator_handles_ft'] = round(K.TALL_FRONT - K.RF_PROUD - sum(K.RF_GRIP) - iz1, 3)
    out['island_west_end_to_hall_line_ft'] = round(ix0 - RS.V19_ROOMS['great_room']['x'][0], 3)
    body_n = iz0 + K.ISLAND_LIP_N
    out['stool_seats_to_island_body_ft'] = round(min(body_n - (z + K.STOOL_R) for _, z in K.STOOLS), 3)
    gaps = [b[0] - a[0] - 2 * K.STOOL_R for a, b in zip(K.STOOLS, K.STOOLS[1:])]
    out['stool_seats_apart_ft'] = [round(v, 3) for v in gaps]
    out['runner_to_island_ft'] = round(RUNNER[2] - iz1, 3)
    out['runner_to_south_counter_ft'] = round(K.CT_FRONT_S - RUNNER[3], 3)
    wx0, wx1, wz0, wz1 = RS.V19_SKYLIGHTS['W21']['well']
    hood_z = K.HOOD_FRONT - 0.13                                       # the hood moulding's front
    for x, z in CANS_KITCHEN + CANS_OPEN:
        d = math.hypot(max(wx0 - x, 0.0, x - wx1), max(wz0 - z, 0.0, z - wz1)) - CAN_R
        if d < 0.5:
            notes.append(f'can ({x}, {z}): its trim is {d:.2f} ft from the dining skylight well')
        if K.HOOD_X[0] - 0.13 - CAN_R < x < K.HOOD_X[1] + 0.13 + CAN_R and z > hood_z - CAN_R:
            notes.append(f'can ({x}, {z}) stands in the hood')
    for i, (x, z) in enumerate(PENDANTS):
        if not (ix0 + 1.0 < x < ix1 - 1.0 and abs(z - (iz0 + iz1) / 2) < 0.01):
            notes.append(f'pendant {i} at ({x}, {z}) is not over the island\'s centre line')
    out['pendants_about_island_middle_ft'] = [round(x - (ix0 + ix1) / 2, 3) for x, _ in PENDANTS]
    for key, want in (('aisle_island_to_east_counter_ft', 3.5), ('aisle_island_to_south_counter_ft', 4.0)):
        if abs(out[key] - want) > 0.005:
            notes.append(f'{key} is {out[key]}, the sheet has {want}')
    if out['aisle_island_to_range_handle_ft'] < 3.0 or out['aisle_island_to_refrigerator_handles_ft'] < 3.0:
        notes.append('less than 3 ft between the island and an appliance handle')
    if out['stool_seats_to_island_body_ft'] < 0.2 or min(gaps) < 0.25:
        notes.append('the stools touch the island body or each other')
    # nothing of the kitchen leaves the room: west of the wall stub's face, into the south wall, into the east
    # wall (the kitchen window's casing and the worktop reach the unit's frame in the reveal) or above the ceiling
    x_lo, z_hi = K.STUB_E - 0.002, K.WALL_S + 0.002
    for ob in objs:
        if ob.type != 'MESH' or not len(ob.data.vertices):
            continue
        mw = ob.matrix_world
        step = max(1, len(ob.data.vertices) // 400)
        pts = [mw @ ob.data.vertices[i].co for i in range(0, len(ob.data.vertices), step)]
        xs = [p.x / FT for p in pts]
        zs = [-p.y / FT for p in pts]
        ys = [p.z / FT for p in pts]
        x_hi = window.FRAME_X + 0.002 if ob.name in ('kd W08 casing panel', 'kd worktop') else K.WALL_E + 0.002
        if min(xs) < x_lo or max(xs) > x_hi or max(zs) > z_hi or max(ys) > K.CEIL + 0.002 or min(ys) < -0.002:
            notes.append(f'{ob.name} leaves the kitchen: x {min(xs):.3f}..{max(xs):.3f}, y {min(ys):.3f}..{max(ys):.3f}, '
                         f'z {min(zs):.3f}..{max(zs):.3f}')
    return out, notes


def build(ctx):
    t0 = time.time()
    g = Geo(ctx)
    res = {}
    # ------------------------------------------------ the kitchen's pieces, feet on the architect's plan
    before = {o.as_pointer() for o in bpy.data.objects}
    res['kitchen'] = kitchen.build(ctx, g)
    res['window'] = window.build(ctx, g)
    _pendants_and_runner(ctx, g)
    try:
        res['kitchen_decor'] = kitchen_decor.build(ctx, g)
    except Exception as e:                      # styling must never break the build
        import traceback
        traceback.print_exc()
        res['kitchen_decor_error'] = repr(e)
    lc = g.sub('kd_lights')
    cans = CANS_KITCHEN + CANS_OPEN
    for x, z in cans:
        lighting.can(ctx, x, z, coll=lc)
    res['cans'] = len(cans)
    bpy.context.view_layer.update()
    mine = [o for o in bpy.data.objects if o.as_pointer() not in before]
    res['clearance'], res['notes'] = _clearances(ctx, mine)
    res['to_concept'] = plan_to_concept(mine)
    # ------------------------------------------------ the dining set and its centrepiece, concept feet
    if DINING_RECT:
        res['dining'] = dining.build_rect(ctx, g)
    try:
        res['decor'] = decor.build(ctx, g, dining=False, herb=False)
    except Exception as e:                      # styling must never break the build
        import traceback
        traceback.print_exc()
        res['decor_error'] = repr(e)
    bpy.context.view_layer.update()
    root = ctx.coll(ZONE)
    res['objects'] = len([o for o in root.all_objects])
    res['triangles'] = _tri_count(root)
    try:                                        # CC0 attribution list (tools/render/ASSETS.md)
        from .. import assets
        assets.write_manifest()
    except Exception as e:
        res['manifest_error'] = repr(e)
    res['seconds'] = round(time.time() - t0, 1)
    ctx.stats['kitchen_dining'] = res
    return res
