"""The house's skylights. Since the nineteenth round (2026-12-10) they are the four of the architect's set
sizes/latestDesign.pdf, sheets A2.0 and A2.1 (bl/revision_spec.py, V19_SKYLIGHTS; Part 6 section 5):

  * W20 primary bath   frame 1'-10" x 2'-6"   well x 0.972..2.472, z 20.572..22.738    main roof's west plane
  * W21 dining area    frame 3'-10" square    well x 29.111..32.611, z 16.392..19.892  main roof's east plane
  * W22 foyer, east    frame 1'-10" x 3'-10"  well x 18.670..20.170, z 37.305..40.805  foyer roof's east plane
  * W23 foyer, west    frame 1'-10" x 3'-10"  well x 16.493..17.993, same z            foyer roof's west plane

The rectangle the sheets draw is the roof unit's FRAME, outer edge; the pane and the clear well are 2 in inside
it all round (FRAME_OUT). build() is given the clear well. bl/revisions.outside_v19 calls it for the four rows
after bl/roof.py has built the roof, because roof and ceiling are found by rays. The wells of the earlier
rounds (primary_bath, kitchen_dining and foyer below, called by steps that are switched off) are not cut.

A skylight is cut into the shell as built (bl/revisions.py calls this module after the warp, in plan feet), so a
removed one needs no patch: its ceiling slab and roof plane are simply not cut and stay whole.

What build() makes of one plan rectangle (the CLEAR WELL, i.e. the daylight opening between the white linings):

  hole      through every ceiling slab and roof slab over it, on the lining's OUTER outline (well + PAD each side).
            The faces the cut leaves on that outline are deleted: they would lie in the plane of the lining's outer
            faces (two surfaces in one plane shade each other; the wells of the earlier rounds showed dark wedges
            round their rims for that reason).
  lining    one white ring, PAD thick, from the ceiling's underside (its foot is the only surface in the ceiling's
            plane over the ring) up through the roof to CURB above the roofing, where it is the curb.
  curb flashing, flashing apron
            plain charcoal sheet metal (`flashing_charcoal`: no seams) wraps the curb from inside the roof slab up
            to the frame and lies APRON wide on the roofing round it, so no white shows on the roof and the joint
            between curb and roofing is covered. `apron` narrows the apron on single sides: the two foyer units
            stand 2 in from the foyer roof's ridge, and each one's apron ends under the ridge cap.
  frame     black aluminium cap on the curb (the house's skylight frames are black; white_windows leaves them
            so). Its inner edge stands on the clear well's face (BEAD, a hairline, over it), its drip lip runs
            down the flashing and the lip's outer face is the drawn rectangle: the member is 2 in wide in plan,
            as A2.0 draws it, and the glass seen between the frame's inner edges is the drawn pane.
  glass     one clear pane 6 mm thick, parallel to the roof, exactly over the clear well, its edges inside the
            frame. The pane is an object with its own transform (origin at its centre, local z pointing down into
            the well), so that lighting.add_window_portals puts the pane's light portal on the glass, facing the
            room. (The portals of the earlier rounds' skylights lay at the scene's origin: their panes had no
            transform.) The pane's edges are plumb, so its plan outline is the well's; an object dump, which
            turns the pane's own box into plan axes, reads it 0.007 ft wider on the two sides across the slope.

Every part overlaps its neighbour by a few thousandths of a foot instead of touching it, so no two faces share a
plane anywhere a ray can reach. Nothing here removes a ceiling light: the callers move what stands in a new well.
"""
import re

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from .common import FT, ft2bl

COLL_OPEN = 'openings'
PAD = 0.12          # lining thickness (the curb's framing and its drywall)
CURB = 0.09         # the curb's top above the roofing, measured vertically: a low, deck-mounted unit. The pane's
#                     top is then 0.14 above the roofing (V19-OUTSIDE-09: the glass lies within 0.15 of the roof)
SKIRT = 0.03        # curb flashing, proud of the curb
APRON = 0.20        # width of the flashing on the roofing round the curb
BEAD = 0.004        # the frame's inner edge over the edge of the clear well: a hairline, so that the glass seen is
#                     the drawn pane (it was 0.03, which hid 3/8 in of the pane on every side)
FRAME_H = 0.07      # frame above the curb's top
LIP = 0.05          # the frame's drip lip, down the curb flashing (its foot 0.03 above the roofing)
FRAME_OUT = 2.0 / 12.0   # the frame's outer edge outside the clear well: the sheets' two rectangles are 2 in apart
GLASS = (0.03, 0.05)     # the pane's underside and top above the curb's top: 6 mm of glass
RIDGE_CLEAR = 0.045 # an apron beside a ridge ends this far short of the ridge line, under the ridge cap
PLANE_TOL = 0.004   # the roof over a well must be one plane within this (ft)


def _fit_plane(pts, ys):
    a = np.array([[1.0, x, z] for x, z in pts])
    coef, *_ = np.linalg.lstsq(a, np.array(ys, dtype=float), rcond=None)
    return [float(v) for v in coef], float(np.abs(a @ coef - np.array(ys)).max())


def _mesh(ctx, name, verts, faces, mat, coll=COLL_OPEN):
    """Closed mesh from SCENE-feet points (world coordinates, identity transform), normals outward."""
    bm = bmesh.new()
    vs = [bm.verts.new(ft2bl(*p)) for p in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if mat is not None:
        me.materials.append(ctx.mat(mat))
    ob = bpy.data.objects.new(name, me)
    ctx.coll(coll).objects.link(ob)
    return ob


def _box(ctx, name, x0, x1, y0, y1, z0, z1, mat=None):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), (x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)]
    f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    return _mesh(ctx, name, v, f, mat)


def _ring(ctx, name, rect, profile, height, mat):
    """A closed ring round the plan rectangle `rect` (x0, x1, z0, z1): the cross-section `profile`, a polygon of
    (d, kind, h), is swept round it with mitred corners. d = distance outward from the rectangle in plan (negative =
    over the opening); the point's height is height[kind](x, z) + h, so a part follows the roof plane ('r') or the
    ceiling ('c'). Every face is planar as long as the heights are planes."""
    x0, x1, z0, z1 = rect
    corners = [(x0, z0, -1, -1), (x1, z0, 1, -1), (x1, z1, 1, 1), (x0, z1, -1, 1)]
    n = len(profile)
    verts = []
    for cx, cz, sx, sz in corners:
        for d, kind, h in profile:
            x, z = cx + sx * d, cz + sz * d
            verts.append((x, height[kind](x, z) + h, z))
    faces = []
    for k in range(4):
        m = (k + 1) % 4
        for p in range(n):
            q = (p + 1) % n
            faces.append((k * n + p, m * n + p, m * n + q, k * n + q))
    return _mesh(ctx, name, verts, faces, mat)


def _apron(ctx, name, rect, inner, widths, roof, h0, h1):
    """The flashing apron: a flat ring on the roofing from `inner` outside the plan rectangle `rect` to
    inner + widths[side] ('W', 'E', 'N', 'S': each side has its own width), between the heights roof + h0 and
    roof + h1."""
    x0, x1, z0, z1 = rect
    corners = [(x0, z0, -1, -1), (x1, z0, 1, -1), (x1, z1, 1, 1), (x0, z1, -1, 1)]
    verts = []
    for cx, cz, sx, sz in corners:
        ox = inner + widths['W' if sx < 0 else 'E']
        oz = inner + widths['N' if sz < 0 else 'S']
        for dx, dz in ((inner, inner), (ox, oz)):
            x, z = cx + sx * dx, cz + sz * dz
            verts += [(x, roof(x, z) + h0, z), (x, roof(x, z) + h1, z)]
    faces = []
    for k in range(4):
        a, b = 4 * k, 4 * ((k + 1) % 4)                    # per corner: inner low, inner high, outer low, outer high
        faces += [(a + 1, b + 1, b + 3, a + 3), (a, a + 2, b + 2, b), (a + 2, a + 3, b + 3, b + 2), (a, b, b + 1, a + 1)]
    return _mesh(ctx, name, verts, faces, 'flashing_charcoal')


def apron_at_ridge(well, ridge_x):
    """Apron widths for a unit that stands beside a ridge on the line x = ridge_x: the side toward the ridge
    ends RIDGE_CLEAR short of the ridge line (under the ridge cap), the other sides keep APRON. None when the
    full apron stays clear of the ridge."""
    x0, x1 = well[0], well[1]
    edge = PAD + SKIRT                                   # the apron begins here outside the well
    widths = {'W': APRON, 'E': APRON, 'N': APRON, 'S': APRON}
    if x1 < ridge_x < x1 + edge + APRON + RIDGE_CLEAR:
        widths['E'] = ridge_x - RIDGE_CLEAR - (x1 + edge)
    elif x0 - edge - APRON - RIDGE_CLEAR < ridge_x < x0:
        widths['W'] = (x0 - edge) - (ridge_x + RIDGE_CLEAR)
    else:
        return None
    if min(widths.values()) < 0.05:
        raise RuntimeError(f'no room for a flashing apron between the well x {x0:.3f}..{x1:.3f} and the ridge x {ridge_x:.3f}')
    return widths


def _pane(ctx, name, rect, roof, h0, h1):
    """The glass: a slab over `rect` parallel to the roof, as an object whose origin is the pane's centre, whose
    local x runs along the plan's x in the pane and whose local z points DOWN into the well. lighting's portal for a
    pane whose thin axis is local z sits at the object's origin, turned half a turn about local x: on this pane,
    facing the room."""
    x0, x1, z0, z1 = rect
    c = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    lo = [Vector(ft2bl(x, roof(x, z) + h0, z)) for x, z in c]
    hi = [Vector(ft2bl(x, roof(x, z) + h1, z)) for x, z in c]
    centre = sum(lo + hi, Vector()) / 8.0
    ex = (lo[1] - lo[0]).normalized()
    ez = ex.cross(lo[3] - lo[0]).normalized()            # x (east) cross -y (south, in the pane) = down
    if ez.z > 0:
        ez = -ez
    ey = ez.cross(ex).normalized()
    m = Matrix((ex, ey, ez)).transposed().to_4x4()
    m.translation = centre
    inv = m.inverted()
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(inv @ p) for p in lo + hi], [],
                   [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    me.validate()
    me.materials.append(ctx.mat('glass_clear'))
    ob = bpy.data.objects.new(name, me)
    ob.matrix_world = m
    ob.visible_shadow = True
    ctx.coll(COLL_OPEN).objects.link(ob)
    return ob


def _probe(x, z, y0, up, accept, reach=60.0):
    """(height, object) of the first surface above / below (x, y0, z) that belongs to an object `accept` takes;
    lamps, diffusers and furniture in the way are passed through."""
    dg = bpy.context.evaluated_depsgraph_get()
    o, d = Vector(ft2bl(x, y0, z)), Vector((0.0, 0.0, 1.0 if up else -1.0))
    for _ in range(60):
        hit, loc, _n, _i, ob, _m = bpy.context.scene.ray_cast(dg, o, d)
        if not hit or abs(loc.z / FT - y0) > reach:
            return None
        if accept(ob):
            return loc.z / FT, ob
        o = loc + d * 0.0005
    return None


def _is_shell(ob):
    cols = {c.name for c in ob.users_collection}
    return 'shell' in cols or ('exterior_shell' in cols and not re.search(r'stucco', ob.name, re.I))


def _in_column(ob, X0, X1, Z0, Z1, y_lo, y_hi, step=0.05):
    """True if the object really has a surface inside the vertical column over the plan rectangle (boxes overlap far
    more often than the pieces do: a hip cap beside the well must not be handed to the cutter)."""
    me, mw = ob.data, ob.matrix_world
    bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    down, reach = Vector((0.0, 0.0, -1.0)), (y_hi - y_lo) * FT
    for x in np.arange(X0 + 0.01, X1, step):
        for z in np.arange(Z0 + 0.01, Z1, step):
            if bvh.ray_cast(Vector(ft2bl(float(x), y_hi, float(z))), down, reach)[0] is not None:
                return True
    return False


def _open_hole(ob, X0, X1, Z0, Z1, tol=2e-4):
    """Delete the faces a cut left on the hole's outline and the empty material slot the cutter brought along. The
    slab's skins then end on the outline, behind the lining's outer face."""
    me, mw = ob.data, ob.matrix_world
    bm = bmesh.new()
    bm.from_mesh(me)
    gone = []
    for f in bm.faces:
        p = [mw @ v.co for v in f.verts]
        xs, zs = [q.x / FT for q in p], [-q.y / FT for q in p]
        if not all(X0 - tol <= x <= X1 + tol and Z0 - tol <= z <= Z1 + tol for x, z in zip(xs, zs)):
            continue
        if (all(abs(x - X0) < tol for x in xs) or all(abs(x - X1) < tol for x in xs)
                or all(abs(z - Z0) < tol for z in zs) or all(abs(z - Z1) < tol for z in zs)):
            gone.append(f)
    n = len(gone)
    bmesh.ops.delete(bm, geom=gone, context='FACES')
    bm.to_mesh(me)
    bm.free()
    while len(me.materials) > 1 and me.materials[len(me.materials) - 1] is None \
            and not any(p.material_index == len(me.materials) - 1 for p in me.polygons):
        me.materials.pop(index=len(me.materials) - 1)
    me.update()
    return n


def build(ctx, name, x0, x1, z0, z1, ceiling_pat=r'ceiling', apron=None):
    """One skylight over the clear well x0..x1, z0..z1 (SCENE feet): see the module text. The roof over it must be
    one plane and the ceiling under it flat; anything else raises, so a wrong place shows as FAILED in the build.
    apron = {'W': .., 'E': .., 'N': .., 'S': ..}: the flashing apron's width on each side (default APRON all
    round; apron_at_ridge() gives the widths of a unit beside a ridge)."""
    widths = dict(W=APRON, E=APRON, N=APRON, S=APRON)
    widths.update(apron or {})
    from . import revisions as R
    bpy.context.view_layer.update()
    X0, X1, Z0, Z1 = x0 - PAD, x1 + PAD, z0 - PAD, z1 + PAD      # the lining's outer outline = every hole
    grid = [(float(x), float(z)) for x in np.linspace(X0, X1, 3) for z in np.linspace(Z0, Z1, 3)]      # corners, edges, centre
    ry = [R.roof_y(x, z) for x, z in grid]
    if any(v is None for v in ry):
        raise RuntimeError(f'{name}: no roof over x {X0:.3f}..{X1:.3f}, z {Z0:.3f}..{Z1:.3f}')
    (a, bx, bz), off = _fit_plane(grid, ry)
    if off > PLANE_TOL:
        raise RuntimeError(f'{name}: the roof over the well is not one plane (off by {off:.3f} ft): a ridge, a hip '
                           f'or a cap crosses x {X0:.3f}..{X1:.3f}, z {Z0:.3f}..{Z1:.3f}')

    def roof(x, z):
        return a + bx * x + bz * z
    rx = re.compile(ceiling_pat, re.I)
    cy = [_probe(x, z, 7.2, True, lambda ob: _is_shell(ob) and bool(rx.search(ob.name))) for x, z in grid]
    if any(v is None for v in cy):
        raise RuntimeError(f'{name}: no ceiling under x {X0:.3f}..{X1:.3f}, z {Z0:.3f}..{Z1:.3f}')
    cy = [v[0] for v in cy]
    ceil = float(np.median(cy))
    if max(abs(v - ceil) for v in cy) > 0.002:
        raise RuntimeError(f'{name}: the ceiling under the well is not flat ({min(cy):.3f}..{max(cy):.3f})')
    low = min(roof(x, z) for x in (X0, X1) for z in (Z0, Z1))
    if low - ceil < 0.45:
        raise RuntimeError(f'{name}: the roof is only {low - ceil:.2f} ft above the ceiling at the well\'s low corner')

    # the hole: ceilings by name, roof slabs, and whatever of the shell stands in the attic over the well
    y_lo, y_hi = ceil - 0.05, max(ry) + 3.0
    targets = []
    for ob in bpy.data.objects:
        if ob.type != 'MESH' or not len(ob.data.vertices):
            continue
        cols = {c.name for c in ob.users_collection}
        is_roof = 'exterior_shell' in cols and not re.search(r'stucco', ob.name, re.I)
        if not (is_roof or R.COLL_SHELL in cols):
            continue
        b = R.bbox(ob)
        if not R._overlap(b, X0, X1, Z0, Z1, y_lo, y_hi):
            continue
        if not is_roof and not rx.search(ob.name) and b[2] < y_lo - 0.01:      # a wall under the ceiling: never cut
            continue
        if _in_column(ob, X0, X1, Z0, Z1, y_lo, y_hi):
            targets.append(ob)
    cutter = _box(ctx, f'{name} cutter', X0, X1, y_lo, y_hi, Z0, Z1)
    R._cut(targets, cutter)
    bpy.data.objects.remove(cutter, do_unlink=True)
    opened = sum(_open_hole(ob, X0, X1, Z0, Z1) for ob in targets)
    bpy.context.view_layer.update()
    left = [(round(x, 3), round(z, 3), _probe(x, z, ceil - 0.5, True, _is_shell)) for x, z in grid if X0 < x < X1 and Z0 < z < Z1]
    left = [(x, z, round(h[0], 3), h[1].name) for x, z, h in left if h is not None]
    if left:
        raise RuntimeError(f'{name}: the well is not open to the sky: {left[:4]}')

    # the parts
    rect = (x0, x1, z0, z1)
    hy = {'c': lambda x, z: ceil, 'r': roof}
    d0, d1 = PAD - 0.01, PAD + SKIRT                     # the curb flashing, its inner face inside the lining
    e0, e1 = d1 - 0.005, FRAME_OUT                       # the frame's lip: its inner face inside the flashing, its
    #                                                      outer face on the drawn rectangle
    _ring(ctx, f'{name} lining', rect, [(0.0, 'c', 0.0), (PAD, 'c', 0.0), (PAD, 'r', CURB), (0.0, 'r', CURB)], hy,
          'paint_ceiling')
    _ring(ctx, f'{name} curb flashing', rect,                          # (its top a hair under the lining's top)
          [(d0, 'r', -0.20), (d1, 'r', -0.20), (d1, 'r', CURB - 0.003), (d0, 'r', CURB - 0.003)], hy, 'flashing_charcoal')
    _apron(ctx, f'{name} flashing apron', rect, d1 - 0.01, {k: v + 0.01 for k, v in widths.items()}, roof, -0.02, 0.012)
    _ring(ctx, f'{name} frame', rect,
          [(-BEAD, 'r', CURB - 0.01), (e0, 'r', CURB - 0.01), (e0, 'r', CURB - 0.01 - LIP), (e1, 'r', CURB - 0.01 - LIP),
           (e1, 'r', CURB + FRAME_H), (-BEAD, 'r', CURB + FRAME_H)], hy, 'black_aluminum')
    glass = _pane(ctx, f'{name} glass', rect, roof, CURB + GLASS[0], CURB + GLASS[1])
    bpy.context.view_layer.update()

    corners = [roof(x, z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]
    apron_off = {}                                       # the roofing just beyond the apron's edge, against the plane
    for side, x, z in (('W', X0 - SKIRT - widths['W'] - 0.01, (Z0 + Z1) / 2), ('E', X1 + SKIRT + widths['E'] + 0.01, (Z0 + Z1) / 2),
                       ('N', (X0 + X1) / 2, Z0 - SKIRT - widths['N'] - 0.01), ('S', (X0 + X1) / 2, Z1 + SKIRT + widths['S'] + 0.01)):
        y = R.roof_y(x, z)
        apron_off[side] = None if y is None else round(y - roof(x, z), 4)
    gb = R.bbox(glass)
    out = {'well': [x0, x1, z0, z1], 'hole': [round(v, 3) for v in (X0, X1, Z0, Z1)],
           'cut': sorted(o.name for o in targets), 'cut faces removed': opened,
           'roof at the well corners': [round(min(corners), 3), round(max(corners), 3)],
           'roof plane (y = a + bx x + bz z)': [round(a, 4), round(bx, 4), round(bz, 4)], 'off the plane': round(off, 4),
           'ceiling': round(ceil, 3), 'well depth': [round(min(corners) + CURB + GLASS[0] - ceil, 3),
                                                     round(max(corners) + CURB + GLASS[0] - ceil, 3)],
           'glass y': [round(gb[2], 3), round(gb[3], 3)], 'frame top above the roofing': round(CURB + FRAME_H, 3),
           'frame, outer edge': [round(v, 3) for v in (x0 - FRAME_OUT, x1 + FRAME_OUT, z0 - FRAME_OUT, z1 + FRAME_OUT)],
           'apron widths': {k: round(v, 3) for k, v in widths.items()},
           'roofing beyond the apron, off the plane': apron_off}
    print(f'[revisions] {name}: cut {len(targets)} ({", ".join(o.name for o in targets)}), roof y '
          f'{min(corners):.2f}-{max(corners):.2f}, ceiling {ceil:.2f}', flush=True)
    return out


# --------------------------------------------------------------------------------- ceiling fixtures
def _cans(rect, margin):
    """Recessed cans (the lamp, with its lens and trim) whose centre stands inside the plan rectangle + margin."""
    from . import revisions as R
    x0, x1, z0, z1 = rect
    sets = []
    for ob in bpy.data.objects:
        if ob.type != 'LIGHT' or not re.match(r'^can \d', ob.name):
            continue
        b = R.bbox(ob)
        if not (x0 - margin <= b[0] <= x1 + margin and z0 - margin <= b[4] <= z1 + margin):
            continue
        tag = ob.name[len('can '):]
        near = [o for o in bpy.data.objects if o.name in (f'can lens {tag}', f'can trim {tag}')
                and abs((R.bbox(o)[0] + R.bbox(o)[1]) / 2 - b[0]) < 0.05 and abs((R.bbox(o)[4] + R.bbox(o)[5]) / 2 - b[4]) < 0.05]
        sets.append((ob, near))
    return sorted(sets, key=lambda s: s[0].name)


def _shift(obs, dx=0.0, dz=0.0):
    """Move objects in plan (SCENE feet) whatever their transform."""
    t = Matrix.Translation(Vector((dx * FT, -dz * FT, 0.0)))
    for ob in obs:
        if ob.parent is not None:
            raise RuntimeError(f'{ob.name} has a parent: not moved')
        ob.matrix_world = t @ ob.matrix_world
    bpy.context.view_layer.update()


# ------------------------------------------------------------------------------------ the three places
def kitchen_dining(ctx):
    """Kitchen / dining ceiling. The skylight over the sink run (W16) is gone: nothing is cut there. The two cans
    its well had displaced (the kitchen zone's east-aisle and sink-run cans next to it) are back in the closed
    ceiling since revision_spec.KITCHEN_SKY_OLD_CANS_OUT is False (the orchestrator's decision; v9 repair: this
    text). With the switch True they are taken out again, as in the tour up to the ninth release.
    The dining skylight is cut north of the island; the two cans of the open strip that stood in its footprint are
    re-laid south of it, each in its own column of the living room's grid, on the row of the can by the east wall."""
    from . import revision_spec as S
    from . import revisions as R
    out = {'kitchen skylight W16': 'removed (not cut)'}
    if S.KITCHEN_SKY_OLD_CANS_OUT:
        sets = _cans(S.KITCHEN_SKY_OLD, 0.4)
        out['cans left out where W16 was'] = [s[0].name for s in sets]
        R.remove([o for s in sets for o in [s[0]] + s[1]])
    sets = _cans(S.DINING_SKY, PAD + 0.2)                # before the cut: what stands in the new footprint
    out['dining'] = build(ctx, 'Dining skylight', *S.DINING_SKY)
    moved = {}
    for lamp, parts in sets:
        b = R.bbox(lamp)
        _shift([lamp] + parts, dz=S.DINING_SKY_CAN_ROW_Z - b[4])
        moved[lamp.name] = [(round(b[0], 3), round(b[4], 3)), (round(R.bbox(lamp)[0], 3), round(R.bbox(lamp)[4], 3)),
                            len(parts)]
    out['cans re-laid'] = moved
    return out


def foyer(ctx):
    """Foyer. The two skylights of the first round (W18 over the hall end, W19 in the vaulted entry) are gone:
    nothing is cut there. One skylight on the entry roof's east slope between them; the slot diffuser that crossed
    its place moves north, onto the ceiling's centre line between the smoke detector and the middle can; the can
    that stood 1 5/8 in beside the well's rim moves 6 in west (v9 repair)."""
    from . import revision_spec as S
    from . import revisions as R
    out = {'foyer skylights W18, W19': 'removed (not cut)'}
    rect = S.FOYER_SKY[0]
    out['foyer'] = build(ctx, 'Foyer skylight', *rect)
    slot = [o for o in R.find(r'^slot diffuser') if o.type == 'MESH']
    if slot:
        b = [R.bbox(o) for o in slot]
        was = (min(v[4] for v in b) + max(v[5] for v in b)) / 2
        hit = min(v[0] for v in b) < rect[1] + PAD and max(v[1] for v in b) > rect[0] - PAD \
            and min(v[4] for v in b) < rect[3] + PAD and max(v[5] for v in b) > rect[2] - PAD
        if hit:
            _shift(slot, dz=S.FOYER_DIFFUSER_Z - was)
        b = [R.bbox(o) for o in slot]
        out['slot diffuser'] = {'pieces': len(slot), 'centre z was': round(was, 3), 'moved': bool(hit),
                                'box': [round(v, 3) for v in (min(v[0] for v in b), max(v[1] for v in b),
                                                              min(v[4] for v in b), max(v[5] for v in b))]}
    # v9 repair: a can standing hard against the well (its trim nearer to the ceiling hole than FOYER_SKY_CAN_CLEAR)
    # moves west, clear of the well's framing (revision_spec.FOYER_SKY_CAN_*). Only `can 17.4,38.8` is that near.
    clear = getattr(S, 'FOYER_SKY_CAN_CLEAR', None)
    if clear:
        hx0, hx1, hz0, hz1 = rect[0] - PAD, rect[1] + PAD, rect[2] - PAD, rect[3] + PAD     # the ceiling hole
        moved = {}
        for lamp, parts in _cans(rect, PAD + clear + 0.25):
            trim = [o for o in parts if o.name.startswith('can trim')]
            if not trim:
                continue
            b = R.bbox(trim[0])
            gap = max(hx0 - b[1], b[0] - hx1, hz0 - b[5], b[4] - hz1)       # box to box, in plan
            if gap >= clear:
                continue
            _shift([lamp] + parts, dx=-S.FOYER_SKY_CAN_SHIFT_W)
            b2 = R.bbox(trim[0])
            moved[lamp.name] = {'was': (round(R.bbox(lamp)[0] + S.FOYER_SKY_CAN_SHIFT_W, 3), round(R.bbox(lamp)[4], 3)),
                                'now': (round(R.bbox(lamp)[0], 3), round(R.bbox(lamp)[4], 3)), 'pieces': 1 + len(parts),
                                'trim off the hole was': round(gap, 3),
                                'trim off the hole': round(max(hx0 - b2[1], b2[0] - hx1, hz0 - b2[5], b2[4] - hz1), 3)}
        out['cans moved clear of the well'] = moved
    return out


def primary_bath(ctx):
    """Primary bath: the skylight beside the west window, 6 in in from the wall face (the roof is 6 1/2 in above the
    ceiling at the wall). The bath's ceiling lights are the baths zone's and are laid clear of the well there."""
    from . import revision_spec as S
    return build(ctx, 'Primary bath skylight', *S.PRIMARY_BATH_SKY)
