"""Zone hall_entry_garage: the foyer's fit-out on the architect's plan (nineteenth round, V19-SOUTH-32 and -27).

Built AFTER the warp, in plan feet. `fit_out(ctx)` is called by the step laundry_fit_out of bl/revisions.py, when
the foyer's walls, doors and 10 ft ceiling (bl/rev19/foyer.py) and the two skylight wells (bl/revisions.outside_v19)
stand. The numbers are bl/revision_spec.py's block V19_FOYER_*. Nothing of the foyer is built on the concept plan:
hall_entry_garage.build_entry builds nothing, so bl/warp.py neither carries nor stretches a piece of it.

Sheet A2.1 draws no furniture, art or light in the foyer. What stood there stays in kind and make, and stands
where the new doors and the new ceiling leave room:

* west wall: the black console with its three woven-cane doors, centred on the free wall between the doors of
  Bedroom 4 and Bedroom 3; over its middle the round mirror; on it the tall vase with the flowering branches, the
  round vase, two books and the bowl;
* east wall: the canvas `art hall arches`, south of the garage door D02 (it hung where that door is now), and the
  canvas `art entry scribble` where it hung; the garage door's switch plate on D02's latch side;
* entry wall: the front door's two-gang switch plate on the west pier, beside the sidelite;
* the ceiling at 10 ft: three 4 in cans (the third south of the two skylight wells), the slot diffuser, the smoke
  detector and the three-ring pendant, whose rings hang at the heights they had and whose canopy sits on the flat
  ceiling.

This file alone builds the foyer's pieces: hall_entry_garage.build_halls builds the hall north of the foyer's
ceiling line and nothing south of it. As a guard against a piece hanging twice, `fit_out` first removes any can,
smoke detector, slot diffuser or canvas `art hall arches` that already stands inside the foyer (`_take_away`: such
a piece could only come from a zone that built it on the concept plan); in today's build it finds none.
Collections and names are the ones the zone has always used (heg_entry, heg_hall, heg_decor, heg_lights), so the
web bake files them as before.
"""
import math
import re

import bpy

from .. import lighting
from .. import revision_spec as RS
from ..common import FT, ft2bl, world_bbox_ft
from . import hall_entry_garage as H
from . import hall_entry_garage_art as ART
from . import hall_entry_garage_lib as L
from .hall_entry_garage_lib import EAST_FACING_WEST, SOUTH_FACING_NORTH, WEST_FACING_EAST

FOYER = RS.V19_ROOMS['foyer']                 # inside x 15.445 .. 21.218, z 28.722 .. 46.222
XW, XE = FOYER['x']                           # the west and the east wall's foyer faces
ZS = FOYER['z'][1]                            # the entry wall's foyer face
CEIL = RS.V19_FOYER_CEILING                   # 10.0
DROP_Z = RS.V19_WALLS['foyer_drop']['box'][4]  # 28.362: the 10 ft ceiling begins on this line
D02, D03, D04 = (RS.V19_DOORS[k] for k in ('D02', 'D03', 'D04'))
LINER = RS.V19_DOOR_KIT['liner']              # a door's casing stands this far outside its cut
TOL = 0.01

# the console: what stands on it, as (distance south of the console's middle, distance off the wall)
TALL_VASE = (-1.28, 0.66)
ROUND_VASE = (0.72, 0.62)
BOOKS = (1.62, 0.66)
# the pendant's three rings: radius, height of the ring's middle, angle of its first cable, watts
RINGS = ((1.22, 7.95, 0.0, 22.0), (0.90, 8.42, 0.7, 14.0), (0.58, 8.88, 1.4, 8.0))
# the names of the foyer's ceiling fittings and of its canvas: what the guard `_take_away` looks for
CONCEPT_PIECES =re.compile(r'^(can|can lens|can trim) \d|^slot diffuser|^smoke detector|^art hall arches')


# ------------------------------------------------------------------------------------------------- helpers
def _box(ob):
    """(x0, x1, y0, y1, z0, z1) in plan feet; a lamp is the point it stands at."""
    if ob.type == 'MESH' and len(ob.data.vertices):
        return world_bbox_ft([ob])
    t = ob.matrix_world.translation
    return (t.x / FT, t.x / FT, t.z / FT, t.z / FT, -t.y / FT, -t.y / FT)


def _r(b):
    return tuple(round(float(v), 3) for v in b)


def _in(ob, coll):
    return any(c.name == coll for c in ob.users_collection)


def _find(pat, coll):
    rx = re.compile(pat)
    return [ob for ob in bpy.data.objects if rx.search(ob.name) and _in(ob, coll)]


def _new(before):
    return [ob for ob in bpy.data.objects if ob not in before]


def _span(obs):
    """The box round several objects."""
    bs = [_box(ob) for ob in obs]
    return tuple(f(b[i] for b in bs) for i, f in zip(range(6), (min, max, min, max, min, max)))


def _gap(a, b):
    """Distance in plan between two boxes; negative when they overlap."""
    dx = max(b[0] - a[1], a[0] - b[1])
    dz = max(b[4] - a[5], a[4] - b[5])
    if dx > 0 and dz > 0:
        return math.hypot(dx, dz)
    return max(dx, dz)


def _casing(name, side, cut_edge):
    """A door's casing edge along the wall, as built (the outer edge of its jamb liner); the cut's edge and the
    kit's liner when the door is not in this build."""
    obs = _find(rf'^{re.escape(name)} door jamb {side}$', 'openings')
    if len(obs) == 1:
        b = _box(obs[0])
        return b[4] if cut_edge < (b[4] + b[5]) / 2 else b[5]
    return cut_edge


def _wells():
    """The two skylight wells' linings in plan, outer outline (x0, x1, z0, z1), and where they were read."""
    obs = _find(r'^Foyer skylight (east|west) lining$', 'openings')
    if len(obs) == 2:
        return [(b[0], b[1], b[4], b[5]) for b in (_box(o) for o in obs)], 'the built linings'
    t = 0.12                                             # bl/skylights.py's lining
    wells = [RS.V19_SKYLIGHTS[k]['well'] for k in ('W23', 'W22')]
    return [(w[0] - t, w[1] + t, w[2] - t, w[3] + t) for w in wells], 'the schedule (no lining stands in this build)'


def _groups(*groups):
    """Run each (name, function) group. A group that raises does not stop the others; afterwards the step raises
    with every failed group's message (what the other groups built stands)."""
    out, bad = {}, []
    for name, fn in groups:
        try:
            out[name] = fn()
        except Exception as e:                           # report, go on with the next group
            import traceback
            traceback.print_exc()
            bad.append(f'{name}: {e!r}')
    if bad:
        raise RuntimeError(f'the foyer\'s fit-out: {"; ".join(bad)}; built: {out}')
    return out


# ---------------------------------------------------------------------------- what the concept plan left behind
def _take_away():
    """A guard, run before the foyer's own pieces are built: it removes every can (with lens and trim), smoke
    detector, slot diffuser and canvas `art hall arches` that already stands in the foyer, and returns their names.
    No zone builds one today (hall_entry_garage.build_halls builds none south of the foyer's ceiling line), so the
    list is empty; a piece built on the concept plan and carried here by the warp, at 8 ft, would otherwise hang
    twice. Picked by name and by place (inside the foyer's walls, south of the line where the 10 ft ceiling begins),
    so the hall's own cans and its detector north of that line stay."""
    gone = []
    for ob in list(bpy.data.objects):
        if not CONCEPT_PIECES.search(ob.name) or not (_in(ob, H.C_LIGHT) or _in(ob, H.C_HALL)):
            continue
        b = _box(ob)
        cx, cz = (b[0] + b[1]) / 2, (b[4] + b[5]) / 2
        if XW - 0.5 < cx < XE + 0.5 and DROP_Z < cz < ZS + 0.5:
            gone.append(ob.name)
            bpy.data.objects.remove(ob, do_unlink=True)
    bpy.context.view_layer.update()
    return sorted(gone)


# --------------------------------------------------------------------------------------------- west wall
def _console(ctx, M):
    """The console (4.50 x 1.25, top at 2.50): black lacquer case on black metal legs, three woven-cane doors.
    It stands between the casings of Bedroom 4's door and Bedroom 3's door, clear of both."""
    W = WEST_FACING_EAST(XW)                             # u = -z, n = off the wall
    C = H.C_ENTRY
    lac, legm = M['lacquer'], 'black_metal'
    fy = H.floor_y((XW + XE) / 2, sum(RS.V19_FOYER_CONSOLE_Z) / 2, 0.0)
    z0c, z1c = RS.V19_FOYER_CONSOLE_Z
    u0, u1 = -z1c, -z0c
    n0, n1 = RS.V19_FOYER_CONSOLE_X[0] - XW, RS.V19_FOYER_CONSOLE_X[1] - XW
    hleg, top = 0.36, 2.50
    before = set(bpy.data.objects)
    for uu in (u0 + 0.16, u1 - 0.16):
        for nn in (n0 + 0.13, n1 - 0.13):
            W.box(ctx, 'console leg', uu - 0.045, uu + 0.045, fy, fy + hleg + 0.01, nn - 0.045, nn + 0.045, legm, C, 0.008, 2)
    W.box(ctx, 'console bottom', u0, u1, fy + hleg, fy + hleg + 0.06, n0, n1, lac, C, 0.006, 2)
    W.box(ctx, 'console top', u0, u1, top - 0.085, top, n0, n1, lac, C, 0.012, 3)
    W.box(ctx, 'console side N', u1 - 0.06, u1, fy + hleg + 0.06, top - 0.085, n0, n1, lac, C, 0.006, 2)
    W.box(ctx, 'console side S', u0, u0 + 0.06, fy + hleg + 0.06, top - 0.085, n0, n1, lac, C, 0.006, 2)
    W.box(ctx, 'console back', u0 + 0.06, u1 - 0.06, fy + hleg + 0.06, top - 0.085, n0, n0 + 0.04, lac, C)
    cane = ART.cane_material()
    span0, span1, gap = u0 + 0.072, u1 - 0.072, 0.014
    dw = (span1 - span0 - 2 * gap) / 3
    dv0, dv1 = fy + hleg + 0.075, top - 0.098
    fn0, fn1 = n1 - 0.07, n1 - 0.008
    st = 0.105
    for k in range(3):
        a = span0 + k * (dw + gap)
        b = a + dw
        W.box(ctx, f'console door {k} stile L', a, a + st, dv0, dv1, fn0, fn1, lac, C, 0.007, 2)
        W.box(ctx, f'console door {k} stile R', b - st, b, dv0, dv1, fn0, fn1, lac, C, 0.007, 2)
        W.box(ctx, f'console door {k} rail B', a + st, b - st, dv0, dv0 + st, fn0, fn1, lac, C, 0.007, 2)
        W.box(ctx, f'console door {k} rail T', a + st, b - st, dv1 - st, dv1, fn0, fn1, lac, C, 0.007, 2)
        W.box(ctx, f'console door {k} cane', a + st - 0.01, b - st + 0.01, dv0 + st - 0.01, dv1 - st + 0.01,
              fn1 - 0.04, fn1 - 0.03, cane, C)
        W.box(ctx, f'console door {k} back', a + st - 0.01, b - st + 0.01, dv0 + st - 0.01, dv1 - st + 0.01,
              fn0, fn0 + 0.012, lac, C)
    # the round mirror with its thin black rim, over the console's middle
    mz, mv, mr = RS.V19_FOYER_MIRROR
    H.disc_on_wall(ctx, W, 'mirror round glass', -mz, mv, 0, mr - 0.02, 0.03, 0.055, ctx.mat('mirror'), C)
    H.disc_on_wall(ctx, W, 'mirror round rim', -mz, mv, mr - 0.035, mr + 0.012, 0.012, 0.075, ctx.mat('black_metal'), C)
    H.disc_on_wall(ctx, W, 'mirror round back', -mz, mv, 0, mr - 0.03, 0.0, 0.03, M['lacquer'], C)
    bpy.context.view_layer.update()
    box = _span([ob for ob in _new(before) if ob.name.startswith('console')])
    # the free wall: from the casing of Bedroom 4's door to the casing of Bedroom 3's door
    c04 = _casing('Bedroom 4 entry', 'south', D04['cut'][1] + LINER)
    c03 = _casing('Bedroom 3 entry', 'north', D03['cut'][0] - LINER)
    clear = (box[4] - c04, c03 - box[5])
    if min(clear) < 0.5:
        raise RuntimeError(f'the console z {box[4]:.3f} .. {box[5]:.3f} stands {clear[0]:.3f} / {clear[1]:.3f} from '
                           f'the casings of D04 ({c04:.3f}) and D03 ({c03:.3f}): less than 0.5 ft')
    return {'box': _r(box), 'top': top, 'floor y': round(fy, 3), 'clear of the casings of D04, D03': _r(clear),
            'mirror centre z, y, radius': (mz, mv, mr)}


def _decor(ctx, M):
    """What stands on the console: the tall vase with flowering branches, the round vase, two books and the black
    bowl. Each stands where it stood, measured from the console's middle."""
    C = H.C_DECOR
    top = 2.50
    zc = sum(RS.V19_FOYER_CONSOLE_Z) / 2
    vz, vx = zc + TALL_VASE[0], XW + TALL_VASE[1]
    tall = H.place_asset(ctx, 'ceramic_vase_01', 1.22, vx, top, vz, 0.6, C)
    if tall is None:
        tall_ob = L.lathe(ctx, 'vase tall', [(0.17, 0), (0.25, 0.25), (0.27, 0.55), (0.2, 0.9), (0.09, 1.1),
                                             (0.1, 1.22)], C, [M['ceramic_cream']])
        tall_ob.location = ft2bl(vx, top, vz)
        mouth_y = top + 1.22
    else:
        mouth_y = world_bbox_ft(tall)[3]
    before = set(bpy.data.objects)
    nb = H.flowering_branches(ctx, M, (vx, mouth_y - 0.35, vz), C, seed=5, n_main=4, wall_x=XW + 0.1, wall_dir=1,
                              height=2.05, spread=0.9)
    # No branch may pass the wall's plane. (Until the nineteenth round the branches were built before the warp, and
    # bl/warp.py moved these curves, whose objects stand at the plan's origin, by the origin's shift instead of with
    # their vase: a twig came out in the closets behind the wall. Built here they stand where they grow.)
    bpy.context.view_layer.update()
    west = XE
    for ob in _new(before):
        if ob.type == 'CURVE':
            mw = ob.matrix_world
            for sp in ob.data.splines:
                for p in sp.points:
                    west = min(west, (mw @ p.co.to_3d()).x / FT)
    if west < XW + 0.05:
        raise RuntimeError(f'a branch of the tall vase reaches x {west:.3f}: into the west wall (face x {XW})')
    rz, rx = zc + ROUND_VASE[0], XW + ROUND_VASE[1]
    rnd = H.place_asset(ctx, 'ceramic_vase_02', 0.62, rx, top, rz, 1.9, C)
    if rnd is None:
        o = L.lathe(ctx, 'vase round', [(0.12, 0), (0.25, 0.15), (0.28, 0.32), (0.2, 0.52), (0.13, 0.62)],
                    C, [M['ceramic_cream']])
        o.location = ft2bl(rx, top, rz)
    bz, bx = zc + BOOKS[0], XW + BOOKS[1]
    ytop = H.books(ctx, M, bx, top, bz, math.pi / 2 + 0.05, C,
                   [(0.95, 0.74, 0.09, M['book_b']), (0.86, 0.66, 0.075, M['book_a'])])
    bowl = L.lathe(ctx, 'bowl black', [(0.07, 0), (0.16, 0.02), (0.22, 0.08), (0.24, 0.13), (0.225, 0.135),
                                       (0.2, 0.09), (0.12, 0.04), (0.0, 0.035)], C, [M['ceramic_blk']], cap_bottom=True)
    bowl.location = ft2bl(bx, ytop, bz)
    return {'tall vase x, z': (round(vx, 3), round(vz, 3)), 'blossoms': nb, 'branches reach west to x': round(west, 3),
            'round vase z': round(rz, 3), 'books and bowl z': round(bz, 3)}


# -------------------------------------------------------------------------------------- east and entry walls
def _art(ctx, M):
    """The two canvases on the east wall: `art hall arches` south of the garage door (in the collection heg_hall,
    as it always was), `art entry scribble` where it hung. Neither may reach into D02's frame and its open leaf,
    or under the front door's open leaf."""
    E = EAST_FACING_WEST(XE)                             # u = +z
    out = {}
    d02 = _casing('Garage entry', 'south', D02['cut'][1] + LINER)
    leaf = RS.V19_DOORS['D01']['staged'][2]              # the front door's staged leaf begins here (z 43.305)
    for name, spec, mat, coll, frame in (
            ('hall arches', RS.V19_FOYER_ART_ARCHES, ART.art_material('arches', 'arches'), H.C_HALL, M['lacquer']),
            ('entry scribble', RS.V19_FOYER_ART_SCRIBBLE, ART.art_material('scribble', 'scribble'), H.C_ENTRY,
             'white_oak_veneer')):
        zc, yc, w, h = spec
        before = set(bpy.data.objects)
        H.canvas(ctx, M, E, name, zc, yc, w, h, mat, coll, frame_mat=frame)
        bpy.context.view_layer.update()
        box = _span(_new(before))
        if box[4] < d02 + 0.5 or box[5] > leaf - 0.3:
            raise RuntimeError(f'art {name} z {box[4]:.3f} .. {box[5]:.3f} is not clear of D02\'s casing '
                               f'({d02:.3f}) or of the front door\'s open leaf (from z {leaf})')
        out[f'art {name}'] = _r(box)
    return out


def _switches(ctx, M):
    """Switch plates on the latch sides of the two doors that moved: the garage door's on the east wall south of
    D02's casing, the front door's two-gang plate on the entry wall's west pier."""
    E = EAST_FACING_WEST(XE)                             # u = +z
    S = SOUTH_FACING_NORTH(ZS)                           # u = -x
    y = RS.V19_FOYER_SWITCH_Y
    before = set(bpy.data.objects)
    H.switch_plate(ctx, M, E, 'garage door hall', RS.V19_FOYER_SWITCH_GARAGE_Z, y, 1, H.C_ENTRY)
    H.switch_plate(ctx, M, S, 'front door', -RS.V19_FOYER_SWITCH_FRONT_X, y, 2, H.C_ENTRY)
    bpy.context.view_layer.update()
    made = {ob.name: _box(ob) for ob in _new(before)}
    gar, front = made['switch plate garage door hall'], made['switch plate front door']
    d02 = _casing('Garage entry', 'south', D02['cut'][1] + LINER)
    frame = RS.V19_DOORS['D01']['cut'][0]                # the front door frame's west edge (x 16.186)
    if gar[4] < d02 + 0.3 or front[1] > frame - 0.1 or front[0] < XW + 0.1:
        raise RuntimeError(f'a switch plate is not on free wall: garage door\'s z {gar[4]:.3f} .. {gar[5]:.3f} '
                           f'(D02\'s casing {d02:.3f}), front door\'s x {front[0]:.3f} .. {front[1]:.3f} (pier x {XW} '
                           f'.. {frame})')
    return {'garage door hall': _r(gar), 'front door': _r(front)}


# ------------------------------------------------------------------------------------------------- ceiling
def _pendant(ctx, M, x, z, ceil):
    """The three-ring LED pendant under a flat ceiling: a low round canopy on the ceiling, a short stem to the hub
    where the nine cables meet, the rings at the heights they had."""
    C = H.C_LIGHT
    canopy = 0.10
    hub_y = ceil - 0.30
    ctx.cylinder('pendant canopy', (x, ceil - canopy / 2, z), 0.21, canopy, 'black_metal', C, verts=48)
    for i, (r, y, a0, watts) in enumerate(RINGS):
        ob = L.ring_mesh(ctx, f'pendant ring {i}', r, 0.075, 0.12, C, [ctx.mat('black_metal'), M['ring_led']])
        ob.location = ft2bl(x, y, z)
        for k in range(3):
            a = a0 + 2 * math.pi * k / 3
            px, pz = x + (r - 0.01) * math.cos(a), z + (r - 0.01) * math.sin(a)
            L.cyl_between(ctx, f'pendant cable {i}.{k}', (px, y + 0.06, pz), (x, hub_y, z), 0.0065, C, 'stainless', 8)
        ld = bpy.data.lights.new(f'pendant ring light {i}', 'AREA')
        ld.shape = 'DISK'
        ld.size = 2 * r * FT
        ld.energy = watts
        ld.color = lighting.kelvin_rgb(H.PENDANT_K)
        lo = bpy.data.objects.new(ld.name, ld)
        lo.location = ft2bl(x, y - 0.07, z)
        lo.visible_glossy = False
        ctx.coll(C).objects.link(lo)
    ctx.cylinder('pendant hub', (x, hub_y + 0.03, z), 0.035, 0.08, 'black_metal', C, verts=16)
    ctx.cylinder('pendant stem', (x, (hub_y + ceil - canopy / 2) / 2, z), 0.012, ceil - canopy / 2 - hub_y, 'black_metal', C,
                 verts=12)


def _ceiling(ctx, M):
    """The fittings on the foyer's ceiling: the three cans, the slot diffuser, the smoke detector, the pendant.
    Each is set on the ceiling as built over its own place (it must be the 10 ft slab) and stands clear of the
    two skylight wells' linings."""
    places = [(f'can {i}', x, z) for i, (x, z) in enumerate(RS.V19_FOYER_CANS)]
    places += [('slot diffuser', RS.V19_FOYER_DIFFUSER[0], RS.V19_FOYER_DIFFUSER[1]),
               ('smoke detector',) + tuple(RS.V19_FOYER_DETECTOR), ('pendant',) + tuple(RS.V19_FOYER_PENDANT)]
    for what, x, z in places:                            # every ray before anything is built
        y = L.ceiling_y(x, z, y0=8.5, default=0.0)[0]
        if abs(y - CEIL) > TOL:
            raise RuntimeError(f'the ceiling over the {what} at ({x}, {z}) is at {y:.3f}, not at {CEIL}: the foyer\'s '
                               f'10 ft slab is not there')
    made = {}
    for what, x, z in places:
        before = set(bpy.data.objects)
        if what.startswith('can'):
            lighting.can(ctx, x, z, ceil=CEIL, coll=H.C_LIGHT, kelvin=H.HALL_K)
        elif what == 'slot diffuser':
            H.slot_diffuser(ctx, M, x, z, RS.V19_FOYER_DIFFUSER[2], ceil=CEIL)
        elif what == 'smoke detector':
            H.smoke_detector(ctx, x, z, ceil=CEIL)
        else:
            _pendant(ctx, M, x, z, CEIL)
        made[what] = _new(before)
    bpy.context.view_layer.update()
    wells, read = _wells()
    out = {'wells read from': read}
    for what, obs in made.items():
        # the part on the ceiling: a can's trim, the diffuser's frame, the detector's body, the pendant's canopy
        on = [ob for ob in obs if ob.type == 'MESH' and re.search(r'trim|frame|detector$|canopy', ob.name)]
        box = _span(on)
        clear = min(_gap(box, (w[0], w[1], 0, 0, w[2], w[3])) for w in wells)
        if abs(box[3] - CEIL) > TOL or clear < RS.V19_FOYER_LIGHT_CLEAR:
            raise RuntimeError(f'the {what}: top at y {box[3]:.3f} (ceiling {CEIL}), {clear:.3f} ft from a skylight '
                               f'well\'s lining (at least {RS.V19_FOYER_LIGHT_CLEAR})')
        out[what] = {'x, z': (round((box[0] + box[1]) / 2, 3), round((box[4] + box[5]) / 2, 3)), 'top y': round(box[3], 3),
                     'off the wells': round(clear, 3)}
    return out


# ------------------------------------------------------------------------------------------------ entry point
def fit_out(ctx):
    """The foyer's fit-out, after the warp. Returns a dict for the build log; raises when a piece does not stand
    where the plan has room for it (the other groups are built all the same)."""
    if 'hall_entry_garage' not in ctx.stats:
        return 'zone hall_entry_garage not built: skipped'
    for c in (H.C_ENTRY, H.C_HALL, H.C_LIGHT, H.C_DECOR):
        ctx.coll(c, H.Z)
    M = H.mats(ctx)
    out = {'taken away (foyer pieces a zone built on the concept plan; none expected)': _take_away()}
    out.update(_groups(('console and mirror', lambda: _console(ctx, M)), ('on the console', lambda: _decor(ctx, M)),
                       ('art', lambda: _art(ctx, M)), ('switch plates', lambda: _switches(ctx, M)),
                       ('ceiling', lambda: _ceiling(ctx, M))))
    return out
