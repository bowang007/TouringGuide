"""Zone `baths`: primary ensuite (A0), shared bath (A1) and Bedroom 3 bath (A3).

Design:
  * primary (baths_primary.py) - laid out on the owner's hand-marked plan (sizes/newOptionB.jpg, tenth round; v9
    bath) and styled after the owner's image (styles/primary bathroom wall style.jpg): stacked stone on the north
    (vanity) wall with the floating solid-oak slab, oak-framed mirrors, a timber beam and enamel lamps; an open
    linen niche and the toilet on the east wall; a white-tiled 5 x 3 ft shower in the south-west corner and a
    compact freestanding tub in the south-east corner; every other wall white; grey stone floor; brushed
    nickel. Unlike the shared bath and suite3's shower (with what else build_suite3() builds) it is fitted
    out AFTER the warp, in plan feet (baths_primary.build_room, called by bl/revisions.primary_bath_fit_out),
    as suite3's re-arranged pieces are since the sixteenth round; build_primary() below only makes its
    collection.
  * shared (baths_shared.py) - the owner's restyle: rustic-oak wood-look tile feature wall with a lit
    niche behind the WC, warm Spanish-cream stone-look porcelain, light-oak vanity with a travertine
    trough basin, backlit mirror, limestone-look floor; the alcove tub keeps its glass screen.
  * suite3 - compact curbless shower with a fixed walk-in panel (ceiling stay keeps the A3 camera
    clear) and a furred wet wall with a recessed LED niche over the valve, wall-hung WC, black
    fluted feature wall behind the small floating walnut vanity (undermount basin) and pill
    mirror. Since the sixteenth round (v16) the fluted wall is the north wall, with the vanity and
    the mirror on the door's axis, and the WC hangs on the east wall in the corner beside the door
    (baths_suite3.py); until then the fluted wall and the vanity were on the east wall and the WC
    on the north wall. build_suite3() below builds the shower and what else stayed; the
    re-arranged pieces are built AFTER the warp, in plan feet (baths_suite3.build_room, called by
    bl/revisions.bedroom3_bath_fit_out).
  * suite3's plain wall tile is the zone material Z_baths_porcelain (baths_kit.porcelain_material):
    honed vein-cut limestone-look 24x48 porcelain (1077 W McKinley language, DESIGN.md).

The shared bath and suite3's shower follow the anchors in scene_classification / layout_revision (shared WC
centreline z=24.8 on the west wall; suite3 shower at the west end); suite3's vanity (north wall), WC (east
wall) and door follow the owner's sixteenth round (bl/revision_spec.py, BED3_BATH_*); the primary bath follows
the owner's hand-marked plan (bl/revision_spec.py, BATH_* / PRIMARY_BATH_*).
"""
import time

import bpy

from .. import lighting
from . import baths_kit as K

ZONE = 'zone_baths'
T = 0.065            # tile skin thickness (covers the 0.055ft painted skirting of the shell)
POR = 'tile_wall_porcelain'
WAVE = 'tile_wave_white'
WAL = 'walnut_slab'
CEIL = 7.999


def _colls(ctx):
    ctx.coll(ZONE)
    for c in ('primary', 'shared', 'suite3', 'lights'):
        ctx.coll(f'{ZONE}_{c}', ZONE)


def _bounds(ctx, mid):
    return next(r['bounds_ft'] for r in ctx.meas['rooms'] if r['id'] == mid)


# --------------------------------------------------------------------------- vanity helper
def floating_vanity(ctx, f, coll, name, v0, v1, depth, y_bot, top_mat, fronts, top_y=2.80, top_t=0.125,
                    holes=()):
    """Floating walnut vanity in wall frame f. fronts: list of (v0, v1, y0, y1) drawer/door fronts.
    holes: list of (uc, vc, a, b) undermount cut-outs in the top. Returns the top object."""
    y_top0 = top_y - top_t
    fu1 = depth - 0.02                 # front face of the fronts (top overhangs 1/4in)
    fu0 = fu1 - 0.06
    carcass = K.fbox(ctx, f, name + ' carcass', 0.0, fu0, v0, v1, y_bot, y_top0, WAL, coll, bevel=0.008)
    for i, (a, b, c, d) in enumerate(fronts):
        K.fbox(ctx, f, f'{name} front {i}', fu0, fu1, a, b, c, d, WAL, coll, bevel=0.006)
    # bevel AFTER the sink cut-outs: harden-normals then also covers the boolean's new edges
    # (otherwise smooth normals bleed across the triangulated top) and eases the cut-out rims
    top = K.fbox(ctx, f, name + ' top', 0.0, depth, v0, v1, y_top0, top_y, top_mat, coll)
    for j, (uc, vc, a, b) in enumerate(holes):
        cut = K.sink_cutter(ctx, f, coll, f'{name} cutter {j}', uc, vc, y_top0 - 0.1, top_y + 0.1, a, b, 5.5)
        K.bool_cut(top, cut)
        # the (hollow) cabinet makes room for the undermount bowl hanging below the top
        cav = K.sink_cutter(ctx, f, coll, f'{name} bowl cavity {j}', uc, vc, y_top0 - 0.6, y_top0 + 0.02,
                            a + 0.06, b + 0.06, 5.0)
        K.bool_cut(carcass, cav)
    ctx.add_bevel(top, 0.012, 3)
    # warm LED toe glow under the floating carcass (light only; the tape itself is tucked away)
    _toe_glow(ctx, f, coll, name, fu0 - 0.16, fu0 - 0.08, v0 + 0.08, v1 - 0.08, y_bot)
    return top


def _toe_glow(ctx, f, coll, name, u0, u1, v0, v1, y_bot):
    ob = K.fbox(ctx, f, name + ' toe glow', u0, u1, v0, v1, y_bot - 0.012, y_bot - 0.002, None, coll)
    ob.data.materials.append(lighting.emitter('vanity_glow', 3500, 6.0))
    ob.visible_camera = False
    return ob


# -------------------------------------------------------------------------------- suite 3
def build_suite3(ctx):
    """The Bedroom 3 bathroom's pieces that the sixteenth round (v16) left alone, on the concept plan: the west
    wall's tile round the shower window, the wet wall with its niche, the shower (floor, drain, glass, fittings) and
    the fan grille. The north, east and door walls' finishes, the vanity, the WC and what hangs beside them are
    built after the warp, in plan feet, by baths_suite3.build_room (bl/revisions.bedroom3_bath_fit_out)."""
    c = f'{ZONE}_suite3'
    X0, _, Z0, Z1 = _bounds(ctx, 'M09')         # (the east wall is finished by baths_suite3.build_room)
    FL = 0.10
    XW, ZN = X0 + T, Z0 + T
    SX = 3.23
    ZNF = ZN + 0.30                            # furred shower wet wall (3.6in) for the LED niche
    NX0, NX1, NY0, NY1 = 1.15, 2.35, 4.30, 5.25
    por = K.porcelain_material(ctx)

    # W11, the window in the shower (concept z 38.70..41.70): the owner's sixth-round opening, sill 3'-0" and head
    # 7'-6" (it was 5'-0" / 7'-0"); bl/revisions.bedroom3_bath_window reshapes wall, frame and pane to it
    from ..revision_spec import BED3_BATH_WIN_Y
    WY0, WY1 = BED3_BATH_WIN_Y
    K.skin(ctx, 'A3 tile west', 'x', X0, XW, Z0, Z1, FL, CEIL, por, c, holes=[(38.70, 41.70, WY0, WY1)])
    # shower back wall: furred wet wall with a recessed LED niche over the valve
    K.skin(ctx, 'A3 wetwall', 'z', Z0, ZNF, XW, SX, FL, CEIL, por, c, holes=[(NX0, NX1, NY0, NY1)])
    K.box(ctx, 'A3 niche back', NX0 + 0.001, NX1 - 0.001, NY0, NY1, Z0, ZN + 0.02, por, c)
    K.box(ctx, 'A3 niche sill', NX0 + 0.002, NX1 - 0.002, NY0 - 0.03, NY0 + 0.012, ZN + 0.02, ZNF + 0.004,
          'quartz_white', c, bevel=0.004)
    s = K.box(ctx, 'A3 niche led', NX0 + 0.02, NX1 - 0.02, NY1 - 0.022, NY1 - 0.004, ZNF - 0.14, ZNF - 0.03, None, c)
    s.data.materials.append(lighting.emitter('niche_led', 3500, 16.0))
    K.bottle(ctx, c, 'A3 niche bottle 1', 1.58, NY0 + 0.012, ZN + 0.17, r=0.075, h=0.5)
    K.bottle(ctx, c, 'A3 niche bottle 2', 1.90, NY0 + 0.012, ZN + 0.17, r=0.075, h=0.5,
             mat=K.matte_material('bottle_white', (0.80, 0.79, 0.76), 0.5))
    # (v16: the north wall's dry part, the east wall and the door wall are finished by baths_suite3.build_room)
    # W11 sits inside the shower: tiled reveal returns on the jambs and a quartz sill over the frame's inner rail.
    # (The sill's name must read as a fitted piece to bl/warp.py: as 'A3 window stool' it was moved like a loose
    # stool and stood 0.18 ft south of the opening.)
    K.box(ctx, 'A3 window return sill', 0.08, XW + 0.012, WY0, WY0 + 0.09, 38.70, 41.70, 'quartz_white', c, bevel=0.006)
    for z0, z1 in ((38.70, 38.735), (41.665, 41.70)):
        K.box(ctx, 'A3 window return', 0.08, XW, WY0 + 0.09, WY1, z0, z1, por, c)

    # --- curbless shower: mosaic floor, walk-in fixed panel, black trim -------------------
    K.box(ctx, 'A3 shower floor', X0, SX, FL, FL + 0.015, Z0, Z1, 'tile_shower_floor', c)
    sy = FL + 0.015
    K.linear_drain(ctx, c, 'A3 drain', 'z', ZNF + 0.15, 42.45, XW + 0.18, sy)
    gx = SX - 0.016
    K.glass_panel(ctx, c, 'A3 glass', (gx, ZNF + 0.006), (gx, 40.40), sy + 0.02, 6.75)
    K.u_channel(ctx, c, 'A3 channel', (gx, ZNF + 0.004), (gx, 40.40), sy)
    for yy in (1.1, 5.9):
        K.clamp(ctx, c, 'A3 wall clamp', gx, yy, ZNF + 0.07, 'z')
    K.clamp(ctx, c, 'A3 post clamp', gx, 6.72, 40.30, 'z', size=(0.10, 0.08, 0.07))
    ctx.cylinder('A3 ceiling stay', (gx, (6.76 + 8.0) / 2, 40.30), 0.025, 8.0 - 6.76, K.BLACK, c, verts=24)
    ctx.cylinder('A3 ceiling stay rose', (gx, 7.99, 40.30), 0.055, 0.02, K.BLACK, c, verts=24)
    fnf = K.Frame(0.0, ZNF, 0.0, 1.0)          # furred shower wall: u = z - ZNF, v = x
    K.valve_trim(ctx, fnf, c, 'A3 valve', 1.75, 3.65)
    K.rain_head_wall(ctx, fnf, c, 'A3 rain', 1.75, 6.72, arm=1.1, dia=0.70)

    K.exhaust_grille(ctx, c, 'A3 exhaust', 4.4, 41.4)
    return None


# --------------------------------------------------------------------------------- lights
# The baths are lit almost entirely by their own fixtures (one frosted window each, none in the shared
# bath). render_panos white-balances every pano for daylight (9000K + tint), under which a 4000K can
# renders deep orange (measured wall r/g ~1.45, b/g ~0.6). 6000K cans and mirrors give the clean cream
# white of the reference baths (wall r/g ~1.1, b/g ~0.8); the LED accents stay warmer (3500K).
CAN_K = 6000
CANS = [                                                            # (primary: baths_primary._ceiling, after the warp)
        (13.4, 23.6), (13.4, 27.9),                                 # shared
        (1.75, 39.2), (5.45, 40.35)]                                # suite 3 (shower can over the rain head)


def build_lights(ctx):
    for x, z in CANS:
        lighting.can(ctx, x, z, coll=f'{ZONE}_lights', watts=9.0, kelvin=CAN_K)
    return len(CANS)


# ---------------------------------------------------------------------------------- stats
def _stats(ctx):
    dg = bpy.context.evaluated_depsgraph_get()
    n_obj, tris = 0, 0
    for ob in ctx.coll(ZONE).all_objects:
        n_obj += 1
        if ob.type not in ('MESH', 'CURVE'):
            continue
        ev = ob.evaluated_get(dg)
        try:
            me = ev.to_mesh()
        except RuntimeError:
            continue
        if me is not None:
            me.calc_loop_triangles()
            tris += len(me.loop_triangles)
            ev.to_mesh_clear()
    return n_obj, tris


def build(ctx):
    from .baths_primary import build_primary       # lazy: the room modules import this module's helpers
    from .baths_shared import build_shared
    t0 = time.time()
    _colls(ctx)
    build_primary(ctx)
    build_shared(ctx)
    build_suite3(ctx)
    out = {'cans': build_lights(ctx)}
    for room in ('primary', 'shared', 'suite3'):
        out[room] = len(ctx.coll(f'{ZONE}_{room}').all_objects)
    bpy.context.view_layer.update()
    n, tris = _stats(ctx)
    out.update(objects=n, triangles=tris, seconds=round(time.time() - t0, 1))
    return out
