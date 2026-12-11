"""Kitchen window W08's dressing, as in the owner's "kitchen window" references and on the opening that sheet
A3.0 draws (specification item V19-GREAT-10): a white painted casing with a back band up both jambs and round
the arched head, with its return into the reveal; two brass gooseneck sconces with brass dome shades on the
brick tile beside it; cafe curtains (semi-sheer striped linen on brass clip rings and a brass rod) at both
jambs, the middle 1'-8" open over the faucet.

The window itself (the arched hole in the east wall, the frame, the two sliding sashes with their grid bars and
the arched lite) is built after the warp by bl/rev19/great.py. The unit's frame is 0.30 deep on the wall's
centre line (bl/rev19/kit.py), so its room face stands on x 39.270. The window has no stool of its own: its sill
is at the worktop's height and the marble worktop runs into the reveal to the frame; that and the brick tile
round the hole are kitchen_dining_kitchen's, which reads the opening's numbers here.

ALL NUMBERS ARE FEET ON THE ARCHITECT'S PLAN (see kitchen_dining_kitchen.py): the opening from
bl/revision_spec.V19_WINDOWS['W08'], the east wall's room face x 39.195, 0.06 of brick tile on it.
"""
import math

import bmesh
import bpy

from .. import revision_spec as RS
from . import kitchen_dining_mats as KM
from .kitchen_dining_geo import Geo, P

_W = RS.V19_WINDOWS['W08']
WALL_E = _W['wall'][0]                      # 39.195: the wall's room face
SPL = 0.06
Z0, Z1 = _W['range']                        # 23.725, 28.725: the opening's jambs
SILL = _W['y'][0]                           # 3.000: the opening's sill, at the worktop's height
SPRING = _W['arch']['jamb_top']             # 6.000: the jambs end, the arched head springs
ARC_R = _W['arch']['radius']                # 3.625
ARC_C = _W['arch']['centre']                # (z 26.225, y 3.375); the crown is at 7.000
FRAME_X = _W['c'] - 0.15                    # 39.270: room face of the unit's frame
CASE_W = 0.27                               # casing width (3-1/4in)
CASE_T = 0.06
BAND = (0.07, 0.03)                         # back band on the casing's outer edge: width, proud of the casing
LINER_T = 0.081                             # the casing's return in the reveal (it covers the unit's own 0.079 liners)
FACE = WALL_E - SPL                         # brick face (the casing lies on it)
ROD_Y = 4.95                                # cafe rod's axis, level with the sashes' upper grid bar
CURTAIN_X = 39.0                            # mean plane of the cafe curtains
PANEL_W = 1.65                              # each curtain panel, from its jamb
TOP = 3.0
WHITE = 'window_white'                      # casing: the frame's satin white
SCONCE_Z = (Z0 - 0.995, Z1 + 0.995)         # 22.730 and 29.720: 1'-0" outside each jamb
SCONCE_Y = 6.55                             # backplates' centre


def arch(n=24):
    """The opening's arched head as n chords: [(z, y)] from the north spring over the crown to the south spring."""
    cz, cy = ARC_C
    half = math.asin((Z1 - Z0) / 2 / ARC_R)
    return [(cz + ARC_R * math.sin(-half + 2 * half * k / n), cy + ARC_R * math.cos(-half + 2 * half * k / n))
            for k in range(n + 1)]


def outline(n=24):
    """The opening's edge from the sill up the north jamb, round the head and down the south jamb: [(z, y)]."""
    return [(Z0, SILL)] + arch(n) + [(Z1, SILL)]


def curtains():
    """(z0, z1) of the two cafe curtain panels."""
    return (Z0, Z0 + PANEL_W), (Z1 - PANEL_W, Z1)


def build(ctx, g: Geo):
    col = g.sub('kd window')
    lights = g.sub('kd_lights')
    brass = KM.brass()
    _casing(g, WHITE, col)
    sc = _sconces(g, brass, col, lights)
    _cafe(g, brass, col)
    return {'casing': WHITE, 'arch_crown_y': round(ARC_C[1] + ARC_R, 3), 'sconces': sc,
            'sconces_z': [round(z, 3) for z in SCONCE_Z], 'rod_y': ROD_Y,
            'cafe_panels_z': [[round(v, 3) for v in p] for p in curtains()]}


def _sweep(g, name, path, profile, mat, col, bevel=0.006):
    """Sweep a closed section along a path in the east wall's elevation. path: [(z, y), ...], walked with the
    opening on the right-hand side (up the north jamb, over the head, down the south jamb). profile: [(n, w), ...]
    with n = distance from the path away from the opening and w = distance from the brick face into the room.
    Corners of the path are true mitres; both ends are closed."""
    m = len(path)
    norms = []
    for (za, ya), (zb, yb) in zip(path, path[1:]):
        L = math.hypot(zb - za, yb - ya)
        norms.append((-(yb - ya) / L, (zb - za) / L))            # away from the opening
    offs = []
    for i in range(m):
        if i == 0:
            offs.append(norms[0])
        elif i == m - 1:
            offs.append(norms[-1])
        else:
            a, b = norms[i - 1], norms[i]
            s = 1.0 + a[0] * b[0] + a[1] * b[1]
            offs.append(((a[0] + b[0]) / s, (a[1] + b[1]) / s))
    bm = bmesh.new()
    rings = [[bm.verts.new(P(FACE - w, y + oy * n, z + oz * n)) for n, w in profile] for (z, y), (oz, oy) in zip(path, offs)]
    k = len(profile)
    for A, B in zip(rings, rings[1:]):
        for i in range(k):
            j = (i + 1) % k
            bm.faces.new((A[i], A[j], B[j], B[i]))
    bm.faces.new(rings[0])
    bm.faces.new(list(reversed(rings[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(g._mat(mat))
    me.shade_smooth()
    try:
        me.set_sharp_from_angle(angle=math.radians(40))
    except Exception:
        pass
    ob = g._link(bpy.data.objects.new(name, me), col)
    if bevel:
        g.bevel_mod(ob, bevel, 2, harden=True)
    return ob


def _casing(g, paint, col):
    """Flat casing with a back band on the brick face, up both jambs from the worktop and round the arched head
    (concentric with it, mitred at the springs), and its return in the reveal from the casing's face to the
    unit's frame: one section swept along the opening's edge, all in `paint`."""
    wf = FACE - FRAME_X                        # the frame's room face, behind the brick face
    section = [(-LINER_T, wf), (-LINER_T, CASE_T), (CASE_W, CASE_T), (CASE_W, CASE_T + BAND[1]),
               (CASE_W + BAND[0], CASE_T + BAND[1]), (CASE_W + BAND[0], 0.0), (0.0, 0.0), (0.0, wf)]
    _sweep(g, 'kd W08 casing panel', outline(32), section, paint, col)


def _sconces(g, brass, col, lights):
    """Brass gooseneck sconces with brass dome shades (white inside) on the brick tile, one beside each jamb."""
    from ..lighting import emitter
    bulb = emitter('kd_sconce_bulb', 2700, 30.0)
    inner = KM.stoneware('shade_enamel', '#f1ede4', 0.3, 0.2)
    n = 0
    for z in SCONCE_Z:
        x0 = FACE
        yb = SCONCE_Y
        g.cyl_axis('kd sconce backplate', (x0, yb, z), (x0 - 0.035, yb, z), 0.15, brass, 40, col)
        g.cyl_axis('kd sconce knuckle', (x0 - 0.035, yb, z), (x0 - 0.10, yb, z), 0.035, brass, 20, col)
        R = 0.3
        xs = x0 - 0.10
        pts = [(xs, yb, z), (xs - 0.12, yb, z)]
        cx, cy = xs - 0.12, yb - R
        for k in range(1, 13):
            a = math.pi / 2 * k / 12
            pts.append((cx - R * math.sin(a), cy + R * math.cos(a), z))
        g.tube('kd sconce arm', pts, 0.022, brass, col)
        sx, sy = cx - R, cy                           # shade fitter top (arm end)
        g.cyl('kd sconce fitter', sx, sy - 0.07, sy + 0.005, z, 0.045, brass, 24, col)
        # dome shade: brass outside, white enamel inside (two surfaces 3 mm apart)
        prof = [(0.05, 0.0), (0.09, -0.01), (0.16, -0.05), (0.22, -0.11), (0.27, -0.18), (0.30, -0.23), (0.31, -0.255)]
        g.lathe('kd sconce shade', [(r, sy - 0.07 + y) for r, y in prof], sx, z, brass, 48, col, sharp_deg=70)
        g.lathe('kd sconce shade lining', [(max(r - 0.01, 0.0), sy - 0.07 + y - 0.006) for r, y in prof], sx, z, inner, 48, col,
                sharp_deg=70)
        g.lathe('kd sconce bulb', [(0.0, 0.0), (0.035, 0.01), (0.05, 0.05), (0.045, 0.1), (0.02, 0.13), (0.0, 0.135)][::-1],
                sx, z, bulb, 24, col, y_base=sy - 0.07 - 0.20)
        g.point_light('kd sconce light', sx, sy - 0.2, z, 7.0, 2700, 0.06, lights)
        n += 1
    return n


def _cafe(g, brass, col):
    """Brass cafe rod on two brackets on the casing's legs, across the window; a gathered linen panel on clip
    rings at each jamb, from the rod to 1in over the worktop."""
    sheer = KM.linen_sheer()
    rx = CURTAIN_X - 0.005
    zr0, zr1 = Z0 - CASE_W / 2 - 0.05, Z1 + CASE_W / 2 + 0.05
    g.cyl_axis('kd cafe curtain rod', (rx, ROD_Y, zr0), (rx, ROD_Y, zr1), 0.02, brass, 20, col)
    for z in (Z0 - CASE_W / 2, Z1 + CASE_W / 2):
        g.cyl_axis('kd cafe curtain rod bracket', (FACE - CASE_T, ROD_Y, z), (rx, ROD_Y, z), 0.016, brass, 12, col)
        g.cyl_axis('kd cafe curtain rod bracket rose', (FACE - CASE_T, ROD_Y, z), (FACE - CASE_T - 0.02, ROD_Y, z), 0.045, brass, 24, col)
    for zz in (zr0, zr1):
        g.cyl_axis('kd cafe curtain rod finial', (rx, ROD_Y, zz), (rx, ROD_Y, zz + (0.05 if zz > Z1 else -0.05)),
                   0.032, brass, 20, col)
    top, hem = ROD_Y - 0.085, TOP + 1.0 / 12.0
    n = 8
    for i, (za, zb) in enumerate(curtains()):
        clips = [za + 0.05 + (zb - za - 0.1) * k / (n - 1) for k in range(n)]
        _panel(g, f'kd cafe curtain panel {i}', za, zb, top, hem, sheer, col, clips, seed=i)
        for zc in clips:
            g.cyl_axis('kd cafe curtain ring', (rx, ROD_Y, zc - 0.007), (rx, ROD_Y, zc + 0.007), 0.034, brass, 20, col)
            g.cyl_axis('kd cafe curtain clip', (rx, ROD_Y - 0.034, zc), (rx, top - 0.004, zc), 0.006, brass, 8, col)


def _panel(g, name, z0, z1, y0, y1, mat, col, clips, seed=0):
    """Gathered linen panel hung from clip rings: the classic ring-top ripple, the cloth passing
    through the clip plane at each clip and bellying alternately in and out between clips (so every
    clip grips the cloth), each fold with its own depth. Toward the hem the folds soften and drift a
    little, with a finer irregular gather mixed in, and the panel sways slightly."""
    import random
    rnd = random.Random(31 + seed)
    nz, ny = 160, 26
    span = z1 - z0
    # fold anchors: the panel edges and the clips; each interval between anchors is one fold
    anchors = [z0] + list(clips) + [z1]
    amps = [rnd.uniform(0.75, 1.0) * (1 if k % 2 else -1) for k in range(len(anchors) - 1)]
    drift = [rnd.uniform(-0.12, 0.12) for _ in amps]
    fine = [(rnd.uniform(0.06, 0.1), rnd.uniform(0, 2 * math.pi)) for _ in range(3)]

    def ripple(zz, t):
        for k in range(len(anchors) - 1):
            a, b = anchors[k], anchors[k + 1]
            if zz <= b or k == len(anchors) - 2:
                # the fold's crest slides a little along z toward the hem (cloth relaxes unevenly)
                u = (zz - a) / max(b - a, 1e-6)
                u = min(max(u + drift[k] * t * math.sin(math.pi * u), 0.0), 1.0)
                return amps[k] * math.sin(math.pi * u)
        return 0.0
    bm = bmesh.new()
    grid = []
    for j in range(ny + 1):
        t = j / ny
        y = y0 + (y1 - y0) * t
        amp = 0.052 - 0.014 * t                    # ~5/8in folds at the clips, softer at the hem
        row = []
        for i in range(nz + 1):
            s = i / nz
            zz = z0 + span * s
            edge = min(s, 1 - s) * span
            fade = min(1.0, 0.45 + edge / 0.2)
            irr = sum(0.004 * t * math.sin(2 * math.pi * zz / p + ph) for p, ph in fine)
            x = CURTAIN_X + amp * fade * ripple(zz, t) + irr + 0.004 * math.sin(2.3 * t + seed) * t
            row.append(bm.verts.new(P(x, y, zz)))
        grid.append(row)
    for j in range(ny):
        for i in range(nz):
            bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
    ob = g.from_bmesh(name, bm, mat, col, smooth=True)
    m = ob.modifiers.new('Solidify', 'SOLIDIFY')
    m.thickness = 0.004 * 0.3048
    m.offset = 0.0
    return ob
