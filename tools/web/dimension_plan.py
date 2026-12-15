#!/usr/bin/env python3
"""Regenerate the Dimensions plan drawing, assets/plans/dimension-plan.svg.

The page fetches that file and puts the <svg> into <div id="dimensionPlan"> (it is not inlined in index.html,
which this tool never touches). The drawing is built from the site data files (tools/web/sitedata.py):
  * tools/render/data/scene.json         walls (objects with group 'walls' that stand on the floor: shape 'box',
                          also turned by `rot`, and shape 'mesh', drawn by the outline of its vertices: the two
                          street corners of the bedroom wing and the two front ends of the bay's canted walls;
                          until the twentieth round the bay's four corner pieces), door leaves and sliding
                          panels (group 'door'), the
                          vehicle door (group 'garageDoor'), the foundation footprint (group 'base', named
                          '... oundation'); an object of group 'removed' is not drawn; tour stops (tour.nodes)
                          decide which side of a wall is "inside" for a window's tag;
  * tools/render/data/measurements.json  rooms (id, name, bounds_ft [x0,x1,z0,z1], width_ft, depth_ft, area_sqft,
                          basis, ceiling_ft, ridge_ft), windows and doors (axis 'x' = along x on the wall z=c,
                          'z' = along z on the wall x=c, start/end in feet; a door's hinge, swing, deg and staged
                          leaf; a window's sill, and for the bay its `cants`), the skylights (axis 'roof':
                          `frame` and `well`), a room's `shower` (twentieth round: the shared bathroom's walk-in
                          shower, the one fixture the plan draws, because the round put it where a tub stood:
                          the drawn rectangle, the fixed glass panel on its front line, the drain), and
                          `spaces`: what the plan shows without a room tag (kind
                          'closet': a fill and a small label; 'hall': a label; 'step', 'landing' and 'level': an
                          outline or a label with the floor's level against the house floor);
and from the model's own numbers, read without Blender, for what those two files do not hold:
  * tools/render/bl/roof.py, bl/revision_spec.py   the stucco on the street-facing walls (the bay's skin on its
                          three walls, which are the wing's whole street end since the twentieth round, and the
                          garage's street face: the house's outside faces there), the chimney outside the
                          east wall, the great room's rectangle.

Coordinates are plan feet: x runs west -> east, z rear (north, garden) -> street (south).

What it draws: the floor footprint, room fills, the shared bathroom's walk-in shower (its rectangle, the fixed
glass panel and the drain, as the sheet draws "(N) SHOWER"), walls cut at 4 ft (dark) and pieces below the cut such
as sills (light), the chimney, door leaves at the angle the model stages them with the arc of their swing (hinge
side and direction as sheet A2.1 draws them; the foyer / garage door D02 is folded back 170 degrees and the laundry door
D17 stands at 45), sliding panels, window symbols (the bay's two canted casements turned with their walls; a
window whose sill is above the cut, and the transom over the front door, as a dashed line outside the wall),
the four skylights as frame and well, the garage's step, the entry recess's slab and the two rear landings with
their floor levels, room labels with clear sizes in feet-inches, labels of the closets and halls of `spaces`,
and one hit rect per room, window, skylight and door:
    <rect ... class="review-hit" data-measure="M01" tabindex="0" role="button" aria-label="..."/>
(openings carry class="review-hit opening-hit"), which the page's measurementDetail() / click handlers use to
select an item.

Dimension strings. The drawing carries the dimension strings sheet A2.1 prints for rooms, walls and outside
faces, at the places the sheet has them (STRINGS: 32 of the sheet's 40; the other eight size kitchen and bathroom
fixtures, which this plan does not draw). Each is measured on the data: where the model holds the sheet's string
to 1/8 in the sheet's string is printed; where it does not, the model's size is printed to 1/16 in and marked *
(the six of ACCEPTED, the lead's rulings of 2026-12-10 and 2026-12-11; the legend names them). The tool stops
without writing when any other string misses its sheet value, or when one of the six is no longer the ruled
size. Overall outside sizes stand outside the chains.
Twentieth round (sheet A2.1 of sizes/lastEdition.pdf, 09 DEC 2026): the sheet prints 4'-10", 6'-2" and 4'-10"
along the wing's street end and 1'-6" for the bay's depth. The three add up to 15'-10" against the sheet's own
15'-9", so they cannot all be held: the model holds the front (6'-2", drawn 6.169 ft) and the 15'-9", and each
side is 4'-9 9/16", starred (ruling B2). The bay's 1'-6" runs from the line of the wing's gable, which stands
above the bay on the old street wall's line (stucco face z 52.570), to the stucco of the bay's front.
The entry recess's depth is the ruled 6'-1 3/8", from the entry wall's outer face (z 46.672) to the garage front
wall's own face (z 52.785), behind 0.065 ft of stucco. The recess's finished side runs to the stucco's face
(z 52.850: 6.178 ft, 6'-2 1/8"), the face that the bay's front, the bay's 1'-6" and the overall sizes are measured
to. The legend's last line says where the string ends and gives the depth to the stucco.

Usage (python3, standard library only), from anywhere:
    python3 tools/web/dimension_plan.py            # rewrite assets/plans/dimension-plan.svg
    python3 tools/web/dimension_plan.py --check    # exit 1 if the file is out of date (no writes)
    python3 tools/web/dimension_plan.py --stdout   # print the SVG only
    python3 tools/web/dimension_plan.py --svg-out other.svg
    python3 tools/web/dimension_plan.py --strings  # print the table of dimension strings; write nothing
    python3 tools/web/dimension_plan.py --lines lines.json   # also write what is drawn, in plan feet, for a
                                                   #   check against the built model

The file is the bare <svg>...</svg> preceded by an XML declaration line; a page that inserts the text
with innerHTML should drop that first line (or parse the file with DOMParser).

Click targets: one per item, a room's before the openings'; an opening's target is its symbol and tag with 3 px
round them, drawn back where it would take the click on the middle of a room's target (the foyer's middle lies
between its two skylights).

--lines writes what is drawn as JSON (plan feet): the dark and the light wall pieces, chimney, leaves, swings
(pivot, ends, radius, angle), window symbols, skylights, floors, the strings with their ends and probe places,
the overall sizes. The nineteenth round's check laid it over the model's own section (house_v19.blend cut at 4.0,
3.0 and 0.5 ft): the outline of the dark fill against the section at 4 ft both ways, the light pieces at 0.5 ft,
leaves, each swing's pivot against the hinge pins' axis, window ends against the jambs, skylights, floors, and
both ends of every string found again on the section. 86 rows, none failed; the largest distance 0.031 ft.

Idempotent: the output depends only on the data and the model's numbers, so re-running it after they change
replaces the old drawing and re-running it without changes rewrites nothing.
"""
import argparse
import json
import math
import os
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'render'))
import sitedata  # noqa: E402
from bl import revision_spec as RV  # noqa: E402  (plain Python outside Blender)
from bl import roof as F  # noqa: E402            (plain Python outside Blender)

# Drawing scale and palette (the page's dimension-sheet language).
S = 26.0                      # px per foot
CUT = 4.0                     # plan cut height, ft
INK, GREEN, MUTED, PAPER = '#263c35', '#39755b', '#68786f', '#fbfaf6'
WALL, WALL_LOW, MASONRY = '#4c5952', '#b9c2bb', '#7d8a82'
FOOT, ROOM, WET, CLOSET = '#f0ede5', '#f2eee3', '#e8ece6', '#ece8dc'
GLASS, LEAF, LEAF_LINE = '#6e9d9d', '#c9b78f', '#8f8062'
TAG_FILL, TAG_LINE = '#fffef8', '#97aca1'
STEP_FILL, STEP_LINE = '#eceae2', '#9aa39b'
# (the line may not be wider than the drawing: a longer one widens the whole canvas)
SOURCE_LINE = "Open primary suite · Based on sizes/lastEdition.pdf, sheet A2.1 (Dec 9 2026)"
SKY_GAP = 4.0                 # px between a room's label and a skylight's symbol or tag
CALLOUT_OVER = 0.75           # ft: a label this much wider or taller than its room becomes a callout beside the door
EIGHTH = 0.125 / 12.0         # ft: a size within this of the sheet's string holds it (Part 0 of the round, 0.3)

# The six strings of sheet A2.1 the model does not hold, with the size it has instead (the lead's ruling of
# 2026-12-10, DESIGN_V19.md 0.7, ruling 2; twentieth round, the lead's ruling B2 of 2026-12-11: the two parts of
# the wing's street end beside the bay's front, which the sheet prints 4'-10", are 4'-9 9/16", and the bay's
# outside front, a miss until then, holds the new sheet's 6'-2"). Any other miss, or another size here, stops the
# tool.
ACCEPTED = {'living room west wall': '14\'-10 5/8"', 'foyer width': '5\'-9 1/4"', 'entry recess width': '5\'-8 3/16"',
            'entry recess depth': '6\'-1 3/8"', 'bay west side': '4\'-9 9/16"', 'bay east side': '4\'-9 9/16"'}


# ---------------------------------------------------------------------------------------------
def ft(v):
    """Feet-inches to the nearest 1/8 inch; same output as the page's ft()."""
    n = round(v * 96)
    return '%d′%d%s″' % (n // 96, n % 96 // 8, ['', '⅛', '¼', '⅜', '½', '⅝', '¾', '⅞'][n % 8])


def ft16(v):
    """Feet-inches to the nearest 1/16 inch: an odd sixteenth is written out (5′8 3/16″)."""
    n = round(v * 192)
    if n % 2 == 0:
        return ft(n / 192.0)
    return '%d′%d %d/16″' % (n // 192, n % 192 // 16, n % 16)


def feet(text):
    """A string as the sheet prints it (15'-0", 5'-8 3/16") in feet."""
    m = re.fullmatch(r"(\d+)'-(\d+)(?: (\d+)/(\d+))?\"", text)
    return int(m.group(1)) + (int(m.group(2)) + (int(m.group(3)) / int(m.group(4)) if m.group(3) else 0.0)) / 12.0


def lower(v):
    """A floor level against the house floor in words: 11″ lower."""
    s = ft(abs(v))
    return '%s %s' % (s[2:] if s.startswith('0′') else s, 'lower' if v < 0 else 'higher')


def f(v):
    return ('%.2f' % v).rstrip('0').rstrip('.')


def attrs(**kw):
    out = []
    for k, v in kw.items():
        if v is None:
            continue
        k = k.rstrip('_').replace('_', '-')
        out.append('%s="%s"' % (k, escape(f(v) if isinstance(v, float) else str(v), {'"': '&quot;'})))
    return ' '.join(out)


def X(v):
    return v * S                 # feet -> px


class Svg:
    def __init__(self):
        self.parts = []
        self.box = [math.inf, math.inf, -math.inf, -math.inf]

    def grow(self, x0, y0, x1, y1):
        b = self.box
        b[0], b[1], b[2], b[3] = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)

    def add(self, s, bbox=None):
        self.parts.append(s)
        if bbox:
            self.grow(*bbox)

    def rect(self, x, y, w, h, track=True, **kw):
        self.add('<rect %s/>' % attrs(x=float(x), y=float(y), width=float(w), height=float(h), **kw),
                 (x, y, x + w, y + h) if track else None)

    def line(self, x1, y1, x2, y2, **kw):
        self.add('<line %s/>' % attrs(x1=float(x1), y1=float(y1), x2=float(x2), y2=float(y2), **kw),
                 (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))

    def poly(self, pts, closed=True, **kw):
        """A polygon or polyline through plan-feet points."""
        px = [(X(a), X(b)) for a, b in pts]
        self.add('<%s %s/>' % ('polygon' if closed else 'polyline',
                               attrs(points=' '.join('%s,%s' % (f(a), f(b)) for a, b in px), **kw)),
                 (min(a for a, _ in px), min(b for _, b in px), max(a for a, _ in px), max(b for _, b in px)))

    def text(self, x, y, s, size, fill=INK, weight=400, anchor='middle', rotate=None, track=True, halo=False, **kw):
        tr = 'rotate(%s %s %s)' % (f(rotate), f(x), f(y)) if rotate else None
        if halo:                    # a paper-coloured edge, so that the text reads over lines it crosses
            kw.update(stroke=PAPER, stroke_width=3, paint_order='stroke', stroke_linejoin='round')
        self.add('<text %s>%s</text>' % (attrs(x=float(x), y=float(y), font_size=size, fill=fill, font_weight=weight,
                                                text_anchor=anchor, transform=tr, **kw), escape(s)))
        if track:
            w = text_w(s, size, weight)
            x0 = x - w / 2 if anchor == 'middle' else x - w if anchor == 'end' else x
            if rotate:
                self.grow(x - size, y - w / 2, x + size, y + w / 2)
            else:
                self.grow(x0, y - size, x0 + w, y + size * .3)


def text_w(s, size, weight=400):
    return len(s) * size * (0.62 if int(weight) >= 600 else 0.55)


# --------------------------------------------------------------------------------------------- scene geometry
def box_corners(o):
    (cx, _, cz), (sx, _, sz), r = o['p'], o['s'], o.get('rot') or 0
    c, s = math.cos(r), math.sin(r)
    pts = []
    for dx, dz in ((-sx / 2, -sz / 2), (sx / 2, -sz / 2), (sx / 2, sz / 2), (-sx / 2, sz / 2)):
        # rotation about the vertical axis, as three.js applies rotation.y (x' = x c + z s, z' = -x s + z c)
        pts.append((cx + dx * c + dz * s, cz - dx * s + dz * c))
    return pts


def hull(pts):
    """Convex outline of plan points, in order."""
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 1e-9:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 1e-9:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def outline(o):
    """Plan outline of a scene object: a box's four corners, or the outline of a mesh's vertices (the scene's
    meshes that stand in plan are prisms with a convex base: the wing's two street corners, the front ends of the
    bay's canted walls, the bay's foundation)."""
    if o.get('shape') == 'mesh':
        v, (px, _, pz), (sx, _, sz) = o['geometry']['v'], o['p'], o['s']
        return hull([(round(px + v[i] * sx, 4), round(pz + v[i + 2] * sz, 4)) for i in range(0, len(v), 3)])
    return box_corners(o)


def floor_pieces(objs, groups):
    """Boxes (also turned ones) and prisms in `groups` that stand on the floor: (obj, cut) pairs, where
    cut is True when the piece reaches the 4 ft plan cut."""
    out = []
    for o in objs:
        if o.get('group') not in groups or o.get('shape') not in ('box', 'mesh'):
            continue
        bottom, top = o['p'][1] - o['s'][1] / 2, o['p'][1] + o['s'][1] / 2
        if bottom > 1.5:
            continue          # headers, transoms, gables: above the cut
        out.append((o, top >= CUT))
    return out


def along(a, b, p):
    """How far p lies along the line a -> b."""
    ln = math.hypot(b[0] - a[0], b[1] - a[1])
    return ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / ln


def skins(meas):
    """The stucco outside the wall boxes on the street-facing walls, which the scene's wall boxes do not hold
    (bl/roof.py builds the bay's; bl/garage.py the garage's): (pieces that reach the cut, pieces below it), each
    a plan polygon. With it the drawn outside faces are the house's: the bay's three faces, the garage's street
    face. Twentieth round: the bay is the wing's whole street end. Its canted walls start on the two side walls'
    outer faces (F.BAY_OUT[0] and [3] lie on them), so no street wall is left beside the bay and no stucco piece
    stands on the wing's old street line; the wing's gable, on that line, begins above the cut."""
    A, B, C, D = F.BAY_OUT              # the bay's stucco, outer corners (west to east)
    a, b, c, d = F.BAY_WALL             # the bay's wall boxes, outer corners
    if abs(A[0] - F.XW_OUT) > 1e-6 or abs(D[0] - F.X_REC_W) > 1e-6:
        raise SystemExit('bl/roof.py BAY_OUT does not start on the wing\'s two side faces: wall stands beside the '
                         'bay again and its stucco has to be drawn (skins())')
    cut, low = [], []
    w9 = next(w for w in meas['windows'] if w['id'] == 'W09')
    (cw0, cw1), (ce0, ce1) = w9['cants']            # each cant's opening, from the wing to the bay's front

    def face(o0, o1, i0, i1, s0, s1):
        """One wall's stucco: o0 -> o1 its outer line, i0 -> i1 the wall box's; the window opening runs from
        s0 to s1 along the outer line and is cut square to the wall (bl/roof.bay)."""
        ln = math.hypot(o1[0] - o0[0], o1[1] - o0[1])
        t = ((o1[0] - o0[0]) / ln, (o1[1] - o0[1]) / ln)
        k = (i0[0] - o0[0]) * t[0] + (i0[1] - o0[1]) * t[1]
        inward = (i0[0] - o0[0] - k * t[0], i0[1] - o0[1] - k * t[1])

        def po(s):
            return (o0[0] + s * t[0], o0[1] + s * t[1])

        def pi(s):
            return (o0[0] + s * t[0] + inward[0], o0[1] + s * t[1] + inward[1])
        low.append([i0, o0, o1, i1])
        cut.append([i0, o0, po(s0), pi(s0)])
        cut.append([pi(s1), po(s1), o1, i1])
    face(A, B, a, b, along(A, B, cw0), along(A, B, cw1))
    face(B, C, b, c, along(B, C, (w9['start'], B[1])), along(B, C, (w9['end'], B[1])))
    face(C, D, c, d, along(C, D, ce1), along(C, D, ce0))
    # the garage's street face, each side of the vehicle door
    d15 = next(x for x in meas['doors'] if x['id'] == 'D15')
    zg = F.Z_GAR_FACE - RV.V19_STUCCO
    for x0, x1 in ((F.X_REC_E, d15['start']), (d15['end'], F.XE_OUT)):
        cut.append([(x0, zg), (x1, zg), (x1, F.Z_GAR_FACE), (x0, F.Z_GAR_FACE)])
    return cut, low


def chimney():
    """The chimney outside the east wall, at the cut: a plan rectangle."""
    return [(F.CH_X[1], F.CH_Z[0]), (F.CH_X[2], F.CH_Z[0]), (F.CH_X[2], F.CH_Z[1]), (F.CH_X[1], F.CH_Z[1])]


# --------------------------------------------------------------------------------------------- doors
def leaf_of(d, leaves):
    """The scene's leaf of a hinged door: the door object whose plan box is the row's `staged` rectangle."""
    if not d.get('staged') or not d.get('hinge'):
        return None
    for o in leaves:
        pts = box_corners(o)
        box = (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts))
        if max(abs(u - v) for u, v in zip(box, d['staged'])) < 0.02:
            return pts
    return None


def swing(d, leaf):
    """The arc a hinged leaf's free corner draws from closed to where the model stages it: (pivot, closed tip,
    open tip, radius, signed angle in radians). The pivot is the leaf's corner at the hinge jamb on the side of
    the hinge pins (0.02 ft from their axis): of the two corners of the leaf's hinge end, the one that lies
    farther toward the hinge jamb. The closed leaf lies along the wall from the hinge jamb to the latch jamb."""
    jamb = d['end'] if d['hinge'] in ('east', 'south') else d['start']        # the hinge-side edge of the opening
    J = (jamb, d['c']) if d['axis'] == 'x' else (d['c'], jamb)
    sgn = -1.0 if d['hinge'] in ('east', 'south') else 1.0
    uc = (sgn, 0.0) if d['axis'] == 'x' else (0.0, sgn)                       # along the wall, hinge to latch
    edges = sorted(((leaf[i], leaf[(i + 1) % 4]) for i in range(4)), key=lambda e: math.hypot(e[1][0] - e[0][0], e[1][1] - e[0][1]))
    near, far = sorted(edges[:2], key=lambda e: math.hypot((e[0][0] + e[1][0]) / 2 - J[0], (e[0][1] + e[1][1]) / 2 - J[1]))
    P = min(near, key=lambda q: q[0] * uc[0] + q[1] * uc[1])                 # the corner farther toward the hinge jamb
    T = min(far, key=lambda q: math.hypot(q[0] - P[0], q[1] - P[1]))          # the free end's corner on the same long edge
    r = math.hypot(T[0] - P[0], T[1] - P[1])
    uo = ((T[0] - P[0]) / r, (T[1] - P[1]) / r)
    ang = math.atan2(uc[0] * uo[1] - uc[1] * uo[0], uc[0] * uo[0] + uc[1] * uo[1])
    return P, (P[0] + uc[0] * r, P[1] + uc[1] * r), T, r, ang


def arc_points(P, C, ang, step=math.radians(3.0)):
    n = max(2, int(math.ceil(abs(ang) / step)))
    v = (C[0] - P[0], C[1] - P[1])
    out = []
    for i in range(n + 1):
        a = ang * i / n
        out.append((P[0] + v[0] * math.cos(a) - v[1] * math.sin(a), P[1] + v[0] * math.sin(a) + v[1] * math.cos(a)))
    return out


# --------------------------------------------------------------------------------------------- dimension strings
def strings(meas):
    """The dimension strings of sheet A2.1 that this plan draws, each measured on the data.

    One dict per string: key, sheet (the string as A2.1 prints it), axis ('x': the size runs along x and the
    line is level; 'z': it runs along z), a, b (its two ends in plan feet), at (where the line stands on the
    other axis), side (-1 / 1: the text stands on the low or the high side of the line; default the low side),
    probe (per end, where on the other axis the built face is to be looked for in a check: a place with solid
    wall), value, held, label, star."""
    R = {r['id']: r['bounds_ft'] for r in meas['rooms']}
    SP = {s['key']: s['bounds_ft'] for s in meas.get('spaces', [])}
    gx, gz = RV.V19_ROOMS['great_room']['x'], RV.V19_ROOMS['great_room']['z']
    A, B, C, D = F.BAY_OUT
    zg_box = F.Z_GAR_FACE - RV.V19_STUCCO                   # the garage front wall's own face behind the stucco
    north = min([F.ZN_OUT] + [SP[k][2] for k in SP if k.startswith('landing')]) - 1.5
    west, east = F.XW_OUT - 2.7, F.CH_X[2] + 1.25
    south = B[1] + 2.25
    chain = R['M11'][0] + 0.8                               # the sheet's chain through the hall and the foyer
    out = []

    def add(key, sheet, axis, a, b, at, side=-1, probe=None):
        out.append({'key': key, 'sheet': sheet, 'axis': axis, 'a': a, 'b': b, 'at': at, 'side': side,
                    'probe': list(probe) if isinstance(probe, (tuple, list)) else [probe if probe is not None else at] * 2})
    # north of the house, above the landings
    add('primary bedroom width', '11\'-1"', 'x', R['M01'][0], R['M01'][1], north, probe=6.0)
    add('bedroom 2 width', '10\'-6"', 'x', R['M02'][0], R['M02'][1], north, probe=6.0)
    add('great room width', '16\'-8"', 'x', gx[0], gx[1], north, probe=8.5)
    lp, ll = SP['landing_primary'], SP['landing_living']
    add('landing depth, primary bedroom', '3\'-0"', 'z', lp[2], lp[3], lp[0] - 0.75)
    add('landing depth, living room', '3\'-0"', 'z', ll[2], ll[3], ll[0] - 0.75)
    # the west chain
    add('primary bedroom depth', '12\'-11 5/16"', 'z', R['M01'][2], R['M01'][3], west, probe=1.5)
    add('walk-in closet depth', '5\'-0"', 'z', R['M05'][2], R['M05'][3], west, probe=1.5)
    add('primary bathroom depth', '9\'-5"', 'z', R['M03'][2], R['M03'][3], west, probe=4.0)
    add('bedroom 4 depth', '7\'-6"', 'z', R['M07'][2], R['M07'][3], west, probe=5.0)
    add('bedroom 3 bathroom depth', '5\'-0"', 'z', R['M09'][2], R['M09'][3], west, probe=4.0)
    add('bedroom 3 depth', '10\'-0"', 'z', R['M08'][2], R['M08'][3], west, probe=1.5)
    # (twentieth round: 1'-6", from the line of the wing's gable above the bay to the stucco of the bay's front)
    add('bay depth outside', '1\'-6"', 'z', F.Z_WING_FACE, B[1], west, probe=(1.0, (B[0] + meas_w9(meas)['start']) / 2))
    # the east chain
    add('great room depth', '30\'-10"', 'z', gz[0], gz[1], east, probe=38.5)
    add('garage depth', '20\'-11"', 'z', SP['garage'][2], SP['garage'][3], east, probe=38.5)
    # south of the house
    # (twentieth round: the bay is the wing's whole street end; the sheet's three strings run from the wing's
    # west face to the corners of the bay's front and on to the recess's west face)
    add('bay west side', '4\'-10"', 'x', F.XW_OUT, B[0], south, probe=(50.0, B[1] - 0.005))
    add('bay outside front', '6\'-2"', 'x', B[0], C[0], south, probe=(B[1] - 0.005, B[1] - 0.005))
    add('bay east side', '4\'-10"', 'x', C[0], F.X_REC_W, south, probe=(C[1] - 0.005, 50.0))
    add('wing outside width', '15\'-9"', 'x', F.XW_OUT, F.X_REC_W, south + 1.4, probe=50.0)
    add('entry recess width', '5\'-9"', 'x', F.X_REC_W, F.X_REC_E, south, probe=50.0)
    # inside
    add('living room west wall', '15\'-0"', 'z', R['M02'][2], SP['hall'][2], gx[0] + 2.05, probe=(22.9, 22.3))
    add('hall leg width', '3\'-3"', 'x', SP['hall_leg'][0], SP['hall_leg'][1], SP['hall_leg'][2] + 1.45, probe=14.0)
    add('vestibule width', '5\'-9"', 'x', R['M14'][0], R['M14'][1], R['M14'][2] + 1.05, probe=(14.5, 15.94))
    add('hall width', '5\'-8"', 'z', SP['hall'][2], SP['hall'][3], chain, probe=(16.5, 12.0))
    add('shared bathroom depth', '7\'-2"', 'z', R['M04'][2], R['M04'][3], chain, probe=11.0)
    add('foyer depth', '17\'-6"', 'z', R['M11'][2], R['M11'][3], chain, probe=(5.0, 15.8))
    add('walk-in closet width', '4\'-11 1/2"', 'x', R['M05'][0], R['M05'][1], R['M05'][3] - 0.42, probe=16.0)
    add('primary bathroom width', '9\'-6"', 'x', R['M03'][0], R['M03'][1], R['M03'][3] - 0.95, probe=24.5)
    add('laundry closet depth', '3\'-0"', 'z', R['M13'][2], R['M13'][3], R['M13'][0] - 0.95, probe=13.5)
    add('laundry closet width', '3\'-0"', 'x', R['M13'][0], R['M13'][1], R['M13'][3] + 1.15, probe=31.55)
    add('closets width', '6\'-3"', 'x', R['M12'][0], R['M12'][1], R['M12'][2] - 1.2, probe=37.8)
    add('foyer width', '5\'-9"', 'x', R['M11'][0], R['M11'][1], R['M11'][2] + 3.72, probe=40.0)
    add('entry recess depth', '6\'-0"', 'z', F.Z_ENTRY_OUT, zg_box, F.X_REC_E - 0.8, probe=(15.8, 22.0))
    for s in out:
        s['value'] = s['b'] - s['a']
        want = feet(s['sheet'])
        s['held'] = abs(s['value'] - want) <= EIGHTH + 5e-4
        s['star'] = not s['held']
        s['label'] = ft(want) if s['held'] else ft16(s['value']) + '*'
    # The recess depth is the one string that ends on a wall behind its stucco: the lead's ruling names its size
    # between the entry wall and the garage front wall's own face (6'-1 3/8"). The recess's finished side runs on
    # to the stucco's face, which the bay's front, the bay's 1'-6" and the overall sizes of this drawing are
    # measured to; the legend says so and gives that depth (`finished`).
    out[-1]['finished'] = F.Z_GAR_FACE - F.Z_ENTRY_OUT
    return out


def meas_w9(meas):
    return next(w for w in meas['windows'] if w['id'] == 'W09')


def problems(strs):
    """What is wrong with the strings: a miss the lead has not accepted, or an accepted one that changed."""
    out = []
    for s in strs:
        if s['key'] in ACCEPTED:
            ruled = feet(ACCEPTED[s['key']])
            if s['held']:
                out.append('%s: the model now holds the sheet\'s %s; take it out of ACCEPTED' % (s['key'], s['sheet']))
            elif abs(s['value'] - ruled) > 0.5 / 16.0 / 12.0 + 5e-4:
                out.append('%s: the model has %.3f ft, the ruling says %s (%.3f ft)' % (s['key'], s['value'], ACCEPTED[s['key']], ruled))
        elif not s['held']:
            out.append('%s: the model has %.3f ft (%s), the sheet prints %s' % (s['key'], s['value'], ft16(s['value']), s['sheet']))
    for k in ACCEPTED:
        if not any(s['key'] == k for s in strs):
            out.append('ACCEPTED names a string the plan does not draw: %s' % k)
    return out


def strings_table(strs):
    rows = ['%-36s %-10s %-12s %9s %9s  %s' % ('string', 'sheet', 'printed', 'model ft', 'off in', 'ends (plan ft)')]
    for s in strs:
        rows.append('%-36s %-10s %-12s %9.3f %+9.3f  %s %.3f .. %.3f' % (
            s['key'], s['sheet'], s['label'], s['value'], (s['value'] - feet(s['sheet'])) * 12, s['axis'], s['a'], s['b']))
        if 'finished' in s:
            rows.append('%-36s %-10s %-12s %9.3f %+9.3f  %s %.3f .. %.3f  (to the stucco\'s face; named in the legend)' % (
                '', '', ft(s['finished']), s['finished'], (s['finished'] - feet(s['sheet'])) * 12, s['axis'], s['a'],
                s['a'] + s['finished']))
    return '\n'.join(rows)


# ---------------------------------------------------------------------------------------------
def build(scene, meas, lines=None):
    """The drawing as SVG text. `lines`, a dict, is filled with what is drawn in plan feet."""
    objs = scene['objects']
    svg = Svg()
    L = lines if lines is not None else {}
    walls = floor_pieces(objs, ('walls',))
    cut_walls = [o for o, c in walls if c]
    skin_cut, skin_low = skins(meas)
    nodes = {n['id']: n for n in (scene.get('tour') or {}).get('nodes', [])}
    rooms, windows, doors = meas['rooms'], meas['windows'], meas['doors']
    spaces = {s.get('key'): s for s in meas.get('spaces', [])}
    strs = strings(meas)
    # outside faces: the walls that reach the cut, with the stucco on the street faces
    faces = [p for o in cut_walls for p in outline(o)] + [p for poly in skin_cut for p in poly]
    ox0, ox1 = min(p[0] for p in faces), max(p[0] for p in faces)
    oz0 = min(p[1] for p in faces)
    oz_wing, oz_gar = F.Z_WING_FACE, F.Z_GAR_FACE                      # the stucco of the two street faces (skins())
    oz1 = max(p[1] for p in faces)                                     # the bay's street face

    # Footprint and room fills.
    for o in objs:
        if o.get('group') == 'base' and o.get('shape') in ('box', 'mesh') and 'oundation' in o.get('name', ''):
            svg.poly(outline(o), fill=FOOT)
    for r in rooms:
        x0, x1, z0, z1 = r['bounds_ft']
        low = r['name'].lower()
        fill = WET if 'bath' in low else CLOSET if 'closet' in low else ROOM
        svg.rect(X(x0), X(z0), X(x1 - x0), X(z1 - z0), fill=fill)
    L['floors'] = {}
    for key, sp in spaces.items():
        x0, x1, z0, z1 = sp['bounds_ft']
        if sp.get('kind') == 'closet':
            svg.rect(X(x0), X(z0), X(x1 - x0), X(z1 - z0), fill=CLOSET)
        elif sp.get('kind') in ('step', 'landing') or (sp.get('kind') == 'level' and key != 'garage'):
            # a floor at another level with an edge of its own: the step, a landing, the entry recess's slab
            svg.rect(X(x0), X(z0), X(x1 - x0), X(z1 - z0), fill=STEP_FILL, stroke=STEP_LINE, stroke_width=0.8)
            L['floors'][key] = [x0, x1, z0, z1]

    # The shared bathroom's walk-in shower (twentieth round; the row's `shower`), as sheet A2.1 draws its
    # "(N) SHOWER": the rectangle from wall to wall, the floor's falls to the drain as a dashed cross, the drain,
    # and the fixed glass panel on the front line, in the windows' glass colour. East of the panel the front
    # line is the open way in (the level floor's edge).
    L['showers'] = {}
    for r in rooms:
        sh = r.get('shower')
        if not sh:
            continue
        x0, x1, z0, z1 = sh['bounds_ft']
        (g0, g1), (dx, dz), side = sh['glass'], sh['drain'], sh.get('drain_side', 0.4)
        svg.rect(X(x0), X(z0), X(x1 - x0), X(z1 - z0), fill='none', stroke=STEP_LINE, stroke_width=0.8)
        svg.line(X(x0), X(z0), X(x1), X(z1), stroke=STEP_LINE, stroke_width=0.5, stroke_dasharray='2 3')
        svg.line(X(x0), X(z1), X(x1), X(z0), stroke=STEP_LINE, stroke_width=0.5, stroke_dasharray='2 3')
        svg.rect(X(dx - side / 2), X(dz - side / 2), X(side), X(side), fill=PAPER, stroke=STEP_LINE, stroke_width=0.8)
        svg.line(X(g0), X(z0), X(g1), X(z0), stroke=GLASS, stroke_width=2.4)
        L['showers'][r['id']] = {'rect': [x0, x1, z0, z1], 'glass': [[g0, z0], [g1, z0]], 'opening': sh.get('opening'),
                                 'drain': [dx, dz], 'drain_side': side}

    # The open suite shares one floor. Draw only the fixture footprints so
    # the absence of a partition is visible at the same scale as the doors.
    for r in rooms:
        fixtures = r.get('fixtures')
        if not fixtures:
            continue
        ink = dict(fill=PAPER, stroke='#8b9d96', stroke_width=1.1)
        def footprint(box, radius=0):
            l, h, t, b = box
            svg.rect(X(l), X(t), X(h-l), X(b-t), rx=X(radius), **ink)
        l, h, t, b = fixtures['tub']
        footprint((l,h,t,b),1.18)
        footprint((l+.21,h-.21,t+.21,b-.21),1.0)
        l, h, t, b = fixtures['vanity']
        footprint((l,h,t,b),.04)
        for center in (t+13/12,t+51/12):
            footprint((l+.16,l+1.05,center-.76,center+.76),.17)
        l, h, t, b = fixtures['toilet']
        footprint((l,h-.40,t,b),.60)
        footprint((l+.19,h-.68,t+.15,b-.15),.43)
        footprint((h-.49,h,t,b),.1)

    # Pieces below the cut (sills, the bay's stucco under its windows), the chimney, swings and leaves, then
    # the cut walls.
    L['walls_low'] = [outline(o) for o, c in walls if not c] + skin_low
    for poly in L['walls_low']:
        svg.poly(poly, fill=WALL_LOW, stroke=WALL_LOW, stroke_width=0.6)
    L['chimney'] = chimney()
    svg.poly(L['chimney'], fill=MASONRY, stroke=WALL, stroke_width=0.8)
    svg.text(X((F.CH_X[1] + F.CH_X[2]) / 2) + 3, X((F.CH_Z[0] + F.CH_Z[1]) / 2), 'CHIMNEY', 9, fill=PAPER, weight=600, rotate=-90,
             letter_spacing='.6')
    leaves = [o for o, _ in floor_pieces(objs, ('door',))]
    L['arcs'] = {}
    for d in doors:
        leaf = leaf_of(d, leaves)
        if not leaf:
            continue
        P, C, T, r, ang = swing(d, leaf)
        svg.poly(arc_points(P, C, ang), closed=False, fill='none', stroke=LEAF_LINE, stroke_width=0.9)
        L['arcs'][d['id']] = {'pivot': list(P), 'closed': list(C), 'open': list(T), 'radius': r, 'deg': math.degrees(ang)}
    L['leaves'] = [box_corners(o) for o in leaves]
    L['vehicle_door'] = [box_corners(o) for o, _ in floor_pieces(objs, ('garageDoor',))]
    for poly in L['leaves'] + L['vehicle_door']:
        svg.poly(poly, fill=LEAF, stroke=LEAF_LINE, stroke_width=0.7)
    L['walls_cut'] = [outline(o) for o in cut_walls] + skin_cut
    for poly in L['walls_cut']:
        svg.poly(poly, fill=WALL, stroke=WALL, stroke_width=0.5)

    def tag_size(label, size=10):
        return text_w(label, size, 600) + 10, size + 8

    def callout(r, lw, lh):
        """Centre of a label that does not fit its room: beside the room's door, on the side the door opens to,
        just clear of the door's tag (which sits on the opening). None when the room has no door of the schedule."""
        x0, x1, z0, z1 = r['bounds_ft']
        for d in doors:
            a, b, c = d['start'], d['end'], d['c']
            tw, th = tag_size(d['id'], 10)
            if d['axis'] == 'z' and min(b, z1) - max(a, z0) > .3 and min(abs(c - x0), abs(c - x1)) < .6:
                side = 1 if c > (x0 + x1) / 2 else -1
                return X(c) + side * (tw / 2 + 4 + lw / 2), X((a + b) / 2)
            if d['axis'] == 'x' and min(b, x1) - max(a, x0) > .3 and min(abs(c - z0), abs(c - z1)) < .6:
                side = 1 if c > (z0 + z1) / 2 else -1
                return X((a + b) / 2), X(c) + side * (th / 2 + 4 + lh / 2)
        return None

    # What a room's label keeps clear of, in px: points on the swings' arcs, on the leaves and on the dimension
    # lines that stand inside the house; boxes round the dimensions' texts, the skylights with their tags, and the
    # door tags where they sit on their openings.
    def dim_text(s):
        """The px box a string's text takes (the text stands beside the middle of its line)."""
        size = 12 if X(s['b'] - s['a']) < 70 else 13
        w = text_w(s['label'], size, 600)
        mid = X((s['a'] + s['b']) / 2)
        t = X(s['at']) + (-5 if s['side'] < 0 else 5 + size * .72)
        if s['axis'] == 'x':
            return (mid - w / 2, t - size, mid + w / 2, t + size * .3)
        return (t - size, mid - w / 2, t + size * .3, mid + w / 2)

    def along_px(pts, closed, step=4.0):
        out = []
        n = len(pts) if closed else len(pts) - 1
        for i in range(n):
            (ax, ay), (bx, by) = pts[i], pts[(i + 1) % len(pts)]
            k = max(1, int(math.hypot(bx - ax, by - ay) / step))
            out += [(ax + (bx - ax) * j / k, ay + (by - ay) * j / k) for j in range(k + 1)]
        return out
    keep_pts, keep_boxes = [], []
    for q in L['arcs'].values():
        keep_pts += along_px([(X(u), X(v)) for u, v in arc_points(q['pivot'], q['closed'], math.radians(q['deg']))], False)
    for poly in L['leaves']:
        keep_pts += along_px([(X(u), X(v)) for u, v in poly], True)
    for s_ in strs:
        a_, b_, at_ = X(s_['a']), X(s_['b']), X(s_['at'])
        keep_pts += along_px([(a_, at_), (b_, at_)] if s_['axis'] == 'x' else [(at_, a_), (at_, b_)], False)
        keep_boxes.append(dim_text(s_))
    for w in windows:
        if w['axis'] == 'roof':
            fx0, fx1, fz0, fz1 = w.get('frame') or (w['start'], w['end'], w['p'][2] - w['height'] / 2, w['p'][2] + w['height'] / 2)
            tw, th = tag_size(w['id'], 10)
            sx, sz = X((fx0 + fx1) / 2), X((fz0 + fz1) / 2)
            keep_boxes.append((min(X(fx0), sx - tw / 2) - SKY_GAP, min(X(fz0), sz - th / 2) - SKY_GAP,
                               max(X(fx1), sx + tw / 2) + SKY_GAP, max(X(fz1), sz + th / 2) + SKY_GAP))
    for d in doors:
        tw, th = tag_size(d['id'], 10)
        cx, cy = (X((d['start'] + d['end']) / 2), X(d['c'])) if d['axis'] == 'x' else (X(d['c']), X((d['start'] + d['end']) / 2))
        keep_boxes.append((cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2))
    for q in L['showers'].values():             # ... and a shower's rectangle, with its front line
        x0, x1, z0, z1 = q['rect']
        keep_boxes.append((X(x0), X(z0), X(x1), X(z1)))
        keep_pts += along_px([(X(x0), X(z0)), (X(x1), X(z0))], False)

    # Room labels are laid out first (and drawn after the openings), so that a door tag can keep off them.
    def room_label(r):
        """Centre, size, scale and lines of a room's label: name, clear size, area, and a ceiling that is not the
        house's flat 8 ft (the foyer's height, Bedroom 3's vault). It stands in the middle of the room at full
        size when nothing is in its way; else where it covers least of the swings, leaves, dimension lines, tags
        and skylights in the room, moved, made smaller or without its last lines (each at a cost). A room that
        cannot hold it even at the smallest size gets it as a callout beside its door."""
        x0, x1, z0, z1 = r['bounds_ft']
        if r.get('fixtures'):
            x0, x1 = r['fixtures']['tub'][1], r['fixtures']['vanity'][0]
        if r['id'] == 'M14':
            x1 = next(a['bounds_ft'][1] for a in rooms if a['id'] == 'M03')  # label inside the narrower part beside the hall cabinet
        lines_ = [(r['name'].upper(), 15, 700, INK), ('%s × %s' % (ft(r['width_ft']), ft(r['depth_ft'])), 14, 400, INK),
                  ('%.1f sq ft · %s' % (r['area_sqft'], r.get('basis', '')), 12, 400, MUTED)]
        if r.get('ridge_ft'):
            lines_.append(('vaulted ceiling', 12, 400, MUTED))
        elif r.get('ceiling_ft') and abs(r['ceiling_ft'] - RV.V19_CEILING) > 0.01:
            lines_.append(('ceiling %s' % ft(r['ceiling_ft']), 12, 400, MUTED))
        rx0, rx1, ry0, ry1 = X(x0), X(x1), X(z0), X(z1)
        pts = [q for q in keep_pts if rx0 < q[0] < rx1 and ry0 < q[1] < ry1]
        boxes = [q for q in keep_boxes if q[2] > rx0 and q[0] < rx1 and q[3] > ry0 and q[1] < ry1]
        rw, rh = rx1 - rx0 - 10, ry1 - ry0 - 8
        mx, my = (rx0 + rx1) / 2, (ry0 + ry1) / 2

        def cost(cx, cy, w, h, k, dropped):
            bx0, bx1, by0, by1 = cx - w / 2 - 2, cx + w / 2 + 2, cy - h / 2 - 2, cy + h / 2 + 2
            hit = sum(1 for q in pts if bx0 < q[0] < bx1 and by0 < q[1] < by1)
            hit += 4 * sum(1 for q in boxes if q[2] > bx0 and q[0] < bx1 and q[3] > by0 and q[1] < by1)
            return hit * 60 + (1 - k) * 400 + dropped * 90 + (abs(cx - mx) + abs(cy - my)) * .5
        best = None
        for keep in dict.fromkeys((len(lines_), 3, 2)):
            ls = lines_[:keep]
            w = max(text_w(s_, sz, wt) for s_, sz, wt, _ in ls) + 14
            h = sum(sz * 1.3 for _, sz, _, _ in ls) + 8
            kmax = min(1.0, rw / w, rh / h)
            if kmax < .55:                      # too small for the label: it stays in the middle, or is a callout
                cands = [(max(kmax, .55), mx, my)] if keep == 2 else []
            else:
                cands = []
                for k in dict.fromkeys((kmax, max(.55, kmax * .88), max(.55, kmax * .76))):
                    hx, hy = (rw - w * k) / 2, (rh - h * k) / 2            # how far the centre may move
                    nx_, ny_ = int(hx // 6), int(hy // 6)
                    cands += [(k, mx + i * 6, my + j * 6) for i in range(-nx_, nx_ + 1) for j in range(-ny_, ny_ + 1)]
            for k, cx, cy in cands:
                if keep > 2 and k < .72:        # a label this small shows its name and size only
                    continue
                c = cost(cx, cy, w * k, h * k, k, len(lines_) - keep)
                if best is None or c < best[0] - 1e-9:
                    best = (c, cx, cy, w * k, h * k, k, ls)
            if best and best[0] < 1e-9:
                break
        _, cx, cy, w, h, k, ls = best
        if w > X(x1 - x0 + CALLOUT_OVER) or h > X(z1 - z0 + CALLOUT_OVER):
            at = callout(r, w, h)
            if at:
                cx, cy = at
        return cx, cy, w, h, k, ls

    room_labels = [room_label(r) for r in rooms]
    # ... and a door tag keeps off the dimensions' texts too.
    reserved = [(lx - lw / 2, ly - lh / 2, lx + lw / 2, ly + lh / 2) for lx, ly, lw, lh, _, _ in room_labels]
    reserved += [dim_text(s) for s in strs]

    # Openings: symbol on the wall, a tag, and a hit rect around both.
    hits = []
    L['windows'], L['skylights'] = {}, {}

    def node_xz(o):
        n = nodes.get(o.get('node'))
        if n:
            return n['p'][0], n['p'][2]
        return (ox0 + ox1) / 2, (oz0 + oz1) / 2

    def tag(cx, cy, label, size=10):
        w, h = tag_size(label, size)
        svg.rect(cx - w / 2, cy - h / 2, w, h, fill=TAG_FILL, stroke=TAG_LINE, stroke_width=0.8, rx=4)
        svg.text(cx, cy + size * .36, label, size, fill=GREEN, weight=600)
        return cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2

    def overlaps_door(w):
        return any(d['axis'] == w['axis'] and abs(d['c'] - w['c']) < .3 and
                   min(d.get('wall_end', d['end']), w['end']) - max(d.get('wall_start', d['start']), w['start']) > .3
                   and w['sill'] >= d['head'] - 0.5 for d in doors)

    def window_symbol(pts):
        """A window in its wall: the opening across the wall's thickness, and the wall's middle line."""
        svg.poly(pts, fill=PAPER, stroke=GLASS, stroke_width=1)
        (a0, a1, b1, b0) = pts
        svg.line(X((a0[0] + b0[0]) / 2), X((a0[1] + b0[1]) / 2), X((a1[0] + b1[0]) / 2), X((a1[1] + b1[1]) / 2),
                 stroke=GLASS, stroke_width=1.4)

    for w in windows:
        if w['axis'] == 'roof':
            # frame of the roof unit (what sheet A2.1 draws in dashes) and the clear well in the ceiling inside it
            fx0, fx1, fz0, fz1 = w.get('frame') or (w['start'], w['end'], w['p'][2] - w['height'] / 2, w['p'][2] + w['height'] / 2)
            wx0, wx1, wz0, wz1 = w.get('well') or (fx0, fx1, fz0, fz1)
            svg.rect(X(fx0), X(fz0), X(fx1 - fx0), X(fz1 - fz0), fill='#d1e1dc66', stroke=GLASS, stroke_width=1.1,
                     stroke_dasharray='6 4')
            svg.rect(X(wx0), X(wz0), X(wx1 - wx0), X(wz1 - wz0), fill='#d1e1dc88', stroke=GLASS, stroke_width=.8)
            svg.line(X(wx0), X(wz0), X(wx1), X(wz1), stroke=GLASS, stroke_width=.6)
            svg.line(X(wx0), X(wz1), X(wx1), X(wz0), stroke=GLASS, stroke_width=.6)
            t = tag(X((fx0 + fx1) / 2), X((fz0 + fz1) / 2), w['id'], 10)
            hits.append((w, (X(fx0), X(fz0), X(fx1), X(fz1)), t))
            L['skylights'][w['id']] = {'frame': [fx0, fx1, fz0, fz1], 'well': [wx0, wx1, wz0, wz1]}
            continue
        over_door = overlaps_door(w)
        above = over_door or w['sill'] >= CUT          # the wall is solid at the cut: the window is above it
        word = ' above' if over_door else ' high' if above else ''
        L['windows'][w['id']] = []
        a, b, c, th = w['start'], w['end'], w['c'], RV.V19_WALL_OUTER      # every window stands in an outer wall
        nx, nz = node_xz(w)
        if w['axis'] == 'x':
            out = 1 if nz < c else -1            # tag on the side away from the room
            r = (X(a), X(c - th / 2), X(b), X(c + th / 2))
            if above:
                svg.line(X(a), X(c + out * .55), X(b), X(c + out * .55), stroke=GLASS, stroke_width=1.6, stroke_dasharray='5 4')
            else:
                window_symbol([(a, c - th / 2), (b, c - th / 2), (b, c + th / 2), (a, c + th / 2)])
                L['windows'][w['id']].append([(a, c - th / 2), (b, c - th / 2), (b, c + th / 2), (a, c + th / 2)])
            t = tag(X((a + b) / 2), X(c) + out * (46 if over_door else 24), w['id'] + word, 11)
        else:
            out = 1 if nx < c else -1
            r = (X(c - th / 2), X(a), X(c + th / 2), X(b))
            if above:
                svg.line(X(c + out * .55), X(a), X(c + out * .55), X(b), stroke=GLASS, stroke_width=1.6, stroke_dasharray='5 4')
            else:
                window_symbol([(c - th / 2, a), (c - th / 2, b), (c + th / 2, b), (c + th / 2, a)])
                L['windows'][w['id']].append([(c - th / 2, a), (c - th / 2, b), (c + th / 2, b), (c + th / 2, a)])
            t = tag(X(c) + out * (30 + text_w(word, 11, 600) / 2), X((a + b) / 2), w['id'] + word, 11)
        # the bay's two canted casements: each opening from its plan points on the wall's inside face
        mid = ((a + b) / 2, c)
        for p0, p1 in w.get('cants', []):
            ln = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
            n = ((p1[1] - p0[1]) / ln, -(p1[0] - p0[0]) / ln)
            if n[0] * (mid[0] - p0[0]) + n[1] * (mid[1] - p0[1]) > 0:        # the normal that points out of the bay
                n = (-n[0], -n[1])
            q = [tuple(p0), tuple(p1), (p1[0] + n[0] * th, p1[1] + n[1] * th), (p0[0] + n[0] * th, p0[1] + n[1] * th)]
            window_symbol(q)
            L['windows'][w['id']].append(q)
            r = (min(r[0], min(X(p[0]) for p in q)), min(r[1], min(X(p[1]) for p in q)),
                 max(r[2], max(X(p[0]) for p in q)), max(r[3], max(X(p[1]) for p in q)))
        hits.append((w, r, t))

    for d in doors:
        a, b, c = d['start'], d['end'], d['c']
        if d['axis'] == 'x':
            r = (X(a), X(c - .3), X(b), X(c + .3))
            svg.line(X(a), X(c), X(b), X(c), stroke=LEAF_LINE, stroke_width=1, stroke_dasharray='3 3')
        else:
            r = (X(c - .3), X(a), X(c + .3), X(b))
            svg.line(X(c), X(a), X(c), X(b), stroke=LEAF_LINE, stroke_width=1, stroke_dasharray='3 3')
        # The tag sits on the opening. Where that would cover a room's label or a dimension's text (a closet as
        # small as its own label, with the door in the wall beside it), it moves across the wall to the side away
        # from it.
        cx, cy = ox, oy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        w, h = tag_size(d['id'], 10)

        def covered(x, y):
            return [((q[0] + q[2]) / 2, (q[1] + q[3]) / 2, q[2] - q[0], q[3] - q[1]) for q in reserved
                    if abs(x - (q[0] + q[2]) / 2) < (w + q[2] - q[0]) / 2 and abs(y - (q[1] + q[3]) / 2) < (h + q[3] - q[1]) / 2]
        for lx, ly, lw, lh in covered(cx, cy):
            if d['axis'] == 'x':
                cy = ly + (1 if cy >= ly else -1) * ((h + lh) / 2 + 3)
            else:
                cx = lx + (1 if cx >= lx else -1) * ((w + lw) / 2 + 3)
        if covered(cx, cy):
            # A label on each side of the wall, both in line with the door: there is no free side, so the tag
            # stays on the wall line and slides along it, to the nearer end of the labels in its way.
            hit = covered(ox, oy)
            if d['axis'] == 'x':
                ends = (min(lx - (w + lw) / 2 for lx, _, lw, _ in hit) - 3, max(lx + (w + lw) / 2 for lx, _, lw, _ in hit) + 3)
                spots = [(x, oy) for x in sorted(ends, key=lambda x: abs(x - ox))]
            else:
                ends = (min(ly - (h + lh) / 2 for _, ly, _, lh in hit) - 3, max(ly + (h + lh) / 2 for _, ly, _, lh in hit) + 3)
                spots = [(ox, y) for y in sorted(ends, key=lambda y: abs(y - oy))]
            cx, cy = next((p for p in spots if not covered(*p)), (cx, cy))
        if d['id'] == 'D09':
            cy = X(d['end'] - .54)  # stay below the vestibule and hall dimension line
        t = tag(cx, cy, d['id'], 10)
        hits.append((d, r, t))

    # Labels of the open rooms the schedule does not measure, on the great room's rectangle, where the sheet
    # prints their names (clear of the skylight over the dining area).
    gx, gz = RV.V19_ROOMS['great_room']['x'], RV.V19_ROOMS['great_room']['z']
    for title, sub, fx, fz in GREAT_LABELS:
        x, y = X(gx[0] + fx * (gx[1] - gx[0])), X(gz[0] + fz * (gz[1] - gz[0]))
        w = max(text_w(title, 17, 700), text_w(sub, 13)) + 24
        svg.rect(x - w / 2, y - 24, w, 48, fill=PAPER, fill_opacity='.85', rx=4)
        svg.text(x, y - 3, title, 17, weight=700)
        svg.text(x, y + 16, sub, 13, fill=MUTED)

    def small_label(cx, cy, rows, size=11, width=None):
        """A small label of one or more rows, the first one bold; scaled down to `width` px."""
        w = max(text_w(s, size, 600) for s in rows) + 10
        k = max(.6, min(1.0, (width - 6) / w)) if width else 1.0
        h = len(rows) * size * 1.3 * k + 4
        svg.rect(cx - w * k / 2, cy - h / 2, w * k, h, fill='#fffdf7', fill_opacity='.88', rx=3)
        for i, s in enumerate(rows):
            svg.text(cx, cy - h / 2 + 2 + (i + 1) * size * 1.3 * k - size * .3 * k, s, round((size if i == 0 else size - 1) * k, 1),
                     fill=INK if i == 0 else MUTED, weight=600 if i == 0 else 400)

    # What the plan shows without a room tag (`spaces`): closets nobody enters, the hall, and the floors at
    # another level: the garage, its step, the entry recess, the rear landings.
    sized = {'hall': 'hall width', 'hall_leg': 'hall leg width'}       # spaces whose size a dimension string gives
    for key, sp in spaces.items():
        x0, x1, z0, z1 = sp['bounds_ft']
        cx, cy = X((x0 + x1) / 2), X((z0 + z1) / 2)
        kind = sp.get('kind')
        if kind == 'closet':
            rows = [sp.get('label') or sp['name'].upper()]
            size = '%s × %s' % (ft(sp['width_ft']), ft(sp['depth_ft']))
            if text_w(size, 10) + 10 <= X(x1 - x0) - 6:
                rows.append(size)
            small_label(cx, cy, rows, 11, X(x1 - x0))
        elif kind == 'hall':
            name = re.sub(r'\s*\d+′.*$', '', sp.get('label') or '') if key in sized else (sp.get('label') or sp['name'].upper())
            if name:
                small_label(cx + SPACE_SHIFT.get(key, (0, 0))[0] * S, cy + SPACE_SHIFT.get(key, (0, 0))[1] * S, [name], 12)
        elif key == 'garage':
            rows = [(sp['name'].upper(), 17, 700, INK), ('%s × %s' % (ft(sp['width_ft']), ft(sp['depth_ft'])), 13, 400, MUTED)]
            if sp.get('floor'):
                rows.append(('floor %s' % lower(sp['floor']), 13, 400, MUTED))
            w = max(text_w(s, sz, wt) for s, sz, wt, _ in rows) + 24
            h = sum(sz * 1.35 for _, sz, _, _ in rows) + 10
            svg.rect(cx - w / 2, cy - h / 2, w, h, fill=PAPER, fill_opacity='.85', rx=4)
            y = cy - h / 2 + 5
            for s, sz, wt, col in rows:
                y += sz * 1.35
                svg.text(cx, y - sz * .35, s, sz, fill=col, weight=wt)
        elif kind == 'step':
            svg.text(cx + 4, cy + X(z1 - z0) / 4, 'step', 9, fill=MUTED, rotate=-90)
        elif kind in ('landing', 'level'):
            name = 'LANDING' if kind == 'landing' else sp['name'].upper()
            rows = [name] + (['%s%s' % ('slab ' if kind == 'level' else '', lower(sp['floor']))] if sp.get('floor') else [])
            dx, dz = SPACE_SHIFT.get(key, (0, 0))
            small_label(cx + dx * S, cy + dz * S, rows, 10 if kind == 'landing' else 11, X(x1 - x0))

    for room_id, q in L['showers'].items():     # below the drain, clear of the glass line and the room's label
        x0, x1, z0, z1 = q['rect']
        label_fraction = .25 if room_id == 'M03' else SHOWER_LABEL
        small_label(X((x0 + x1) / 2), X(z0 + (z1 - z0) * label_fraction), ['SHOWER'], 10, X(x1 - x0))

    # Room labels: name, clear size, area; scaled down to fit the room.
    for cx, cy, w, h, k, ls in room_labels:
        svg.rect(cx - w / 2, cy - h / 2, w, h, fill='#fffdf7', fill_opacity='.88', rx=4)
        y = cy - h / 2 + 4 * k
        for s, sz, wt, col in ls:
            y += sz * 1.3 * k
            svg.text(cx, y - sz * .3 * k, s, round(sz * k, 1), fill=col, weight=wt)

    # Dimensions: the sheet's strings, then the overall outside faces.
    def dim(a, b, at, axis, label, size=13, side=-1, halo=False):
        if axis == 'x':
            svg.line(a, at, b, at, stroke=GREEN, stroke_width=1)
            for v in (a, b):
                svg.line(v, at - 7, v, at + 7, stroke=GREEN, stroke_width=.8)
                svg.line(v - 4, at + 4, v + 4, at - 4, stroke=GREEN, stroke_width=1.6)
            svg.text((a + b) / 2, at + (-5 if side < 0 else 5 + size * .72), label, size, fill=GREEN, weight=600, halo=halo)
        else:
            svg.line(at, a, at, b, stroke=GREEN, stroke_width=1)
            for v in (a, b):
                svg.line(at - 7, v, at + 7, v, stroke=GREEN, stroke_width=.8)
                svg.line(at - 4, v + 4, at + 4, v - 4, stroke=GREEN, stroke_width=1.6)
            svg.text(at + (-5 if side < 0 else 5 + size * .72), (a + b) / 2, label, size, fill=GREEN, weight=600, rotate=-90, halo=halo)

    inside = (F.XW_OUT, F.XE_OUT, F.ZN_OUT, oz1)
    for s in strs:
        indoors = inside[0] < s['at'] < inside[1] if s['axis'] == 'z' else inside[2] < s['at'] < inside[3]
        dim(X(s['a']), X(s['b']), X(s['at']), s['axis'], s['label'], 12 if X(s['b'] - s['a']) < 70 else 13, s['side'], halo=indoors)
    L['strings'] = [dict({k: s[k] for k in ('key', 'sheet', 'axis', 'a', 'b', 'at', 'probe', 'value', 'held', 'label')},
                         sheet_ft=feet(s['sheet'])) for s in strs]
    zn = min(s['at'] for s in strs if s['axis'] == 'x')                  # the north chain
    xw = min(s['at'] for s in strs if s['axis'] == 'z')                  # the west chain
    xe = max(s['at'] for s in strs if s['axis'] == 'z')                  # the east chain
    zs = max(s['at'] for s in strs if s['axis'] == 'x')                  # the last row south of the house
    L['overall'] = {'width': [ox0, ox1], 'depth_wing': [oz0, oz_wing], 'depth_garage': [oz0, oz_gar], 'bay_front': oz1}
    dim(X(ox0), X(ox1), X(zn) - 38, 'x', ft(ox1 - ox0) + ' overall', 14)
    dim(X(oz0), X(oz_wing), X(xw) - 38, 'z', ft(oz_wing - oz0) + ' overall', 14)
    dim(X(oz0), X(oz_gar), X(xe) + 40, 'z', ft(oz_gar - oz0) + ' overall', 14)
    svg.text(X((ox0 + ox1) / 2), X(zn) - 68, 'BACKYARD / GARDEN · NORTH', 15, fill=MUTED, weight=600, letter_spacing='1')
    svg.text(X((ox0 + ox1) / 2), X(zs) + 44, 'STREET · W MCKINLEY AVE · SOUTH', 15, fill=MUTED, weight=600, letter_spacing='1')

    # Hit rects last so they sit on top: rooms (the larger first, so that a room inside another one's rectangle
    # lies over it), then openings (smaller, so they win where they overlap).
    order = sorted(zip(rooms, room_labels), key=lambda t: -(t[0]['bounds_ft'][1] - t[0]['bounds_ft'][0]) * (t[0]['bounds_ft'][3] - t[0]['bounds_ft'][2]))
    room_hits = []
    for r, (lx, ly, lw, lh, _, _) in order:
        x0, x1, z0, z1 = r['bounds_ft']
        hx0, hy0, hx1, hy1 = X(x0), X(z0), X(x1), X(z1)
        if not (hx0 <= lx <= hx1 and hy0 <= ly <= hy1):         # a callout: the room's target reaches over its label
            hx0, hy0 = min(hx0, lx - lw / 2), min(hy0, ly - lh / 2)
            hx1, hy1 = max(hx1, lx + lw / 2), max(hy1, ly + lh / 2)
        room_hits.append((hx0, hy0, hx1, hy1))
        svg.add('<rect %s/>' % attrs(x=float(hx0), y=float(hy0), width=float(hx1 - hx0), height=float(hy1 - hy0),
                                     fill='transparent', stroke='none', stroke_width=1, class_='review-hit',
                                     data_measure=r['id'], tabindex=0, role='button', aria_label=r['name']))
    # An opening's target is its symbol and its tag with 3 px round them. It may not take the click on the middle
    # of a room's target (the page's tests press a target in its middle, and so may a visitor): where a room's
    # middle lies in an opening's target or within 3 px of it (the foyer's, between its two skylights), the
    # nearest edge of the opening's target is drawn back to 4 px from that middle.
    middles = [((q[0] + q[2]) / 2, (q[1] + q[3]) / 2) for q in room_hits]
    for o, r, t in hits:
        q = [min(r[0], t[0]) - 3, min(r[1], t[1]) - 3, max(r[2], t[2]) + 3, max(r[3], t[3]) + 3]
        for mx, my in middles:
            if q[0] - 3 < mx < q[2] + 3 and q[1] - 3 < my < q[3] + 3:
                cuts = [(mx + 4 - q[0], 0, mx + 4), (q[2] - (mx - 4), 2, mx - 4), (my + 4 - q[1], 1, my + 4), (q[3] - (my - 4), 3, my - 4)]
                _, k, v = min(cuts)
                q[k] = v
        x0, y0, x1, y1 = q
        svg.add('<rect %s/>' % attrs(x=float(x0), y=float(y0), width=float(x1 - x0), height=float(y1 - y0),
                                     fill='transparent', stroke='none', stroke_width=1, class_='review-hit opening-hit',
                                     data_measure=o['id'], tabindex=0, role='button', aria_label=o['name']))

    # Title block and legend, placed from the drawing's extent.
    bx0, by0, bx1, by1 = svg.box
    top = by0 - 120
    head = Svg()
    head.text(bx0, top + 18, '1095 W MCKINLEY', 18, fill=GREEN, weight=700, anchor='start')
    head.text(bx0, top + 58, 'Room dimensions + opening details', 34, weight=650, anchor='start')
    head.text(bx0, top + 88, SOURCE_LINE, 16, fill=MUTED, anchor='start')
    head.line(bx0, top + 104, max(bx1, bx0 + 900), top + 104, stroke='#d7dfd5', stroke_width=1.4)
    ly = by1 + 34
    lx = bx0
    for kind in ('wall', 'low', 'window', 'door', 'skylight', 'step'):
        if kind == 'wall':
            head.rect(lx, ly - 9, 26, 9, fill=WALL)
            label = 'Wall (cut at 4 ft)'
        elif kind == 'low':
            head.rect(lx, ly - 9, 26, 9, fill=WALL_LOW)
            label = 'Below cut: sill'
        elif kind == 'window':
            head.rect(lx, ly - 9, 26, 9, fill=PAPER, stroke=GLASS, stroke_width=1)
            head.line(lx, ly - 4.5, lx + 26, ly - 4.5, stroke=GLASS, stroke_width=1.4)
            label = 'Window (W)'
        elif kind == 'door':
            head.rect(lx, ly - 7, 26, 5, fill=LEAF, stroke=LEAF_LINE, stroke_width=.7)
            label = 'Door leaf and swing (D)'
        elif kind == 'skylight':
            head.rect(lx, ly - 12, 26, 14, fill='#d1e1dc66', stroke=GLASS, stroke_width=1.1, stroke_dasharray='6 4')
            head.rect(lx + 4, ly - 9, 18, 8, fill='#d1e1dc88', stroke=GLASS, stroke_width=.8)
            label = 'Skylight: frame, well'
        else:
            head.rect(lx, ly - 10, 26, 11, fill=STEP_FILL, stroke=STEP_LINE, stroke_width=.8)
            label = 'Step / landing / slab'
        head.text(lx + 34, ly, label, 13, fill=MUTED, anchor='start')
        lx += 34 + text_w(label, 13) + 22
    head.text(bx0, ly + 26, 'Sizes are clear interior dimensions (walls excluded). P = proposed, R = retained original. '
              'Select a room or a W / D tag for its details.', 13, fill=MUTED, anchor='start')
    note = 'Dimension lines follow the architect\'s sheet A2.1. Floor levels are against the house floor.'
    head.text(bx0, ly + 46, note, 13, fill=MUTED, anchor='start')
    starred = [s for s in strs if s['star']]
    if starred:
        worst = max(abs(s['value'] - feet(s['sheet'])) for s in starred)
        # (strings with one sheet value and one name are named once: the two sides of the bay's front)
        named = list(dict.fromkeys('%s (%s)' % (ft(feet(s['sheet'])), STAR_NAMES.get(s['key'], s['key']))
                                   for s in starred))
        head.text(bx0, ly + 66, '* The model\'s size. The sheet prints %s there; each is within %s.' % (
            ', '.join(named[:-1]) + ' and %s' % named[-1] if len(named) > 1 else named[0],
            ft(worst)[2:]), 13, fill=MUTED, anchor='start')
        behind = [s for s in starred if 'finished' in s]
        if behind:
            head.text(bx0, ly + 86, 'The %s is taken to the garage wall behind its stucco; to the stucco\'s face it is %s.' % (
                STAR_NAMES.get(behind[0]['key'], behind[0]['key']), ft(behind[0]['finished'])), 13, fill=MUTED, anchor='start')

    pad = 24
    vb0, vb1 = min(bx0, head.box[0]) - pad, min(by0, head.box[1]) - pad
    vb2, vb3 = max(bx1, head.box[2]) + pad, max(by1, head.box[3]) + pad
    W, H = vb2 - vb0, vb3 - vb1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%s %s %s %s" role="img" '
           'aria-label="Dimensioned floor plan: rooms, windows and doors">' % (round(W), round(H), f(vb0), f(vb1), f(W), f(H)),
           '<style>text{font-family:Arial,DejaVu Sans,sans-serif}</style>',
           '<rect %s/>' % attrs(x=float(vb0), y=float(vb1), width=float(W), height=float(H), fill=PAPER)]
    out += head.parts + svg.parts
    out.append('</svg>')
    L['rooms'] = {r['id']: r['bounds_ft'] for r in rooms}
    L['scale'] = {'px_per_ft': S, 'viewbox': [vb0, vb1, W, H]}
    return ''.join(out)


# Layout choices (plan feet, not sizes): where a space's label stands off the middle of its rectangle so that it
# keeps clear of a dimension line or a tag; where the open rooms' names stand on the great room's rectangle (as
# fractions of its width and depth).
SPACE_SHIFT = {'hall': (2.4, 0.0), 'landing_primary': (0.0, -0.45), 'landing_living': (0.0, -0.3), 'porch': (-0.45, 0.6)}
SHOWER_LABEL = 0.76                 # where a shower's label stands in its rectangle, as a fraction of its depth
GREAT_LABELS = [('LIVING ROOM', 'Open plan', 0.55, 0.20), ('DINING', 'Open plan', 0.55, 0.455), ('KITCHEN', 'Open plan', 0.55, 0.88)]
STAR_NAMES = {'living room west wall': 'living room wall', 'foyer width': 'foyer', 'entry recess width': 'entry recess',
              'entry recess depth': 'recess depth', 'bay west side': 'each side of the bay',
              'bay east side': 'each side of the bay'}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--html', help=argparse.SUPPRESS)
    ap.add_argument('--svg-out', default=str(sitedata.path('plan')))
    ap.add_argument('--check', action='store_true', help='report whether the file is up to date; write nothing')
    ap.add_argument('--stdout', action='store_true', help='print the SVG and exit')
    ap.add_argument('--strings', action='store_true', help='print the table of dimension strings and exit')
    ap.add_argument('--lines', metavar='JSON', help='also write what is drawn (plan feet) to this file')
    a = ap.parse_args()
    if a.html:
        ap.error('--html is gone: the drawing is built from tools/render/data/*.json and written to '
                 'assets/plans/dimension-plan.svg only (see tools/web/sitedata.py)')
    scene, meas = sitedata.load_scene(), sitedata.load_measurements()
    strs = strings(meas)
    bad = problems(strs)
    if a.strings:
        print(strings_table(strs))
    for p in bad:
        print('PROBLEM:', p)
    if bad:
        print('no drawing written: a dimension string does not hold (see ACCEPTED in this file)')
        return 2
    if a.strings:
        return 0
    lines = {}
    svg = build(scene, meas, lines)
    if a.lines:
        with open(a.lines, 'w', encoding='utf-8') as fh:
            json.dump(lines, fh, indent=1)
    if a.stdout:
        sys.stdout.write(svg + '\n')
        return 0
    svg_path = Path(a.svg_out)
    stale = not svg_path.exists() or svg_path.read_text(encoding='utf-8') != sitedata.plan_svg_file(svg)
    if a.check:
        if stale:
            print('out of date:', svg_path)
        return 1 if stale else 0
    held = sum(1 for s in strs if s['held'])
    if sitedata.save_plan_svg(svg, out=svg_path):
        print('wrote', svg_path, '(%d bytes of SVG)' % len(svg))
    else:
        print('up to date')
    print('%d dimension strings of sheet A2.1: %d as printed, %d with the model\'s size (*)' % (len(strs), held, len(strs) - held))
    return 0


if __name__ == '__main__':
    sys.exit(main())
