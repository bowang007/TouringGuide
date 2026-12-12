"""Stained-cedar sectional vehicle door in three by four flat panels (sheet A3.0; the owner chose the cedar), its
inside hardware (tracks, torsion spring, opener), the black lantern sconces flanking the door, the other
exterior wall sconces and the "1095" house number (runs inside Blender)."""
import math
import random

import bmesh
import bpy

from ..common import FT, ft2bl
from .. import garage_spec as GS         # the vehicle door's numbers and the garage floor's level
from . import exterior_layout as L
from .exterior_util import MB, coll, emit_mat, flat_mat
from .. import lighting

SUB = 'garage_door'

# Nineteenth round (sheets A2.1 and A3.0, V19-OUTSIDE-21): the vehicle door D15. The wall opening is 15'-0" x 7'-0"
# (x 22.828 .. 37.828) and stands on the GARAGE floor, 11 in below the house floor; a 1 in jamb board stands on each
# of its ends and under its head, and the door, 14'-10" x 6'-11", sits on the wall's inside face: 3 panels wide by
# 4 high, flat, in the stained cedar of the earlier door, no glass, shown closed. Every height in door() and
# hardware() is written above the garage floor; _seat() puts the built pieces down on it.
OX0, OX1 = GS.VEHICLE_DOOR_X             # the door between its jamb boards: x 22.911 .. 37.745
RX0, RX1 = GS.VEHICLE_RO_X               # the wall opening
Y0 = GS.FLOOR_Y                          # the garage floor (house floor = 0)
OH = GS.VEHICLE_Y[1] - Y0                # the opening's height above the garage floor: 7.0
CEIL = GS.CEILING_Y - Y0 - 0.005         # the garage ceiling above its floor (8'-11"): hanger straps end on it
JAMB = GS.VEHICLE_JAMB
XC = (OX0 + OX1) / 2                     # door centre line (torsion shaft, opener rail)
WALL_IN = L.GARAGE_WALL_IN               # interior face of the garage front wall
DZ0, DZ1 = GS.VEHICLE_DOOR_Z             # the door's thickness; DZ1 = its street face, on the wall's inside face
DX0, DX1 = OX0, OX1
DY0, DY1 = 0.03, GS.VEHICLE_DOOR_Y[1] - Y0        # above the bottom seal .. the door's top, 6'-11"
ZC = (DZ0 + DZ1) / 2
NSEC = 4                                 # sections: one per row of panels
GAP = 0.012                              # section joint (sealed by a recessed rubber tongue)
PANELS_X = GS.VEHICLE_PANELS_X           # three panels wide
PANELS_Y = tuple((a - Y0, b - Y0) for a, b in GS.VEHICLE_PANELS_Y)      # four high, above the garage floor
JOINTS_Y = tuple(y - Y0 for y in GS.VEHICLE_SECTIONS_Y)                 # the joints, in the middle of the rails
PANEL_REC = GS.VEHICLE_PANEL_REC         # panel faces sit 3/8 in behind the frame's faces (both sides)
CEDAR = '#987452'                        # warm honey-brown semi-transparent stain on western red cedar
HOUSE_NUMBER_H = 4.5 / 12.0              # the digits of "1095" on the garage's west pier, under the west lantern
HOUSE_NUMBER_Y = 3.85                    # their middle: 4'-9" above the landing in front of the pier; their tops
#                                          5 1/2 in under the lantern's drop (4.51)
FRAME_TONE = 0.84                        # stiles / rails take the stain a little darker


def _sec_y(s):
    """y range of section s (0 = the lowest), above the garage floor."""
    lo = DY0 if s == 0 else JOINTS_Y[s - 1] + GAP / 2
    hi = DY1 if s == NSEC - 1 else JOINTS_Y[s] - GAP / 2
    return lo, hi


class _Wood(MB):
    """MB that records a per-face 'gd' attribute (random, grain direction, tone) for the cedar shader:
    each board gets its own cut of the veneer and its own tone; rails run their grain horizontally."""

    def __init__(self, seed):
        super().__init__()
        self.gd = []
        self.rng = random.Random(seed)

    def piece(self, x0, x1, y0, y1, z0, z1, horizontal, tone, rnd=None):
        n = len(self.f)
        self.box(x0, x1, y0, y1, z0, z1)
        v = (self.rng.random() if rnd is None else rnd, 1.0 if horizontal else 0.0, tone)
        self.gd.extend([v] * (len(self.f) - n))

    def emit(self, ctx, name, mat, bevel, segments=2):
        ob = self.obj(ctx, name, mat, SUB, bevel=bevel, segments=segments)
        me = ob.data
        if len(me.polygons) == len(self.gd):
            at = me.attributes.new('gd', 'FLOAT_VECTOR', 'FACE')
            at.data.foreach_set('vector', [c for v in self.gd for c in v])
        else:
            print(f'[exterior] {name}: face count changed ({len(me.polygons)} != {len(self.gd)}); no grain attribute')
        return ob


def cedar_material(ctx):
    """Z_garage_cedar: semi-transparent warm-brown stain on clear vertical-grain western red cedar.
    World-space planar mapping (no UVs, MATERIALS.md); the per-face 'gd' attribute picks the grain
    direction (planks and stiles vertical, rails horizontal), a different cut of the veneer per board
    and the board's tone. Ash (fine straight grain, the clear boards) and teak (some figure and small
    knots) veneers graded to the stain colour; satin oil finish."""
    name = 'Z_garage_cedar'
    m = bpy.data.materials.get(name)
    if m is not None:
        return m
    g = None
    try:
        from .. import materials_pbr as P
        g = P._G('wood_cladding')
        g.m.name = name
        fr = g.frame()
        a, b, A, B = g.planar()
        at = g.new('ShaderNodeAttribute', attribute_type='GEOMETRY', attribute_name='gd')
        rnd, hdir, tone = g.sep(at.outputs['Vector'])
        h = fr['horiz']
        al = g.lerp(g.lerp(b, a, hdir), a, h)          # along the grain
        ac = g.lerp(g.lerp(a, b, hdir), b, h)          # across the grain
        Al = g.vmix(g.vmix(B, A, hdir), A, h)
        Ac = g.vmix(g.vmix(A, B, hdir), B, h)
        al = g.mad(rnd, 23.7, al)
        ac = g.mad(rnd, 11.3, ac)
        target = P._hexlin(CEDAR)
        # clear boards: ash's fine straight grain (as the house's cedar cladding) - sapele's wide pale
        # ribbon band made whole planks read ~25% lighter; figured boards: teak
        sS = g.sample('ash_veneer', al, ac, Al, Ac, 0.8, grain='u', stretch=1.6)
        sT = g.sample('teak_veneer', al, ac, Al, Ac, 0.8, grain='u', stretch=1.5)
        if sS and sT:
            pick = g.gt(g.fract(g.mul(rnd, 7.13)), 0.62)
            col = g.cmix(g.grade(sS['color'], sS['mean'], target, 1.9, sat=0.7),
                         g.grade(sT['color'], sT['mean'], target, 1.2, sat=0.9), pick)
            rough = g.lerp(g.rough_from(sS, 0.5, 0.35), g.rough_from(sT, 0.5, 0.35), pick)
            pert = g.vmix(sS['pert'], sT['pert'], pick)
        else:
            n, _ = g.noise(g.vec(g.mul(al, 3.0), g.mul(ac, 60.0), 0.0), 1.0, detail=6.0, rough=0.6)
            col = g.vscale(target, g.remap(n, 0.2, 0.8, 0.82, 1.15))
            rough, pert = 0.5, None
        col = g.vscale(col, tone)
        # slight per-board warmth and a soft weathering cloud so the stain is not paint-flat
        q = g.fract(g.mul(rnd, 3.71))
        col = g.cmix(col, g.vm('MULTIPLY', col, (1.06, 0.98, 0.9)), g.mul(q, 0.5))
        cl, _ = g.noise(fr['P'], 0.9, detail=3.0)
        col = g.vscale(col, g.remap(cl, 0.3, 0.7, 0.95, 1.04))
        nrm = g.normal(pert, 0.45)
        return g.finish(g.bsdf(col, rough, 0.0, nrm, **{'Coat Weight': 0.1, 'Coat Roughness': 0.3}))
    except Exception as e:
        print('[exterior] cedar material fallback:', repr(e))
        if g is not None and g.m is not None:
            bpy.data.materials.remove(g.m)
        return flat_mat('Z_garage_cedar_flat', CEDAR, 0.5)


def _glass(name, tint, f0=0.04):
    m = bpy.data.materials.get(name)
    if m is not None:
        return m
    from .. import materials
    return materials.thin_glass(name, tint=tint, f0=f0)


def door(ctx):
    """The vehicle door, closed: four sections of flat stiles and rails with three flat panels each, set 3/8 in
    back; the 1 in jamb boards and the head board that line the wall opening; section joints, the bottom seal and
    the inside hardware of the sections. Each panel is an object of its own (`ext garage door panels r<row>
    c<column>`, rows from the foot, columns from the west), so that a box dump shows the twelve."""
    frame = _Wood(11)
    hw = MB()
    seal = MB()
    cedar = cedar_material(ctx)
    zp0, zp1 = DZ0 + PANEL_REC, DZ1 - PANEL_REC          # panel faces (inside / street)
    stiles = [(DX0, PANELS_X[0][0])] + [(PANELS_X[c][1], PANELS_X[c + 1][0]) for c in range(len(PANELS_X) - 1)] \
        + [(PANELS_X[-1][1], DX1)]
    for s in range(NSEC):
        y0, y1 = _sec_y(s)
        py0, py1 = PANELS_Y[s]
        # frame: full-width rails (horizontal grain) and stiles between them (vertical grain)
        frame.piece(DX0, DX1, y0, py0, DZ0, DZ1, True, FRAME_TONE * frame.rng.uniform(0.95, 1.05))
        frame.piece(DX0, DX1, py1, y1, DZ0, DZ1, True, FRAME_TONE * frame.rng.uniform(0.95, 1.05))
        for xs0, xs1 in stiles:
            frame.piece(xs0, xs1, py0, py1, DZ0, DZ1, False, FRAME_TONE * frame.rng.uniform(0.95, 1.05))
        for c, (px0, px1) in enumerate(PANELS_X):
            # one flat panel that fills the opening between its stiles and rails; its grain runs along its length
            panel = _Wood(23 + 7 * s + c)
            panel.piece(px0, px1, py0, py1, zp0, zp1, True, panel.rng.uniform(0.95, 1.05))
            panel.emit(ctx, f'ext garage door panels r{s} c{c}', cedar, bevel=0.0)
        # section joint: recessed rubber tongue in the gap (no daylight through the joint)
        if s < NSEC - 1:
            seal.box(DX0 + 0.02, DX1 - 0.02, y1 - 0.01, y1 + GAP + 0.01, DZ0 + 0.03, DZ1 - 0.03)
        # inside hardware: hinges on the intermediate stiles across each joint; at the ends the end hinge
        # doubles as the roller bracket
        if s > 0:
            for xs0, xs1 in stiles[1:-1]:
                xh = (xs0 + xs1) / 2
                hw.box(xh - 0.13, xh + 0.13, y0 - 0.2, y0 + 0.2, DZ0 - 0.035, DZ0)
        for xe, sgn in ((DX0, -1), (DX1, 1)):
            yr = y0 + (0.25 if s == 0 else 0.0)
            hw.box(xe - sgn * 0.32, xe + sgn * 0.02, yr - 0.14, yr + 0.14, DZ0 - 0.05, DZ0)
    # bottom astragal seal, on the slab
    seal.box(DX0 + 0.02, DX1 - 0.02, 0.0, DY0 + 0.02, DZ0 + 0.02, DZ1 - 0.02)
    # inside lift handle on the bottom rail
    hw.box(XC - 0.14, XC + 0.14, 1.0, 1.06, DZ0 - 0.11, DZ0 - 0.05)
    hw.box(XC - 0.14, XC - 0.08, 1.0, 1.06, DZ0 - 0.05, DZ0)
    hw.box(XC + 0.08, XC + 0.14, 1.0, 1.06, DZ0 - 0.05, DZ0)
    frame.emit(ctx, 'ext garage door frame', cedar, bevel=0.006, segments=1)
    hw.obj(ctx, 'ext garage door hinges', 'black_metal', SUB, bevel=0.008, segments=1)
    seal.obj(ctx, 'ext garage door seal', flat_mat('Z_exterior_rubber', '#121212', 0.8), SUB)
    # the jamb boards between the wall's ends (15'-0") and the door (14'-10"), and the head board over the door,
    # through the wall's whole thickness and finished like its reveal: stucco down to the screed line the site
    # zone gives the walls, the foundation's concrete below it
    foot = min(max(L.SCREED_Y - Y0, 0.0), OH)            # the screed line above the garage floor
    jb, jf = MB(), MB()
    for xa, xb in ((RX0, OX0), (OX1, RX1)):
        jb.box(xa, xb, foot, OH, WALL_IN, L.GARAGE_FRONT)
        jf.box(xa, xb, 0.0, foot, WALL_IN, L.GARAGE_FRONT - 0.0104)
    jb.box(OX0, OX1, DY1, OH, WALL_IN, L.GARAGE_FRONT)
    jb.obj(ctx, 'ext garage door jamb boards', 'stucco', SUB)
    jf.obj(ctx, 'ext garage door jamb boards foot', 'foundation', SUB)
    # the door's edge seal. The door is exactly as wide and as high as the lined opening (14'-10" x 6'-11") and
    # stands behind the jamb boards and the head board, its eased edge on their back corner: a slanted line of
    # sight passed that corner into the garage (a bright hairline with the garage's lights on). A rubber seal
    # stands on the wall's inside face behind both jamb boards and the head board, against the door's edges; from
    # the street only its corner shows, in the joint between the door and the boards, so the door reads at its
    # drawn size. At the foot it joins the bottom seal, which stops short of the door's ends.
    es = MB()
    sw, sd = 0.05, 0.035                                   # the seal's section: along the wall, through it
    for xa, xb in ((OX0 - sw, OX0), (OX1, OX1 + sw)):
        es.box(xa, xb, 0.0, DY1 + sd, WALL_IN - sd, WALL_IN)
    es.box(OX0, OX1, DY1, DY1 + sd, WALL_IN - sd, WALL_IN)
    for xa, xb in ((OX0 - sw, OX0 + 0.022), (OX1 - 0.022, OX1 + sw)):
        es.box(xa, xb, 0.0, DY0, DZ0 + 0.02, WALL_IN - sd)
    es.obj(ctx, 'ext garage door edge seal', flat_mat('Z_exterior_rubber', '#121212', 0.8), SUB)


def _arc_track(mb, xc, z_vert, y_v_top, y_h, z_back, w=0.2, d=0.12, segs=7):
    """Vertical track (y 0.04..y_v_top) + radius + horizontal track at y_h back to z_back."""
    r = y_h - y_v_top
    mb.box(xc - w / 2, xc + w / 2, 0.04, y_v_top, z_vert - d / 2, z_vert + d / 2)      # it stands on the slab
    pz, py = z_vert, y_v_top
    for k in range(1, segs + 1):
        a = (math.pi / 2) * k / segs
        nz = z_vert - r + r * math.cos(a)
        ny = y_v_top + r * math.sin(a)
        cz, cy = (pz + nz) / 2, (py + ny) / 2
        seg_len = math.hypot(nz - pz, ny - py) + 0.02
        ang = math.atan2(ny - py, pz - nz)          # angle of the segment in the y/z plane
        # build an oriented box: along the segment in (z,y), width in x
        hl, hd = seg_len / 2, d / 2
        dz_, dy_ = -math.cos(ang), math.sin(ang)    # unit along segment (z,y)
        nz_, ny_ = -dy_, dz_                        # normal in (z,y)
        pts = []
        for (u, v) in ((-hl, -hd), (hl, -hd), (hl, hd), (-hl, hd)):
            pts.append((cz + dz_ * u + nz_ * v, cy + dy_ * u + ny_ * v))
        b = len(mb.v)
        for (zz, yy) in pts:
            mb.vert(xc - w / 2, yy, zz)
        for (zz, yy) in pts:
            mb.vert(xc + w / 2, yy, zz)
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
            mb.face([b + i for i in f])
        pz, py = nz, ny
    mb.box(xc - w / 2, xc + w / 2, y_h - d / 2, y_h + d / 2, z_back, pz)


def _bar(mb, x0, x1, pts, hd):
    """Flat bars through the points [(z, y), ...] in the y/z plane, x0 .. x1 wide, 2 hd deep, overlapping at bends."""
    for (za, ya), (zb, yb) in zip(pts[:-1], pts[1:]):
        ln = math.hypot(zb - za, yb - ya)
        uz, uy = (zb - za) / ln, (yb - ya) / ln          # along the bar
        nz, ny = -uy, uz                                  # across the bar (in the y/z plane)
        hl = ln / 2 + 0.03
        cz, cy = (za + zb) / 2, (ya + yb) / 2
        q = [(cz + uz * u + nz * v, cy + uy * u + ny * v) for u, v in ((-hl, -hd), (hl, -hd), (hl, hd), (-hl, hd))]
        b = len(mb.v)
        for xx in (x0, x1):
            for zz, yy in q:
                mb.vert(xx, yy, zz)
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
            mb.face([b + i for i in f])


def hardware(ctx):
    """Tracks, torsion spring assembly and the opener. Written above the garage floor like the door: the tracks,
    the shaft with its springs and drums and the opener's rail keep their heights against the door's head, which
    came down 11 in with the floor; the hanger straps reach up to the ceiling (8'-11" above this floor), and the
    opener's head stays on the ceiling, so its rail rises to it from the bracket over the door."""
    up = -Y0                                # how far the ceiling is above the old 8 ft, seen from this floor
    trk = MB()
    zt = DZ0 - 0.09                         # track centre line just inside the door face
    y_vt, y_h = 6.45, 7.35
    z_back = DZ0 - (OH + 1.6)
    for xc in (DX0 - 0.13, DX1 + 0.13):
        _arc_track(trk, xc, zt, y_vt, y_h, z_back)
        # jamb angle (flag) bolted to the wall face
        side = -1 if xc < XC else 1
        trk.box(xc + side * 0.1, xc + side * 0.16, 0.09, y_vt, zt, WALL_IN - 0.002)
        # rear hanger strap to the ceiling
        trk.box(xc - 0.03, xc + 0.03, y_h + 0.06, CEIL, z_back + 0.2, z_back + 0.35)
        # rollers (stem into track) at each section
        for s in range(NSEC):
            yr = _sec_y(s)[0] + (0.25 if s == 0 else 0.0)
            # (the stem reaches back into the end hinge / roller bracket on the door's inside face)
            trk.box(min(xc, (DX0 if side < 0 else DX1)), max(xc, (DX0 if side < 0 else DX1)), yr - 0.03, yr + 0.03,
                    zt - 0.03, DZ0 - 0.045)
    trk.obj(ctx, 'ext garage door tracks', flat_mat('Z_exterior_galv', '#9a9c9c', 0.45, 0.9), SUB, bevel=0.006,
            segments=1)
    # torsion spring assembly above the door (shaft, drums, springs, bearing plates)
    ys, zs = 7.62, WALL_IN - 0.33
    ctx.cylinder('ext garage torsion shaft', (XC, ys, zs), 0.045, DX1 - DX0 + 0.7, 'black_metal',
                 'ext_garage_door', verts=16, axis='X')
    for xd in (DX0 - 0.13, DX1 + 0.13):
        ctx.cylinder('ext garage cable drum', (xd, ys, zs), 0.2, 0.28, 'black_metal', 'ext_garage_door',
                     verts=24, axis='X')
    for xs in (XC - 1.45, XC + 1.45):
        ctx.cylinder('ext garage torsion spring', (xs, ys, zs), 0.115, 2.6,
                     flat_mat('Z_exterior_spring', '#2c2c2c', 0.35, 0.8), 'ext_garage_door', verts=20, axis='X')
    bp = MB()
    for xb in (DX0 - 0.13, XC, DX1 + 0.13):
        bp.box(xb - 0.06, xb + 0.06, 7.45, ys + 0.25, zs - 0.08, WALL_IN - 0.002)
    bp.obj(ctx, 'ext garage spring plates', 'black_metal', SUB)
    # opener: header bracket on the wall above the door, T-rail from it up to the motor head on the ceiling,
    # trolley and bent door arm under the rail at the door
    op = MB()
    xr = XC
    zr0, zr1 = WALL_IN - 0.002, DZ0 - 11.0
    yr0, yr1 = 7.34, 7.34 + up                                  # the rail's middle at the bracket / at the head

    def rail_y(z):                                              # one straight rail, rising to the head
        return yr0 + (yr1 - yr0) * (zr0 - 0.05 - z) / (zr0 - 0.05 - zr1)
    _bar(op, xr - 0.06, xr + 0.06, [(zr0 - 0.05, yr0), (zr1, yr1)], 0.06)
    op.box(xr - 0.15, xr + 0.15, 7.18, 7.48, zr0 - 0.05, zr0)              # header bracket
    ztr = DZ0 - 1.25                                                        # trolley, under the rail
    ytr = rail_y(ztr) - 0.06
    op.box(xr - 0.07, xr + 0.07, ytr - 0.11, ytr, ztr - 0.15, ztr + 0.15)
    # bent door arm: two straight flat bars (oriented in the y/z plane, overlapping at the bend)
    _bar(op, xr - 0.03, xr + 0.03, [(ztr, ytr - 0.08), (DZ0 - 0.55, 7.05), (DZ0 - 0.06, 6.88)], 0.035)
    op.box(xr - 0.12, xr + 0.12, 6.75, 7.0, DZ0 - 0.06, DZ0)               # door bracket
    for xs in (xr - 0.42, xr + 0.42):                                        # ceiling hanger straps
        op.box(xs - 0.03, xs + 0.03, 7.6 + up, CEIL, zr1 + 0.25, zr1 + 0.32)
    op.obj(ctx, 'ext garage opener rail', 'black_metal', SUB, bevel=0.006, segments=1)
    head = MB()
    head.box(xr - 0.55, xr + 0.55, 7.05 + up, 7.6 + up, zr1 - 0.2, zr1 + 1.2)
    head.obj(ctx, 'ext garage opener head', flat_mat('Z_exterior_opener', '#d9d8d4', 0.4), SUB, bevel=0.06,
             segments=3)
    lens = MB()
    lens.box(xr - 0.35, xr + 0.35, 7.03 + up, 7.06 + up, zr1 + 0.1, zr1 + 0.6)
    lens.obj(ctx, 'ext garage opener lens', flat_mat('Z_exterior_opener_lens', '#efefe9', 0.3), SUB)


def _seat():
    """door() and hardware() are written above the garage floor; put what they built down on it."""
    n = 0
    for ob in bpy.data.objects:
        if ob.name.startswith('ext garage '):
            ob.location.z += Y0 * FT
            n += 1
    return n


def sconce(ctx, name, x, y, z, nx, nz, watts=6.0):
    """Modern up/down cylinder sconce on a wall with outward normal (nx, nz)."""
    rot = math.atan2(nx, nz)                      # local +z (SCENE) -> outward normal
    r, h = 0.16, 0.85
    off = 0.32
    cx, cz = x + nx * off, z + nz * off
    body = ctx.cylinder(f'ext sconce {name} body', (cx, y, cz), r, h, 'black_metal', 'ext_lights', verts=32)
    mb = MB()
    mb.box_c(x + nx * 0.025, y, z + nz * 0.025, 0.36, 0.62, 0.05, rot)            # backplate
    mb.box_c(x + nx * (off - r) / 2, y, z + nz * (off - r) / 2, 0.12, 0.14, off - r + 0.04, rot)   # arm
    mb.obj(ctx, f'ext sconce {name} plate', 'black_metal', 'lights', bevel=0.01, segments=2)
    glow = emit_mat('Z_exterior_sconce_glow', lighting.kelvin_rgb(2700), 6.0)
    for sgn in (-1, 1):
        d = ctx.cylinder(f'ext sconce {name} lens', (cx, y + sgn * (h / 2 - 0.03), cz), r * 0.82, 0.01, None,
                         'ext_lights', verts=24)
        d.data.materials.append(glow)
        ld = bpy.data.lights.new(f'ext sconce {name} {"up" if sgn > 0 else "down"}', 'SPOT')
        ld.energy = watts
        ld.color = lighting.kelvin_rgb(2700)
        ld.spot_size = math.radians(55)
        ld.spot_blend = 0.6
        ld.shadow_soft_size = 0.04
        lo = bpy.data.objects.new(ld.name, ld)
        lo.location = ft2bl(cx, y + sgn * (h / 2 + 0.02), cz)
        lo.rotation_euler = (0 if sgn < 0 else math.pi, 0, 0)
        coll(ctx, 'lights').objects.link(lo)
    return body


def _sphere(ctx, name, center, radius, squash=1.0, mat=None, coll_name='ext_lights', segs=16):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=max(6, segs // 2), radius=radius * FT)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    ob = bpy.data.objects.new(name, me)
    ob.location = ft2bl(*center)
    ob.scale = (1.0, 1.0, squash)
    if mat is not None:
        me.materials.append(ctx.mat(mat) if isinstance(mat, str) else mat)
    ctx.coll(coll_name).objects.link(ob)
    return ob


def lantern(ctx, name, x, yc, z, nx, nz, watts=30.0):
    """Black square coach lantern (owner's garage reference) on a wall with outward normal (nx, nz):
    wall plate, square arm into a back strap, bottom pan, four corner posts with clear panes, a top
    band, pyramid roof with cap and finial, and a candelabra bulb on a cream candle sleeve (a small
    point lamp inside). yc = centre height of the glass cage (feet); ~14" tall x 7" wide overall."""
    rot = math.atan2(nx, nz)                      # local +z (SCENE) -> outward normal
    tx, tz = nz, -nx                              # along the wall (local +x)
    OFF, A = 0.46, 0.25                           # cage centre out from the wall, cage half-width
    P = 0.045                                     # corner post section

    def at(du, dv):
        return x + tx * du + nx * dv, z + tz * du + nz * dv

    mb = MB()
    cx, cz = at(0.0, OFF)
    mb.box_c(cx, yc - 0.40, cz, 0.58, 0.08, 0.58, rot)                          # bottom pan
    mb.box_c(cx, yc + 0.39, cz, 0.58, 0.06, 0.58, rot)                          # top band
    for du in (-1, 1):
        for dv in (-1, 1):
            px, pz = at(du * (A - P / 2), OFF + dv * (A - P / 2))
            mb.box_c(px, yc, pz, P, 0.72, P, rot)                               # corner posts
    # pyramid roof (square, so no rotation needed) + cap
    b = len(mb.v)
    for (h, yy) in ((0.32, yc + 0.42), (0.075, yc + 0.62)):
        for (du, dv) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            mb.vert(cx + du * h, yy, cz + dv * h)
    mb.face([b + 3, b + 2, b + 1, b + 0])
    mb.face([b + 4, b + 5, b + 6, b + 7])
    for i in range(4):
        j = (i + 1) % 4
        mb.face([b + i, b + j, b + 4 + j, b + 4 + i])
    mb.box_c(cx, yc + 0.64, cz, 0.17, 0.04, 0.17, rot)                          # cap
    sx, sz = at(0.0, OFF - A - 0.0005)
    mb.box_c(sx, yc, sz, 0.07, 0.72, 0.03, rot)                                 # back strap
    ax, az = at(0.0, (0.04 + OFF - A - 0.015) / 2)
    mb.box_c(ax, yc + 0.14, az, 0.06, 0.06, OFF - A - 0.015 - 0.04 + 0.02, rot)  # arm
    wx, wz = at(0.0, 0.02)
    mb.box_c(wx, yc + 0.06, wz, 0.34, 0.78, 0.04, rot)                          # wall plate
    mb.obj(ctx, f'ext lantern {name} body', 'black_metal', 'lights', bevel=0.008, segments=2)
    ctx.cylinder(f'ext lantern {name} finial', (cx, yc + 0.7, cz), 0.026, 0.08, 'black_metal', 'ext_lights', verts=12)
    ctx.cylinder(f'ext lantern {name} drop', (cx, yc - 0.48, cz), 0.032, 0.08, 'black_metal', 'ext_lights', verts=12)
    # clear panes between the posts, let into the pan and the band
    gl = MB()
    w = 2 * (A - P) + 0.02
    for dv in (-1, 1):
        gx, gz = at(0.0, OFF + dv * (A - P / 2))
        gl.box_c(gx, yc, gz, w, 0.73, 0.01, rot)
        gx, gz = at(dv * (A - P / 2), OFF)
        gl.box_c(gx, yc, gz, 0.01, 0.73, w, rot)
    gl.obj(ctx, f'ext lantern {name} glass', _glass('Z_garage_lantern_glass', (0.93, 0.93, 0.9)), 'lights')
    # candelabra bulb on a candle sleeve
    ctx.cylinder(f'ext lantern {name} sleeve', (cx, yc - 0.25, cz), 0.034, 0.22,
                 flat_mat('Z_garage_lantern_sleeve', '#ece3cf', 0.45), 'ext_lights', verts=16)
    bulb = _sphere(ctx, f'ext lantern {name} bulb', (cx, yc - 0.075, cz), 0.045, squash=1.6,
                   mat=emit_mat('Z_garage_lantern_bulb', lighting.kelvin_rgb(2400), 30.0))
    bulb.visible_shadow = False                   # the lamp sits inside it
    ld = bpy.data.lights.new(f'ext lantern {name}', 'POINT')
    ld.energy = watts
    ld.color = lighting.kelvin_rgb(2400)
    ld.shadow_soft_size = 0.035 * FT
    lo = bpy.data.objects.new(ld.name, ld)
    lo.location = ft2bl(cx, yc - 0.07, cz)
    coll(ctx, 'lights').objects.link(lo)
    return lo


def house_number(ctx, text, x, y, z, height=0.5, nx=0.0, nz=1.0):
    """The house number in black metal digits `height` high on a wall face at plan z (outward normal (nx, nz)),
    standing 3/4 in off the wall on two pins. On a street face the digits' box is centred on x (the font sets a
    number a little off the point it is given: 0.048 ft to the east for "1095" at 6 in)."""
    cu = bpy.data.curves.new('ext house number', 'FONT')
    cu.body = text
    cu.size = height * FT * 1.38           # cap height ~ 0.72 of the em size
    cu.extrude = 0.012 * FT
    cu.align_x = 'CENTER'
    cu.align_y = 'CENTER'
    try:
        cu.space_character = 1.12
    except AttributeError:
        pass
    ob = bpy.data.objects.new('ext house number', cu)
    coll(ctx, 'lights').objects.link(ob)
    # FONT objects lie in local XY; stand it up facing the street (+z SCENE = -Y Blender)
    ob.rotation_euler = (math.pi / 2, 0, math.atan2(nx, nz) if nz < 0.99 else 0.0)
    ob.location = ft2bl(x + nx * 0.06, y, z + nz * 0.06)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    mo = bpy.data.objects.new('ext house number 1095', me)
    mo.matrix_world = ob.matrix_world.copy()
    me.materials.clear()
    me.materials.append(ctx.mat('black_metal'))
    coll(ctx, 'lights').objects.link(mo)
    bpy.data.objects.remove(ob, do_unlink=True)
    # standoff pins: each stands behind a stroke of a digit. The pins, their places and their clearances are those
    # of 6 in digits (0.03 ft square, at x -+ 0.45), scaled with the digits' height. At those places they stood in
    # the gaps between the digits and showed as a dash between "1" and "0" and a nub on the "5". Strokes = where
    # the digits cover the pin's whole height; a pin goes to the covered point nearest its place. (A number turned
    # off the street face keeps those places.)
    k = height / 0.5
    r = 0.015 * k                                                 # half a pin's width and height
    pins = [x - 0.45 * k, x + 0.45 * k]
    if abs(nx) < 1e-6:
        import numpy as np
        w = np.array([(mo.matrix_world @ v.co)[:] for v in me.vertices])
        off = x * FT - (w[:, 0].min() + w[:, 0].max()) / 2.0      # the digits' box onto the line x
        mo.location.x += off
        w[:, 0] += off
        vx, vy = w[:, 0] / FT, w[:, 2] / FT
        me.calc_loop_triangles()
        tris = [tuple(t.vertices) for t in me.loop_triangles]

        def cover(yy):
            iv = []
            for t in tris:
                xs = []
                for i, j in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                    if (vy[i] - yy) * (vy[j] - yy) < 0:
                        xs.append(vx[i] + (vx[j] - vx[i]) * (yy - vy[i]) / (vy[j] - vy[i]))
                if len(xs) == 2 and abs(xs[0] - xs[1]) > 1e-6:
                    iv.append((min(xs), max(xs)))
            out = []
            for a, b in sorted(iv):
                if out and a <= out[-1][1] + 1e-4:
                    out[-1][1] = max(out[-1][1], b)
                else:
                    out.append([a, b])
            return out

        def both(p, q):
            return [[max(a, c), min(b, d)] for a, b in p for c, d in q if min(b, d) - max(a, c) > 0]

        solid = both(both(cover(y - 0.02 * k), cover(y)), cover(y + 0.02 * k))
        solid = [(a + r + 0.007 * k, b - r - 0.007 * k) for a, b in solid if b - a > 0.05 * k]
        if solid:
            pins = [min((min(max(p, a), b) for a, b in solid), key=lambda v: abs(v - p)) for p in pins]
    mb = MB()
    for px in pins:
        mb.box(px - r, px + r, y - r, y + r, z, z + nz * 0.06 + 0.001)
    mb.obj(ctx, 'ext house number pins', 'black_metal', 'lights')
    return mo


def mailbox(ctx, x, z):
    """Modern black post-mounted mailbox at the street end of the front walk."""
    from .exterior_util import GRADE
    mb = MB()
    mb.box(x - 0.15, x + 0.15, GRADE - 0.6, GRADE + 3.35, z - 0.15, z + 0.15)          # post
    mb.box(x - 0.42, x + 0.42, GRADE + 3.35, GRADE + 4.05, z - 0.62, z + 0.62)         # box (long axis N-S)
    mb.box(x - 0.40, x + 0.40, GRADE + 3.42, GRADE + 3.98, z + 0.62, z + 0.64)         # door face
    mb.obj(ctx, 'ext mailbox', 'black_metal', 'lights', bevel=0.02, segments=2)
    return 1


def build(ctx):
    mailbox(ctx, L.WALKWAY[0] - 0.35, L.SIDEWALK[0] - 1.1)      # at the sidewalk, where it stood
    door(ctx)
    hardware(ctx)
    seated = _seat()                         # onto the garage floor, 11 in below the house floor
    gf = L.GARAGE_FRONT
    # black coach lanterns flanking the vehicle door, both on the garage's street face: the east one where it
    # hung, the west one its mirror about the door's middle (it hung on the porch's pier, which is gone); both
    # keep their height against the door, which came down with the garage floor
    xe = (37.816 + L.HX1) / 2                                   # 38.731, as built
    xw = (RX0 + RX1) - xe                                       # 21.925
    lantern(ctx, 'garage W', xw, 5.95 + Y0, gf, 0.0, 1.0)
    lantern(ctx, 'garage E', xe, 5.95 + Y0, gf, 0.0, 1.0)
    # the entry sconce: on the entry wall west of the front door's frame, centred in the strip of wall there
    # (the recess's west face .. the frame, x 16.186)
    sconce(ctx, 'entry', (L.RECESS[0] + 16.186) / 2, 5.95, L.ENTRY_FACE, 0.0, 1.0)
    # rear: the pair at the living room's door and windows (numbers of V19-GREAT-29): 7 1/4 in west of the
    # door's frame, and on the 7 in of wall between the two fixed windows
    sconce(ctx, 'rear W', 23.091, 6.3, L.HZ0, 0.0, -1.0)
    sconce(ctx, 'rear E', 32.237, 6.3, L.HZ0, 0.0, -1.0)
    # the house number: on the garage's west pier beside the entry recess (x 21.218 .. 22.828, 1.61 ft of stucco
    # between the recess and the vehicle door), under the west lantern and on its axis. 4 1/2 in digits: the
    # number is 0.99 ft wide and leaves 2 1/2 in of stucco to the recess's corner and 5 in to the vehicle door.
    # (The set draws no number; this is our place for it.)
    house_number(ctx, '1095', xw, HOUSE_NUMBER_Y, gf, height=HOUSE_NUMBER_H)
    return {'door_sections': NSEC, 'panels': NSEC * len(PANELS_X), 'lanterns': 2, 'seated on the garage floor': seated}
