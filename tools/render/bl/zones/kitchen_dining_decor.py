"""Styling of the dining table: the centrepiece (a stoneware pitcher of eucalyptus and an oak bowl).

Since the nineteenth round (2026-12-10) build() makes the table's centrepiece only. The kitchen's styling (bowl of
lemons and crock of branches on the island, boards, utensil crock, vase, lamp, salt, cruet, kettle, the dishes in
the glass uppers, the things on the walnut shelves, the soap pump) is built by the kitchen's own file
bl/zones/kitchen_dining_kitchen_decor.py, standing on the pieces it belongs to. The helpers below that those
pieces were made with (_import, _leaf_bouquet, _bowl, _plate, _cutting_board, _framed_print) stay here for
whoever wants them; of them build() uses _leaf_bouquet.

Poly Haven (CC0) models placed by _import: lemon, ceramic_vase_01/02/04, vintage_electric_kettle. Everything else
is procedural (white ceramic bowl and plates, oak cutting board, eucalyptus stems)."""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

from ..common import FT, ft2bl, move_to_collection, world_bbox_ft
from .kitchen_dining_geo import Geo, P, principled, srgb

TOP = 3.0
USED_ASSETS = []
# (The herb pot on the east run was the stand-in for the olive tree: kitchen_dining.build passed
# herb=not INCLUDE_OLIVE. The nineteenth round takes the olive tree away and adds nothing in its place,
# spec_great.md section 3, so build() makes no herb pot whatever `herb` says.)


_CACHE = {}


def _import(g, asset_id, height_ft, at, rot=0.0, col=None, res='1k', matrix=None):
    """Place a Poly Haven model (single-mesh glTF) scaled to height_ft with its base centre at
    SCENE point `at`, rotated `rot` about +Y. Repeated placements share the mesh data.
    `matrix` (Blender 4x4, unit-scale rotation) overrides `rot` for free orientation."""
    from .. import assets
    if asset_id not in _CACHE:
        path = assets.model(asset_id, res=res)
        roots = g.ctx.link_asset(path)
        meshes = [r for r in roots if r.type == 'MESH']
        assert len(roots) == 1 and meshes, f'{asset_id}: expected one mesh root, got {roots}'
        ob = roots[0]
        bpy.context.view_layer.update()
        bb = world_bbox_ft([ob])
        move_to_collection([ob], g.ctx.coll(col or g.coll_name))
        g.n_objects += 1
        _CACHE[asset_id] = [ob, bb, True]
        if asset_id not in USED_ASSETS:
            USED_ASSETS.append(asset_id)
    ent = _CACHE[asset_id]
    src, bb, fresh = ent
    if fresh:
        ob = src
        ent[2] = False
    else:
        ob = src.copy()
        g._link(ob, col)
    x0, x1, y0, y1, z0, z1 = bb
    s = height_ft / max(y1 - y0, 1e-6)
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    if matrix is None:
        matrix = Matrix.Rotation(rot, 4, 'Z')
    # base-centre of the native model -> origin, scale, orient, then move to `at`
    pre = Matrix.Translation(-Vector(ft2bl(cx, y0, cz)))
    ob.matrix_world = Matrix.Translation(ft2bl(*at)) @ matrix @ Matrix.Diagonal((s, s, s, 1.0)) @ pre
    return ob


def _leaf_bouquet(g, name, base, n_stems, height, spread, seed, col, leaf_r=0.06, droop=0.25, leaf_mat=None):
    """Silver-dollar eucalyptus stems rising from `base` (SCENE point at the vase mouth).
    All leaves of the bouquet are merged into one mesh; stems are thin tubes."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    stems = []
    for i in range(n_stems):
        phi = 2 * math.pi * (i + rnd.uniform(-0.25, 0.25)) / n_stems
        L = height * rnd.uniform(0.75, 1.05)
        sp = spread * rnd.uniform(0.6, 1.1)
        pts = []
        for k in range(9):
            t = k / 8
            h = L * t
            r = sp * (t ** 1.4)
            dy = -droop * L * max(t - 0.55, 0) ** 2
            pts.append((base[0] + r * math.cos(phi), base[1] + h + dy, base[2] + r * math.sin(phi)))
        stems.append(pts)
        # leaves: alternate pairs along the upper 80% of the stem
        nl = rnd.randint(11, 15)
        for j in range(nl):
            t = 0.22 + 0.78 * j / max(nl - 1, 1)
            k = min(int(t * 8), 7)
            f = t * 8 - k
            p = Vector(pts[k]).lerp(Vector(pts[k + 1]), f)
            tang = (Vector(pts[k + 1]) - Vector(pts[k])).normalized()
            side = tang.cross(Vector((0, 1, 0)))
            if side.length < 1e-3:
                side = Vector((1, 0, 0))
            side.normalize()
            sgn = 1 if j % 2 else -1
            rr = leaf_r * rnd.uniform(0.75, 1.15) * (0.75 + 0.25 * (1 - t))
            c = p + side * sgn * rr * 0.9
            n = (side * sgn * 0.6 + Vector((0, 1, 0)) * 0.8 + Vector((rnd.uniform(-.4, .4), 0, rnd.uniform(-.4, .4)))).normalized()
            u = n.cross(tang)
            if u.length < 1e-3:
                u = n.cross(Vector((1, 0, 0)))
            u.normalize()
            v = n.cross(u).normalized()
            ring = []
            m = 14
            cv = bm.verts.new(P(*(c + n * rr * 0.12)))
            for q in range(m):
                a = 2 * math.pi * q / m
                w = c + (u * math.cos(a) + v * math.sin(a)) * rr
                ring.append(bm.verts.new(P(*w)))
            for q in range(m):
                bm.faces.new((cv, ring[q], ring[(q + 1) % m]))
    leaf_mat = leaf_mat or principled('eucalyptus', srgb('#5f7a6a'), 0.5, transl=srgb('#86a487'))
    leaves = g.from_bmesh(name + ' leaves', bm, leaf_mat, col, smooth=True)
    stem_mat = principled('stem', srgb('#6d6f55'), 0.6)
    for i, pts in enumerate(stems):
        g.tube(f'{name} stem {i}', pts, 0.008, stem_mat, col, res=4)
    return leaves


def build(ctx, g: Geo, dining=True, herb=True):
    """The dining table's centrepiece: a stoneware pitcher of eucalyptus and an oak bowl on the table's
    east-west axis. `dining` and `herb` are accepted for the caller's sake and change nothing: the round dining
    set's styling and the herb pot are not built (see the module docstring)."""
    from . import kitchen_dining_mats as KM
    col = g.sub('kd decor')
    n0 = g.n_objects
    crock = KM.stoneware('crock', '#e6dccb', 0.38, 0.35)

    # ------------------------------------------------------------ dining table
    # centrepiece along the table's east-west axis: the pitcher of eucalyptus west of the middle, the oak bowl
    # east of it; both clear of the lantern over the middle (its underside is 2.8 ft above the top). Each keeps
    # the offset from the table's centre it had before the table moved (spec_great.md section 3). They touch the
    # table in plan, so the warp moves them with the table's cluster.
    try:
        from .kitchen_dining_dining import RECT_CX, RECT_CZ, RECT_TOP
        tx, tz = RECT_CX - 0.9, RECT_CZ - 0.2
        g.lathe('kd decor table pitcher', [(0.0, 0.0), (0.17, 0.0), (0.2, 0.1), (0.21, 0.35), (0.16, 0.5), (0.14, 0.56),
                                           (0.16, 0.6), (0.15, 0.61), (0.12, 0.57), (0.0, 0.55)], tx, tz, crock, 48, col,
                y_base=RECT_TOP, sharp_deg=60)
        _leaf_bouquet(g, 'kd table eucalyptus', (tx, RECT_TOP + 0.55, tz), 9, 0.9, 0.55, 3, col, leaf_r=0.06, droop=0.45)
        g.lathe('kd decor table bowl', [(0.0, 0.0), (0.13, 0.0), (0.14, 0.012), (0.24, 0.07), (0.34, 0.19), (0.36, 0.24),
                                        (0.345, 0.245), (0.32, 0.20), (0.22, 0.09), (0.12, 0.04), (0.0, 0.035)],
                RECT_CX + 1.0, RECT_CZ + 0.15, KM.oak_island(), 72, col, y_base=RECT_TOP, sharp_deg=70)
    except Exception as e:
        print('[kitchen_dining] table decor skipped:', e)
    return {'decor_objects': g.n_objects - n0, 'assets': list(USED_ASSETS)}


def _bowl(g, x, y, z, d, mat, col):
    r = d / 2
    prof = [(0.0, 0.0), (r * 0.45, 0.0), (r * 0.5, 0.008), (r * 0.8, r * 0.22), (r, r * 0.42), (r * 0.96, r * 0.43),
            (r * 0.76, r * 0.24), (r * 0.42, 0.03), (0.0, 0.026)]
    return g.lathe('kd decor bowl', prof, x, z, mat, 48, col, y_base=y, sharp_deg=70)


def _framed_print(g, x, y, col):
    """Small framed botanical print leaning on the back of the upper shelf (walnut frame, cream mat)."""
    from .kitchen_dining_mats import stoneware
    w, h, t = 0.78, 0.98, 0.05
    lean = math.radians(8)
    zb = 31.35 - 0.02
    zf = zb - math.sin(lean) * h - t
    import bmesh
    def slab(name, u0, u1, v0, v1, d0, d1, mat):
        bm = bmesh.new()
        vs = []
        for d in (d0, d1):
            for v in (v0, v1):
                for u in (u0, u1):
                    vs.append(bm.verts.new(P(x + u, y + v * math.cos(lean), zf + v * math.sin(lean) + d)))
        for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            bm.faces.new([vs[i] for i in q])
        return g.from_bmesh(name, bm, mat, col)
    slab('kd decor art frame', -w / 2, w / 2, 0.0, h, 0.0, t, 'walnut_slab')
    slab('kd decor art mat', -w / 2 + 0.07, w / 2 - 0.07, 0.07, h - 0.07, -0.004, 0.0, stoneware('art_mat', '#ece4d4', 0.85, 0.0))
    slab('kd decor art print', -w / 2 + 0.19, w / 2 - 0.19, 0.22, h - 0.22, -0.006, -0.004,
         principled('art_print', srgb('#9c8a68'), 0.8))
    slab('kd decor art glass', -w / 2 + 0.06, w / 2 - 0.06, 0.06, h - 0.06, -0.012, -0.010, 'glass_picture')


def _plate(g, x, y, z, d, mat, col):
    r = d / 2
    prof = [(0.0, 0.0), (r * 0.55, 0.0), (r * 0.6, 0.008), (r * 0.62, 0.012), (r * 0.95, 0.03), (r, 0.036),
            (r * 0.99, 0.040), (r * 0.94, 0.036), (r * 0.6, 0.02), (0.0, 0.018)]
    return g.lathe('kd decor plate', prof, x, z, mat, 72, col, y_base=y, sharp_deg=75)


def _cutting_board(g, x, col, mat, scale=1.0, out=0.0):
    """Oak paddle board (14 x 20in + handle) leaning against the south backsplash (`out` moves
    it forward so a second, smaller board can lean in front of the first)."""
    w, h, t = 0.95 * scale, 1.18 * scale, 0.07
    hw, hl = 0.30 * scale, 0.36 * scale
    pts = []
    # outline in board-local (u across, v up), rounded corners
    r = 0.12
    def arc(cx, cy, a0, a1, n=6):
        return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    pts += arc(w / 2 - r, r, -90, 0)
    pts += arc(w / 2 - r, h - r, 0, 60, 3)
    pts += [(hw / 2, h + 0.02), (hw / 2, h + hl - hw / 2)]
    pts += [(hw / 2 * math.cos(math.radians(a)), h + hl - hw / 2 + hw / 2 * math.sin(math.radians(a))) for a in range(0, 181, 20)]
    pts += [(-hw / 2, h + 0.02)]
    pts += arc(-w / 2 + r, h - r, 120, 180, 3)
    pts += arc(-w / 2 + r, r, 180, 270)
    bm = bmesh.new()
    lean = math.radians(11)
    zback = 31.35 - 0.01                 # backsplash face
    # the foot of a full-size board; a smaller board leans `out` in front of it, parallel
    base_z = zback - math.sin(lean) * (1.18 + 0.36) - t - 0.004 - out
    def world(u, v, s):
        # board plane: u -> +x, v up and leaning back toward the wall (+z)
        y = TOP + v * math.cos(lean) + s * math.sin(lean) * 0
        zz = base_z + v * math.sin(lean) + s
        return P(x + u, y, zz)
    front = [bm.verts.new(world(u, v, 0.0)) for u, v in pts]
    back = [bm.verts.new(world(u, v, t)) for u, v in pts]
    bm.faces.new(front)
    bm.faces.new(list(reversed(back)))
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], front[j], back[j], back[i]))
    ob = g.from_bmesh('kd decor cutting board', bm, mat, col)
    Geo.bevel_mod(ob, 0.015, 3)
    ob.data.shade_smooth()
    # hang hole
    return ob
