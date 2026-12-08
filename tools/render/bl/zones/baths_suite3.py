"""Bedroom 3 bathroom (tour stop A3) of zone `baths`: the finishes and fixtures of the sixteenth round; see baths.py
for the shared helpers and for the pieces of the room that did not change.

Sixteenth round (2026-12-07, "v16"; DESIGN_V16), the owner: "I don't think it's a good idea to view the front suite
to see the toilet direct in that suite, I mean, bedroom 3, can you redesign that part?" The owner was shown three
drawn layouts and chose "A: vanity faces the door". The open door now shows the vanity and its mirror; the toilet
hangs in the corner beside the door, behind the wall. The same pieces, re-arranged inside the same room (numbers:
bl/revision_spec.py, the constants marked "v16"); the walls, the shower with its window, the floor, the ceiling,
the fan grille and the two cans stay:
  * north wall, east of the shower's wet wall - the black FLUTED porcelain, floor to ceiling, from the wet wall's
    return to the east wall's tile (it stood on the east wall); on it the floating walnut VANITY with its white
    quartz top, undermount basin, deck tap and warm toe glow, centred on the door's axis (x 4.880), the basin in
    the middle of the top (it stood 0.26 ft off the middle), the pill MIRROR over it on the same axis; the outlet
    east of the vanity; the TOWEL BAR with the bath towel east of the outlet; the two folded hand towels on the
    top's west end, their long side front to back, the soap on its east end by the wall, its pump pointing at
    the basin.
  * east wall - the room's plain light porcelain over the whole wall (the fluted tile left it); the wall-hung
    TOILET in the corner beside the door, facing the shower, its centre line 15 in from the door wall's tile, and
    its flush plate over it.
  * south (door) wall - the plain porcelain with its hole at the door, which is 2'-6" wide and stands further west
    (bl/revisions.bedroom3_bath_door changes the wall, the jambs, the casing and the leaf); the PAPER HOLDER east of
    the door, beside the toilet.
Unlike the pieces that stayed (baths.build_suite3, built on the concept plan and carried over by bl/warp.py), these
are built AFTER the warp, in plan feet (build_room, called by bl/revisions.bedroom3_bath_fit_out), like the primary
bath: the warp stretches this room 1.1 along x and maps z in three stretches, which reshaped the vanity's top round
a basin that kept its size and left the soap standing in the door wall.
"""
import math

import bpy

from .. import revision_spec as S
from . import baths_kit as K
from .baths import CEIL, ZONE, floating_vanity

C = f'{ZONE}_suite3'
FL = 0.10                                      # the wall finishes start on the floor finish


def _built(name, k, want, tol=0.02):
    """Coordinate k of the box of a piece that baths.build_suite3 or the shell built, read off the model; it must
    stand within tol of `want`."""
    from ..revisions import bbox
    ob = bpy.data.objects.get(name)
    if ob is None:
        raise RuntimeError(f'{name!r} is not built')
    v = float(bbox(ob)[k])
    if abs(v - want) > tol:
        raise RuntimeError(f'{name!r} is not where the spec expects it: {v:.4f}, expected {want:.4f}')
    return v


def _room():
    """The room between its wall faces (x0, x1, z0, z1), read off the shell's floor slab."""
    from ..revisions import COLL_SHELL, bbox, find
    slab = [o for o in find(r'^\d+ Suite 3 warm stone floor$', COLL_SHELL) if o.type == 'MESH']
    if len(slab) != 1:
        raise RuntimeError(f"the bath's floor slab: {len(slab)} pieces, expected 1")
    b = bbox(slab[0])
    box = (float(b[0]), float(b[1]), float(b[4]), float(b[5]))
    if max(abs(a - w) for a, w in zip(box, S.BED3_BATH_CLEAR)) > 0.01:
        raise RuntimeError(f'the room is not where the spec expects it: {[round(v, 4) for v in box]}')
    return box


def _door_frame():
    """Outer faces (x) of the door's two jambs on the bath face of the door wall, read off the built model; the
    spec's numbers where the jambs are not there. Returns (west face, east face, where the numbers come from)."""
    from ..revisions import COLL_OPEN, bbox, find
    d0, d1 = S.BED3_BATH_DOOR_X
    j = S.BED3_BATH_DOOR_JAMB / 2
    bs = sorted(bbox(o) for o in find(r'^\d+ Ensuite pocket jamb$', COLL_OPEN) if o.type == 'MESH')
    if len(bs) == 2:
        return float(bs[0][0]), float(bs[1][1]), 'the built jambs'
    return d0 - j, d1 + j, 'revision_spec (no jambs found)'


def build_room(ctx):
    """Fit out the Bedroom 3 bathroom's north, east and door walls on the built model, in plan feet (called by
    bl/revisions.bedroom3_bath_fit_out, after bedroom3_bath_door). Every check runs before the first piece is built."""
    c = C
    ctx.coll(c, ZONE)
    X0, X1, Z0, Z1 = _room()
    XW = _built('A3 tile west 3', 1, X0 + S.BED3_BATH_TILE_EAST)       # the west tile's face
    XR = _built('A3 wetwall 3', 1, S.BED3_BATH_WET_X)                  # the wet wall's return, on the shower's glass line
    XE = X1 - S.BED3_BATH_TILE_EAST                                    # the east tile's face
    ZS = S.BED3_BATH_TILE_SOUTH_Z                                      # the door wall's tile face
    FB, FD, FP = S.BED3_BATH_FLUTED
    ZC = Z0 + FB + FD                                                  # rib crest plane of the fluted north wall
    ax = S.BED3_BATH_VANITY_X
    w, depth = S.BED3_BATH_VANITY
    v0, v1 = ax - w / 2, ax + w / 2
    zc = S.BED3_BATH_WC_Z
    h0, h1, src = _door_frame()
    d0, d1 = S.BED3_BATH_DOOR_X
    j = S.BED3_BATH_DOOR_JAMB / 2
    if abs(h0 - (d0 - j)) > 0.005 or abs(h1 - (d1 + j)) > 0.005:
        raise RuntimeError(f'the door jambs are not where revision_spec.BED3_BATH_DOOR_X has them: {h0:.4f}, {h1:.4f}')
    if v0 - XR < 0.25:
        raise RuntimeError(f"the vanity's west end {v0:.4f} stands less than 0.25 ft from the shower's glass line {XR:.4f}")
    if not 1.250 <= ZS - zc <= 1.265:
        raise RuntimeError(f"the toilet's centre line is {ZS - zc:.4f} ft from the door wall's tile, not 1.250..1.265")
    por = K.porcelain_material(ctx)
    out = {'room': tuple(round(v, 4) for v in (X0, X1, Z0, Z1))}

    # --- wall finishes --------------------------------------------------------------------
    # feature wall: black fluted porcelain behind the floating vanity and pill mirror (north), whole ribs from the
    # wet wall's return to the east tile's face, a valley at each end
    K.fluted_wall(ctx, 'A3 fluted north', 'z', Z0, 1, XR, XE, FL, CEIL, FB, FD, FP, K.fluted_material(ctx), c)
    n = max(1, int(round((XE - XR) / FP)))
    out['fluted north'] = {'x': (round(XR, 4), round(XE, 4)), 'crests z': round(ZC, 4), 'ribs': n,
                           'pitch': round((XE - XR) / n, 5)}
    K.skin(ctx, 'A3 tile east', 'x', XE, X1, Z0, Z1, FL, CEIL, por, c)
    K.skin(ctx, 'A3 tile south', 'z', ZS, Z1, XW, XE, FL, CEIL, por, c,
           holes=[(h0, h1, 0.0, S.BED3_BATH_DOOR_CASING_Y[1])])
    out['south tile hole x'] = (round(h0, 4), round(h1, 4), src)

    # --- floating vanity on the fluted north wall, on the door's axis, pill mirror ---------
    fv = K.Frame(0.0, ZC, 0.0, 1.0)             # u = z - ZC (from the rib crests), v = x
    floating_vanity(ctx, fv, c, 'A3 vanity', v0, v1, depth, 1.30, 'quartz_white',
                    [(v0 + 0.006, v1 - 0.006, 1.30, 2.58)], holes=[(0.80, ax, 0.36, 0.50)])
    K.undermount_bowl(ctx, fv, c, 'A3 basin', 0.80, ax, 2.675, a=0.38, b=0.52, depth=0.42)
    K.deck_faucet(ctx, fv, c, 'A3 faucet', 0.21, ax, 2.80, height=0.72, reach=0.44, r=0.035)
    K.pill_mirror(ctx, fv, c, 'A3 mirror', ax, 5.0, 1.55, 2.6)
    K.outlet(ctx, fv, c, 'A3 outlet', S.BED3_BATH_OUTLET_X, 3.45)
    # on the top: the hand towels in the middle of the stretch west of the basin's cut-out, their long side front
    # to back; the soap on the east end, by the wall
    x, z = fv.w(0.74, (v0 + ax - 0.50) / 2)
    sage = K.towel_band_material('towel_sage', K.SAGE_TOWEL)
    K.folded_towel(ctx, c, 'A3 hand towel 0', x, 2.80, z, 0.70, 0.42, 0.075, math.pi / 2, sage)
    K.folded_towel(ctx, c, 'A3 hand towel 1', x, 2.875, z, 0.68, 0.40, 0.075, math.pi / 2 + 0.03, sage)
    x, z = fv.w(0.32, v1 - 0.17)
    soap = K.bottle(ctx, c, 'A3 soap', x, 2.80, z, r=0.09, h=0.5, mat=K.matte_material('bottle_white', (0.80, 0.79, 0.76), 0.5))
    # K.bottle points the pump's head along +x: east here, along the wall and away from the basin. It is carried
    # to the other side of the bottle's axis, so that it points at the basin.
    head = ctx.coll(c).objects['A3 soap pump head']
    head.location.x = 2 * soap.location.x - head.location.x
    # towel bar east of the vanity and the outlet
    b0, b1 = S.BED3_BATH_TOWEL_BAR_X
    u = K.towel_bar(ctx, fv, c, 'A3 towel bar', b0, b1, 3.95)
    yb = 3.95 + 0.026 - 0.98
    K.draped(ctx, fv, c, 'A3 bath towel', u, u, b0 + 0.20, b1 - 0.20, 3.95 + 0.026, 1.10, 0.98,
             K.towel_band_material('towel_A3', K.SAGE_TOWEL, (yb + 0.16, yb + 0.30)), th=0.05, rc=0.026)
    out['vanity'] = {'axis x': round(ax, 4), 'x': (round(v0, 4), round(v1, 4)), 'z': (round(ZC, 4), round(ZC + depth, 4))}

    # --- wall-hung WC on the east wall, in the corner beside the door -----------------------
    fw = K.Frame(XE, zc, -1.0, 0.0)             # u = XE - x (from the east tile's face), v = z - zc
    K.wall_hung_wc(ctx, fw, c, 'A3 WC')
    K.flush_plate(ctx, fw, c, 0.0, 3.45, 'A3 flush plate')
    fs = K.Frame(S.BED3_BATH_PAPER_X, ZS, 0.0, -1.0)   # the door wall's tile: u = ZS - z, v = BED3_BATH_PAPER_X - x
    K.tp_holder(ctx, fs, c, 'A3 paper', 0.0, 2.25)
    out['wc'] = {'centre line z': round(zc, 4), 'from the door wall tile': round(ZS - zc, 4), 'east tile face x': round(XE, 4)}
    out['objects'] = len(ctx.coll(c).all_objects)
    return out
