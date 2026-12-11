"""Nineteenth round (sizes/latestDesign.pdf): the garage and the entry recess after the warp (runs inside Blender).

Numbers: bl/garage_spec.py and bl/revision_spec.py (V19_DOORS, V19_LEVELS), plan feet. The step `outside_v19` of
bl/revisions.py calls shell(ctx); it may be called more than once in a build (the second call does nothing).

  shell(ctx)        runs the parts below in this order, each in its own try / except, and reports them:
  vehicle_opening   D15: the wall opening of the vehicle door, 15'-0" wide (x 22.828 .. 37.828), its head 7'-0"
                    above the GARAGE floor (y 6.083), in the wall and in its stucco skin. The door itself, its jamb
                    boards and its hardware stand in the exterior zone (bl/zones/exterior_garage.py).
  floor             the garage floor 11 in below the house floor (-0.917): slab and foundation lowered; under each
                    of the four walls a base that carries the paint down to the slab (the walls of the shell stand
                    on the house floor's level; outside, the site zone builds their feet, exterior_site.plinth);
                    the step at the foyer door, 1'-0" x 3'-8", top -0.458; the side door's concrete sill.
  side_door         D20, the "2868 DOOR" in the east wall, by the shared kit (bl/rev19/kit.py): the hole from the
                    garage floor to 5.750, a white frame, a blank white leaf hinged on the south jamb and staged
                    open 90 degrees into the garage; an aluminium threshold on the sill.
  baseboards        the garage's baseboards stand on the slab (foot -0.917); they stop at the step, at the side
                    door's frame and at the vehicle door's jambs.
  street_corners    the garage's two street corners, which stood open as a square notch over the wall's height, are
                    closed; the east wall is one plane to the street corner (the shell's stucco return, a patch
                    7/16 in proud of the wall's last 2'-7", is taken out).
  rear_corners      the house's two rear corners, open in the same way (the rear wall and the side walls end on
                    each other's centre lines), are closed with a piece of wall, stucco outside.
  recess            the open entry recess between the wing and the garage: the concept's porch paving and the
                    entry wall's old stucco skin go (the slab stands in the exterior zone, 5 in below the floor);
                    the garage's west wall is divided on the entry wall's line so that its recess face carries
                    the entry's wood cladding; every wall face of the recess is clad; baseboards that ran on into the recess go.
  fit_out           what of the garage's fit-out is placed on plan numbers (only when the zone hall_entry_garage
                    was built): the floor tank water heater in the north-east corner, the garage's light switch
                    and the opener's button on the latch side of the foyer door D02, the charger's cable and the
                    hose coil (curves, which the warp does not carry).

A part that does not find the piece it expects raises; shell() reports it as FAILED and goes on.
"""
import math
import re
import traceback

import bpy

from . import garage_spec as GS
from . import revision_spec as RS
from .common import FT, ft2bl

COLL_SHELL, COLL_OPEN, COLL_EXT = 'shell', 'openings', 'exterior_shell'
C_GAR, ZONE = 'heg_garage', 'zone_hall_entry_garage'
DONE = 'garage_shell'                                    # ctx.stats key: shell() has run in this build

# the entry recess (finished faces): west face, east face, back face; its mouth at the wing's and the garage's face
REC_X0, REC_X1 = 15.535, GS.WEST_WALL[0]                 # 15.535, 21.218
REC_Z0 = RS.V19_WALLS['entry']['box'][5]                 # 46.672
REC_Z_W = RS.V19_WALLS['wing_street']['box'][5] + RS.V19_STUCCO      # 52.570
REC_Z_E = GS.FRONT_STUCCO                                # 52.850
ENTRY_C = (RS.V19_WALLS['entry']['box'][4] + RS.V19_WALLS['entry']['box'][5]) / 2.0     # 46.447


def _rv():
    from . import revisions
    return revisions


def _kit():
    from .rev19 import kit
    return kit


def _r(v, n=3):
    return [round(float(a), n) for a in v]


# ------------------------------------------------------------------------------------------------ helpers
def _boxes(pat, coll=COLL_SHELL, pick=None):
    RV = _rv()
    return [o for o in RV.find(pat, coll) if o.type == 'MESH' and len(o.data.vertices) == 8
            and (pick is None or pick(RV.bbox(o)))]


def _one(pat, coll=COLL_SHELL, pick=None):
    obs = _boxes(pat, coll, pick)
    if len(obs) != 1:
        raise RuntimeError(f'{pat!r}: {len(obs)} pieces in {coll!r}, expected 1')
    return obs[0]


def _mat(name, color, **kw):
    from .zones import hall_entry_garage_lib as HL
    return HL.principled(name, color, **kw)


def _slot(ob, key, ctx):
    """Index of the material `key` (a key of bl/materials.py) on the object, added when it is not there."""
    m = ctx.mat(key)
    for i, s in enumerate(ob.data.materials):
        if s is m:
            return i
    ob.data.materials.append(m)
    return len(ob.data.materials) - 1


def _faces(ob):
    """(polygon, plan normal (nx, ny, nz), centre (x, y, z)) of every face, in plan feet."""
    mw = ob.matrix_world
    rot = mw.to_3x3()
    for p in ob.data.polygons:
        n = (rot @ p.normal).normalized()
        c = mw @ p.center
        yield p, (n.x, n.z, -n.y), (c.x / FT, c.z / FT, -c.y / FT)


def _own(ob):
    if ob.data.users > 1:
        ob.data = ob.data.copy()
    return ob


# ---------------------------------------------------------------------------------------- vehicle door opening
def vehicle_opening(ctx):
    """V19-OUTSIDE-21: the opening of D15 in the garage's front wall and in its stucco skin: x 22.828 .. 37.828
    (it was 22.958 .. 37.815), head 6.083 (it was 7.000 above the house floor). Each has a west pier, a header
    and an east pier; they are stretched onto the new opening and keep their names, indices and faces."""
    RV, kit = _rv(), _kit()
    r0, r1 = GS.VEHICLE_RO_X
    out = {}
    for label, pat, coll in (('wall', r'^\d+ Garage — front / vehicle door', COLL_SHELL),
                             ('stucco', r'^\d+ Front stucco · Garage — front / vehicle door', COLL_EXT)):
        obs = _boxes(pat, coll)
        piers = sorted([o for o in obs if RV.bbox(o)[2] < 1.0 and RV.bbox(o)[3] > 7.0], key=lambda o: RV.bbox(o)[0])
        hdr = [o for o in obs if RV.bbox(o)[2] > 5.0]
        if len(piers) != 2 or len(hdr) != 1:
            raise RuntimeError(f'{label}: {len(piers)} piers and {len(hdr)} headers, expected 2 and 1')
        west, east = piers
        wb, hb, eb = RV.bbox(west), RV.bbox(hdr[0]), RV.bbox(east)
        if max(abs(wb[1] - r0), abs(eb[0] - r1)) > 0.2:
            raise RuntimeError(f'{label}: the opening is not where the shell has it: x {_r((wb[1], eb[0]))}')
        kit.reshape(west, x1=r0)
        kit.reshape(east, x0=r1)
        kit.reshape(hdr[0], x0=r0, x1=r1, y0=GS.VEHICLE_HEAD_Y)
        out[label] = {'x': [_r((wb[1], eb[0])), _r(GS.VEHICLE_RO_X)], 'head y': [round(float(hb[2]), 3), GS.VEHICLE_HEAD_Y]}
    out['door'] = _r(GS.VEHICLE_DOOR_X + GS.VEHICLE_DOOR_Y)
    return out


# ------------------------------------------------------------------------------------------------- the floor
def _walls():
    """The garage's four wall lines (bl/rev19/kit.Wall): west, north, east, front."""
    kit = _kit()
    return (kit.Wall('z', *GS.WEST_WALL), kit.Wall('x', *GS.NORTH_WALL), kit.Wall('z', *GS.EAST_WALL, outside='east'),
            kit.Wall('x', *GS.FRONT_WALL, outside='south'))


def floor(ctx):
    """V19-OUTSIDE-17, -18: the garage floor at -0'-11".

    * slab and foundation go down (the slab's top is FLOOR_Y, 4 in thick); the slab ends, as before, on the walls'
      centre lines, so in the vehicle opening it meets the driveway, which lies at the same level;
    * the walls stand on the house floor's level: under each of the four a base (a copy of the wall, all paint)
      carries the inside finish down to the slab, from the wall's inside face to its centre line, with gaps at the
      vehicle door and at the side door. Under the foyer door D02 the west base's top is the foot of the doorway;
    * the step at the foyer door: 1'-0" x 3'-8", its top half way up (two risers of 5 1/2 in), the slab's concrete;
    * the side door's sill: the slab carried on through the east wall to its outer face."""
    RV, kit = _rv(), _kit()
    g = GS.FLOOR_Y
    out = {}
    slab = _one(r'^\d+ Garage concrete$')
    sb = RV.bbox(slab)
    kit.reshape(slab, y0=g - GS.SLAB_T, y1=g)
    out['slab'] = {'was y': _r(sb[2:4]), 'now': _r(RV.bbox(slab))}
    fnd = _boxes(r'^\d+ Foundation$', pick=lambda b: b[0] > GS.GX0 - 0.5 and b[4] > GS.GZ0 - 0.5)
    for ob in fnd:
        fb = RV.bbox(ob)
        kit.reshape(ob, y0=g - GS.SLAB_T - (fb[3] - fb[2]), y1=g - GS.SLAB_T)
    out['foundation lowered'] = len(fnd)

    # ---- bases under the four walls: inside face .. centre line
    WW, WN, WE, WF = _walls()
    sd, vr = GS.SIDE_DOOR_Z, GS.VEHICLE_RO_X
    bases = [('west', WW, WN.c, WF.c, (WW.c, WW.hi)),
             ('north', WN, GS.GX0, GS.GX1, (WN.c, WN.hi)),
             ('east, north of the side door', WE, WN.c, sd[0], (WE.lo, WE.c)),
             ('east, south of the side door', WE, sd[1], WF.c, (WE.lo, WE.c)),
             ('front, west of the vehicle door', WF, GS.GX0, vr[0], (WF.lo, WF.c)),
             ('front, east of the vehicle door', WF, vr[1], GS.GX1, (WF.lo, WF.c))]
    for name, W, u0, u1, n in bases:
        ob = kit.wall(ctx, f'Garage wall base — {name}', W, u0, u1, y0=g, y1=0.0, n=n)
        RV._paint_all(ob)
    out['bases'] = len(bases)

    # ---- the step at the foyer door
    st = GS.STEP
    step = RV._like(slab, 'Garage step at the foyer door', st[0], st[1], g, GS.STEP_Y, st[2], st[3])
    ctx.add_bevel(step, 0.012, 2)
    out['step'] = {'box': _r(st), 'top y': round(GS.STEP_Y, 4),
                   'risers in': [round((GS.STEP_Y - g) * 12, 2), round(-GS.STEP_Y * 12, 2)]}

    # ---- the side door's sill: the slab ends on the east wall's centre line; the sill carries it to the outer face
    sill = RV._like(slab, 'Garage side door sill', RV.bbox(slab)[1], WE.hi, g - GS.SLAB_T, g, sd[0], sd[1])
    out['side door sill'] = _r(RV.bbox(sill))
    out['floor y'] = round(g, 4)
    return out


# ------------------------------------------------------------------------------------------ garage side door
def side_door(ctx):
    """V19-OUTSIDE-20: D20 by the shared kit (the schedule's row: frame 2'-8" x 6'-8" from the garage floor, leaf
    2'-4" x 6'-6", blank and white, hinged on the south jamb at the wall's inside face, staged open 90 degrees
    into the garage), and an aluminium threshold on the concrete sill."""
    kit = _kit()
    name = 'Garage side'
    if kit.built(f'{name} door '):
        return {'built': 'already'}
    res = kit.door(ctx, 'D20', name=name, threshold=None)
    W = kit.wall_of('D20')
    g = GS.FLOOR_Y
    c0, c1 = GS.SIDE_DOOR_CLEAR
    alu = _mat('threshold_alu', '#b4b6b7', rough=0.38, metal=0.9)
    W.box(ctx, f'{name} door threshold', c0, c1, g - 0.003, g + 0.04, W.lo - 0.012, W.hi + 0.02, alu, COLL_OPEN, 0.008)
    return {'opening z': _r(GS.SIDE_DOOR_Z), 'y': _r(GS.SIDE_DOOR_Y), 'leaf': _r(res['leaf']), 'staged': _r(res['staged'])}


# -------------------------------------------------------------------------------------------- baseboards
def _skirtings(face=None):
    """Baseboards of the shell on the garage's faces, {wall: [objects]}; `face` picks one wall."""
    RV = _rv()
    out = {'west': [], 'north': [], 'east': [], 'front': []}
    for ob in _boxes(r'skirting|baseboard'):
        b = RV.bbox(ob)
        cx, cz = (b[0] + b[1]) / 2, (b[4] + b[5]) / 2
        if not (GS.GX0 - 0.08 < cx < GS.GX1 + 0.08 and GS.GZ0 - 0.08 < cz < GS.GZ1 + 0.08) or b[2] > 1.0:
            continue
        if abs(cx - GS.GX0) < 0.1 and b[5] - b[4] > b[1] - b[0]:
            out['west'].append(ob)
        elif abs(cx - GS.GX1) < 0.1 and b[5] - b[4] > b[1] - b[0]:
            out['east'].append(ob)
        elif abs(cz - GS.GZ0) < 0.1:
            out['north'].append(ob)
        elif abs(cz - GS.GZ1) < 0.1:
            out['front'].append(ob)
    return out if face is None else out[face]


def baseboards(ctx):
    """V19-OUTSIDE-17: the garage's baseboards stand on the slab: foot -0.917, top -0.462 (the house's boards
    stand on the oak floor, 0.025 above the slab under it; the garage has no such floor, so the board here is
    that much taller and its top keeps its height above the floor). The north run starts at the step, the east
    run stops at the side door's frame on both sides, the front wall's two end at the vehicle door's jambs; the
    west wall gets one new run from the step to the front wall (whatever stood on that face goes, also a run at
    the house floor's level)."""
    RV, kit = _rv(), _kit()
    g = GS.FLOOR_Y
    y = (g, g + kit.SKIRT_Y[1])
    WW, WN, WE, WF = _walls()
    st, sd, vr = GS.STEP, GS.SIDE_DOOR_Z, GS.VEHICLE_RO_X
    P = kit.SKIRT_PROUD
    out = {}
    sk = _skirtings()
    for ob in sk['north'] + sk['east'] + sk['front']:
        kit.reshape(ob, y0=y[0], y1=y[1])
    for ob in sk['north']:
        b = RV.bbox(ob)
        if b[0] < st[1]:
            kit.reshape(ob, x0=st[1])
    for ob in sk['front']:
        b = RV.bbox(ob)
        if b[0] < vr[0]:                                    # west of the vehicle door: from the west run to the jamb
            kit.reshape(ob, x0=GS.GX0 + P, x1=vr[0] - 0.012)
        else:
            kit.reshape(ob, x0=vr[1] + 0.012)
    bpy.context.view_layer.update()
    out['east, cut at the side door'] = kit.strip_baseboard(WE, 'west', sd[0], sd[1])
    out['west, taken out'] = kit.take_out(sk['west'])
    run = kit.baseboard(ctx, 'Garage west wall', WW, 'east', st[3], GS.GZ1, gaps=None, y=y)
    out['west run z'] = _r((st[3], GS.GZ1))
    bpy.context.view_layer.update()
    out['runs'] = {k: [_r(RV.bbox(o)) for o in v] for k, v in _skirtings().items()}
    out['west run'] = [o.name for o in run]
    return out


# ------------------------------------------------------------------------------------- the garage's street corners
def _corner(ctx, name, src, x0, x1, z0, z1, west_clad=False):
    """Close an outside corner of the house with a piece of wall, a copy of the shell wall piece `src`, on the plan
    box x0 .. x1, z0 .. z1 from the floor line to the wall's top (8.000): stucco on every face (the entry's wood
    cladding on its west face with `west_clad`). Where a shell piece already fills the box's middle nothing is
    built, and the piece found is named instead (so another step may close the same corner first)."""
    RV = _rv()
    probe = ((x0 + x1) / 2.0, 4.0, (z0 + z1) / 2.0)
    full = [o.name for o in bpy.data.objects if o.type == 'MESH' and len(o.data.vertices)
            and any(c.name in (COLL_SHELL, COLL_EXT) for c in o.users_collection)
            and (lambda b: b[0] < probe[0] < b[1] and b[2] < probe[1] < b[3] and b[4] < probe[2] < b[5])(RV.bbox(o))]
    if full:
        return f'closed already by {full}'
    corner = RV._like(src, name, x0, x1, 0.0, 8.0, z0, z1)
    clad, stucco = _slot(corner, 'wood_cladding', ctx), _slot(corner, 'stucco', ctx)
    for p, n, _c in _faces(corner):
        p.material_index = clad if west_clad and n[0] < -0.9 else stucco
    return _r(RV.bbox(corner))


def street_corners(ctx):
    """The garage's two street corners. Each side wall ends on the front wall's centre line and the front wall with
    its stucco skin on the side wall's: a square of the corner stood open over the wall's whole height (the west
    one behind the old porch's pier, the east one at the driveway). Both are closed with a piece of wall: the west
    one carries the entry's cladding on its recess face, the east one ends on the east wall's own face (x 39.645).
    The shell's stucco return at that corner (5352), a box round the east wall's last 2'-7" that stood 7/16 in
    proud of the wall outside (a lighter patch with a vertical edge at z 49.948 and, since the walls' feet are
    built on the wall's own face, a slit along its foot), is taken out: sheet A3.0 draws the east wall plain to
    the corner, and the wall behind the return carries its own stucco."""
    RV, kit = _rv(), _kit()
    out = {}
    src = sorted(_boxes(r'^\d+ Garage — front / vehicle door'), key=lambda o: RV.bbox(o)[0])[0]
    zc, zs = sum(GS.FRONT_WALL) / 2.0, GS.FRONT_STUCCO
    out['5352 stucco return taken out'] = kit.take_out(
        _boxes(r'^\d+ stucco front corner return', COLL_EXT, pick=lambda b: b[1] > GS.EAST_WALL[1] - 0.05))
    for name, x0, x1, west_clad in (('Garage front wall — recess corner', GS.WEST_WALL[0], sum(GS.WEST_WALL) / 2.0, True),
                                    ('Garage front wall — east corner', sum(GS.EAST_WALL) / 2.0, GS.EAST_WALL[1], False)):
        out[name] = _corner(ctx, name, src, x0, x1, zc, zs, west_clad)
    return out


def rear_corners(ctx):
    """The house's two rear corners. The rear wall ends on the side walls' centre lines (x 0.000 and 39.420) and
    the side walls on the rear wall's (z 0.000): a square 0.225 x 0.225 ft of each corner stood open from the
    floor line to the wall's top, a groove up the corner standing on the full foot that the site zone builds
    below the floor line, and open at its head into the eave box. Each is closed with a piece of wall in stucco,
    as at the garage's street corners."""
    RV = _rv()
    z0, z1 = GS.REAR_WALL[0], sum(GS.REAR_WALL) / 2.0                      # -0.225 .. 0.000
    out = {}
    for name, pat, x0, x1 in (('Rear wall — north-west corner', r'^\d+ Primary — rear wall', GS.HOUSE_WEST_WALL[0],
                               sum(GS.HOUSE_WEST_WALL) / 2.0),
                              ('Rear wall — north-east corner', r'^\d+ Living — rear wall', sum(GS.EAST_WALL) / 2.0,
                               GS.EAST_WALL[1])):
        src = _boxes(pat, pick=lambda b: b[2] < 0.01 and b[3] > 7.9)       # a full-height piece of the rear wall
        if not src:
            raise RuntimeError(f'{name}: no full-height piece {pat!r} to copy')
        src = min(src, key=lambda o: abs(sum(RV.bbox(o)[:2]) / 2.0 - (x0 + x1) / 2.0))
        out[name] = _corner(ctx, name, src, x0, x1, z0, z1)
    return out


# ------------------------------------------------------------------------------------------- entry recess
def _recess_face(n, c):
    """Which face of the recess a wall face lies in: 'west', 'back', 'east', or None. n: plan normal, c: centre."""
    e = 0.03
    if c[1] > 10.3:
        return None
    if n[0] > 0.9 and abs(c[0] - REC_X0) < e and REC_Z0 - 0.3 < c[2] < REC_Z_W + 0.05:
        return 'west'
    if n[0] < -0.9 and abs(c[0] - REC_X1) < e and REC_Z0 - 0.3 < c[2] < REC_Z_E + 0.05:
        return 'east'
    if n[2] > 0.9 and abs(c[2] - REC_Z0) < e and REC_X0 - 0.3 < c[0] < REC_X1 + 0.3:
        return 'back'
    return None


def recess(ctx):
    """V19-OUTSIDE-15, -16 (the shell's share): see the module docstring."""
    RV, kit = _rv(), _kit()
    out = {}
    out['porch paving removed'] = kit.take_out(RV.find(r'^\d+ Open front porch paving$', COLL_SHELL))
    out['entry wall skin removed'] = kit.take_out(
        RV.find(r'^\d+ Front stucco · (Centered front entrance|Entry transom)', COLL_EXT))

    # ---- the garage's west wall: divided on the entry wall's centre line; the part beside the recess is an outer
    # wall whose west face carries the entry's wood cladding
    WW = kit.Wall('z', *GS.WEST_WALL)
    WR = kit.Wall('z', *GS.WEST_WALL, outside='west', out_mat=2)
    cut = []
    for ob in kit.pieces(WW):                            # (full-thickness pieces that stand on the house floor)
        b = RV.bbox(ob)
        if b[4] < ENTRY_C - 0.05 and b[5] > ENTRY_C + 0.05 and -0.01 < b[2] < 7.9 \
                and abs(b[0] - WW.lo) < 0.02 and abs(b[1] - WW.hi) < 0.02:
            kit.reshape(ob, z1=ENTRY_C)
            new = kit.wall(ctx, f'{re.sub(r"^[0-9]+ ", "", ob.name)} (beside the entry recess)', WR, ENTRY_C, b[5],
                           y0=b[2], y1=b[3], like=ob)
            cut.append((ob.name, _r(RV.bbox(new))))
    out['west wall divided'] = cut

    # ---- every wall face of the recess in the entry's wood cladding
    clad_n = {}
    for ob in list(bpy.data.objects):
        if ob.type != 'MESH' or not len(ob.data.polygons) or SKIRT.search(ob.name) \
                or not any(c.name in (COLL_SHELL, COLL_EXT) for c in ob.users_collection) \
                or not ob.data.materials or ob.data.materials[0] is not ctx.mat('paint_wall'):
            continue
        hit = [(p, _recess_face(n, c)) for p, n, c in _faces(ob)]
        hit = [(p, f) for p, f in hit if f]
        if not hit:
            continue
        _own(ob)
        k = _slot(ob, 'wood_cladding', ctx)
        for p, f in [(ob.data.polygons[q.index], f) for q, f in hit]:
            if p.material_index != k:
                p.material_index = k
                clad_n[f] = clad_n.get(f, 0) + 1
    out['faces clad'] = clad_n

    # ---- no baseboard in the recess (the foyer's and Bedroom 3's runs ran on along its side walls, and the entry
    # wall carried one outside)
    WB = kit.Wall('z', 15.085, REC_X0)
    WE_ = kit.Wall('x', RS.V19_WALLS['entry']['box'][4], REC_Z0)
    out['baseboards removed'] = {
        'east face': kit.strip_baseboard(WW, 'west', RS.V19_WALLS['entry']['box'][4], REC_Z_E + 0.2),
        'west face': kit.strip_baseboard(WB, 'east', ENTRY_C, REC_Z_W + 0.2),
        'back face': kit.strip_baseboard(WE_, 'south', REC_X0 - 0.4, REC_X1 + 0.4)}
    return out


SKIRT = re.compile(r'skirting|baseboard|plinth block', re.I)


# ---------------------------------------------------------------------------------------------- fit-out
def _arc_patch(ctx, name, cx, cz, r, a0, a1, y0, y1, mat, coll, seg=10, thick=0.004):
    """A label or a plate lying on a cylinder's surface: angles in degrees on the plan, 0 = +x, 90 = +z."""
    verts, faces = [], []
    for k in range(seg + 1):
        a = math.radians(a0 + (a1 - a0) * k / seg)
        for rr in (r, r + thick):
            for y in (y0, y1):
                verts.append(tuple(ft2bl(cx + rr * math.cos(a), y, cz + rr * math.sin(a))))
    for k in range(seg):
        b, n = 4 * k, 4 * (k + 1)
        faces += [(b + 2, n + 2, n + 3, b + 3), (b, b + 1, n + 1, n), (b + 1, b + 3, n + 3, n + 1), (b, n, n + 2, b + 2)]
    faces += [(0, 2, 3, 1), (4 * seg, 4 * seg + 1, 4 * seg + 3, 4 * seg + 2)]
    ob = ctx.mesh_object(name, verts, faces, mat, coll)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.shade_smooth()
    try:
        ob.data.set_sharp_from_angle(angle=math.radians(40))
    except Exception:
        pass
    return ob


def water_heater(ctx):
    """V19-OUTSIDE-19: A2.1 draws "WH", a 1'-8" circle in the garage's north-east corner. A floor-standing gas tank
    water heater: white enamelled jacket 4'-9" tall on an 18 in steel stand on the garage floor (stand top 0.583,
    tank top about 5.363), drip pan, draft hood and 4 in flue to the ceiling, cold and hot copper lines from the
    top into the north wall with a shut-off on the cold side, relief valve with its discharge pipe, gas control
    with its supply from the east wall, drain valve, labels, and two straps round the tank anchored to the north
    wall. (The wall-hung unit on the west wall is not built any more.)"""
    from .zones import hall_entry_garage_lib as HL
    ctx.coll(C_GAR, ZONE)
    cx, cz = GS.WATER_HEATER_C
    r = GS.WATER_HEATER_D / 2
    g = GS.FLOOR_Y
    ys = g + GS.WATER_HEATER_STAND                         # top of the stand
    H = GS.WATER_HEATER_TANK
    yt = ys + 0.03 + H                                     # top of the tank (it stands in the pan, on 3/8 in feet)
    hs = GS.WATER_HEATER_STAND_HALF
    enamel = _mat('wh_enamel', '#e8e8e4', rough=0.32, coat=0.35)
    rim = _mat('wh_rim', '#7d8084', rough=0.4, metal=0.6)
    galv = _mat('conduit', '#a9abab', rough=0.35, metal=0.9)
    steel = _mat('steel_powder', '#55585b', rough=0.45, metal=0.6)
    copper = _mat('copper', '#b87352', rough=0.3, metal=1.0)
    brass = _mat('wh_brass', '#b5a268', rough=0.35, metal=1.0)
    dark = _mat('plastic_dark', '#3a3c3e', rough=0.45)
    red = _mat('wh_red', '#b3261e', rough=0.4)
    yellow = _mat('wh_gas_yellow', '#d9b21c', rough=0.45)
    label = _mat('wh_label', '#f2e9a8', rough=0.6)
    plate = _mat('wh_plate', '#d9d9d6', rough=0.5)
    iron = _mat('wh_black_iron', '#2b2c2e', rough=0.55, metal=0.7)
    n = 'water heater'

    def cyl(name, p0, p1, rad, mat, verts=16):
        return HL.cyl_between(ctx, name, p0, p1, rad, C_GAR, mat, verts)

    # ---- stand: steel top, four legs, rails
    ctx.box(f'{n} stand top', cx - hs, cx + hs, ys - 0.06, ys, cz - hs, cz + hs, steel, C_GAR, 0.012, 2)
    lg = 0.12
    for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        x0, z0 = cx + sx * (hs - 0.03), cz + sz * (hs - 0.03)
        ctx.box(f'{n} stand leg {i}', min(x0, x0 - sx * lg), max(x0, x0 - sx * lg), g, ys - 0.06,
                min(z0, z0 - sz * lg), max(z0, z0 - sz * lg), steel, C_GAR, 0.008, 2)
        ctx.box(f'{n} stand foot {i}', min(x0 + sx * 0.02, x0 - sx * (lg + 0.02)), max(x0 + sx * 0.02, x0 - sx * (lg + 0.02)),
                g, g + 0.02, min(z0 + sz * 0.02, z0 - sz * (lg + 0.02)), max(z0 + sz * 0.02, z0 - sz * (lg + 0.02)),
                steel, C_GAR)
    a, b = hs - 0.03 - lg, hs - 0.03
    for i, (x0, x1, z0, z1) in enumerate(((cx - a, cx + a, cz - b + 0.02, cz - b + 0.06), (cx - a, cx + a, cz + b - 0.06, cz + b - 0.02),
                                         (cx - b + 0.02, cx - b + 0.06, cz - a, cz + a), (cx + b - 0.06, cx + b - 0.02, cz - a, cz + a))):
        ctx.box(f'{n} stand rail {i}', x0, x1, g + 0.3, g + 0.42, z0, z1, steel, C_GAR)
        ctx.box(f'{n} stand apron {i}', x0, x1, ys - 0.2, ys - 0.06, z0, z1, steel, C_GAR)

    # ---- drip pan, tank
    pan = HL.lathe(ctx, f'{n} drip pan', [(r + 0.085, 0.0), (r + 0.1, 0.012), (r + 0.1, 0.14), (r + 0.088, 0.14), (r + 0.088, 0.022),
                                          (0.02, 0.022)], C_GAR, [galv], seg=72, smooth_profile=False)
    pan.location = ft2bl(cx, ys, cz)
    tank = HL.lathe(ctx, f'{n} tank', [(r - 0.03, 0.0), (r, 0.03), (r, H - 0.07), (r - 0.012, H - 0.025), (r - 0.05, H - 0.004),
                                       (r - 0.12, H), (0.03, H)], C_GAR, [enamel], seg=96, smooth_profile=False)
    tank.location = ft2bl(cx, ys + 0.03, cz)
    for k, (y0, y1) in enumerate(((ys + 0.03, ys + 0.11), (yt - 0.15, yt - 0.075))):
        band = HL.ring_mesh(ctx, f'{n} jacket band {k}', r + 0.002, 0.006, y1 - y0, C_GAR, [rim], seg=96, inner_mat=0, bottom_mat=0)
        band.location = ft2bl(cx, (y0 + y1) / 2, cz)

    # ---- draft hood and flue
    for k in range(3):
        an = math.radians(90 + 120 * k)
        px, pz = cx + 0.2 * math.cos(an), cz + 0.2 * math.sin(an)
        cyl(f'{n} draft hood leg {k}', (px, yt - 0.01, pz), (px, yt + 0.13, pz), 0.012, galv, 12)
    hood = HL.lathe(ctx, f'{n} draft hood', [(0.3, 0.0), (0.31, 0.012), (0.19, 0.2), (0.167, 0.22), (0.167, 0.34), (0.16, 0.34),
                                             (0.16, 0.215), (0.29, 0.012)], C_GAR, [galv], seg=64, cap_bottom=False,
                    smooth_profile=False)
    hood.location = ft2bl(cx, yt + 0.12, cz)
    yf0 = yt + 0.12 + 0.3
    ctx.cylinder(f'{n} flue', (cx, (yf0 + GS.CEILING_Y) / 2, cz), 0.167, GS.CEILING_Y - yf0, galv, C_GAR, verts=48)
    for k, yb in enumerate((yf0 + 0.05, (yf0 + GS.CEILING_Y) / 2 + 0.2)):
        ctx.cylinder(f'{n} flue joint {k}', (cx, yb, cz), 0.173, 0.05, galv, C_GAR, verts=48)
    ctx.cylinder(f'{n} flue ceiling collar', (cx, GS.CEILING_Y - 0.012, cz), 0.3, 0.024, galv, C_GAR, verts=48)

    # ---- cold and hot lines: up from the top, back into the north wall
    zw = GS.GZ0
    yl = yt + 0.95
    for tag, dx, m in (('hot', -0.33, copper), ('cold', 0.33, copper)):
        x, z = cx + dx, cz - 0.24
        cyl(f'{n} {tag} nipple', (x, yt - 0.01, z), (x, yt + 0.09, z), 0.05, galv, 20)
        cyl(f'{n} {tag} nut', (x, yt + 0.09, z), (x, yt + 0.15, z), 0.058, brass, 6)
        cyl(f'{n} {tag} riser', (x, yt + 0.15, z), (x, yl, z), 0.036, m, 20)
        cyl(f'{n} {tag} elbow', (x, yl - 0.045, z), (x, yl + 0.045, z), 0.045, m, 20)
        cyl(f'{n} {tag} run', (x, yl, z + 0.03), (x, yl, zw + 0.005), 0.036, m, 20)
        cyl(f'{n} {tag} escutcheon', (x, yl, zw + 0.001), (x, yl, zw + 0.02), 0.1, 'chrome', 32)
    xv, zv, yv = cx + 0.33, cz - 0.24, yt + 0.5              # shut-off on the cold riser
    cyl(f'{n} cold valve body', (xv, yv - 0.07, zv), (xv, yv + 0.07, zv), 0.062, brass, 20)
    cyl(f'{n} cold valve stem', (xv, yv, zv), (xv, yv, zv + 0.1), 0.022, brass, 12)
    ctx.box(f'{n} cold valve handle', xv - 0.03, xv + 0.03, yv - 0.02, yv + 0.3, zv + 0.1, zv + 0.125, red, C_GAR, 0.008, 2)

    # ---- relief valve and its discharge pipe, on the west side (toward the room)
    yr = yt - 0.55
    xr = cx - r
    cyl(f'{n} relief valve', (xr + 0.02, yr, cz + 0.2), (xr - 0.13, yr, cz + 0.2), 0.05, brass, 16)
    ctx.box(f'{n} relief valve lever', xr - 0.14, xr - 0.02, yr + 0.05, yr + 0.07, cz + 0.17, cz + 0.23, steel, C_GAR, 0.004, 2)
    cyl(f'{n} relief elbow', (xr - 0.11, yr - 0.045, cz + 0.2), (xr - 0.11, yr + 0.045, cz + 0.2), 0.04, copper, 16)
    cyl(f'{n} relief discharge', (xr - 0.11, yr - 0.02, cz + 0.2), (xr - 0.11, g + 0.5, cz + 0.2), 0.03, copper, 16)

    # ---- gas control, burner door, supply line from the east wall, drain valve (south face, toward the room)
    yc = ys + 0.03 + 0.62
    _arc_patch(ctx, f'{n} burner door', cx, cz, r + 0.001, 68, 112, ys + 0.14, ys + 0.47, plate, C_GAR, thick=0.012)
    ctx.box(f'{n} gas control', cx - 0.17, cx + 0.17, yc, yc + 0.33, cz + r - 0.02, cz + r + 0.2, dark, C_GAR, 0.02, 3)
    cyl(f'{n} gas control knob', (cx - 0.02, yc + 0.33, cz + r + 0.1), (cx - 0.02, yc + 0.39, cz + r + 0.1), 0.085, red, 32)
    cyl(f'{n} gas control dial', (cx + 0.09, yc + 0.17, cz + r + 0.2), (cx + 0.09, yc + 0.17, cz + r + 0.225), 0.05, plate, 24)
    xg = GS.GX1                                              # the east wall's face
    yg = yc + 0.16
    cyl(f'{n} gas flex', (cx + 0.17, yg, cz + r + 0.09), (cx + 0.72, yg, cz + r + 0.09), 0.026, yellow, 16)
    cyl(f'{n} gas flex nut', (cx + 0.17, yg, cz + r + 0.09), (cx + 0.23, yg, cz + r + 0.09), 0.036, brass, 6)
    cyl(f'{n} gas valve', (cx + 0.72, yg, cz + r + 0.09), (cx + 0.86, yg, cz + r + 0.09), 0.04, brass, 16)
    ctx.box(f'{n} gas valve handle', cx + 0.74, cx + 0.96, yg + 0.04, yg + 0.065, cz + r + 0.07, cz + r + 0.11, yellow, C_GAR,
            0.006, 2)
    cyl(f'{n} gas pipe', (cx + 0.86, yg, cz + r + 0.09), (xg - 0.005, yg, cz + r + 0.09), 0.03, iron, 16)
    cyl(f'{n} gas tee', (cx + 1.0, yg - 0.05, cz + r + 0.09), (cx + 1.0, yg + 0.05, cz + r + 0.09), 0.04, iron, 16)
    cyl(f'{n} gas drip leg', (cx + 1.0, yg - 0.05, cz + r + 0.09), (cx + 1.0, yg - 0.4, cz + r + 0.09), 0.03, iron, 16)
    cyl(f'{n} gas drip cap', (cx + 1.0, yg - 0.4, cz + r + 0.09), (cx + 1.0, yg - 0.45, cz + r + 0.09), 0.04, iron, 16)
    cyl(f'{n} gas escutcheon', (xg - 0.02, yg, cz + r + 0.09), (xg - 0.001, yg, cz + r + 0.09), 0.08, iron, 24)
    ad = math.radians(128)
    dxn, dzn = math.cos(ad), math.sin(ad)
    cyl(f'{n} drain valve', (cx + (r - 0.02) * dxn, ys + 0.28, cz + (r - 0.02) * dzn),
        (cx + (r + 0.14) * dxn, ys + 0.28, cz + (r + 0.14) * dzn), 0.035, brass, 16)
    cyl(f'{n} drain valve cap', (cx + (r + 0.14) * dxn, ys + 0.28, cz + (r + 0.14) * dzn),
        (cx + (r + 0.17) * dxn, ys + 0.28, cz + (r + 0.17) * dzn), 0.045, dark, 16)

    # ---- labels on the jacket
    _arc_patch(ctx, f'{n} energy label', cx, cz, r + 0.001, 122, 150, ys + 2.2, ys + 3.1, label, C_GAR, thick=0.002)
    _arc_patch(ctx, f'{n} rating plate', cx, cz, r + 0.001, 74, 106, ys + 1.5, ys + 2.3, plate, C_GAR, thick=0.002)
    _arc_patch(ctx, f'{n} warning label', cx, cz, r + 0.001, 80, 100, ys + 3.0, ys + 3.6, plate, C_GAR, thick=0.002)

    # ---- straps: a band round the tank in its upper and its lower third, both ends to the north wall
    sw = 0.125
    for k, ysr in enumerate((ys + 0.03 + H / 3, ys + 0.03 + 2 * H / 3)):
        band = HL.ring_mesh(ctx, f'{n} strap {k}', r + 0.006, 0.008, sw, C_GAR, [galv], seg=96, inner_mat=0, bottom_mat=0)
        band.location = ft2bl(cx, ysr, cz)
        for j, sx in enumerate((-1, 1)):
            xs = cx + sx * (r + 0.006)
            ctx.box(f'{n} strap {k} tail {j}', xs - 0.004, xs + 0.004, ysr - sw / 2, ysr + sw / 2, zw + 0.012, cz, galv, C_GAR)
            ctx.box(f'{n} strap {k} anchor {j}', xs - 0.09, xs + 0.09, ysr - 0.11, ysr + 0.11, zw, zw + 0.012, galv, C_GAR, 0.004, 2)
            cyl(f'{n} strap {k} bolt {j}', (xs + sx * 0.05, ysr, zw + 0.012), (xs + sx * 0.05, ysr, zw + 0.04), 0.026, steel, 6)
        ctx.box(f'{n} strap {k} tensioner', cx - 0.09, cx + 0.09, ysr - 0.05, ysr + 0.05, cz + r + 0.008, cz + r + 0.04, galv,
                C_GAR, 0.006, 2)
    return {'centre': _r((cx, cz)), 'diameter': round(2 * r, 4), 'stand top y': round(ys, 3), 'tank top y': round(yt, 3),
            'flue to y': GS.CEILING_Y, 'clear of east / north wall': _r((GS.GX1 - cx - r, cz - r - GS.GZ0))}


def switches(ctx):
    """V19-OUTSIDE-18, -22: the garage's light switch and the opener's button, on the garage face of the west
    wall on the latch (south) side of the foyer door D02, at their height above the HOUSE floor (the door stands
    on it). They follow the schedule's cut of D02 (z 31.718 .. 34.718, hinge north)."""
    from .zones import hall_entry_garage as HEG
    from .zones import hall_entry_garage_lib as HL
    d = RS.V19_DOORS['D02']
    latch = d['cut'][1] if d['hinge'] == 'north' else d['cut'][0]
    sgn = 1.0 if d['hinge'] == 'north' else -1.0
    zs, zb = latch + sgn * GS.SWITCH_OFF, latch + sgn * GS.BUTTON_OFF
    GW = HL.WEST_FACING_EAST(GS.GX0)                         # the garage face of the west wall; u = -z
    M = {'plastic_w': _mat('plastic_white', '#eeeeec', rough=0.3, coat=0.2)}
    HEG.switch_plate(ctx, M, GW, 'garage lights', -zs, GS.SWITCH_Y, 2, C_GAR)
    GW.box(ctx, 'opener button', -zb - 0.11, -zb + 0.11, 3.85, 4.2, 0.0, 0.05, M['plastic_w'], C_GAR, 0.015, 2)
    GW.box(ctx, 'opener button key', -zb - 0.07, -zb + 0.07, 3.9, 4.06, 0.05, 0.065, M['plastic_w'], C_GAR, 0.01, 2)
    return {'switch z': round(zs, 3), 'button z': round(zb, 3), 'y': GS.SWITCH_Y, 'D02 cut': _r(d['cut'])}


def curves(ctx):
    """The charger's cable and the coiled hose are curves, and the warp does not carry a curve: built before it,
    both hung outside the east wall (they did so in the eighteenth round's model). They are built here, on the
    pieces they belong to as the warp left those: the cable from the charger's body down in a loop to the
    connector in its holster, the hose on its hanger on the slat wall."""
    import random

    from .zones import hall_entry_garage_lib as HL
    RV = _rv()
    out = {}
    rubber = _mat('rubber_black', '#141414', rough=0.55)
    hose = _mat('hose_green', '#2c3a2c', rough=0.5)
    GE = HL.EAST_FACING_WEST(GS.GX1)                         # the garage face of the east wall; u = z
    body, con = bpy.data.objects.get('ev charger body'), bpy.data.objects.get('ev connector')
    if body is not None and con is not None:
        bb, cb = RV.bbox(body), RV.bbox(con)
        eu, ev0 = (bb[4] + bb[5]) / 2, bb[2]                 # the body's middle along the wall, its foot
        cu, cv = (cb[4] + cb[5]) / 2, cb[2]                  # the connector's middle, its foot
        k = (cu - eu) / 0.74                                 # the loop is drawn for a holster 0.74 ft from the body
        pts = [(eu, ev0 + 0.02, 0.1), (eu, ev0 - 0.7, 0.13), (eu + 0.08 * k, ev0 - 1.35, 0.17),
               (eu + 0.3 * k, ev0 - 1.62, 0.19), (eu + 0.58 * k, ev0 - 1.5, 0.17), (eu + 0.72 * k, ev0 - 0.9, 0.14),
               (cu, cv - 0.2, 0.13), (cu, cv, 0.13)]
        cab = HL.catmull([GE.pt(*p) for p in pts], 6)
        HL.tube(ctx, 'ev cable', cab, [0.04] * len(cab), C_GAR, rubber, 3)
        out['ev cable'] = {'from z': round(eu, 3), 'to z': round(cu, 3), 'lowest y': round(ev0 - 1.62, 3)}
    arm = bpy.data.objects.get('hose hanger arm')
    if arm is not None:
        ab = RV.bbox(arm)
        hu, hv = (ab[4] + ab[5]) / 2, ab[2] - 0.15           # the hanger's middle along the wall; the coil's datum
        pts = []
        turns = 7
        rngh = random.Random(4)
        radii = [0.52 + rngh.uniform(-0.05, 0.07) for _ in range(turns + 1)]
        for i in range(turns * 40 + 1):
            t = i / 40.0
            k = int(t)
            f = t - k
            r = radii[k] * (1 - f) + radii[min(k + 1, turns)] * f
            a = 2 * math.pi * t
            sag = 0.06 * (1 - math.cos(a)) * (0.5 + 0.5 * math.sin(1.3 * k))
            pts.append(GE.pt(hu + r * math.sin(a) * (1 + 0.04 * math.sin(2 * a)),
                             hv + 0.17 - r * (1 - math.cos(a)) - sag, 0.12 + 0.058 * t))
        HL.tube(ctx, 'hose coil', pts, [0.032] * len(pts), C_GAR, hose, 2)
        out['hose coil'] = {'at z': round(hu, 3), 'top y': round(hv + 0.17, 3)}
    return out


def fit_out(ctx):
    """The plan-feet share of the garage's fit-out. Only when the zone hall_entry_garage was built."""
    c = bpy.data.collections.get(C_GAR)
    if c is None or not len(c.objects):
        return 'zone hall_entry_garage not built: skipped'
    out = {}
    for f in (water_heater, switches, curves):
        try:
            out[f.__name__] = f(ctx)
        except Exception as e:
            traceback.print_exc()
            out[f.__name__] = f'FAILED: {e!r}'
    return out


STEPS = (vehicle_opening, floor, side_door, baseboards, street_corners, rear_corners, recess, fit_out)


def shell(ctx):
    """The garage and the entry recess after the warp: every part of STEPS, in order. Each part stands in its own
    try / except and is reported; the build goes on. A second call in one build does nothing."""
    if ctx.stats.get(DONE):
        return {'done': 'already, earlier in this build'}
    ctx.stats[DONE] = True
    out = {}
    for f in STEPS:
        try:
            out[f.__name__] = f(ctx)
        except Exception as e:                           # report, keep building
            traceback.print_exc()
            out[f.__name__] = f'FAILED: {e!r}'
        bpy.context.view_layer.update()
    return out
