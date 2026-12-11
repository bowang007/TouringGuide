"""Owner's design changes on the architect's plan (runs inside Blender, after bl/warp.py).

All coordinates are on the NEW plan (SCENE feet, x west->east, z rear->street). Each change works on
the built objects by name, so it survives re-runs of the build:

1. Bedroom 4 (the plan's office): flat 8 ft ceiling instead of the vault.
2. Front bedroom (tour "Bedroom 3", the plan's Bedroom #2): the canted bay is glazed down to the
   floor (plaster base, outside plinth and sills removed; glass, jambs and piers run to the floor).
3. Foyer: two skylights, on the entry roof's east slope (the ridge runs down the foyer's middle):
   one over the hall section, one in the vaulted entry.
4. Primary bedroom: the large rear window becomes a two-panel sliding door to the garden.
5. Bedroom 2 (next to the primary): its rear window runs up to the ceiling (from a 2'-0" sill, third round).
6. Primary bathroom: a tall west window (clear glass, a transom at 6 ft, a 2'-0" sill since the third round),
   between the vanity and the shower; the linen cabinet that stood in front of it is gone.
7. Kitchen skylight: moved off the garage-gable ridge (where the old 4 x 3 ft unit straddled two roof
   planes) to the continuous east-facing roof plane over the sink / dishwasher run, 3'-6" x 4'-0"
   as on the architect's plan.
(8, the dining table in line with the island, is built by the kitchen zone.)

Second round (2026-11-19):
9. Primary bathroom: a 2'-0" x 2'-6" skylight over the shower.
10. The office / bedroom-3 foyer-side wall lines up with the shared bath's east wall: that is the
    conversion itself (relayout.FOYER_WALL); here only the office ceiling and the foyer skylights follow.

Third round (2026-11-19): 5 and 6 stop at a 2'-0" sill (revision_spec.TALL_SILL) instead of the floor.

Fourth round (2026-11-19, corrected by the owner on 2026-11-20):
11. Laundry closet carved out of Bedroom 4's north-east corner, opening east onto the foyer (revision_spec.LAUNDRY_*):
    2'-10" wide x 3'-0" deep inside. A 2'-6" x 6'-8" opening is cut into the Bedroom 4 / foyer wall and gets a pair of
    narrow leaves that stand wide open against the foyer wall; two new full-height walls (west, south) close it off
    from the bedroom; jamb liners, head trim, hinges, pulls, an oak threshold, baseboards on every face, a flush
    ceiling light, a recessed outlet box in the back wall and a stacked washer / dryer facing east (bl/laundry.py).
    Bedroom 4 is L-shaped after it; its desk moved into the niche beside the closet (bl/zones/bedrooms.py), which also
    hangs the picture and the hook rail on the closet's bedroom faces. (The first attempt built the closet in the
    kitchen's south-west corner; the owner rejected it and nothing of it is left.)

Sixth round (2026-11-20), the primary bath on the architect's sheet (revision_spec.BATH_* / PRIMARY_BATH_*; until
the fifth round the room was mirrored north-south):
12. bath_door: door D08 moves to the east end of the north wall, hinged on the east jamb, its leaf open against the
    east wall; the recess for the shower niche is cut into the same wall. bath_window (6): W13 at the sheet's place,
    3'-0" wide, with a mullion on the shower's south glass line. primary_bath_skylight (9): W20 over the shower in the
    north-west corner. primary_bath_fit_out: the room's finishes and fixtures, built after the warp in plan feet by
    bl/zones/baths_primary.build_room.
13. suite_rooms / suite_fit_out (revision_spec.SUITE_*): the 8 ft zone between the primary bedroom and the bath is
    divided as on the sheet. The walk-in closet is an enclosed room (6'-1" x 8'-0") behind a new 5 in wall with a
    sliding pocket door centred on it (the leaf slides south and stands 0.30 ft out of its pocket); the vestibule
    (4'-7" x 8'-0") is open to the bedroom and carries the attic access hatch; the suite entry (D09) is a 2'-8"
    opening with a sliding panel on the hall side, parked south. Geometry: bl/zones/primary_suite_rooms.py; the
    bedroom's furniture as drawn, the vestibule and the closet's fit-out: bl/zones/primary_suite.fit_out, in plan
    feet. The suite entry stands 1.66 ft south of the sheet's place (revision_spec.SUITE_ENTRY_SHEET_Z): this
    model's Bedroom 2 keeps its entry alcove where the sheet has hall.
14. bedroom3_bath_window (revision_spec.BED3_BATH_WIN_*): the Bedroom 3 bathroom's shower window W11 is taller,
    sill 3'-0", head 7'-6" (was 5'-0" / 7'-0"); width, place, frosted glazing and frame as before; the tile around
    it, the tiled jamb returns and the quartz sill are the baths zone's (bl/zones/baths.py, build_suite3).

Seventh round (2026-11-21), the owner: "Set all windows to white color, and it should have grid line for these
windows":
15. white_windows (revision_spec.WINDOW_*), the last step of all: every window and glazed door of the built model
    (W01..W15, W17 and the garden door D14; the four skylights keep their frames) gets satin white frames, sashes,
    mullions and transom bars and a grid of white bars on both faces of the glass, lites as close to 14 x 16 1/2 in
    as each sash allows; the kitchen's W08 keeps 2 x 4 lites per sash; two centre mullions go back to the middle
    of their windows; roller shades are seated on the room side of the bars; the primary bedroom slider's pull
    is white too. (The same round's refrigerator, living room and primary bath are the zones' own work, and the
    sky that stood 180 degrees off the sun is bl/lighting.py.)

Ninth round (2026-11-29), the owner: "update the model of the house based on the optionB.pdf ... pay more attention
to the primary bathroom and the walkin closet next to it" (scope: the primary suite only; sizes/optionB.pdf):
16. v8 suite. suite_rooms (revision_spec.SUITE_*; it replaces 12's bath_door and 13's suite_rooms): the bedroom 9 in
    deeper and open into a 3'-2" entry nook; the walk-in closet 7'-6" x 5'-0" with a pocket door from the nook and a
    pocket door to the bath; the closet / bath wall 2'-3" further north, running to the hall wall; the bath's east
    wall carried north to it; the suite entry a hinged door into the nook; a hall closet with its own door.
    primary_bedroom_windows: W15 and W14 as the sheet's "2640 CASE" (2'-6" x 4'-0", sill 3'-0").
17. v8 bath. The primary bath inside its walls as Option B draws it (revision_spec.BATH_*, PRIMARY_BATH_*; the owner:
    "use the design in the optionB pdf"). bath_window (6): W13 is one fixed window over the tub, 4'-0" x 3'-0" at a
    4'-0" sill (z 19.478..23.478), built like the shell's windows of that wall; the sixth round's tall window is
    closed, the wall solid and stuccoed there; the shower niche is a recess in the west wall now.
    primary_bath_skylight (9): W20 is removed; nothing is cut, the ceiling and the roof plane stay whole.
    primary_bath_fit_out: the bath's floor slab follows the room 2'-3" north; the room (9'-6" x 9'-5") is fitted
    out by bl/zones/baths_primary.build_room: freestanding tub in the north-west corner, shower in the south-west
    corner, vanity, stone and beam on the east wall, toilet in the south-east corner.

Tenth round (2026-11-30), the owner's hand-marked plan sizes/newOptionB.jpg ("What I drew by hand": the primary
suite and three skylights; nothing else changes). (v9 integrate: the three paragraphs of this round under one
heading, numbered 18 to 20 in the order apply() runs them.)
18. v9 suite. suite_rooms (revision_spec.SUITE_*; it replaces 16's): the walk-in closet 6'-1" x 5'-0" behind a wall at
    x 6.308 / 6.725, with one sliding pocket door at the north end of that wall; a 4'-7" vestibule open to the
    bedroom; the bath door a hinged door from the vestibule (x 6.925..9.425, hinge west, open along the closet
    wall), the ninth round's pocket opening closed; the suite entry's leaf on the hall face, swinging into the hall
    and folded back against the hall wall; the hall closet's door closed up, the hall face plain. suite_fit_out:
    hanging on the closet's west and south walls, a drawer / shelf tower on its north wall; the vestibule's mirror
    on its south wall.
19. v9 bath (revision_spec.BATH_*; it replaces 17's layout): the bath inside its walls is re-laid. bath_window: W13,
    the same unit, stands at z 20.85..24.85 and the shower niche follows the shower. primary_bath_fit_out:
    _bath_linen_niche takes the stretch z 18.945..20.835 out of the bath's east wall (the former hall closet
    becomes an open linen niche of the bath: head 6'-8", the bath's floor carried in); the room is fitted out by
    bl/zones/baths_primary.build_room: vanity, stone and wall beam on the north wall, toilet on the east wall,
    shower 5'-0" x 3'-0" in the south-west corner, a compact tub in the south-east corner, the niche's shelves.
    (The bath's skylight is 20.)
    v9 integrate, who owns the niche's stretch of the east wall: suite_rooms (18) still builds the ninth round's
    `Primary bath east wall north extension` whole and the painted baseboards of the former hall closet, as the
    shell every bath wall has under its finish; _bath_linen_niche (19) alone opens it (cut to the stub
    z 20.835..21.015, head, floor, the baseboard on the removed face). Either runs without the other's zone; the
    `revisions:` line reports the cut under primary_bath_fit_out / 'linen niche'.
20. v9 skylights: exactly the three skylights the owner drew (bl/skylights.py; revision_spec.PRIMARY_BATH_SKY,
    DINING_SKY, FOYER_SKY). kitchen_skylight: the skylight over the sink run (7) is removed; the dining skylight, 6'-0" x 4'-0", is cut north
    of the island, and the two cans in its footprint are re-laid south of it. foyer_skylights: the two of (3) are
    removed; one, 2'-0" x 4'-0", on the east slope between them; the slot diffuser moves north of it.
    (v9 repair, after the two reviews: the foyer can that stood 1 5/8 in beside the new well moves 6 in west,
    revision_spec.FOYER_SKY_CAN_*; the two kitchen cans the sink skylight had displaced are back,
    KITCHEN_SKY_OLD_CANS_OUT = False; in the bath the paper stands on a floor stand beside the WC,
    bl/zones/baths_primary._toilet.)
    primary_bath_skylight: a skylight again (9 was removed in the ninth round), 2'-0" x 3'-6" beside the west window.
    Each new one: holes on the lining's outer outline, a white well, a metal-clad curb with its flashing, a black
    frame, the pane with its light portal on the glass. Each removed one is simply not cut.

Sixteenth round (2026-12-07, "v16"), the owner: "I don't think it's a good idea to view the front suite to see the
toilet direct in that suite, I mean, bedroom 3, can you redesign that part?" (chosen from three drawn layouts: "A: vanity
faces the door"; scope: the Bedroom 3 bathroom and its door only; revision_spec.BED3_BATH_*):
21. bedroom3_bath_door: the bathroom's sliding pocket door is 2'-6" wide (it was 2'-11 1/4") and stands further west,
    opening x 3.630..6.130: the wall east of it is carried 0.576 ft west and covers the toilet, the pocket's faces end
    0.1425 ft further west; header, head casing, jambs, leaf and the six skirtings of this wall follow. Every piece is
    the shell's own, reshaped; nothing is added.
22. bedroom3_bath_fit_out: the bathroom's re-arranged finishes and fixtures, built after the warp in plan feet by
    bl/zones/baths_suite3.build_room: the black fluted tile, the vanity and its mirror on the north wall, on the
    door's axis; the light tile and the toilet on the east wall, in the corner beside the door; the towel bar on the
    north wall, the paper holder on the door wall. The shower and what else stayed are still built on the concept
    plan (bl/zones/baths.build_suite3).

Seventeenth round (2026-12-08, "v17 bath"), the owner: "when we enter the primary bathroom, the right hand side we
have sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all placed vertically. The
toilet is close to the window, the tub is in between, and we can see the shower directly from the door" (scope: the
primary bath's fit-out only; revision_spec.BATH_*, the constants marked "v17 bath"; it replaces 19's layout, as the
eleventh and the twelfth round did before it without an entry in this list):
23. bath_window: W13 is built as before; the shower niche is not in the west wall (BATH_SHOWER_NICHE_WALL = 'south'),
    so that wall's south solid stays one piece. primary_bath_fit_out: bl/zones/baths_primary.build_room cuts the
    niche's recess into the south wall (the wall to Bedroom 4, shell piece `Old front wall below ensuite`; the
    eleventh round's cut) and fits the room out: the vanity cabinet, the stone and the wall beam on the north wall;
    on the south wall a row of toilet (by the window wall), tub and a walk-in shower in the south-east corner, open
    toward the room's door; the linen niche's shelves.

Eighteenth round (2026-12-09, "v18 bath"), the owner, of nine small refinements of the primary bath offered on paper:
"ok put these optimization into it" (scope: nine fittings and fixtures in the seventeenth round's layout;
revision_spec.BATH_*, the constants marked "v18 bath"):
24. bath_window: W13's pane is built in two pieces that meet on the middle grid bar, the three upper lites clear and
    the three lower lites frosted (BATH_WIN_GLASS); frame, sash, liners and stone sill are built as before.
    white_windows lays the two pieces out as the one pane they make (WINDOW_PANE_PARTS), so the window's grid bars
    come out as they were. primary_bath_fit_out: bl/zones/baths_primary.build_room builds the other eight: the stay
    on the shower glass, the wall-hung toilet on its ledge, the paper holder, the towel rail under the window, the
    slot drain, the niche's light, the fan grille over the shower's entrance, the outlet in the vanity's upstand.

Repairs to the conversion run first: ceiling_seam and floor_seam close seams the slab warp opened; floor_overlap
and ceiling_overlap end two slabs on one line where they overlapped in one plane (coplanar faces of two objects
shade each other: a dark stripe on the floor across Bedroom 4 and the foyer, a dark rectangle on the foyer's
ceiling, both in front of the laundry closet); foyer_corner fills the notch in the wall corner between the foyer
and the kitchen's pantry wall and the bare strip of floor at its foot. Two general repairs run last, after every change has cut or moved walls and slabs: floor_gaps (thin
floor seams and the bare strips under door openings) and skirting_trim (baseboards cut back to the walls behind them;
its part skirting_ends keeps two boards of one wall face from ending in one plane where the end is open to the room).

Nineteenth round (2026-12-10, "v19"), the owner: "update the model and the design based on that design layout
exactly ... the pdf includes everything" (sizes/latestDesign.pdf, the architect's set of 08 DEC 2026; asked what wins
over the earlier rounds: "The PDF everywhere"). The whole house is rebuilt to the set. What that means in this file:
25. The room lines that move whole rooms are relayout.py's (the south-west wing's chain of rooms, the entry wall).
    The plan work after the warp is NOT written into this file but into the package bl/rev19: north.py, great.py and
    south.py, each with walls(ctx), ceilings(ctx), units(ctx) and baseboards(ctx), on the helpers of kit.py; the
    numbers are revision_spec's block "nineteenth round" (V19_*). The primary suite keeps its steps here under
    their names (suite_rooms, primary_bedroom_windows, bath_window, primary_slider, _bath_linen_niche, suite_fit_out,
    primary_bath_fit_out), and so does the Bedroom 3 bathroom's fit-out (bedroom3_bath_fit_out): their teams
    rewrite the bodies. New steps here: kitchen_ceiling (the ceiling slab kitchen_skylight used to build),
    outside_v19 (the roof by bl/roof.py, the garage's shell by bl/garage.py, then the four skylights),
    laundry_fit_out (the laundry closet's contents by bl/laundry.py).
26. apply() runs ONE fixed order, steps(): the repairs that still hold (ceiling_seam, ceiling_overlap, floor_seam,
    floor_overlap, foyer_corner, kitchen_ceiling, bedroom4_flat); the suite's wall steps (on the shell as the warp
    leaves it); rev19 walls for north, great, south; rev19 ceilings; rev19 units; outside_v19; the fit-out steps;
    rev19 baseboards; floor_gaps, skirting_trim; white_windows last. Every step runs in its own try / except and
    imports its module inside it, so one area's unfinished code does not stop another area's build.
27. Steps the new plan ends are not run any more; their functions stay in the file and SWITCHED_OFF names for
    each the area whose code replaces it: bay_to_floor (2), bedroom2_tall_window (5), bedroom3_bath_window (14),
    bedroom3_bath_door (21), the three skylight steps (20), entry_vault_closure, laundry_closet (11) and the
    seventh round's window rule, kept as white_windows_v7 (15).
28. white_windows: every window frame is white as before; grid bars are built only where the elevations draw
    them, in the kitchen window W08's two sashes (2 x 3 each) and the bay's centre pane (3 x 3), from
    revision_spec.V19_WINDOWS.
"""
import math
import re

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from .common import FT, ft2bl

COLL_SHELL, COLL_OPEN = 'shell', 'openings'

from .revision_spec import (BATH_OLD_HOLE_Y, BATH_WIN_Z, FOYER_CORNER_INFILL, FOYER_SKY, KITCHEN_SKY, LAUNDRY_CEILING,  # noqa: F401
                            LAUNDRY_CLEAR, LAUNDRY_DOOR_HEAD, LAUNDRY_DOOR_LINER, LAUNDRY_DOOR_LINER_PROUD,
                            LAUNDRY_DOOR_Z, LAUNDRY_HOOKUP_RECESS, LAUNDRY_HOST_WALL, LAUNDRY_HOST_WALL_X,
                            LAUNDRY_THRESHOLD_Y, LAUNDRY_WALL_T, OFFICE_CEILING, PRIMARY_BATH_SKY, SLIDER_HEAD,
                            SLIDER_X, TALL_SILL, laundry_leaves, laundry_walls)


# ------------------------------------------------------------------------------------- helpers
def _world(ob):
    me = ob.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    mw = np.array(ob.matrix_world)
    return co @ mw[:3, :3].T + mw[:3, 3], mw


def _set_world(ob, w, mw):
    if ob.data.users > 1:
        ob.data = ob.data.copy()
    inv = np.linalg.inv(mw)
    ob.data.vertices.foreach_set('co', (w @ inv[:3, :3].T + inv[:3, 3]).ravel())
    ob.data.update()


def bbox(ob):
    """(x0, x1, y0, y1, z0, z1) in SCENE feet."""
    if ob.type == 'MESH' and len(ob.data.vertices):
        w, _ = _world(ob)
        return (w[:, 0].min() / FT, w[:, 0].max() / FT, w[:, 2].min() / FT, w[:, 2].max() / FT,
                -w[:, 1].max() / FT, -w[:, 1].min() / FT)
    t = ob.matrix_world.translation
    return t.x / FT, t.x / FT, t.z / FT, t.z / FT, -t.y / FT, -t.y / FT


def find(pattern, coll=None):
    rx = re.compile(pattern, re.I)
    out = []
    for ob in bpy.data.objects:
        if not rx.search(ob.name):
            continue
        if coll and not any(c.name == coll or c.name.startswith(coll) for c in ob.users_collection):
            continue
        out.append(ob)
    return out


def remove(obs):
    n = 0
    for ob in list(obs):
        bpy.data.objects.remove(ob, do_unlink=True)
        n += 1
    return n


def map_y(ob, pairs, only_below=None):
    """Piecewise-linear remap of vertex heights (SCENE ft): pairs [(old, new), ...] sorted by old."""
    w, mw = _world(ob)
    y = w[:, 2] / FT
    xs = [a for a, _ in pairs]
    ys = [b for _, b in pairs]
    ny = np.interp(y, xs, ys, left=None, right=None)
    lo, hi = xs[0], xs[-1]
    ny = np.where(y < lo, y + (ys[0] - lo), ny)
    ny = np.where(y > hi, y + (ys[-1] - hi), ny)
    if only_below is not None:
        ny = np.where(y <= only_below, ny, y)
    w[:, 2] = ny * FT
    _set_world(ob, w, mw)


def move_face(ob, axis, old, new, tol=0.02):
    """Move every vertex whose SCENE coordinate `axis` ('x', 'y', 'z') equals `old` to `new`."""
    w, mw = _world(ob)
    k = {'x': 0, 'y': 2, 'z': 1}[axis]
    sgn = -1.0 if axis == 'z' else 1.0
    v = sgn * w[:, k] / FT
    sel = np.abs(v - old) < tol
    w[sel, k] = sgn * new * FT
    _set_world(ob, w, mw)
    return int(sel.sum())


def box(ctx, name, x0, x1, y0, y1, z0, z1, mat, coll):
    return ctx.box(name, x0, x1, y0, y1, z0, z1, mat, coll)


def _ray(origin_ft, down=True):
    dg = bpy.context.evaluated_depsgraph_get()
    o = ft2bl(*origin_ft)
    d = Vector((0, 0, -1 if down else 1))
    return bpy.context.scene.ray_cast(dg, o, d)


def roof_y(x, z, skip=()):
    """Height of the roof's top surface above (x, z): first hit from above on an exterior-shell
    roof piece (stucco walls and bay canopy skipped)."""
    o = ft2bl(x, 60.0, z)
    dg = bpy.context.evaluated_depsgraph_get()
    d = Vector((0, 0, -1))
    for _ in range(12):
        hit, loc, n, i, ob, _m = bpy.context.scene.ray_cast(dg, o, d)
        if not hit:
            return None
        if any(c.name == 'exterior_shell' for c in ob.users_collection) and ob.name not in skip \
                and not re.search(r'stucco|bay|cornice', ob.name, re.I):
            return loc.z / FT
        o = loc + d * 0.002
    return None


def ceiling_y(x, z, y0=7.2):
    """Height of the first ceiling surface above (x, y0, z)."""
    hit, loc, *_ = _ray((x, y0, z), down=False)
    return loc.z / FT if hit else 8.0


def _cut(obs, cutter):
    n = 0
    for ob in obs:
        m = ob.modifiers.new('revision cut', 'BOOLEAN')
        m.operation = 'DIFFERENCE'
        m.solver = 'EXACT'
        m.object = cutter
        bpy.context.view_layer.objects.active = ob
        with bpy.context.temp_override(object=ob, active_object=ob):
            bpy.ops.object.modifier_apply(modifier=m.name)
        n += 1
    return n


def _overlap(b, x0, x1, z0, z1, y0=-1e9, y1=1e9):
    return b[0] < x1 and b[1] > x0 and b[4] < z1 and b[5] > z0 and b[2] < y1 and b[3] > y0


def _plane_mesh(name, quads, mats, coll_name, ctx):
    """Mesh from quads given as 4 SCENE-ft points each (with a material index)."""
    bm = bmesh.new()
    for pts, mi in quads:
        vs = [bm.verts.new(ft2bl(*p)) for p in pts]
        f = bm.faces.new(vs)
        f.material_index = mi
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(ctx.mat(m))
    ob = bpy.data.objects.new(name, me)
    ctx.coll(coll_name).objects.link(ob)
    return ob


def _slab(name, corners_lo, corners_hi, mat, coll_name, ctx):
    """Closed prism between two quads (4 points each, same order), any heights."""
    q = []
    lo, hi = corners_lo, corners_hi
    q.append(([lo[3], lo[2], lo[1], lo[0]], 0))
    q.append(([hi[0], hi[1], hi[2], hi[3]], 0))
    for i in range(4):
        j = (i + 1) % 4
        q.append(([lo[i], lo[j], hi[j], hi[i]], 0))
    ob = _plane_mesh(name, q, [mat], coll_name, ctx)
    me = ob.data
    me.update()
    bm = bmesh.new()
    bm.from_mesh(me)
    # weld the six faces into one closed shell first: on loose faces recalc can't tell outside from
    # inside, and inward normals bake black for the walk model
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    return ob


# -------------------------------------------------------------------------------- skylights
# v9 skylights: every skylight is built by bl/skylights.py (kitchen_skylight, foyer_skylights and
# primary_bath_skylight below call it). The builder that stood here until the ninth round cut the ceiling to the
# clear well and stood the linings on the slab (two surfaces in one plane round every rim), left the white lining
# standing out of the roof as the curb, and put every pane's light portal at the scene's origin.


# ------------------------------------------------------------------------------------ repairs
def ceiling_seam(ctx):
    """The original house's two flat ceiling panels (west of the addition | central) met on one line
    of the concept plan. warp.py maps each slab corner with the room it borders, and the far ends of
    that line border different rooms (Bedroom 2 / the shared bath at one, the hall at the other), so
    the seam opened into a wedge up to 1.9 ft wide over Bedroom 2 and the shared bath, open to the
    attic. Put the west panel's east edge on the central panel's west edge. Runs before any skylight
    cut, while both panels are still plain 8-vertex prisms."""
    west = find(r'^\d* ?Original house ceiling west of addition')
    cen = find(r'^\d* ?Original house ceiling central panel')
    if len(west) != 1 or len(cen) != 1:
        return f'panels not found ({len(west)}, {len(cen)})'
    wc, mc = _world(cen[0])
    cx, cz = wc[:, 0] / FT, -wc[:, 1] / FT
    side = sorted({(round(a, 4), round(b, 4)) for a, b in zip(cx, cz) if a < cx.min() + 2.5}, key=lambda p: p[1])
    (xa, za), (xb, zb) = side[0], side[-1]          # the central panel's west edge, rear .. front
    ww, mw = _world(west[0])
    wx, wz = ww[:, 0] / FT, -ww[:, 1] / FT
    east = wx > wx.max() - 0.6
    old = sorted({(round(a, 2), round(b, 2)) for a, b in zip(wx[east], wz[east])})
    nx = xa + (xb - xa) * (wz[east] - za) / (zb - za)
    ww[east, 0] = nx * FT
    _set_world(west[0], ww, mw)
    new = sorted({(round(a, 2), round(b, 2)) for a, b in zip(nx, wz[east])})
    out = {'edge': [(xa, za), (xb, zb)], 'west panel east edge': [old, new]}
    # The same corner mapping skews the central panel's front edge: its west corner is mapped with the hall
    # (z 30.84) and its east corner with the kitchen (z 31.24, the kitchen / garage wall's centre line). Between the
    # garage west wall and x 22.5 the edge therefore stopped up to 0.03 ft short of that wall's north face: a
    # hairline open to the attic along the ceiling at the hall end of the kitchen's pantry wall (found with a fine ray
    # scan; check_holes' 0.2 ft grid is too coarse to see it). Slide the west corner along the panel's own west edge
    # to the east corner's z:
    # the front edge is square on the wall line and the west edge stays where the west panel was just put.
    front = float(cz.max())
    if 0.01 < front - zb < 1.0:
        corner = (np.abs(cx - xb) < 2e-3) & (np.abs(cz - zb) < 2e-3)
        nxb = xa + (xb - xa) * (front - za) / (zb - za)
        wc[corner, 0] = nxb * FT
        wc[corner, 1] = -front * FT
        _set_world(cen[0], wc, mc)
        out['central panel front corner'] = [(round(xb, 3), round(zb, 3)), (round(nxb, 3), round(front, 3)), int(corner.sum())]
    return out


def _set_z(ob, pick, value):
    """Move the vertices whose SCENE z satisfies pick(z) to z = value."""
    w, mw = _world(ob)
    m = pick(-w[:, 1] / FT)
    w[m, 1] = -value * FT
    _set_world(ob, w, mw)
    return int(m.sum())


def floor_seam(ctx):
    """The same corner mapping at the foyer's rear end: the floor (and foundation) slab under the
    bedroom-4 / foyer row ends on a line from z 42.72 (bedroom 3 side) to 43.33 (foyer side), while
    bedroom 3's slab starts at 42.72 and the foyer front slab at 43.33. That leaves a wedge up to 0.18 ft
    wide across the foyer floor, open to the plinth, and an overlap under bedroom 3. Square both
    seams on bedroom 3's rear edge (the foyer front slab is extended back to it).
    (Numbers of the nineteenth round's maps; until then the line ran from 43.18 to 44.17. The pieces are
    picked by where they lie against each other, not by those numbers: the row slab runs from the west wall
    past x 21 and from the kitchen line past z 40; bedroom 3's slab is the one west of x 15.6 that starts
    south of z 40.)"""
    out = {}
    for fam, front in (('Oak floor substrate', 'Hall in enclosed porch substrate'),
                       ('Foundation', 'Front hall infill foundation')):
        pieces = [(o, bbox(o)) for o in find(rf'^\d* ?{fam}$')]
        row = [o for o, b in pieces if b[0] < 1.0 and b[1] > 21.0 and b[4] < 31.5 and b[5] > 40.0]
        west = [b for o, b in pieces if b[0] < 1.0 and b[1] < 15.6 and b[4] > 40.0 and b[5] - b[4] > 5.0]
        hall = find(rf'^\d* ?{front}$')
        if len(row) != 1 or len(west) != 1 or len(hall) != 1:
            out[fam] = f'not found ({len(row)}, {len(west)}, {len(hall)})'
            continue
        z = west[0][4]
        out[fam] = {'seam z': round(z, 3),
                    'row front verts': _set_z(row[0], lambda v: v > z - 0.5, z),
                    'foyer slab rear verts': _set_z(hall[0], lambda v: v < z + 2.0, z)}
        if fam != 'Oak floor substrate':
            continue
        # The two oak slabs south of the row (the foyer's front slab, Bedroom 3's street-side slab) come from the
        # conversion with their tops 0.008 ft above the slabs they butt: a step that renders as one straight line
        # across all planks, 3.5 ft inside the front door and across Bedroom 3 (the oak is mapped in world space, so
        # the planks themselves run through). Their tops go to the row slab's level; their undersides stay on the
        # foundation. (bl/rev19/south.py lays the bay's deck level with Bedroom 3's slab, after this step.)
        top, level = bbox(row[0])[3], {}
        for ob in hall + find(r'^\d* ?Bedroom 3 front extension substrate$'):
            was = bbox(ob)[3]
            if 1e-4 < abs(was - top) < 0.03:
                level[ob.name[:4]] = [round(was, 4), round(top, 4), move_face(ob, 'y', was, top, 1e-3)]
        out[fam]['tops levelled (was, now, verts)'] = level
    return out


def floor_overlap(ctx):
    """Corner mapping once more, in the floor: the oak slab under the bedroom-4 / foyer row had its north edge on a
    line from z 30.72 (west wall) to 30.84 (garage wall), the slab north of it has its south edge on a line from 30.72
    to 31.24 across the whole house. Between the two lines both slabs lay in one plane, a wedge up to 0.16 ft wide
    that crosses Bedroom 4 and the foyer and ends in front of the laundry closet's doors. Two coplanar faces of
    different objects shade each other, so the wedge rendered as a darker stripe on the floor (and would flicker in
    the web model). The row slab's north edge is put on the north slab's south edge: the two meet on one line, each
    stretch of floor is one surface at one height (the oak material is mapped in world space, so the planks run
    through). floor_gaps, which runs last, would patch the joint from below if it ever opened."""
    pieces = [(o, bbox(o)) for o in find(r'^\d* ?Oak floor substrate$', COLL_SHELL)]
    row = [o for o, b in pieces if 21.0 < b[1] < 21.6 and 30.5 < b[4] < 31.0 and b[5] > 42.5]
    north = [o for o, b in pieces if b[1] > 39.0 and 28.3 < b[4] < 28.8 and 31.0 < b[5] < 31.5]
    if len(row) != 1 or len(north) != 1:
        return f'slabs not found ({len(row)}, {len(north)})'
    top = bbox(row[0])[3]
    if abs(top - bbox(north[0])[3]) > 1e-4:
        return {'row slab top': round(top, 4), 'north slab top': round(bbox(north[0])[3], 4), 'verts': 0}
    wn, _ = _world(north[0])
    nx, nz = wn[:, 0] / FT, -wn[:, 1] / FT
    xw, xe = float(nx.min()), float(nx.max())           # the north slab's south edge: its west and east front corners
    zw, ze = float(nz[np.abs(nx - xw) < 1e-3].max()), float(nz[np.abs(nx - xe) < 1e-3].max())
    wr, mr = _world(row[0])
    rx, rz = wr[:, 0] / FT, -wr[:, 1] / FT
    edge = rz < rz.min() + 0.5                          # the row slab's north edge (its south edge is 12 ft away)
    target = zw + (ze - zw) * (rx[edge] - xw) / (xe - xw)
    old = sorted({(round(float(p), 3), round(float(q), 3)) for p, q in zip(rx[edge], rz[edge])})
    if len(wr) != 8 or int(edge.sum()) != 4 or float(np.abs(target - rz[edge]).max()) > 0.5:
        return {'row slab north edge': old, 'verts': 0}
    wr[edge, 1] = -target * FT
    _set_world(row[0], wr, mr)
    new = sorted({(round(float(p), 3), round(float(q), 3)) for p, q in zip(rx[edge], target)})
    return {'row slab north edge': [old, new], 'verts': int(edge.sum())}


def ceiling_overlap(ctx):
    """The same thing overhead: the original house's central ceiling panel reaches south to the kitchen / garage
    wall's centre line (z 31.24) across the foyer's whole width, and the bedroom-hall ceiling starts at the old front
    wall (z 28.54), so over the foyer's north end, right in front of the laundry closet, the two undersides lay in
    one plane for 2.7 ft. It rendered as a darker rectangle with sharp edges on the ceiling (found with a ray scan
    for coplanar first surfaces and seen in the stills). The bedroom-hall ceiling now starts on the central panel's
    front edge, so each stretch of ceiling is one surface. Runs after ceiling_seam, which squares that front edge,
    and before the skylight cuts, while the hall ceiling is still a plain prism. (The 0.02 ft the central panel's
    skewed west edge leaves uncovered lies on the Bedroom 4 / foyer wall's centre line, inside the wall.)"""
    cen = find(r'^\d* ?Original house ceiling central panel', COLL_SHELL)
    hall = find(r'^\d* ?Bedroom hall flat ceiling', COLL_SHELL)
    if len(cen) != 1 or len(hall) != 1:
        return f'panels not found ({len(cen)}, {len(hall)})'
    wc, _ = _world(cen[0])
    cx, cz = wc[:, 0] / FT, -wc[:, 1] / FT
    front = float(cz.max())
    fx = cx[np.abs(cz - front) < 2e-3]                 # the front edge's ends (one corner only if it is still skewed)
    hb, cb = bbox(hall[0]), bbox(cen[0])
    out = {'central panel front': [round(float(fx.min()), 3), round(float(fx.max()), 3), round(front, 3)],
           'hall ceiling was z': [round(hb[4], 3), round(hb[5], 3)]}
    wh, _ = _world(hall[0])
    north = -wh[:, 1] / FT < front - 1e-3
    ok = (abs(hb[2] - cb[2]) < 1e-4 and len(wh) == 8 and int(north.sum()) == 4 and hb[5] > front + 1.0
          and fx.min() < hb[0] + 0.1 and fx.max() > hb[1] - 1e-3)
    if not ok:                                         # not the situation described above: leave it alone, say so
        out['verts'] = 0
        return out
    out['verts'] = _set_z(hall[0], lambda v: v < front - 1e-3, front)
    return out


def foyer_corner(ctx):
    """Outside corner where the foyer's east wall (the garage's west wall) turns into the kitchen's south wall: each
    wall stops on the other's centre line, which leaves a square notch (revision_spec.FOYER_CORNER_INFILL), floor to
    ceiling, beside the refrigerator's end panel, with the two baseboards bridging it in the air. Fill it with a
    copy of the garage wall (same paint, same `scene_index`, so it bakes as a wall). The first laundry closet
    (2026-11-19, in this corner) had closed it; the closet left, the notch came back."""
    def one(pat):
        obs = [o for o in find(pat, COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
        return obs[0] if len(obs) == 1 else None
    west = one(r'^\d+ Garage interior access — north infill wall$')
    south = one(r'^\d+ Kitchen / garage separation$')
    if west is None or south is None:
        return f'walls not found ({west is not None}, {south is not None})'
    wb, sb = bbox(west), bbox(south)
    x0, x1, z0, z1 = wb[0], sb[0], sb[4], wb[4]         # foyer face .. kitchen wall's end, kitchen face .. garage wall's end
    if max(abs(a - b) for a, b in zip((x0, x1, z0, z1), FOYER_CORNER_INFILL)) > 0.02 or x1 - x0 < 0.01 or z1 - z0 < 0.01:
        return {'notch': [round(v, 3) for v in (x0, x1, z0, z1)], 'expected': list(FOYER_CORNER_INFILL), 'built': False}
    ob = _like(west, 'Foyer corner infill (garage west wall / kitchen wall)', x0, x1, wb[2], wb[3], z0, z1)
    _paint_all(ob)
    out = {'notch': [round(v, 3) for v in (x0, x1, z0, z1)], 'y': [round(wb[2], 3), round(wb[3], 3)], 'built': True}
    # The floor at the foot of that corner: the oak slab's skewed south edge (see floor_overlap) stops up to 0.06 ft
    # short of the kitchen wall's face from the foyer row slab's east edge (x1) to about x 25.8, so the foundation
    # showed as a dark line under the baseboard between the corner and the refrigerator's end panel (further east
    # the cabinets stand on it). floor_gaps cannot see it: its probes land on the baseboard. One patch of the same
    # oak, 1/32 in below the finished floor like floor_gaps' patches, under the slab's edge, the baseboard and the wall.
    slabs = [o for o in find(r'^\d+ Oak floor substrate$', COLL_SHELL)
             if _overlap(bbox(o), x1 + 0.2, x1 + 0.4, z0 - 0.5, z0 - 0.3)]
    if slabs:
        fy = max(bbox(o)[3] for o in slabs)
        px0, px1, pz0, pz1 = x1 - 0.06, x1 + 4.6, z0 - 0.12, z0 + 0.03
        patch = ctx.box('Floor seam patch kitchen corner', px0, px1, fy - 0.1, fy - 0.0026, pz0, pz1, None, COLL_SHELL)
        if slabs[0].data.materials:
            patch.data.materials.append(slabs[0].data.materials[0])
        out['floor patch'] = [round(v, 3) for v in (px0, px1, pz0, pz1)]
    return out


# ---------------------------------------------------------------------------------- changes
def bedroom4_flat(ctx):
    """First round: Bedroom 4 has a flat 8 ft ceiling instead of the concept's vault (V19-SOUTH-04 keeps it).
    Nineteenth round: the room is 7'-6" deep, so the slab ends on the centre line of the partition to the bath /
    closet band (z 36.222 .. 36.639, revision_spec.V19_ROOMS: slab z 28.54 .. 36.43), where the shell's
    `Service rooms flat ceiling` begins. OFFICE_CEILING keeps the earlier rounds' rectangle, which ended at 36.90."""
    from .revision_spec import V19_ROOMS
    n = remove(find(r'Bedroom 4 vaulted ceiling|Bedroom 4 gable infill'))
    cx0, cx1, cz0, cz1 = OFFICE_CEILING
    cz1 = sum(V19_ROOMS['partition_b4']['z']) / 2
    box(ctx, 'Bedroom 4 flat ceiling', cx0, cx1, 8.0, 8.12, cz0, cz1, 'paint_ceiling', COLL_SHELL)
    # The vault's cans sat on the slope above the new ceiling: drop them (the pendant lights the room).
    n += remove([ob for ob in find(r'^slope can') if (lambda b: b[1] < OFFICE_CEILING[1] + 0.3 and 28.5 < b[4] and b[5] < 37.0)(bbox(ob))])
    # The pendant hung from the vault on a long stem. Rehang it as one piece under the flat ceiling:
    # canopy at the ceiling, globe (with its collar) 0.35 ft below, the stem shortened to span the gap.
    parts = {k: find(rf'^B4 pendant {k}$') for k in ('canopy', 'collar', 'globe', 'stem')}
    lamp = find(r'^B4 globe lamp')
    lowered = 0
    if all(parts.values()):
        canopy, collar, globe, stem = (parts[k][0] for k in ('canopy', 'collar', 'globe', 'stem'))
        ceil = 7.995
        canopy.location.z += (ceil - bbox(canopy)[3]) * FT   # its top was at the old vault
        g = bbox(globe)
        g_top = ceil - 0.35
        dg = g_top - g[3]
        for ob in (globe, collar):                   # the collar is the globe's fitter; they move together
            ob.location.z += dg * FT
        bpy.context.view_layer.update()
        s = bbox(stem)
        top, bot = bbox(canopy)[2] + 0.02, max(g_top, bbox(collar)[3]) - 0.02
        stem.scale.z *= max(0.05, (top - bot) / max(1e-3, s[3] - s[2]))
        bpy.context.view_layer.update()
        s = bbox(stem)
        stem.location.z += (bot - s[2]) * FT
        gc = (g_top + (g_top - (g[3] - g[2]))) / 2
        for ob in lamp:                              # the bulb sits in the middle of the globe
            ob.location.z = gc * FT
        lowered = 4 + len(lamp)
    bpy.context.view_layer.update()
    return {'removed': n, 'rehung': lowered}


def _sills(x0, x1):
    """Old window sills / stools on the rear wall between x0 and x1."""
    return [ob for ob in bpy.data.objects if ob.type == 'MESH' and re.search(r'sill|stool', ob.name, re.I)
            and any(c.name in (COLL_OPEN, COLL_SHELL) for c in ob.users_collection)
            and (lambda b: b[0] > x0 - 0.3 and b[1] < x1 + 0.3 and b[5] < 0.8 and b[4] > -0.8 and b[3] < 3.2)(bbox(ob))]


def bay_to_floor(ctx):
    n = remove(find(r'Bedroom 3 bay low plaster base|Bay stucco plinth|Bedroom 3 bay projecting white sill|^B3 seat'))
    k = 0
    for ob in find(r'Bedroom 3 bay (tall sash glass|sash jamb|deep white pier|transom and meeting rail)'):
        if ob.type != 'MESH':
            continue
        b = bbox(ob)
        if b[2] > 7.0:                               # top rails / bands stay
            continue
        if b[3] < 1.3:                               # bottom rail: drop to the floor
            ob.location.z -= 1.0 * FT
        else:
            map_y(ob, [(1.0, 0.0), (1.13, 0.13), (7.37, 7.37), (7.5, 7.5)], only_below=7.0)
        k += 1
    return {'removed': n, 'extended': k}


def primary_slider(ctx):
    """The primary bedroom's rear sliding glass door W01. Nineteenth round (V19-SUITE-05): the set's "6068 SLD
    DOOR" (sheets A2.1 and A3.0 north; revision_spec.V19_SLIDER_*, the schedule row V19_WINDOWS['W01']).

    * wall: the opening is the frame's outer edge, x 2.439 .. 8.772 (6'-4"), from the floor to 6.833 (6'-10"). The
      shell builds a window opening x 2.453 .. 9.103 from 2.5 to 7.0 there: the solid west of it ends at x 2.439, the
      solid east of it starts at x 8.772, the header spans the new opening and its underside drops to 6.833, the
      sill wall goes. Each piece keeps its paint inside and its stucco outside;
    * the shell's window (frame, mullion, pane, painted sill) goes;
    * the unit: a frame of 2 in members (two jambs, the head; clear 6'-0" x 6'-8") and a threshold 0.06 high; two
      panels 3'-2" wide that lap 4 in at the middle, with 4 in stiles and top rails and bottom rails to 6 in above
      the floor: the EAST panel on the outer track, fixed; the WEST panel on the inner (room-side) track, the one
      that slides east; both shown closed; one pane of clear glass 2'-6" x 5'-10" in each (let 0.004 ft into its
      members); the pull on the sliding panel's west stile, room face. No grid bars. The members are built in the
      frames' black and made white by white_windows, the last step, like every window of the house;
    * the reveal on the room side (the 1 3/8 in between the frame and the wall's room face): a thin return in the
      wall's paint on the two jambs and the head, over the wall pieces' end faces, which carry the stucco;
    * baseboards: the room's two-piece board and the shell's skirting on this wall end at the frame's two outer
      edges (each family as one run west of the door and one east of it).
    The roller shade is the zone's (bl/zones/primary_suite.build_shades), fitted to the same numbers."""
    from . import revision_spec as RS
    x0, x1 = RS.V19_SLIDER_X
    head = RS.V19_SLIDER_HEAD
    ox0, ox1 = SLIDER_X                                  # the opening the shell builds (2.45 .. 9.10): what stands in it goes

    def rnd(b):
        return [round(float(v), 3) for v in b]
    walls = [o for o in find(r'^\d+ Primary — rear wall$', COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
    west = [o for o in walls if (lambda b: b[3] - b[2] > 7.5 and abs(b[1] - ox0) < 0.03)(bbox(o))]
    east = [o for o in walls if (lambda b: b[3] - b[2] > 7.5 and abs(b[0] - ox1) < 0.03)(bbox(o))]
    hdr = [o for o in walls if (lambda b: b[2] > 6.5 and abs(b[0] - ox0) < 0.03 and abs(b[1] - ox1) < 0.03)(bbox(o))]
    sill = [o for o in walls if (lambda b: b[3] <= 2.6 and b[0] > ox0 - 0.1 and b[1] < ox1 + 0.1)(bbox(o))]
    if not (len(west) == len(east) == len(hdr) == 1) or len(sill) > 1:
        raise RuntimeError(f"the primary bedroom's rear wall is not as the shell builds it: "
                           f"{[(o.name, rnd(bbox(o))) for o in walls]}")
    west, east, hdr = west[0], east[0], hdr[0]
    if not bbox(west)[0] + 1.0 < x0 < x1 < bbox(east)[1] - 1.0:
        raise RuntimeError(f'the slider x {x0} .. {x1} does not lie between the rear wall\'s two solids')
    gone = remove(sill)
    b = bbox(west)
    _reshape(west, b[0], x0, b[2], b[3], b[4], b[5])
    b = bbox(east)
    _reshape(east, x1, b[1], b[2], b[3], b[4], b[5])
    b = bbox(hdr)
    _reshape(hdr, x0, x1, head, b[3], b[4], b[5])
    wz0, wz1 = b[4], b[5]                                # the wall's two faces: garden, room
    # the shell's window in the old opening: frame pieces, mullion, pane, the painted sill
    gone += remove([ob for ob in find(r'^\d+ Primary — rear wall$') if any(c.name == COLL_OPEN for c in ob.users_collection)])
    gone += remove(_sills(ox0, ox1))
    # baseboards of this wall. The shell's skirting: the piece under the old window goes, the two beside it end at the
    # frame. The room's own two-piece board (one run across the whole wall): west of the door, and a copy east of it.
    runs = {}
    for ob in [o for o in find(r'^\d+ Painted skirting — Primary — rear wall$', COLL_SHELL) if len(o.data.vertices) == 8]:
        b = bbox(ob)
        if b[0] > ox0 - 0.1 and b[1] < ox1 + 0.1:
            gone += remove([ob])
        elif b[1] < ox0 + 0.1:
            _reshape(ob, b[0], x0, *b[2:])
            runs[ob.name] = rnd(bbox(ob)[:2])
        elif b[0] > ox1 - 0.1:
            _reshape(ob, x1, b[1], *b[2:])
            runs[ob.name] = rnd(bbox(ob)[:2])
    for ob in [o for o in find(r'^\d+ Primary rear — (painted baseboard|baseboard top reveal)$', COLL_SHELL)
               if len(o.data.vertices) == 8]:
        b = bbox(ob)
        if b[0] < x0 - 0.2 and b[1] > x1 + 0.2:
            cp = _like(ob, re.sub(r'^\d+ ', '', ob.name) + ' (east of the slider)', x1, b[1], *b[2:])
            _reshape(ob, b[0], x0, *b[2:])
            runs[ob.name] = [rnd(bbox(ob)[:2]), rnd(bbox(cp)[:2])]
    # ---- the unit
    c = COLL_OPEN
    F, st, lap = RS.V19_SLIDER_FRAME, RS.V19_SLIDER_STILE, RS.V19_SLIDER_LAP
    ys, yb = RS.V19_SLIDER_SILL_Y, RS.V19_SLIDER_BOTTOM_RAIL_Y
    zc, fd = (wz0 + wz1) / 2, 0.22                       # the frame: 0.22 deep on the wall's centre line
    pt, track, let = 0.08, 0.05, 0.004                   # a panel's thickness; the tracks' centre lines off the wall's; glass into its members
    yh = head - F                                        # the head member's underside = the panels' top, 6'-8"
    box(ctx, 'Primary slider head', x0, x1, yh, head, zc - fd / 2, zc + fd / 2, 'black_aluminum', c)
    box(ctx, 'Primary slider sill', x0, x1, 0.0, ys, zc - fd / 2, zc + fd / 2, 'black_aluminum', c)
    box(ctx, 'Primary slider jamb W', x0, x0 + F, ys, yh, zc - fd / 2, zc + fd / 2, 'black_aluminum', c)
    box(ctx, 'Primary slider jamb E', x1 - F, x1, ys, yh, zc - fd / 2, zc + fd / 2, 'black_aluminum', c)
    xm = (x0 + x1) / 2
    spans = {'west': (x0 + F, xm + lap / 2), 'east': (xm - lap / 2, x1 - F)}
    fixed = RS.V19_SLIDER_OUTER                          # 'east': on the outer track (garden side, z < the centre line)
    slide = 'west' if fixed == 'east' else 'east'
    out = {'removed': gone, 'opening x': rnd((x0, x1)), 'head': head, 'clear': rnd((x0 + F, x1 - F, 0.0, yh)),
           'wall': {o.name: rnd(bbox(o)) for o in (west, hdr, east)}, 'baseboards': runs, 'panels': {}}
    for tag, end, z in (('fixed', fixed, zc - track), ('sliding', slide, zc + track)):
        a, b = spans[end]
        # stiles from the threshold to the head; the two rails between them (no face of one lies in a face of another)
        box(ctx, f'Primary slider {tag} stile a', a, a + st, ys, yh, z - pt / 2, z + pt / 2, 'black_aluminum', c)
        box(ctx, f'Primary slider {tag} stile b', b - st, b, ys, yh, z - pt / 2, z + pt / 2, 'black_aluminum', c)
        box(ctx, f'Primary slider {tag} rail bottom', a + st, b - st, ys, yb, z - pt / 2, z + pt / 2, 'black_aluminum', c)
        box(ctx, f'Primary slider {tag} rail top', a + st, b - st, yh - st, yh, z - pt / 2, z + pt / 2, 'black_aluminum', c)
        g = box(ctx, f'Primary slider {tag} glass', a + st - let, b - st + let, yb - let, yh - st + let, z - 0.012, z + 0.012,
                'glass_clear', c)
        g.visible_shadow = True
        out['panels'][tag] = {'end': end, 'track': 'outer' if z < zc else 'inner', 'x': rnd((a, b)),
                              'glass': rnd((a + st, b - st, yb, yh - st))}
    # the pull: a flat bar on the sliding panel's stile at its jamb, on the room face, let 0.002 into the stile
    a, b = spans[slide]
    xp = a + st / 2 if slide == 'west' else b - st / 2
    zf = zc + track + pt / 2
    box(ctx, 'Primary slider pull', xp - 0.03, xp + 0.03, RS.V19_SLIDER_PULL_Y[0], RS.V19_SLIDER_PULL_Y[1], zf - 0.002, zf + 0.04,
        'black_metal', c)
    out['pull'] = rnd((xp - 0.03, xp + 0.03) + tuple(RS.V19_SLIDER_PULL_Y))
    # the reveal on the room side, between the frame and the wall's room face (1 3/8 in deep): the wall pieces' end
    # faces there carry the outside's stucco (one face cannot carry two finishes), so a thin return in the wall's
    # paint lines the two jambs and the head. The shade's cassette hangs in this reveal, clear of all three.
    rt, zr0 = 0.012, zc + fd / 2
    box(ctx, 'Primary slider reveal return W', x0, x0 + rt, 0.0, head - rt, zr0, wz1, 'paint_wall', c)
    box(ctx, 'Primary slider reveal return E', x1 - rt, x1, 0.0, head - rt, zr0, wz1, 'paint_wall', c)
    box(ctx, 'Primary slider reveal return head', x0, x1, head - rt, head, zr0, wz1, 'paint_wall', c)
    out['reveal returns (room side)'] = rnd((rt, zr0, wz1))
    bpy.context.view_layer.update()
    return out


def bedroom2_tall_window(ctx):
    """Bedroom 2's rear window (concept sill 2'-6", head 7'-0") runs from a 2'-0" sill (TALL_SILL) up to the 8 ft
    ceiling: the wall below keeps its skirting and is cut down to the sill, the stool and outside sill drop with it, the
    header above goes."""
    s = TALL_SILL
    shell = [ob for ob in find(r'^\d+ Bedroom 2 — rear wall$') if any(cc.name == COLL_SHELL for cc in ob.users_collection)
             and (lambda b: b[0] > 14.3 and b[1] < 19.8)(bbox(ob))]
    low = [ob for ob in shell if bbox(ob)[3] <= 2.6]
    gone = remove([ob for ob in shell if bbox(ob)[2] >= 6.9])
    for ob in low:
        map_y(ob, [(0.0, 0.0), (2.5, s)])
    sills = _sills(14.3, 19.8)
    for ob in sills:
        ob.location.z -= (2.5 - s) * FT
    k = 0
    for ob in find(r'^\d+ Bedroom 2 — rear wall$', COLL_OPEN):
        map_y(ob, [(2.5, s), (2.6, s + 0.1), (6.9, 7.9), (7.0, 8.0)])
        k += 1
    return {'removed header': gone, 'wall below cut to the sill': len(low), 'sills lowered': len(sills), 'stretched': k}


def bedroom3_bath_window(ctx):
    """Sixth round (2026-11-20): the Bedroom 3 bathroom's shower window W11 (the shell's "Ensuite privacy window", on
    the west wall inside the shower) is vertically larger: sill 3'-0", head 7'-6" (revision_spec.BED3_BATH_WIN_Y)
    instead of 5'-0" / 7'-0". Width, place, the frosted glazing and the frame (two rails, two jambs and a centre
    mullion in black aluminium) stay.

    * shell: the wall below the window is cut down to the new sill and the header above it up to the new head (both
      keep paint inside, stucco outside and in the reveals);
    * frame and pane: stretched onto the new opening, the rails keeping their section. The pane also runs into the two
      jamb sections now: the shell's pane stops 0.03 to 0.04 ft short of them, a clear slit beside the frosted glass
      that the old window showed only sky through and the taller one, from the bath's sweep, the side-yard fence.
      The pane's origin goes to its centre, because lighting.add_window_portals puts a pane's light portal there;
    * finish: the wall tile around the opening, the tiled jamb returns and the quartz sill are built by the baths zone
      from the same heights (bl/zones/baths.py, build_suite3); here they are only checked against the opening as built
      (a `--zones none` build has none).
    Nothing else stands on this wall: the valve, the niche and the rain head's arm are on the shower's north wall."""
    from .revision_spec import BED3_BATH_WIN_OLD_Y, BED3_BATH_WIN_Y, BED3_BATH_WIN_Z
    z0, z1 = BED3_BATH_WIN_Z
    (s, h), (s_old, h_old) = BED3_BATH_WIN_Y, BED3_BATH_WIN_OLD_Y

    def one(pat):
        obs = [ob for ob in find(pat, COLL_SHELL) if ob.type == 'MESH']
        if len(obs) != 1:
            raise RuntimeError(f'{pat!r}: {len(obs)} shell pieces, expected 1')
        b = bbox(obs[0])
        if max(abs(b[4] - z0), abs(b[5] - z1)) > 0.01:
            raise RuntimeError(f'{obs[0].name!r} is not where the spec expects it: {[round(float(v), 3) for v in b]}')
        return obs[0]
    low, high = one(r'^\d+ Ensuite privacy window sill wall$'), one(r'^\d+ Ensuite privacy window head wall$')
    if move_face(low, 'y', s_old, s) != 4 or move_face(high, 'y', h_old, h) != 4:
        raise RuntimeError(f'wall below / above the window does not end at the concept sill {s_old} / head {h_old}')
    frame = [ob for ob in find(r'^\d+ Ensuite privacy window (frame|mullion|glazing)$', COLL_OPEN) if ob.type == 'MESH']
    for ob in frame:
        map_y(ob, [(s_old, s), (s_old + 0.1, s + 0.1), (h_old - 0.1, h - 0.1), (h_old, h)])
    panes = [ob for ob in frame if 'glazing' in ob.name and ob.parent is None]
    jambs = [bbox(ob) for ob in frame if 'mullion' in ob.name]
    jn, js = [b for b in jambs if b[4] < z0 < b[5]], [b for b in jambs if b[4] < z1 < b[5]]
    for ob in panes:
        b = bbox(ob)
        if jn and b[4] > z0:                            # into the north jamb section, 0.01 ft past the opening's edge
            move_face(ob, 'z', b[4], z0 + 0.01)
        if js and b[5] < z1:
            move_face(ob, 'z', b[5], z1 - 0.01)
        w, _ = _world(ob)
        ob.location = Vector([float(v) for v in (w.min(axis=0) + w.max(axis=0)) / 2])
        bpy.context.view_layer.update()
        _set_world(ob, w, np.array(ob.matrix_world))
    out = {'opening z': (z0, z1), 'sill, head': (s, h), 'was': (s_old, h_old), 'frame pieces': len(frame),
           'glass': [[round(float(v), 3) for v in bbox(ob)] for ob in panes]}
    # the bath zone's finish around the opening
    fin = {ob.name: bbox(ob) for ob in bpy.data.objects if ob.type == 'MESH' and re.match(r'A3 (tile west|window)', ob.name)}
    across = [n for n, b in fin.items() if n.startswith('A3 tile west')
              and b[4] < z1 - 0.01 and b[5] > z0 + 0.01 and b[2] < h - 0.01 and b[3] > s + 0.01]
    off = [n for n, b in fin.items() if n.startswith('A3 window')
           and (b[4] < z0 - 0.02 or b[5] > z1 + 0.02 or b[2] < s - 0.02 or b[3] > h + 0.02)]
    if across or off:
        raise RuntimeError(f'bath finish does not fit the opening: tile across it {across}, sill / returns off it {off}')
    out['finish'] = {n: [round(float(v), 3) for v in b] for n, b in fin.items() if n.startswith('A3 window')}
    return out


def bedroom3_bath_door(ctx):
    """Sixteenth round (2026-12-07, v16; DESIGN_V16), the owner: "I don't think it's a good idea to view the front
    suite to see the toilet direct in that suite, I mean, bedroom 3, can you redesign that part?" (chosen: "A: vanity
    faces the door"). The Bedroom 3 bathroom's sliding pocket door D05 is 2'-6" wide instead of 2'-11 1/4" and stands
    further west (revision_spec.BED3_BATH_DOOR_X: opening x 3.630..6.130; the shell builds 3.7725..6.7058), so that
    the wall east of it covers the toilet, which hangs in the corner beside the door now (bl/zones/baths_suite3.py).
    Every piece is the shell's own, found by name, checked against the place the shell builds it at and reshaped;
    nothing is added and nothing removed (revision_spec.bed3_bath_door_wall lists the pieces as they are afterwards):

    * east side: the wall east of the door (3355) is carried west to the new strike edge. The 0.576 ft that are
      filled are that wall itself: one piece from floor to ceiling, its two faces and its paint, no joint;
    * west side: the two pocket cavity faces (3357, 3358) end on the new pocket edge, 0.1425 ft further west;
    * the header (3359) ends on the new strike edge and the head casing (3363) spans the new opening;
    * the two jambs (3361, 3362) keep their section and stand centred on the new edges, as they stood on the old;
    * the leaf (3360) keeps its name, thickness, height and material and is 2.47 ft wide (the opening less 0.03, as
      the shell's leaf); it stands in its pocket, its east edge 0.0275 west of the opening's west edge as before;
    * skirtings: on the bedroom face the run east of the door (4025) is carried along the filled wall to the strike
      jamb's outer face and the run west of it (4031) ends on the pocket jamb's outer face (the shell's runs stopped
      0.03 short of the one jamb and stood 0.02 into the opening past the other); on the bath face (4024, 4028)
      each run ends behind the bath's tile, 0.02 short of the tile's edge at the door; in the pocket (4029, 4030)
      the two inner runs end 0.022 short of the cavity faces' end, as before.
    The door's head (6.67), the wall's faces, the pocket's west end and the wall west of it (3354) stay. The bath's
    tile on this wall, with its hole between the jambs, is the baths zone's (baths_suite3.build_room, called by
    bedroom3_bath_fit_out). Every check of where the pieces stand runs before the first piece is touched; each
    moved end is counted as it moves (the four corners of one face), and at the end the result is compared with
    revision_spec.bed3_bath_door_wall()."""
    from . import revision_spec as RS
    d0, d1 = RS.BED3_BATH_DOOR_X
    o0, o1 = RS.BED3_BATH_DOOR_OLD_X
    w0, w1 = RS.BED3_BATH_DOOR_WALL_Z
    j = RS.BED3_BATH_DOOR_JAMB / 2

    def r4(v):
        return [round(float(a), 4) for a in v]

    def pieces(pat, coll, n):
        obs = [o for o in find(pat, coll) if o.type == 'MESH' and len(o.data.vertices) == 8]
        if len(obs) != n:
            raise RuntimeError(f'{pat!r}: {len(obs)} pieces, expected {n}')
        return sorted(obs, key=lambda o: (round(float(bbox(o)[4]), 3), round(float(bbox(o)[0]), 3)))

    def need(ob, **at):
        b = bbox(ob)
        for k, want in at.items():
            if abs(b['x0 x1 y0 y1 z0 z1'.split().index(k)] - want) > 0.01:
                raise RuntimeError(f'{ob.name!r} is not where the spec expects it ({k} {want}): {r4(b)}')
        return b

    # ---- the pieces, each where the shell builds it
    east = pieces(r'^\d+ Suite service wall middle$', COLL_SHELL, 1)[0]
    face_n, face_s = pieces(r'^\d+ Ensuite pocket cavity face$', COLL_SHELL, 2)
    header = pieces(r'^\d+ Ensuite pocket header$', COLL_SHELL, 1)[0]
    jamb_w, jamb_e = sorted(pieces(r'^\d+ Ensuite pocket jamb$', COLL_OPEN, 2), key=lambda o: bbox(o)[0])
    casing = pieces(r'^\d+ Ensuite head casing$', COLL_OPEN, 1)[0]
    leaf = pieces(r'^\d+ Ensuite 32 inch pocket door open$', COLL_OPEN, 1)[0]
    sk_bath_e, sk_bed_e = pieces(r'^\d+ Painted skirting — Suite service wall middle$', COLL_SHELL, 2)
    sk_bath_w, sk_in_n, sk_in_s, sk_bed_w = pieces(r'^\d+ Painted skirting — Ensuite pocket cavity face$', COLL_SHELL, 4)
    eb = need(east, x0=o1, z0=w0, z1=w1)
    fb = [need(face_n, x1=o0, z0=w0), need(face_s, x1=o0, z1=w1)]
    hb = need(header, x1=o1, y0=RS.BED3_BATH_DOOR_HEAD, z0=w0, z1=w1)
    jb = [need(jamb_w, x0=o0 - j, x1=o0 + j), need(jamb_e, x0=o1 - j, x1=o1 + j)]
    cb = need(casing, x0=o0, x1=o1, y0=RS.BED3_BATH_DOOR_CASING_Y[0], y1=RS.BED3_BATH_DOOR_CASING_Y[1])
    lb = need(leaf, x1=o0 - 0.0275)
    if abs((lb[1] - lb[0]) - (o1 - o0 - 0.03)) > 0.01 or lb[4] < w0 or lb[5] > w1:
        raise RuntimeError(f'the leaf is not the one the spec expects: {r4(lb)}')
    lx0, lx1 = RS.BED3_BATH_LEAF_X
    if not (fb[0][0] < lx0 < lx1 < d0 and fb[0][0] < d0 < d1 < eb[1] - 1.0):
        raise RuntimeError(f'the new opening {d0}..{d1} and leaf {lx0:.4f}..{lx1:.4f} do not fit the wall {fb[0][0]:.4f}..{eb[1]:.4f}')
    sb = {}
    for key, ob, face in (('4024', sk_bath_e, w0), ('4025', sk_bed_e, w1), ('4028', sk_bath_w, w0), ('4031', sk_bed_w, w1)):
        b = bbox(ob)
        if not (b[4] - 0.01 < face < b[5] + 0.01 and b[3] < 1.0):          # it stands on that wall face
            raise RuntimeError(f'{ob.name!r} is not on the wall face z {face}: {r4(b)}')
        sb[key] = b
    for key, ob in (('4029', sk_in_n), ('4030', sk_in_s)):
        b = bbox(ob)
        if not (w0 < b[4] and b[5] < w1 and b[3] < 1.0):                   # inside the pocket
            raise RuntimeError(f'{ob.name!r} is not inside the pocket: {r4(b)}')
        sb[key] = b
    if abs(sb['4024'][0] - o1) > 0.06 or abs(sb['4025'][0] - o1) > 0.06 or any(abs(sb[k][1] - o0) > 0.07 for k in ('4028', '4029', '4030', '4031')):
        raise RuntimeError(f'the skirtings do not end at the old opening: { {k: r4(v[:2]) for k, v in sb.items()} }')

    def end(ob, old, new):
        if move_face(ob, 'x', old, new, tol=0.002) != 4:
            raise RuntimeError(f'{ob.name!r}: its end at x {old:.4f} is not the four corners of one face')

    # ---- walls: the fill east of the door, the pocket's faces, the header
    end(east, eb[0], d1)
    for ob, b in zip((face_n, face_s), fb):
        end(ob, b[1], d0)
    end(header, hb[1], d1)
    # ---- jambs, head casing, leaf
    for ob, b, edge in ((jamb_w, jb[0], d0), (jamb_e, jb[1], d1)):
        _reshape(ob, edge - j, edge + j, b[2], b[3], b[4], b[5])
    _reshape(casing, d0, d1, cb[2], cb[3], cb[4], cb[5])
    _reshape(leaf, lx0, lx1, lb[2], lb[3], lb[4], lb[5])
    # ---- skirtings
    back, pocket = RS.BED3_BATH_SKIRT_BATH_BACK, RS.BED3_BATH_SKIRT_POCKET_BACK
    end(sk_bed_e, sb['4025'][0], d1 + j)
    end(sk_bed_w, sb['4031'][1], d0 - j)
    end(sk_bath_e, sb['4024'][0], d1 + j + back)
    end(sk_bath_w, sb['4028'][1], d0 - j - back)
    for ob, key in ((sk_in_n, '4029'), (sk_in_s, '4030')):
        end(ob, sb[key][1], d0 - pocket)
    bpy.context.view_layer.update()
    # ---- the result against the list the web data is written from
    off = []
    for sid, (name, *want) in RS.bed3_bath_door_wall().items():
        ob = next((o for o in (east, face_n, face_s, header, jamb_w, jamb_e, casing, leaf, sk_bath_e, sk_bed_e, sk_bath_w,
                               sk_in_n, sk_in_s, sk_bed_w) if o.name == f'{sid} {name}'[:63] and o.get('scene_index') == sid), None)
        b = bbox(ob) if ob is not None else None
        if b is None or any(w is not None and abs(b[k] - w) > 1e-3 for k, w in enumerate(want)):
            off.append((sid, name, None if b is None else r4(b)))
    if off:
        raise RuntimeError(f'the door wall is not as revision_spec.bed3_bath_door_wall() lists it: {off}')
    return {'opening x': (d0, d1), 'was': (o0, o1), 'head': RS.BED3_BATH_DOOR_HEAD,
            'wall east of the door x': r4(bbox(east)[:2]), 'filled x': r4((d1, eb[0])),
            'wall faces painted': all(p.material_index == 0 for p in east.data.polygons),
            'pocket faces x': [r4(bbox(o)[:2]) for o in (face_n, face_s)], 'header x': r4(bbox(header)[:2]),
            'jambs x': [r4(bbox(o)[:2]) for o in (jamb_w, jamb_e)], 'head casing x': r4(bbox(casing)[:2]),
            'leaf': r4(bbox(leaf)), 'leaf was x': r4(lb[:2]),
            'skirtings x': {k: r4(bbox(o)[:2]) for k, o in (('4024 bath', sk_bath_e), ('4025 bedroom', sk_bed_e),
                                                           ('4028 bath', sk_bath_w), ('4029 pocket', sk_in_n),
                                                           ('4030 pocket', sk_in_s), ('4031 bedroom', sk_bed_w))}}


def bedroom3_bath_fit_out(ctx):
    """Nineteenth round (2026-12-10; DESIGN_V19, items V19-SOUTH-12 to -17): the whole Bedroom 3 bathroom is fitted
    out here, after the warp and in plan feet, by the baths zone (bl/zones/baths_suite3.build_room), as sheet A2.1
    draws the room (revision_spec.V19_BED3_BATH_*): the tile on its four walls, the shower over the west 3'-0" with
    its point drain, glass panel, valve, rain head and the lining of the niche in the partition's recess, the tiled
    returns and sill of W11, the floor-standing toilet on the north wall, the vanity with its mirror in the
    north-east corner, towel bar, paper holder, outlet, the two cans and the fan grille. It runs after
    rev19.south's walls and units: the recess, W11's liners and D05's liners are read off the built model, and the
    tile is cut to them. The zone builds nothing of this room before the warp (bl/zones/baths.build_suite3 only
    makes the collection). Without the baths zone (`--zones` without it) nothing is built.
    (Sixteenth round, 2026-12-07: this step built the vanity on the north wall on the pocket door's axis and the
    wall-hung toilet on the east wall; the shower was the zone's, on the concept plan.)"""
    if bpy.data.collections.get('zone_baths_suite3') is None:
        return 'baths zone not built: skipped'
    from .zones import baths_suite3
    return baths_suite3.build_room(ctx)


def _copy(ob, name):
    c = ob.copy()
    c.data = ob.data.copy()
    c.name = name
    for col in ob.users_collection:
        col.objects.link(c)
    return c


def bath_window(ctx):
    """v19 bath. Nineteenth round (2026-12-10; DESIGN_V19, items V19-SUITE-15 and V19-SUITE-20): the primary bath's
    west wall as sheets A2.1 and A3.0 of sizes/latestDesign.pdf draw it (revision_spec.V19_BATH_WIN_*,
    V19_BATH_SHOWER_NICHE; the window's row of the schedule is V19_WINDOWS['W13']).

    * W13 is the sheet's "3050 CASE": 3'-0" wide x 5'-0" high, sill 2'-0", head 7'-0", z 20.157..23.157, centred on
      the tub: ONE casement sash hinged on its north jamb, shown closed, with one pane of satin obscure glass and
      no grid bars. It is the house's one-sash casement, the same unit as the bedroom's W14 / W15 and the Bedroom 3
      bathroom's W11 (bl/rev19/kit.casement, called through kit.window with the schedule's row): painted jamb, head
      and sill liners through the wall, a white stone sill that projects 0.19 ft into the room (its nose 1/4 in
      clear of the tub's rim), a slim sash, the folding operator on the sill liner and the lock on the free (south)
      stile. The parts are named `Primary bath window W13 ...`, the pane `W13 glass`. bl/revisions.white_windows
      makes the sash white.
    * The wall pieces: the walk-in closet's west wall (shell 1833) ends on the window's north jamb; the "north
      solid" (3165) is the wall under the sill; a copy of it is the wall above the head; the "south solid" (3166)
      starts on the south jamb. Where the earlier rounds' openings were the wall is whole, painted inside and
      stuccoed outside like the wall beside it. The concept's window parts (sill 5'-0", head 7'-0") and the
      skirting under them go.
    * The shower niche: a real recess in the bath face of this wall, inside the shower in the south-west corner.
      The south solid is split round it: north of it (the piece that keeps the name), south of it, below, above,
      and a 0.2 ft back toward the side yard (copies: same paint inside, same stucco outside, same `scene_index`).
      A wall that does not take the niche is an error. The bath's south wall, where the seventeenth and eighteenth
      rounds had the niche, is not cut any more.

    The room's finish (the shower's tile and the niche's lining, the tile base) is built by the baths zone after the
    warp, from the same numbers (bl/zones/baths_primary.py).

    HISTORY (not built any more; the numbers are revision_spec's BATH_WIN_* and BATH_SHOWER_NICHE*). Sixth round: a
    tall window at z 22.89..25.89 from a 2'-0" sill to the ceiling. Ninth round (Option B): one fixed lite 4'-0" x
    3'-0", sill 4'-0", head 7'-0", over the tub at z 19.478..23.478, built in the manner of the bedroom's windows,
    and the niche in this wall. Tenth round: the same unit at z 20.85..24.85. Eleventh, seventeenth and eighteenth
    rounds: the niche in the south wall, this wall's south solid whole. Twelfth to sixteenth rounds: the niche in
    this wall, where it is now. Eighteenth round: the pane in two pieces, the lower one frosted."""
    from . import revision_spec as S
    from .rev19 import kit
    z0, z1 = S.V19_BATH_WIN_Z
    s, h = S.V19_BATH_WIN_Y
    gone = remove(find(r'Primary bathroom west wall — (below|above) privacy window|Primary bathroom privacy-window|'
                       r'Primary bathroom operable awning|Primary bathroom obscured privacy glazing'))
    gone += remove(find(r'Painted skirting — Primary bathroom west wall — below'))

    def shell_one(pat):
        obs = [o for o in find(pat, COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
        if len(obs) != 1:
            raise RuntimeError(f'{pat!r}: {len(obs)} shell pieces, expected 1')
        return obs[0]
    closet = shell_one(r'^\d+ Walk-in closet — west wall$')
    north = shell_one(r'^\d+ Primary bathroom west wall — north solid$')
    south = shell_one(r'^\d+ Primary bathroom west wall — south solid$')
    cb, nb, sb = bbox(closet), bbox(north), bbox(south)
    if abs(cb[5] - nb[4]) > 0.02 or not (cb[4] < z0 < cb[5]) or not (nb[5] - 0.02 < z1 < sb[5]) \
            or max(abs(cb[0] - nb[0]), abs(cb[1] - nb[1]), abs(sb[0] - nb[0]), abs(sb[1] - nb[1])) > 0.01:
        raise RuntimeError(f'the west wall is not where the spec expects it: {[round(float(v), 3) for v in cb + nb + sb]}')
    was = {'closet wall z1': round(float(cb[5]), 3), 'north solid z': (round(float(nb[4]), 3), round(float(nb[5]), 3)),
           'south solid z0': round(float(sb[4]), 3)}
    x0, x1 = nb[0], nb[1]
    move_face(closet, 'z', cb[5], z0)                    # the closet's west wall ends on the window's north jamb
    move_face(south, 'z', sb[4], z1)                     # the south solid starts on its south jamb
    _reshape(north, x0, x1, 0.0, s, z0, z1)              # the wall under the sill
    _like(north, 'Primary bathroom west wall — above the window', x0, x1, h, nb[3], z0, z1)

    # ---- the shower niche: a recess in the bath face of the south solid
    if S.V19_BATH_SHOWER_NICHE_WALL != 'west':
        raise RuntimeError('v19 bath: the shower niche is cut into the west wall (V19_BATH_SHOWER_NICHE_WALL)')
    nz0, nz1, ny0, ny1, dep = S.V19_BATH_SHOWER_NICHE
    sb = bbox(south)
    out = {'removed': gone, 'opening z': (z0, z1), 'sill, head': (s, h), 'was': was}
    if not (sb[4] < nz0 - 0.3 and sb[5] > nz1 + 0.3 and sb[1] - sb[0] > dep + 0.15 and sb[2] < ny0 - 0.3 and sb[3] > ny1 + 0.3):
        raise RuntimeError(f'the west wall does not take the shower niche: {[round(float(v), 3) for v in sb]}')
    nm = 'Primary bathroom west wall — south solid'
    _like(south, f'{nm} (south of the shower niche)', sb[0], sb[1], sb[2], sb[3], nz1, sb[5])
    _like(south, f'{nm} (below the shower niche)', sb[0], sb[1], sb[2], ny0, nz0, nz1)
    _like(south, f'{nm} (above the shower niche)', sb[0], sb[1], ny1, sb[3], nz0, nz1)
    _like(south, f'{nm} (behind the shower niche)', sb[0], sb[1] - dep, ny0, ny1, nz0, nz1)
    move_face(south, 'z', sb[5], nz0)
    out['niche'] = [nz0, nz1, ny0, ny1, round(float(sb[1] - dep), 3)]
    bpy.context.view_layer.update()

    # ---- the window: the house's one-sash casement, by the schedule's row (the hole is the one made above:
    # kit.window checks that it is open and that wall stands beside both jambs, and builds the unit once)
    row = S.V19_WINDOWS['W13']
    if tuple(row['range']) != (z0, z1) or tuple(row['y']) != (s, h) or row['hinge']['sash'] != S.V19_BATH_WIN_HINGE \
            or (row['glass_kind'] == 'obscure') != (S.V19_BATH_WIN_GLASS == 'glass_frosted'):
        raise RuntimeError("revision_spec: V19_BATH_WIN_* and V19_WINDOWS['W13'] do not agree")
    w = kit.window(ctx, 'W13', cut=False, name='Primary bath window W13')
    bpy.context.view_layer.update()
    g = kit.find_pane('W13')
    out['glass'] = [round(float(v), 3) for v in bbox(g)]
    out['glass kind'] = g.data.materials[0].name
    out['hinge stile'] = w['hinge']
    return out


def kitchen_skylight(ctx):
    """Kitchen / dining ceiling. First round (7): the concept's skylight parts go and one ceiling slab is built east
    of the central panel. v9 skylights (tenth round, 2026-11-30): the owner's marked plan has no skylight over the
    sink run, so W16 is REMOVED (the slab built here and the east roof plane are simply not cut there), and draws one
    6'-0" x 4'-0" over the open floor north of the island: the DINING skylight (revision_spec.DINING_SKY), with the
    two cans that stood in its footprint re-laid south of it. bl/skylights.kitchen_dining."""
    from . import skylights                                                                  # v9 skylights
    gone = remove(find(r'^\d+ Kitchen skylight —'))
    gone += remove(find(r'^\d+ House ceiling — skylight (east|north|south) panel$'))
    box(ctx, 'Kitchen ceiling (east of the central panel)', 28.41, 39.42, 8.0, 8.12, 0.0, 31.24, 'paint_ceiling', COLL_SHELL)
    return {'removed': gone, **skylights.kitchen_dining(ctx)}                                # v9 skylights


def foyer_skylights(ctx):
    """v9 skylights (tenth round): the first round's two foyer skylights (W18, W19) are REMOVED (not cut: the hall
    ceiling, the entry vault and the entry roof's east slope stay whole) and ONE is built between them, 2'-0" x 4'-0"
    (revision_spec.FOYER_SKY); the slot diffuser that crossed its place moves north. bl/skylights.foyer."""
    from . import skylights
    return skylights.foyer(ctx)


def primary_bath_skylight(ctx):
    """v9 skylights (tenth round): the owner draws a skylight in the primary bath again (the ninth round had removed
    W20 with Option B): 2'-0" x 3'-6" beside the west window, 6 in in from the wall (revision_spec.PRIMARY_BATH_SKY).
    bl/skylights.primary_bath. It runs before primary_bath_fit_out, whose ceiling lights are laid clear of the well."""
    from . import skylights
    return skylights.primary_bath(ctx)


def kitchen_ceiling(ctx):
    """A repair that still holds, taken out of kitchen_skylight (which apply() does not run since the nineteenth
    round): the concept's kitchen skylight parts go and the kitchen's ceiling is one slab east of the central
    panel. Nothing is cut here: the dining skylight W21 is cut with the roof, by outside_v19.
    The slab starts at x 28.414 (ruling D of Part 0 section 0.8): there the central panel 4126 and `Kitchen ceiling
    beside the foyer` end, so the three butt (from 28.41 it lay 0.004 ft inside them, underside in underside). The
    number is read off the panel's own east edge (28.4144 as the warp leaves it), so that not even 0.0004 ft laps."""
    gone = remove(find(r'^\d+ Kitchen skylight —'))
    gone += remove(find(r'^\d+ House ceiling — skylight (east|north|south) panel$'))
    cen = find(r'^\d* ?Original house ceiling central panel', COLL_SHELL)
    x0 = float(bbox(cen[0])[1]) if len(cen) == 1 else 28.414
    if abs(x0 - 28.414) > 0.002:                         # not the panel this was written for: the ruling's number
        x0 = 28.414
    box(ctx, 'Kitchen ceiling (east of the central panel)', x0, 39.42, 8.0, 8.12, 0.0, 31.24, 'paint_ceiling', COLL_SHELL)
    return {'removed': gone, 'slab x, z': [round(x0, 4), 39.42, 0.0, 31.24]}


# Nineteenth round: the four skylights' object names (bl/skylights.build takes the name; it must keep the word
# "skylight", which revision_spec.WINDOW_SKIP and check_holes.py go by). Ids: revision_spec.V19_SKYLIGHTS.
V19_SKYLIGHT_NAMES = {'W20': 'Primary bath skylight', 'W21': 'Dining skylight',
                      'W22': 'Foyer skylight east', 'W23': 'Foyer skylight west'}


def outside_v19(ctx):
    """Nineteenth round, the OUTSIDE team's step: the new roof, the garage's shell, then the four skylights.

    It runs after every area's walls, ceilings and units, because bl/skylights.py finds the roof plane and the
    ceiling over a well by rays, and before the fit-out steps, whose ceiling lights are laid clear of the wells.
    Three parts, each in its own try / except, so that one failing does not stop the others; the result shows
    each part's own result, and a part that failed reads 'FAILED: ..' there (and so on the `revisions:` line):
    * 'roof': bl/roof.py, `rebuild(ctx)` (V19-OUTSIDE-01 to -08, -12 to -14): the concept's roof pieces go and
      the set's roof is built (A2.0, A3.0), with the chimney, the bay's flat top and the street faces' stucco.
    * 'garage': bl/garage.py, `shell(ctx)` (the garage's lowered floor, its step, its door openings, the entry
      recess, and the house's street and rear corners closed as plain arrises). While that file or that
      function does not exist the part says so and builds nothing.
    * 'skylights': bl/skylights.build for each row of revision_spec.V19_SKYLIGHTS (V19-OUTSIDE-09 to -11), given
      the clear WELL (the drawn rectangle is the unit's frame; the well is 2 in inside it). One failing well
      does not stop the others. The two foyer units stand beside the foyer roof's ridge: their flashing aprons
      end under the ridge cap. The wells of the earlier rounds (kitchen_skylight, foyer_skylights,
      primary_bath_skylight) are not cut any more."""
    import importlib
    import os
    import traceback
    from . import revision_spec as S
    here = os.path.dirname(os.path.abspath(__file__))
    out = {}

    def failed(e):
        traceback.print_exc()
        return f'FAILED: {e!r}'

    try:                                                 # 1. the roof
        from . import roof
        out['roof'] = roof.rebuild(ctx)
    except Exception as e:
        out['roof'] = failed(e)
    bpy.context.view_layer.update()

    try:                                                 # 2. the garage's shell (the ground team's file)
        if not os.path.exists(os.path.join(here, 'garage.py')):
            out['garage'] = {'todo': True, 'state': 'bl/garage.py is not written'}
        else:
            garage = importlib.import_module(f'{__package__}.garage')
            if hasattr(garage, 'shell'):
                out['garage'] = garage.shell(ctx)
            else:
                out['garage'] = {'todo': True, 'state': 'bl/garage.py has no shell(ctx)'}
    except Exception as e:
        out['garage'] = failed(e)
    bpy.context.view_layer.update()

    sky = out['skylights'] = {}                          # 3. the four skylights, after the roof
    try:
        from . import skylights
    except Exception as e:
        out['skylights'] = failed(e)
        return out
    for wid, name in V19_SKYLIGHT_NAMES.items():
        row = S.V19_SKYLIGHTS[wid]
        try:
            apron = skylights.apron_at_ridge(row['well'], S.V19_FOYER_CENTRE_X) if row['over'] == 'foyer' else None
            sky[wid] = skylights.build(ctx, name, *row['well'], apron=apron)
        except Exception as e:                           # report, cut the next one
            sky[wid] = failed(e)
        bpy.context.view_layer.update()
    return out


def _bath_floor_slabs(ctx):
    """The primary bath's floor slabs as the suite's steps need them: the shell's shower floor slab (the concept's
    shower in the south-west corner) goes, and the bath's porcelain slab is carried north to the centre line of
    the closet / bath wall (revision_spec.PRIMARY_BATH_CLEAR, z from 18.945). It works once in a build and gives
    the same report to every caller. Until the nineteenth round these were the first lines of
    primary_bath_fit_out; _bath_linen_niche, which copies this slab into the recess, is a step of its own now and
    runs earlier, so both call this."""
    from . import revision_spec as S
    if 'bath floor slabs' in ctx.stats:
        return ctx.stats['bath floor slabs']
    out = ctx.stats['bath floor slabs'] = {
        'old shower floor removed': remove(find(r'^\d+ Primary shower stone floor', COLL_SHELL))}
    zn = S.PRIMARY_BATH_CLEAR[2] - 0.18                  # the centre line of the 0.36 ft north wall
    for ob in find(r'^\d+ Primary ensuite porcelain floor$', COLL_SHELL):
        b = bbox(ob)
        if b[4] > zn + 0.01:
            move_face(ob, 'z', b[4], zn)
        out['floor slab z'] = (round(float(bbox(ob)[4]), 3), round(float(bbox(ob)[5]), 3))
    bpy.context.view_layer.update()
    return out


def _bath_linen_niche(ctx):
    """v19 bath. Nineteenth round (2026-12-10; DESIGN_V19, item V19-SUITE-21): the recess in the primary bath's
    north-east corner, the former hall closet (revision_spec.V19_BATH_LINEN: x 9.725..11.308, z 18.945..20.778,
    1'-7" deep x 1'-10" wide, head 6'-8"), which sheet A2.1 draws as a closed box. This prepares the architecture
    of the recess; its flush white front, a built-in linen cabinet's pair of doors in the plane of the bath's east
    wall, is the baths zone's (bl/zones/baths_primary._linen_cabinet). Until the eighteenth round the recess was
    an open linen niche with shelves, 11/16 in wider (to z 20.835).

    The recess's south face is the north face of the shared bath's north wall, which the north area builds 5 in
    thick on this side (z 20.778..21.195, from x 10.075 east: bl/rev19/north.py, after this step). The suite owns
    the stub at that wall's west end, `Primary bath east wall north extension` (x 9.725..10.075), and gives it its
    north face on z 20.778 here; the head piece ends on the same face.

    It works on the model as the suite's rooms left it, whatever they built in the closet's place:

    * the bath's east wall: the stretch z 18.945..20.778 goes. Any piece of that wall standing in the mouth is cut
      back to the stub between the recess and the old wall's north end (z 20.778..21.015), which is built if it is
      missing; the stub ends, in x, on the west end of the shared bath's north wall. A wall of any other kind in
      the recess is an error;
    * the head: one painted block from 6'-8" to the ceiling over the whole recess, under which the front stands;
    * baseboards of the shell: those that stood on the removed wall go; a run that crosses the mouth along the
      bath's face is cut to the part south of it; the run on the shared bath's north wall, which ran through the
      closet into the hall, starts inside the hall wall (its start stays on bl/revisions.skirting_trim's 0.05 ft
      sample grid, so its trimmed end in the hall cannot move); the runs inside the recess (its north wall, the
      hall wall's face) go: they would stand behind the closed front;
    * the floor: a copy of the bath's slab lies in the recess (to the centre line of the hall wall and under the
      shared bath's north wall); it is hidden behind the front;
    * the hall closet's shelves of the suite's zone (`ps hall closet shelf ...`), if that still builds them, go.

    It is a step of its own in apply(), after the suite's other wall steps and before every area's walls. It needs
    the bath's floor slab at its place, so it calls _bath_floor_slabs."""
    from . import revision_spec as S
    _bath_floor_slabs(ctx)
    nx0, nx1, nz0, nz1 = S.V19_BATH_LINEN
    head = S.V19_BATH_LINEN_HEAD
    out = {}

    def r3(v):
        return [round(float(a), 3) for a in v]

    def walls():
        got = []
        for o in bpy.data.collections[COLL_SHELL].all_objects:
            if o.type != 'MESH' or len(o.data.vertices) != 8 or SKIRT.search(o.name):
                continue
            b = bbox(o)
            if b[3] - b[2] > 1.0 and b[0] < nx1 + 1.0 and b[1] > nx0 - 1.0 and b[4] < nz1 + 1.0 and b[5] > nz0 - 1.0:
                got.append((o, b))
        return got

    def covered(ws, x, y, z):
        return [o for o, b in ws if b[0] - 1e-3 <= x <= b[1] + 1e-3 and b[2] - 1e-3 <= y <= b[3] + 1e-3 and b[4] - 1e-3 <= z <= b[5] + 1e-3]
    div = [o for o in find(r'^\d+ Original bath / ensuite divider$', COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
    if len(div) != 1:
        raise RuntimeError(f"the bath's east wall: {len(div)} pieces, expected 1")
    div = div[0]
    db = bbox(div)
    ex0, ex1, top = db[0], db[1], db[3]
    if abs(ex0 - nx0) > 0.01 or db[4] < nz1 - 0.01:
        raise RuntimeError(f"the bath's east wall is not where the spec expects it: {r3(db)}")
    # ---- 1. the mouth: whatever stands in it
    # (the stub that stays ends, in x, on the west end of the shared bath's north wall, which runs 0.01 ft into the
    # east wall: the recess's south side is then the stub's end and that wall's face side by side, not one over the
    # other. That wall's north face stands on z 20.835 when this step runs and on z 20.778 once the north area has
    # built it thicker: it is found either way)
    ws = walls()
    sx1 = min([b[0] for o, b in ws if b[0] > ex0 + 0.02 and b[0] < ex1 and b[1] > ex1 + 0.3 and b[4] < nz1 + 0.1 and b[5] > nz1 + 0.2
               and b[2] < 1.0 and b[3] > 7.0] or [ex1])
    cut = []
    for o, b in ws:
        if b[0] < nx1 - 0.02 and b[1] > nx0 + 0.02 and b[2] < head - 0.1 and b[3] > 0.1 and b[4] < nz1 - 0.03 and b[5] > nz0 + 0.03:
            if not (b[0] > ex0 - 0.02 and b[1] < ex1 + 0.02):
                raise RuntimeError(f'a wall stands in the linen recess: {o.name!r} {r3(b)}')
            if b[5] > nz1 + 0.05:                        # it runs on south of the recess: that part stays
                _reshape(o, b[0], min(b[1], sx1), b[2], b[3], nz1, b[5])
                cut.append((o.name, r3((b[4], b[5])), r3((nz1, b[5])), 'x1', round(float(min(b[1], sx1)), 3)))
            else:
                cut.append((o.name, r3((b[4], b[5])), 'removed'))
                remove([o])
    out['east wall pieces cut'] = cut
    bpy.context.view_layer.update()
    ws = walls()
    xm, zm = (ex0 + ex1) / 2, (nz0 + nz1) / 2
    # ---- 2. the stub between the recess and the old wall's north end
    if db[4] > nz1 + 0.02 and not covered(ws, xm, 4.0, (nz1 + db[4]) / 2):
        stub = _like(div, 'Primary bath east wall north end', ex0, sx1, db[2], top, nz1, db[4])
        _paint_all(stub)
        out['stub built'] = r3(bbox(stub))
    bpy.context.view_layer.update()
    out['stub'] = [r3(b) for o, b in walls() if b[0] > ex0 - 0.02 and b[1] < ex1 + 0.02 and abs(b[4] - nz1) < 0.005 and b[5] < db[4] + 0.02] \
        or f'FAILED: no wall piece of the east wall has its north face on z {nz1}'
    # ---- 3. the head: wall and recess under one flat head
    hx0 = nx0
    over = covered(ws, xm, (head + top) / 2, zm)
    if over:                                             # a header is there already: only the recess behind it
        hx0 = max(bbox(o)[1] for o in over)
        out['header found'] = [o.name for o in over]
    hd = _like(div, 'Primary bath linen niche head', hx0, nx1, head, top, nz0, nz1)
    _paint_all(hd)
    out['head'] = r3(bbox(hd))
    # ---- 4. baseboards of the shell in the recess
    sk = []
    for o in list(bpy.data.collections[COLL_SHELL].all_objects):
        if o.type != 'MESH' or len(o.data.vertices) != 8 or not SKIRT.search(o.name):
            continue
        b = bbox(o)
        along_x = (b[1] - b[0]) >= (b[5] - b[4])
        # (a board on the hall face of the shared bath's north wall stands just north of that face, z 20.758..20.838
        # when this step runs: it counts as in the recess although it starts within a hair of the recess's south face)
        on_south = along_x and abs(b[4] - nz1) < 0.1
        if not (b[0] < nx1 - 0.01 and b[1] > nx0 - 0.06 and b[5] > nz0 + 0.01 and b[3] < 1.0 and (b[4] < nz1 - 0.01 or on_south)):
            continue
        if not along_x and b[1] < nx0 + 0.02:            # on the bath face of the wall that went
            if b[5] > nz1 + 0.05:
                _reshape(o, b[0], b[1], b[2], b[3], nz1, b[5])
                sk.append((o.name, 'cut to z', r3((nz1, b[5]))))
            else:
                sk.append((o.name, 'removed'))
                remove([o])
        elif not along_x and b[0] > nx0 + 0.02 and b[1] < nx1 - 0.09:      # on the closet face of the wall that went
            sk.append((o.name, 'removed'))
            remove([o])
        elif on_south and b[1] > nx1 + 0.3 and b[0] < nx1 - 0.02:
            # the run on the shared bath's north wall, which goes on into the hall: it starts inside the hall wall
            n = math.ceil((nx1 + 0.02 - b[0]) / 0.05 - 1e-6)
            x_new = b[0] + n * 0.05
            _reshape(o, x_new, b[1], b[2], b[3], b[4], b[5])
            sk.append((o.name, 'starts at x', round(float(x_new), 3), 'was', round(float(b[0]), 3)))
        elif b[0] > nx0 + 0.3 and b[1] < nx1 + 0.06 and b[5] < nz1 + 0.07:
            # a run inside the recess (on its north wall, on the hall wall's face): behind the closed front
            sk.append((o.name, 'removed (inside the recess)'))
            remove([o])
    out['baseboards'] = sk
    # ---- 5. the floor (to the centre line of the hall wall, and to the centre line of the shared bath's north wall
    # as the north area builds it)
    slab = [o for o in find(r'^\d+ Primary ensuite porcelain floor$', COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8]
    if len(slab) != 1:
        raise RuntimeError(f"the bath's floor slab: {len(slab)} pieces, expected 1")
    sb = bbox(slab[0])
    fl = _like(slab[0], 'Primary ensuite porcelain floor — linen niche', sb[1], nx1 + 0.18, sb[2], sb[3], sb[4],
               nz1 + S.V19_WALL_NEW / 2)
    out['floor'] = r3(bbox(fl))
    # ---- 6. the suite zone's hall closet shelves
    out['hall closet shelves removed'] = remove(find(r'^ps hall closet shelf'))
    bpy.context.view_layer.update()
    ws = walls()
    out['hall wall behind the niche'] = [o.name for o in covered(ws, nx1 + 0.18, 3.0, zm)] or 'OPEN (the hall closet door is still there)'
    out['hall closet door parts left'] = len(find(r'^Hall closet door'))
    return out


def primary_bath_fit_out(ctx):
    """The primary bath is fitted out here, after the warp and in plan feet, by the baths zone
    (bl/zones/baths_primary.build_room): wall finishes, the tub, the shower, the vanity wall, the toilet, the linen
    cabinet's front, fixtures, lights (since the sixth round, 2026-11-20). Without the baths zone (`--zones` without
    it) only the floor slabs are prepared.

    Nineteenth round (v19 bath; DESIGN_V19, items V19-SUITE-14 to -21): build_room lays the room out as sheet A2.1
    of sizes/latestDesign.pdf draws it (revision_spec.V19_BATH_*). What it builds on is prepared by steps that run
    before it: the suite's rooms (the walls, the door D08), bath_window (W13 and the shower niche's recess in the
    west wall), _bath_linen_niche (the recess of the linen cabinet; a step of its own in apply() since this round)
    and outside_v19 (the skylight W20's well, cut with the roof). Nothing is cut here: the bath's south wall, where
    the seventeenth and eighteenth rounds had the shower niche, stays whole.

    The floor: _bath_floor_slabs takes the shell's shower floor slab away (the concept's shower) and carries the
    bath's slab north to the centre line of the closet / bath wall (the room is 9'-6" x 9'-5" since the ninth
    round: revision_spec.PRIMARY_BATH_CLEAR), so the floor finish changes under the bath door's leaf."""
    out = dict(_bath_floor_slabs(ctx))
    bpy.context.view_layer.update()
    if bpy.data.collections.get('zone_baths_primary') is None:
        out['fit-out'] = 'baths zone not built: skipped'
        return out
    from .zones import baths_primary
    out.update(baths_primary.build_room(ctx))
    return out


def entry_vault_closure(ctx):
    """Close the strip between the entry vault's rear edge (eaves 9.05 ft, ridge 11.2 ft) and the
    rear gable below it (eaves 8 ft): looking up from the foyer it opened into the attic."""
    vault = find(r'Coordinated entry vaulted ceiling')
    gable = find(r'Coordinated entry rear gable')
    if not vault or not gable:
        return 0
    vb = [bbox(o) for o in vault]
    x0 = min(b[0] for b in vb)
    x1 = max(b[1] for b in vb)
    z0 = min(b[4] for b in vb)
    xr = (x0 + x1) / 2
    eave = min(b[2] for b in vb) + 0.10
    ridge = max(b[3] for b in vb) + 0.10
    zf, zb = z0 - 0.06, z0 + 0.06
    for tag, xa, xb, ya, yb in (('W', x0, xr, eave, ridge), ('E', xr, x1, ridge, eave)):
        lo = [(xa, 7.95, zf), (xb, 7.95, zf), (xb, 7.95, zb), (xa, 7.95, zb)]
        hi = [(xa, ya, zf), (xb, yb, zf), (xb, yb, zb), (xa, ya, zb)]
        _slab(f'Entry vault rear infill {tag}', lo, hi, 'paint_wall', COLL_SHELL, ctx)
    return 2


def _reshape(ob, x0, x1, y0, y1, z0, z1):
    """Stretch a plain box piece (a wall, a baseboard) onto the SCENE-ft box x0..x1, y0..y1, z0..z1."""
    w, mw = _world(ob)
    for k, sgn, (a, b) in ((0, 1.0, (x0, x1)), (2, 1.0, (y0, y1)), (1, -1.0, (z0, z1))):
        v = sgn * w[:, k] / FT
        lo, hi = v.min(), v.max()
        w[:, k] = sgn * (a + (v - lo) / max(hi - lo, 1e-9) * (b - a)) * FT
    _set_world(ob, w, mw)
    return ob


def _like(src, name, *b):
    """A copy of the shell piece `src` reshaped onto the box b. The copy keeps src's materials, collection and
    `scene_index`, so it is baked with its family (a wall copy is class 'wall', not 'base') and is found by the
    shell checks (baseboards, check_holes)."""
    return _reshape(_copy(src, name), *b)


def _paint_all(ob):
    """Every face of a wall piece on its first material slot (interior paint)."""
    for poly in ob.data.polygons:
        poly.material_index = 0


def laundry_closet(ctx):
    """Fourth round, owner's correction of 2026-11-20: the laundry closet carved out of Bedroom 4's north-east
    corner, opening east onto the foyer (revision_spec.LAUNDRY_*), and its stacked pair.

    The opening is cut into the Bedroom 4 / foyer wall (the "host", shell piece 3338): the piece north of it and the
    header are copies of the host, the host itself keeps the part south of the opening. The two new walls are copies
    of the host too, so every piece carries its interior paint on all faces and its `scene_index` (the web bake files
    them under 'wall'); both rooms use the same wall paint, so each face has the paint of the room it looks into.
    The west wall is split around a real recess for the washer outlet box (a thin piece is left behind it on the
    bedroom side). Baseboards: the two existing runs on the host wall are cut at the jamb liners; new runs (copies of
    them) go along both faces of the new walls and round the outside corner. The door follows the house's other
    interior doors: painted jamb liners and head trim standing off both wall faces, flush slab leaves (a pair, shown
    wide open against the foyer wall), black hardware; an oak threshold strip marks the opening in the floor."""
    from . import laundry
    cx0, cx1, cz0, cz1 = LAUNDRY_CLEAR
    t = LAUNDRY_WALL_T
    d0, d1 = LAUNDRY_DOOR_Z
    head, ln, ow = LAUNDRY_DOOR_HEAD, LAUNDRY_DOOR_LINER, LAUNDRY_DOOR_LINER_PROUD
    embed = 0.01                                        # new wall ends run this far into the walls they butt against
    out = {}

    def shell_one(pat, pick=lambda b: True):
        obs = [o for o in find(pat, COLL_SHELL) if o.type == 'MESH' and len(o.data.vertices) == 8 and pick(bbox(o))]
        return obs[0] if obs else None

    # ---- the host wall and the door opening in it
    host = shell_one(rf'^\d+ {re.escape(LAUNDRY_HOST_WALL)}$')
    if host is None:
        raise RuntimeError(f'host wall {LAUNDRY_HOST_WALL!r} not found')
    hb = bbox(host)
    hx0, hx1 = hb[0], hb[1]
    if max(abs(hx0 - LAUNDRY_HOST_WALL_X[0]), abs(hx1 - LAUNDRY_HOST_WALL_X[1])) > 0.01 or hb[4] > d0 - 0.1 or hb[5] < d1 + 0.1:
        raise RuntimeError(f'host wall is not where the spec expects it: {[round(v, 3) for v in hb]}')
    _paint_all(host)
    ceil = [ceiling_y(x, z) for x, z in ((cx0 + 0.1, cz0 + 0.1), (cx1 - 0.1, cz0 + 0.1), (cx0 + 0.1, cz1 - 0.1),
                                         (cx1 - 0.1, cz1 - 0.1), ((cx0 + cx1) / 2, (cz0 + cz1) / 2), (cx0 - t / 2, cz1 + t / 2))]
    top = max(LAUNDRY_CEILING, max(ceil))
    out['ceiling y'] = [round(min(ceil), 3), round(max(ceil), 3)]
    walls = {}
    for name, wx0, wx1, wy0, wy1, wz0, wz1 in laundry_walls():
        wy1 = top if wy1 == LAUNDRY_CEILING else wy1
        if name.endswith('north return'):               # the host's own faces and north end
            wx0, wx1, wz0 = hx0, hx1, hb[4]
        elif name.endswith('header'):
            wx0, wx1 = hx0, hx1
        elif name.endswith('west wall'):                # into Bedroom 4's north wall
            wz0 -= embed
        elif name.endswith('south wall'):               # into the new west wall and into the host wall
            wx0, wx1 = wx0 - embed, hx0 + embed
        walls[name] = _like(host, name, wx0, wx1, wy0, wy1, wz0, wz1)
    move_face(host, 'z', hb[4], d1)                     # the host keeps the part between the opening and door D04
    out['host wall'] = {'was z': [round(hb[4], 3), round(hb[5], 3)], 'now z': [round(v, 3) for v in bbox(host)[4:6]]}
    out['walls'] = len(walls) + 1

    # ---- recess for the washer outlet box: the west wall is split around it (north / below / above / behind)
    recess = None
    ww = walls.get('Laundry closet west wall')
    if ww is not None:
        rz0, rz1, ry0, ry1, dep = LAUNDRY_HOOKUP_RECESS
        b = bbox(ww)
        if b[4] < rz0 - 0.05 and b[5] > rz1 + 0.05 and b[1] - b[0] > dep + 0.05:
            _like(ww, 'Laundry closet west wall (north of the outlet box)', b[0], b[1], b[2], b[3], b[4], rz0)
            _like(ww, 'Laundry closet west wall (below the outlet box)', b[0], b[1], b[2], ry0, rz0, rz1)
            _like(ww, 'Laundry closet west wall (above the outlet box)', b[0], b[1], ry1, b[3], rz0, rz1)
            _like(ww, 'Laundry closet west wall (behind the outlet box)', b[0], b[1] - dep, ry0, ry1, rz0, rz1)
            move_face(ww, 'z', b[4], rz1)
            recess = LAUNDRY_HOOKUP_RECESS
    out['outlet recess'] = bool(recess)

    # ---- baseboards (shell pieces named "skirting": skirting_trim and check_holes look after them)
    def host_run(pick):
        return shell_one(r'^\d+ Painted skirting — ' + re.escape(LAUNDRY_HOST_WALL[:24]),
                         lambda b: pick(b) and b[4] < d0 and b[5] > d1)
    sk_bed = host_run(lambda b: b[1] < hx0 + 0.02)       # Bedroom 4 face of the host wall
    sk_foy = host_run(lambda b: b[0] > hx1 - 0.02)       # foyer face
    src = sk_bed or sk_foy or shell_one(r'^\d+ Painted skirting')
    if sk_bed is not None:
        sb = bbox(sk_bed)
        sy0, sy1, proud, sunk = sb[2], sb[3], hx0 - sb[0], sb[1] - hx0
    else:
        sy0, sy1, proud, sunk = 0.025, 0.455, 0.055, 0.002
    nb = shell_one(r'^\d+ Painted skirting — Old front wall below shared', lambda b: b[4] > cz0 - 0.05 and b[1] > cx1 - 0.5)
    zn = bbox(nb)[5] if nb is not None else cz0 + proud  # the face of the north wall's own run: the others butt into it

    def skirt(name, bx0, bx1, bz0, bz1, corner=False):
        nm = f'Laundry closet plinth block {name}' if corner else f'Painted skirting — Laundry closet {name}'
        if src is not None:
            return _like(src, nm, bx0, bx1, sy0, sy1, bz0, bz1)
        return box(ctx, nm, bx0, bx1, sy0, sy1, bz0, bz1, 'paint_trim', COLL_SHELL)
    la, lb = d0 - ln, d1 + ln                           # outer edges of the jamb liners
    xo, zo = cx0 - t, cz1 + t                           # the new walls' Bedroom 4 faces
    if sk_bed is not None:                              # Bedroom 4 side of the host wall: closet N stub | closet S stub | bedroom
        sb = bbox(sk_bed)
        _like(sk_bed, 'Painted skirting — Laundry closet inside east N', sb[0], sb[1], sy0, sy1, sb[4], la)
        _like(sk_bed, 'Painted skirting — Laundry closet inside east S', sb[0], sb[1], sy0, sy1, lb, cz1 - proud)
        move_face(sk_bed, 'z', sb[4], zo + proud)
    if sk_foy is not None:                              # foyer side: north of the door | south of the door
        sb = bbox(sk_foy)
        _like(sk_foy, 'Painted skirting — Laundry closet foyer face N', sb[0], sb[1], sy0, sy1, sb[4], la)
        move_face(sk_foy, 'z', sb[4], lb)
    skirt('inside west', cx0 - sunk, cx0 + proud, zn, cz1 - proud)
    skirt('inside south', cx0 - sunk, hx0 + sunk, cz1 - proud, cz1 + sunk)
    skirt('west wall, Bedroom 4 face', xo - proud, xo + sunk, zn, zo)
    skirt('south wall, Bedroom 4 face', xo, hx0 + sunk, zo - sunk, zo + proud)
    # the outside corner is closed with a block: a run that turned the corner would have no wall behind its last
    # 5/8 in and skirting_trim would cut it back
    skirt('SW', xo - proud, xo, zo, zo + proud, corner=True)
    out['baseboards'] = {'section y': [round(sy0, 3), round(sy1, 3)], 'proud': round(proud, 3),
                         'host runs cut': [sk_bed is not None, sk_foy is not None]}

    # ---- floor: the oak slabs run under the host wall, so the floor continues through the opening; a flat oak
    # threshold strip between the liners marks the line (its top stays under the closed leaves' bottom edge).
    # One patch of the same oak lies 1/32 in under the floor over the whole footprint and the opening (like
    # floor_gaps' patches): the north slab's skewed north edge stops up to 0.05 ft short of Bedroom 4's north wall
    # inside the closet (under that wall's baseboard, where floor_gaps' probes cannot see it), and the two slabs'
    # joint (floor_overlap) crosses the closet under the units.
    floor = [o for o in find(r'^\d+ Oak floor substrate$', COLL_SHELL) if _overlap(bbox(o), cx0, cx1, cz0, cz1)]
    if floor:
        fy = max(bbox(o)[3] for o in floor)
        patch = ctx.box('Floor seam patch laundry closet', cx0 - 0.1, hx1 - 0.01, fy - 0.1, fy - 0.0026, cz0 - 0.1, cz1 + 0.1,
                        None, COLL_SHELL)
        if floor[0].data.materials:
            patch.data.materials.append(floor[0].data.materials[0])
    out['floor'] = [re.sub(r'^\d+ ', '', o.name) for o in floor]
    c = COLL_OPEN
    th = box(ctx, 'Laundry closet door threshold', hx0 - ow, hx1 + ow, -0.005, LAUNDRY_THRESHOLD_Y, d0 + ln, d1 - ln,
             'white_oak_veneer', c)
    ctx.add_bevel(th, 0.006, 2)

    # ---- door: jamb liners and head trim like the other interior doors, a pair of flush slab leaves standing open
    box(ctx, 'Laundry closet door jamb N', hx0 - ow, hx1 + ow, 0.0, head - 0.08, d0 - ln, d0 + ln, 'paint_trim', c)
    box(ctx, 'Laundry closet door jamb S', hx0 - ow, hx1 + ow, 0.0, head - 0.08, d1 - ln, d1 + ln, 'paint_trim', c)
    box(ctx, 'Laundry closet door head trim', hx0 - ow, hx1 + ow, head - 0.08, head + 0.06, d0 - ln, d1 + ln, 'paint_trim', c)
    leaves = laundry_leaves()
    for leaf in leaves:
        ctx.box_c(leaf['name'], leaf['center'], leaf['size'], leaf['rot'], 'door_slab', c, bevel=0.006, segments=2)
        laundry.door_hardware(ctx, leaf, c)
    out['door'] = {'opening z': (round(d0, 4), round(d1, 4)), 'head': head,
                   'leaves': {leaf['side']: [round(v, 3) for v in leaf['aabb']] for leaf in leaves}}

    # ---- contents: stacked washer / dryer, hookups, ceiling light
    out['contents'] = laundry.build(ctx, recess, top)
    out['clear'] = [round(v, 3) for v in LAUNDRY_CLEAR]

    # ---- Bedroom 4's side of the new walls: picture and hook rail (the room's furniture is the bedrooms zone's)
    try:
        from .zones import bedrooms
        out['bedroom 4 faces'] = bedrooms.bed4_closet_faces(ctx)
    except Exception as e:                              # decoration only: the closet stands without it
        import traceback
        traceback.print_exc()
        out['bedroom 4 faces'] = f'FAILED: {e!r}'
    return out


def laundry_fit_out(ctx):
    """Nineteenth round, the SOUTH team's fit-out step for the laundry closet and the foyer, after the warp and in
    plan feet. Three parts:

    * 'laundry closet' (V19-SOUTH-08): the stacked washer and dryer at the drawn place, the hook-ups on the west
      wall, the ceiling light: bl/laundry.fit_out. It is built in every build, as the closet's walls are.
    * 'closet walls, Bedroom 4 faces' (V19-SOUTH-08, Follows): the slim print on the closet's west wall and the
      peg rail with its tote on the closet's south wall, Bedroom 4 side: bl/zones/bedrooms.bed4_closet_faces.
      Without the bedrooms zone it is skipped.
    * 'foyer' (V19-SOUTH-32, -27): the console with its mirror and decor, the two canvases, the switch plates and
      the fittings on the 10 ft ceiling: bl/zones/hall_entry_garage_foyer.fit_out. Without the hall_entry_garage
      zone it is skipped.

    The closet and the foyer themselves are bl/rev19/foyer.py's (walls, D17's one leaf, ceiling, baseboards), and
    the two skylight wells are outside_v19's: all of them run before this step. laundry_closet above, which built
    walls, a pair of leaves and the contents in one go at the fourth round's size (3'-0" x 2'-10"), is not run any
    more. A part that raises does not stop the others; the step then raises with every failed part's message and
    what the others built, so the `revisions:` line reads FAILED."""
    out, bad = {}, []

    def closet():
        from . import laundry
        return laundry.fit_out(ctx)

    def bedroom4_faces():
        if 'bedrooms' not in ctx.stats:
            return 'zone bedrooms not built: skipped'
        from .zones import bedrooms
        return bedrooms.bed4_closet_faces(ctx)

    def foyer():
        from .zones import hall_entry_garage_foyer
        return hall_entry_garage_foyer.fit_out(ctx)

    for name, part in (('laundry closet', closet), ('closet walls, Bedroom 4 faces', bedroom4_faces), ('foyer', foyer)):
        try:
            out[name] = part()
        except Exception as e:                           # report, go on with the next part
            import traceback
            traceback.print_exc()
            bad.append(f'{name}: {e!r}')
        bpy.context.view_layer.update()
    if bad:
        raise RuntimeError(f'{"; ".join(bad)}; built: {out}')
    return out


def suite_rooms(ctx):
    """The primary suite south of the bed: its walls, its three doors and their baseboards. Nineteenth round
    (2026-12-10; sizes/latestDesign.pdf, sheet A2.1; items V19-SUITE-02, -09, -12, -13, -14; numbers:
    revision_spec.V19_SUITE_* and the schedule rows D08, D09, D10, D18): the bedroom is 13'-0" deep and open at
    full height into a 4'-8" VESTIBULE (D10, x 6.642 .. 11.308); the WALK-IN CLOSET is 6'-0" x 5'-0" behind a 5 in
    wall at x 6.225 / 6.642; its door D18 is a HINGED door in the bedroom's south wall (cut x 3.272 .. 5.772, hung
    on the east jamb at the closet face, open at 90 degrees along the closet's east wall); the BATH DOOR D08 is in
    the closet / bath wall (cut x 6.856 .. 9.356, hung on the east jamb at the bath face, open at 90 degrees into
    the bath); the SUITE ENTRY D09 (cut z 15.428 .. 18.095, as before) hangs on the south jamb at the vestibule
    face and stands open at 90 degrees along the bath wall. The hall face is plain; no attic hatch is built. The
    geometry is in bl/zones/primary_suite_rooms.py (walls as copies of the existing walls, so they bake as walls
    and carry the interior paint; liners, leaves and hardware; baseboards on every face). It runs before every
    other area's walls and before the bath's own steps (bath_window, _bath_linen_niche, primary_bath_fit_out),
    which build on these walls.
    (Tenth round: the closet 6'-1" with a pocket door in its east wall, the bath door swinging into the vestibule,
    the suite leaf on the hall face. Fourteenth round: the closet's pocket door in its north wall. Those numbers
    are revision_spec.SUITE_*, kept for the data tools.)"""
    from .zones import primary_suite_rooms
    return primary_suite_rooms.build(ctx)


def primary_bedroom_windows(ctx):
    """v8 suite. Ninth round (2026-11-29), the owner: "use the design in the optionB pdf". The primary bedroom's
    two west windows as Option B draws them (sheet SKA005 / SKA006, "2640 CASE"; revision_spec.SUITE_WIN_*): each
    2'-6" wide x 4'-0" high with one sash, sill 3'-0", head 7'-0"; W15 north of the bed at z 0.694..3.194, W14 south
    of it at z 10.257..12.757. (The shell builds W15 at z 1.107..3.937 and W14 at z 9.197..12.071, sills 2'-6".)

    * walls: the eight shell pieces of the west wall between the rear wall and the closet are put on the new jambs
      and sills (each keeps its paint inside and its cladding outside, so the old openings are closed inside and
      outside); the two that meet south of W14 now meet on the centre line of the bedroom's new south wall; the
      shell's baseboard pieces follow their walls;
    * the shell's two windows go, and both are built new and alike, in the manner of the shell's W14 (which the
      bath's W13 follows too): painted jamb, head and sill liners through the wall, a white stone sill that projects
      into the room and a little outside, a slim sash and one pane, plus a casement's folding operator on the sill
      liner and a lock on the free stile. The sash carries the frame material, so bl/revisions.white_windows makes it
      white.
    The roller shades are the zone's (bl/zones/primary_suite.build_shades), fitted to the same numbers.
    Nineteenth round (V19-SUITE-04, a KEEP item): the set's A2.1 and A3.0 draw the same two "2640 CASE" windows at
    the same places, so nothing here changed; the windows have plain glass (white_windows builds no grid bars in
    them any more)."""
    from . import revision_spec as RS
    s, h = RS.SUITE_WIN_Y
    so, ho = RS.SUITE_WIN_OLD_Y
    (n0, n1), (s0, s1) = RS.SUITE_WIN_Z['W15'], RS.SUITE_WIN_Z['W14']
    (p0, p1), (q0, q1) = RS.SUITE_WIN_OLD_Z['W15'], RS.SUITE_WIN_OLD_Z['W14']
    mid = (RS.SUITE_NORTH_WALL_Z[0] + RS.SUITE_NORTH_WALL_Z[1]) / 2

    def piece(pat, pick=lambda b: True, what=COLL_SHELL):
        obs = [o for o in find(pat, what) if o.type == 'MESH' and len(o.data.vertices) == 8 and pick(bbox(o))]
        if len(obs) != 1:
            raise RuntimeError(f'{pat!r}: {len(obs)} shell pieces, expected 1')
        return obs[0]

    def fit(ob, was, now):
        """Put a wall piece on (y0, y1, z0, z1) = now; None keeps a side. It must stand at `was` (None: not checked)."""
        b = bbox(ob)
        if any(w is not None and abs(b[2 + i] - w) > 0.02 for i, w in enumerate(was)):
            raise RuntimeError(f'{ob.name!r} is not where the spec expects it: {[round(float(v), 3) for v in b]}')
        _reshape(ob, b[0], b[1], *[b[2 + i] if v is None else v for i, v in enumerate(now)])
        return ob
    w = r'^\d+ Primary — west wall$'
    walls = [fit(piece(w, lambda b: b[3] - b[2] > 7.5), (None, None, None, p0), (None, None, None, n0)),
             fit(piece(w, lambda b: b[3] < so + 0.1), (0.0, so, p0, p1), (None, s, n0, n1)),
             fit(piece(w, lambda b: b[2] > ho - 0.1), (ho, None, p0, p1), (h, None, n0, n1)),
             fit(piece(r'^\d+ Primary west wall — north of added window$'), (None, None, p1, q0), (None, None, n1, s0)),
             fit(piece(r'^\d+ Primary west wall — added window sill wall$'), (0.0, so, q0, q1), (None, s, s0, s1)),
             fit(piece(r'^\d+ Primary west wall — added window header$'), (ho, None, q0, q1), (h, None, s0, s1))]
    south = piece(r'^\d+ Primary west wall — south of added window$')
    closet = piece(r'^\d+ Walk-in closet — west wall$')
    joint = bbox(south)[5]
    if abs(bbox(closet)[4] - joint) > 0.02 or not (s1 < mid):
        raise RuntimeError(f'the west wall south of W14 is not where the spec expects it: joint z {joint:.3f}')
    fit(south, (None, None, q1, joint), (None, None, s1, mid))
    if move_face(closet, 'z', bbox(closet)[4], mid) != 4:
        raise RuntimeError("the closet's west wall: its north end did not move")
    x0, x1 = bbox(walls[0])[:2]
    # the shell's baseboard pieces follow their wall pieces.
    # v8 integrate: each piece now runs exactly to the joint of its wall piece, so the five pieces are one unbroken
    # baseboard. (The shell stops every piece 0.016 ft short of each end of its wall piece, which leaves a 3/8 in slot
    # in the baseboard's upper band at every joint. With the sixth round's windows three of the four slots lay behind
    # the bed and the nightstands and one showed, at z 12.07; with Option B's jambs two showed, at z 0.69 beside the
    # rear wall and at z 12.76 beside the new south wall.)
    sk = r'^\d+ Painted skirting — Primary '
    runs = 0
    for pat, pick, a, b in ((sk + r'— west wall$', lambda bb: bb[4] < p0 - 0.5, None, n0),
                            (sk + r'— west wall$', lambda bb: bb[4] > p0, n0, n1),
                            (sk + r'west wall — north of added w', None, n1, s0),
                            (sk + r'west wall — added window sil', None, s0, s1),
                            (sk + r'west wall — south of added w', None, s1, RS.SUITE_NORTH_WALL_Z[0] - 0.043)):
        ob = piece(pat, pick or (lambda bb: True))
        fit(ob, (None,) * 4, (None, None, a, b))
        runs += 1
    c = COLL_OPEN
    gone = remove(find(w, c)) + remove(find(r'^\d+ Primary existing west window — deep painted sill', c)) \
        + remove(find(r'^\d+ Primary added west window — ', c))
    jw, rw = RS.SUITE_WIN_LINERS
    sx0, sx1 = RS.SUITE_WIN_SASH_X
    st, rl = RS.SUITE_WIN_SASH
    gx0, gx1 = RS.SUITE_WIN_GLASS_X
    white = ctx.mat(RS.WINDOW_WHITE)
    out = {'sill, head': (s, h), 'wall pieces': len(walls) + 2, 'baseboard pieces': runs, 'old window parts removed': gone,
           'wall joint south of W14 z': [round(float(joint), 3), round(mid, 3)]}
    for tag, (z0, z1) in sorted(RS.SUITE_WIN_Z.items()):
        nm = f'Primary bedroom window {tag}'
        box(ctx, f'{nm} head liner', x0, x1, h - rw, h, z0, z1, 'paint_trim', c)
        box(ctx, f'{nm} sill liner', x0, x1, s, s + rw, z0, z1, 'paint_trim', c)
        box(ctx, f'{nm} jamb liner N', x0, x1, s + rw, h - rw, z0, z0 + jw, 'paint_trim', c)
        box(ctx, f'{nm} jamb liner S', x0, x1, s + rw, h - rw, z1 - jw, z1, 'paint_trim', c)
        sill = box(ctx, f'{nm} stone sill', x0 - 0.03, x1 + 0.19, s - 0.064, s + 0.011, z0 - 0.09, z1 + 0.09, 'quartz_white', c)
        ctx.add_bevel(sill, 0.008, 2)
        ya, yb = s + rw - 0.005, h - rw + 0.005          # the sash's outer edge, tucked 0.005 into the liners
        za, zb = z0 + jw + 0.003, z1 - jw - 0.003
        box(ctx, f'{nm} sash stile N', sx0, sx1, ya + 0.02, yb - 0.02, za, za + st, 'black_aluminum', c)
        box(ctx, f'{nm} sash stile S', sx0, sx1, ya + 0.02, yb - 0.02, zb - st, zb, 'black_aluminum', c)
        box(ctx, f'{nm} sash rail bottom', sx0, sx1, ya, ya + rl, za + 0.009, zb - 0.009, 'black_aluminum', c)
        box(ctx, f'{nm} sash rail top', sx0, sx1, yb - rl, yb, za + 0.009, zb - 0.009, 'black_aluminum', c)
        g = box(ctx, f'{tag} glass', gx0, gx1, ya + rl - 0.005, yb - rl + 0.005, za + st - 0.002, zb - st + 0.002, 'glass_clear', c)
        g.visible_shadow = True
        # a casement's hardware, in the frames' white: the folding operator on the sill liner, the lock on the free stile
        zm = (z0 + z1) / 2
        for part, b in (('operator base', (sx1, sx1 + 0.045, s + rw, s + rw + 0.05, zm - 0.13, zm + 0.13)),
                        ('operator crank', (sx1 + 0.045, sx1 + 0.062, s + rw + 0.014, s + rw + 0.036, zm - 0.03, zm + 0.19)),
                        ('operator knob', (sx1 + 0.062, sx1 + 0.092, s + rw + 0.008, s + rw + 0.042, zm + 0.15, zm + 0.19))):
            hw = box(ctx, f'{nm} casement {part}', *b, None, c)
            hw.data.materials.append(white)
            ctx.add_bevel(hw, 0.006, 2)
        zl = (zb - st / 2) if RS.SUITE_WIN_HINGE[tag] == 'north' else (za + st / 2)
        ym = (s + h) / 2 - 0.45
        for part, b in (('lock plate', (sx1, sx1 + 0.012, ym - 0.11, ym + 0.11, zl - 0.021, zl + 0.021)),
                        ('lock lever', (sx1 + 0.012, sx1 + 0.04, ym - 0.02, ym + 0.13, zl - 0.013, zl + 0.013))):
            hw = box(ctx, f'{nm} casement {part}', *b, None, c)
            hw.data.materials.append(white)
            ctx.add_bevel(hw, 0.005, 2)
        bpy.context.view_layer.update()
        out[tag] = {'opening z': (z0, z1), 'glass': [round(float(v), 3) for v in bbox(g)], 'hinge stile': RS.SUITE_WIN_HINGE[tag]}
    return out


def suite_fit_out(ctx):
    """The primary suite's furniture on the architect's plan: the bedroom as the sheet draws it (king bed on the west
    wall between the two windows, two nightstands, rug), the vestibule's mirror and light, the walk-in closet's
    hanging on its west and south walls. bl/zones/primary_suite.py is written in plan feet and builds here, after
    the warp and after suite_rooms; a build without that zone (`--zones none`, another zone's preview) skips it.
    Nineteenth round (V19-SUITE-08, -10, -11, -12): the bed's frame to the drawn outline with the mattress and the
    bedding fitted to it; the closet's east wall bare (the hinged door's leaf stands open along it), the south rod
    11 in off the south wall; the vestibule's mirror on the closet wall; the slider's shade fitted to the new door."""
    if 'primary_suite' not in ctx.stats:
        return 'zone primary_suite not built: skipped'
    from .zones import primary_suite
    return primary_suite.fit_out(ctx)


# ---- repairs that run last (after every change above has cut or moved walls and slabs)
def _bvh(colls, skip=None):
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    verts, polys, owner = [], [], []
    for ob in bpy.data.objects:
        if ob.type != 'MESH' or ob.hide_render or not ({c.name for c in ob.users_collection} & colls):
            continue
        if skip is not None and skip(ob):
            continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        mw, base = ob.matrix_world, len(verts)
        verts += [mw @ v.co for v in me.vertices]
        for p in me.polygons:
            polys.append([base + i for i in p.vertices])
            owner.append(ob)
        ev.to_mesh_clear()
    return BVHTree.FromPolygons(verts, polys), owner


SKIRT = re.compile(r'skirting|baseboard', re.I)


def skirting_trim(ctx):
    """Every baseboard needs a wall right behind it. The warp carries a run with its wall, but where a wall got
    shorter (the kitchen / garage wall's end in the hall, the garage wall at the porch) or an opening was cut
    afterwards (the primary bedroom's sliding door) the run stuck out into the room on its own. Each run is
    sampled every 0.05 ft and cut back to the stretches with a shell wall within 0.25 ft behind it; a run with
    none is removed.
    A run is read as a board along x or along z. A board on a canted wall is neither (its plan box is wide both
    ways): it is left as it was built and listed as such (the house has none today; the bay's mouth takes a seat)."""
    bvh, _ = _bvh({COLL_SHELL, 'exterior_shell'},
                  skip=lambda ob: bool(SKIRT.search(ob.name)) or bool(re.search(r'glass|glazing', ob.name, re.I)))
    step, out = 0.05, {}
    for ob in [o for o in bpy.data.objects if o.type == 'MESH' and SKIRT.search(o.name)
               and any(c.name == COLL_SHELL for c in o.users_collection)]:
        x0, x1, _, _, z0, z1 = bbox(ob)
        along_x = (x1 - x0) >= (z1 - z0)
        a0, a1 = (x0, x1) if along_x else (z0, z1)
        if a1 - a0 < 0.1:
            continue
        if min(x1 - x0, z1 - z0) > 0.2:                  # canted: clipping its box along x or z would shear it
            out[re.sub(r'^\d+ ', '', ob.name)] = 'on a canted wall: left as built'
            continue
        backed = []
        t = a0 + step / 2
        while t < a1:
            x, z = (t, (z0 + z1) / 2) if along_x else ((x0 + x1) / 2, t)
            o = ft2bl(x, 0.2, z)
            ok = False
            for d in ((0, -1, 0), (0, 1, 0)) if along_x else ((1, 0, 0), (-1, 0, 0)):
                if bvh.ray_cast(o, Vector(d), 0.25 * FT)[0] is not None:
                    ok = True
                    break
            backed.append((t, ok))
            t += step
        runs = []
        for t, ok in backed:
            if not ok:
                continue
            if runs and t - runs[-1][1] < 0.2:
                runs[-1][1] = t
            else:
                runs.append([t, t])
        runs = [(max(a0, a - step / 2), min(a1, b + step / 2)) for a, b in runs if b - a + step >= 0.15]
        if len(runs) == 1 and runs[0][0] - a0 < 0.08 and a1 - runs[0][1] < 0.08:
            continue
        key = re.sub(r'^\d+ ', '', ob.name)
        if not runs:
            remove([ob])
            out[key] = 'removed (no wall behind it)'
            continue
        # The copies for the second and later runs are made BEFORE the board is clipped to its first run: a copy
        # of the clipped board, clipped again to a run beyond it, came out with no length (nineteenth round).
        parts = [ob] + [_copy(ob, f'{ob.name} {i}') for i in range(1, len(runs))]
        for piece, (a, b) in zip(parts, runs):
            w, mw = _world(piece)
            if along_x:
                w[:, 0] = np.clip(w[:, 0], a * FT, b * FT)
            else:
                w[:, 1] = -np.clip(-w[:, 1] / FT, a, b) * FT
            _set_world(piece, w, mw)
        out[key] = [(round(a, 2), round(b, 2)) for a, b in runs] + [f'was {a0:.2f}..{a1:.2f}']
    ends = skirting_ends()
    if ends:
        out['ends set back'] = ends
    return out


END_BACK = 0.01                                          # ft: how far the board that gives way ends short


def skirting_ends():
    """Two baseboards that lie one over the other on a wall face (the room's own two-piece board and the shell's
    skirting) and are cut on the same line end on one plane: their end faces are coplanar, and where the two
    overlap Cycles renders black (each face shadows the other at no distance). It showed as a black slot at the
    foot of the primary bedroom's sliding door, west jamb, from the stops P2 and P5 (found on the nineteenth
    round's final render; both jambs have the pair).
    Where such an end is open to the room, the taller board of the pair ends END_BACK short of the line, so the
    other board's end face covers it. An end is open when nothing of the shell or of an opening lies within
    0.004 ft in front of it and no third board stands there; an end that butts a wall, a casing or the board of
    the next wall (a room corner) is left as it is. Returns {board: 'x 2.439 > 2.429'} for the build log; a model
    that has no such pair returns {}."""
    boards = [o for o in bpy.data.objects if o.type == 'MESH' and SKIRT.search(o.name) and not o.hide_render
              and len(o.data.vertices) and any(c.name == COLL_SHELL for c in o.users_collection)]
    box = {o.name: bbox(o) for o in boards}
    cover, _ = _bvh({COLL_SHELL, COLL_OPEN, 'exterior_shell'},
                    skip=lambda ob: bool(SKIRT.search(ob.name)) or bool(re.search(r'glass|glazing', ob.name, re.I)))

    def run_axis(b):                                     # 0: the board runs along x, 2: along z
        return 0 if (b[1] - b[0]) >= (b[5] - b[4]) else 2

    def is_open(r, side, plane, lo, hi, pair):
        """Is the end face on `plane` (across axis r, looking out on `side`) open in front of the rectangle lo..hi?
        Not where a wall or an opening's piece lies within 0.004 ft of it, nor where a board other than the
        `pair` stands right in front of it."""
        sign = 1.0 if side else -1.0
        c = 2 - r                                        # the other plan axis
        for fy in (0.25, 0.5, 0.75):
            p = [0.0, lo[1] + fy * (hi[1] - lo[1]), 0.0]
            p[r] = plane - sign * 0.002
            p[c] = (lo[c] + hi[c]) / 2
            d = (sign, 0, 0) if r == 0 else (0, -sign, 0)
            if cover.ray_cast(ft2bl(*p), Vector(d), 0.006 * FT)[0] is not None:
                continue
            p[r] = plane + sign * 0.002
            if any(all(bx[2 * k] - 0.0005 <= p[k] <= bx[2 * k + 1] + 0.0005 for k in range(3))
                   for nm, bx in box.items() if nm not in pair):
                continue
            return True
        return False

    back, names = {}, sorted(box)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            A, B = box[a], box[b]
            r = run_axis(A)
            if r != run_axis(B) or min(A[2 * r + 1] - A[2 * r], B[2 * r + 1] - B[2 * r]) < 0.1:
                continue
            lo = [max(A[2 * k], B[2 * k]) for k in range(3)]
            hi = [min(A[2 * k + 1], B[2 * k + 1]) for k in range(3)]
            if any(hi[k] - lo[k] < 0.004 for k in range(3) if k != r):
                continue                                 # the two cross-sections do not overlap as an area
            for side in (0, 1):
                pa, pb = A[2 * r + side], B[2 * r + side]
                if abs(pa - pb) > 0.0008 or not is_open(r, side, pa, lo, hi, (a, b)):
                    continue
                ha, hb = A[3] - A[2], B[3] - B[2]
                gives = a if ha > hb + 1e-6 else b if hb > ha + 1e-6 else max(a, b)
                back[(gives, r, side)] = box[gives][2 * r + side]
    out = {}
    for (name, r, side), plane in sorted(back.items()):
        ob = bpy.data.objects[name]
        to = plane - END_BACK if side else plane + END_BACK
        w, mw = _world(ob)
        if r == 0:
            w[:, 0] = np.minimum(w[:, 0], to * FT) if side else np.maximum(w[:, 0], to * FT)
        else:                                            # SCENE z is Blender -y
            w[:, 1] = np.maximum(w[:, 1], -to * FT) if side else np.minimum(w[:, 1], -to * FT)
        _set_world(ob, w, mw)
        key = re.sub(r'^\d+ ', '', name)
        out[key] = (out[key] + '; ' if key in out else '') + f"{'xz'[r // 2]} {plane:.3f} > {to:.3f}"
    return out


def floor_gaps(ctx):
    """Slab warp seams too thin for floor_seam's targeted fix: where the floor slabs part, the foundation shows as
    grey lines across the oak (the hall's north end, the hall / living line), and under door openings, where
    the slabs stop at the wall faces. A 0.1 x 0.03 ft grid of downward rays (under a roof: a ceiling or door
    head above) finds them; each find is then followed along its line in 0.1 ft steps, probing across it every
    0.005 ft, until the seam runs out (they taper to a hairline), and collinear finds are merged (each with every
    other find on its line, so one seam found twice is one seam). Each seam gets a patch of the neighbouring
    floor's material 1/32 in below the finished floor, named `Floor seam patch <k>`. No two patches overlap: a
    patch that would lie in one laid before it (a crossing seam's, one an earlier step built by hand) is built
    only as far as it is new, in pieces `Floor seam patch <k>`, `.. <k> part 2`, .. that butt."""
    import collections
    bvh, owner = _bvh({COLL_SHELL, COLL_OPEN, 'exterior_shell'})
    down = Vector((0, 0, -1))

    def probe(x, z):
        """(is exposed foundation, floor object or None, floor y)"""
        loc, _, i, _ = bvh.ray_cast(ft2bl(x, 1.0, z), down, 3 * FT)
        if loc is None:
            return False, None, None
        ob, y = owner[i], loc.z / FT
        if re.search(r'foundation', ob.name, re.I):
            up = bvh.ray_cast(ft2bl(x, 1.0, z), Vector((0, 0, 1)), 12 * FT)[0]
            return (-0.5 < y and up is not None and up.z / FT > 6.0), None, None
        return False, (ob if -0.005 < y < 0.2 else None), y

    hits = []
    x = 0.3
    while x < 39.6:
        z = 0.3
        while z < 54.0:
            if probe(x, z)[0]:
                hits.append((x, z))
            z += 0.03
        x += 0.1
    clusters = []
    for x, z in hits:
        for c in clusters:
            if any(abs(x - p[0]) < 0.25 and abs(z - p[1]) < 0.2 for p in c[-80:]):
                c.append((x, z))
                break
        else:
            clusters.append([(x, z)])
    seams = []
    for c in clusters:
        xs, zs = [p[0] for p in c], [p[1] for p in c]
        along_x = max(xs) - min(xs) >= max(zs) - min(zs)
        a0, a1 = (min(xs), max(xs)) if along_x else (min(zs), max(zs))
        b0, b1 = (min(zs), max(zs)) if along_x else (min(xs), max(xs))
        for sgn in (-1, 1):                                  # follow the seam past both ends
            t, miss = (a0 if sgn < 0 else a1), 0
            while miss < 3 and 0.0 < t < 55.0:
                t += 0.1 * sgn
                across = [b0 - 0.15 + k * 0.005 for k in range(int((b1 - b0 + 0.3) / 0.005) + 1)]
                found = [v for v in across if probe(*((t, v) if along_x else (v, t)))[0]]
                if found:
                    miss = 0
                    a0, a1 = min(a0, t), max(a1, t)
                    b0, b1 = min(b0, min(found)), max(b1, max(found))
                else:
                    miss += 1
        seams.append([along_x, a0, a1, b0, b1])
    def same_line(m, s):
        """Two finds of one seam: the same direction, centre lines within 0.15 ft, and along the line they overlap
        or lie within 0.3 ft of each other."""
        return (m[0] == s[0] and s[1] <= m[2] + 0.3 and m[1] <= s[2] + 0.3
                and abs((s[3] + s[4]) - (m[3] + m[4])) / 2 < 0.15)

    def minus(r, cut):
        """The plan rectangle r = (x0, x1, z0, z1) without the rectangle `cut`: up to four rectangles that butt."""
        x0, x1, z0, z1 = r
        cx0, cx1, cz0, cz1 = cut
        if cx0 >= x1 or cx1 <= x0 or cz0 >= z1 or cz1 <= z0:
            return [r]
        left = []
        if cx0 > x0:
            left.append((x0, cx0, z0, z1))
        if cx1 < x1:
            left.append((cx1, x1, z0, z1))
        if cz0 > z0:
            left.append((max(x0, cx0), min(x1, cx1), z0, cz0))
        if cz1 < z1:
            left.append((max(x0, cx0), min(x1, cx1), cz1, z1))
        return left

    # A seam is merged with EVERY other find on its line, again and again until no two are left on one line. (Until
    # the nineteenth round a find was compared only with the one before it in the sort by start: two long seams
    # that start at the same x, each found twice, sorted as A, B, A, B, and each got two patches on top of each
    # other.) Without such finds the list comes out as before, in the same order.
    merged = [list(sm) for sm in sorted(seams, key=lambda v: (v[0], v[1]))]
    again = True
    while again:
        again = False
        for i in range(len(merged)):
            j = next((j for j in range(i + 1, len(merged)) if same_line(merged[i], merged[j])), None)
            if j is not None:
                m, s = merged[i], merged.pop(j)
                m[1], m[2], m[3], m[4] = min(m[1], s[1]), max(m[2], s[2]), min(m[3], s[3]), max(m[4], s[4])
                again = True
                break
    # No two patches overlap: where a seam's patch would lie in one that is laid already (a seam that crosses it,
    # a parallel one within the patches' margins, a patch an earlier step built by hand), only what is left of
    # it is built, in pieces that butt; a piece that holds nothing of the seam itself (margin only) is not built.
    laid = [(b[0], b[1], b[4], b[5]) for b in (bbox(o) for o in find(r'^Floor seam patch ', COLL_SHELL) if o.type == 'MESH')]
    out = []
    for k, (along_x, a0, a1, b0, b1) in enumerate(merged):
        x0, x1, z0, z1 = (a0, a1, b0, b1) if along_x else (b0, b1, a0, a1)
        nb = collections.Counter()
        for fx, fz in ((x0 - 0.1, (z0 + z1) / 2), (x1 + 0.1, (z0 + z1) / 2), ((x0 + x1) / 2, z0 - 0.1),
                       ((x0 + x1) / 2, z1 + 0.1), (x0 + 0.3, z0 - 0.08), (x1 - 0.3, z1 + 0.08)):
            _, ob, y = probe(fx, fz)
            if ob is not None:
                nb[(ob.name, round(y, 3))] += 1
        if not nb:
            continue
        (name, y), _ = nb.most_common(1)[0]
        src = bpy.data.objects[name]
        parts = [(x0 - 0.06, x1 + 0.06, z0 - 0.04, z1 + 0.04)]
        for r in laid:
            parts = [q for p in parts for q in minus(p, r)]
        parts = [p for p in parts if p[1] - p[0] > 0.002 and p[3] - p[2] > 0.002
                 and p[0] < x1 + 1e-6 and p[1] > x0 - 1e-6 and p[2] < z1 + 1e-6 and p[3] > z0 - 1e-6]
        for n, (px0, px1, pz0, pz1) in enumerate(parts):
            patch = ctx.box(f'Floor seam patch {k}' + (f' part {n + 1}' if n else ''), px0, px1, y - 0.1, y - 0.0026,
                            pz0, pz1, None, COLL_SHELL)
            if src.data.materials:
                patch.data.materials.append(src.data.materials[0])
            laid.append((px0, px1, pz0, pz1))
        out.append((re.sub(r'^\d+ ', '', name)[:24], round(x0, 2), round(x1, 2), round(z0, 3), round(z1, 3))
                   + (() if len(parts) == 1 else (f'{len(parts)} pieces: the rest lies in a patch laid before',)))
    return out


# ------------------------------------------------------------- seventh round: white windows with grid lines
def _ww_rect(ob, u):
    """(u0, u1, y0, y1, n0, n1) of an object, SCENE feet, in the vertical plane whose horizontal direction on the
    plan is u = (ux, uz): u along the wall, y up, n square to the wall."""
    w, _ = _world(ob)
    x, y, z = w[:, 0] / FT, w[:, 2] / FT, -w[:, 1] / FT
    a, n = x * u[0] + z * u[1], z * u[0] - x * u[1]
    return (float(a.min()), float(a.max()), float(y.min()), float(y.max()), float(n.min()), float(n.max()))


def _ww_axis(ob):
    """Plan direction (ux, uz) of the long horizontal side of a pane (or of a shade's cassette)."""
    w, _ = _world(ob)
    x, z = w[:, 0] / FT, -w[:, 1] / FT
    dx, dz = np.ptp(x), np.ptp(z)
    if min(dx, dz) < 0.1:                                # in a wall along x or along z
        return (1.0, 0.0) if dx >= dz else (0.0, 1.0)
    val, vec = np.linalg.eigh(np.cov(np.vstack([x - x.mean(), z - z.mean()])))   # canted (the bay's sides)
    v = vec[:, int(np.argmax(val))]
    if v[0] < 0:
        v = -v
    return float(v[0]), float(v[1])


def _ww_daylight(p, members, near=0.08, eps=0.012):
    """The daylight openings of a pane: its rectangle p = (u0, u1, y0, y1), run to the frame members that stop just
    short of its edges (the shell's panes leave a slit beside the jambs) and divided by the members that cross it
    (mullions, transom bars). Members are rectangles in the pane's plane. Returns [(u0, u1, y0, y1), ...]."""
    u0, u1, y0, y1 = p
    w, h = u1 - u0, y1 - y0
    tall = [m for m in members if min(y1, m[3]) - max(y0, m[2]) > 0.6 * h]
    wide = [m for m in members if min(u1, m[1]) - max(u0, m[0]) > 0.6 * w]
    a = [m[1] for m in tall if m[0] < u0 + eps and abs(m[1] - u0) <= near]
    b = [m[0] for m in tall if m[1] > u1 - eps and abs(m[0] - u1) <= near]
    c = [m[3] for m in wide if m[2] < y0 + eps and abs(m[3] - y0) <= near]
    d = [m[2] for m in wide if m[3] > y1 - eps and abs(m[2] - y1) <= near]
    u0, u1, y0, y1 = max(a, default=u0), min(b, default=u1), max(c, default=y0), min(d, default=y1)
    cross = [m for m in members if min(u1, m[1]) - max(u0, m[0]) > eps and min(y1, m[3]) - max(y0, m[2]) > eps]

    def cuts(lo, hi, k):
        v = sorted({lo, hi} | {min(max(m[k + i], lo), hi) for m in cross for i in (0, 1)})
        return [t for i, t in enumerate(v) if i == 0 or t - v[i - 1] > 1e-4]
    us, ys = cuts(u0, u1, 0), cuts(y0, y1, 2)
    free = {(i, j) for i in range(len(us) - 1) for j in range(len(ys) - 1)
            if not any(m[0] < (us[i] + us[i + 1]) / 2 < m[1] and m[2] < (ys[j] + ys[j + 1]) / 2 < m[3] for m in cross)}
    out = []
    while free:
        todo, part = [free.pop()], set()
        while todo:
            i, j = todo.pop()
            part.add((i, j))
            for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if q in free:
                    free.discard(q)
                    todo.append(q)
        i0, i1 = min(i for i, _ in part), max(i for i, _ in part)
        j0, j1 = min(j for _, j in part), max(j for _, j in part)
        if len(part) != (i1 - i0 + 1) * (j1 - j0 + 1):
            raise RuntimeError(f'a glass opening is not a rectangle: {p}')
        if us[i1 + 1] - us[i0] > 0.25 and ys[j1 + 1] - ys[j0] > 0.25:
            out.append((us[i0], us[i1 + 1], ys[j0], ys[j1 + 1]))
    return sorted(out)


def _ww_layout(bays, tiers, cells, lite, max_ratio, keep=None):
    """Columns per bay and rows per tier of one window. bays: [(u0, u1)], tiers: [(y0, y1, is_transom)], cells: the
    (bay, tier) pairs that are glass. A transom tier is one row; every other lite is brought as close to the house's
    lite (width, height) as whole numbers allow, in log space, with no lite wider than max_ratio times its height.
    Rows are shared by the bays of a tier and columns by the tiers of a bay, so the bars run on in line."""
    import itertools
    w0, h0 = lite
    if keep:
        return [keep[0]] * len(bays), [1 if t[2] else keep[1] for t in tiers]
    best = None
    opts = [[1] if t[2] else range(1, 13) for t in tiers]
    for rows in itertools.product(*opts):
        cols, total = [], 0.0
        for i, (a, b) in enumerate(bays):
            def cost(c):
                s = 0.0
                for j, t in enumerate(tiers):
                    if (i, j) not in cells or t[2]:
                        continue
                    w, h = (b - a) / c, (t[1] - t[0]) / rows[j]
                    s += abs(math.log(w / w0)) + abs(math.log(h / h0)) + (1000.0 if w / h > max_ratio else 0.0)
                return s if s else abs(math.log((b - a) / c / w0))
            c = min(range(1, 13), key=lambda c: (cost(c), c))
            cols.append(c)
            total += cost(c)
        key = (round(total, 9), sum(cols) + sum(rows))
        if best is None or key < best[0]:
            best = (key, cols, list(rows))
    return best[1], best[2]


def white_windows_v7(ctx):
    """NOT RUN since the nineteenth round: apply() runs white_windows below, which keeps the white frames and builds
    grid bars only where the architect's elevations draw them. This is the seventh round's rule as it was built
    until then (a grid in every pane, two mullions centred, the shades seated on the bars).

    Seventh round (2026-11-21), the owner: "Set all windows to white color, and it should have grid line for these
    windows". One late revision for every window and glazed door of the built model, whoever built it (the shell, the
    kitchen's W08, the revisions above), so a window that is added or moved later is covered without another edit.
    Numbers: revision_spec.WINDOW_*.

    * WHITE: every frame piece in the `openings` collection that carries the black aluminium (heads, sills, jambs,
      mullions, transom bars, the rails and stiles of the primary bedroom's slider and of the living room's garden
      door D14, the bay's sash jambs and rails, the entry's upper window) gets the library's satin white
      `window_white`; so do the pieces named in WINDOW_WHITE_ALSO (the primary bath's stool and mullion post, the
      slider's pull bar). The skylights keep their frames; shower glass, mirrors, cabinet glass, the garage door
      and the front door are not windows here.
    * GRID: each daylight opening (the glass between two frame members) is divided into lites as close to the
      house's lite WINDOW_LITE as whole numbers allow (_ww_layout). The sashes of one window share their rows and a
      transom keeps the columns of the sash under it and is one row, so the bars run on in line across mullions and
      transoms, and windows of one height get the same rows all round the house. Bars are WINDOW_BAR_W wide and
      stand WINDOW_BAR_PROUD off each face of the glass: one piece through the pane (no face of a bar lies in a
      face of the glass), the vertical bars continuous, the horizontal ones between them, all ending in the frame
      members. Where a sash is shallower than the bars are proud (the slider's panels) they stop just inside it.
      The kitchen's W08 keeps the 2 x 4 lites per sash of the owner's kitchen-window picture (WINDOW_GRID_KEEP);
      its bars are built here like all the others (bl/zones/kitchen_dining_window.py no longer builds black ones).
    * Two centre mullions that the conversion to the architect's plan left off centre (WINDOW_MULLION_CENTRE) go
      back to the middle of their windows first: with a grid the two sashes would show lites of two widths.
    * Shades stay in front of the grid: a roller shade that stands in or beyond its window's bars (the bay's three
      stood outside the glass) is turned square to its pane and set 0.01 ft on the room side of the bars.
    * v18 bath (eighteenth round): a pane made of two pieces of glass in one sash (revision_spec.WINDOW_PANE_PARTS:
      the primary bath's W13, clear above its middle grid bar and frosted below it) is laid out as the ONE pane it
      is, the rectangle of its pieces together. Read apart, the two pieces would each be one row of lites and the
      window would lose the bar between them. The pieces must lie in one plane, have one width and meet.

    The glass is not touched: every pane stays the light portal lighting.add_window_portals makes of it (the bars
    are not glass and are skipped there)."""
    from mathutils import Matrix
    from . import revision_spec as RS
    from .common import DATA_DIR
    import json
    import os
    white = ctx.mat(RS.WINDOW_WHITE)
    was = bpy.data.materials.get('M_' + RS.WINDOW_FRAME_WAS)
    skip = re.compile(RS.WINDOW_SKIP, re.I)
    gone = remove([ob for ob in bpy.data.objects if re.search(RS.WINDOW_OLD_BARS, ob.name)])
    opens = [ob for ob in ctx.coll(COLL_OPEN).all_objects if ob.type == 'MESH' and len(ob.data.vertices)
             and not skip.search(ob.name)]
    frames = [ob for ob in opens if any(m is not None and m in (was, white) for m in ob.data.materials)]
    glass = [ob for ob in opens if ob.data.materials and ob.data.materials[0] is not None
             and ob.data.materials[0].name in RS.WINDOW_GLASS]
    panes = [(ob, u) for ob, u in ((ob, _ww_axis(ob)) for ob in glass)
             if (lambda r: r[3] - r[2] > 0.5 and r[5] - r[4] < 0.3)(_ww_rect(ob, u))]   # upright and flat

    def in_plane(pr, u):
        """Frame members in the plane of a pane (rectangle pr, direction u), as rectangles with their object."""
        out = []
        for ob in frames:
            m = _ww_rect(ob, u)
            if m[5] > pr[4] - 0.02 and m[4] < pr[5] + 0.02 and m[5] - m[4] < 0.7 \
                    and m[1] > pr[0] - 0.3 and m[0] < pr[1] + 0.3 and m[3] > pr[2] - 0.3 and m[2] < pr[3] + 0.3:
                out.append(m + (ob,))
        return out

    # mullions the warp left off centre: back to the middle of their window
    centred = {}
    for ob, u in panes:
        if not any(re.search(p, ob.name) for p in RS.WINDOW_MULLION_CENTRE):
            continue
        pr = _ww_rect(ob, u)
        mem = in_plane(pr, u)
        tall = [m for m in mem if min(pr[3], m[3]) - max(pr[2], m[2]) > 0.6 * (pr[3] - pr[2])]
        mid = [m for m in tall if m[0] > pr[0] + 0.2 and m[1] < pr[1] - 0.2]
        if len(mid) != 1:
            raise RuntimeError(f'{ob.name!r}: {len(mid)} mullions, expected 1')
        left = max([m[1] for m in tall if m[1] < mid[0][0]], default=pr[0])
        right = min([m[0] for m in tall if m[0] > mid[0][1]], default=pr[1])
        d = (left + right) / 2 - (mid[0][0] + mid[0][1]) / 2
        mid[0][6].location += Vector((u[0] * d * FT, -u[1] * d * FT, 0.0))
        centred[re.sub(r'^\d+ ', '', ob.name)] = round(d, 3)
    bpy.context.view_layer.update()

    # v18 bath: the pieces of one pane (WINDOW_PANE_PARTS) are read as that pane: the first piece leads and carries
    # the rectangle of all of them, the others follow it
    whole, lead_rect, follows = {}, {}, {}
    for ob, u in panes:
        for pat in RS.WINDOW_PANE_PARTS:
            m = re.match(pat, ob.name)
            if m:
                whole.setdefault(m.group(1), []).append((ob, u))
    for stem, pcs in whole.items():
        if len(pcs) < 2:                                 # one piece without the other would be read as a pane of its own
            raise RuntimeError(f'{stem!r}: {pcs[0][0].name!r} is one piece of a pane (WINDOW_PANE_PARTS), the other is missing')
        u = pcs[0][1]
        rs = sorted((_ww_rect(ob, u) for ob, _ in pcs), key=lambda r: r[2])
        if any(abs(r[k] - rs[0][k]) > 0.002 for r in rs for k in (0, 1, 4, 5)) \
                or any(abs(b[2] - a[3]) > 0.002 for a, b in zip(rs, rs[1:])):
            raise RuntimeError(f'{stem!r}: its pieces do not make one pane: {[[round(v, 3) for v in r] for r in rs]}')
        lead_rect[pcs[0][0].name] = (min(r[0] for r in rs), max(r[1] for r in rs), rs[0][2], rs[-1][3],
                                     min(r[4] for r in rs), max(r[5] for r in rs))
        for ob, _ in pcs[1:]:
            follows[ob.name] = pcs[0][0].name

    # daylight openings of every pane
    lights, depth = [], {}
    for ob, u in panes:
        if ob.name in follows:                           # v18 bath: laid out with the piece that leads its pane
            continue
        pr = lead_rect.get(ob.name) or _ww_rect(ob, u)
        mem = in_plane(pr, u)
        depth[ob.name] = [pr[4] - RS.WINDOW_BAR_PROUD, pr[5] + RS.WINDOW_BAR_PROUD]
        for o in _ww_daylight(pr[:4], [m[:4] for m in mem]):
            by = [m for m in mem if m[1] > o[0] - 0.02 and m[0] < o[1] + 0.02 and m[3] > o[2] - 0.02 and m[2] < o[3] + 0.02]
            n0, n1 = pr[4] - RS.WINDOW_BAR_PROUD, pr[5] + RS.WINDOW_BAR_PROUD
            lo, hi = max([m[4] for m in by], default=n0 - 1) + 0.004, min([m[5] for m in by], default=n1 + 1) - 0.004
            if lo > n0 and pr[4] - lo >= 0.015:          # the sash is shallower than the bar is proud: stop inside it
                n0 = lo
            if hi < n1 and hi - pr[5] >= 0.015:
                n1 = hi
            lights.append({'ob': ob, 'u': u, 'r': o, 'n': (n0, n1), 'nm': (pr[4] + pr[5]) / 2})
            depth[ob.name] = [n0, n1]
    for nm, lead in follows.items():                     # v18 bath: a following piece has its pane's bars
        depth[nm] = depth[lead]

    # openings of one window: side by side or one above the other in one plane
    group = list(range(len(lights)))

    def root(i):
        while group[i] != i:
            group[i] = group[group[i]]
            i = group[i]
        return i
    for i, a in enumerate(lights):
        for j in range(i + 1, len(lights)):
            b = lights[j]
            if abs(a['u'][0] * b['u'][0] + a['u'][1] * b['u'][1]) < 0.999 or abs(a['nm'] - b['nm']) > 0.35:
                continue
            (au0, au1, ay0, ay1), (bu0, bu1, by0, by1) = a['r'], b['r']
            ou, oy = min(au1, bu1) - max(au0, bu0), min(ay1, by1) - max(ay0, by0)
            if a['ob'] is b['ob'] or (-ou <= 0.45 and oy > 0.5 * min(ay1 - ay0, by1 - by0)) \
                    or (-oy <= 0.45 and ou > 0.5 * min(au1 - au0, bu1 - bu0)):
                group[root(i)] = root(j)
    windows = {}
    for i, a in enumerate(lights):
        windows.setdefault(root(i), []).append(a)

    # the schedule's number of each window (data/measurements.json, the architect's plan)
    with open(os.path.join(DATA_DIR, 'measurements.json')) as f:
        meas = json.load(f)

    def centre(ws):
        u = ws[0]['u']
        ua = sum((a['r'][0] + a['r'][1]) / 2 for a in ws) / len(ws)
        nm = sum(a['nm'] for a in ws) / len(ws)
        return ua * u[0] - nm * u[1], ua * u[1] + nm * u[0]

    def label(ws):
        u = ws[0]['u']
        cx, cz = centre(ws)
        for w in meas['windows']:
            if w.get('kind') == 'skylight' or w['axis'] not in ('x', 'z'):
                continue
            along, across = (cx, cz) if w['axis'] == 'x' else (cz, cx)
            if w['start'] - 0.3 <= along <= w['end'] + 0.3 and abs(across - w['c']) < 2.6 \
                    and abs(u[0] if w['axis'] == 'x' else u[1]) > 0.5:
                return w['id']
        for d in meas['doors']:
            if 'lazed' in d.get('type', '') and d['axis'] in ('x', 'z'):
                along, across = (cx, cz) if d['axis'] == 'x' else (cz, cx)
                if d['start'] - 3.0 <= along <= d['end'] + 3.0 and abs(across - d['c']) < 3.0:
                    return d['id']
        return re.sub(r'^\d+ ', '', ws[0]['ob'].name)[:24]

    # lay out and build the bars, one mesh per window
    bw, bars_total, grids = RS.WINDOW_BAR_W, 0, {}
    named = {}
    for ws in windows.values():
        named.setdefault(label(ws), []).append(ws)
    for name, parts in sorted(named.items()):
        parts.sort(key=centre)
        for k, ws in enumerate(parts):
            tag = name if len(parts) == 1 else f'{name}{"abcdefgh"[k]}'
            bays, tiers = [], []
            for a in ws:
                if not any(abs(a['r'][0] - b[0]) < 0.05 and abs(a['r'][1] - b[1]) < 0.05 for b in bays):
                    bays.append(a['r'][:2])
                if not any(abs(a['r'][2] - t[0]) < 0.05 and abs(a['r'][3] - t[1]) < 0.05 for t in tiers):
                    tiers.append(a['r'][2:])
            bays.sort()
            tiers.sort()
            tiers = [(t[0], t[1], any(s[1] <= t[0] + 0.3 and t[1] - t[0] < RS.WINDOW_TRANSOM_RATIO * (s[1] - s[0]) for s in tiers))
                     for t in tiers]

            def cell(a):
                return (next(i for i, b in enumerate(bays) if abs(a['r'][0] - b[0]) < 0.05 and abs(a['r'][1] - b[1]) < 0.05),
                        next(j for j, t in enumerate(tiers) if abs(a['r'][2] - t[0]) < 0.05 and abs(a['r'][3] - t[1]) < 0.05))
            cells = {cell(a) for a in ws}
            keep = next((v for p, v in RS.WINDOW_GRID_KEEP.items() if any(re.search(p, a['ob'].name) for a in ws)), None)
            cols, rows = _ww_layout(bays, tiers, cells, RS.WINDOW_LITE, RS.WINDOW_LITE_MAX_RATIO, keep)
            boxes = []
            for a in ws:
                i, j = cell(a)
                (u0, u1, y0, y1), (n0, n1), c, r = a['r'], a['n'], cols[i], rows[j]
                ucs = [u0 + (u1 - u0) * q / c for q in range(1, c)]
                for uc in ucs:
                    boxes.append((a['u'], uc - bw / 2, uc + bw / 2, y0 - 0.004, y1 + 0.004, n0, n1))
                ends = [u0 - 0.004] + [v for uc in ucs for v in (uc - bw / 2, uc + bw / 2)] + [u1 + 0.004]
                for q in range(1, r):
                    yc = y0 + (y1 - y0) * q / r
                    for s in range(0, len(ends), 2):
                        boxes.append((a['u'], ends[s], ends[s + 1], yc - bw / 2, yc + bw / 2, n0, n1))
            sizes = sorted({(round((bays[i][1] - bays[i][0]) / cols[i] * 12, 1), round((tiers[j][1] - tiers[j][0]) / rows[j] * 12, 1))
                            for i, j in cells})
            grids[tag] = ' + '.join(f'{cols[i]}x{rows[j]}' for j in range(len(tiers)) for i in range(len(bays)) if (i, j) in cells) \
                + ' lites ' + ', '.join(f'{w:g}x{h:g}' for w, h in sizes) + ' in'
            if not boxes:
                continue
            verts, faces = [], []
            for (ux, uz), a0, a1, b0, b1, c0, c1 in boxes:
                base = len(verts)
                for cn in (c0, c1):
                    for bv in (b0, b1):
                        for av in (a0, a1):
                            verts.append(ft2bl(av * ux - cn * uz, bv, av * uz + cn * ux))
                faces += [tuple(base + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6),
                                                                (0, 2, 6, 4), (1, 5, 7, 3))]
            org = sum(verts, Vector()) / len(verts)
            ob = ctx.mesh_object(f'{tag} window grid bars', [v - org for v in verts], faces, RS.WINDOW_WHITE, COLL_OPEN)
            ob.location = org
            bm = bmesh.new()
            bm.from_mesh(ob.data)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            bm.to_mesh(ob.data)
            bm.free()
            ctx.add_bevel(ob, RS.WINDOW_BAR_BEVEL, 2)
            bars_total += len(boxes)

    # shades hang square to their window, on the room side of its bars
    shades, seated = {}, {}
    for ob in bpy.data.objects:
        m = re.match(RS.WINDOW_SHADES, ob.name)
        if m and ob.type == 'MESH' and ob.parent is None and len(ob.data.vertices):
            shades.setdefault(m.group(1), []).append(ob)
    for tag, obs in sorted(shades.items()):
        lead = max(obs, key=lambda o: (o.name.endswith('cassette'), max(o.dimensions)))
        v, best = _ww_axis(lead), None
        for ob, u in panes:
            pr, r = _ww_rect(ob, u), _ww_rect(lead, u)
            over = min(pr[1], r[1]) - max(pr[0], r[0])
            gap = max(r[4] - pr[5], pr[4] - r[5], 0.0)
            if abs(u[0] * v[0] + u[1] * v[1]) > 0.99 and over > 0.5 and gap < 0.5 and r[3] > pr[2] and r[2] < pr[3] + 0.3 \
                    and (best is None or (round(over, 2), -gap) > best[0]):
                best = ((round(over, 2), -gap), ob, u, pr)
        if best is None:
            continue
        _, pane, u, pr = best
        if u[0] * v[0] + u[1] * v[1] < 0:
            v = (-v[0], -v[1])
        turn = math.atan2(v[0] * u[1] - v[1] * u[0], v[0] * u[0] + v[1] * u[1])      # on the plan, from the shade to the pane
        if abs(turn) > 1e-4:
            x0, x1, y0, y1, z0, z1 = bbox(lead)
            pv = ft2bl((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
            rot = Matrix.Translation(pv) @ Matrix.Rotation(-turn, 4, 'Z') @ Matrix.Translation(-pv)
            for ob in obs:
                ob.matrix_basis = rot @ ob.matrix_basis
            bpy.context.view_layer.update()
        rs = [_ww_rect(ob, u) for ob in obs]
        lo, hi = min(r[4] for r in rs), max(r[5] for r in rs)
        ua, nm = (pr[0] + pr[1]) / 2, (pr[4] + pr[5]) / 2
        room = (RS.WINDOW_HOUSE_CENTRE[0] - (ua * u[0] - nm * u[1])) * -u[1] + (RS.WINDOW_HOUSE_CENTRE[1] - (ua * u[1] + nm * u[0])) * u[0]
        b0, b1 = depth[pane.name]
        d = (b0 - 0.01 - hi if hi > b0 else 0.0) if room < 0 else (b1 + 0.01 - lo if lo < b1 else 0.0)
        if d:
            for ob in obs:
                ob.location += Vector((-u[1] * d * FT, -u[0] * d * FT, 0.0))
        if d or abs(turn) > 1e-4:
            seated[tag] = (round(math.degrees(turn), 2), round(d, 3))
    bpy.context.view_layer.update()

    # white frames, sashes, mullions and transom bars; white stools
    n = 0
    for ob in frames + [o for p in RS.WINDOW_WHITE_ALSO for o in find(p) if o.type == 'MESH']:
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        every = ob not in frames
        for s in range(len(ob.data.materials)):
            if every or ob.data.materials[s] is was:
                ob.data.materials[s] = white
        n += 1
    left = sorted({ob.name for ob in opens if was is not None and was in list(ob.data.materials)})
    if left:
        raise RuntimeError(f'frame pieces left black: {left[:5]}')
    bpy.context.view_layer.update()
    return {'panes': len(panes), 'windows': len(grids), 'white pieces': n, 'bars': bars_total, 'old bars removed': gone,
            'mullions centred': centred, 'shades re-seated (deg, ft)': seated, 'grids': grids}


# ------------------------------------------------- nineteenth round: white frames, grid bars only where drawn
# ft: a built pane is the schedule's pane when each of its four edges is this near to the schedule's glass. The bars
# stand on the schedule's centre lines, so a pane that is further off would get unequal lites; the kit's panes are
# 0.004 off (they are let into their members), the area items check a pane to 0.01.
WW_PANE_TOL = 0.02


def white_windows(ctx):
    """Nineteenth round (sizes/latestDesign.pdf; DESIGN_V19 Part 0, 0.4, and Part 6, section 4). The last step of
    all, for every window and glazed door of the built model, whoever built it. It reads the round's window
    schedule, revision_spec.V19_WINDOWS; it does not read data/measurements.json.

    * WHITE: every frame piece in the `openings` collection that carries the frames' black aluminium (or the white
      already) has the library's satin white `window_white` afterwards; so have the pieces named in
      WINDOW_WHITE_ALSO. The skylights keep their black frames (WINDOW_SKIP). A frame piece left black is an error.
    * GRID BARS only where the elevations draw them, which is two windows of the schedule (the rows with `bars`):
      the kitchen window W08's two sashes, 2 lites wide by 3 high in each (`W08 window grid bars`), and the centre
      pane of Bedroom 3's bay, 3 by 3 (`W09b window grid bars`). The bars stand on the schedule's centre lines,
      WINDOW_BAR_W wide, one piece through the pane and WINDOW_BAR_PROUD off each face of the glass (less where the
      sash round the pane is shallower), the vertical bars continuous, the horizontal ones between them, all
      running 0.004 ft into the sash. One mesh per window.
    * A pane is found by its PLACE, not by its name: a piece of window glass in `openings` whose rectangle in the
      wall's plane is the schedule's pane within WW_PANE_TOL. A window without such a pane gets no bars and is
      listed under 'no pane yet', with the nearest glass of that wall under 'nearest glass'.
      - While the area that owns the window (the row's `area`) has not written its units (its step
        rev19.<area>.units still returns 'todo'), that is the expected state (the shell's flat kitchen window, the
        concept's bay) and the step does not fail.
      - Once that area's units step has run without an error, a missing pane is an ERROR: the step raises after
        the frames are white, so the build shows FAILED and cannot lose the kitchen's or the bay's bars unseen.
        (When the area's units step itself raised, that step shows FAILED and this one does not repeat it. The
        areas' results are read from ctx.stats['revisions'], which apply() keeps; a call outside apply() never
        raises for a missing pane.)
    * Nothing else gets a grid. Every object named `... window grid bars` that an earlier step or an earlier
      round's code left is removed first, so these two are the only ones in the build.
    * What the seventh round's rule also did is not done any more: no mullion is moved (the two off-centre
      mullions belonged to windows the areas build new), no glass opening is measured (the arched lite of W08 is
      no rectangle, and need not be), and no roller shade is turned or moved to suit bars.

    The glass is not touched: every pane stays the light portal lighting.add_window_portals makes of it."""
    from . import revision_spec as RS
    white = ctx.mat(RS.WINDOW_WHITE)
    was = bpy.data.materials.get('M_' + RS.WINDOW_FRAME_WAS)
    skip = re.compile(RS.WINDOW_SKIP, re.I)
    gone = remove([ob for ob in bpy.data.objects
                   if re.search(RS.WINDOW_OLD_BARS, ob.name) or re.search(r'window grid bars(\.\d+)?$', ob.name)])
    opens = [ob for ob in ctx.coll(COLL_OPEN).all_objects if ob.type == 'MESH' and len(ob.data.vertices)
             and not skip.search(ob.name)]
    frames = [ob for ob in opens if any(m is not None and m in (was, white) for m in ob.data.materials)]
    glass = [ob for ob in opens if ob.data.materials and ob.data.materials[0] is not None
             and ob.data.materials[0].name in RS.WINDOW_GLASS]

    def pane_at(u, nc, t, want):
        """The glass in the wall whose centre line (across u) is nc and whose thickness is t that lies nearest to
        the rectangle `want` = (a0, a1, y0, y1) along u: (its worst edge's distance, the object, its rectangle).
        None when that wall carries no glass at all."""
        best = None
        for ob in glass:
            r = _ww_rect(ob, u)
            if r[5] - r[4] >= 0.3 or abs((r[4] + r[5]) / 2 - nc) > t / 2 + 0.1:
                continue
            off = max(abs(r[k] - want[k]) for k in range(4))
            if best is None or off < best[0]:
                best = (off, ob, r)
        return best

    bw, proud = RS.WINDOW_BAR_W, RS.WINDOW_BAR_PROUD
    bars_total, grids, missing, nearest, late = 0, {}, {}, {}, []
    ran = getattr(ctx, 'stats', {}).get('revisions') or {}
    for wid, w in sorted(RS.V19_WINDOWS.items()):
        spec = w.get('bars')
        if not spec:
            continue
        u = (1.0, 0.0) if w['axis'] == 'x' else (0.0, 1.0)       # along the wall; across it: z, or -x
        nc = w['c'] if w['axis'] == 'x' else -w['c']
        t = w['wall'][1] - w['wall'][0]
        tag = spec['name'][:-len(' window grid bars')]
        want = [g for g in w['glass'] if g[0] in spec['panes']]
        got = [(g, pane_at(u, nc, t, g[1:])) for g in want]
        bad = [(g, p) for g, p in got if p is None or p[0] > WW_PANE_TOL]
        if bad:
            missing[tag] = [g[0] for g, _ in bad]
            nearest[tag] = {g[0]: (None if p is None else [round(v, 3) for v in p[2][:4]]) for g, p in bad}
            step = f'rev19.{w.get("area")}.units'
            res = ran.get(step)                          # None: not run (a call outside apply()); 'FAILED: ..': it
            #                                              raised, and shows as FAILED itself; {'todo': ..}: not written
            if res is not None and not (isinstance(res, dict) and res.get('todo')) \
                    and not (isinstance(res, str) and res.startswith('FAILED')):
                late.append(f'{wid}: no pane within {WW_PANE_TOL} ft of the schedule\'s glass for '
                            + ', '.join(f'{g[0]} {tuple(g[1:])} (nearest glass: {nearest[tag][g[0]]})' for g, _ in bad)
                            + f', although {step} ran without an error')
            continue
        boxes, sizes = [], set()
        for g, (_off, ob, r) in got:
            a0, a1, y0, y1 = r[:4]
            n0, n1 = r[4] - proud, r[5] + proud
            by = [m for m in (_ww_rect(f, u) for f in frames)
                  if m[5] > r[4] - 0.02 and m[4] < r[5] + 0.02 and m[5] - m[4] < 0.7
                  and m[1] > a0 - 0.02 and m[0] < a1 + 0.02 and m[3] > y0 - 0.02 and m[2] < y1 + 0.02]
            lo, hi = max([m[4] for m in by], default=n0 - 1) + 0.004, min([m[5] for m in by], default=n1 + 1) - 0.004
            if lo > n0 and r[4] - lo >= 0.015:           # the sash is shallower than the bar is proud: stop inside it
                n0 = lo
            if hi < n1 and hi - r[5] >= 0.015:
                n1 = hi
            vs = [v for v in spec['verticals'] if a0 < v < a1]
            hs = [h for h in spec['horizontals'] if y0 < h < y1]
            if len(vs) != spec['cols'] - 1 or len(hs) != spec['rows'] - 1:
                raise RuntimeError(f'{wid} {g[0]}: the schedule\'s bars do not divide the pane {[round(v, 3) for v in r[:4]]} '
                                   f'into {spec["cols"]} x {spec["rows"]}')
            for v in vs:
                boxes.append((v - bw / 2, v + bw / 2, y0 - 0.004, y1 + 0.004, n0, n1))
            ends = [a0 - 0.004] + [e for v in vs for e in (v - bw / 2, v + bw / 2)] + [a1 + 0.004]
            for h in hs:
                for s in range(0, len(ends), 2):
                    boxes.append((ends[s], ends[s + 1], h - bw / 2, h + bw / 2, n0, n1))
            cuts_a, cuts_y = [a0] + vs + [a1], [y0] + hs + [y1]
            sizes |= {(round((q - p) * 12, 1), round((s - r0) * 12, 1))
                      for p, q in zip(cuts_a, cuts_a[1:]) for r0, s in zip(cuts_y, cuts_y[1:])}
        verts, faces = [], []
        for b0, b1, c0, c1, d0, d1 in boxes:
            base = len(verts)
            for dn in (d0, d1):
                for cv in (c0, c1):
                    for bv in (b0, b1):
                        verts.append(ft2bl(bv * u[0] - dn * u[1], cv, bv * u[1] + dn * u[0]))
            faces += [tuple(base + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6),
                                                            (0, 2, 6, 4), (1, 5, 7, 3))]
        org = sum(verts, Vector()) / len(verts)
        ob = ctx.mesh_object(spec['name'], [v - org for v in verts], faces, RS.WINDOW_WHITE, COLL_OPEN)
        ob.location = org
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(ob.data)
        bm.free()
        ctx.add_bevel(ob, RS.WINDOW_BAR_BEVEL, 2)
        bars_total += len(boxes)
        grids[tag] = ' + '.join(f'{spec["cols"]}x{spec["rows"]}' for _ in got) \
            + ' lites ' + ', '.join(f'{a:g}x{b:g}' for a, b in sorted(sizes)) + ' in'

    # white frames, sashes, mullions and transom bars; white stools
    n = 0
    for ob in frames + [o for p in RS.WINDOW_WHITE_ALSO for o in find(p) if o.type == 'MESH']:
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        every = ob not in frames
        for s in range(len(ob.data.materials)):
            if every or ob.data.materials[s] is was:
                ob.data.materials[s] = white
        n += 1
    left = sorted({ob.name for ob in opens if was is not None and was in list(ob.data.materials)})
    if left:
        raise RuntimeError(f'frame pieces left black: {left[:5]}')
    bpy.context.view_layer.update()
    if late:
        raise RuntimeError('grid bars not built: ' + '; '.join(late)
                           + f' ({n} frame pieces are white, {bars_total} bar pieces built)')
    return {'white pieces': n, 'bars': bars_total, 'old bars removed': gone, 'grids': grids, 'no pane yet': missing,
            'nearest glass': nearest}


# ------------------------------------------------------------------------------- nineteenth round: the order
# Steps of earlier rounds that the nineteenth round's plan ends. apply() does not run them; their functions stay
# in this file. name -> (the area whose code replaces it, what replaces it).
SWITCHED_OFF = {
    'bay_to_floor': ('south', 'rev19.south walls / units: the bay as drawn, solid walls, sills at 2 ft '
                              '(V19-SOUTH-19, -20, -21)'),
    'bedroom2_tall_window': ('north', 'rev19.north walls / units: W02, 6060 CASE, sill 1 ft, head 7 ft (V19-NORTH-01)'),
    'bedroom3_bath_window': ('south', 'rev19.south walls / units: W11, 3050 CASE, sill 2 ft, head 7 ft (V19-SOUTH-13)'),
    'bedroom3_bath_door': ('south', 'rev19.south walls / units: D05, a hinged door x 5.808 .. 8.142 (V19-SOUTH-01, -14)'),
    'kitchen_skylight': ('outside', 'outside_v19: the dining skylight W21 (V19-GREAT-12, V19-OUTSIDE-10); the '
                                    'ceiling slab it built: kitchen_ceiling (frame)'),
    'foyer_skylights': ('outside', 'outside_v19: the two foyer skylights W22, W23 (V19-SOUTH-27, V19-OUTSIDE-11)'),
    'primary_bath_skylight': ('outside', 'outside_v19: the bath skylight W20 (V19-SUITE-16, V19-OUTSIDE-09)'),
    'entry_vault_closure': ('south', 'rev19.south ceilings: the foyer\'s flat ceiling at 10 ft; the entry vault it '
                                     'closed goes (V19-SOUTH-26)'),
    'laundry_closet': ('south', 'rev19.south walls / units / baseboards and the step laundry_fit_out: the closet '
                                '3\'-0" x 3\'-0", one leaf (V19-SOUTH-08, -09)'),
    'white_windows_v7': ('frame', 'white_windows: white frames, grid bars only in W08\'s sashes and the bay\'s '
                                  'centre pane'),
}


def _rev19(area, part):
    """The step bl/rev19/<area>.py: <part>(ctx). The module is imported when the step runs, inside apply()'s try,
    so an area file that does not import (unfinished code, a missing helper of the kit) fails its own steps only."""
    def step(ctx):
        import importlib
        mod = importlib.import_module(f'{__package__}.rev19.{area}')
        return getattr(mod, part)(ctx)
    return step


def steps():
    """apply()'s steps in their one fixed order: (name on the `revisions:` line, function, owner)."""
    def group(part):
        return [(f'rev19.{a}.{part}', _rev19(a, part), a) for a in ('north', 'great', 'south', 'foyer')]
    return (
        # repairs to the conversion and the first round's flat ceiling, which still hold (the frame's)
        [(f.__name__, f, 'frame') for f in (ceiling_seam, ceiling_overlap, floor_seam, floor_overlap, foyer_corner,
                                            kitchen_ceiling, bedroom4_flat)]
        # the primary suite's walls, doors, windows and linen recess, under the names they have had. They run
        # BEFORE the areas' walls: they are written for the shell as the warp leaves it (suite_rooms and
        # _bath_linen_niche raise when the shared bath's north wall 1845 is not the shell's), and the areas then
        # find 1845 from x 10.075 and the header 1902 from x 11.668, as their items write them
        + [(f.__name__, f, 'suite') for f in (suite_rooms, primary_bedroom_windows, bath_window, primary_slider,
                                              _bath_linen_niche)]
        + group('walls')                                 # walls and holes, north first (the header 1902)
        + group('ceilings')
        + group('units')                                 # doors and window units in the holes
        + [('outside_v19', outside_v19, 'outside')]      # the roof, then the four skylights (they find it by rays)
        # fit-out, by the zones' files
        + [('suite_fit_out', suite_fit_out, 'suite'), ('primary_bath_fit_out', primary_bath_fit_out, 'suite'),
           ('bedroom3_bath_fit_out', bedroom3_bath_fit_out, 'south'), ('laundry_fit_out', laundry_fit_out, 'south')]
        + group('baseboards')
        # general repairs after every change has cut or moved walls and slabs; white_windows last of all
        + [(f.__name__, f, 'frame') for f in (floor_gaps, skirting_trim, white_windows)])


def apply(ctx):
    """Run the steps in order. Each step stands in its own try / except: a step that raises is reported as FAILED
    on the build log's `revisions:` line and the build goes on with the next one. That holds for SystemExit too
    (a module that calls sys.exit() when it is imported fails its own steps, not the build); only Ctrl-C stops."""
    bpy.context.view_layer.update()
    res = {}
    ctx.stats['revisions'] = res                         # a later step may read what an earlier one returned
    for name, f, _owner in steps():
        if name in SWITCHED_OFF:                         # a guard: a switched-off step is never run by mistake
            res[name] = 'switched off (SWITCHED_OFF): not run'
            continue
        try:
            res[name] = f(ctx)
        except KeyboardInterrupt:
            raise
        except BaseException as e:                       # report, keep building
            import traceback
            traceback.print_exc()
            res[name] = f'FAILED: {e!r}'
        bpy.context.view_layer.update()
    return res
