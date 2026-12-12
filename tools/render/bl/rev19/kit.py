"""Shared kit of the nineteenth round (sizes/latestDesign.pdf): walls, wall openings, baseboards, doors and windows
on the plan AFTER the warp. Runs inside Blender. Every number is plan feet: x west to east, y up (0 = the house
floor), z north (rear) to south (street). The three area modules (north.py, great.py, south.py) build with it;
the full description with worked examples is the hand-over note KIT.md.

A WALL LINE is a `Wall`: the direction it runs along and its two faces.

    W = Wall('x', 12.475, 12.835)                    runs west-east; its faces are z 12.475 (north) and z 12.835
    W = Wall('z', -0.225, 0.225, outside='west')     runs north-south; faces x -0.225 / 0.225; the west face is outdoors
    W = Wall.canted((0.225, 52.055), (4.655, 53.555), 0.45, outside=(0.0, 56.0))     a bay's cant, along its inside face

Places along a wall are `u` (plan x on an 'x' wall, plan z on a 'z' wall, the distance from the first point on a
canted wall); `n` runs across it from the low face `lo` to the high face `hi`. Ends and faces are named 'lo' / 'hi'
or by their compass word ('west' / 'east' ends and 'north' / 'south' faces of an 'x' wall, 'north' / 'south' ends
and 'west' / 'east' faces of a 'z' wall; 'a' / 'b' and 'inside' / 'outside' on a canted wall).

What the kit builds

  walls       wall() a new wall piece, prism() one on any four plan corners, reshape() and reseat() (an existing
              piece on a new box / with mitred ends), take_out(), opening() a hole through every piece it meets,
              fill() an old hole closed, clear() the old unit standing in a hole
  baseboards  baseboard() a run along a wall face with gaps at the door cuts, board() one plain piece,
              strip_baseboard() the boards of a stretch of face taken away
  doors       hinged_door(), bypass_doors(), outside_door(), front_door_frame(); swing_leaf() and unit_leaf() give
              a leaf's box without building anything
  windows     casement() the house's one-sash casement; casements_over_fixed(), slider(), fixed(),
              fixed_over_panel() the composite units of sheet A3.0 (1 in frame, 2 in sash members); Unit, the parts
              they are made of, for a unit that is none of these
  schedule    hole(ctx, 'D12') cuts a scheduled hole; door(ctx, 'D12') and window(ctx, 'W02') read
              bl/revision_spec.V19_DOORS / V19_WINDOWS, cut the hole if it is not there and build the unit;
              wall_of('D12') is the scheduled wall line

Rules that hold for everything built here

* A new wall piece is a COPY of an existing shell wall piece, so it carries that piece's `scene_index`, its three
  material slots (paint, stucco, cladding) and its collection: it bakes as a wall. A new baseboard is a copy of a
  shell baseboard in the same way. Nothing is added to or taken from the concept scene's object list.
* A piece that is TAKEN OUT is deleted from the Blender scene (as every earlier round did it); its `scene_index` then
  has no object in the build. log()['removed'] lists every such piece with its index, so the data stage knows which
  boxes of the web scene the build no longer has.
* A hole is cut by splitting the wall boxes it meets into the solid on each side, the wall below and the wall above:
  plain boxes again, no boolean. The piece itself keeps one of the parts (and its index), the others are copies.
* Everything in the `openings` collection whose top is at or above 7 ft carries " (ceiling band)" at the end of its
  name: tools/render/check_holes.py casts its ceiling rays up from 7 ft and accepts what it hits there only by the
  word "ceiling" in the name. The name is set by the kit, from the part's height.
* Window frame, sash, bar and panel members are built in `black_aluminum`; bl/revisions.white_windows, the build's
  last step, turns them white. Door frames of outside doors are built in `window_white` at once.
* Every pane is one object of its own, with its origin at its centre (bl/lighting.add_window_portals makes a light
  portal of each). A pane is named "<id> glass" when its unit has one pane and "<id> glass <pane>" when it has
  several; <pane> is the name the schedule gives it (V19_WINDOWS[id]['glass']). pane_name() spells it,
  grid_panes() lists the panes that get grid bars.
* The three area files share the walls and this module's state, so the kit guards what one caller could undo of
  another's work. Every part the kit puts into `openings` carries the property KIT_TAG: clear() leaves such parts
  standing, and door() / window() refuse to build a unit whose parts stand already. fill() refuses a rectangle
  that holds a hole opening() cut in this build. The kit does not stay silent where it does nothing: opening()
  raises on a line without wall pieces and on a piece it cannot split (a sloped top), baseboard() on a face
  without wall, hole() / door() / window() when the scheduled hole is not a hole in a standing wall afterwards.
"""
import math
import re

import bmesh
import bpy
import numpy as np

from .. import revision_spec as _RS         # pure Python (no bpy): the door kit's and the casement's numbers
from ..common import FT, ft2bl

SHELL, OPEN = 'shell', 'openings'
SKIRT = re.compile(r'skirting|baseboard', re.I)      # as bl/revisions.SKIRT and check_holes.py
WALL_MAT = 'M_paint_wall'                            # the first material slot of every shell wall piece
E = 1e-4
SLIVER = 0.004                                       # a leftover thinner than this is not built

BAND_Y = 7.0                                         # check_holes.py's ceiling rays start here
BAND = ' (ceiling band)'
NAME_MAX = 200                                       # characters of a part's name (Blender 5.2 keeps 255 bytes)

# ---- the house's interior door kit (Part 6 rule 4). The numbers are revision_spec.V19_DOOR_KIT's, the schedule's
# own block; the values written here are the same and only stand in when that block is not there.
_DK = getattr(_RS, 'V19_DOOR_KIT', {})
LINER = _DK.get('liner', 0.03)                    # painted jamb liners: this far into the cut and into the wall
LINER_PROUD = _DK.get('liner_proud', 0.035)       # liners and head trim stand this far off a plain wall face
TILE_PROUD = _DK.get('liner_proud_tiled', 0.085)  # ... and this far off a tiled one
HINGE_GAP = _DK.get('hinge_gap', 0.01)            # joint between the leaf's hinge edge and its liner
HINGE_PIN = _DK.get('hinge_pin', 0.012)           # the pins' axis stands this far off the leaf's face on the swing side
LEAF_T = _DK.get('leaf_t', 0.115)                 # 1 3/8 in flush slab
DOOR_HEAD = getattr(_RS, 'V19_DOOR_HEAD', 6.67)   # 6'-8"
HEAD_TRIM = (0.08, 0.06)    # the head trim reaches this far below and above the head
LEAF_GAP = (_DK.get('leaf_y', (0.02, 6.60))[0], DOOR_HEAD - _DK.get('leaf_y', (0.02, 6.60))[1])   # (0.02, 0.07): the leaf's
#                             foot above the floor, its top below the head
LEVER = _DK.get('lever', (0.23, 3.0))             # lever on each face: inset from the free edge, height above the floor
PANEL_T = 0.081             # a bypass panel
PANEL_TRACK = 0.055         # each panel's centre plane off the wall's centre line
PANEL_Y = (0.03, 6.60)
PULL_MIN = 0.30             # the rear bypass panel gets its flush pull only where this much of it is in view

# ---- baseboards: the house's section (shell pieces "Painted skirting — ...")
SKIRT_Y = (0.025, 0.455)
SKIRT_PROUD, SKIRT_SUNK = 0.050, 0.002               # off the wall face / into it
# A board shorter than this is named "Plinth block", not "skirting": bl/revisions.skirting_trim samples a skirting
# every 0.05 ft and takes a short one away even with wall behind it: one 0.10 to 0.125 ft long (two samples)
# always, one 0.126 to 0.175 ft long (three samples; a float sum decides) in about half of all places. From
# 0.176 on it has four samples and always stays.
BLOCK_MAX = 0.18

# ---- windows
FRAME = 1.0 / 12.0          # frame members as sheet A3.0 draws them
SASH = 2.0 / 12.0           # sash stiles and rails
FRAME_D = 0.30              # the frame's depth through the wall, centred on the wall's centre line
SASH_T = 0.115              # a sash, 1 3/8 in
GLASS_T = 0.03
LET = 0.004                 # a pane is let this far into the members round it
STOOL = dict(out=0.03, room=0.19, past=0.09, y=(-0.064, 0.011))     # the house's white stone sill
# An outside door's aluminium sill (Part 0 section 0.8, ruling C): `nose` past the wall's outer face, the `fall` of
# its top over that nose, `under` = its underside below the opening's foot, `metal` = the garage side door
# threshold's finish (bl/garage.side_door makes the material by the same call; it is cached by its name)
DOOR_SILL = dict(nose=0.03, fall=0.008, under=0.012, bevel=0.004,
                 metal=('threshold_alu', '#b4b6b7', dict(rough=0.38, metal=0.9)))
# the one-sash casement: the numbers bl/revisions.primary_bedroom_windows builds W14 and W15 with
KIT_LINERS = getattr(_RS, 'SUITE_WIN_LINERS', (0.09, 0.11))          # jamb liners, head / sill liners
KIT_SASH_Q = getattr(_RS, 'SUITE_WIN_SASH_X', (-0.04, 0.07))         # its sash through the wall, from the wall's centre
#                                                                      line toward the room (that wall's centre is x 0)
KIT_SASH = getattr(_RS, 'SUITE_WIN_SASH', (0.059, 0.075))            # its stiles, its rails
KIT_GLASS_Q = getattr(_RS, 'SUITE_WIN_GLASS_X', (-0.042, -0.007))

_LOG = {'added': [], 'removed': [], 'changed': []}
_HOLES = []                 # (Wall, u0, u1, y0, y1, label) of every hole opening() was asked for in this build
KIT_TAG = 'v19_kit'         # custom property on every part the kit puts into `openings` (doors, windows, hardware)


def log(reset=False):
    """What the kit has done to the shell since the build began: 'added' (names of new wall and baseboard pieces),
    'removed' ((scene_index, name) of every piece taken out), 'changed' (names of pieces reshaped or cut).
    The log is ONE list for the whole build, shared by the three area files: an area file never passes reset=True
    (that empties the other areas' entries, and the list of holes fill() guards, too); it is for test scripts."""
    out = {k: list(v) for k, v in _LOG.items()}
    if reset:
        for v in _LOG.values():
            del v[:]
        del _HOLES[:]
    return out


def _mark(ob):
    """Mark a part as built by the kit in this build: clear() leaves such a part alone, and door() / window()
    refuse to build a unit whose parts stand already."""
    if ob is not None:
        ob[KIT_TAG] = True
    return ob


def built(prefix):
    """The kit-built parts whose names begin with `prefix` (e.g. 'W02 ', 'Bedroom 2 entry door ')."""
    return [ob for ob in bpy.data.objects if ob.name.startswith(prefix) and ob.get(KIT_TAG)]


# ------------------------------------------------------------------------------------------------ geometry
def _mw(ob):
    return np.array(ob.matrix_world if ob.parent is not None else ob.matrix_basis)


def _world(ob):
    me = ob.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    mw = _mw(ob)
    return co @ mw[:3, :3].T + mw[:3, 3], mw


def _set_world(ob, w, mw):
    if ob.data.users > 1:
        ob.data = ob.data.copy()
    inv = np.linalg.inv(mw)
    ob.data.vertices.foreach_set('co', (w @ inv[:3, :3].T + inv[:3, 3]).ravel())
    ob.data.update()


def bbox(ob):
    """(x0, x1, y0, y1, z0, z1) of a mesh object in plan feet."""
    w, _ = _world(ob)
    return (float(w[:, 0].min() / FT), float(w[:, 0].max() / FT), float(w[:, 2].min() / FT), float(w[:, 2].max() / FT),
            float(-w[:, 1].max() / FT), float(-w[:, 1].min() / FT))


def find(pattern, coll=None):
    """Objects whose name matches the regular expression `pattern` (case is ignored), in the collection `coll`."""
    rx = re.compile(pattern, re.I)
    return [ob for ob in bpy.data.objects if rx.search(ob.name)
            and (coll is None or any(c.name == coll for c in ob.users_collection))]


def _copy(ob, name):
    c = ob.copy()
    c.data = ob.data.copy()
    c.name = name
    for col in ob.users_collection:
        col.objects.link(c)
    return c


def _base(name):
    """A piece's name without its scene index and without the kit's own ending ("(west of D12)", "(closed ...)",
    with the number _free_name() may have put after it, or Blender's ".001"), so that a copy of a copy is named
    after the first piece."""
    name = re.sub(r'^\d+ ', '', name)
    return re.sub(r' \((?:(?:(?:(?:north|south)(?:-(?:east|west))?|east|west) of|above|below|closed) [^()]*|second part)\)'
                  r'(?: \d+)?(?:\.\d+)?$', '', name)


def _free_name(name):
    """`name` when no object has it, else `name 2`, `name 3`, ...: two pieces of one wall that one hole cuts get the
    same words, and Blender would tell them apart by ".001", which reads like an accident."""
    if name not in bpy.data.objects:
        return name
    k = 2
    while f'{name} {k}' in bpy.data.objects:
        k += 1
    return f'{name} {k}'


def _index(ob):
    """The scene index of an ORIGINAL shell piece (its name begins with it). None for a copy, which carries its
    source's index as a property but is not that piece, and for a part the kit built."""
    idx = ob.get('scene_index')
    return int(idx) if idx is not None and re.match(r'^0*%d ' % int(idx), ob.name) else None


def _outward(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()


def _seat(ob, pts, y0, y1):
    """Put the plain eight-corner piece `ob` (a wall box, a baseboard) on the prism that stands on the four plan
    points `pts` (x, z), given in order round the outline, between the heights y0 and y1. The piece keeps its mesh,
    its materials and its origin; only its corners move. Its faces look outward afterwards."""
    w, mw = _world(ob)
    if len(w) != 8:
        raise RuntimeError(f'{ob.name!r} is not a plain box (it has {len(w)} corners)')
    x, y, z = w[:, 0] / FT, w[:, 2] / FT, -w[:, 1] / FT
    order = [int(i) for i in np.argsort(y, kind='stable')]
    low, high = order[:4], order[4:]

    def area(ps):                                        # signed area of a ring of plan points
        return sum(ps[k][0] * ps[(k + 1) % 4][1] - ps[(k + 1) % 4][0] * ps[k][1] for k in range(4)) / 2.0
    # the piece's bottom corners in order round its outline: its bottom face tells (a wedge, two corners in one
    # place, is read rightly too); a mesh without one bottom face is read by the corners' bearings
    src = next((list(p.vertices) for p in ob.data.polygons if len(p.vertices) == 4 and set(p.vertices) == set(low)), None)
    if src is None:
        cx, cz = sum(x[i] for i in low) / 4.0, sum(z[i] for i in low) / 4.0
        src = sorted(low, key=lambda i: math.atan2(z[i] - cz, x[i] - cx))
    links = {i: [] for i in low}                         # the corner over each bottom corner: along its upright edge
    for e in ob.data.edges:
        a, b = e.vertices
        if a in links and b in high:
            links[a].append(b)
        elif b in links and a in high:
            links[b].append(a)
    above = {}
    for i in src:
        free = [k for k in (links[i] or high) if k not in above.values()] or [k for k in high if k not in above.values()]
        above[i] = min(free, key=lambda k: (x[k] - x[i]) ** 2 + (z[k] - z[i]) ** 2)
    dst = list(pts)
    a_src, a_dst = area([(x[i], z[i]) for i in src]), area(dst)
    if abs(a_src) < 1e-9 or abs(a_dst) < 1e-9:
        raise RuntimeError(f'{ob.name!r}: a piece without a footprint cannot be seated')
    if (a_src > 0) != (a_dst > 0):                       # the same way round, so that no face turns inside out
        dst.reverse()
    new = np.empty_like(w)
    for i, (px, pz) in zip(src, dst):
        new[i] = (px * FT, -pz * FT, y0 * FT)
        new[above[i]] = (px * FT, -pz * FT, y1 * FT)
    _set_world(ob, new, mw)
    _outward(ob)
    return ob


class _Rec:
    """A wall piece read in the frame of a wall line: heights y0, y1; its two faces n0, n1; its low end at u = a0 on
    the face n0 and a1 on the face n1; its high end at b0 / b1. A plain box has a0 == a1 and b0 == b1; a mitred
    piece has not."""
    __slots__ = ('y0', 'y1', 'n0', 'n1', 'a0', 'a1', 'b0', 'b1')

    def __init__(self, y0, y1, n0, n1, a0, a1, b0, b1):
        self.y0, self.y1, self.n0, self.n1 = float(y0), float(y1), float(n0), float(n1)
        self.a0, self.a1, self.b0, self.b1 = float(a0), float(a1), float(b0), float(b1)

    @property
    def start(self):
        return min(self.a0, self.a1)

    @property
    def end(self):
        return max(self.b0, self.b1)

    def but(self, **kw):
        r = _Rec(*[getattr(self, k) for k in self.__slots__])
        for k, v in kw.items():
            setattr(r, k, float(v))
        return r


class Wall:
    """A wall line on the plan: `axis` 'x' (it runs west-east; `lo`, `hi` are its north and south faces, plan z) or
    'z' (it runs north-south; `lo`, `hi` are its west and east faces, plan x). `outside` names the face that looks
    outdoors (None: a partition); that face of a new piece takes the material slot `out_mat` (1 stucco, 2 the
    entry's wood cladding), the other face and a partition's faces the interior paint."""

    def __init__(self, axis, lo, hi, outside=None, out_mat=1):
        if axis not in ('x', 'z'):
            raise ValueError("axis is 'x' (the wall runs west-east) or 'z' (north-south); a canted wall: Wall.canted()")
        self.axis = axis
        self.O = (0.0, 0.0)
        self.U, self.N = ((1.0, 0.0), (0.0, 1.0)) if axis == 'x' else ((0.0, 1.0), (1.0, 0.0))
        self.lo, self.hi = sorted((float(lo), float(hi)))
        self._ends = {'west': 'lo', 'east': 'hi'} if axis == 'x' else {'north': 'lo', 'south': 'hi'}
        self._faces = {'north': 'lo', 'south': 'hi'} if axis == 'x' else {'west': 'lo', 'east': 'hi'}
        self.out_mat = out_mat
        self.length = None
        self.outside = None if outside is None else self.face(outside)

    @classmethod
    def canted(cls, a, b, t, outside, out_mat=1):
        """A wall that runs at an angle: from the plan point `a` to `b` along its INSIDE face, `t` thick; `outside`
        is any plan point on its outer side. u is the distance from `a`; n is 0 on the inside face and t on the
        outside face. Its ends are 'a' and 'b' (in the names of what is built on it: the compass words of the way
        it runs: 'north-west' and 'south-east' on a 45 degree cant, plain 'west' and 'east' on one that is nearer
        to the west-east line than 22 degrees, as the bay's two are), its faces 'inside' and 'outside'."""
        w = cls.__new__(cls)
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
        n = (-u[1], u[0])
        if n[0] * (outside[0] - a[0]) + n[1] * (outside[1] - a[1]) < 0:
            n = (-n[0], -n[1])
        w.axis, w.O, w.U, w.N = None, (float(a[0]), float(a[1])), u, n
        w.lo, w.hi = 0.0, float(t)

        def compass(dx, dz):
            ns = 'south' if dz > 0.38 else 'north' if dz < -0.38 else ''
            ew = 'east' if dx > 0.38 else 'west' if dx < -0.38 else ''
            return '-'.join(p for p in (ns, ew) if p)
        w._ends = {compass(-u[0], -u[1]): 'lo', compass(u[0], u[1]): 'hi', 'a': 'lo', 'b': 'hi'}
        w._faces = {'inside': 'lo', 'outside': 'hi'}
        w.outside, w.out_mat, w.length = 'hi', out_mat, length
        return w

    def __repr__(self):
        if self.axis:
            return f"Wall('{self.axis}', {self.lo:.3f}, {self.hi:.3f}, outside={self.outside!r})"
        return f'Wall.canted({self.O}, along {self.U}, {self.hi:.3f} thick, {self.length:.3f} long)'

    # ---- names
    def end(self, word):
        if word in ('lo', 'hi'):
            return word
        if word not in self._ends:
            raise ValueError(f'this wall has the ends {sorted(self._ends)} (or lo / hi), not {word!r}')
        return self._ends[word]

    def face(self, word):
        if word in ('lo', 'hi'):
            return word
        if word not in self._faces:
            raise ValueError(f'this wall has the faces {sorted(self._faces)} (or lo / hi), not {word!r}')
        return self._faces[word]

    def end_word(self, side):
        return next(k for k, v in self._ends.items() if v == side)

    def face_word(self, side):
        return next(k for k, v in self._faces.items() if v == side)

    # ---- numbers
    @property
    def c(self):
        return (self.lo + self.hi) / 2.0

    @property
    def t(self):
        return self.hi - self.lo

    @property
    def room(self):
        """The face that looks into the house, of an outer wall."""
        if self.outside is None:
            raise ValueError('this wall has no outside face: say Wall(..., outside=<face>)')
        return 'lo' if self.outside == 'hi' else 'hi'

    def at(self, side):
        return self.lo if side == 'lo' else self.hi

    def un(self, x, z):
        dx, dz = x - self.O[0], z - self.O[1]
        return dx * self.U[0] + dz * self.U[1], dx * self.N[0] + dz * self.N[1]

    def xz(self, u, n):
        return (self.O[0] + self.U[0] * u + self.N[0] * n, self.O[1] + self.U[1] * u + self.N[1] * n)

    def rule(self):
        """Material slot of each face of a NEW piece of this wall: paint inside, `out_mat` outside; the faces in
        an opening (ends, sill top, header underside) paint in a partition and stucco in an outer wall, as the
        shell paints them (the units built here line them)."""
        rv = 0 if self.outside is None else 1
        m = {'lo': 0, 'hi': 0, 'a': rv, 'b': rv, 'top': 0, 'bottom': 0}
        if self.outside is not None:
            m[self.outside] = self.out_mat
        return m

    @property
    def reveal(self):
        return 0 if self.outside is None else 1

    def box(self, ctx, name, u0, u1, y0, y1, n0, n1, mat=None, coll=OPEN, bevel=0.0):
        """A box given along the wall (u), up (y) and across it (n)."""
        u0, u1, y0, y1, n0, n1 = min(u0, u1), max(u0, u1), min(y0, y1), max(y0, y1), min(n0, n1), max(n0, n1)
        if self.axis == 'x':
            return _mark(ctx.box(name, u0, u1, y0, y1, n0, n1, mat, coll, bevel, 2))
        if self.axis == 'z':
            return _mark(ctx.box(name, n0, n1, y0, y1, u0, u1, mat, coll, bevel, 2))
        cx, cz = self.xz((u0 + u1) / 2.0, (n0 + n1) / 2.0)
        return _mark(ctx.box_c(name, (cx, (y0 + y1) / 2.0, cz), (u1 - u0, y1 - y0, n1 - n0),
                               math.atan2(-self.U[1], self.U[0]), mat, coll, bevel, 2))

    def quad(self, r):
        return [self.xz(r.a0, r.n0), self.xz(r.b0, r.n0), self.xz(r.b1, r.n1), self.xz(r.a1, r.n1)]


def _read(ob, W, tol=2e-3):
    """The piece `ob` in the frame of the wall line W (a _Rec), or None when it is not a prism between two planes
    parallel to that wall with a flat foot and a flat top."""
    if ob.type != 'MESH' or len(ob.data.vertices) != 8:
        return None
    w, _ = _world(ob)
    x, y, z = w[:, 0] / FT, w[:, 2] / FT, -w[:, 1] / FT
    u, n = W.un(x, z)
    y0, y1, n0, n1 = y.min(), y.max(), n.min(), n.max()
    top, hi = np.abs(y - y1) < tol, np.abs(n - n1) < tol
    if y1 - y0 < tol or n1 - n0 < tol or not np.all(top | (np.abs(y - y0) < tol)) or not np.all(hi | (np.abs(n - n0) < tol)):
        return None
    ends = {}
    for h in (False, True):
        b, t = u[~top & (hi == h)], u[top & (hi == h)]
        if len(b) != 2 or len(t) != 2 or abs(b.min() - t.min()) > tol or abs(b.max() - t.max()) > tol:
            return None
        ends[h] = (float(b.min()), float(b.max()))
    return _Rec(y0, y1, n0, n1, ends[False][0], ends[True][0], ends[False][1], ends[True][1])


def _role(W, normal):
    """Which face of a wall piece a polygon is, from its outward normal (Blender world): 'lo' / 'hi' (the wall's two
    faces), 'a' / 'b' (the low and the high end), 'top', 'bottom'."""
    nx, ny, nz = normal[0], normal[2], -normal[1]
    if abs(ny) > 0.7:
        return 'top' if ny > 0 else 'bottom'
    du, dn = nx * W.U[0] + nz * W.U[1], nx * W.N[0] + nz * W.N[1]
    if abs(dn) > 0.9:
        return 'hi' if dn > 0 else 'lo'
    return 'b' if du > 0 else 'a'


def _roles(ob, W):
    rot = _mw(ob)[:3, :3]
    return [_role(W, rot @ np.array(p.normal)) for p in ob.data.polygons]


def _inherit(ob, W):
    """Material slot of each face of an existing piece of the wall W, by the face's place."""
    votes = {}
    for p, role in zip(ob.data.polygons, _roles(ob, W)):
        votes.setdefault(role, []).append(p.material_index)
    return {k: max(set(v), key=v.count) for k, v in votes.items()}


def _paint(ob, W, mats):
    last = max(len(ob.data.materials) - 1, 0)
    for p, role in zip(ob.data.polygons, _roles(ob, W)):
        p.material_index = min(int(mats.get(role, 0)), last)


def _is_wall(ob, colls):
    if ob.type != 'MESH' or len(ob.data.vertices) != 8 or ob.hide_render or SKIRT.search(ob.name):
        return False
    if not any(c.name in colls for c in ob.users_collection):
        return False
    m = ob.data.materials
    return len(m) > 0 and m[0] is not None and m[0].name == WALL_MAT


def _pieces(W, colls=(SHELL,), slack=0.02):
    out = []
    for ob in bpy.data.objects:
        if not _is_wall(ob, colls):
            continue
        r = _read(ob, W)
        if r is None or r.n0 < W.lo - slack or r.n1 > W.hi + slack:
            continue
        out.append((ob, r))
    out.sort(key=lambda p: (round(p[1].start, 4), round(p[1].y0, 4), p[0].name))
    return out


def pieces(W, colls=(SHELL,), slack=0.02):
    """The wall pieces that stand on the wall line W: plain wall boxes of the shell whose two faces lie within the
    wall's thickness (`slack` beyond it), in order along the wall. A wall that crosses the line is not one of them."""
    return [ob for ob, _ in _pieces(W, colls, slack)]


def _odd(W, colls=(SHELL,), slack=0.02):
    """Wall pieces that stand within the thickness of the wall line W but are NOT plain prisms of it: a sloped top
    (the entry wall's four surround pieces 5308 to 5311), a gable, a mesh with more than eight corners. pieces()
    does not list them and opening() / fill() can neither split nor copy them. [(object, (u0, u1, y0, y1))]."""
    out = []
    for ob in bpy.data.objects:
        if ob.type != 'MESH' or not len(ob.data.vertices) or ob.hide_render or SKIRT.search(ob.name) \
                or not any(c.name in colls for c in ob.users_collection):
            continue
        m = ob.data.materials
        if not (len(m) > 0 and m[0] is not None and m[0].name == WALL_MAT):
            continue
        if len(ob.data.vertices) == 8 and _read(ob, W) is not None:
            continue
        u, y, n = _uyn(ob, W)
        if n.min() >= W.lo - slack and n.max() <= W.hi + slack:
            out.append((ob, (float(u.min()), float(u.max()), float(y.min()), float(y.max()))))
    return out


def _no_odd(W, u0, u1, y0, y1, what, colls=(SHELL,), slack=0.02):
    """Raise when a piece that is no plain prism stands in the rectangle u0 .. u1, y0 .. y1 of the wall line W."""
    odd = [f'{ob.name!r} (u {a:.3f} .. {b:.3f}, y {lo:.3f} .. {hi:.3f})' for ob, (a, b, lo, hi) in _odd(W, colls, slack)
           if b > u0 + 0.01 and a < u1 - 0.01 and hi > y0 + 0.01 and lo < y1 - 0.01]
    if odd:
        raise RuntimeError(f'{what}: {", ".join(odd)} stand in the rectangle and are no plain wall boxes (a sloped '
                           f'top, a gable): take them out (take_out) or build them again as boxes first')


def _same_line(A, B, tol=0.05):
    """Are the two Walls the same wall line (the same axis and overlapping faces; the same start and bearing)?"""
    if A.axis != B.axis:
        return False
    if A.axis is None:
        return all(abs(p - q) < tol for p, q in zip(A.O, B.O)) and all(abs(p - q) < 1e-3 for p, q in zip(A.U, B.U))
    return min(A.hi, B.hi) - max(A.lo, B.lo) > 0.5 * min(A.t, B.t)


# --------------------------------------------------------------------------------------------------- walls
def _wall_source(W, like):
    if like is not None and not isinstance(like, str):
        return like
    if isinstance(like, str):
        obs = [o for o in find(like, SHELL) if _is_wall(o, (SHELL,))]
        if not obs:
            raise RuntimeError(f'no shell wall piece named like {like!r}')
        return sorted(obs, key=lambda o: o.name)[0]
    if W is not None:                                    # the largest plain box of this wall line
        own = [p for p in _pieces(W) if abs(p[1].a0 - p[1].a1) < 1e-3 and abs(p[1].b0 - p[1].b1) < 1e-3]
        if own:
            return max(own, key=lambda p: (p[1].end - p[1].start) * (p[1].y1 - p[1].y0))[0]
    obs = [o for o in bpy.data.objects if _is_wall(o, (SHELL,)) and len(o.data.materials) >= 3 and o.get('scene_index') is not None]
    if not obs:
        raise RuntimeError('the shell has no wall piece to copy')
    return min(obs, key=lambda o: o['scene_index'])


def wall(ctx, name, W, u0, u1, y0=0.0, y1=8.0, like=None, a=None, b=None, n=None):
    """A new wall piece on the wall line W from u0 to u1, y0 to y1: a copy of an existing shell wall piece (`like`:
    an object, or a regular expression for its name; default: a piece of this wall line, else the shell's first
    wall), so that it bakes as a wall. Painted by the wall's rule: interior paint, and stucco (or `W.out_mat`) on
    the face `W.outside`. `a` = (u on the low face, u on the high face) gives a mitred low end, `b` the same for the
    high end; `n` = (n0, n1) a piece that is not the wall's full thickness. Returns the object."""
    ob = _copy(_wall_source(W, like), name)
    n0, n1 = (W.lo, W.hi) if n is None else n
    a0, a1 = (u0, u0) if a is None else a
    b0, b1 = (u1, u1) if b is None else b
    _seat(ob, W.quad(_Rec(y0, y1, n0, n1, a0, a1, b0, b1)), y0, y1)
    _paint(ob, W, W.rule())
    _LOG['added'].append(ob.name)
    return ob


def prism(ctx, name, pts, y0, y1, like=None, room=None, out_mat=1):
    """A new wall piece on any four plan corners `pts` [(x, z), ...] between y0 and y1, a copy of a shell wall piece
    like wall(). `room` = a plan point inside the house: the upright faces that look away from it take the slot
    `out_mat` (stucco), all others the interior paint. Without `room` every face is painted."""
    ob = _copy(_wall_source(None, like), name)
    _seat(ob, list(pts), y0, y1)
    rot = _mw(ob)[:3, :3]
    w, _ = _world(ob)
    last = max(len(ob.data.materials) - 1, 0)
    for p in ob.data.polygons:
        nrm = rot @ np.array(p.normal)
        idx = 0
        if room is not None and abs(nrm[2]) < 0.7:
            c = w[list(p.vertices)].mean(axis=0)
            away = nrm[0] * (c[0] / FT - room[0]) + (-nrm[1]) * (-c[1] / FT - room[1])
            idx = out_mat if away > 0 else 0
        p.material_index = min(idx, last)
    _LOG['added'].append(ob.name)
    return ob


def _slab_source(like):
    if like is not None and not isinstance(like, str):
        return like
    if isinstance(like, str):                            # any plain eight-corner shell piece, not walls only
        obs = [o for o in find(like, SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
        if not obs:
            raise RuntimeError(f'no plain eight-corner shell piece named like {like!r}')
        return sorted(obs, key=lambda o: o.name)[0]
    obs = [o for o in bpy.data.objects if o.type == 'MESH' and len(o.data.vertices) == 8 and not o.hide_render
           and any(c.name == SHELL for c in o.users_collection) and o.get('scene_index') is not None
           and len(o.data.materials) > 0 and o.data.materials[0] is not None
           and o.data.materials[0].name == 'M_paint_ceiling']
    if not obs:
        raise RuntimeError('the shell has no ceiling slab to copy: give `like`')
    return min(obs, key=lambda o: (o['scene_index'], o.name))


def slab(ctx, name, pts, y, t=0.12, like=None, piece=None):
    """A CEILING slab (or any other piece that lies: a soffit, a foundation) on any four plan corners `pts`
    [(x, z), ...], given in order round the outline.
    `y` = the height of its UNDERSIDE: one number for a flat slab; four numbers, one for each corner of `pts`, for
    a sloped one (one plane of a vault). The four must lie in one plane, or it raises. `t` = the thickness,
    measured upright: the top is the underside raised by t (0.12, as every ceiling of the shell).
    The slab is a copy of `like`: an object, or a regular expression for the name of a plain eight-corner shell
    piece (any piece, not walls only as in wall() and prism()); default: the shell's ceiling slab with the lowest
    scene index. Copy a CEILING for a ceiling: the copy carries its paint (M_paint_ceiling) and its `scene_index`,
    by which the web bake files it under 'ceiling' at any height. A copy of a wall would bake as a wall and hang
    over the room in the dollhouse; so would a plain box below 7.9 ft (the bay's ceiling at 7.600).
    `piece` = an EXISTING slab to be put there instead of a copy (`name` and `like` are not used): it keeps its
    name, its scene index and its material. This is the way to cut a slab back or to give a vault's plane a new
    pitch: reshape() can only stretch a piece along x, y and z, which moves a skewed edge off its neighbour (the
    central ceiling panel 4126) and thins a sloped slab.
    Names: put "ceiling" into a flat slab's name and "vault" into a sloped one's. check_holes.py checks the height
    of a shell surface named so ("soffit" and "infill" are checked less strictly, and "lining" not at all: that is
    a skylight well's), and bl/skylights.py finds the ceiling under a well by the word "ceiling".
    Returns the object."""
    dst = [(float(px), float(pz)) for px, pz in pts]
    under = [float(y)] * 4 if isinstance(y, (int, float)) else [float(v) for v in y]
    what = name if piece is None else piece.name
    if len(dst) != 4 or len(under) != 4:
        raise ValueError(f'{what}: slab() takes four plan corners (x, z) and one height or four (one for each corner)')

    def area(ps):                                        # signed area of a ring of plan points
        return sum(ps[k][0] * ps[(k + 1) % 4][1] - ps[(k + 1) % 4][0] * ps[k][1] for k in range(4)) / 2.0
    det = (dst[1][0] - dst[0][0]) * (dst[2][1] - dst[0][1]) - (dst[1][1] - dst[0][1]) * (dst[2][0] - dst[0][0])
    if abs(area(dst)) < 1e-6 or abs(det) < 1e-9:
        raise RuntimeError(f'{what}: the four corners {dst} enclose no area, or the first three lie on one line')
    gx = ((under[1] - under[0]) * (dst[2][1] - dst[0][1]) - (under[2] - under[0]) * (dst[1][1] - dst[0][1])) / det
    gz = ((under[2] - under[0]) * (dst[1][0] - dst[0][0]) - (under[1] - under[0]) * (dst[2][0] - dst[0][0])) / det
    off = under[0] + gx * (dst[3][0] - dst[0][0]) + gz * (dst[3][1] - dst[0][1]) - under[3]
    if abs(off) > 0.002:
        raise RuntimeError(f'{what}: the underside is not one plane (the fourth corner is {-off:+.3f} ft off the plane '
                           f'of the first three): build each plane as a slab of its own')
    src = piece if piece is not None else _slab_source(like)
    if src.type != 'MESH':
        raise RuntimeError(f'{src.name!r} is no mesh piece')
    w, mw = _world(src)                                  # read before anything is copied: a call that raises leaves nothing
    if len(w) != 8:
        raise RuntimeError(f'{src.name!r} is not a plain eight-corner piece (it has {len(w)} corners)')
    x, h, z = w[:, 0] / FT, w[:, 2] / FT, -w[:, 1] / FT
    posts = {}                                           # the piece's four upright edges: (lower corner, upper corner)
    for i in range(8):
        posts.setdefault((round(float(x[i]), 3), round(float(z[i]), 3)), []).append(i)
    if len(posts) != 4 or any(len(v) != 2 for v in posts.values()):
        raise RuntimeError(f'{src.name!r} has no four upright edges (a wedge, a sheared piece): it cannot be a slab')
    ob = piece if piece is not None else _copy(src, name)
    cx, cz = sum(p[0] for p in posts) / 4.0, sum(p[1] for p in posts) / 4.0
    ring = sorted(posts, key=lambda p: math.atan2(p[1] - cz, p[0] - cx))
    if (area(ring) > 0) != (area(dst) > 0):              # the same way round, so that no face turns inside out
        dst, under = dst[::-1], under[::-1]
    k0 = min(range(4), key=lambda k: sum((ring[i][0] - dst[(i + k) % 4][0]) ** 2 + (ring[i][1] - dst[(i + k) % 4][1]) ** 2
                                         for i in range(4)))                 # each corner goes to the nearest new one
    new = np.empty_like(w)
    for i, p in enumerate(ring):
        lo, hi = sorted(posts[p], key=lambda v: h[v])
        (px, pz), py = dst[(i + k0) % 4], under[(i + k0) % 4]
        new[lo] = (px * FT, -pz * FT, py * FT)
        new[hi] = (px * FT, -pz * FT, (py + t) * FT)
    _set_world(ob, new, mw)
    _outward(ob)
    _LOG['changed' if piece is not None else 'added'].append(ob.name)
    return ob


def reshape(ob, x0=None, x1=None, y0=None, y1=None, z0=None, z1=None):
    """Stretch an existing piece (a wall box, a baseboard, any mesh) onto a new plan box; a side left None stays
    where it is. The piece keeps its name, its index and the material of every face."""
    w, mw = _world(ob)
    for k, sgn, (a, b) in ((0, 1.0, (x0, x1)), (2, 1.0, (y0, y1)), (1, -1.0, (z0, z1))):
        v = sgn * w[:, k] / FT
        lo, hi = v.min(), v.max()
        a, b = (lo if a is None else a), (hi if b is None else b)
        w[:, k] = sgn * (a + (v - lo) / max(hi - lo, 1e-9) * (b - a)) * FT
    _set_world(ob, w, mw)
    _LOG['changed'].append(ob.name)
    return ob


def reseat(ob, W, u0, u1, y0=None, y1=None, a=None, b=None, n=None, paint=False):
    """Put an EXISTING plain wall piece on the stretch u0 .. u1 of the wall line W, with mitred ends where wanted:
    what wall() does for a new piece, done to a piece that survives in kind, so that it keeps its name, its scene
    index and its mesh (reshape() can only make a box). y0 / y1: None keeps the piece's own heights. `a` = (u on
    the low face, u on the high face) gives a mitred low end, `b` the same for the high end; `n` = (n0, n1) a piece
    that is not the wall's full thickness. A piece of this wall line keeps the material of each of its faces (its
    two wall faces, its ends, top and foot); a piece that comes from another line, or `paint` True, is painted by
    the wall's rule like a new piece. Returns the object.
        kit.reseat(ob, WS, 0.225, 15.085, a=(0.225, 1.554), b=(15.085, 13.756))     # the header over the bay's
                                                                    # mouth, cut to the two cants' inside faces"""
    w, _ = _world(ob)
    if len(w) != 8:
        raise RuntimeError(f'{ob.name!r} is not a plain box (it has {len(w)} corners)')
    y0 = float(w[:, 2].min() / FT) if y0 is None else y0
    y1 = float(w[:, 2].max() / FT) if y1 is None else y1
    n0, n1 = (W.lo, W.hi) if n is None else n
    a0, a1 = (u0, u0) if a is None else a
    b0, b1 = (u1, u1) if b is None else b
    mats = W.rule() if paint or _read(ob, W) is None else _inherit(ob, W)
    _seat(ob, W.quad(_Rec(y0, y1, n0, n1, a0, a1, b0, b1)), y0, y1)
    _paint(ob, W, mats)
    _LOG['changed'].append(ob.name)
    return ob


def take_out(obs):
    """Take pieces out of the build: each object is DELETED from the Blender scene. A shell piece's `scene_index`
    then has no object in this build; the concept scene's list is not touched, so no other index moves.
    log()['removed'] keeps (scene index, name) of each; the index is None for a copy of a piece (the piece itself
    may still stand) and for a part without one. Returns the names."""
    names = []
    for ob in list(obs):
        if ob is None:
            continue
        names.append(ob.name)
        _LOG['removed'].append((_index(ob), ob.name))
        bpy.data.objects.remove(ob, do_unlink=True)
    return names


def opening(ctx, W, u0, u1, y0, y1, label, colls=(SHELL,), slack=0.02):
    """Cut the hole u0 .. u1 (along the wall), y0 .. y1 through EVERY wall piece of the line W that it meets. Each
    piece is split into what is left of it: the solid before the hole, the solid after it, the wall below (when
    y0 is above the piece's foot) and the wall above; the piece itself keeps the first of these, the others are
    copies named "<piece> (<west / east / north / south / below / above> of <label>)". A piece that lies wholly in the
    hole is taken out. The wall's two faces keep the materials they had; the new faces in the hole are painted in a
    partition and stucco in an outer wall, as the shell paints its own reveals.
    `colls`: ('shell', 'exterior_shell') with slack 0.1 also cuts the shell's stucco skin on a street-facing wall
    (plain boxes that stand up to 0.09 outside the wall box).
    It raises when no wall piece at all stands on the line (wrong faces, or the wall is not built yet), and when a
    piece that is no plain box (a sloped top, a gable) stands in the hole: it could only be left standing there.
    A hole that is open already is left as it is and the lists come back empty.
    Returns {'cut': names of the pieces met, 'new': names of the copies, 'removed': names}."""
    u0, u1, y0, y1 = min(u0, u1), max(u0, u1), min(y0, y1), max(y0, y1)
    out = {'cut': [], 'new': [], 'removed': []}
    rv = W.reveal
    own = _pieces(W, colls, slack)
    if not own:
        raise RuntimeError(f'{label}: no wall piece stands on {W!r} (collections {tuple(colls)}): nothing to cut. '
                           f'Are the wall line\'s faces the pieces\' faces, and is the wall built?')
    _no_odd(W, u0, u1, y0, y1, f'{label}: the hole u {u0:.3f} .. {u1:.3f}, y {y0:.3f} .. {y1:.3f}', colls, slack)
    _HOLES.append((W, u0, u1, y0, y1, label))
    for ob, r in own:
        if r.end <= u0 + E or r.start >= u1 - E or r.y1 <= y0 + E or r.y0 >= y1 - E:
            continue
        if (r.start < u0 - SLIVER and max(r.a0, r.a1) > u0 + E) or (r.end > u1 + SLIVER and min(r.b0, r.b1) < u1 - E):
            raise RuntimeError(f'{label}: the hole {u0:.3f} .. {u1:.3f} ends inside the mitred end of {ob.name!r}')
        base, inh = _base(ob.name), _inherit(ob, W)
        parts = []
        if r.start < u0 - SLIVER:
            parts.append((f'{W.end_word("lo")} of', r.but(b0=u0, b1=u0), {'b': rv}))
        if r.end > u1 + SLIVER:
            parts.append((f'{W.end_word("hi")} of', r.but(a0=u1, a1=u1), {'a': rv}))
        mid = dict(a0=max(r.a0, u0), a1=max(r.a1, u0), b0=min(r.b0, u1), b1=min(r.b1, u1))
        if r.y1 > y1 + SLIVER:
            parts.append(('above', r.but(y0=y1, **mid), {'bottom': rv, 'a': rv, 'b': rv}))
        if r.y0 < y0 - SLIVER:
            parts.append(('below', r.but(y1=y0, **mid), {'top': rv, 'a': rv, 'b': rv}))
        if not parts:
            out['removed'] += take_out([ob])
            continue
        out['cut'].append(ob.name)
        made = [ob] + [_copy(ob, _free_name(f'{base} ({word} {label})')) for word, _, _ in parts[1:]]
        for piece, (word, rec, over) in zip(made, parts):
            _seat(piece, W.quad(rec), rec.y0, rec.y1)
            _paint(piece, W, dict(inh, **over))
        _LOG['changed'].append(ob.name)
        for piece in made[1:]:
            _LOG['added'].append(piece.name)
            out['new'].append(piece.name)
    return out


def fill(ctx, W, u0, u1, y0=0.0, y1=8.0, label='old opening', like=None, slack=0.02, colls=(SHELL,), over_holes=False):
    """Close an old hole: every part of the rectangle u0 .. u1, y0 .. y1 of the wall line W where no wall piece stands
    is filled with a new piece, a copy of the nearest piece of this wall (or of `like`), named "<piece> (closed
    <label>)". The copy is the wall's full thickness and takes that piece's two faces: paint inside and, on an outer
    wall, stucco outside. It butts on its neighbours, so no two faces lie in one another. A piece that is thinner
    than the wall inside the rectangle is an error: reshape it or take it out first; so is a piece that is no plain
    box (a sloped top, a gable): the new piece would stand through it.
    `colls` / `slack`: the collections read and the slack across the wall, as opening() takes them. To close a hole
    in the shell's stucco skin, give the SKIN's own line (its two faces) and colls=('exterior_shell',).
    fill() closes whatever is open in its rectangle, so give it your own stretch of a shared wall only. A rectangle
    that holds a hole opening() cut earlier in this build raises (it would close another area's opening);
    `over_holes` True closes it all the same. A hole cut by other code (the suite's windows) is not known here.
    Returns the new objects."""
    u0, u1, y0, y1 = min(u0, u1), max(u0, u1), min(y0, y1), max(y0, y1)
    if not over_holes:
        cut = [hl for HW, a, b, lo, hi, hl in _HOLES
               if _same_line(HW, W) and b > u0 + 0.01 and a < u1 - 0.01 and hi > y0 + 0.01 and lo < y1 - 0.01]
        if cut:
            raise RuntimeError(f'{label}: the rectangle u {u0:.3f} .. {u1:.3f}, y {y0:.3f} .. {y1:.3f} holds the '
                               f'hole(s) {sorted(set(cut))} cut in this build; fill() would close them. Fill your own '
                               f'stretch of the wall only (over_holes=True closes them all the same)')
    _no_odd(W, u0, u1, y0, y1, f'{label}: the rectangle u {u0:.3f} .. {u1:.3f}, y {y0:.3f} .. {y1:.3f}', colls, slack)
    own = _pieces(W, colls, slack)
    near = [(ob, r) for ob, r in own if r.end > u0 + E and r.start < u1 - E and r.y1 > y0 + E and r.y0 < y1 - E]
    thin = [ob.name for ob, r in near if r.n0 > W.lo + slack or r.n1 < W.hi - slack]
    if thin:
        raise RuntimeError(f'{label}: {thin} are thinner than the wall; reshape them or take them out before the fill')
    us = sorted({u0, u1} | {min(max(v, u0), u1) for _, r in near for v in (max(r.a0, r.a1), min(r.b0, r.b1))})
    ys = sorted({y0, y1} | {min(max(v, y0), y1) for _, r in near for v in (r.y0, r.y1)})
    us = [v for i, v in enumerate(us) if i == 0 or v - us[i - 1] > SLIVER]
    ys = [v for i, v in enumerate(ys) if i == 0 or v - ys[i - 1] > SLIVER]
    us[-1], ys[-1] = u1, y1

    def free(i, j):
        cu, cy = (us[i] + us[i + 1]) / 2.0, (ys[j] + ys[j + 1]) / 2.0
        return not any(max(r.a0, r.a1) < cu < min(r.b0, r.b1) and r.y0 < cy < r.y1 for _, r in near)
    cols = []                                            # per column of u: its free runs of rows
    for i in range(len(us) - 1):
        runs, j = [], 0
        while j < len(ys) - 1:
            if free(i, j):
                k = j
                while k + 1 < len(ys) - 1 and free(i, k + 1):
                    k += 1
                runs.append((j, k))
                j = k + 1
            else:
                j += 1
        cols.append(runs)
    rects, i = [], 0
    while i < len(cols):                                 # columns with the same free runs side by side are one piece
        k = i
        while k + 1 < len(cols) and cols[k + 1] == cols[i]:
            k += 1
        rects += [(us[i], us[k + 1], ys[j0], ys[j1 + 1]) for j0, j1 in cols[i]]
        i = k + 1
    full = [(ob, r) for ob, r in own if r.n0 <= W.lo + slack and r.n1 >= W.hi - slack]
    made = []
    for k, (a, b, lo, hi) in enumerate(rects):
        if like is not None:
            src = _wall_source(W, like)
        elif full:
            src = min(full, key=lambda p: (max(p[1].start - b, a - p[1].end, 0.0), -(p[1].y1 - p[1].y0)))[0]
        else:
            src = _wall_source(None, None)
        ob = _copy(src, _free_name(f'{_base(src.name)} (closed {label}' + (f' {k + 1})' if len(rects) > 1 else ')')))
        mats = W.rule()
        if _read(src, W) is not None:
            mats.update({k: v for k, v in _inherit(src, W).items() if k in ('lo', 'hi')})
        _seat(ob, W.quad(_Rec(lo, hi, W.lo, W.hi, a, a, b, b)), lo, hi)
        _paint(ob, W, mats)
        _LOG['added'].append(ob.name)
        made.append(ob)
    return made


def _uyn(ob, W):
    w, _ = _world(ob)
    u, n = W.un(w[:, 0] / FT, -w[:, 1] / FT)
    return u, w[:, 2] / FT, n


def clear(W, u0, u1, y0=-2.0, y1=20.0, reach=0.25, edge=0.12, pat=None, colls=(OPEN,), built=False):
    """Take out the old unit that stands in a hole: every mesh object of `colls` (default `openings`) whose box lies
    within the stretch u0 .. u1 of the wall W (`edge` beyond it at most: casings and stools reach past the jambs),
    between y0 and y1, and no further than `reach` off the wall's two faces. Give the OLD hole's own edges, and
    `pat` (a regular expression for the names) wherever something else stands close to the wall there. An old
    leaf that stands open into a room reaches further than `reach`: take it out by name,
    take_out(find(<pattern>, 'openings')).
    A part the kit built in this build (a door, a window unit, their hardware) is left standing, whoever built it:
    `built` True takes those too. Returns the names."""
    rx = re.compile(pat, re.I) if pat else None
    gone = []
    for ob in list(bpy.data.objects):
        if ob.type != 'MESH' or not len(ob.data.vertices) or not any(c.name in colls for c in ob.users_collection):
            continue
        if ob.get(KIT_TAG) and not built:
            continue
        if rx is not None and not rx.search(ob.name):
            continue
        u, y, n = _uyn(ob, W)
        if u.min() >= u0 - edge and u.max() <= u1 + edge and y.min() >= y0 - edge and y.max() <= y1 + edge \
                and n.min() >= W.lo - reach and n.max() <= W.hi + reach:
            gone.append(ob)
    return take_out(gone)


# ----------------------------------------------------------------------------------------------- baseboards
def _skirt_source(like=None):
    if like is not None and not isinstance(like, str):
        return like
    obs = [o for o in find(like or r'^\d+ Painted skirting — ', SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
    if not obs:
        raise RuntimeError('the shell has no baseboard piece to copy')
    return min(obs, key=lambda o: (o.get('scene_index') is None, o.get('scene_index') or 0, o.name))


def _solid(W, face, y, slack=0.02):
    """Stretches [(u0, u1), ...] of the wall line W that carry a wall piece at the height y on the face `face`. A
    piece whose foot or top lies at y counts (0.005): a joint between two pieces at that height is wall, not a hole."""
    spans = sorted((r.start, r.end) for _, r in _pieces(W) if r.y0 <= y + 0.005 and r.y1 >= y - 0.005
                   and (r.n0 <= W.lo + slack if face == 'lo' else r.n1 >= W.hi - slack))
    out = []
    for a, b in spans:
        if out and a <= out[-1][1] + 0.005:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def board(ctx, name, x0, x1, z0, z1, y=SKIRT_Y, like=None, block=False):
    """One plain baseboard piece on the plan box x0 .. x1, z0 .. z1: a copy of a shell baseboard (the house's white
    trim paint), named "Painted skirting — <name>". `block`: named "Plinth block — <name>" instead, for a stub
    shorter than BLOCK_MAX (0.18 ft) or one that turns an outside corner: bl/revisions.skirting_trim, which runs
    last, takes away a "skirting" that short or without a wall behind it and leaves a block alone."""
    ob = _copy(_skirt_source(like), (f'Plinth block — {name}' if block else f'Painted skirting — {name}'))
    _seat(ob, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y[0], y[1])
    _LOG['added'].append(ob.name)
    return ob


def baseboard(ctx, name, W, face, u0, u1, gaps='auto', stop=LINER, like=None, y=SKIRT_Y):
    """A baseboard run on the face `face` of the wall W from u0 to u1, in the house's section (y 0.025 .. 0.455,
    0.05 ft proud of the face, 0.002 let into it), as copies of a shell baseboard.
    `gaps` = 'auto': the run is broken wherever the wall has no piece at the floor (a door cut, a window down to
    the floor) and each board stops `stop` short of the hole's edge: 0.03 for a door of the door kit, whose liner
    stands there; give stop=0 at a unit that fills its hole (an outside door, a full-height window).
    `gaps` = [(a, b), ...]: the stretches to leave free, exactly as given; `gaps` = None: one unbroken board.
    At an inside corner let one run go to the corner and start the other SKIRT_PROUD (0.05) off it.
    Returns the boards. A piece shorter than BLOCK_MAX (0.18 ft) is named "Plinth block — ..." (see board()).
    With `gaps` = 'auto' the wall is read at the board's middle height (0.24), and a run that finds NO wall piece
    on that face raises: the wall line's faces are then not the pieces' faces (a wall given 5 in thick while its
    pieces are still 4.32 in, or the other face meant)."""
    side = W.face(face)
    u0, u1 = min(u0, u1), max(u0, u1)
    if gaps == 'auto':
        solid = _solid(W, side, (y[0] + y[1]) / 2.0)
        if not any(b > u0 + 0.02 and a < u1 - 0.02 for a, b in solid):
            raise RuntimeError(f'{name}: no wall piece reaches the {W.face_word(side)} face of {W!r} between '
                               f'{u0:.3f} and {u1:.3f}: no baseboard built (are the wall line\'s faces the pieces\' faces?)')
        gaps, t = [], u0
        for a, b in solid + [[u1, u1]]:
            if a > t + 0.02:
                gaps.append((t - (stop if t > u0 else 0.0), min(a, u1) + (stop if a < u1 else 0.0)))
            t = max(t, b)
            if t >= u1:
                break
    spans, t = [], u0
    for a, b in sorted(gaps or []):
        if a > t:
            spans.append((t, min(a, u1)))
        t = max(t, b)
    if t < u1:
        spans.append((t, u1))
    n0, n1 = (W.lo - SKIRT_PROUD, W.lo + SKIRT_SUNK) if side == 'lo' else (W.hi - SKIRT_SUNK, W.hi + SKIRT_PROUD)
    src, out = _skirt_source(like), []
    for k, (a, b) in enumerate(s for s in spans if s[1] - s[0] > 0.02):
        nm = name if k == 0 else f'{name} {k + 1}'
        ob = _copy(src, (f'Plinth block — {nm}' if b - a < BLOCK_MAX else f'Painted skirting — {nm}'))
        _seat(ob, W.quad(_Rec(y[0], y[1], n0, n1, a, a, b, b)), y[0], y[1])
        _LOG['added'].append(ob.name)
        out.append(ob)
    return out


def strip_baseboard(W, face, u0, u1, reach=0.09, across=0.12):
    """Take the baseboards off the stretch u0 .. u1 of the face `face` of the wall W: every shell piece named
    "skirting" or "baseboard" that stands on that face (the house's section and a room's own two-piece board alike).
    A board wholly inside the stretch is taken out; one that crosses an edge is cut back to the edge; one that runs
    across the whole stretch becomes two. Returns {'removed': names, 'cut': names, 'new': names}.
    Only a board that RUNS ALONG that face is touched. A board whose plan box is wider than `across` (0.12 ft)
    across the wall line is a board of a wall that crosses this one (the thickest board of the house is 0.08 ft
    through, the kit's 0.052) and is left alone, also where its end straddles the face's plane at the stretch's
    end (the hall's west wall board 3993 at the corner of the hall leg). So a stretch may start and end on a
    corner. `across=None` is the rule before this repair (no such test)."""
    side = W.face(face)
    u0, u1 = min(u0, u1), max(u0, u1)
    plane = W.at(side)
    out = {'removed': [], 'cut': [], 'new': []}
    for ob in list(bpy.data.objects):
        if ob.type != 'MESH' or len(ob.data.vertices) != 8 or not SKIRT.search(ob.name) \
                or not any(c.name == SHELL for c in ob.users_collection):
            continue
        r = _read(ob, W)
        if r is None or abs((r.n0 + r.n1) / 2.0 - plane) > reach or r.y0 > 1.0 or r.end <= u0 + E or r.start >= u1 - E:
            continue
        if across is not None and r.n1 - r.n0 > across:      # it runs along a wall that crosses this one: not ours
            continue
        if r.start >= u0 - SLIVER and r.end <= u1 + SLIVER:
            out['removed'] += take_out([ob])
            continue
        if r.start < u0 and r.end > u1:
            rest = _copy(ob, _free_name(f'{_base(ob.name)} (second part)'))
            _seat(rest, W.quad(r.but(a0=u1, a1=u1)), r.y0, r.y1)
            _LOG['added'].append(rest.name)
            out['new'].append(rest.name)
        keep = r.but(b0=u0, b1=u0) if r.start < u0 else r.but(a0=u1, a1=u1)
        _seat(ob, W.quad(keep), r.y0, r.y1)
        _LOG['changed'].append(ob.name)
        out['cut'].append(ob.name)
    return out


# ------------------------------------------------------------------------------------- parts in `openings`
def _nm(name, top):
    """The name of a part of the `openings` collection: with " (ceiling band)" at its end when the part reaches
    7 ft, so that check_holes.py's ceiling rays accept it (a ray that starts at 7.000 does meet a top face at
    7.000: tried). Blender 5.2 keeps 255 bytes of a name; a longer one is cut to NAME_MAX characters, the band's
    ending kept."""
    if top >= BAND_Y - E:
        return name[:NAME_MAX - len(BAND)] + BAND
    return name[:NAME_MAX]


def _part(ctx, W, name, u0, u1, y0, y1, n0, n1, mat, bevel=0.0):
    if abs(u1 - u0) < 1e-5 or abs(y1 - y0) < 1e-5 or abs(n1 - n0) < 1e-5:
        return None
    return W.box(ctx, _nm(name, max(y0, y1)), u0, u1, y0, y1, n0, n1, mat, OPEN, bevel)


def _quad_part(ctx, name, pts, y0, y1, mat, bevel=0.0):
    """A part of `openings` that is no box: the prism on the four plan corners `pts` [(x, z) x 4, in order round
    the outline] between y0 and y1 (a sill board with a mitred end). One object, its origin at its centre."""
    org = ft2bl(sum(p[0] for p in pts) / 4.0, (y0 + y1) / 2.0, sum(p[1] for p in pts) / 4.0)
    verts = [ft2bl(x, y, z) - org for y in (y0, y1) for x, z in pts]
    faces = [(0, 1, 2, 3), (4, 7, 6, 5)] + [(i, 4 + i, 4 + (i + 1) % 4, (i + 1) % 4) for i in range(4)]
    ob = ctx.mesh_object(_nm(name, max(y0, y1)), verts, faces, mat, OPEN)
    ob.location = org
    _outward(ob)
    if bevel > 0:
        ctx.add_bevel(ob, bevel, 2)
    return _mark(ob)


def _profile_part(ctx, W, name, u0, u1, prof, mat, bevel=0.0):
    """A part of `openings` with one section all along the wall W: the prism on the outline `prof` [(n, y), ..:
    across the wall and up, in order round the section] from u0 to u1. One object, its origin at its centre."""
    k = len(prof)
    pts = [(*W.xz(u, n), y) for u in (u0, u1) for n, y in prof]
    org = ft2bl(sum(p[0] for p in pts) / len(pts), sum(p[2] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    verts = [ft2bl(x, y, z) - org for x, z, y in pts]
    faces = [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + \
            [(i, k + i, k + (i + 1) % k, (i + 1) % k) for i in range(k)]
    ob = ctx.mesh_object(_nm(name, max(y for _, y in prof)), verts, faces, mat, OPEN)
    ob.location = org
    _outward(ob)
    if bevel > 0:
        ctx.add_bevel(ob, bevel, 2)
        try:                                             # a shallow break of the section stays a crisp line
            ob.data.set_sharp_from_angle(angle=math.radians(8))
        except Exception:
            pass
    return _mark(ob)


def sill_metal():
    """The anodised aluminium of `Garage side door threshold` (DOOR_SILL['metal'])."""
    from ..zones import hall_entry_garage_lib as HL
    key, colour, kw = DOOR_SILL['metal']
    return HL.principled(key, colour, **kw)


def _door_sill(ctx, W, tag, u0, u1, y0, top, n_room, n_stop, n_out, threshold, sill):
    """The foot of an outside door's frame between u0 and u1 (along the wall W), from the room face n_room to the
    outer face n_out (across the wall): `top` = the threshold's top, y0 = the opening's foot.
    `sill` None (as every door was until ruling C): the `threshold` (its material; None: nothing) runs through the
    whole thickness. `sill` given (True: sill_metal(); or a material / a key of bl/materials.py): the threshold ends
    at n_stop, the line of the CLOSED leaf's outer face (the stop line), and from there an outside sill "<tag>
    outside sill" lies on the rest of the thickness: its top level with the threshold's as far as the wall's outer
    face (frame members stand on it), then falling DOOR_SILL['fall'] over a nose of DOOR_SILL['nose'] past that
    face; its underside DOOR_SILL['under'] below the foot (0.002 under the threshold's). Returns the sill or None."""
    if not sill:
        if threshold:
            _part(ctx, W, f'{tag} threshold', u0, u1, y0 - 0.01, top, n_room, n_out, threshold, 0.006)
        return None
    if threshold:
        _part(ctx, W, f'{tag} threshold', u0, u1, y0 - 0.01, top, n_room, n_stop, threshold, 0.006)
    q = DOOR_SILL
    s = 1.0 if n_out > n_room else -1.0
    under = y0 - q['under']
    prof = [(n_stop, under), (n_stop, top), (n_out, top), (n_out + s * q['nose'], top - q['fall']),
            (n_out + s * q['nose'], under)]
    return _profile_part(ctx, W, f'{tag} outside sill', u0, u1, prof, sill_metal() if sill is True else sill, q['bevel'])


def _cyl(ctx, name, p0, p1, r, mat='black_metal', verts=24):
    """A capped cylinder between two plan-feet points (x, y, z), in `openings`."""
    a, b = ft2bl(*p0), ft2bl(*p1)
    d = b - a
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r * FT, radius2=r * FT, depth=d.length)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    try:
        me.set_sharp_from_angle(angle=math.radians(40))
    except Exception:
        pass
    me.materials.append(ctx.mat(mat))
    ob = bpy.data.objects.new(_nm(name, max(p0[1], p1[1]) + r), me)
    ob.location = (a + b) / 2
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    ctx.coll(OPEN).objects.link(ob)
    return _mark(ob)


# ---------------------------------------------------------------------------------------------------- doors
def _leaf(name, pivot, along0, through0, w, deg, y, t, u0, v0):
    """A leaf that turns about the upright axis at `pivot` (x, z). `along0` = unit vector on the plan from the hinge
    edge to the free edge of the CLOSED leaf, `through0` = from its swing-side face into the wall; the leaf's
    hinge-edge / swing-face corner stands u0 along and v0 through from the axis. Returns the dict the suite's leaves
    use (revision_spec._suite_swing_leaf): `pivot`, `along`, `through` at `deg`, `corner`, `rot` (radians about +y,
    for ctx.box_c), `center`, `size` (width, height, thickness), `aabb` (x0, x1, y0, y1, z0, z1), `staged` (x0, x1,
    z0, z1), and the closed leaf's frame `corner0`, `along0`, `through0`."""
    px, pz = pivot
    s = 1.0 if (-along0[1] * -through0[0] + along0[0] * -through0[1]) > 0 else -1.0      # it opens toward -through0
    a = s * math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)

    def turn(v):
        return (v[0] * ca - v[1] * sa, v[0] * sa + v[1] * ca)
    along, through = turn(along0), turn(through0)

    def at(u, v):
        return px + along[0] * (u0 + u) + through[0] * (v0 + v), pz + along[1] * (u0 + u) + through[1] * (v0 + v)
    cx, cz = at(w / 2.0, t / 2.0)
    cs = [at(u, v) for u in (0.0, w) for v in (0.0, t)]
    xs, zs = [c[0] for c in cs], [c[1] for c in cs]
    return {'name': name, 'pivot': (px, pz), 'corner': at(0.0, 0.0), 'along': along, 'through': through,
            'rot': math.atan2(-along[1], along[0]), 'center': (cx, (y[0] + y[1]) / 2.0, cz), 'size': (w, y[1] - y[0], t),
            'aabb': (min(xs), max(xs), y[0], y[1], min(zs), max(zs)), 'staged': (min(xs), max(xs), min(zs), max(zs)),
            'free_edge': (at(w, 0.0), at(w, t)), 'deg': deg, 'along0': along0, 'through0': through0,
            'corner0': (px + along0[0] * u0 + through0[0] * v0, pz + along0[1] * u0 + through0[1] * v0)}


def swing_leaf(W, cut, hinge, face, deg=90.0, y=(0.02, 6.60), proud=LINER_PROUD, name='door leaf'):
    """The staged leaf of an INTERIOR door of the house's door kit, without building it (Part 6, section 1.1, rule
    4). `cut` = the wall cut (the leaf's nominal width) along the wall W; `hinge` = the jamb it hangs on; `face` = the
    wall face it hangs on and swings out from; `proud` = how far the liners stand off that face (0.035 plain, 0.085
    tiled). The leaf is 0.08 shorter than the cut and 0.115 thick; open 90 degrees it stands 0.047 .. 0.162 inside
    the hinge-side edge of the cut and starts 0.052 off a plain face, 0.102 off a tiled one. Returns the leaf dict
    (see _leaf): ['staged'] is its plan box (x0, x1, z0, z1)."""
    c0, c1 = min(cut), max(cut)
    hinge, side = W.end(hinge), W.face(face)
    up = (c0 + LINER + HINGE_GAP / 2.0) if hinge == 'lo' else (c1 - LINER - HINGE_GAP / 2.0)
    np_ = (W.lo - proud - HINGE_PIN) if side == 'lo' else (W.hi + proud + HINGE_PIN)
    sa, sn = (1.0 if hinge == 'lo' else -1.0), (1.0 if side == 'lo' else -1.0)
    along0 = (W.U[0] * sa, W.U[1] * sa)
    through0 = (W.N[0] * sn, W.N[1] * sn)
    return _leaf(name, W.xz(up, np_), along0, through0, (c1 - c0) - 2 * LINER - 2 * HINGE_GAP, deg, y, LEAF_T,
                 HINGE_GAP / 2.0, HINGE_PIN)


def unit_leaf(W, hinge_u, hinge, w, t, deg=90.0, y=(0.02, 6.667), set_back=0.0, name='door leaf'):
    """The staged leaf of an OUTSIDE door in its drawn frame (Part 6 rule 2), without building it: it turns about
    the frame's inner edge at `hinge_u` (along the wall W) on the wall's room face, or `set_back` inside that face
    (the front door stands 1 in inside it); closed it fills the frame's opening of width `w` from there, `t` thick
    into the wall; it swings into the room. `hinge` = the jamb it hangs on. Returns the leaf dict (see _leaf)."""
    hinge, side = W.end(hinge), W.room
    sa, sn = (1.0 if hinge == 'lo' else -1.0), (1.0 if side == 'lo' else -1.0)
    return _leaf(name, W.xz(hinge_u, W.at(side) + sn * set_back), (W.U[0] * sa, W.U[1] * sa), (W.N[0] * sn, W.N[1] * sn),
                 w, deg, y, t, 0.0, 0.0)


def _fbox(ctx, name, leaf, u0, u1, y0, y1, v0, v1, mat, bevel=0.0, opened=False):
    """A box in a leaf's frame: u along it from the hinge edge, v through it from the swing-side face. Default: the
    CLOSED leaf's frame (the door frame's); `opened`: the staged leaf's."""
    (ox, oz), (ax, az), (tx, tz) = (leaf['corner'], leaf['along'], leaf['through']) if opened else \
        (leaf['corner0'], leaf['along0'], leaf['through0'])
    cu, cv = (u0 + u1) / 2.0, (v0 + v1) / 2.0
    c = (ox + ax * cu + tx * cv, (y0 + y1) / 2.0, oz + az * cu + tz * cv)
    nm = _nm(name, max(y0, y1))
    if abs(ax) > 0.9999:
        return _mark(ctx.box(nm, c[0] - abs(u1 - u0) / 2, c[0] + abs(u1 - u0) / 2, min(y0, y1), max(y0, y1),
                             c[2] - abs(v1 - v0) / 2, c[2] + abs(v1 - v0) / 2, mat, OPEN, bevel, 2))
    if abs(az) > 0.9999:
        return _mark(ctx.box(nm, c[0] - abs(v1 - v0) / 2, c[0] + abs(v1 - v0) / 2, min(y0, y1), max(y0, y1),
                             c[2] - abs(u1 - u0) / 2, c[2] + abs(u1 - u0) / 2, mat, OPEN, bevel, 2))
    return _mark(ctx.box_c(nm, c, (abs(u1 - u0), abs(y1 - y0), abs(v1 - v0)), math.atan2(-az, ax), mat, OPEN, bevel, 2))


def _pt(leaf):
    (ox, oz), (ax, az), (tx, tz) = leaf['corner'], leaf['along'], leaf['through']

    def pt(u, y, v):                 # u along the staged leaf from its hinge edge, v through it from its swing-side face
        return (ox + ax * u + tx * v, y, oz + az * u + tz * v)
    return pt


def hinges(ctx, tag, leaf, jamb=True, gap=HINGE_GAP):
    """Three black butt hinges on a leaf's pin axis: 1/2 in barrels 3 1/2 in high with ball tips, a plate on the
    leaf's hinge edge and (`jamb`) one on the jamb liner. Their heights: 0.73 above the leaf's foot, 0.75 below its
    top, and half way (0.75 / 3.30 / 5.85 on a 6'-8" door, as the house has them)."""
    px, pz = leaf['pivot']
    pt = _pt(leaf)
    y0, y1 = leaf['aabb'][2], leaf['aabb'][3]
    r, hh, pw, pt_t = 0.021, 0.146, 0.09, 0.005
    lo, hi = y0 + 0.73, y1 - 0.75
    for i, yh in enumerate((lo, (lo + hi) / 2.0, hi)):
        _cyl(ctx, f'{tag} hinge {i}', (px, yh - hh, pz), (px, yh + hh, pz), r, 'black_metal', 20)
        for k, ya in enumerate((yh - hh - 0.02, yh + hh)):
            _cyl(ctx, f'{tag} hinge {i} tip {k}', (px, ya, pz), (px, ya + 0.02, pz), r * 0.7, 'black_metal', 16)
        _mark(ctx.box_c(f'{tag} hinge {i} plate leaf', pt(-pt_t / 2 + 0.001, yh, 0.004 + pw / 2), (pt_t, 2 * hh, pw),
                        leaf['rot'], 'black_metal', OPEN))
        if jamb:
            _fbox(ctx, f'{tag} hinge {i} plate jamb', leaf, -gap - 0.001, -gap + 0.004, yh - hh, yh + hh, 0.004, 0.004 + pw,
                  'black_metal')


def levers(ctx, tag, leaf, lever=LEVER, floor=0.0, faces=('swing side', 'far side')):
    """A black lever handle on each face of a leaf (rose, neck, a bar that points to the hinge): `lever` = (inset
    from the free edge, height above `floor`)."""
    pt = _pt(leaf)
    w, _, th = leaf['size']
    ul, yl = w - lever[0], floor + lever[1]
    for side in faces:
        v0, sg = (0.0, -1.0) if side == 'swing side' else (th, 1.0)
        _cyl(ctx, f'{tag} lever {side} rose', pt(ul, yl, v0), pt(ul, yl, v0 + sg * 0.02), 0.085, 'black_metal', 32)
        _cyl(ctx, f'{tag} lever {side} neck', pt(ul, yl, v0), pt(ul, yl, v0 + sg * 0.17), 0.03, 'black_metal', 20)
        _cyl(ctx, f'{tag} lever {side} bar', pt(ul + 0.02, yl, v0 + sg * 0.15), pt(ul - 0.38, yl, v0 + sg * 0.15), 0.024,
             'black_metal', 20)


def hinged_door(ctx, name, W, cut, hinge, face, deg=90.0, head=DOOR_HEAD, tiled=None, proud=None, leaf_y=None,
                saddle=None, floor=0.0, lever=LEVER):
    """A hinged interior door of the house's kit in the wall cut `cut` = (u0, u1) of the wall W (the cut is the leaf's
    nominal width; cut the wall with opening() first): painted jamb liners 0.03 either side of each cut edge and a
    head trim, through the wall and proud of both faces (the house's casing); stop beads; a flush white slab leaf
    1 3/8 in thick hung on the jamb `hinge` at the face `face`, swinging out from that face and staged open at
    `deg` (90; the laundry closet's 45); three black hinges; a lever on each face; latch and strike.
    `tiled` = the face (or 'both') that carries tile: the liners stand 0.085 proud of it, not 0.035; or give
    `proud` = (off the low face, off the high face). `leaf_y` = (foot, top) of the leaf, default 0.02 above the
    floor to 0.07 under the head. `saddle` = the top of an oak saddle across the cut (a bath door: 0.04), with the
    leaf's foot 0.015 above it unless `leaf_y` says otherwise.
    The kit does not look at the floors: `saddle` and `leaf_y` are the caller's, and the open leaf must clear the
    finished floor of the room it swings over. The shared and the primary bath's tile lie at 0.028 (saddle 0.04,
    leaf foot 0.045); the Bedroom 3 bath's stone at 0.098, so D05 takes a saddle near 0.11 and a leaf foot near
    0.115; with the defaults (foot 0.02) that leaf would stand in the stone.
    Objects are named "<name> door ..."; the leaf is "<name> door leaf". Returns {'cut', 'head', 'hinge', 'face',
    'deg', 'leaf' (x0, x1, y0, y1, z0, z1), 'staged' (x0, x1, z0, z1), 'free_edge'}."""
    c0, c1 = min(cut), max(cut)
    hinge, side = W.end(hinge), W.face(face)
    p = {'lo': LINER_PROUD, 'hi': LINER_PROUD}
    if tiled is not None:
        for f in (('lo', 'hi') if tiled == 'both' else (W.face(tiled),)):
            p[f] = TILE_PROUD
    if proud is not None:
        p['lo'], p['hi'] = proud
    n0, n1 = W.lo - p['lo'], W.hi + p['hi']
    tag = f'{name} door'
    lo_w, hi_w = W.end_word('lo'), W.end_word('hi')
    _part(ctx, W, f'{tag} jamb {lo_w}', c0 - LINER, c0 + LINER, floor, head - HEAD_TRIM[0], n0, n1, 'paint_trim')
    _part(ctx, W, f'{tag} jamb {hi_w}', c1 - LINER, c1 + LINER, floor, head - HEAD_TRIM[0], n0, n1, 'paint_trim')
    _part(ctx, W, f'{tag} head trim', c0 - LINER, c1 + LINER, head - HEAD_TRIM[0], head + HEAD_TRIM[1], n0, n1, 'paint_trim')
    if saddle is not None:
        _part(ctx, W, f'{tag} saddle', c0 + LINER, c1 - LINER, floor - 0.005, saddle, n0, n1, 'white_oak_veneer', 0.012)
    if leaf_y is None:
        leaf_y = ((saddle + 0.015) if saddle is not None else floor + LEAF_GAP[0], head - LEAF_GAP[1])
    leaf = swing_leaf(W, (c0, c1), hinge, side, deg, leaf_y, p[side], f'{tag} leaf')
    _mark(ctx.box_c(leaf['name'], leaf['center'], leaf['size'], leaf['rot'], 'door_slab', OPEN, bevel=0.006, segments=2))
    hinges(ctx, tag, leaf)
    levers(ctx, tag, leaf, lever, floor)
    w, _, th = leaf['size']
    gap, yl = HINGE_GAP, floor + lever[1]
    pt = _pt(leaf)
    # the latch in the leaf's free edge, its strike on the latch jamb's liner with the dark mortise behind the lip
    _mark(ctx.box_c(f'{tag} latch plate', pt(w + 0.0005, yl, th / 2), (0.004, 0.19, 0.08), leaf['rot'], 'black_metal',
                    OPEN))
    _mark(ctx.box_c(f'{tag} latch bolt', pt(w + 0.014, yl, th / 2), (0.03, 0.055, 0.04), leaf['rot'], 'black_metal', OPEN,
                    bevel=0.004, segments=2))
    _fbox(ctx, f'{tag} strike plate', leaf, w + gap - 0.004, w + gap + 0.001, yl - 0.1, yl + 0.1, th / 2 - 0.05, th / 2 + 0.05,
          'black_metal')
    _fbox(ctx, f'{tag} strike mortise', leaf, w + gap - 0.0045, w + gap + 0.001, yl - 0.045, yl + 0.045, th / 2 - 0.022,
          th / 2 + 0.022, 'paint_black')
    # stop beads behind the closed leaf (both jambs and the head)
    s0, s1, sw, top = th + 0.004, th + 0.045, 0.03, head - HEAD_TRIM[0]
    _fbox(ctx, f'{tag} stop hinge jamb', leaf, -gap, -gap + sw, floor, top - sw, s0, s1, 'paint_trim')
    _fbox(ctx, f'{tag} stop latch jamb', leaf, w + gap - sw, w + gap, floor, top - sw, s0, s1, 'paint_trim')
    _fbox(ctx, f'{tag} stop head', leaf, -gap, w + gap, top - sw, top, s0, s1, 'paint_trim')
    return {'cut': (c0, c1), 'head': head, 'hinge': W.end_word(hinge), 'face': W.face_word(side), 'deg': deg,
            'leaf': tuple(round(v, 4) for v in leaf['aabb']), 'staged': tuple(round(v, 4) for v in leaf['staged']),
            'free_edge': leaf['free_edge']}


def bypass_doors(ctx, name, W, cut, panels, room, head=DOOR_HEAD, panel_y=PANEL_Y, panel_t=PANEL_T, track=PANEL_TRACK):
    """Two bypass panels INSIDE the wall's thickness in the wall cut `cut` of the wall W (cut the wall with opening()
    first). `panels` = {'lo': (u0, u1), 'hi': (u0, u1)}: where the panel on the track nearer the wall's low face and
    the one nearer its high face stand (the keys may be compass words). `room` = the face that looks into the room
    (the other looks into the closet): the pulls are on it.
    Built: painted jamb liners and a head trim in two halves with the black top track between them over the whole
    cut; two flush white panels (0.081 thick, their centre planes 0.055 either side of the wall's centre line);
    a flush pull on the room face of the front panel, by its leading edge, and one on the rear panel only where
    PULL_MIN (0.30 ft) of it or more is in view beside the front panel (with both panels parked at one side the
    strip is narrower, and a second pull there would read as a double handle); a floor guide under the panels' lap.
    Objects are named "<name> door ..."; the panels "<name> sliding panel <face>". Returns {'cut', 'head',
    'panels': {face word: (x0, x1, y0, y1, z0, z1)}}."""
    c0, c1 = min(cut), max(cut)
    rm = W.face(room)
    pan = {W.face(k): (min(v), max(v)) for k, v in panels.items()}
    if set(pan) != {'lo', 'hi'}:
        raise ValueError('panels: one panel on each track, {"lo": (u0, u1), "hi": (u0, u1)}')
    wc, p = W.c, LINER_PROUD
    slot = track + panel_t / 2.0 + 0.012
    if slot > W.t / 2.0 - 0.02:
        raise ValueError(f'{name}: the two panels need {2 * slot:.3f} ft of wall, the wall is {W.t:.3f} thick')
    n0, n1 = W.lo - p, W.hi + p
    tag = f'{name} door'
    top = head - HEAD_TRIM[0]
    _part(ctx, W, f'{tag} jamb {W.end_word("lo")}', c0 - LINER, c0 + LINER, 0.0, top, n0, n1, 'paint_trim')
    _part(ctx, W, f'{tag} jamb {W.end_word("hi")}', c1 - LINER, c1 + LINER, 0.0, top, n0, n1, 'paint_trim')
    _part(ctx, W, f'{tag} head trim ({W.face_word("lo")} half)', c0 - LINER, c1 + LINER, top, head + HEAD_TRIM[1], n0, wc - slot,
          'paint_trim')
    _part(ctx, W, f'{tag} head trim ({W.face_word("hi")} half)', c0 - LINER, c1 + LINER, top, head + HEAD_TRIM[1], wc + slot, n1,
          'paint_trim')
    _part(ctx, W, f'{tag} top track', c0, c1, panel_y[1], head + 0.03, wc - slot, wc + slot, 'black_metal')
    out = {}
    rs = -1.0 if rm == 'lo' else 1.0                       # from the wall's centre line toward the room
    front, rear = pan[rm], pan['hi' if rm == 'lo' else 'lo']
    parked_lo = (front[0] + front[1] + rear[0] + rear[1]) / 4.0 < (c0 + c1) / 2.0
    for side, (a, b) in sorted(pan.items()):
        nc = wc - track if side == 'lo' else wc + track
        _part(ctx, W, f'{name} sliding panel {W.face_word(side)}', a, b, panel_y[0], panel_y[1], nc - panel_t / 2.0,
              nc + panel_t / 2.0, 'door_slab', 0.006)
        x, z = [W.xz(u, n)[0] for u in (a, b) for n in (nc - panel_t / 2, nc + panel_t / 2)], \
               [W.xz(u, n)[1] for u in (a, b) for n in (nc - panel_t / 2, nc + panel_t / 2)]
        out[W.face_word(side)] = (round(min(x), 4), round(max(x), 4), panel_y[0], panel_y[1], round(min(z), 4), round(max(z), 4))
        nf = nc + rs * panel_t / 2.0                       # the panel's face toward the room
        if side == rm:                                      # the front panel: by its leading edge
            uc = (b - 0.08) if parked_lo else (a + 0.08)
        else:                                               # the rear panel: where the front one leaves it in view
            free = [(max(a, c0 + LINER), min(b, front[0])), (max(a, front[1]), min(b, c1 - LINER))]
            fa, fb = max(free, key=lambda s: s[1] - s[0])
            uc = (fa + fb) / 2.0 if fb - fa >= PULL_MIN else None      # a narrow strip beside the front panel's own
            #                                                            pull would read as a double handle
        if uc is not None:
            _part(ctx, W, f'{tag} flush pull ({W.face_word(side)} panel)', uc - 0.045, uc + 0.045, 2.95, 3.55,
                  nf + rs * 0.0025, nf - rs * 0.012, 'black_metal')
            _part(ctx, W, f'{tag} flush pull cup ({W.face_word(side)} panel)', uc - 0.022, uc + 0.022, 3.0, 3.5,
                  nf + rs * 0.004, nf - rs * 0.012, 'paint_black')
    la, lb = max(front[0], rear[0]), min(front[1], rear[1])
    gu = (la + lb) / 2.0 if lb > la else (c0 + c1) / 2.0
    _part(ctx, W, f'{tag} floor guide plate', gu - 0.09, gu + 0.09, 0.0, 0.012, wc - 0.075, wc + 0.075, 'black_metal')
    _part(ctx, W, f'{tag} floor guide fin', gu - 0.07, gu + 0.07, 0.0, 0.07, wc - 0.009, wc + 0.009, 'black_metal')
    return {'cut': (c0, c1), 'head': head, 'panels': out}


def outside_door(ctx, name, W, frame, y, hinge, deg=90.0, member=SASH, leaf_t=0.125, set_back=0.0, lever=(0.25, 3.0),
                 skin=0.0, threshold='white_oak_veneer', leaf_mat='window_white', leaf_foot=0.02, build_leaf=True,
                 sill=None):
    """A blank outside door in its drawn frame ("2868 DOOR": D14, D20). `frame` = the wall opening along the outer
    wall W = the frame's outer edge, `y` = (foot, head) of it (cut the wall with opening() first).
    Built: a white frame of two jambs and a head, each `member` wide (2 in), through the wall's thickness (and
    `skin` further out, for a wall that carries the stucco skin); a low threshold across the opening
    (`threshold` = its material, None for none); a flush white slab leaf `leaf_t` thick that fills the frame's
    opening, hung on the jamb `hinge` on the wall's room face, swinging into the room, staged at `deg`; three hinges;
    a lever on each face. `build_leaf` False builds the frame alone and returns the leaf's box all the same.
    `sill` (default None: the threshold runs through the wall's whole thickness; True or a material: ruling C of
    Part 0 section 0.8, D14): the threshold ends under the closed leaf, on the line of its outer face, and the
    rest of the thickness carries the aluminium "<name> door outside sill" with its nose past the wall's outer
    face (see _door_sill).
    Objects are named "<name> door ..."; the leaf "<name> door leaf". Returns {'frame', 'y', 'leaf', 'staged'}."""
    f0, f1 = min(frame), max(frame)
    y0, y1 = y
    hinge = W.end(hinge)
    out_n = (W.lo - skin, W.hi) if W.outside == 'lo' else (W.lo, W.hi + skin)
    tag = f'{name} door'
    white = 'window_white'
    _part(ctx, W, f'{tag} frame jamb {W.end_word("lo")}', f0, f0 + member, y0, y1 - member, out_n[0], out_n[1], white)
    _part(ctx, W, f'{tag} frame jamb {W.end_word("hi")}', f1 - member, f1, y0, y1 - member, out_n[0], out_n[1], white)
    _part(ctx, W, f'{tag} frame head', f0, f1, y1 - member, y1, out_n[0], out_n[1], white)
    n_room, n_far, into = (out_n[1], out_n[0], -1.0) if W.outside == 'lo' else (out_n[0], out_n[1], 1.0)
    _door_sill(ctx, W, tag, f0 + member, f1 - member, y0, y0 + 0.018, n_room, n_room + into * (set_back + leaf_t), n_far,
               threshold, sill)
    leaf = unit_leaf(W, (f0 + member) if hinge == 'lo' else (f1 - member), hinge, (f1 - f0) - 2 * member, leaf_t, deg,
                     (y0 + leaf_foot, y1 - member), set_back, f'{tag} leaf')
    if build_leaf:
        _mark(ctx.box_c(leaf['name'], leaf['center'], leaf['size'], leaf['rot'], leaf_mat, OPEN, bevel=0.006, segments=2))
        hinges(ctx, tag, leaf, jamb=False)
        levers(ctx, tag, leaf, lever, y0)
    return {'frame': (f0, f1), 'y': (y0, y1), 'leaf': tuple(round(v, 4) for v in leaf['aabb']),
            'staged': tuple(round(v, 4) for v in leaf['staged']), 'leaf dict': leaf}


def front_door_frame(ctx, name, W, frame, head, leaf, sidelite=None, sidelite_id='W24', hinge='hi', leaf_h=7.0,
                     leaf_t=0.146, set_back=FRAME, deg=90.0, skin=0.0, threshold='white_oak_veneer', sill=None):
    """What the front door needs of the kit (D01, "3070 DOOR +1070 SIDELITE"): the white frame of the unit in the
    wall opening `frame` (along the entry wall W) up to `head`, with the leaf's opening `leaf` = (u0, u1) and, beside
    it, the sidelite's opening `sidelite` = (u0, u1). The LEAF IS NOT BUILT here (the walnut slab is the south
    area's); its box comes back.
    Built: the frame's jambs between the wall and the nearest opening, the post between sidelite and leaf, the head
    over both (from `leaf_h` to `head`), all through the wall; in the sidelite a 1/2 in stop at the sides and the
    top, a 1 1/4 in bottom rail and one pane of clear glass named "<sidelite_id> glass"; a low threshold under the
    whole frame (`threshold` = its material; its top is at 0.018 and the jambs, the post and the sidelite's bottom
    rail stand on it; None: no threshold, they stand on the floor).
    `sill` (default None: the threshold runs through the wall's whole thickness; True or a material: ruling C of
    Part 0 section 0.8, D01): the threshold ends under the closed leaf, on the line of its outer face, and the
    rest of the thickness carries the aluminium "<name> door outside sill" under door and sidelite together,
    its top level with the threshold's under the frame and its nose past the wall's outer face (see _door_sill).
    Returns {'leaf': the leaf dict (see _leaf) for the jamb `hinge`, hung `set_back` inside the wall's room
    face and staged at `deg`, 'staged': its plan box, 'glass': the pane's box along the wall (u0, u1, y0, y1)}."""
    f0, f1 = min(frame), max(frame)
    l0, l1 = min(leaf), max(leaf)
    n0, n1 = (W.lo - skin, W.hi) if W.outside == 'lo' else (W.lo, W.hi + skin)
    tag, white = f'{name} door', 'window_white'
    edges = sorted([l0, l1] + (list(sidelite) if sidelite else []))
    # the threshold lies under the WHOLE frame (V19-SOUTH-28), top at 0.018; jambs, post and the sidelite's bottom
    # rail stand on it (without a threshold they stand on the floor)
    foot = 0.018 if threshold else 0.0
    n_room, n_far, into = (n1, n0, -1.0) if W.outside == 'lo' else (n0, n1, 1.0)
    _door_sill(ctx, W, tag, f0, f1, 0.0, foot, n_room, n_room + into * (set_back + leaf_t), n_far, threshold, sill)
    _part(ctx, W, f'{tag} frame jamb {W.end_word("lo")}', f0, edges[0], foot, leaf_h, n0, n1, white)
    _part(ctx, W, f'{tag} frame jamb {W.end_word("hi")}', edges[-1], f1, foot, leaf_h, n0, n1, white)
    _part(ctx, W, f'{tag} frame head', f0, f1, leaf_h, head, n0, n1, white)
    out = {}
    if sidelite:
        s0, s1 = min(sidelite), max(sidelite)
        _part(ctx, W, f'{tag} frame post', min(s1, l1), max(s0, l0), foot, leaf_h, n0, n1, white)
        st, rail, c = 0.5 / 12.0, 1.25 / 12.0, W.c
        q0, q1 = c - SASH_T / 2.0, c + SASH_T / 2.0
        sl = f'{name} sidelite'
        _part(ctx, W, f'{sl} stop {W.end_word("lo")}', s0, s0 + st, rail, leaf_h - st, q0, q1, white)
        _part(ctx, W, f'{sl} stop {W.end_word("hi")}', s1 - st, s1, rail, leaf_h - st, q0, q1, white)
        _part(ctx, W, f'{sl} stop head', s0, s1, leaf_h - st, leaf_h - 0.002, q0, q1, white)
        _part(ctx, W, f'{sl} bottom rail', s0, s1, foot, rail, q0, q1, white)
        g = _part(ctx, W, pane_name(sidelite_id), s0 + st - LET, s1 - st + LET, rail - LET, leaf_h - st + LET,
                  c - GLASS_T / 2.0, c + GLASS_T / 2.0, 'glass_clear')
        g.visible_shadow = True
        out['glass'] = (s0 + st, s1 - st, rail, leaf_h - st)
    hinge = W.end(hinge)
    lf = unit_leaf(W, l0 if hinge == 'lo' else l1, hinge, l1 - l0, leaf_t, deg, (0.0, leaf_h), set_back, f'{tag} leaf')
    out.update(leaf=lf, staged=tuple(round(v, 4) for v in lf['staged']))
    return out


# -------------------------------------------------------------------------------------------------- windows
def pane_name(wid, pane=None):
    """The object name of a pane: "<id> glass", or "<id> glass <pane>" when the unit has several panes. (A pane
    that reaches 7 ft carries " (ceiling band)" after it, like every part: find one with find_pane().)"""
    return f'{wid} glass' if not pane else f'{wid} glass {pane}'


def find_pane(wid, pane=None):
    """The pane object of that name, with or without the ceiling band's suffix; None when there is none."""
    rx = re.compile('^' + re.escape(pane_name(wid, pane)) + r'( \(ceiling band\))?$')
    return next((ob for ob in bpy.data.objects if rx.match(ob.name)), None)


def grid_panes():
    """{name of the grid bars' object: [pane object names]} for the windows whose schedule row has `bars`
    (revision_spec.V19_WINDOWS): the kitchen window's two sash panes "W08 glass sash north" / "W08 glass sash
    south" and the bay's centre pane "W09 glass centre". No other pane of the house gets bars."""
    from .. import revision_spec as RS
    return {w['bars']['name']: [pane_name(k, p) for p in w['bars']['panes']]
            for k, w in RS.V19_WINDOWS.items() if w.get('bars')}


class Unit:
    """The parts of one window unit in the wall opening `rng` = (u0, u1) along the outer wall W, from `sill` to
    `head`. Depths are given as q: across the wall from its centre line, + toward the room. The ready-made units
    below are a few lines of these parts; use them directly for a unit that is none of those.

        U = Unit(ctx, 'W08', W, (23.725, 28.725), 3.0, 6.042)
        U.frame(); U.liners(); U.sash('sash north', ...); U.lite('arched lite', ...)

    Part names begin with `name` (default "<id> window"); panes are named by pane_name(id, pane)."""

    def __init__(self, ctx, wid, W, rng, sill, head, name=None, skin=0.0, frame=FRAME, sash=SASH):
        self.ctx, self.wid, self.W = ctx, wid, W
        self.u0, self.u1 = min(rng), max(rng)
        self.sill, self.head = sill, head
        self.name = name or f'{wid} window'
        self.skin, self.fr, self.sa = skin, frame, sash
        self.s = 1.0 if W.room == 'hi' else -1.0
        self.q_room, self.q_out = W.t / 2.0, -W.t / 2.0 - skin
        self.lo_w, self.hi_w = W.end_word('lo'), W.end_word('hi')
        self.panes = {}

    def part(self, what, u0, u1, y0, y1, q0, q1, mat='black_aluminum', bevel=0.0):
        c, s = self.W.c, self.s
        return _part(self.ctx, self.W, f'{self.name} {what}', u0, u1, y0, y1, c + s * q0, c + s * q1, mat, bevel)

    def inside(self):
        """(u0, u1, y0, y1) inside the frame."""
        return self.u0 + self.fr, self.u1 - self.fr, self.sill + self.fr, self.head - self.fr

    def frame(self):
        """The frame all round the opening, 1 in wide, FRAME_D deep on the wall's centre line: head and sill over the
        full width, the jambs between them."""
        f, d = self.fr, FRAME_D / 2.0
        self.part('frame head', self.u0, self.u1, self.head - f, self.head, -d, d)
        self.part('frame sill', self.u0, self.u1, self.sill, self.sill + f, -d, d)
        self.part(f'frame jamb {self.lo_w}', self.u0, self.u0 + f, self.sill + f, self.head - f, -d, d)
        self.part(f'frame jamb {self.hi_w}', self.u1 - f, self.u1, self.sill + f, self.head - f, -d, d)

    def liners(self):
        """Painted liners on the four sides of the hole, from the frame to the wall's room face and from the frame to
        its outer face (and `skin` further): no end of the wall shows in the reveals. They are 0.004 thinner than
        the frame, which stands that much proud of them."""
        t, d = self.fr - 0.004, FRAME_D / 2.0
        for where, q0, q1 in (('room side', d, self.q_room), ('outside', self.q_out, -d)):
            if q1 - q0 < 0.005:
                continue
            self.part(f'liner head {where}', self.u0, self.u1, self.head - t, self.head, q0, q1, 'paint_trim')
            self.part(f'liner sill {where}', self.u0, self.u1, self.sill, self.sill + t, q0, q1, 'paint_trim')
            self.part(f'liner jamb {self.lo_w} {where}', self.u0, self.u0 + t, self.sill + t, self.head - t, q0, q1, 'paint_trim')
            self.part(f'liner jamb {self.hi_w} {where}', self.u1 - t, self.u1, self.sill + t, self.head - t, q0, q1, 'paint_trim')

    def stool(self, past=None, mitre=None):
        """The house's white stone sill: it runs through the wall, 0.19 ft into the room and 0.09 past each jamb.
        `past` = (past the low jamb, past the high jamb) where it must not run on, e.g. (0.09, 0.0) at a jamb that
        stands in a room's corner.
        `mitre` = (degrees at the low end, degrees at the high end): the end is turned by that angle from square
        about its point on the wall's room face, so that the board is shorter on its room edge and longer on its
        outer edge: the cut of two sills that meet in an inside corner of the room (each takes half the angle the
        walls turn by). 0 = a square end."""
        g = STOOL
        pa, pb = (g['past'], g['past']) if past is None or past is True else past
        y0, y1 = self.sill + g['y'][0], self.sill + g['y'][1]
        # the nose stands g['out'] past the face the weather sees: the wall's outer face, or its stucco skin's
        # (q_out; the bay W09 is the one unit with a skin, where the nose otherwise ends inside the skin)
        qo, qr = self.q_out - g['out'], self.q_room + g['room']
        if not mitre or not any(mitre):
            return self.part('stone sill', self.u0 - pa, self.u1 + pb, y0, y1, qo, qr, 'quartz_white', 0.008)
        ta, tb = (math.tan(math.radians(d)) for d in mitre)
        c, s, qf = self.W.c, self.s, self.q_room
        ua, ub = self.u0 - pa, self.u1 + pb                      # the ends on the wall's room face
        pts = [self.W.xz(ua + ta * (q - qf), c + s * q) for q in (qo, qr)] \
            + [self.W.xz(ub - tb * (q - qf), c + s * q) for q in (qr, qo)]
        return _quad_part(self.ctx, f'{self.name} stone sill', pts, y0, y1, 'quartz_white', 0.008)

    def bar(self, what, u0, u1, y0, y1):
        """A frame member inside the unit (a transom bar, a rail, a mullion), as deep as the frame."""
        d = FRAME_D / 2.0
        return self.part(what, u0, u1, y0, y1, -d, d)

    def lite(self, pane, u0, u1, y0, y1, glass='glass_clear', q=0.0):
        """One pane of glass on the daylight rectangle u0 .. u1, y0 .. y1, let 0.004 into the members round it; its
        middle plane q off the wall's centre line. Named pane_name(id, pane)."""
        c, s = self.W.c, self.s
        g = _part(self.ctx, self.W, pane_name(self.wid, pane), u0 - LET, u1 + LET, y0 - LET, y1 + LET,
                  c + s * (q - GLASS_T / 2.0), c + s * (q + GLASS_T / 2.0), glass)
        g.visible_shadow = True
        self.panes[pane or 'lite'] = (u0, u1, y0, y1)
        return g

    def sash(self, pane, u0, u1, y0, y1, track=0, hinge=None, glass='glass_clear', hardware=True):
        """A sash on the rectangle u0 .. u1, y0 .. y1 (its outer edge): two stiles its full height, two rails between
        them, each 2 in, and its pane. `track` 0: on the wall's centre line; -1 / +1: the outer and the room-side
        track of a slider. `hinge` = 'lo' / 'hi' (or the end's word): a casement, with its lock on the free stile and
        its operator on the bottom rail, in the frames' white (`hardware` False: without them); None: fixed."""
        sa = self.sa
        q0, q1 = {0: (-SASH_T / 2.0, SASH_T / 2.0), -1: (-SASH_T, -0.002), 1: (0.002, SASH_T)}[track]
        tag = f'sash {pane}' if pane else 'sash'
        self.part(f'{tag} stile {self.lo_w}', u0, u0 + sa, y0, y1, q0, q1, bevel=0.004)
        self.part(f'{tag} stile {self.hi_w}', u1 - sa, u1, y0, y1, q0, q1, bevel=0.004)
        self.part(f'{tag} rail bottom', u0 + sa, u1 - sa, y0, y0 + sa, q0, q1, bevel=0.004)
        self.part(f'{tag} rail top', u0 + sa, u1 - sa, y1 - sa, y1, q0, q1, bevel=0.004)
        g = self.lite(pane, u0 + sa, u1 - sa, y0 + sa, y1 - sa, glass, (q0 + q1) / 2.0)
        if hinge is not None and hardware:
            h = self.W.end(hinge)
            ul = (u1 - sa / 2.0) if h == 'lo' else (u0 + sa / 2.0)          # the free stile's middle
            ym, um = (y0 + y1) / 2.0 - 0.45, (u0 + u1) / 2.0
            for what, b, bev in (('lock plate', (ul - 0.021, ul + 0.021, ym - 0.11, ym + 0.11, q1, q1 + 0.012), 0.005),
                                 ('lock lever', (ul - 0.013, ul + 0.013, ym - 0.02, ym + 0.13, q1 + 0.012, q1 + 0.04), 0.005),
                                 ('operator base', (um - 0.13, um + 0.13, y0 + 0.055, y0 + 0.105, q1, q1 + 0.045), 0.006),
                                 ('operator crank', (um - 0.03, um + 0.19, y0 + 0.069, y0 + 0.091, q1 + 0.045, q1 + 0.062), 0.006),
                                 ('operator knob', (um + 0.15, um + 0.19, y0 + 0.063, y0 + 0.097, q1 + 0.062, q1 + 0.092), 0.006)):
                self.part(f'{tag} casement {what}', *b, mat='window_white', bevel=bev)
        return g

    def panel(self, u0, u1, y0, y1, slats=6, slat_h=0.125, first=0.071, pitch=0.1615, post=0.125):
        """A closed slatted panel on the rectangle u0 .. u1, y0 .. y1 (W03 / W04 under the glass): a solid board,
        a centre post `post` wide, and in each half `slats` level slats `slat_h` high, the lowest one's underside
        `first` above y0, the others every `pitch`. The slats stand proud of the board on both faces."""
        um = (u0 + u1) / 2.0
        self.part('panel board', u0, u1, y0, y1, -0.03, 0.03)
        self.part('panel post', um - post / 2.0, um + post / 2.0, y0, y1, -0.065, 0.065)
        for half, a, b in ((self.lo_w, u0, um - post / 2.0), (self.hi_w, um + post / 2.0, u1)):
            for k in range(slats):
                ya = y0 + first + k * pitch
                if ya + slat_h > y1:
                    break
                self.part(f'panel slat {half} {k + 1}', a, b, ya, ya + slat_h, -SASH_T / 2.0, SASH_T / 2.0, bevel=0.004)


def _stool(U, stool, mitre=None):
    """Build a unit's stone sill: `stool` True / False, a pair (past the low jamb, past the high jamb), or None for
    the house's habit: a sill where the window's own sill is 6 in to 6 ft above the floor. `mitre`: see Unit.stool."""
    if stool is None:
        stool = 0.5 <= U.sill < 6.0
    if stool:
        U.stool(None if stool is True else stool, mitre)


def casement(ctx, wid, W, rng, sill, head, hinge, glass='glass_clear', stool=True, name=None, skin=0.0):
    """The house's ONE-SASH CASEMENT (Part 6 rule 5: W11, W13, W14, W15), as bl/revisions.primary_bedroom_windows
    builds it, in the wall opening `rng` of the outer wall W from `sill` to `head`: painted jamb, head and sill
    liners through the wall, a white stone sill 0.19 ft into the room (`stool`; False where a room's own finish
    brings the sill), a slim sash and ONE pane (0.150 inside the opening at the jambs, 0.175 at sill and head),
    the folding operator on the sill liner and the lock on the free stile. `hinge` = the jamb the sash hangs on;
    `glass` = 'glass_clear' or 'glass_frosted' (satin obscure: W11, W13). The pane is named "<id> glass".
    Returns {'opening', 'glass' (u0, u1, y0, y1), 'hinge'}."""
    z0, z1 = min(rng), max(rng)
    s, h = sill, head
    U = Unit(ctx, wid, W, (z0, z1), s, h, name, skin)
    hinge = W.end(hinge)
    jw, rw = KIT_LINERS
    qo, qr = U.q_out, U.q_room
    U.part('head liner', z0, z1, h - rw, h, qo, qr, 'paint_trim')
    U.part('sill liner', z0, z1, s, s + rw, qo, qr, 'paint_trim')
    U.part(f'jamb liner {U.lo_w}', z0, z0 + jw, s + rw, h - rw, qo, qr, 'paint_trim')
    U.part(f'jamb liner {U.hi_w}', z1 - jw, z1, s + rw, h - rw, qo, qr, 'paint_trim')
    _stool(U, stool)
    sx0, sx1 = KIT_SASH_Q
    st, rl = KIT_SASH
    ya, yb = s + rw - 0.005, h - rw + 0.005              # the sash's outer edge, tucked 0.005 into the liners
    za, zb = z0 + jw + 0.003, z1 - jw - 0.003
    U.part(f'sash stile {U.lo_w}', za, za + st, ya + 0.02, yb - 0.02, sx0, sx1)
    U.part(f'sash stile {U.hi_w}', zb - st, zb, ya + 0.02, yb - 0.02, sx0, sx1)
    U.part('sash rail bottom', za + 0.009, zb - 0.009, ya, ya + rl, sx0, sx1)
    U.part('sash rail top', za + 0.009, zb - 0.009, yb - rl, yb, sx0, sx1)
    gq0, gq1 = KIT_GLASS_Q
    g = _part(ctx, W, pane_name(wid), za + st - 0.002, zb - st + 0.002, ya + rl - 0.005, yb - rl + 0.005,
              W.c + U.s * gq0, W.c + U.s * gq1, glass)
    g.visible_shadow = True
    zm = (z0 + z1) / 2.0
    for what, b, bev in (('operator base', (zm - 0.13, zm + 0.13, s + rw, s + rw + 0.05, sx1, sx1 + 0.045), 0.006),
                         ('operator crank', (zm - 0.03, zm + 0.19, s + rw + 0.014, s + rw + 0.036, sx1 + 0.045, sx1 + 0.062), 0.006),
                         ('operator knob', (zm + 0.15, zm + 0.19, s + rw + 0.008, s + rw + 0.042, sx1 + 0.062, sx1 + 0.092), 0.006)):
        U.part(f'casement {what}', *b, mat='window_white', bevel=bev)
    zl = (zb - st / 2.0) if hinge == 'lo' else (za + st / 2.0)
    ym = (s + h) / 2.0 - 0.45
    for what, b in (('lock plate', (zl - 0.021, zl + 0.021, ym - 0.11, ym + 0.11, sx1, sx1 + 0.012)),
                    ('lock lever', (zl - 0.013, zl + 0.013, ym - 0.02, ym + 0.13, sx1 + 0.012, sx1 + 0.04))):
        U.part(f'casement {what}', *b, mat='window_white', bevel=0.005)
    return {'opening': (z0, z1, s, h), 'glass': (za + st - 0.002, zb - st + 0.002, ya + rl - 0.005, yb - rl + 0.005),
            'hinge': W.end_word(hinge)}


def casements_over_fixed(ctx, wid, W, rng, sill, head, bar=3.0, meet=None, fixed=2, stool=True, name=None, skin=0.0):
    """Two casements over fixed lites in one frame ("6060 CASE" W02, "5060 CASE" W12): a 1 in frame all round, a 2 in
    bar centred on the height `bar`, above it two casement sashes that meet on `meet` (default: the middle), each
    hinged on its outer jamb, below it two fixed sashes of the same widths (`fixed` 2) or one over the whole width
    (`fixed` 1); sash members 2 in; liners through the wall; the stone sill (`stool`).
    Panes: "<id> glass casement <end>", "<id> glass fixed <end>" (or "<id> glass fixed"). Returns {pane: (u0, u1,
    y0, y1)} of the glass."""
    U = Unit(ctx, wid, W, rng, sill, head, name, skin)
    U.frame()
    U.liners()
    i0, i1, j0, j1 = U.inside()
    m = (U.u0 + U.u1) / 2.0 if meet is None else meet
    U.bar('transom bar', i0, i1, bar - U.fr, bar + U.fr)
    U.sash(f'casement {U.lo_w}', i0, m, bar + U.fr, j1, hinge='lo')
    U.sash(f'casement {U.hi_w}', m, i1, bar + U.fr, j1, hinge='hi')
    if fixed == 2:
        U.sash(f'fixed {U.lo_w}', i0, m, j0, bar - U.fr)
        U.sash(f'fixed {U.hi_w}', m, i1, j0, bar - U.fr)
    else:
        U.sash('fixed', i0, i1, j0, bar - U.fr)
    _stool(U, stool)
    return dict(U.panes)


def slider(ctx, wid, W, rng, sill, head, outer='lo', panes=None, stool=None, name=None, skin=0.0):
    """A horizontal sliding window ("6020 SLD" W05; the two sashes of the kitchen window W08): a 1 in frame, two
    sashes with 2 in members that lap 2 in at the middle, the one at the end `outer` on the outer track (the fixed
    one), the other on the room-side track; shown closed; liners through the wall. `panes` = the two panes' names,
    low end first (default the ends' words: 'north', 'south'). Returns {pane: (u0, u1, y0, y1)} of the glass."""
    U = Unit(ctx, wid, W, rng, sill, head, name, skin)
    U.frame()
    U.liners()
    i0, i1, j0, j1 = U.inside()
    w = (i1 - i0 + U.sa) / 2.0
    lo_out = W.end(outer) == 'lo'
    pa, pb = panes or (U.lo_w, U.hi_w)
    U.sash(pa, i0, i0 + w, j0, j1, track=-1 if lo_out else 1)
    U.sash(pb, i1 - w, i1, j0, j1, track=1 if lo_out else -1)
    _stool(U, stool)
    return dict(U.panes)


def fixed(ctx, wid, W, rng, sill, head, sash=True, pane=None, hinge=None, glass='glass_clear', stool=None, name=None,
          skin=0.0, mitre=None):
    """One lite in a 1 in frame: a fixed sash with 2 in members (`sash` True: "3070 FULL HEIGHT FIXED" W07, the
    transom W17, the bay's centre unit), the glass straight in the frame (`sash` False), or, with `hinge` = the jamb
    it hangs on, one casement (the bay's two "3050 CASE" on the canted walls). Liners through the wall; the stone
    sill when `stool` (True / False, or (past the low jamb, past the high jamb); default: where the sill is 6 in to
    6 ft above the floor), its ends cut at `mitre` = (degrees at the low end, degrees at the high end) where it
    would meet the next unit's sill in a corner (Unit.stool). `pane` names the pane when the id has several units (the
    bay: 'centre', 'west', 'east'). Returns {pane: (u0, u1, y0, y1)} of the glass."""
    U = Unit(ctx, wid, W, rng, sill, head, name or (f'{wid} window {pane}' if pane else None), skin)
    U.frame()
    U.liners()
    i0, i1, j0, j1 = U.inside()
    if sash or hinge is not None:
        U.sash(pane, i0, i1, j0, j1, hinge=hinge, glass=glass)
    else:
        U.lite(pane, i0, i1, j0, j1, glass)
    _stool(U, stool, mitre)
    return dict(U.panes)


def fixed_over_panel(ctx, wid, W, rng, sill, head, panel_y=(0.083, 1.125), rail_y=(1.125, 1.250), name=None, skin=0.0):
    """A fixed lite over a closed slatted panel and a rail ("5054 FIXED" W03, W04): a 1 in frame from the floor to
    the head, the panel between the heights `panel_y`, the rail `rail_y`, and above it one pane straight in the
    frame. Liners through the wall. Returns {pane: (u0, u1, y0, y1)} of the glass."""
    U = Unit(ctx, wid, W, rng, sill, head, name, skin)
    U.frame()
    U.liners()
    i0, i1, _, j1 = U.inside()
    U.panel(i0, i1, panel_y[0], panel_y[1])
    U.bar('rail', i0, i1, rail_y[0], rail_y[1])
    U.lite(None, i0, i1, rail_y[1], j1)
    return dict(U.panes)


# ------------------------------------------------------------------------------------------- the schedule
def _row(sid):
    from .. import revision_spec as RS
    row = RS.V19_DOORS.get(sid) or RS.V19_WINDOWS.get(sid)
    if row is None:
        raise KeyError(f'{sid}: not in revision_spec.V19_DOORS / V19_WINDOWS')
    return RS, row


def _side_of(W, RS, row, key):
    """Which face of the wall the room `key` lies on (a key of revision_spec.V19_ROOMS)."""
    room = RS.V19_ROOMS[key]
    mid = sum(room['z' if row['axis'] == 'x' else 'x']) / 2.0
    return 'lo' if mid < W.c else 'hi'


def wall_of(sid):
    """The wall line of a scheduled door or window (revision_spec.V19_DOORS / V19_WINDOWS): its axis and faces, and
    for an outer wall the face that looks outdoors (an outside door: the face its leaf does not hang on; a window:
    the face away from its room)."""
    RS, row = _row(sid)
    W = Wall(row['axis'], *row['wall'])
    if sid in RS.V19_DOORS:
        if row['kind'] == 'unit':
            W.outside = 'hi' if abs(row['face'][1] - W.lo) < 1e-3 else 'lo'
    elif row.get('room') in RS.V19_ROOMS:
        W.outside = 'hi' if _side_of(W, RS, row, row['room']) == 'lo' else 'lo'
    return W


def hole(ctx, sid, wall=None):
    """The wall opening of a scheduled door or window, cut with opening(): the door's `cut` from its foot to its
    head, the window's `range` from its sill to its head; for the bay W09 the centre unit's hole and the two on the
    canted walls (the bay's walls must stand). Cutting a hole that is there already changes nothing, so walls(ctx)
    may cut it and door() / window() may be called with or without `cut`. Not cut here: the kitchen window W08 (its
    head is an arc: the great room's own), the sidelite W24 (it stands in the front door's frame), the open
    connection D10 and the vehicle door D15. Returns what opening() returns ({'<id> west': ..., ...} for the bay)."""
    RS, row = _row(sid)
    W = wall or wall_of(sid)
    if sid in RS.V19_DOORS:
        if row['kind'] not in ('hinged', 'bypass', 'unit'):
            raise ValueError(f'{sid} is {row["kind"]!r}: no hole of the kit')
        out = opening(ctx, W, row['cut'][0], row['cut'][1], row['y'][0], row['y'][1], sid)
        _hole_ok(W, row['cut'][0], row['cut'][1], row['y'][0], row['y'][1], sid)
        return out
    if row['kind'] in ('arched_over_slider', 'sidelite'):
        raise ValueError(f'{sid} is {row["kind"]!r}: no hole of the kit (see hole()\'s docstring)')
    out = opening(ctx, W, row['range'][0], row['range'][1], row['y'][0], row['y'][1], sid)
    _hole_ok(W, row['range'][0], row['range'][1], row['y'][0], row['y'][1], sid)
    if row['kind'] == 'bay':
        out = {sid: out}
        for k, CW in bay_cants().items():
            ua, ub = sorted(CW.un(*p)[0] for p in row['cants'][k]['opening'])
            out[f'{sid} {k}'] = opening(ctx, CW, ua, ub, row['y'][0], row['y'][1], f'{sid} {k}')
            _hole_ok(CW, ua, ub, row['y'][0], row['y'][1], f'{sid} {k}')
    return out


def _hole_ok(W, u0, u1, y0, y1, label, colls=(SHELL,), slack=0.02):
    """Raise unless the rectangle u0 .. u1, y0 .. y1 of the wall line W is a hole in a standing wall: no wall piece
    of the line stands in it, and wall stands beside each of its two jambs (a piece of the line, or a wall that
    crosses the line there). hole(), door() and window() end with it, so a scheduled unit is never built into a
    wall that is not there (the bay's units before the bay's walls) or into a hole that was not cut (a wall line
    whose faces are not the pieces' faces)."""
    d = 0.01
    own = _pieces(W, colls, slack)
    inside = [ob.name for ob, r in own
              if r.end > u0 + d and r.start < u1 - d and r.y1 > y0 + d and r.y0 < y1 - d]
    if inside:
        raise RuntimeError(f'{label}: the hole u {u0:.3f} .. {u1:.3f}, y {y0:.3f} .. {y1:.3f} on {W!r} is not open: '
                           f'{inside[:4]} stand in it')
    ym = [(max(y0, 0.0) + y1) / 2.0, y0 + d, y1 - d]

    def beside(u):
        if any(r.start - 1e-4 <= u <= r.end + 1e-4 and any(r.y0 - 1e-4 <= y <= r.y1 + 1e-4 for y in ym) for _, r in own):
            return True
        x, z = W.xz(u, W.c)                             # a wall that crosses the line at the jamb
        for ob in bpy.data.objects:
            if _is_wall(ob, colls):
                b = bbox(ob)
                if b[0] - 1e-3 <= x <= b[1] + 1e-3 and b[4] - 1e-3 <= z <= b[5] + 1e-3 \
                        and any(b[2] - 1e-3 <= y <= b[3] + 1e-3 for y in ym):
                    return True
        return False
    bare = [w for w, u in ((W.end_word('lo'), u0 - d), (W.end_word('hi'), u1 + d)) if not beside(u)]
    if bare:
        raise RuntimeError(f'{label}: no wall stands beside the {" and the ".join(bare)} jamb of the hole '
                           f'u {u0:.3f} .. {u1:.3f} on {W!r}: is the wall built, and are the line\'s faces the pieces\' '
                           f'faces?')


def door(ctx, sid, name=None, cut=True, wall=None, **over):
    """A scheduled door (revision_spec.V19_DOORS[sid]) in one call: its hole is cut (`cut`: hole(); a hole that is
    there already is left as it is) and the door built by its kind: 'hinged' -> hinged_door(), 'bypass' ->
    bypass_doors(), 'unit' -> outside_door(), or front_door_frame() for the front door D01 (frame and sidelite; the
    leaf's box comes back). `name` begins the objects' names (default: the id). `wall` = the Wall to build in
    (default wall_of(sid)). Other keywords go to the building function and win over the schedule. Returns that
    function's result.
    It raises when the hole is not a hole in a standing wall afterwards (_hole_ok), and when parts of a door of
    that `name` built by the kit stand already (a second call would build the door twice)."""
    RS, row = _row(sid)
    if sid not in RS.V19_DOORS:
        raise KeyError(f'{sid} is a window: kit.window()')
    W = wall or wall_of(sid)
    name = name or sid
    kind = row['kind']
    c0, c1 = row['cut']
    y0, y1 = row['y']
    if kind not in ('hinged', 'bypass', 'unit'):
        raise ValueError(f'{sid} is {kind!r}: nothing of the kit')
    twice = [o.name for p in (f'{name} door ', f'{name} sliding panel ', f'{name} sidelite ') for o in built(p)]
    if twice:
        raise RuntimeError(f'{sid}: the door {name!r} is built already ({twice[0]!r} and {len(twice) - 1} more parts): '
                           f'build it once, or take the first one out')
    if cut:
        hole(ctx, sid, W)
    else:
        _hole_ok(W, c0, c1, y0, y1, sid)
    if kind == 'hinged':
        side = 'lo' if abs(row['face'][1] - W.lo) < 1e-3 else 'hi'
        kw = dict(hinge=row['hinge'], face=side, deg=row['deg'], head=y1, floor=y0, tiled=side if row.get('tiled') else None)
        kw.update(over)
        return hinged_door(ctx, name, W, (c0, c1), **kw)
    if kind == 'bypass':
        pan = {_side_of(W, RS, row, key): rng for key, rng in row['panels']}
        room = next(_side_of(W, RS, row, key) for key, _ in row['panels'] if 'closet' not in key)
        kw = dict(room=room, head=y1)
        kw.update(over)
        return bypass_doors(ctx, name, W, (c0, c1), pan, **kw)
    st = row['staged']
    t = min(st[1] - st[0], st[3] - st[2])
    far = (st[3] if row['axis'] == 'x' else st[1]) if W.room == 'lo' else (st[2] if row['axis'] == 'x' else st[0])
    back = abs(far - W.at(W.room))
    if row.get('sidelite'):
        kw = dict(sidelite=RS.V19_WINDOWS[row['sidelite']]['range'], sidelite_id=row['sidelite'], hinge=row['hinge'],
                  leaf_h=row['leaf'][1], leaf_t=t, set_back=back, deg=row['deg'])
        kw.update(over)
        return front_door_frame(ctx, name, W, (c0, c1), y1, row['leaf_range'], **kw)
    kw = dict(hinge=row['hinge'], deg=row['deg'], member=((c1 - c0) - row['leaf'][0]) / 2.0, leaf_t=t, set_back=back)
    kw.update(over)
    return outside_door(ctx, name, W, (c0, c1), (y0, y1), **kw)


def bay_cants():
    """The two canted walls of Bedroom 3's bay as wall lines, {'west': Wall, 'east': Wall}, from
    revision_spec.V19_WALLS['bay_cant_west' / 'bay_cant_east']: each runs along its inside face from Bedroom 3's
    street corner (u 0) to the front wall's inside corner."""
    from .. import revision_spec as RS
    out = {}
    for k in ('west', 'east'):
        w = RS.V19_WALLS[f'bay_cant_{k}']
        out[k] = Wall.canted(w['inside'][0], w['inside'][1], w['t'], w['outside'][0])
    return out


def window(ctx, sid, cut=True, wall=None, **over):
    """A scheduled window (revision_spec.V19_WINDOWS[sid]) in one call: its hole is cut (`cut`: hole(); a hole that
    is there already is left as it is) and the unit built by its kind: 'casement_kit' -> casement(),
    'casements_over_fixed', 'slider', 'fixed' and 'transom' -> fixed(), 'fixed_over_panel', 'bay' -> the fixed centre
    unit in the front wall and the two casements on the canted walls (bay_cants(); panes "W09 glass centre / west /
    east"), each with the house's white stone sill at y 2.00, which ends square 0.09 past both jambs (each unit
    stands in the middle of its wall, so no two sills meet); stool=False leaves them out.
    Not built here: 'slider_door' (W01, the suite's), 'arched_over_slider' (W08, the great room's: slider() gives
    its two sashes), 'sidelite' (W24: door(ctx, 'D01') builds it in the front door's frame).
    `wall` = the Wall to build in (default wall_of(sid)). Other keywords go to the building function and win over
    the schedule. Returns that function's result.
    It raises when the hole is not a hole in a standing wall afterwards (_hole_ok: the bay's units need the bay's
    walls), and when parts of that window built by the kit stand already (a second call would build it twice)."""
    RS, row = _row(sid)
    if sid not in RS.V19_WINDOWS:
        raise KeyError(f'{sid} is a door: kit.door()')
    W = wall or wall_of(sid)
    kind = row['kind']
    rng, (sill, head) = row['range'], row['y']
    if kind in ('slider_door', 'arched_over_slider', 'sidelite'):
        raise ValueError(f'{sid} is {kind!r}: not built by kit.window() (see its docstring)')
    twice = [o.name for p in (f'{sid} glass', f'{sid} window ') for o in built(p)]
    if twice:
        raise RuntimeError(f'{sid}: the window is built already ({twice[0]!r} and {len(twice) - 1} more parts): build '
                           f'it once, or take the first one out')
    if cut:
        hole(ctx, sid, W)
    else:
        _hole_ok(W, rng[0], rng[1], sill, head, sid)
        if kind == 'bay':
            for k, CW in bay_cants().items():
                ua, ub = sorted(CW.un(*p)[0] for p in row['cants'][k]['opening'])
                _hole_ok(CW, ua, ub, sill, head, f'{sid} {k}')
    if kind == 'casement_kit':
        kw = dict(hinge=next(iter(row['hinge'].values())), glass='glass_frosted' if row['glass_kind'] == 'obscure' else 'glass_clear')
        kw.update(over)
        return casement(ctx, sid, W, rng, sill, head, **kw)
    if kind == 'casements_over_fixed':
        kw = dict(bar=row['transom_y'], meet=row['meet'], fixed=sum(1 for g in row['glass'] if g[0].startswith('fixed')))
        kw.update(over)
        return casements_over_fixed(ctx, sid, W, rng, sill, head, **kw)
    if kind == 'slider':
        kw = dict(outer='lo', panes=tuple(g[0] for g in row['glass']))
        kw.update(over)
        return slider(ctx, sid, W, rng, sill, head, **kw)
    if kind == 'fixed_over_panel':
        kw = dict(panel_y=row['panel_y'], rail_y=row['rail_y'])
        kw.update(over)
        return fixed_over_panel(ctx, sid, W, rng, sill, head, **kw)
    if kind in ('fixed', 'transom'):
        kw = dict(stool=False) if kind == 'transom' else {}
        kw.update(over)
        return fixed(ctx, sid, W, rng, sill, head, **kw)
    if kind == 'bay':
        # The three sills (V19-SOUTH-20: "White sill boards at y 2.00"): one under each unit, ending square 0.09
        # past its jambs. The units stand in the middle of their walls, so no sill reaches a corner of the bay.
        # Only a unit whose jamb stood ON one of the two front corners would meet its neighbour's sill there:
        # such an end is cut to a mitre of half the angle the two walls turn by, about the corner point on the
        # room faces, so that the two boards butt on the corner's bisector (`m` below; all zero as built).
        kw = dict(over)
        sills = bool(kw.pop('stool', True))
        cants = bay_cants()
        half = {k: math.degrees(math.acos(max(-1.0, min(1.0, abs(CW.U[0] * W.U[0] + CW.U[1] * W.U[1]))))) / 2.0
                for k, CW in cants.items()}
        at = {k: W.un(*CW.xz(CW.length, 0.0))[0] for k, CW in cants.items()}     # the front corners along the front wall
        m = [next((half[k] for k in cants if abs(at[k] - u) < 0.01), 0.0) for u in (min(rng), max(rng))]
        out = fixed(ctx, sid, W, rng, sill, head, pane='centre', mitre=tuple(m),
                    stool=tuple(0.0 if a else STOOL['past'] for a in m) if sills else False, **kw)
        for k, CW in cants.items():
            c = row['cants'][k]
            ua, ub = sorted(CW.un(*p)[0] for p in c['opening'])
            hinge = 'lo' if abs(CW.un(*c['hinge_at'])[0] - ua) < 1e-3 else 'hi'
            m = (half[k] if ua < 0.01 else 0.0, half[k] if ub > CW.length - 0.01 else 0.0)
            out.update(fixed(ctx, sid, CW, (ua, ub), sill, head, pane=k, hinge=hinge, mitre=m,
                             stool=tuple(0.0 if a else STOOL['past'] for a in m) if sills else False, **kw))
        return out
    raise ValueError(f'{sid}: kind {kind!r} is not known to the kit')
