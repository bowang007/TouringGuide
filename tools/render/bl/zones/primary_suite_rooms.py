"""Primary suite: the walls and doors of the zone south of the bed. Runs inside Blender AFTER the warp, from
bl/revisions.suite_rooms, so every number here is SCENE feet on the architect's plan.

NINETEENTH ROUND (2026-12-10; sizes/latestDesign.pdf, sheet A2.1; items V19-SUITE-02, -09, -12, -13, -14; numbers:
bl/revision_spec.V19_SUITE_* and the schedule rows V19_DOORS D08 / D09 / D10 / D18). What this module builds now,
from the pieces the shell builds:

* the BEDROOM's south wall (shell piece 1836) at z 13.225 / 13.585, in three pieces round the closet door: 1836
  from the west wall to the door's west jamb (x 3.272), a header over the door and a piece east of it to x 6.642
  (copies of 1836). The header over the old bedroom opening (1901) goes: east of the wall the bedroom is open into
  the VESTIBULE (D10, x 6.642 .. 11.308, 4'-8") up to the ceiling;
* the WALK-IN CLOSET's east wall, x 6.225 / 6.642 (5 in, 1 in further west than before), z 13.585 .. 18.585: one
  plain piece, a copy of 1836. The closet is 6'-0" x 5'-0";
* the closet / BATH wall, z 18.585 / 18.945, from the west wall to the hall wall, solid but for the bath door:
  shell 1885 west of the door (to x 6.856), the header 1903 over it, a new piece east of it (from x 9.356). The
  piece that carries the bath's east wall north to this wall is still built here whole; the bath's step
  bl/revisions._bath_linen_niche cuts it to its stub;
* the CLOSET DOOR (D18), 2'-6" x 6'-8", cut x 3.272 .. 5.772: a HINGED door (it was a sliding pocket door): painted
  jamb liners and head trim, stop beads, a flush leaf hung on the EAST jamb at the closet face, swinging south into
  the closet and standing open at 90 degrees along the closet's east wall (x 5.610 .. 5.725, z 13.637 .. 16.057),
  three black butt hinges, a lever on each face, latch and strike. The wall west of the door is solid: no pocket;
* the BATH DOOR (D08), 2'-6" x 6'-8", cut x 6.856 .. 9.356 (13/16 in further west): liners, head trim, stop beads,
  an oak saddle between the vestibule's oak and the bath's tile, and the flush leaf hung on the EAST jamb at the
  BATH face, swinging south into the bath and standing open at 90 degrees (x 9.194 .. 9.309, z 19.047 .. 21.467).
  Nothing of it stands in the vestibule but its casing; the bumper on the closet wall is not built;
* the SUITE ENTRY (D09) in the hall wall, cut z 15.428 .. 18.095 as before: the leaf hangs on the south jamb at
  the VESTIBULE face and swings west into the vestibule; it stands open at 90 degrees along the bath wall
  (x 8.669 .. 11.256, z 17.933 .. 18.048). Stop beads, strike and hinges are on the vestibule side of the frame.
  Nothing of the door stands in the hall: the leaf's old place on the hall wall and its baseboard stop are gone;
* the HALL face of the suite / hall wall is plain from the suite entry to the shared bath's north wall (the ninth
  round's hall closet door is not built); its baseboards are left as the earlier rounds had them (the run north of
  the entry to the north liner, the run south of it from the south liner to the corner): the hall is the north
  area's from there;
* baseboards: the shell's runs are carried to the new corners and jambs, and new runs (copies of the closet's west
  run) go along every new face. The runs on both faces of the bedroom's south wall stop at the closet door's
  liners (x 3.242 and 5.802; the bedroom's two families and the closet's run each get a copy east of the door).
  The closet's east wall carries one run on its vestibule face from the bedroom's corner to the south wall, and
  one on its closet face from the north wall to z 17.200, where the east upright of the closet's south hanging run
  stands against the wall. The outside corner at the bedroom's opening (x 6.642 .. 6.692) and the 2 1/4 in of wall
  between the closet wall's face and the bath door's west liner (x 6.640 .. 6.826) get plinth blocks
  (bl/revisions.skirting_trim would remove such stubs); the vestibule's south run starts at the bath door's east
  liner (x 9.386) and runs into the corner at the hall wall (x 11.310). In the vestibule's two south corners the
  south wall's piece fills the corner and the side wall's run ends on it. The bath-side faces keep the shell's
  painted baseboard section under the bath's own finish
  (bl/zones/baths_primary.py), cut to the bath door's liners; the former hall closet (the bath's linen recess)
  keeps its three runs for the bath's step to work on;
* NOT built any more: the attic access hatch in the vestibule's ceiling (the ceiling is whole), the bumper on the
  closet wall, the suite entry's baseboard stop in the hall, and the reshaping of shell 1902 `Bedroom 2 entry`
  (that piece is the north area's).

The staged leaves are the house's door kit's (revision_spec._suite_swing_leaf) and are checked here against the
schedule's boxes (revision_spec.v19_suite_staged): a leaf more than 0.02 ft off raises.

Each new wall is a copy of shell piece 1836, so it keeps a `scene_index` (the web bake's class 'wall') and the
interior paint on every face.

History. Ninth round: the architect's Option B (closet 7'-6" wide as the passage to the bath, a 3'-2" entry nook,
pocket doors, a hall closet with its own door). Tenth round ("v9 suite", the owner's hand-marked plan): the closet
6'-1" behind a wall at x 6.308 / 6.725 with a pocket door in that wall, a 4'-7" vestibule, the bath door hinged on
its west jamb and swinging into the vestibule, the suite entry's leaf on the hall face, the hall closet's door
closed. Fourteenth round ("v11 closet"): the closet's pocket door in its north wall, facing the bed. Those numbers
are still in revision_spec.SUITE_* for the data tools; this module reads V19_SUITE_* for everything that moved.

The bedroom's two west windows are bl/revisions.primary_bedroom_windows, the rear sliding door is
bl/revisions.primary_slider. The closet's interior, the vestibule's mirror and light and the bedroom's furniture are
the zone's: bl/zones/primary_suite.fit_out, called by bl/revisions.suite_fit_out.
"""
import math
import re

import bmesh
import bpy

from .. import revision_spec as RS
from ..common import FT, ft2bl
from ..revisions import COLL_OPEN, COLL_SHELL, _like, _paint_all, _reshape, bbox, ceiling_y, find, move_face, remove

SKIRT_PROUD, SKIRT_SUNK = 0.050, 0.002        # the house's baseboard section: off the wall face / into it
EMBED = 0.01                                  # new wall ends run this far into the walls they butt against


def _r(v):
    return [round(float(a), 3) for a in v]


def _one(pat, pick=lambda b: True, coll=COLL_SHELL):
    """The one plain box piece (8 vertices) of a collection whose name matches `pat`, or None."""
    obs = [o for o in find(pat, coll) if o.type == 'MESH' and len(o.data.vertices) == 8 and pick(bbox(o))]
    return obs[0] if len(obs) == 1 else None


def _need(ob, what):
    if ob is None:
        raise RuntimeError(f'{what}: not found (or more than one)')
    return ob


def _end(ob, axis, old, new, what):
    """Move the end face of a box piece from `old` to `new`; anything but the four corners of one face is an error."""
    n = move_face(ob, axis, old, new)
    if n != 4:
        raise RuntimeError(f'{what}: {n} vertices at {axis} {old:.3f}, expected 4')


def _cyl(ctx, name, p0, p1, r, mat, verts=24):
    """A capped cylinder between two plan-feet points (x, y, z), in `openings`: hinge barrels, lever parts. (This
    module's own, so that the suite's doors do not depend on bl/laundry.py, which the south area rewrites.)"""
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
    ob = bpy.data.objects.new(name, me)
    ob.location = (a + b) / 2
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    ctx.coll(COLL_OPEN).objects.link(ob)
    return ob


def _frame(leaf):
    """World box of a piece given in the CLOSED leaf's frame (the door frame's): u along the opening from the leaf's
    hinge edge toward the latch jamb, v through the wall from the leaf's swing-side face. The frame is axis-aligned,
    so the result is (x0, x1, z0, z1)."""
    (ox, oz), (ax, az), (tx, tz) = leaf['corner0'], leaf['along0'], leaf['through0']

    def rect(u0, u1, v0, v1):
        xs = [ox + ax * u + tx * v for u in (u0, u1) for v in (v0, v1)]
        zs = [oz + az * u + tz * v for u in (u0, u1) for v in (v0, v1)]
        return min(xs), max(xs), min(zs), max(zs)
    return rect


def _hinged_door(ctx, tag, leaf, head, lever=None, pull=None, frame=True):
    """A flush leaf (dict from revision_spec._suite_swing_leaf) with the house's black hardware: three butt hinges
    (barrels with ball tips on the pin axis, a plate on the leaf's hinge edge and one on the jamb), a lever on each
    face that points to the hinge (`lever` = inset from the free edge, height) or a bar pull on the swing-side face
    (`pull` = inset, y0, y1). With `frame` (v9 suite): painted stop beads on both jambs and the head for the closed
    leaf to rest on, a latch in the leaf's free edge and its strike plate on the latch jamb."""
    c = COLL_OPEN
    ctx.box_c(leaf['name'], leaf['center'], leaf['size'], leaf['rot'], 'door_slab', c, bevel=0.006, segments=2)

    def cyl(name, p0, p1, r, mat, verts=24):
        return _cyl(ctx, name, p0, p1, r, mat, verts)
    (ox, oz), (ax, az), (tx, tz) = leaf['corner'], leaf['along'], leaf['through']
    px, pz = leaf['pivot']
    w, _, th = leaf['size']
    gap = RS.SUITE_DOOR_HINGE_GAP
    rect = _frame(leaf)

    def pt(u, y, v):                                     # u along the leaf from its hinge edge, v through it from its swing-side face
        return (ox + ax * u + tx * v, y, oz + az * u + tz * v)

    def fbox(name, u0, u1, y0, y1, v0, v1, mat, bevel=0.0):   # a piece of the door frame (closed leaf's frame)
        x0, x1, z0, z1 = rect(u0, u1, v0, v1)
        return ctx.box(name, x0, x1, y0, y1, z0, z1, mat, c, bevel, 2)
    r, hh, pw, pt_t = 0.021, 0.146, 0.09, 0.005          # 1/2 in barrels, 3 1/2 in high
    for i, yh in enumerate(RS.SUITE_DOOR_HINGE_Y):
        cyl(f'{tag} door hinge {i}', (px, yh - hh, pz), (px, yh + hh, pz), r, 'black_metal', 20)
        for k, ya in enumerate((yh - hh - 0.02, yh + hh)):
            cyl(f'{tag} door hinge {i} tip {k}', (px, ya, pz), (px, ya + 0.02, pz), r * 0.7, 'black_metal', 16)
        ctx.box_c(f'{tag} door hinge {i} plate leaf', pt(-pt_t / 2 + 0.001, yh, 0.004 + pw / 2), (pt_t, 2 * hh, pw),
                  leaf['rot'], 'black_metal', c)
        if frame:
            fbox(f'{tag} door hinge {i} plate jamb', -gap - 0.001, -gap + 0.004, yh - hh, yh + hh, 0.004, 0.004 + pw, 'black_metal')
    if lever is not None:
        inset, yl = lever
        ul = w - inset
        for side, v0, sg in (('swing side', 0.0, -1.0), ('far side', th, 1.0)):
            cyl(f'{tag} door lever {side} rose', pt(ul, yl, v0), pt(ul, yl, v0 + sg * 0.02), 0.085, 'black_metal', 32)
            cyl(f'{tag} door lever {side} neck', pt(ul, yl, v0), pt(ul, yl, v0 + sg * 0.17), 0.03, 'black_metal', 20)
            cyl(f'{tag} door lever {side} bar', pt(ul + 0.02, yl, v0 + sg * 0.15), pt(ul - 0.38, yl, v0 + sg * 0.15),
                    0.024, 'black_metal', 20)
    if pull is not None:
        inset, y0, y1 = pull
        up, off = w - inset, 0.085
        cyl(f'{tag} door pull', pt(up, y0, -off), pt(up, y1, -off), 0.016, 'black_metal', 20)
        for k, yp in enumerate((y0 + 0.07, y1 - 0.07)):
            cyl(f'{tag} door pull post {k}', pt(up, yp, 0.0), pt(up, yp, -off), 0.012, 'black_metal', 16)
            cyl(f'{tag} door pull rose {k}', pt(up, yp, 0.0), pt(up, yp, -0.008), 0.026, 'black_metal', 20)
    if frame:
        yl = lever[1] if lever is not None else 3.0
        # the latch: a face plate let into the leaf's free edge and the bolt standing out of it
        ctx.box_c(f'{tag} door latch plate', pt(w + 0.0005, yl, th / 2), (0.004, 0.19, 0.08), leaf['rot'], 'black_metal', c)
        ctx.box_c(f'{tag} door latch bolt', pt(w + 0.014, yl, th / 2), (0.03, 0.055, 0.04), leaf['rot'], 'black_metal', c,
                  bevel=0.004, segments=2)
        # its strike on the latch jamb's liner, with the dark mortise behind the lip
        fbox(f'{tag} door strike plate', w + gap - 0.004, w + gap + 0.001, yl - 0.1, yl + 0.1, th / 2 - 0.05, th / 2 + 0.05, 'black_metal')
        fbox(f'{tag} door strike mortise', w + gap - 0.0045, w + gap + 0.001, yl - 0.045, yl + 0.045, th / 2 - 0.022, th / 2 + 0.022,
             'paint_black')
        # stop beads behind the closed leaf (jambs and head)
        s0, s1, sw = th + 0.004, th + 0.045, 0.03
        fbox(f'{tag} door stop hinge jamb', -gap, -gap + sw, 0.0, head - 0.08 - sw, s0, s1, 'paint_trim')
        fbox(f'{tag} door stop latch jamb', w + gap - sw, w + gap, 0.0, head - 0.08 - sw, s0, s1, 'paint_trim')
        fbox(f'{tag} door stop head', -gap, w + gap, head - 0.08 - sw, head - 0.08, s0, s1, 'paint_trim')
    return _r(leaf['aabb'])


def build(ctx):
    out = {}
    cx0, cx1, cz0, cz1 = RS.V19_SUITE_CLOSET_CLEAR
    wx0, wx1 = RS.V19_SUITE_CLOSET_WALL_X
    kx1, kz1 = RS.V19_SUITE_VESTIBULE_CLEAR[1], RS.V19_SUITE_VESTIBULE_CLEAR[3]
    hx0, hx1, hz0 = RS.SUITE_HALL_CLOSET_OLD_CLEAR[:3]
    box = ctx.box
    c = COLL_OPEN
    # the three staged leaves are the door kit's; each must be the schedule's box (Part 6 rule 4)
    staged = RS.v19_suite_staged()
    off = {sid: v for sid, v in staged.items() if v[2] > 0.02}
    if off:
        raise RuntimeError(f'a staged leaf is not the schedule\'s box (kit box, schedule, difference): {off}')
    out['staged leaves against the schedule'] = {sid: v[2] for sid, v in staged.items()}

    # ------------------------------------------------------------ 1. the bedroom's south wall: to the closet's east wall
    north = _need(_one(rf'^\d+ {re.escape(RS.SUITE_NORTH_WALL)}$'), 'wall between bedroom and closet')
    header = _need(_one(rf'^\d+ {re.escape(RS.SUITE_NORTH_HEADER[:44])}'), 'header over the bedroom opening')
    nb, hb = bbox(north), bbox(header)
    nz0, nz1 = RS.SUITE_NORTH_WALL_Z
    oz0, oz1 = RS.SUITE_NORTH_WALL_OLD_Z
    if max(abs(nb[4] - oz0), abs(nb[5] - oz1), abs(nb[1] - RS.SUITE_NORTH_WALL_OLD_X1), abs(hb[0] - nb[1])) > 0.02 \
            or abs(nz1 - cz0) > 1e-6 or abs(RS.V19_SUITE_BED_OPENING_X[0] - wx1) > 1e-6:
        raise RuntimeError(f'bedroom / closet wall is not where the spec expects it: {_r(nb)}, header {_r(hb)}')
    _reshape(north, nb[0], wx1, nb[2], nb[3], nz0, nz1)
    _paint_all(north)
    remove([header])
    # ------------------------------------------------------------ 2. the closet's east wall and its north wall round the door
    # The east wall is ONE plain piece. The closet's door is in the north wall (the bedroom's south wall, just
    # reshaped): a header over it and a piece east of it are copies of 1836, and 1836 itself is cut back to the
    # door's west jamb. The wall west of the door is solid (the pocket of the earlier rounds is not built).
    ceil = [ceiling_y(x, z) for x in (cx0 + 0.5, wx0 + 0.2, wx1 + 0.5, 10.8) for z in (cz0 + 0.3, 16.0, cz1 - 0.3)]
    top = max(RS.SUITE_CEILING, max(ceil))
    out['ceiling y'] = [round(min(ceil), 3), round(max(ceil), 3)]
    dx0, dx1 = RS.V19_SUITE_CLOSET_DOOR_X
    if RS.V19_SUITE_CLOSET_DOOR_HINGE != 'east' or RS.V19_SUITE_CLOSET_DOOR_SWING != 'south' \
            or not nb[0] + 2.5 < dx0 < dx1 < wx0 - 0.3:
        raise RuntimeError(f'closet door: this module builds it in the north wall, hinged east and swinging south, '
                           f'between x {nb[0] + 2.5:.3f} and {wx0 - 0.3:.3f}')
    walls = {}
    for name, x0, x1, y0, y1, z0, z1 in RS.v19_suite_closet_walls():
        in_north = abs(z0 - nz0) < 1e-6                           # a piece of the north wall: as high as 1836
        y1 = (nb[3] if in_north else top) if y1 == RS.SUITE_CEILING else y1
        z1 = z1 + EMBED if abs(z1 - cz1) < 1e-6 else z1          # the east wall: into the closet / bath wall
        walls[name] = _like(north, name, x0, x1, y0, y1, z0, z1)   # (the east wall's north end butts on the north wall, flush
        _paint_all(walls[name])                                    # with that wall's east end: no face of one lies in the other's)
    _end(north, 'x', wx1, dx0, "bedroom south wall 1836, east end (the closet door's west jamb)")
    out['bedroom south wall 1836'] = {'box': _r(bbox(north)), 'was z': _r((oz0, oz1)), 'header 1901': 'removed',
                                      'opening to the vestibule x': _r(RS.V19_SUITE_BED_OPENING_X),
                                      'closet door in it x': _r((dx0, dx1)), 'east end x': round(wx1, 3)}
    out['closet walls'] = {n: _r(bbox(o)) for n, o in walls.items()}

    # ------------------------------------------------------------ 3. the closet / bath wall and the bath's east wall
    bz0, bz1 = RS.SUITE_BATH_WALL_Z
    q0, q1 = RS.SUITE_BATH_WALL_OLD_Z
    j0, j1 = RS.SUITE_BATH_WALL_OLD_X
    b0, b1 = RS.V19_SUITE_BATH_DOOR_X
    ex0, ex1 = RS.SUITE_BATH_EAST_WALL_X
    west, hdr, east = (_need(_one(rf'^\d+ {re.escape(n)}$'), f'bath north wall piece {n!r}') for n in RS.SUITE_BATH_WALL_OLD)
    div = _need(_one(rf'^\d+ {re.escape(RS.SUITE_BATH_EAST_WALL)}$'), "the bath's east wall")
    wb, qb, eb, db = bbox(west), bbox(hdr), bbox(east), bbox(div)
    off = max(abs(wb[1] - j0), abs(qb[0] - j0), abs(qb[1] - j1), abs(eb[0] - j1), abs(wb[4] - q0), abs(wb[5] - q1),
              abs(eb[4] - q0), abs(eb[5] - q1), abs(db[0] - ex0), abs(db[1] - ex1), abs(db[4] - RS.SUITE_BATH_EAST_WALL_OLD_Z0))
    if off > 0.02:
        raise RuntimeError(f"the bath's north / east walls are not where the spec expects them: {_r(wb + qb + eb + db)}")
    rows = {r[0]: r[1:] for r in RS.v19_suite_bath_walls()}
    _reshape(west, wb[0], b0, wb[2], top, bz0, bz1)                 # 1885: the wall west of the bath door, solid
    _reshape(hdr, b0, b1, RS.SUITE_BATH_DOOR_HEAD, top, bz0, bz1)    # 1903: the header over the door
    east_new = _like(west, 'Primary bath north wall east of the door', b1, RS.SUITE_BATH_WALL_X1 + EMBED, wb[2], top, bz0, bz1)
    # the piece that carries the bath's east wall north to this wall, built whole; the bath's step
    # bl/revisions._bath_linen_niche, which runs after this one, cuts it to the stub beside the shared bath's wall
    ext = _like(div, RS.SUITE_BATH_EAST_WALL_EXT, ex0, ex1, db[2], db[3], bz1 - EMBED, db[4])
    _end(east, 'x', eb[0], ex1 - EMBED, "shared bath's north wall 1845, west end")     # it ends in the bath's east wall
    for ob in (west, hdr, east, east_new, ext):
        _paint_all(ob)
    gone = remove(find(r'^\d+ Primary bathroom privacy door', COLL_OPEN)) + remove(find(r'^ps D08 '))
    out['closet / bath wall'] = {'1885': _r(bbox(west)), '1903': _r(bbox(hdr)), 'east of the door': _r(bbox(east_new)),
                                 'bath east wall extension': _r(bbox(ext)), '1845 (shared bath north wall)': _r(bbox(east)),
                                 'was z': _r((q0, q1)), 'old bath door parts removed': gone,
                                 'spec': {k: _r(v) for k, v in rows.items()}}

    # ------------------------------------------------------------ 4. the closet door (D18): hinged, into the closet
    # In the north wall (faces z 13.225 bedroom / 13.585 closet), the cut along x. Painted liners 0.03 either side
    # of each cut edge and 0.035 proud of both faces, the head trim; the leaf hangs on the EAST jamb at the closet
    # face and stands open at 90 degrees along the closet's east wall, 6 in off it. No stop: the leaf stands free.
    cl, cp, ch = RS.SUITE_CLOSET_DOOR_LINER, RS.SUITE_CLOSET_DOOR_LINER_PROUD, RS.SUITE_CLOSET_DOOR_HEAD
    box('Primary closet door jamb W', dx0 - cl, dx0 + cl, 0.0, ch - 0.08, nz0 - cp, nz1 + cp, 'paint_trim', c)
    box('Primary closet door jamb E', dx1 - cl, dx1 + cl, 0.0, ch - 0.08, nz0 - cp, nz1 + cp, 'paint_trim', c)
    box('Primary closet door head trim', dx0 - cl, dx1 + cl, ch - 0.08, ch + 0.06, nz0 - cp, nz1 + cp, 'paint_trim', c)
    cleaf = RS.v19_suite_closet_leaf()
    out['closet door'] = {'opening x': _r((dx0, dx1)), 'head': ch, 'hinge': RS.V19_SUITE_CLOSET_DOOR_HINGE,
                          'face': RS.V19_SUITE_CLOSET_DOOR_FACE, 'swing': RS.V19_SUITE_CLOSET_DOOR_SWING,
                          'open deg': RS.V19_SUITE_CLOSET_DOOR_OPEN_DEG,
                          'leaf': _hinged_door(ctx, 'Primary closet', cleaf, ch, lever=RS.V19_SUITE_CLOSET_LEVER),
                          'leaf off the east wall': round(wx0 - cleaf['aabb'][1], 3),
                          'wall west of the door': 'solid (no pocket)'}

    # ------------------------------------------------------------ 5. the bath door (D08): hinged, into the bath
    # Liners 0.035 proud of the vestibule face and 0.085 proud of the bath face (in front of the bath's wall
    # finish), the head trim, the oak saddle between the liners; the leaf hangs on the EAST jamb at the bath face
    # and stands open at 90 degrees, 5 in before the linen cabinet's front. No stop.
    bl_, (bp0, bp1), bh = RS.SUITE_BATH_DOOR_LINER, RS.SUITE_BATH_DOOR_LINER_PROUD, RS.SUITE_BATH_DOOR_HEAD
    box('Primary bath door jamb W', b0 - bl_, b0 + bl_, 0.0, bh - 0.08, bz0 - bp0, bz1 + bp1, 'paint_trim', c)
    box('Primary bath door jamb E', b1 - bl_, b1 + bl_, 0.0, bh - 0.08, bz0 - bp0, bz1 + bp1, 'paint_trim', c)
    box('Primary bath door head trim', b0 - bl_, b1 + bl_, bh - 0.08, bh + 0.06, bz0 - bp0, bz1 + bp1, 'paint_trim', c)
    sd = box('Primary bath door saddle', b0 + bl_, b1 - bl_, -0.005, RS.SUITE_BATH_SADDLE_Y, bz0 - bp0, bz1 + bp1, 'white_oak_veneer', c)
    ctx.add_bevel(sd, 0.012, 2)
    bleaf = RS.v19_suite_bath_leaf()
    out['bath door'] = {'opening x': _r((b0, b1)), 'head': bh, 'hinge': RS.V19_SUITE_BATH_DOOR_HINGE,
                        'face': RS.V19_SUITE_BATH_DOOR_FACE, 'swing': RS.V19_SUITE_BATH_DOOR_SWING,
                        'open deg': RS.V19_SUITE_BATH_DOOR_OPEN_DEG,
                        'leaf': _hinged_door(ctx, 'Primary bath', bleaf, bh, lever=RS.SUITE_BATH_LEVER),
                        'leaf off the bath\'s east wall line': round(ex0 - bleaf['aabb'][1], 3),
                        'saddle x': _r((b0 + bl_, b1 - bl_))}

    # ------------------------------------------------------------ 6. the hall wall: the suite entry (D09), no other door
    ex_0, ex_1 = RS.SUITE_ENTRY_WALL_X
    e0, e1 = RS.SUITE_ENTRY_Z
    o0, o1 = RS.SUITE_ENTRY_OLD_Z
    eh = RS.SUITE_ENTRY_HEAD
    en = _need(_one(r'^\d+ Aligned primary-suite east wall — north$'), 'suite entry wall, north piece')
    es = _need(_one(r'^\d+ Aligned primary-suite east wall — south$'), 'suite entry wall, south piece')
    eh_ob = _need(_one(r'^\d+ Aligned primary-suite entry header$'), 'suite entry header')
    enb, esb, ehb = bbox(en), bbox(es), bbox(eh_ob)
    if max(abs(enb[5] - o0), abs(esb[4] - o1), abs(enb[0] - ex_0), abs(enb[1] - ex_1), abs(ehb[2] - eh),
           abs(esb[5] - RS.SUITE_BATH_EAST_WALL_OLD_Z0)) > 0.02:
        raise RuntimeError(f'suite entry wall is not where the spec expects it: {_r(enb)}, {_r(esb)}, {_r(ehb)}')
    _end(en, 'z', enb[5], e0, 'suite entry wall north piece, south end')
    _reshape(eh_ob, ehb[0], ehb[1], ehb[2], ehb[3], e0, e1)
    _end(es, 'z', esb[4], e1, 'suite entry wall south piece, north end')    # 3154: whole to the shared bath's north wall
    for ob in (en, es, eh_ob):
        _paint_all(ob)
    gone = remove(find(r'^\d+ Aligned primary-suite entry trim', COLL_OPEN))
    gone += remove(find(r'^\d+ Primary suite entrance door', COLL_OPEN))
    ln2, ow2 = RS.SUITE_ENTRY_LINER, RS.SUITE_ENTRY_LINER_PROUD
    box('Primary suite entry jamb N', ex_0 - ow2, ex_1 + ow2, 0.0, eh - 0.08, e0 - ln2, e0 + ln2, 'paint_trim', c)
    box('Primary suite entry jamb S', ex_0 - ow2, ex_1 + ow2, 0.0, eh - 0.08, e1 - ln2, e1 + ln2, 'paint_trim', c)
    box('Primary suite entry head trim', ex_0 - ow2, ex_1 + ow2, eh - 0.08, eh + 0.06, e0 - ln2, e1 + ln2, 'paint_trim', c)
    # the leaf hangs on the south jamb at the VESTIBULE face and stands open at 90 degrees along the bath wall;
    # hinges, stop beads, latch and strike follow it to the vestibule side of the frame
    leaf = RS.v19_suite_entry_leaf()
    out['suite entry'] = {'opening z': _r((e0, e1)), 'head': eh, 'was z': _r((o0, o1)),
                          'old door parts removed': gone, 'hinge': RS.SUITE_ENTRY_HINGE, 'face': RS.V19_SUITE_ENTRY_FACE,
                          'swing': RS.V19_SUITE_ENTRY_SWING, 'open deg': RS.V19_SUITE_ENTRY_OPEN_DEG,
                          'leaf': _hinged_door(ctx, 'Primary suite entry', leaf, eh, lever=RS.SUITE_ENTRY_LEVER),
                          'leaf off the bath wall': round(kz1 - leaf['aabb'][5], 3),
                          'walls': {'north': _r(bbox(en)), 'header': _r(bbox(eh_ob)), 'south': _r(bbox(es))},
                          'hall closet door': 'not built: the wall is whole z %.3f..%.3f' % (e1, bbox(es)[5])}
    # (Shell piece 1902 `Bedroom 2 entry`, whose west end this step used to carry to this wall's hall face, is not
    # touched here any more: it is the north area's.)

    # ------------------------------------------------------------ 7. baseboards
    P, S = SKIRT_PROUD, SKIRT_SUNK
    src = _need(_one(r'^\d+ Painted skirting — Walk-in closet — west wall$'), "the closet's west baseboard")
    sy0, sy1 = bbox(src)[2:4]
    sk = {}

    def skirt(name, x0, x1, z0, z1, block=False):
        nm = f'Primary closet plinth block {name}' if block else f'Painted skirting — {name}'
        return _like(src, nm, x0, x1, sy0, sy1, z0, z1)

    def named(pat, pick, what):
        return _need(_one(r'^\d+ ' + pat, pick), what)
    dz = nz0 - oz0                                                 # the bedroom's south wall moved by this much
    la, lb = dx0 - cl, dx1 + cl                      # outer edges of the closet door's liners: x 3.242 and 5.802
    ba, bb_ = b0 - bl_, b1 + bl_                     # ... and of the bath door's: x 6.826 and 9.386
    # bedroom face of the bedroom's south wall: the room's two families of runs move with the wall and run on to its
    # east end; the west wall's second family follows to the new corner. Each run stops at the closet door's west
    # liner and a copy of it runs from the east liner to the wall's east end
    moved = 0
    for pat in (r'Primary south retained — (painted baseboard|baseboard top reveal)$',
                r'Painted skirting — Retained wall over primary closet$'):
        for ob in [o for o in find(r'^\d+ ' + pat, COLL_SHELL) if len(o.data.vertices) == 8 and bbox(o)[5] < oz0 + 0.01]:
            b = bbox(ob)
            # (the two families lie one over the other: the first ends 0.002 ft short of the liners, so that no two of
            # their end faces lie in one plane where they show beside the casing)
            first = pat.startswith('Primary south')
            e = 0.002 if first else 0.0
            _reshape(ob, b[0], la - e, b[2], b[3], b[4] + dz, b[5] + dz)
            side = ' (east of the closet door)' if first else ' (bedroom face, east of the closet door)'
            _like(ob, re.sub(r'^\d+ ', '', ob.name) + side, lb + e, wx1, b[2], b[3], b[4] + dz, b[5] + dz)
            moved += 1
    for ob in find(r'^\d+ Primary west — (painted baseboard|baseboard top reveal)$', COLL_SHELL):
        b = bbox(ob)
        if abs(b[5] - (oz0 - 0.043)) < 0.03:
            _end(ob, 'z', b[5], b[5] + dz, f'bedroom west baseboard {ob.name!r}')
            moved += 1
    sk['bedroom runs moved / carried on'] = moved
    # v8 repair: the room's second family on the EAST wall ended at the old room depth (z 12.445), 0.78 ft short of the
    # bedroom's new south line, on a wall that now runs on plain (no header, no jamb) into the vestibule: a 1 mm step and
    # the end of the reveal line on a plain wall. It is carried on to the suite entry's north jamb liner, where the
    # shell's run behind it ends too.
    east = 0
    for ob in find(r'^\d+ Primary east — (painted baseboard|baseboard top reveal)$', COLL_SHELL):
        b = bbox(ob)
        if len(ob.data.vertices) == 8 and abs(b[5] - (oz0 - 0.03)) < 0.03:
            _end(ob, 'z', b[5], e0 - ln2, f'bedroom east baseboard {ob.name!r}')
            east += 1
    sk['bedroom east runs carried to the entry jamb'] = east
    # v8 integrate: only the run on the wall's BEDROOM face, which has just been moved. The run on its closet face
    # carries the same name and still stands at the sixth round's place (z 12.83..12.91) at this point, so the block
    # started there and stood 0.39 ft out of the corner, free on the bedroom floor.
    zb = min([bbox(o)[4] for o in find(r'^\d+ Painted skirting — Retained wall over primary closet$', COLL_SHELL)
              if nz0 - 0.2 < bbox(o)[4] and bbox(o)[5] < nz0 + 0.01] or [nz0 - P])
    skirt('NE (bedroom opening)', wx1, wx1 + P, zb, nz0, block=True)
    # the closet: north (the shell's run on the wall's closet face, from the west corner to the closet door's west
    # liner, and a new run from its east liner to the east wall), west (the shell's run, cut to the room), south (the
    # shell's run of the old bath wall's closet face: the wall is solid, it runs to the east wall), east (one run
    # from the north run to the east upright of the closet's south hanging run, z 17.200: that upright, x 6.163 ..
    # 6.223, stands against the wall since the wall moved 1 in west, so the board ends on its north face)
    n_in = named(r'Painted skirting — Retained wall over primary closet$', lambda b: oz1 - 0.02 < b[4] < oz1 + 0.05,
                 "closet north baseboard")
    b = bbox(n_in)
    _reshape(n_in, b[0], la, b[2], b[3], cz0 - S, cz0 + P)
    skirt('Primary closet north wall, closet face, east of the door', lb, cx1, cz0 - S, cz0 + P)
    b = bbox(src)
    _reshape(src, b[0], b[1], b[2], b[3], cz0 + P, cz1 - P)
    s_in = named(r'Painted skirting — Ensuite north / closet south$', lambda b: b[5] < q0 + 0.01, "old bath wall's closet-face baseboard")
    b = bbox(s_in)
    _reshape(s_in, b[0], cx1, b[2], b[3], cz1 - P, cz1 + S)
    ze = RS.V19_SUITE_CLOSET_SOUTH_RUN_Z0
    if not cz0 + 1.0 < ze < cz1 - P or RS.V19_SUITE_CLOSET_SOUTH_RUN_X1 > cx1:
        raise RuntimeError(f"the closet's south hanging run does not stand against the east wall: its upright ends at "
                           f"x {RS.V19_SUITE_CLOSET_SOUTH_RUN_X1}, z from {ze}; the wall's face is x {cx1}")
    skirt('Primary closet east wall, closet face', cx1 - P, cx1 + S, cz0 + P, ze)
    sk['closet east wall, closet face z'] = _r((cz0 + P, ze))
    # the vestibule: west (one run from the outside corner at the bedroom to the south wall's run), south (a plinth
    # block from the closet wall's face to the bath door's west liner, 2 1/4 in: bl/revisions.skirting_trim removes
    # a baseboard run between 0.10 and 0.15 ft long; a run east of the door), east (the shell's runs on the hall
    # wall's vestibule face go to the suite entry's liners).
    # In both south corners the SOUTH wall's piece runs into the corner, to the side wall's face, and the side
    # wall's run ends on it. (Each used to stop at the other's face, which left the corner's 0.05 x 0.05 ft column
    # empty: a dark square at the top of the boards beside the bath door's west liner.)
    skirt('Primary closet east wall, vestibule face', wx1 - S, wx1 + P, nz0, kz1 - P)
    skirt('SW of the vestibule (bath door west jamb)', wx1 - S, ba, kz1 - P, kz1 + S, block=True)
    skirt('Vestibule south wall', bb_, kx1 + S, kz1 - P, kz1 + S)
    for pat, pick, k, new, what in (
            (r'east wall — no', lambda b: b[1] < ex_0 + 0.02, 5, e0 - ln2, 'vestibule east run N, south end'),
            (r'east wall — no', lambda b: b[1] < ex_0 + 0.02, 4, oz1 - 0.2, 'vestibule east run N, north end'),
            (r'east wall — no', lambda b: b[0] > ex_1 - 0.02 and b[5] > e0 - 1.0, 5, e0 - ln2, 'hall run N, south end')):
        # (names are cut at 60 characters)
        ob = _one(r'^\d+ Painted skirting — Aligned primary-suite ' + pat, pick)
        if ob is None:
            sk[what] = 'not found'
            continue
        _end(ob, 'z', bbox(ob)[k], new, what)
        sk[what] = round(new, 3)
    nook_s = named(r'Painted skirting — Aligned primary-suite east wall — so', lambda b: b[1] < ex_0 + 0.02, 'vestibule east run S')
    b = bbox(nook_s)
    _reshape(nook_s, b[0], b[1], b[2], b[3], e1 + ln2, kz1 - P)
    # hall face: the shell's run south of the old opening starts on the suite entry's south liner and runs through to
    # the corner at the shared bath's north wall (the hall closet's door is closed up)
    hall_s = named(r'Painted skirting — Aligned primary-suite east wall — so', lambda b: b[0] > ex_1 - 0.02, 'hall run S')
    b = bbox(hall_s)
    _reshape(hall_s, b[0], b[1], b[2], b[3], e1 + ln2, b[5])
    sk['hall face'] = {'south of the suite entry': _r(bbox(hall_s)[4:6])}
    # the hall face north of the entry: the shell builds that run in two pieces that stop 0.02 ft short of each other
    # (a joint of the concept's walls); the wall is one piece, so the northern piece runs on to the southern one
    hall_n = _one(r'^\d+ Painted skirting — Aligned primary-suite east wall — no', lambda b: b[0] > ex_1 - 0.02)
    if hall_n is not None:
        z_n = bbox(hall_n)[4]
        for ob in find(r'^\d+ Painted skirting — ', COLL_SHELL):
            b = bbox(ob)
            if ob is not hall_n and len(ob.data.vertices) == 8 and abs(b[0] - bbox(hall_n)[0]) < 0.01 and 0.005 < z_n - b[5] < 0.08:
                _end(ob, 'z', b[5], z_n, f'hall run {ob.name!r}, south end')
                sk['hall run joint closed at z'] = round(z_n, 3)
    # the former hall closet (the east part of the bath's linen niche): the shared bath's north wall keeps its run
    # (the south side), which starts at the west run; runs on the west side (the ninth round's wall piece that the
    # bath's revision opens: bl/revisions.skirting_trim then removes the run), the north side and, the door being
    # closed up, the whole east side
    s_hall = named(r'Painted skirting — Shared bathroom north / walk-in sou', lambda b: b[5] < q0 + 0.01, "shared bath wall's north-face run")
    zs = bbox(s_hall)[4]
    # (0.005 ft into the west run: bl/revisions.skirting_trim samples a run every 0.05 ft from its start, and this
    # start keeps the samples, and with them the run's trimmed end in the hall, where the seventh round had them)
    _end(s_hall, 'x', bbox(s_hall)[0], hx0 + P - 0.005, "shared bath wall's north-face run, west end")
    skirt('Primary bath linen niche, west (wall extension)', hx0 - S, hx0 + P, hz0 + P, zs)
    skirt('Primary bath linen niche, north', hx0 + P, hx1 - P, hz0 - S, hz0 + P)
    skirt('Primary bath linen niche, east (hall wall)', hx1 - P, hx1 + S, hz0 + P, zs)
    # the bath's faces of the walls keep the shell's baseboard section (the bath's finish covers it): the old north
    # wall's bath-face run moves with the wall and ends at the door's west liner, a new piece goes east of the door,
    # the east wall's run is carried north, and the west wall's run continues south of the closet / bath wall. The
    # shared bath's side of its north wall keeps its run from the bath's east wall on.
    n_bath = named(r'Painted skirting — Ensuite north / closet south$', lambda b: b[4] > q1 - 0.02, "old bath wall's bath-face baseboard")
    b = bbox(n_bath)
    tb = b[5] - q1                                                 # how far that section stands off the wall
    _reshape(n_bath, b[0], ba, b[2], b[3], bz1 - S, bz1 + tb)
    e_bath = named(r'Painted skirting — Original bath / ensuite divider$', lambda b: b[1] < ex0 + 0.02, "bath east wall's bath-face baseboard")
    eb_ = bbox(e_bath)
    _like(n_bath, 'Painted skirting — Primary bath north wall, east of the door', bb_, eb_[0], b[2], b[3], bz1 - S, bz1 + tb)
    _like(e_bath, 'Painted skirting — Primary bath east wall north extension', eb_[0], eb_[1], eb_[2], eb_[3], bz1 + tb, eb_[4])
    _like(src, 'Painted skirting — Walk-in closet — west wall (primary bath)', *bbox(src)[:4], bz1 + tb, RS.SUITE_BATH_EAST_WALL_OLD_Z0 - 0.02)
    s_shared = named(r'Painted skirting — Shared bathroom north / walk-in sou', lambda b: b[4] > q1 - 0.02, "shared bath wall's south-face run")
    # v8 repair: it ends 0.005 ft INSIDE the bath's east wall (was ex1 + P, 0.05 ft inside the shared bath): the run is
    # whole on the shared bath's side, as in the live build, and its start stays on bl/revisions.skirting_trim's 0.05 ft
    # sample grid (9.48 + 12 x 0.05), so the trim of its east end cannot move either.
    _end(s_shared, 'x', bbox(s_shared)[0], ex1 - 0.005, "shared bath wall's south-face run, west end")
    sk['section y'] = _r((sy0, sy1))
    out['baseboards'] = sk

    # ------------------------------------------------------------ 8. what is not built any more
    # The suite entry's baseboard stop stood in the hall behind the folded-back leaf; the leaf swings into the
    # vestibule now and stands free at 90 degrees. The attic access hatch in the vestibule's ceiling is not on the
    # new sheet: nothing is built there and the ceiling slab is whole (it was never cut).
    out['suite entry']['in the hall'] = 'nothing of the door (no leaf, no baseboard stop)'
    out['attic hatch'] = 'not built: the vestibule ceiling is whole'
    out['bedroom clear'] = _r(RS.SUITE_BEDROOM_CLEAR)
    out['closet clear'] = _r(RS.V19_SUITE_CLOSET_CLEAR)
    out['vestibule clear'] = _r(RS.V19_SUITE_VESTIBULE_CLEAR)
    return out
