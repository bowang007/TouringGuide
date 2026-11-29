"""Primary suite: the walls and doors of the zone south of the bed, as the architect's Option B divides it (ninth
round, 2026-11-29; sizes/optionB.pdf, sheet SKA005; bl/revision_spec.SUITE_*). Runs inside Blender AFTER the warp,
from bl/revisions.suite_rooms, so every number here is SCENE feet on the architect's plan.

The sixth round had divided an 8 ft zone after sheet SKA002 (closet 6'-1" x 8'-0", vestibule, sliding suite entry,
a hinged bath door from the vestibule). Now, starting again from the pieces the shell builds:

* the BEDROOM's south wall (shell piece 1836) stands 9 in further south, z 13.225 / 13.585, and runs from the west
  wall to x 8.142; the header over the old bedroom opening (1901) goes: east of the wall the bedroom is open into
  the ENTRY NOOK (x 8.142..11.308) up to the ceiling;
* the WALK-IN CLOSET's east wall, x 7.725 / 8.142 (5 in), z 13.585..18.585, in three pieces (the door pocket, the
  header, the return south of the door): copies of 1836, so they keep its `scene_index` (web bake class 'wall') and
  the interior paint on every face;
* the closet / BATH wall, z 18.585 / 18.945: one straight wall from the west wall to the hall wall. The shell's
  bath north wall (1885 and its door header 1903) is moved 2'-3" north onto it and a new piece runs on east of the
  bath door across the nook's south end; the shared bath's north wall (1845) keeps its place and ends on the bath's
  east wall, which a new piece carries north to the new wall. The bath-side faces are plain painted wall with the
  shell's baseboard section: the bath's own finish (bl/zones/baths_primary.py) goes on them;
* two POCKET doors in the closet's south-east corner, 2'-6" x 6'-8", each with a full strike jamb, a split jamb at
  the pocket mouth, split head trim with the black track between, the flush leaf standing 0.30 ft out of the pocket
  with a flush pull on both faces and an edge pull, two floor guides: nook -> closet in the east wall (the leaf
  slides north) and closet -> bath in the south wall (the leaf slides west; an oak saddle between the closet's oak
  and the bath's tile);
* the SUITE ENTRY (D09) in the hall wall: the three shell pieces are reshaped onto the 2'-8" opening z 15.428..18.095
  (the shell's trims, leaf and lever go), painted jamb liners and head trim like the house's other doors, and a
  flush leaf hinged on the south jamb at the nook face, standing open at 90 degrees along the nook's south wall,
  with three black butt hinges and a lever on each face. (The sixth round's sliding panel, track and floor guide on
  the hall face are not built any more.)
* the HALL CLOSET between the bath's east wall and the hall wall: its door opening z 18.945..20.612 cut into the
  hall wall (a header and a south return, copies of the wall), liners and head trim, a flush leaf hinged on the
  south jamb at the hall face, shown closed, with hinges and a bar pull; baseboards inside. Its shelves are the
  zone's (bl/zones/primary_suite.py);
* baseboards: the shell's runs are carried to the new corners and jambs and new runs (copies of the closet's west
  run) go along every new face; the outside corner at the bedroom's opening gets a plinth block
  (bl/revisions.skirting_trim would cut a run that turned the corner);
* the attic access hatch in the nook's ceiling (a painted panel in a thin frame; nothing is cut), where it was.

The bedroom's two west windows are bl/revisions.primary_bedroom_windows. The closet's interior, the nook's mirror
and light and the bedroom's furniture are the zone's: bl/zones/primary_suite.fit_out, called by
bl/revisions.suite_fit_out.
"""
import re

from .. import revision_spec as RS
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


def _pocket_door(ctx, tag, axis, faces, proud, door, head, ln, slot, leaf, pull, saddle_y=None):
    """A sliding pocket door whose pocket lies on the low side of the opening. `axis` = the direction the opening
    runs along ('x' or 'z'); `faces` = the wall's two faces across it (low, high), `proud` = how far the liners stand
    off each; `door` = (pocket jamb, strike jamb). Names carry `tag` and the side of each face (`sides`)."""
    c = COLL_OPEN
    (b0, b1), (p0, p1), (d0, d1) = faces, proud, door
    bc = (b0 + b1) / 2
    names = {'x': ('closet', 'bath'), 'z': ('closet', 'nook')}[axis]

    def box(name, a0, a1, y0, y1, c0, c1, mat):
        a0, a1, c0, c1 = min(a0, a1), max(a0, a1), min(c0, c1), max(c0, c1)
        if axis == 'x':
            return ctx.box(name, a0, a1, y0, y1, c0, c1, mat, c)
        return ctx.box(name, c0, c1, y0, y1, a0, a1, mat, c)
    box(f'{tag} door jamb (strike)', d1 - ln, d1 + ln, 0.0, head - 0.08, b0 - p0, b1 + p1, 'paint_trim')
    for side, c0, c1 in ((names[0], b0 - p0, bc - slot), (names[1], bc + slot, b1 + p1)):
        box(f'{tag} door jamb (pocket, {side} half)', d0 - ln, d0 + ln, 0.0, head - 0.08, c0, c1, 'paint_trim')
        box(f'{tag} door head trim ({side} half)', d0 - ln, d1 + ln, head - 0.08, head + 0.06, c0, c1, 'paint_trim')
    box(f'{tag} door pocket track', d0 - ln, d1 - ln, head - 0.045, head + 0.06, bc - slot, bc + slot, 'black_metal')
    # the slot the leaf runs in, dark, on the pocket wall's end face between the two jamb halves
    box(f'{tag} door pocket slot', d0 - 0.004, d0 + 0.006, 0.0, head - 0.045, bc - slot, bc + slot, 'paint_black')
    ctx.box_c(leaf['name'], leaf['center'], leaf['size'], leaf['rot'], 'door_slab', c, bevel=0.006, segments=2)
    lead, th = leaf['lead'], (leaf['size'][2] if axis == 'x' else leaf['size'][0])
    f0, f1 = bc - th / 2, bc + th / 2                                     # the leaf's two faces
    inset, py0, py1 = pull
    for side, f, s in ((names[0], f0, -1.0), (names[1], f1, 1.0)):       # flush pulls: a black cup let into each face
        box(f'{tag} door flush pull ({side} face)', lead - inset - 0.045, lead - inset + 0.045, py0, py1,
            f - s * 0.012, f + s * 0.0025, 'black_metal')
        box(f'{tag} door flush pull cup ({side} face)', lead - inset - 0.022, lead - inset + 0.022, py0 + 0.05, py1 - 0.05,
            f - s * 0.012, f + s * 0.004, 'paint_black')
    box(f'{tag} door edge pull', lead - 0.01, lead + 0.003, 3.08, 3.42, bc - 0.022, bc + 0.022, 'black_metal')
    gy = saddle_y or 0.0
    for side, g in ((names[0], f0 - 0.019), (names[1], f1 + 0.004)):     # nylon guides either side of the leaf
        box(f'{tag} door floor guide ({side} side)', d0 + ln, d0 + ln + 0.035, 0.0, gy + 0.075, g, g + 0.015, 'black_metal')
    if saddle_y is not None:
        sd = box(f'{tag} door saddle', d0 + ln, d1 - ln, -0.005, saddle_y, b0 - p0, b1 + p1, 'white_oak_veneer')
        ctx.add_bevel(sd, 0.012, 2)
    return {'opening': _r((d0, d1)), 'head': head, 'leaf': _r(leaf['aabb']), 'shown': round(lead - d0, 3),
            'clear passage': round(d1 - ln - lead, 3)}


def _hinged_door(ctx, tag, leaf, lever=None, pull=None):
    """A flush leaf (dict from revision_spec._suite_hinged_leaf) with the house's black hardware: three butt hinges
    (barrels with ball tips on the pin axis and a plate on the leaf's hinge edge), a lever on each face that points
    to the hinge (`lever` = inset from the free edge, height) or a bar pull on the swing-side face (`pull` = inset,
    y0, y1)."""
    from .. import laundry
    c = COLL_OPEN
    ctx.box_c(leaf['name'], leaf['center'], leaf['size'], leaf['rot'], 'door_slab', c, bevel=0.006, segments=2)
    kit = laundry.Kit(ctx, c, None)
    (ox, oz), (ax, az), (tx, tz) = leaf['corner'], leaf['along'], leaf['through']
    px, pz = leaf['pivot']
    w, _, th = leaf['size']

    def pt(u, y, v):                                     # u along the leaf from its hinge edge, v through it from its swing-side face
        return (ox + ax * u + tx * v, y, oz + az * u + tz * v)
    r, hh, pw, pt_t = 0.021, 0.146, 0.09, 0.005          # 1/2 in barrels, 3 1/2 in high
    for i, yh in enumerate(RS.SUITE_DOOR_HINGE_Y):
        kit.cyl(f'{tag} door hinge {i}', (px, yh - hh, pz), (px, yh + hh, pz), r, 'black_metal', 20)
        for k, ya in enumerate((yh - hh - 0.02, yh + hh)):
            kit.cyl(f'{tag} door hinge {i} tip {k}', (px, ya, pz), (px, ya + 0.02, pz), r * 0.7, 'black_metal', 16)
        ctx.box_c(f'{tag} door hinge {i} plate leaf', pt(-pt_t / 2 + 0.001, yh, 0.004 + pw / 2), (pt_t, 2 * hh, pw),
                  leaf['rot'], 'black_metal', c)
    if lever is not None:
        inset, yl = lever
        ul = w - inset
        for side, v0, sg in (('swing side', 0.0, -1.0), ('far side', th, 1.0)):
            kit.cyl(f'{tag} door lever {side} rose', pt(ul, yl, v0), pt(ul, yl, v0 + sg * 0.02), 0.085, 'black_metal', 32)
            kit.cyl(f'{tag} door lever {side} neck', pt(ul, yl, v0), pt(ul, yl, v0 + sg * 0.17), 0.03, 'black_metal', 20)
            kit.cyl(f'{tag} door lever {side} bar', pt(ul + 0.02, yl, v0 + sg * 0.15), pt(ul - 0.38, yl, v0 + sg * 0.15),
                    0.024, 'black_metal', 20)
    if pull is not None:
        inset, y0, y1 = pull
        up, off = w - inset, 0.085
        kit.cyl(f'{tag} door pull', pt(up, y0, -off), pt(up, y1, -off), 0.016, 'black_metal', 20)
        for k, yp in enumerate((y0 + 0.07, y1 - 0.07)):
            kit.cyl(f'{tag} door pull post {k}', pt(up, yp, 0.0), pt(up, yp, -off), 0.012, 'black_metal', 16)
            kit.cyl(f'{tag} door pull rose {k}', pt(up, yp, 0.0), pt(up, yp, -0.008), 0.026, 'black_metal', 20)
    return _r(leaf['aabb'])


def build(ctx):
    out = {}
    cx0, cx1, cz0, cz1 = RS.SUITE_CLOSET_CLEAR
    wx0, wx1 = RS.SUITE_CLOSET_WALL_X
    kx1, kz1 = RS.SUITE_NOOK_CLEAR[1], RS.SUITE_NOOK_CLEAR[3]
    hx0, hx1, hz0 = RS.SUITE_HALL_CLOSET_CLEAR[:3]
    box = ctx.box
    c = COLL_OPEN

    # ------------------------------------------------------------ 1. the bedroom's south wall, 9 in further south
    north = _need(_one(rf'^\d+ {re.escape(RS.SUITE_NORTH_WALL)}$'), 'wall between bedroom and closet')
    header = _need(_one(rf'^\d+ {re.escape(RS.SUITE_NORTH_HEADER[:44])}'), 'header over the bedroom opening')
    nb, hb = bbox(north), bbox(header)
    nz0, nz1 = RS.SUITE_NORTH_WALL_Z
    oz0, oz1 = RS.SUITE_NORTH_WALL_OLD_Z
    if max(abs(nb[4] - oz0), abs(nb[5] - oz1), abs(nb[1] - RS.SUITE_NORTH_WALL_OLD_X1), abs(hb[0] - nb[1])) > 0.02 \
            or abs(nz1 - cz0) > 1e-6 or abs(RS.SUITE_NORTH_WALL_X1 - wx1) > 1e-6:
        raise RuntimeError(f'bedroom / closet wall is not where the spec expects it: {_r(nb)}, header {_r(hb)}')
    _reshape(north, nb[0], wx1, nb[2], nb[3], nz0, nz1)
    _paint_all(north)
    remove([header])
    out['bedroom south wall 1836'] = {'box': _r(bbox(north)), 'was z': _r((oz0, oz1)), 'header 1901': 'removed',
                                      'opening to the nook x': _r(RS.SUITE_BED_OPENING_X)}

    # ------------------------------------------------------------ 2. the closet's east wall
    ceil = [ceiling_y(x, z) for x in (cx0 + 0.5, wx0 + 0.2, wx1 + 0.5, 10.8) for z in (cz0 + 0.3, 16.0, cz1 - 0.3)]
    top = max(RS.SUITE_CEILING, max(ceil))
    out['ceiling y'] = [round(min(ceil), 3), round(max(ceil), 3)]
    walls = {}
    for name, x0, x1, y0, y1, z0, z1 in RS.suite_closet_walls():
        y1 = top if y1 == RS.SUITE_CEILING else y1
        z1 = z1 + EMBED if abs(z1 - cz1) < 1e-6 else z1          # into the closet / bath wall
        walls[name] = _like(north, name, x0, x1, y0, y1, z0, z1)   # (its north end butts on the wall 1836, flush with
        _paint_all(walls[name])                                    # that wall's east end: no face of one lies in the other's)
    out['closet east wall'] = {n: _r(bbox(o)) for n, o in walls.items()}

    # ------------------------------------------------------------ 3. the closet / bath wall and the bath's east wall
    bz0, bz1 = RS.SUITE_BATH_WALL_Z
    q0, q1 = RS.SUITE_BATH_WALL_OLD_Z
    j0, j1 = RS.SUITE_BATH_WALL_OLD_X
    b0, b1 = RS.SUITE_BATH_DOOR_X
    ex0, ex1 = RS.SUITE_BATH_EAST_WALL_X
    west, hdr, east = (_need(_one(rf'^\d+ {re.escape(n)}$'), f'bath north wall piece {n!r}') for n in RS.SUITE_BATH_WALL_OLD)
    div = _need(_one(rf'^\d+ {re.escape(RS.SUITE_BATH_EAST_WALL)}$'), "the bath's east wall")
    wb, qb, eb, db = bbox(west), bbox(hdr), bbox(east), bbox(div)
    off = max(abs(wb[1] - j0), abs(qb[0] - j0), abs(qb[1] - j1), abs(eb[0] - j1), abs(wb[4] - q0), abs(wb[5] - q1),
              abs(eb[4] - q0), abs(eb[5] - q1), abs(db[0] - ex0), abs(db[1] - ex1), abs(db[4] - RS.SUITE_BATH_EAST_WALL_OLD_Z0))
    if off > 0.02:
        raise RuntimeError(f"the bath's north / east walls are not where the spec expects them: {_r(wb + qb + eb + db)}")
    rows = {r[0]: r[1:] for r in RS.suite_bath_walls()}
    _reshape(west, wb[0], b0, wb[2], top, bz0, bz1)                 # 1885: the pocket wall west of the bath door
    _reshape(hdr, b0, b1, RS.SUITE_BATH_DOOR_HEAD, top, bz0, bz1)    # 1903: the header over it
    east_new = _like(west, 'Primary bath north wall east of the door', b1, RS.SUITE_BATH_WALL_X1 + EMBED, wb[2], top, bz0, bz1)
    ext = _like(div, 'Primary bath east wall north extension', ex0, ex1, db[2], db[3], bz1 - EMBED, db[4])
    _end(east, 'x', eb[0], ex1 - EMBED, "shared bath's north wall 1845, west end")     # it ends in the bath's east wall
    for ob in (west, hdr, east, east_new, ext):
        _paint_all(ob)
    gone = remove(find(r'^\d+ Primary bathroom privacy door', COLL_OPEN)) + remove(find(r'^ps D08 '))
    out['closet / bath wall'] = {'1885': _r(bbox(west)), '1903': _r(bbox(hdr)), 'east of the door': _r(bbox(east_new)),
                                 'bath east wall extension': _r(bbox(ext)), '1845 (shared bath north wall)': _r(bbox(east)),
                                 'was z': _r((q0, q1)), 'old bath door parts removed': gone,
                                 'spec': {k: _r(v) for k, v in rows.items()}}

    # ------------------------------------------------------------ 4. the two pocket doors
    out['closet door'] = _pocket_door(ctx, 'Primary closet', 'z', (wx0, wx1), (RS.SUITE_CLOSET_DOOR_LINER_PROUD,) * 2,
                                      RS.SUITE_CLOSET_DOOR_Z, RS.SUITE_CLOSET_DOOR_HEAD, RS.SUITE_CLOSET_DOOR_LINER,
                                      RS.SUITE_CLOSET_SLOT, RS.suite_closet_leaf(), RS.SUITE_CLOSET_PULL)
    out['bath door'] = _pocket_door(ctx, 'Primary bath', 'x', (bz0, bz1), RS.SUITE_BATH_DOOR_LINER_PROUD,
                                    RS.SUITE_BATH_DOOR_X, RS.SUITE_BATH_DOOR_HEAD, RS.SUITE_BATH_DOOR_LINER,
                                    RS.SUITE_BATH_SLOT, RS.suite_bath_leaf(), RS.SUITE_CLOSET_PULL, RS.SUITE_BATH_SADDLE_Y)

    # ------------------------------------------------------------ 5. the hall wall: suite entry (D09), hall closet door
    ex_0, ex_1 = RS.SUITE_ENTRY_WALL_X
    e0, e1 = RS.SUITE_ENTRY_Z
    g0, g1 = RS.SUITE_HALL_CLOSET_DOOR_Z
    o0, o1 = RS.SUITE_ENTRY_OLD_Z
    eh, gh = RS.SUITE_ENTRY_HEAD, RS.SUITE_HALL_CLOSET_DOOR_HEAD
    en = _need(_one(r'^\d+ Aligned primary-suite east wall — north$'), 'suite entry wall, north piece')
    es = _need(_one(r'^\d+ Aligned primary-suite east wall — south$'), 'suite entry wall, south piece')
    eh_ob = _need(_one(r'^\d+ Aligned primary-suite entry header$'), 'suite entry header')
    enb, esb, ehb = bbox(en), bbox(es), bbox(eh_ob)
    if max(abs(enb[5] - o0), abs(esb[4] - o1), abs(enb[0] - ex_0), abs(enb[1] - ex_1), abs(ehb[2] - eh),
           abs(esb[5] - RS.SUITE_BATH_EAST_WALL_OLD_Z0)) > 0.02 or abs(g0 - hz0) > 1e-6:
        raise RuntimeError(f'suite entry wall is not where the spec expects it: {_r(enb)}, {_r(esb)}, {_r(ehb)}')
    _end(en, 'z', enb[5], e0, 'suite entry wall north piece, south end')
    _reshape(eh_ob, ehb[0], ehb[1], ehb[2], ehb[3], e0, e1)
    hall_hdr = _like(eh_ob, 'Hall closet door header', ehb[0], ehb[1], gh, ehb[3], g0, g1)
    hall_ret = _like(es, 'Hall closet door wall south return', esb[0], esb[1], esb[2], esb[3], g1, esb[5])
    _reshape(es, esb[0], esb[1], esb[2], esb[3], e1, g0)             # 3154: the pier between the two doors
    for ob in (en, es, eh_ob, hall_hdr, hall_ret):
        _paint_all(ob)
    gone = remove(find(r'^\d+ Aligned primary-suite entry trim', COLL_OPEN))
    gone += remove(find(r'^\d+ Primary suite entrance door', COLL_OPEN))
    ln2, ow2 = RS.SUITE_ENTRY_LINER, RS.SUITE_ENTRY_LINER_PROUD
    for tag, (a0, a1), hd in (('Primary suite entry', (e0, e1), eh), ('Hall closet door', (g0, g1), gh)):
        box(f'{tag} jamb N', ex_0 - ow2, ex_1 + ow2, 0.0, hd - 0.08, a0 - ln2, a0 + ln2, 'paint_trim', c)
        box(f'{tag} jamb S', ex_0 - ow2, ex_1 + ow2, 0.0, hd - 0.08, a1 - ln2, a1 + ln2, 'paint_trim', c)
        box(f'{tag} head trim', ex_0 - ow2, ex_1 + ow2, hd - 0.08, hd + 0.06, a0 - ln2, a1 + ln2, 'paint_trim', c)
    leaf = RS.suite_entry_leaf()
    out['suite entry'] = {'opening z': _r((e0, e1)), 'head': eh, 'was z': _r((o0, o1)), 'sheet z': _r(RS.SUITE_ENTRY_SHEET_Z),
                          'old door parts removed': gone, 'hinge': RS.SUITE_ENTRY_HINGE, 'swing': RS.SUITE_ENTRY_SWING,
                          'open deg': RS.SUITE_ENTRY_OPEN_DEG,
                          'leaf': _hinged_door(ctx, 'Primary suite entry', leaf, lever=RS.SUITE_ENTRY_LEVER),
                          'leaf to the south wall': round(kz1 - leaf['aabb'][5], 3),
                          'leaf tip to the closet wall': round(leaf['aabb'][0] - wx1, 3),
                          'walls': {'north': _r(bbox(en)), 'header': _r(bbox(eh_ob)), 'pier': _r(bbox(es))}}
    cleaf = RS.suite_hall_closet_leaf()
    out['hall closet'] = {'clear': _r(RS.SUITE_HALL_CLOSET_CLEAR), 'door z': _r((g0, g1)), 'head': gh,
                          'hinge': RS.SUITE_HALL_CLOSET_DOOR_HINGE, 'swing': RS.SUITE_HALL_CLOSET_DOOR_SWING,
                          'open deg': RS.SUITE_HALL_CLOSET_DOOR_OPEN_DEG,
                          'leaf': _hinged_door(ctx, 'Hall closet', cleaf, pull=RS.SUITE_HALL_CLOSET_PULL),
                          'walls': {'header': _r(bbox(hall_hdr)), 'south return': _r(bbox(hall_ret))}}
    # a stop bead inside the closet's frame for the closed leaf to rest on (jambs and head)
    sx0, sx1 = cleaf['aabb'][0] - 0.045, cleaf['aabb'][0] - 0.004
    box('Hall closet door stop N', sx0, sx1, 0.0, gh - 0.08, g0 + ln2, g0 + ln2 + 0.03, 'paint_trim', c)
    box('Hall closet door stop S', sx0, sx1, 0.0, gh - 0.08, g1 - ln2 - 0.03, g1 - ln2, 'paint_trim', c)
    box('Hall closet door stop head', sx0, sx1, gh - 0.11, gh - 0.08, g0 + ln2, g1 - ln2, 'paint_trim', c)
    # Bedroom 2's doorless entry D12 butts on this wall's hall face: its header stopped 0.113 ft short of the wall
    b2 = _one(rf'^\d+ {re.escape(RS.SUITE_BED2_HEADER)}$')
    if b2 is not None and abs(bbox(b2)[0] - RS.SUITE_BED2_HEADER_OLD_X0) < 0.02 and bbox(b2)[4] < e0:
        _end(b2, 'x', bbox(b2)[0], ex_1, "Bedroom 2 entry header, west end")
        _paint_all(b2)
        out['Bedroom 2 entry header x'] = _r(bbox(b2)[:2])

    # ------------------------------------------------------------ 6. baseboards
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
    la, lb = RS.SUITE_CLOSET_DOOR_Z[0] - RS.SUITE_CLOSET_DOOR_LINER, RS.SUITE_CLOSET_DOOR_Z[1] + RS.SUITE_CLOSET_DOOR_LINER
    ba, bb_ = b0 - RS.SUITE_BATH_DOOR_LINER, b1 + RS.SUITE_BATH_DOOR_LINER
    # bedroom face of the bedroom's south wall: the room's two families of runs move with the wall and run on to its
    # east end; the west wall's second family follows to the new corner
    moved = 0
    for pat in (r'Primary south retained — (painted baseboard|baseboard top reveal)$',
                r'Painted skirting — Retained wall over primary closet$'):
        for ob in [o for o in find(r'^\d+ ' + pat, COLL_SHELL) if len(o.data.vertices) == 8 and bbox(o)[5] < oz0 + 0.01]:
            b = bbox(ob)
            _reshape(ob, b[0], wx1, b[2], b[3], b[4] + dz, b[5] + dz)
            moved += 1
    for ob in find(r'^\d+ Primary west — (painted baseboard|baseboard top reveal)$', COLL_SHELL):
        b = bbox(ob)
        if abs(b[5] - (oz0 - 0.043)) < 0.03:
            _end(ob, 'z', b[5], b[5] + dz, f'bedroom west baseboard {ob.name!r}')
            moved += 1
    sk['bedroom runs moved / carried on'] = moved
    # v8 repair: the room's second family on the EAST wall ended at the old room depth (z 12.445), 0.78 ft short of the
    # bedroom's new south line, on a wall that now runs on plain (no header, no jamb) into the nook: a 1 mm step and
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
    # the closet: north (the shell's run on the wall's closet face), west (the shell's run, cut to the room), south
    # (the shell's run of the old bath wall's closet face, to the bath door's liner, and a new piece east of the door),
    # east (both sides of the closet door)
    n_in = named(r'Painted skirting — Retained wall over primary closet$', lambda b: oz1 - 0.02 < b[4] < oz1 + 0.05,
                 "closet north baseboard")
    b = bbox(n_in)
    _reshape(n_in, b[0], cx1, b[2], b[3], cz0 - S, cz0 + P)
    b = bbox(src)
    _reshape(src, b[0], b[1], b[2], b[3], cz0 + P, cz1 - P)
    s_in = named(r'Painted skirting — Ensuite north / closet south$', lambda b: b[5] < q0 + 0.01, "old bath wall's closet-face baseboard")
    b = bbox(s_in)
    _reshape(s_in, b[0], ba, b[2], b[3], cz1 - P, cz1 + S)
    # (the two stubs between a door's strike jamb and a corner are plinth blocks: bl/revisions.skirting_trim removes a
    # baseboard run between 0.10 and 0.15 ft long)
    skirt('SE (bath door strike jamb)', bb_, cx1 - P, cz1 - P, cz1 + S, block=True)
    skirt('Primary closet east wall, closet face N', cx1 - P, cx1 + S, cz0 + P, la)
    skirt('Primary closet east wall, closet face S', cx1 - P, cx1 + S, lb, cz1 - P)
    # the nook: west (both sides of the closet door, from the outside corner), south, east (the shell's runs on the
    # hall wall's nook face go to the suite entry's liners)
    skirt('Primary closet east wall, nook face N', wx1 - S, wx1 + P, nz0, la)
    skirt('Primary closet east wall, nook face S', wx1 - S, wx1 + P, lb, kz1 - P)
    skirt('Entry nook south wall', wx1 + P, kx1 - P, kz1 - P, kz1 + S)
    for pat, pick, k, new, what in (
            (r'east wall — no', lambda b: b[1] < ex_0 + 0.02, 5, e0 - ln2, 'nook east run N, south end'),
            (r'east wall — no', lambda b: b[1] < ex_0 + 0.02, 4, oz1 - 0.2, 'nook east run N, north end'),
            (r'east wall — no', lambda b: b[0] > ex_1 - 0.02 and b[5] > e0 - 1.0, 5, e0 - ln2, 'hall run N, south end')):
        # (names are cut at 60 characters)
        ob = _one(r'^\d+ Painted skirting — Aligned primary-suite ' + pat, pick)
        if ob is None:
            sk[what] = 'not found'
            continue
        _end(ob, 'z', bbox(ob)[k], new, what)
        sk[what] = round(new, 3)
    nook_s = named(r'Painted skirting — Aligned primary-suite east wall — so', lambda b: b[1] < ex_0 + 0.02, 'nook east run S')
    b = bbox(nook_s)
    _reshape(nook_s, b[0], b[1], b[2], b[3], e1 + ln2, kz1 - P)
    # hall face: the shell's run south of the old opening becomes the piece south of the hall closet door; a new piece
    # stands on the pier between the two doors
    hall_s = named(r'Painted skirting — Aligned primary-suite east wall — so', lambda b: b[0] > ex_1 - 0.02, 'hall run S')
    b = bbox(hall_s)
    _reshape(hall_s, b[0], b[1], b[2], b[3], g1 + ln2, b[5])
    _like(hall_s, 'Painted skirting — Aligned primary-suite east wall — pier between the doors', b[0], b[1], b[2], b[3],
          e1 + ln2, g0 - ln2)
    sk['hall face'] = {'pier': _r((e1 + ln2, g0 - ln2)), 'south of the hall closet door': _r(bbox(hall_s)[4:6])}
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
    # the hall closet: the shared bath's north wall keeps its run (the closet's south side), which now starts at the
    # closet's west run; new runs on the west, north and east sides
    s_hall = named(r'Painted skirting — Shared bathroom north / walk-in sou', lambda b: b[5] < q0 + 0.01, "shared bath wall's north-face run")
    zs = bbox(s_hall)[4]
    # (0.005 ft into the closet's west run: bl/revisions.skirting_trim samples a run every 0.05 ft from its start, and
    # this start keeps the samples, and with them the run's trimmed end in the hall, where the seventh round had them)
    _end(s_hall, 'x', bbox(s_hall)[0], hx0 + P - 0.005, "shared bath wall's north-face run, west end")
    skirt('Hall closet west wall', hx0 - S, hx0 + P, hz0 + P, zs)
    skirt('Hall closet north wall', hx0 + P, hx1 - P, hz0 - S, hz0 + P)
    _like(src, 'Hall closet plinth block SE (door hinge jamb)', hx1 - P, hx1 + S, sy0, sy1, g1 + ln2, zs)
    # the bath's faces of the new walls keep the shell's baseboard section (the bath's tile base covers it): the old
    # north wall's bath-face run moves with the wall and ends at the door's liner, a new piece goes east of the door,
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

    # ------------------------------------------------------------ 7. attic access hatch (nook ceiling)
    ax0, ax1, az0, az1 = RS.SUITE_ATTIC_HATCH
    yc = min(ceiling_y((ax0 + ax1) / 2, (az0 + az1) / 2), top)
    fw, fp, gap = 0.085, 0.024, 0.012
    for tag, a in (('N', (ax0 - fw, ax1 + fw, az0 - fw, az0)), ('S', (ax0 - fw, ax1 + fw, az1, az1 + fw)),
                   ('W', (ax0 - fw, ax0, az0, az1)), ('E', (ax1, ax1 + fw, az0, az1))):
        box(f'Vestibule ceiling attic access frame {tag}', a[0], a[1], yc - fp, yc, a[2], a[3], 'paint_trim', c)
    box('Vestibule ceiling attic access shadow gap', ax0, ax1, yc - 0.003, yc, az0, az1, 'paint_black', c)
    box('Vestibule ceiling attic access panel', ax0 + gap, ax1 - gap, yc - 0.014, yc - 0.0015, az0 + gap, az1 - gap, 'paint_ceiling', c)
    box('Vestibule ceiling attic access latch', (ax0 + ax1) / 2 - 0.07, (ax0 + ax1) / 2 + 0.07, yc - 0.018, yc - 0.014,
        az1 - gap - 0.11, az1 - gap - 0.06, 'paint_trim', c)
    out['attic hatch'] = {'opening': _r(RS.SUITE_ATTIC_HATCH), 'ceiling y': round(yc, 3)}
    out['bedroom clear'] = _r(RS.SUITE_BEDROOM_CLEAR)
    out['closet clear'] = _r(RS.SUITE_CLOSET_CLEAR)
    out['nook clear'] = _r(RS.SUITE_NOOK_CLEAR)
    return out
