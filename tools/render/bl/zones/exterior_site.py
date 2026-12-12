"""Grounds and hardscape: the ground plane, the walls' feet below the floor line (stucco to a screed line, the
concrete band below), lawn / bed / pebble surfaces, the two rear landings, side-yard pavers, the slab of the open
entry recess with the concrete landing in front of it, the driveway with its gravel joints, sidewalk, curb, gutter
and street (runs inside Blender).

Nineteenth round (sizes/latestDesign.pdf, sheets A2.0 and A3.0): the ground lies 11 in below the house floor at the
street and 1'-2" at the rear (exterior_layout.grade). What lies on the ground near the house is built against that
line; the street, the fences, the planting and the neighbourhood are still modelled on the level site at -0.60 and
set down on the ground by settle(), which the zone runs last.
"""
import math

import bpy

from ..common import FT
from . import exterior_layout as L
from .exterior_util import GRADE, MB, flat_mat, rng, tex_mat, varied

SUB = 'site'


def _rect(mb, r, y0, y1, mi=0):
    x0, x1, z0, z1 = r
    return mb.box(x0, x1, y0, y1, z0, z1, mi)


def _surface(ctx, name, r, top, mat, hfn=None, step=1.0, thick=0.08):
    """Flat (or height-field) surface slab over rect r ON THE LEVEL SITE. Returns the object (used for scattering)."""
    x0, x1, z0, z1 = r
    mb = MB()
    if hfn is None:
        mb.box(x0, x1, top - thick, top, z0, z1)
    else:
        mb.grid(x0, x1, z0, z1, hfn, step)
    ob = mb.obj(ctx, name, mat, SUB)
    return ob


# The ground follows sheet A3.0 (L.grade): 1'-2" below the floor behind the house, 11 in from z 11.608 to the
# street, a straight 3 in rise between. What lies on the ground is built against that line.
_BREAKS = (L.GRADE_REAR_Z, L.GRADE_BREAK_Z)          # where the ground line bends


def _gbox(mb, x0, x1, d0, d1, z0, z1, mi=0):
    """Box lying on the ground: its top is d1 above the ground line and follows it (the box is split where the
    line bends), its bottom is level, d0 above the lowest ground under it."""
    x0, x1 = min(x0, x1), max(x0, x1)
    z0, z1 = min(z0, z1), max(z0, z1)
    zs = [z0] + [b for b in _BREAKS if z0 + 1e-6 < b < z1 - 1e-6] + [z1]
    y0 = min(L.grade(z0), L.grade(z1)) + d0
    for a, b in zip(zs[:-1], zs[1:]):
        ta, tb = L.grade(a) + d1, L.grade(b) + d1
        mb.box_pts([(x0, a), (x1, a), (x1, b), (x0, b)], y0, 0, mi, ytop=[ta, ta, tb, tb])


def _ground_surface(ctx, name, r, d, mat, thick=0.08):
    """Surface slab whose top is d above the ground line. r: one rectangle or a list of rectangles (one object).
    Returns the object (used for scattering)."""
    mb = MB()
    for x0, x1, z0, z1 in ([r] if isinstance(r[0], (int, float)) else r):
        _gbox(mb, x0, x1, d - thick, d, z0, z1)
    return mb.obj(ctx, name, mat, SUB)


def _level_surface(ctx, name, polys, d, mat, thick=0.08):
    """Surface slab over plan polygons that lie where the ground is level (in front of the house); top d above it."""
    mb = MB()
    for pts in polys:
        y = L.grade(min(p[1] for p in pts)) + d
        mb.box_pts(list(pts), y - thick, y)
    return mb.obj(ctx, name, mat, SUB)


# --------------------------------------------------------------------------------- ground
def far_lawn_mat():
    """Neighbourhood lawns (ground plane): procedural mown-grass colour with patchy variation."""
    m = bpy.data.materials.get('Z_exterior_far_lawn')
    if m:
        return m
    from .exterior_util import _srgb
    m = bpy.data.materials.new('Z_exterior_far_lawn')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get('Principled BSDF')
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    n1 = nt.nodes.new('ShaderNodeTexNoise')
    n1.inputs['Scale'].default_value = 0.35
    n1.inputs['Detail'].default_value = 6.0
    nt.links.new(geo.outputs['Position'], n1.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.elements[0].position = 0.35
    cr.elements[0].color = _srgb('#3f5524')
    cr.elements[1].position = 0.7
    cr.elements[1].color = _srgb('#6a7a3c')
    nt.links.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    n2 = nt.nodes.new('ShaderNodeTexNoise')
    n2.inputs['Scale'].default_value = 60.0
    n2.inputs['Detail'].default_value = 2.0
    nt.links.new(geo.outputs['Position'], n2.inputs['Vector'])
    mix = nt.nodes.new('ShaderNodeMix')
    mix.data_type = 'RGBA'
    mix.blend_type = 'MULTIPLY'
    mix.inputs['Factor'].default_value = 0.35
    nt.links.new(ramp.outputs['Color'], mix.inputs['A'])
    nt.links.new(n2.outputs['Color'], mix.inputs['B'])
    nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.92
    try:
        b.inputs['Specular IOR Level'].default_value = 0.3
    except KeyError:
        pass
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.4
    bump.inputs['Distance'].default_value = 0.01
    nt.links.new(n2.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    m.diffuse_color = _srgb('#55692f')
    return m


def ground(ctx):
    far = far_lawn_mat()
    mb = MB()
    E = 900.0
    # strips along the ground line, 0.02 ft under it (as the plane lay under the level site before this round).
    # Across the lot's width only (xa .. xb: just inside the outer edges of the front lawn and of the east bed) it
    # lies 0.09 ft under the line from the wing's street face to the sidewalk: the gravel in the driveway's joints
    # lies 0.05 ft under the line. West and east of the lot it stays 0.02 ft under the line, so the shrubs of the
    # neighbours' front yards, which stand on the bare plane, stand as high over it as before.
    # The street right-of-way (sidewalk .. far park strip) is modelled separately (street()); what lies south of
    # it sits as far below the sidewalk as before (L.ROW_DROP).
    xa, xb = L.FW + 0.13, L.FE - 0.13
    za, zb, zw = L.BED3_FRONT - 0.5, L.BED3_FRONT, L.SIDEWALK[0]
    zs = [-E, L.GRADE_REAR_Z, L.GRADE_BREAK_Z, za]
    for a, b in zip(zs[:-1], zs[1:]):
        ya, yb = L.grade(a) - 0.02, L.grade(b) - 0.02
        mb.quad((-E, ya, a), (E, ya, a), (E, yb, b), (-E, yb, b))
    hi, lo = L.grade(zw) - 0.02, L.grade(zw) - 0.09       # (the ground is level from the wing's face to the street)
    for x0, x1 in ((-E, xa), (xb, E)):                    # beside the lot
        mb.quad((x0, hi, za), (x1, hi, za), (x1, hi, zw), (x0, hi, zw))
    mb.quad((xa, hi, za), (xb, hi, za), (xb, lo, zb), (xa, lo, zb))       # the lot: down under the wing's face ...
    mb.quad((xa, lo, zb), (xb, lo, zb), (xb, lo, zw), (xa, lo, zw))       # ... and level to the sidewalk
    for x in (xa, xb):                                    # the step between the two levels, closed on both sides
        mb.face([mb.vert(x, hi, za), mb.vert(x, hi, zb), mb.vert(x, lo, zb)])
        mb.quad((x, hi, zb), (x, hi, zw), (x, lo, zw), (x, lo, zb))
    y = L.FLAT + L.ROW_DROP - 0.02
    mb.quad((-E, y, L.FAR_PARK[0]), (E, y, L.FAR_PARK[0]), (E, y, E), (-E, y, E))
    # ground under the street right-of-way too, below everything that is modelled there (the kerbs' feet), and
    # closed against the ground on both sides: the sidewalk's tooled joints are slots, and nothing may show through
    yr = L.STREET_Y - 0.45
    mb.quad((-E, yr, zw), (E, yr, zw), (E, yr, L.FAR_PARK[0]), (-E, yr, L.FAR_PARK[0]))
    for x0, x1, y0 in ((-E, xa, hi), (xa, xb, lo), (xb, E, hi)):
        mb.quad((x0, y0, zw), (x1, y0, zw), (x1, yr, zw), (x0, yr, zw))
    mb.quad((-E, yr, L.FAR_PARK[0]), (E, yr, L.FAR_PARK[0]), (E, y, L.FAR_PARK[0]), (-E, y, L.FAR_PARK[0]))
    ob = mb.obj(ctx, 'ext ground plane', far, SUB)
    # flip so normals face up (quads were given clockwise in Blender space)
    for p in ob.data.polygons:
        if p.normal.z < 0:
            p.flip()
    return ob


# ------------------------------------------------------------------- the walls below the floor line
# The floor is 11 in (street) to 1'-2" (rear) above the ground. The walls of the shell stand on the floor's level;
# below it the site zone builds their feet as bands behind the finished faces, mitred at the corners:
#   * `ext wall base`: the stucco carried down from y 0 to a level screed line at -0'-5", flush with the faces;
#   * `ext recess wall base`: the same in the open entry recess, in the entry's wood cladding, down to the recess
#     slab, whose top is on the same line (no concrete shows in the recess);
#   * `ext foundation plinth`: the concrete band below the screed line, 1/8 in behind the stucco's face, down
#     into the ground (to 6 in below the rear ground), open at the vehicle door and at the garage's side door; it
#     shows 6 in at the street, 9 in at the rear;
#   * `ext foundation footing`: the same concrete under those two doors, below the garage floor's level;
#   * `ext recess foundation`: the same concrete under the recess's three wall bases, on the finished faces,
#     hidden behind the recess slab's sides.
# Inside the garage, whose floor lies 11 in lower, bl/garage.py carries the paint down on bases under the walls'
# inner halves. Every piece is an object of its own, one closed prism.
PLINTH_E = 1.0 / 96.0                     # 1/8 in: the concrete stands this far behind the stucco face
BASE_W = 0.225                            # depth of the bands behind the finished face (to an outer wall's middle)


def _inset(poly, e):
    """Plan polygon [(x, z), ...] with every edge moved inwards by e (outwards when e is negative)."""
    n = len(poly)
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    sgn = 1.0 if area > 0 else -1.0
    out = []
    for i in range(n):
        p0, p1, p2 = poly[i - 1], poly[i], poly[(i + 1) % n]
        d1 = (p1[0] - p0[0], p1[1] - p0[1])
        d2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1, l2 = math.hypot(*d1), math.hypot(*d2)
        n1 = (-d1[1] / l1 * sgn, d1[0] / l1 * sgn)          # inward normals of the two edges at p1
        n2 = (-d2[1] / l2 * sgn, d2[0] / l2 * sgn)
        k = e / max(1.0 + n1[0] * n2[0] + n1[1] * n2[1], 1e-6)
        out.append((p1[0] + (n1[0] + n2[0]) * k, p1[1] + (n1[1] + n2[1]) * k))
    return out


def _ring(poly, w0, w1, cuts=None, only=None):
    """Band along the plan polygon `poly`, between its edges moved inwards by w0 and by w1, mitred at the
    corners: a list of (edge index, four-sided plan piece). cuts {edge index: (c0, c1)}: the band is left open
    between c0 and c1 of the coordinate that runs along that (axis-parallel) edge, with square ends; a cut that
    reaches past an end of the edge leaves no piece there. only: the edges to build (default all)."""
    a, b = (_inset(poly, w0) if w0 else list(poly)), _inset(poly, w1)
    n = len(poly)
    out = []
    for i in range(n):
        if only is not None and i not in only:
            continue
        j = (i + 1) % n
        A, B, C, D = a[i], a[j], b[i], b[j]
        cut = (cuts or {}).get(i)
        if not cut:
            out.append((i, [A, B, D, C]))
            continue
        k = 0 if abs(poly[j][0] - poly[i][0]) > abs(poly[j][1] - poly[i][1]) else 1    # coordinate along the edge
        up = poly[j][k] > poly[i][k]
        c0, c1 = (min(cut), max(cut)) if up else (max(cut), min(cut))

        def at(q, c):
            return (c, q[1]) if k == 0 else (q[0], c)

        def before(u, v):                 # u comes before v on the way along the edge
            return u < v - 1e-6 if up else u > v + 1e-6
        if before(poly[i][k], c0):
            out.append((i, [A, at(A, c0), at(C, c0), C]))
        if before(c1, poly[j][k]):
            out.append((i, [at(B, c1), B, D, at(D, c1)]))
    return out


def house_outline():
    """Finished outer faces of the house, clockwise on the plan from the rear west corner: rear wall (edge 0),
    east wall with the garage's side door (1), garage front with the vehicle door (2), the recess's east, back and
    west faces (3, 4, 5), the bay, which is the wing's whole street end: its east cant, its front, its west cant
    (6, 7, 8), the west wall (9). The recess's west face ends on the bay's stucco corner, the west wall begins on
    the other."""
    r, b = L.RECESS, L.BAY
    return [(L.HX0, L.HZ0), (L.HX1, L.HZ0), (L.HX1, L.GARAGE_FRONT), (r[1], L.GARAGE_FRONT), (r[1], r[2]),
            (r[0], r[2]), b[3], b[2], b[1], b[0]]


EDGE_EAST, EDGE_GARAGE = 1, 2
EDGES_RECESS = (3, 4, 5)
EDGE_RECESS_WEST = 5                      # the recess's west face; the next edge is the bay's east cant
WING_CORNER = 6                           # the outline's corner between those two: the bay's stucco corner there
# The bands' pieces are named by a running number. A band along the outer walls keeps one number free in front of
# the piece under the bay's east cant and one in front of the west wall's: the places of a straight piece of
# street wall each side of the bay, which the wing does not have (the bay is its whole street end). So every
# piece of the bands has the number it has always had.
FREE_BEFORE = (6, 9)


def plinth(ctx):
    """The walls below the floor line (see the comment above)."""
    yb = L.GRADE_REAR - 0.5                   # the concrete's foot, in the ground everywhere
    sill = L.GRADE_FRONT - 0.03               # under the garage's two doors the concrete starts here
    out = house_outline()
    n = len(out)
    cuts = {EDGE_EAST: L.SIDE_DOOR_Z, EDGE_GARAGE: L.VEHICLE_DOOR}
    walls = [i for i in range(n) if i not in EDGES_RECESS]
    # At the recess's mouth the stucco of the bay's east cant ends square on the recess's west face: above the
    # floor line the end of its skin shows there as a white strip, beside the cladding (bl/roof.bay). The two
    # bases meet on the same line, not on the corner's mitre: the cladding's base ends at the back of the skin (the
    # corner of the wall box) and the stucco's base takes the corner (with the mitre a sliver of cladding stood
    # under the white strip). At the garage's corner the cladding runs to the corner at every height
    # (bl/garage.street_corners), and the mitre there stays.
    skin_z = L.BAY_BOX[3][1]                                # 52.378: the back of the bay's stucco skin on that face

    def at_wing_corner(i, q):
        if i == EDGE_RECESS_WEST:                           # [recess back, corner, corner inside, back inside]
            return [q[0], (q[1][0], skin_z)] + q[2:]
        if i == EDGE_RECESS_WEST + 1:                       # [corner, bay, bay inside, corner inside]
            return [(q[0][0], skin_z)] + q
        return q

    def band(name, mat, ring, y0, y1, fix=lambda i, q: q):
        """The pieces of one band, with the free numbers (FREE_BEFORE) as None."""
        got = []
        for i, q in ring:
            if i in FREE_BEFORE:
                got.append(None)
            got.append((name, mat, fix(i, q), y0, y1))
        return got
    pieces = band('ext wall base', 'stucco', _ring(out, 0.0, BASE_W, cuts, walls), L.SCREED_Y, 0.0, at_wing_corner)
    pieces += [('ext recess wall base', 'wood_cladding', at_wing_corner(i, q), L.PORCH_TOP, 0.0)
               for i, q in _ring(out, 0.0, BASE_W, None, EDGES_RECESS)]
    # the recess's east face runs 0.28 ft further south than the slab (to the garage's street face): there the
    # concrete shows above the landing as on the street face
    cuts_c = dict(cuts)
    cuts_c[3] = (L.RECESS[2] - 1.0, L.RECESS[3])
    pieces += band('ext foundation plinth', 'foundation', _ring(out, PLINTH_E, BASE_W, cuts_c, walls + [3]), yb,
                   L.SCREED_Y)
    # under the two doors the concrete runs through below the garage floor's level
    (d0, d1), (v0, v1) = L.SIDE_DOOR_Z, L.VEHICLE_DOOR
    pieces += [('ext foundation footing', 'foundation',
                [(L.HX1 - BASE_W, d0), (L.HX1 - PLINTH_E, d0), (L.HX1 - PLINTH_E, d1), (L.HX1 - BASE_W, d1)], yb, sill),
               ('ext foundation footing', 'foundation',
                [(v0, L.GARAGE_FRONT - BASE_W), (v1, L.GARAGE_FRONT - BASE_W), (v1, L.GARAGE_FRONT - PLINTH_E),
                 (v0, L.GARAGE_FRONT - PLINTH_E)], yb, sill)]
    # In the recess no band shows: the slab lies against the three faces and its top is the screed line. But the
    # band stands 1/8 in behind the finished faces and ended at the recess's mouth, so on both sides of the mouth
    # a slit 1/8 in wide, from the landing up to the slab's top, was open to the space under the house; and along
    # the slab's eased top edge a line of sight passed under the cladding's foot. The same concrete now stands
    # under the recess's three wall bases too, behind the slab's sides (`ext recess foundation`, 0.002 ft off the
    # slab, so that no two faces lie in one plane; it shows only behind the slab's eased edge), and at the mouth
    # two pieces of the band close the slit against the slab's side: on the wing's side from the band's mitred
    # end under the bay's east cant to the slab (the band's face under that cant runs on to x 15.535; the slab
    # reaches 1 1/2 in further toward the street than the wing's corner), on the garage's side behind the slab's
    # street edge (its end shows flush with that edge).
    rx0, rx1, _rz0, rz1 = L.RECESS
    e, w, cap = PLINTH_E, BASE_W, 0.1
    pieces += [('ext recess foundation', 'foundation', q, yb, L.SCREED_Y)
               for _, q in _ring(out, 0.002, BASE_W, {3: (rz1 - cap, L.GARAGE_FRONT + 1.0)}, EDGES_RECESS)]
    pe, pw = _inset(out, e)[WING_CORNER], _inset(out, w)[WING_CORNER]      # the band's mitred end at the wing's corner
    qe = _inset(out, e)[WING_CORNER + 1]                                   # ... and its face's other end
    ze = pe[1] + (rx0 - pe[0]) * (qe[1] - pe[1]) / (qe[0] - pe[0])         # that face carried on to the slab's side
    pieces += [('ext foundation plinth', 'foundation', [pe, (rx0, ze), (rx0, pw[1]), pw], yb, L.SCREED_Y),
               ('ext foundation plinth', 'foundation',
                [(rx1, rz1), (rx1 + w, rz1), (rx1 + w, rz1 - cap), (rx1, rz1 - cap)], yb, L.SCREED_Y)]
    for i, piece in enumerate(pieces):
        if piece is None:                                   # a free number
            continue
        name, mat, pts, y0, y1 = piece
        mb = MB()
        mb.box_pts(pts, y0, y1)
        mb.obj(ctx, f'{name} {i:02d}', mat, SUB)
    return len([p for p in pieces if p is not None])


# ----------------------------------------------------------------------------------- rear landings
SAPELE_MEAN = (0.5656, 0.2196, 0.1008)          # linear mean colour of Poly Haven sapele_veneer (2k diffuse)
IPE_GRAIN = 1.3                                   # grain contrast boost
# oiled ipe, board-to-board: a narrow band of mid browns (less red / saturation than fresh-cut ipe, as an
# oiled deck reads in sun). The value spread is about half of what reads as 'striped' in full sun.
IPE_PALETTE = ['#573823', '#5e3c26', '#633c22', '#664026', '#69452c', '#613e2a', '#6e482c', '#5b3b27', '#66432b']


def ipe_mat(ctx, along='x'):
    """Ipe for individually modelled deck boards: sapele grain running along the board, a random texture
    offset and tone per board (Object Info Random). Falls back to a per-object varied library ipe."""
    name = f'Z_exterior_ipe_{along}'
    m = bpy.data.materials.get(name)
    if m:
        return m
    from .. import assets
    from .exterior_util import _srgb
    try:
        maps = assets.texture('sapele_veneer', res='2k')
    except Exception:
        return varied(ctx, 'ipe_deck', 0.16)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get('Principled BSDF')
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    oi = nt.nodes.new('ShaderNodeObjectInfo')
    off = nt.nodes.new('ShaderNodeCombineXYZ')
    for k, f in (('X', 13.7), ('Y', 5.3), ('Z', 2.1)):
        mm = nt.nodes.new('ShaderNodeMath')
        mm.operation = 'MULTIPLY'
        mm.inputs[1].default_value = f
        nt.links.new(oi.outputs['Random'], mm.inputs[0])
        nt.links.new(mm.outputs[0], off.inputs[k])
    add = nt.nodes.new('ShaderNodeVectorMath')
    add.operation = 'ADD'
    nt.links.new(geo.outputs['Position'], add.inputs[0])
    nt.links.new(off.outputs['Vector'], add.inputs[1])
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (0, 0, math.pi / 2 if along == 'x' else 0.0)
    mp.inputs['Scale'].default_value = (1 / 0.9, 1 / 2.2, 1 / 0.9)
    nt.links.new(add.outputs['Vector'], mp.inputs['Vector'])

    def img(key, nc):
        t = nt.nodes.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(maps[key], check_existing=True)
        if nc:
            t.image.colorspace_settings.name = 'Non-Color'
        t.projection = 'BOX'
        t.projection_blend = 0.15
        nt.links.new(mp.outputs['Vector'], t.inputs['Vector'])
        return t
    d = img('diffuse', False)
    # Grade the (bright orange) sapele scan to real ipe: normalise by the scan's mean colour, boost the grain
    # contrast, then multiply by a per-board colour picked from an ipe palette (Object Info Random), so the
    # deck reads as deep brown boards with the strong board-to-board variation of real ipe, not salmon.
    norm = nt.nodes.new('ShaderNodeVectorMath')
    norm.operation = 'DIVIDE'
    norm.inputs[1].default_value = SAPELE_MEAN
    nt.links.new(d.outputs['Color'], norm.inputs[0])
    con = nt.nodes.new('ShaderNodeVectorMath')
    con.operation = 'MULTIPLY_ADD'
    con.inputs[1].default_value = (IPE_GRAIN,) * 3
    con.inputs[2].default_value = (1.0 - IPE_GRAIN,) * 3
    nt.links.new(norm.outputs['Vector'], con.inputs[0])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.interpolation = 'CONSTANT'
    cr.elements[0].color = _srgb(IPE_PALETTE[0])
    cr.elements[1].position = 1.0
    cr.elements[1].color = _srgb(IPE_PALETTE[-1])
    for i, hx in enumerate(IPE_PALETTE[1:-1]):
        e = cr.elements.new((i + 1) / (len(IPE_PALETTE) - 1))
        e.color = _srgb(hx)
    nt.links.new(oi.outputs['Random'], ramp.inputs['Fac'])
    col = nt.nodes.new('ShaderNodeVectorMath')
    col.operation = 'MULTIPLY'
    nt.links.new(con.outputs['Vector'], col.inputs[0])
    nt.links.new(ramp.outputs['Color'], col.inputs[1])
    nt.links.new(col.outputs['Vector'], b.inputs['Base Color'])
    if 'rough' in maps:
        r_ = img('rough', True)
        rm = nt.nodes.new('ShaderNodeMapRange')
        rm.inputs['To Min'].default_value = 0.55
        rm.inputs['To Max'].default_value = 0.72
        nt.links.new(r_.outputs['Color'], rm.inputs['Value'])
        nt.links.new(rm.outputs['Result'], b.inputs['Roughness'])
    if 'nor_gl' in maps:
        n_ = img('nor_gl', True)
        nm = nt.nodes.new('ShaderNodeNormalMap')
        nm.inputs['Strength'].default_value = 0.8
        nt.links.new(n_.outputs['Color'], nm.inputs['Color'])
        nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    try:
        b.inputs['Specular IOR Level'].default_value = 0.25
        b.inputs['Coat Weight'].default_value = 0.0
    except KeyError:
        pass
    m.diffuse_color = _srgb('#7a4a2d')
    return m


def deck(ctx, out):
    """The two rear landings of sheet A2.1, platforms against the rear wall at the two doors: 'deck', 4'-6" x 3'-0"
    at the living room's door (the long ipe deck until the eighteenth round), and 'landing', 7'-0" x 3'-0" at the
    primary bedroom's sliding door. Tops 7 in below the floor, ipe boards as before, the three free sides closed
    down to the rear ground by fascia boards; no step round them."""
    out['deck_boards'] = _platform(ctx, 'deck', L.DECK, rng(11)) + _platform(ctx, 'landing', L.LANDING, rng(12))


def _platform(ctx, tag, rect, r):
    """Ipe platform against the rear wall: a picture-frame border on its three free sides, field boards running
    east-west, fascia boards from the boards down to the ground."""
    ipe = ipe_mat(ctx, 'x')
    ipe_z = ipe_mat(ctx, 'z')
    x0, x1, z0, z1 = rect
    top = L.DECK_TOP
    g = L.GRADE_REAR                                # the landings stand on the rear ground
    bw, gap, th = 0.458, 0.018, 0.075               # 5.5" boards, 3/16" gaps, 7/8" thick
    ft_ = 0.06                                      # fascia boards
    # dark substructure so board gaps read as shadow, not void
    sub = MB()
    sub.box(x0 + ft_ + 0.005, x1 - ft_ - 0.005, g - 0.05, top - th - 0.01, z0 + ft_ + 0.005, z1 - 0.01)
    sub.obj(ctx, f'ext {tag} substructure', flat_mat('Z_exterior_shadow', '#1d1a17', 0.95), SUB)
    n = 0

    def board(name, bx0, bx1, bz0, bz1, by):
        nonlocal n
        mb = MB()
        mb.box(bx0, bx1, by - th, by, bz0, bz1)
        mat = ipe if abs(bx1 - bx0) >= abs(bz1 - bz0) else ipe_z
        mb.obj(ctx, name, mat, SUB, bevel=0.012, segments=2)
        n += 1

    # picture-frame border boards (run along the edges), mitre simplified to butt joints
    fb = bw
    board(f'ext {tag} frame N', x0, x1, z0, z0 + fb, top)
    board(f'ext {tag} frame W', x0, x0 + fb, z0 + fb + gap, z1, top)
    board(f'ext {tag} frame E', x1 - fb, x1, z0 + fb + gap, z1, top)
    # field boards east-west, one board per row (both landings are shorter than a board)
    fx0, fx1 = x0 + fb + gap, x1 - fb - gap
    z = z0 + fb + gap
    row = 0
    while z + bw <= z1 + 0.001:
        board(f'ext {tag} board {row}', fx0, fx1, z, z + bw, top)
        z += bw + gap
        row += 1
    # fill the last sliver against the house (ripped board)
    if z1 - z > 0.06:
        board(f'ext {tag} board rip', fx0, fx1, z, z1, top)
    # fascia boards on the three free sides, under the boards' nosing, down into the ground
    fasc = MB()
    fasc.box(x0 + 0.02, x1 - 0.02, g - 0.06, top - th, z0 + 0.02, z0 + 0.02 + ft_)
    fasc.box(x0 + 0.02, x0 + 0.02 + ft_, g - 0.06, top - th, z0 + 0.02 + ft_, z1)
    fasc.box(x1 - 0.02 - ft_, x1 - 0.02, g - 0.06, top - th, z0 + 0.02 + ft_, z1)
    fasc.obj(ctx, f'ext {tag} fascia', ipe, SUB, bevel=0.008, segments=1)
    return n


# ---------------------------------------------------------------------------- soft surfaces
def soft_surfaces(ctx, out):
    soil = tex_mat('Z_exterior_lawn_soil', 'leafy_grass', 1.2, tint='#6f7a4a', value=0.55)   # thatch under the blades
    mulch = ctx.mat('soil_mulch')
    peb = ctx.mat('pebbles_river')
    lawns, beds, pebs = [], [], []
    # heights above the ground line (L.grade), as each surface lay above the level site before this round: lawn on
    # the line, mulch 0.04 over it, pebbles and the dark gravel strips 0.03 over it (V19-OUTSIDE-24: every site
    # surface keeps its height above the ground under it). Only the gravel in the driveway's joints lies under the
    # line (driveway()): it keeps its depth under the concrete beside it.
    top_lawn, top_bed, top_peb = 0.0, 0.04, 0.03
    to_fence = L.SURFACE_TO_FENCE                       # surfaces that run on under the low front fence
    for i, r in enumerate(L.LAWNS_REAR):
        lawns.append(_ground_surface(ctx, f'ext lawn rear {i}', r, top_lawn, soil))
    lawns.append(_ground_surface(ctx, 'ext lawn front', to_fence.get('lawn front', L.FRONT_LAWN), top_lawn, soil))
    # where the paver walk and its gravel lay: lawn from the bed and the landing to the sidewalk
    lawns.append(_level_surface(ctx, 'ext lawn front east', L.FRONT_LAWN_EAST, top_lawn, soil))
    for nm, r in (('rear', L.REAR_BED), ('west side', L.W_BED), ('east side', L.E_BED),
                  ('west front', L.W_FRONT_BED), ('front', [L.FRONT_BED] + L.FRONT_BED_CORNERS),
                  ('east front 1', L.E_FRONT_BED1),
                  ('east front 2', L.E_FRONT_BED2)):       # (east front 2 was banked up to the driveway's edge)
        beds.append(_ground_surface(ctx, f'ext bed {nm}', r, top_bed, mulch))
    # pebble fields: blue-grey river pebbles in the back / side yards, black beach pebbles out front
    dark = ctx.mat('gravel_dark')
    rings = []
    for tag, (bx0, bx1, bz0, bz1), (px0, px1, pz0, _) in (('deck', L.DECK_BORDER, L.DECK),
                                                         ('landing', L.LANDING_BORDER, L.LANDING)):
        rings += [(f'{tag} N', (bx0, bx1, bz0, pz0)), (f'{tag} W', (bx0, px0, pz0, bz1)),
                  (f'{tag} E', (px1, bx1, pz0, bz1))]
    # the east side yard's pebbles end at the chimney's faces
    cx0, cx1, cz0, cz1 = L.CHIMNEY
    ex0, ex1, ez0, ez1 = L.E_PEB
    east = [(ex0, ex1, ez0, cz0), (cx1, ex1, cz0, cz1), (ex0, ex1, cz1, ez1)]
    for nm, r in rings + [('drip rear W', L.DRIPS[0]), ('drip rear M', L.DRIPS[1]), ('drip rear E', L.DRIPS[2]),
                          ('west side', L.W_PEB), ('east side', east)]:
        ob = _ground_surface(ctx, f'ext pebbles {nm}', r, top_peb, peb)
        ob['pebble'] = 'river'
        pebs.append(ob)
    for nm, r in (('front strip', to_fence.get('pebbles front strip', L.FRONT_STRIP)),
                  ('bank', L.STRIP)):                      # (the strip beside the driveway: level now)
        ob = _ground_surface(ctx, f'ext pebbles {nm}', r, top_peb, dark)
        ob['pebble'] = 'black'
        pebs.append(ob)
    # steel landscape edging between lawn and beds / pebbles
    steel = flat_mat('Z_exterior_steel_edging', '#2a2826', 0.55, 0.6)
    ed = MB()
    e0, e1 = -0.06, 0.08                              # (against the ground line)
    t = 0.02
    zb = L.REAR_BED[3]
    _gbox(ed, L.REAR_BED[0], L.REAR_BED[1], e0, e1, zb - t, zb)
    for d in L.DRIPS:
        _gbox(ed, d[0], d[1], e0, e1, d[2] - t, d[2])
    d = L.DRIPS[0]
    _gbox(ed, d[0] - t, d[0], e0, e1, d[2], d[3])
    d = L.DRIPS[2]
    _gbox(ed, d[1], d[1] + t, e0, e1, d[2], d[3])
    for (x0, x1, z0, z1) in (L.DECK_BORDER, L.LANDING_BORDER):
        _gbox(ed, x0, x1, e0, e1, z0 - t, z0)
        _gbox(ed, x0 - t, x0, e0, e1, z0, d[2] - t)
        _gbox(ed, x1, x1 + t, e0, e1, z0, d[2] - t)
    # side yards: edging between pebble field and fence bed, and where lawn meets them
    _gbox(ed, L.W_BED[1] - t / 2, L.W_BED[1] + t / 2, e0, e1, L.W_BED[2], L.W_BED[3])
    _gbox(ed, L.E_BED[0] - t / 2, L.E_BED[0] + t / 2, e0, e1, L.E_BED[2], L.E_BED[3])
    _gbox(ed, L.W_BED[0], L.HX0, e0, e1, L.HZ0 - t, L.HZ0)
    _gbox(ed, L.HX1, L.E_BED[1], e0, e1, L.HZ0 - t, L.HZ0)
    # front: between the bed and the lawn (on to the landing), and between the lawn and the gravel strip
    fl, fb, st = L.FRONT_LAWN, L.FRONT_BED, L.STRIP
    _gbox(ed, fl[0], fb[1], e0, e1, fl[2] - t, fl[2])
    _gbox(ed, fb[1], fb[1] + t, e0, e1, L.LANDING_SLAB[-1][1], fb[3])
    _gbox(ed, st[0] - t, st[0], e0, e1, st[2], st[3])
    _gbox(ed, st[0], st[1], e0, e1, st[2] - t, st[2])
    ed.obj(ctx, 'ext steel edging', steel, SUB)
    out['lawns'], out['beds'], out['pebbles'] = lawns, beds, pebs


# ---------------------------------------------------------------------------- side pavers
def side_pavers(ctx):
    """Stepping pavers in both side yards, as built, lying on the ground (they rake with it north of z 11.608).
    The two of the east side yard that would lie under the chimney are not laid; the others keep their numbers."""
    pav = varied(ctx, 'concrete_paver', 0.07, 'Z_exterior_paver_var')
    cx0, cx1, cz0, cz1 = L.CHIMNEY
    n, laid = 0, 0
    for (px0, px1), (zs, ze) in ((L.W_PAVERS_X, (L.HZ0 + 0.6, L.GATE_WZ - 0.6)),
                                 (L.E_PAVERS_X, (L.HZ0 + 0.6, L.GATE_EZ - 0.6))):
        z = zs
        while z + 2.0 <= ze:
            if not (px0 < cx1 and px1 > cx0 and cz0 < z + 1.0 < cz1):
                mb = MB()
                _gbox(mb, px0, px1, -0.15, 0.09, z, z + 2.0)
                mb.obj(ctx, f'ext side paver {n}', pav, SUB, bevel=0.02, segments=2)
                laid += 1
            n += 1
            z += 2.0 + 0.33
    return laid


# ------------------------------------------------------------------------------ entry
def porch_and_walk(ctx):
    """The open entry recess and its approach (sheet A2.0): the recess slab 5 in below the floor, wall to wall and
    out to the wing's street line, whose street edge is one riser of 6 in; in front of it the concrete landing,
    flush with the driveway and joined to its west edge. No canopy, no piers, no walk to the street."""
    x0, x1, z0, z1 = L.RECESS
    mb = MB()
    mb.box(x0, x1, L.GRADE_FRONT - 0.3, L.PORCH_TOP, z0, z1)
    # pavers on the top only; the slab's edge (the riser) is plain concrete
    mb.mi = [0 if k == 1 else 1 for k in range(len(mb.f))]         # box_pts: face 0 bottom, 1 top, then the sides
    mb.obj(ctx, 'ext porch slab', ['porch_pavers', 'concrete_drive'], SUB, bevel=0.015, segments=2)
    conc = varied(ctx, 'concrete_drive', 0.05, 'Z_exterior_drive_var')
    mb = MB()
    mb.box_pts(list(L.LANDING_SLAB), L.GRADE_FRONT - 0.35, L.GRADE_FRONT)
    mb.obj(ctx, 'ext entry landing', conc, SUB, bevel=0.02, segments=2)
    return 2


def driveway(ctx):
    """Broom-finish concrete panels with 4" black beach-pebble joints (1077 W McKinley driveway look), width,
    panels and joints as built; level on the front ground line from the garage slab's street edge to the sidewalk.
    Returns the joint surfaces (scattered with black pebbles by exterior_plants)."""
    conc = varied(ctx, 'concrete_drive', 0.05, 'Z_exterior_drive_var')
    x0, x1, z0, z1 = L.DRIVE
    joint = 0.34
    npan = 6
    pitch = (z1 - z0 + joint) / npan
    pw = pitch - joint
    gb = L.GRADE_FRONT
    joints = []
    for k in range(npan):
        a = z0 + k * pitch
        b = a + pw
        mb = MB()
        mb.box(x0, x1, gb - 0.35, gb, a, b)
        mb.obj(ctx, f'ext driveway panel {k}', conc, SUB, bevel=0.02, segments=2)
        if k < npan - 1:
            j0, j1 = b, b + joint
            mb = MB()
            # pebbles (up to ~0.05 ft tall) fill the joint to just under flush, so the dark strips stay
            # visible from the street at grazing angles
            mb.box(x0 + 0.01, x1 - 0.01, gb - 0.3, gb - 0.048, j0 + 0.005, j1 - 0.005)
            ob = mb.obj(ctx, f'ext driveway joint {k}', 'gravel_dark', SUB)
            ob['pebble'] = 'black'
            joints.append(ob)
    return joints


# ------------------------------------------------------------------------------ street
# (modelled on the level site, GRADE / L.WALK_TOP / L.STREET_TOP; settle() sets it down)
def street(ctx, out):
    conc = varied(ctx, 'concrete_drive', 0.04, 'Z_exterior_walk_var')
    asphalt = tex_mat('Z_exterior_asphalt', 'asphalt_02', 2.5, tint='#9a9a9a', rough_mul=1.0)
    XA, XB = -420.0, 470.0
    # sidewalks: 5 ft scored panels (0.04 ft tooled gaps)
    for nm, (za, zb) in (('near', L.SIDEWALK), ('far', L.FAR_WALK)):
        mb = MB()
        x = XA
        while x < XB:
            mb.box(x + 0.02, x + 4.98, GRADE - 0.3, L.WALK_TOP, za, zb)
            x += 5.0
        mb.obj(ctx, f'ext sidewalk {nm}', conc, SUB)
    # driveway apron across the near park strip, sloping to the gutter lip
    dx0, dx1 = L.DRIVE[0] - 0.5, L.DRIVE[1] + 0.5
    mb = MB()
    a, b = L.PARK[0], L.CURB[1]
    mb.box_pts([(dx0, a), (dx1, a), (dx1, b), (dx0, b)], L.STREET_TOP - 0.4, 0,
               ytop=[L.WALK_TOP, L.WALK_TOP, L.STREET_TOP + 0.02, L.STREET_TOP + 0.02])
    mb.obj(ctx, 'ext driveway apron', conc, SUB, bevel=0.01, segments=1)
    # curbs + gutters (near: cut at the apron)
    cg = MB()
    for (xa, xb) in ((XA, dx0), (dx1, XB)):
        cg.box(xa, xb, L.STREET_TOP - 0.4, L.WALK_TOP, L.CURB[0], L.CURB[1])
    cg.box(XA, XB, L.STREET_TOP - 0.4, L.WALK_TOP, L.FAR_CURB[0], L.FAR_CURB[1])
    for (za, zb) in (L.GUTTER, L.FAR_GUTTER):
        cg.box(XA, XB, L.STREET_TOP - 0.4, L.STREET_TOP - 0.03, za, zb)
    cg.obj(ctx, 'ext curb and gutter', conc, SUB, bevel=0.03, segments=2)
    # asphalt with a gentle crown
    zc = (L.STREET[0] + L.STREET[1]) / 2
    mb = MB()
    mb.grid(XA, XB, L.STREET[0], L.STREET[1],
            lambda x, z: L.STREET_TOP + 0.15 * (1 - ((z - zc) / ((L.STREET[1] - L.STREET[0]) / 2)) ** 2),
            step=4.0)
    st = mb.obj(ctx, 'ext street asphalt', asphalt, SUB)
    for p in st.data.polygons:
        if p.normal.z < 0:
            p.flip()
    # park strips: dark gravel along our frontage, lawn elsewhere (gaps at driveway aprons)
    mb = MB()
    mb.box(L.FW, dx0, GRADE - 0.1, GRADE + 0.03, L.PARK[0], L.PARK[1])
    mb.box(dx1, L.FE, GRADE - 0.1, GRADE + 0.03, L.PARK[0], L.PARK[1])
    mb.obj(ctx, 'ext park strip gravel', 'gravel_dark', SUB)
    lawn = MB()
    near = (NEAR_LAWN_X[0], NEAR_LAWN_X[1])
    lawn.box(XA, near[0], GRADE - 0.1, GRADE + 0.0, L.PARK[0], L.PARK[1])
    lawn.box(near[1], XB, GRADE - 0.1, GRADE + 0.0, L.PARK[0], L.PARK[1])
    lawn.box(XA, XB, GRADE - 0.1, GRADE + 0.0, L.FAR_PARK[0], L.FAR_PARK[1])
    lawn.obj(ctx, 'ext park strip lawn', far_lawn_mat(), SUB)
    # real (instanced) grass where hero shots and the front windows see it up close: the neighbours'
    # park strips next to ours and the two side neighbours' front lawns
    soil = tex_mat('Z_exterior_lawn_soil', 'leafy_grass', 1.2, tint='#6f7a4a', value=0.55)
    for i, r in enumerate([(near[0], L.FW, L.PARK[0], L.PARK[1]), (L.FE, near[1], L.PARK[0], L.PARK[1])] +
                          NEIGHBOUR_LAWNS):
        out.setdefault('lawns', []).append(_surface(ctx, f'ext lawn neighbour {i}', r, GRADE, soil))
    return 1


NEAR_LAWN_X = (-60.0, 110.0)
_F, _S = L.FRONT_DZ, L.SIDEWALK[0] - 0.1
NEIGHBOUR_LAWNS = [(-55.0, -31.0, 44.6 + _F, _S), (-15.0, L.FW - 0.15, 50.3 + _F, _S),     # west neighbour front yard
                   (L.FE + 0.1, 55.0, 50.3 + _F, _S), (71.0, 100.0, 45.6 + _F, _S)]      # east neighbour front yard


# extra x-ranges to leave open in the near park strip (neighbour aprons sit on top of the lawn instead)
APRONS = []


# ------------------------------------------------------------------------------ settle
# What is modelled on the level site (L.FLAT, -0.60): the street, the fences and gates, the planting, the mailbox
# and the whole neighbourhood. settle() sets all of it down on the ground of sheet A3.0 (L.settle_dy): 6.8 in
# behind the house, 3.8 in from z 11.608 to the sidewalk, 4.4 in from the sidewalk on, the 3 in fall in between.
SETTLE_SITE = r'^ext (sidewalk|driveway apron|curb and gutter|street asphalt|park strip|lawn neighbour)'
SETTLE_LIGHTS = r'^ext mailbox'


def settle(ctx):
    """Runs last in the exterior zone. A mesh of its own is lowered vertex by vertex (a fence follows the fall
    beside the house), an instance or a shared mesh as a whole, by the ground under its origin."""
    import re

    import numpy as np

    from .exterior_util import coll
    todo = []
    for sub, pat in (('fence', None), ('plants', None), ('context', None), ('far', None),
                     ('site', SETTLE_SITE), ('lights', SETTLE_LIGHTS)):
        rx = re.compile(pat) if pat else None
        todo += [ob for ob in coll(ctx, sub).all_objects if rx is None or rx.search(ob.name)]
    row_z = L.SIDEWALK[0] + 1e-3
    out = {'meshes': 0, 'placed': 0}
    for ob in todo:
        if ob.parent is not None or ob.get('tg_settled'):
            continue
        own = ob.type == 'MESH' and ob.data.users == 1 and len(ob.data.vertices)
        if not own:
            ob.location.z += L.settle_dy(-ob.location.y / FT) * FT
            ob['tg_settled'] = 1
            out['placed'] += 1
            continue
        me = ob.data
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get('co', co)
        co = co.reshape(-1, 3)
        m = np.array(ob.matrix_basis)
        w = co @ m[:3, :3].T + m[:3, 3]
        z = -w[:, 1] / FT
        t = np.clip((z - L.GRADE_REAR_Z) / (L.GRADE_BREAK_Z - L.GRADE_REAR_Z), 0.0, 1.0)
        dy = L.GRADE_REAR + (L.GRADE_FRONT - L.GRADE_REAR) * t - L.FLAT
        if z.min() >= L.SIDEWALK[0] - 1e-3:                 # wholly in the right-of-way or south of it
            dy[:] = L.ROW_DROP
        else:
            dy = np.where(z > row_z, L.ROW_DROP, dy)
        w[:, 2] += dy * FT
        inv = np.linalg.inv(m)
        me.vertices.foreach_set('co', (w @ inv[:3, :3].T + inv[:3, 3]).ravel())
        me.update()
        ob['tg_settled'] = 1
        out['meshes'] += 1
    return out


def build(ctx):
    out = {}
    ground(ctx)
    out['wall feet'] = plinth(ctx)
    deck(ctx, out)
    soft_surfaces(ctx, out)
    out['side_pavers'] = side_pavers(ctx)
    out['entry'] = porch_and_walk(ctx)
    out['pebbles'] = out.get('pebbles', []) + driveway(ctx)
    street(ctx, out)
    return out
