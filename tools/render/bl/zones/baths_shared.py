"""Shared bath (tour stop A1) of zone `baths`; see baths.py for the shared helpers.

Owner's restyle (styles/shared_bathroom_style.jpg + styles/shared bathroom wall style.jpg):
  * West feature wall in rustic-oak wood-look porcelain planks (8in, vertical, staggered). Behind the
    wall-hung WC it steps forward as a full-height 4.8in chase (the WC carrier wall) with a recessed,
    LED-lit two-tier niche over the WC (wood-lined, one wood shelf), and a recessed linear LED in the
    ceiling grazes the planks from above (the warm wash of the reference).
  * The other walls in warm "Spanish cream" stone-look porcelain, 24 x 48in laid vertical (two rows
    to the 8ft ceiling); the floor in light warm limestone-look 24 x 48in tile (a calm light floor
    against the wood wall), one tile centred on the room and a joint 3 1/2in behind the shower's
    front line, under its mosaic.
  * Floating light-oak basin cabinet (one drawer, shadow-gap pull) under a 6.6in honed travertine block
    with an integrated trough basin; wall-mounted brushed-nickel spout with a side lever; rectangular
    backlit mirror; warm toe glow. Since the nineteenth round (2026-12-10, V19-NORTH-10) it stands as
    sheet A2.1 of sizes/latestDesign.pdf draws it: 1'-10" x 1'-11" in the north-west corner, against
    both walls, the basin 1'-2 3/16" x 1'-6 1/8", the tap and the mirror on the west (wood) wall, the
    drawer front facing east. The hand towel hangs on the north wall over the cabinet and the paper
    holder on the cabinet's south side panel, beside the WC.
  * The SHOWER across the room's south end, as sheet A2.1 of sizes/lastEdition.pdf (09 DEC 2026) draws
    "(N) SHOWER" (twentieth round, DESIGN_V20 S1 to S8; until then an alcove tub stood here): wall to
    wall, its front line 4'-2" from the door wall and 3'-0" from the south wall. The floor is level
    with the room, without a curb: a 2in limestone-look mosaic with the house's square point drain on
    the drawn centre. One fixed frameless glass panel stands on the drawn line, 2'-4 1/2" long from
    the wood wall, in a floor channel, held by two wall clamps and a stay rod to the back wall; the
    walk-in opening (2'-5 7/8") is at the door end; no door. Valve and rain head are on the wood
    wall, on the drain's line. The back wall is furred 3 7/8in for its LED niche (cream tile,
    travertine sill): the floor one sees is 2'-8" deep, with the furring that is the drawn 3'-0".
    The WC's chase ends at the glass. The bath towel hangs on the east wall, north of the shower's
    open end. All fittings brushed nickel.
  * The cove, niche strips and mirror halo are accents; the cans light the room. A stronger cove (it was
    110) out-lit the cans, and its bounce off the wood tinted the white ceiling the auto white balance
    reads, turning the A1 panorama green-cyan.

The room is built on the concept plan; bl/warp.py then scales it onto the architect's plan (fitted
pieces are reshaped, loose ones move rigidly per cluster, anchored to a wall face within 0.2 ft).
The chase face is 0.4ft off the shell wall, so the loose pieces mounted on it (WC, flush plate,
niche decor) are tied to the wall by a hidden carrier and mounted at XB, the concept x that lands
exactly on the warped chase face (see _chase_mount_x). Where a piece has to stand on a PLAN number
(the door D07's cut in the north wall's tile, the chase's north end at the cabinet's side), the
number is carried back through the room's maps (_maps).

Two groups are NOT on the concept plan: the basin corner (_basin_corner: cabinet, top, basin, tap,
mirror, hand towel, paper holder, soap) and the shower with the bath towel (_shower: mosaic floor,
drain, glass with its channel, clamps and stay, valve, rain head; _bath_towel) are written in PLAN
feet, from the tile faces as the warp lands them, and hang under the root Empty ROOT, which
bl/warp.py skips with everything under it: a number below is a number of the built model.
"""
import math

import bpy

from .. import lighting
from ..common import ft2bl
from ..revision_spec import V19_DOORS, V20_SHARED_BATH_SHOWER as SHOWER
from . import baths_kit as K
from . import baths_shared_mats as M
from .baths import CEIL, T, ZONE, _bounds, _toe_glow

FLOOR_NAME = 'Shared bathroom porcelain floor'
ROOT = 'TG shared bath root'                  # root of the pieces written in plan feet: bl/warp.py leaves what hangs under it alone

# The basin corner as sheet A2.1 draws it (V19-NORTH-10), PLAN feet. The room's inside faces are x 10.085, z 21.195.
BASIN_X1 = 11.918                             # the top's east edge: 1'-10" from the west wall's face
BASIN_Z1 = 23.112                             # the top's south edge: 1'-11" from the north wall's face
BASIN_CUT = (10.507, 11.688, 21.399, 22.908)  # the basin cut into the top: 1'-2 3/16" (x) by 1'-6 1/8" (z)
MIRROR_W = 1.667                              # 1'-8", centred on the basin
HAND_TOWEL_X = (10.680, 11.380)               # the bar's two posts on the north wall (the bar: x 10.650 .. 11.410)
PAPER = (11.15, 2.00)                         # the paper holder's rose on the cabinet's south side panel (x, y); the roll hangs east of it
SOAP = (11.80, 21.36)                         # on the top's north-east corner, clear of the basin

# The shower as sheet A2.1 of sizes/lastEdition.pdf draws "(N) SHOWER" (twentieth round, DESIGN_V20 S1 to S5), PLAN
# feet. The drawn rectangle is the room's whole 5'-0" (x 10.085 .. 15.085) by 3'-0" (z 25.362 .. 28.362). The set-out
# numbers live in bl/revision_spec.py V20_SHARED_BATH_SHOWER (the web data reads the same table).
SHOWER_FRONT_Z = SHOWER['front_z']            # the drawn front line: 4'-2" from the north wall's face, 3'-0" from the south wall's
SHOWER_DRAIN = SHOWER['drain']                # the drawn 2 in drain, in the middle of the rectangle (x, z)
SHOWER_FLOOR_T = 0.015                        # the mosaic lies 3/16 in on the room's tile floor (as in Bedroom 3's bath)
GLASS_Z = SHOWER['glass_z']                   # the glass's middle plane: its room-side face 1/32 in inside the drawn line
GLASS_X1 = SHOWER['glass_x'][1]               # the panel's free end, 2'-4 1/2" from the wood wall; east of it the walk-in opening, 2'-5 7/8"
GLASS_TOP = 6.95
GLASS_CLAMPS_Y = (1.10, 6.25)                 # the two clamps that hold the panel's edge on the wood wall
STAY = (12.455, 6.88)                         # the stay rod from the glass to the back wall (x, y)
VALVE_Y = 3.45                                # valve and rain head on the wood wall, on the drain's line z 26.862
RAIN = (6.70, 1.15, 0.70)                     # the rain head: its arm's height, the arm's length, the head's diameter
CHASE_Z1 = SHOWER['chase_z1']                 # the WC chase's south face: the chase ends at the glass, so the shower is wall to wall
TOWEL_BAR_Z = SHOWER['towel_bar_z']           # the bath towel bar's two posts on the east wall, north of the shower's open end
TOWEL_BAR_Y = 4.15
FLOOR_JOINT_Z = SHOWER['floor_joint_z']       # an east-west joint of the room's 48 in floor tile (it lies under the mosaic)


def _remap():
    try:
        import relayout as R
        return R.remap_xz
    except Exception as e:                        # concept plan only (no warp available)
        print('[baths_shared] relayout unavailable, identity map:', repr(e))
        return lambda x, z, *a, **k: (x, z)


def _maps():
    """The room's two maps and their inverses: (x to plan, z to plan, x to concept, z to concept). bl/warp.py
    carries this room with the region 'shared bath' of relayout.REGIONS."""
    try:
        import relayout as R
        r = R.region_named('shared bath')
        return r[4], r[5], (lambda v: R.inv(r[4], v)), (lambda v: R.inv(r[5], v))
    except ImportError as e:                      # concept plan only (no warp available)
        print('[baths_shared] relayout unavailable, identity maps:', repr(e))
        return (lambda v: v,) * 4


def _chase_mount_x(remap, xa, xc, zc):
    """Concept x for loose pieces on the chase face xc whose cluster is anchored at xa (a wall-side
    edge within relayout.TOUCH of the shell wall): the cluster moves by f(xa) - xa, so a piece at
    xa + (f(xc) - f(xa)) lands exactly on the warped face f(xc)."""
    return xa + (remap(xc, zc)[0] - remap(xa, zc)[0])


def _square_wc(ctx, f, c, name):
    """Wall-hung WC with a squarer, boxier bowl than the kit's (as in the reference): pan 21in deep x
    14.4in wide, rim 15.6in, closed seat + lid on top (16.9in)."""
    rings = [
        K.R(0.92, 0.08, 1.36, 0.42, 4.0, 8.0),
        K.R(0.945, 0.03, 1.52, 0.51, 4.5, 8.0),
        K.R(1.00, 0.008, 1.64, 0.575, 5.0, 8.0),
        K.R(1.10, 0.0, 1.715, 0.60, 5.5, 8.0),
        K.R(1.272, 0.0, 1.725, 0.60, 5.5, 8.0),
        K.R(1.292, 0.004, 1.717, 0.592, 5.5, 8.0),
        K.R(1.30, 0.012, 1.705, 0.58, 5.5, 8.0),
    ]
    K.loft(ctx, f, name + ' pan', rings, K.CERAMIC, c)
    u0, u1, b, y0 = 0.17, 1.74, 0.60, 1.30
    lid = [
        K.R(y0 + 0.002, u0 + 0.03, u1 - 0.03, b - 0.03, 5.5, 6.0),
        K.R(y0 + 0.012, u0, u1, b, 5.5, 6.0),
        K.R(y0 + 0.032, u0, u1, b, 5.5, 6.0),
        K.R(y0 + 0.039, u0 + 0.008, u1 - 0.012, b - 0.012, 5.5, 6.0),      # seat / lid seam
        K.R(y0 + 0.047, u0, u1 - 0.002, b - 0.002, 5.5, 6.0),
        K.R(y0 + 0.085, u0, u1 - 0.002, b - 0.002, 5.5, 6.0),
        K.R(y0 + 0.098, u0 + 0.03, u1 - 0.035, b - 0.035, 5.5, 6.0),
        K.R(y0 + 0.102, u0 + 0.07, u1 - 0.075, b - 0.075, 5.5, 6.0),
    ]
    K.loft(ctx, f, name + ' seat+lid', lid, K.CERAMIC, c)


def _wall_faucet(ctx, f, c, name, v, y, mat, reach=0.56, lever_dv=0.48):
    """Wall-mounted basin spout (round rose + slim tube) with a separate side lever at the same height."""
    K.fcyl(ctx, f, name + ' plate', 0.012, v, y, 0.085, 0.024, 'u', mat, c, verts=48)
    K.fcyl(ctx, f, name + ' spout', 0.02 + reach / 2, v, y, 0.03, reach, 'u', mat, c)
    K.fcyl(ctx, f, name + ' aerator', reach - 0.02, v, y - 0.03, 0.025, 0.012, 'y', mat, c)
    lv = v + lever_dv
    K.fcyl(ctx, f, name + ' lever plate', 0.012, lv, y, 0.065, 0.024, 'u', mat, c, verts=48)
    K.fcyl(ctx, f, name + ' lever hub', 0.06, lv, y, 0.03, 0.08, 'u', mat, c)
    K.fbox(ctx, f, name + ' lever', 0.088, 0.112, lv - 0.014, lv + 0.014, y - 0.01, y + 0.17, mat, c, bevel=0.006)


def _backlit_mirror(ctx, f, c, name, v0, v1, y0, y1, standoff=0.075, kelvin=4500, glow=6.0):
    """Frameless rectangular mirror floating off the wall with a warm LED halo washing the wall."""
    K.fbox(ctx, f, name + ' glass', standoff - 0.02, standoff, v0, v1, y0, y1, 'mirror', c, bevel=0.006, seg=2)
    back = K.fbox(ctx, f, name + ' backlight', 0.01, standoff - 0.022, v0 + 0.12, v1 - 0.12, y0 + 0.12, y1 - 0.12,
                  None, c)
    back.data.materials.append(lighting.emitter('A1_mirror_back', kelvin, glow))
    back.visible_camera = False


def _hidden(ob):
    ob.hide_render = True
    ob.display_type = 'WIRE'
    ob.visible_camera = False
    ob.visible_shadow = False
    return ob


def _basin_corner(ctx, c, xw, zn, oak, trav, nickel):
    """The basin cabinet in the room's north-west corner and what belongs to it, in PLAN feet (V19-NORTH-10).
    xw, zn: the west and the north wall's tile faces as bl/warp.py lands them (x 10.147, z 21.254). Everything
    made here hangs under the root Empty ROOT (_under_root), so the warp leaves it alone.

    The cabinet stands against both walls: its top runs from the tile faces to x 11.918 and z 23.112; the drawer
    front faces east (the top overhangs it 0.035 ft), the south side is the finished end beside the WC, where the
    chase begins. Tap and mirror are on the west wall, on the basin's centre line (z 22.153); the tap's lever is
    north of the spout, on the right of someone who stands at the basin. The hand towel hangs on the north wall
    over the top's far side; the paper holder is on the cabinet's south side panel, facing the WC (as in Bedroom
    3's bath), its roll 2 3/4 in clear of the bowl's side and 1 3/8 in under the top; the soap stands on the
    top's north-east corner with its pump turned toward the basin."""
    fw = K.Frame(xw, 0.0, 1.0, 0.0)            # west wall's tile face: u = x - xw, v = -z (v grows to the north)
    fn = K.Frame(0.0, zn, 0.0, 1.0)            # north wall's tile face: u = z - zn, v = x
    fs = K.Frame(0.0, BASIN_Z1, 0.0, 1.0)      # the cabinet's south side panel: u = z - BASIN_Z1, v = x
    YB, YT0, YT = 1.15, 2.30, 2.85             # cabinet's underside, top block
    d = BASIN_X1 - xw                          # the top's depth off the west wall's tile
    v0, v1 = -BASIN_Z1, -zn                    # its two ends along that wall: the free south end, the north wall
    fu1 = d - 0.035
    fu0 = fu1 - 0.06
    K.fbox(ctx, fw, 'A1 vanity carcass', 0.0, fu0, v0, v1, YB, YT0, oak, c, bevel=0.006)
    K.fbox(ctx, fw, 'A1 vanity front 0', fu0, fu1, v0 + 0.006, v1 - 0.006, YB, YT0 - 0.035, oak, c, bevel=0.006)
    _toe_glow(ctx, fw, c, 'A1 vanity', fu0 - 0.16, fu0 - 0.08, v0 + 0.08, v1 - 0.08, YB)
    top = K.fbox(ctx, fw, 'A1 vanity top', 0.0, d, v0, v1, YT0, YT, trav, c)
    bx0, bx1, bz0, bz1 = BASIN_CUT
    bu, bv, ba, bb, bd = (bx0 + bx1) / 2 - xw, -(bz0 + bz1) / 2, (bx1 - bx0) / 2, (bz1 - bz0) / 2, 0.40
    cut = K.sink_cutter(ctx, fw, c, 'A1 vanity top cutter', bu, bv, YT - bd, YT + 0.1, ba, bb, 8)
    K.bool_cut(top, cut)
    ctx.add_bevel(top, 0.012, 3)
    K.fcyl(ctx, fw, 'A1 vanity top drain', bu, bv, YT - bd + 0.004, 0.055, 0.008, 'y', nickel, c)
    _wall_faucet(ctx, fw, c, 'A1 faucet', bv, 3.18, nickel)
    _backlit_mirror(ctx, fw, c, 'A1 mirror', bv - MIRROR_W / 2, bv + MIRROR_W / 2, 3.62, 6.30)
    # soap: the kit's pump points east; here it is turned to the south-west, over the basin's corner
    sx, sz = SOAP
    K.bottle(ctx, c, 'A1 soap', sx, YT, sz, r=0.085, h=0.48, mat=M.matte('bottle_amber', '#6b3d1c', 0.35))
    hd = bpy.data.objects['A1 soap pump head']
    k = 0.04 / math.sqrt(2.0)
    hd.location = ft2bl(sx - k, YT + 0.48 + 0.115, sz + k)
    hd.rotation_euler.z = math.radians(-135.0)
    # hand towel on a short bar on the north wall, over the cabinet
    hv0, hv1 = HAND_TOWEL_X
    hy = 4.40
    u = K.towel_bar(ctx, fn, c, 'A1 hand towel bar', hv0, hv1, hy, u=0.2)
    K.draped(ctx, fn, c, 'A1 hand towel', u, u, hv0 + 0.07, hv1 - 0.07, hy + 0.026, 0.92, 0.86,
             K.towel_band_material('towel_A1_hand', K.WHITE_TOWEL), th=0.045, rc=0.026)
    # paper holder on the cabinet's south side panel (the kit hangs the roll 0.24 ft to the v side of its arm: east)
    K.tp_holder(ctx, fs, c, 'A1 paper', PAPER[0], PAPER[1])


def _shower(ctx, c, xw, xe, zt, fl, nickel):
    """The shower across the room's south end, in PLAN feet (DESIGN_V20 S1 to S4). xw, xe: the west (wood) and the
    east wall's tile faces as bl/warp.py lands them (x 10.147, 15.023); zt: the face of the furred back wall's tile
    (z 28.035); fl: the top of the room's tile floor. Everything made here hangs under the root Empty ROOT.

    The mosaic lies from tile face to tile face and from the drawn front line to the back wall's tile, 3/16 in on
    the room's floor (no curb, no falls modelled, as in the house's other two showers); the square point drain
    stands on the drawn centre. The fixed glass panel stands on the drawn line, from the wood wall over 2'-4 1/2",
    its foot in a floor channel that stands on the room's floor (the mosaic ends under it) and runs 0.03 ft past
    the panel's free end; two clamps hold its edge on the wood wall, and a stay rod at its top runs to the back
    wall. Valve and rain head are on the wood wall, on the drain's line."""
    from . import baths_primary_kit as Q       # lazy: the house's point drain (the other two showers have the same)
    sy = fl + SHOWER_FLOOR_T
    dx, dz = SHOWER_DRAIN
    K.box(ctx, 'A1 shower floor', xw, xe, fl, sy, SHOWER_FRONT_Z, zt, M.shower_floor(ctx, dx, SHOWER_FRONT_Z), c)
    Q.point_drain(ctx, c, 'A1 shower drain', dx, dz, sy)
    gz = GLASS_Z
    K.glass_panel(ctx, c, 'A1 glass panel', (xw + 0.006, gz), (GLASS_X1, gz), sy + 0.02, GLASS_TOP)
    K.u_channel(ctx, c, 'A1 channel', (xw + 0.004, gz), (GLASS_X1 + 0.03, gz), fl, h=sy + 0.055 - fl)
    for yy in GLASS_CLAMPS_Y:
        K.clamp(ctx, c, 'A1 wall clamp', xw + 0.08, yy, gz, 'x')
    sx, sty = STAY
    ctx.cylinder('A1 shower stay rod', (sx, sty, (gz + zt) / 2), 0.025, zt - gz - 0.02, nickel, c, verts=24, axis='Z')
    K.clamp(ctx, c, 'A1 stay clamp', sx, sty, gz, 'x', size=(0.12, 0.10, 0.08))
    ctx.cylinder('A1 stay rose', (sx, sty, zt - 0.012), 0.055, 0.024, nickel, c, verts=24, axis='Z')
    fw = K.Frame(xw, 0.0, 1.0, 0.0)            # the wood wall's tile face: u = x - xw, v = -z
    K.valve_trim(ctx, fw, c, 'A1 valve', -dz, VALVE_Y)
    ry, arm, dia = RAIN
    K.rain_head_wall(ctx, fw, c, 'A1 rain', -dz, ry, arm=arm, dia=dia)


def _bath_towel(ctx, c, xe):
    """The bath towel on its bar on the east wall, in PLAN feet (DESIGN_V20 S5): north of the shower's open end,
    clear of the door leaf where it stands open along that wall (the leaf ends at z 23.551, the bar begins at
    23.69). xe: the east wall's tile face (x 15.023). Hangs under the root Empty ROOT."""
    fe = K.Frame(xe, 0.0, -1.0, 0.0)           # east wall's tile face: u = xe - x, v = z
    z0, z1 = TOWEL_BAR_Z
    y = TOWEL_BAR_Y
    u = K.towel_bar(ctx, fe, c, 'A1 towel bar', z0, z1, y)
    yb = y + 0.026 - 1.04
    K.draped(ctx, fe, c, 'A1 bath towel', u, u, z0 + 0.20, z1 - 0.20, y + 0.026, 1.16, 1.04,
             K.towel_band_material('towel_A1_bath', K.OAT_TOWEL, (yb + 0.16, yb + 0.30)), th=0.05, rc=0.026)


def _under_root(ctx, c, before):
    """Hang every object made since `before` (a set of object names) under the root Empty ROOT: bl/warp.py skips
    the root and what hangs under it, so the pieces written in plan feet stay where their numbers put them."""
    root = bpy.data.objects.new(ROOT, None)
    ctx.coll(c).objects.link(root)
    for ob in bpy.data.objects:
        if ob.name not in before and ob is not root and ob.parent is None:
            ob.parent = root
    return root


# -------------------------------------------------------------------------------- shared
def build_shared(ctx):
    c = f'{ZONE}_shared'
    X0, X1, Z0, Z1 = _bounds(ctx, 'M04')
    FL = 0.028
    XW, XE, ZN, ZS = X0 + T, X1 - T, Z0 + T, Z1 - T
    remap = _remap()
    to_x, to_z, from_x, from_z = _maps()       # concept -> plan, plan -> concept (this room's maps)
    zc = (Z0 + Z1) / 2
    crema, wood, trav = M.crema(ctx), M.woodtile(ctx), M.travertine(ctx)
    oak, nickel = M.oak(ctx), M.nickel(ctx)

    # ---- layout (concept plan, SCENE ft) -------------------------------------------------
    ZV = from_z(BASIN_Z1)                      # the basin cabinet's south side = the chase's north face
    XC = X0 + 0.40                             # chase face: 4.8in proud of the shell wall incl. tile
    ZT = ZS - 0.30                             # finished face of the shower's furred back wall
    C1 = from_z(CHASE_Z1)                      # chase south face: at the shower's glass
    WCZ = 24.8                                 # WC centreline (unchanged)
    NZ0, NZ1, NY0, NY1 = WCZ - 0.75, WCZ + 0.75, 4.05, 6.45     # lit niche over the WC
    SY0, SY1 = 5.17, 5.27                      # its wood shelf
    xa = XW + 0.005                            # wall-side edge of the hidden carrier (anchors the cluster)
    XB = _chase_mount_x(remap, xa, XC, zc)

    # ---- walls ---------------------------------------------------------------------------
    K.skin(ctx, 'A1 tile west', 'x', X0, XW, Z0, Z1, FL, CEIL, wood, c)
    K.skin(ctx, 'A1 wood tile chase', 'x', XW, XC, ZV, C1, FL, CEIL, wood, c, holes=[(NZ0, NZ1, NY0, NY1)])
    # the north wall's tile is cut to the door D07's opening in the wall (plan x 12.418 .. 14.752, head 6.67; the
    # door's liners stand in that cut, proud of the tile: bl/rev19/north.py)
    d07 = V19_DOORS['D07']
    K.skin(ctx, 'A1 tile north', 'z', Z0, ZN, XW, XE, FL, CEIL, crema, c,
           holes=[(from_x(d07['cut'][0]), from_x(d07['cut'][1]), 0.0, d07['y'][1])])
    K.skin(ctx, 'A1 tile east', 'x', XE, X1, Z0, Z1, FL, CEIL, crema, c)
    # the shower's back wall furred 3 7/8in (the shell wall cannot be cut) for a recessed LED niche at its west end
    TX0, TX1, TY0, TY1 = 11.20, 13.05, 3.95, 4.95
    K.skin(ctx, 'A1 tile south', 'z', ZT, Z1, XW, XE, FL, CEIL, crema, c, holes=[(TX0, TX1, TY0, TY1)])
    K.box(ctx, 'A1 bath niche back', TX0 + 0.001, TX1 - 0.001, TY0, TY1, Z1 - 0.03, Z1, crema, c)
    K.box(ctx, 'A1 bath niche sill', TX0 + 0.002, TX1 - 0.002, TY0 - 0.03, TY0 + 0.012, ZT - 0.004, Z1 - 0.03,
          trav, c, bevel=0.004)
    s = K.box(ctx, 'A1 bath niche led strip', TX0 + 0.02, TX1 - 0.02, TY1 - 0.022, TY1 - 0.004, ZT + 0.03, ZT + 0.14,
              None, c)
    s.data.materials.append(lighting.emitter('A1_niche_led', 3500, 10.0))
    # a 1/2in tile lip at the front of the niche head hides the strip (only its glow shows), as in the WC niche
    K.box(ctx, 'A1 bath niche tile lip', TX0 + 0.001, TX1 - 0.001, TY1 - 0.045, TY1, ZT + 0.003, ZT + 0.028, crema, c)
    K.bottle(ctx, c, 'A1 bath niche bottle 1', 11.62, TY0 + 0.012, Z1 - 0.20, r=0.085, h=0.55,
             mat=M.matte('bottle_amber', '#6b3d1c', 0.35))
    K.bottle(ctx, c, 'A1 bath niche bottle 2', 11.90, TY0 + 0.012, Z1 - 0.20, r=0.085, h=0.55,
             mat=M.matte('bottle_cream', '#e2dccf', 0.5))

    # ---- WC chase: lit two-tier niche with a wood shelf ------------------------------------
    nb = K.box(ctx, 'A1 tile niche back', XW, XW + 0.006, NY0, NY1, NZ0, NZ1, wood, c)
    nb['tg_wood_shift'] = 0.093
    shelf = K.box(ctx, 'A1 niche shelf', XW + 0.006, XC - 0.012, SY0, SY1, NZ0, NZ1, wood, c, bevel=0.004)
    shelf['tg_wood_rot'] = 1.0                 # grain along the shelf edge, not plank joints across it
    # an LED strip under the niche head and under the shelf, each hidden behind a 1/2in wood lip at the
    # front edge, so only the glow shows (and the glass screen does not mirror bare diode lines)
    led = lighting.emitter('A1_niche_led', 3500, 11.0)
    for k, (ytop, xf) in enumerate(((NY1, XC), (SY0, XC - 0.012))):
        lip = K.box(ctx, f'A1 niche shelf lip {k}', xf - 0.03, xf, ytop - 0.045, ytop, NZ0, NZ1, wood, c)
        lip['tg_wood_rot'] = 1.0
        s = K.box(ctx, f'A1 niche led strip {k}', xf - 0.075, xf - 0.035, ytop - 0.014, ytop - 0.002,
                  NZ0 + 0.04, NZ1 - 0.04, None, c)
        s.data.materials.append(led)
    nx = XW + 0.16                             # decor stands mid-depth in the 4in niche
    K.bottle(ctx, c, 'A1 niche bottle 1', nx, NY0, WCZ - 0.30, r=0.075, h=0.50,
             mat=M.matte('bottle_amber', '#6b3d1c', 0.35))
    K.bottle(ctx, c, 'A1 niche bottle 2', nx, NY0, WCZ - 0.06, r=0.07, h=0.42,
             mat=M.matte('bottle_cream', '#e2dccf', 0.5))
    jar = ctx.cylinder('A1 niche jar', (nx, NY0 + 0.085, WCZ + 0.34), 0.10, 0.17, None, c, verts=40)
    jar.data.materials.append(trav)
    ctx.add_bevel(jar, 0.015, 3)
    ctx.cylinder('A1 niche jar lid', (nx, NY0 + 0.18, WCZ + 0.34), 0.085, 0.02, oak, c, verts=40)
    oat = K.towel_band_material('towel_A1_oat', K.OAT_TOWEL)
    for k in range(2):
        K.folded_towel(ctx, c, f'A1 niche folded towel {k}', nx + 0.005, SY1 + 0.075 * k, WCZ - 0.12 + 0.01 * k,
                       0.27, 0.62 - 0.02 * k, 0.075, 0.0, oat)
    # recessed linear LED in the ceiling grazing the wood chase from above
    K.box(ctx, 'A1 cove profile', XC + 0.02, XC + 0.15, CEIL - 0.014, CEIL, ZV + 0.06, C1 - 0.06,
          'paint_trim', c, bevel=0.003)
    s = K.box(ctx, 'A1 cove led strip', XC + 0.04, XC + 0.13, CEIL - 0.017, CEIL - 0.014, ZV + 0.08, C1 - 0.08,
              None, c)
    # an accent: at 110 it out-lit the room's cans ~1.3:1 and its wood bounce tinted the white ceiling
    # orange-red, so the auto white balance turned the A1 panorama green-cyan (4000K/-19)
    s.data.materials.append(lighting.emitter('A1_cove', 4500, 48.0))

    # ---- wall-hung WC on the chase (centreline z = 24.8), flush plate ---------------------------
    _hidden(K.box(ctx, 'A1 WC carrier', xa, XC, 0.4, 3.6, 23.55, 25.30, None, c))
    fw = K.Frame(XB, WCZ, 1.0, 0.0)
    _square_wc(ctx, fw, c, 'A1 WC')
    K.flush_plate(ctx, fw, c, 0.0, 3.30, 'A1 flush plate')

    K.exhaust_grille(ctx, c, 'A1 exhaust', 14.7, 25.6)                  # at the shower's walk-in end, just in front of its line

    # ---- the pieces written in PLAN feet, under the root: the basin corner (cabinet, top with the basin, tap,
    # mirror, hand towel, paper, soap), the shower (mosaic floor, drain, glass, valve, rain head), the bath towel
    before = set(bpy.data.objects.keys())
    xw, xe = to_x(XW), to_x(XE)
    _basin_corner(ctx, c, xw, to_z(ZN), oak, trav, nickel)
    _shower(ctx, c, xw, xe, to_z(ZT), FL, nickel)
    _bath_towel(ctx, c, xe)
    _under_root(ctx, c, before)

    # ---- finishes: brushed nickel for every kit fitting, limestone-look floor -------------------
    # (the point drain comes in the primary bath kit's nickel: here it takes the room's, like every fitting)
    swap = [m for m in (ctx.mat(K.BLACK), bpy.data.materials.get('Z_baths_primary_nickel')) if m is not None]
    for ob in ctx.coll(c).all_objects:
        if ob.type not in ('MESH', 'CURVE'):
            continue
        mats = ob.data.materials
        for i, m in enumerate(mats):
            if m in swap:
                mats[i] = nickel
    _floor(ctx, remap, X0, X1, zc)
    return None


def _floor(ctx, remap, X0, X1, zc):
    """Swap the room's shell floor slab to the limestone-look tile. The tile grid is world-space, i.e.
    on the FINAL plan: one 24in tile centred across the room and an east-west joint on FLOOR_JOINT_Z,
    3 1/2in behind the shower's front line, where the mosaic covers it (a joint on the front line
    itself would leave a 1 1/4in sliver of tile at the door wall)."""
    xm = (remap(X0, zc)[0] + remap(X1, zc)[0]) / 2
    mat = M.floor(ctx, xm - 1.0, FLOOR_JOINT_Z)
    n = 0
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and FLOOR_NAME in ob.name:
            mats = ob.data.materials
            if len(mats) == 0:
                mats.append(mat)
            for i in range(len(mats)):
                mats[i] = mat
            n += 1
    if n == 0:
        print('[baths_shared] shell floor not found:', FLOOR_NAME)
    return n

