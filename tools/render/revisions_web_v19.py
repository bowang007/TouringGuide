"""Nineteenth round (2026-12-10) in the web tour's data: the whole house on the architect's set of 08 DEC 2026.

The owner: "git pull the latest branch of main, there is a sizes/latestDesign.pdf, can you update the model and the
design based on that design layout exactly?"; asked what wins where the PDF differs from earlier requests: "The PDF
everywhere". This module is called by apply_revisions_web.py (apply()) on the freshly relaid data and writes

  * the dimension schedule (measurements.json): thirteen rooms, eighteen doors, fifteen windows and four skylights,
    the spaces that are not rooms with their floor levels (`spaces`), the house's outside sizes and heights
    (`overall`) and the retired tags (`retired`). Every number is read from bl/revision_spec.py (V19_ROOMS,
    V19_DOORS, V19_WINDOWS, V19_SKYLIGHTS, V19_FLOORS, V19_LEVELS, ...), bl/roof.py and bl/garage_spec.py, which
    are plain Python;
  * the scene's boxes (scene.json objects of the groups the plan drawing and the site data read: walls, door
    leaves, the vehicle door, foundations; and the few floor and ceiling slabs that carry their own index). They
    follow the BUILT model, piece by piece, through tools/render/data/shell.json (tools/render/dump_shell.py):
    an existing object takes the box of the piece that carries its index, IN PLACE; an object whose piece the
    build no longer has is marked removed (group 'removed', the old group in `group_was`, the reason in
    `removed`), never deleted; pieces the build made new are APPENDED. Indices never shift. Before anything is
    written the pieces are checked against the schedules: every scheduled door and window must be a hole in the
    walls, with wall beside it, above it and below it, and every wall of V19_WALLS must stand (check_shell);
  * the room regions (scene_classification.json meta.rooms), the audit rows, the records of the round in
    `design_revision` / `layout_revision` and the change list `owner_changes_19`; the entries of earlier rounds
    that this round overrides get a closing sentence (AFTER).

Twentieth round (2026-12-11): the house brought to the architect's set of 09 DEC 2026 (sizes/lastEdition.pdf). The
owner: "I think the main diff between it and the current one is the window of bedroom 3, and there is a shower in
the shared bath instead of bathtub, update these changes"; asked about the third difference the comparison of the
two sets found, the roof over the front door: "Yes, match the PDF". Four things change against the nineteenth
round's house: Bedroom 3's bay (the whole street end of the room, 1'-6" deep, 3050 CASE / 5050 FIXED / 3050 CASE)
with the wing's roof 1'-0" further forward over it; a walk-in shower in place of the shared bathroom's tub; a gable
at the street end of the foyer's raised roof; the transom W17 2'-0" high. The V19 tables of bl/revision_spec.py and
bl/roof.py describe the house as built and hold the new numbers, and data/shell.json is the new build's, so the
schedule, the scene's boxes, the regions and the records come out of the functions above as that house. What the
round adds here:
  * history stays history: the nineteenth round's list keeps its own words and numbers (what it quotes of that
    round's bay is in NINETEENTH); its entries that the twentieth round overtakes end with a sentence (after_20());
    the round's own list is `owner_changes_20` (changes_20());
  * the objects the nineteenth round appended to the scene keep their indices (ROUND19): three wall pieces of that
    round's bay, which the build no longer has, stay as removed objects where they stood, and the two pieces of the
    new bay that the build names anew are appended after them;
  * the shared bathroom's row (M04) carries its shower (`shower`: the drawn rectangle, the glass panel, the walk-in
    opening, the drain; SHARED_BATH_SHOWER), which tools/web/dimension_plan.py draws;
  * check_shell() does not test a wall's box where it lies in front of the bay's canted walls.

Units: feet. x west to east, y up, z from the rear (north, garden) to the street (south).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from bl import revision_spec as RV  # noqa: E402
from bl import roof as ROOF  # noqa: E402  (plain Python outside Blender)

ROUND = 'nineteenth round'
DATE = '2026-12-10'
SET = 'sizes/latestDesign.pdf'
# the twentieth round: the architect's set of 09 DEC 2026, which the tables describe now
ROUND_20 = 'twentieth round'
DATE_20 = '2026-12-11'
SET_20 = 'sizes/lastEdition.pdf'
SHELL = os.path.join(HERE, 'data', 'shell.json')
ROOMS, DOORS, WINDOWS, SKY, WALLS = RV.V19_ROOMS, RV.V19_DOORS, RV.V19_WINDOWS, RV.V19_SKYLIGHTS, RV.V19_WALLS
L = RV.V19_LEVELS
DRAWN_GROUPS = ('walls', 'door', 'garageDoor', 'base')      # what tools/web/dimension_plan.py and build_site_data.py read
WALL_LOOK = {'color': '#f8f6f0', 'group': 'walls'}
LEAF_LOOK = {'color': '#eeece6', 'group': 'door'}
BOX_LOOK = {'shape': 'box', 'alpha': 1, 'collision': True, 'material': 'paint', 'roughness': 0.86}
TOL = 0.01                          # ft: a leaf's box against its row of the schedule
# bl/skylights.py lays each pane on its roof plane: the middle of the glass is this far above the roof's surface
# (measured on the build: W20 9.483, W21 12.332, W22 and W23 12.025; data_checks.txt)
SKY_GLASS_UP = 0.13
# Finished floors that stand above the oak floor (the tile and stone of the three bathrooms), as built and measured
# by rays (whole-house check): the room's id -> level. V19_FLOORS holds the floors BELOW the house floor.
BATH_FLOORS = {'M03': 0.028, 'M04': 0.028, 'M09': 0.0975}
# The shared bathroom's basin cabinet in the room's north-west corner, from the two wall faces to the edges of its
# top (x0, x1, z0, z1), as built by bl/zones/baths_shared.py (measured on the build: the top ends at x 11.918 and
# z 23.112): the sheet's 1'-10" x 1'-11".
SHARED_BATH_CABINET = (ROOMS['shared_bath']['x'][0], 11.918, ROOMS['shared_bath']['z'][0], 23.112)
# The shared bathroom's walk-in shower (twentieth round; sheet A2.1 of sizes/lastEdition.pdf draws "(N) SHOWER", a
# rectangle 5'-0" x 3'-0" across the room's south end, where the tub was). The numbers are the model's own:
# bl/revision_spec.py V20_SHARED_BATH_SHOWER, the one table that the build (bl/zones/baths_shared.py) and this
# module read. What is read here: the drawn front line; the faces of the wall tile at the shower's west and east
# sides (on the build `A1 shower floor`: x 10.147 .. 15.023); the two ends of the fixed glass panel that stands on
# the front line (`A1 glass panel`: x 10.153 .. 12.531, down to the floor; east of it the walk-in opening); the
# middle of the square drain and its side (`A1 shower drain`).
SHARED_BATH_SHOWER = {k: RV.V20_SHARED_BATH_SHOWER[k]
                      for k in ('front_z', 'tile_x', 'glass_x', 'drain', 'drain_side')}
# What the nineteenth round built where the twentieth round's set differs (sizes/latestDesign.pdf; the V19 tables
# held these numbers until then): the bay's mouth, depth and centre unit, its casements, the transom's sill and
# head, the wing's street rake in front of its gable's stucco. The nineteenth round's list quotes them (changes()),
# and the twentieth round's list says what was there before (changes_20()).
NINETEENTH = {'bay_mouth': 10.0, 'bay_depth': 2.0, 'bay_centre': 6.0, 'bay_casement': 2.5, 'transom': (7.5, 9.0),
              'wing_rake': 1.0}


def r4(v):
    return round(float(v), 4) + 0.0


def ft(v):
    """Feet-inches to the nearest 1/8 inch, as the page writes them (tools/web/dimension_plan.py ft())."""
    n = round(v * 96)
    return '%d′%d%s″' % (n // 96, n % 96 // 8, ['', '⅛', '¼', '⅜', '½', '⅝', '¾', '⅞'][n % 8])


def fi(v):
    """Feet-inches as the change lists write them, to the nearest 1/8 inch: 2'-10", 3'-4 3/8"."""
    n = round(v * 96)
    return '%d\'-%d%s"' % (n // 96, n % 96 // 8, ['', ' 1/8', ' 1/4', ' 3/8', ' 1/2', ' 5/8', ' 3/4', ' 7/8'][n % 8])


def fi16(v):
    """Feet-inches to the nearest 1/16 inch (the set's strings that end on a sixteenth): 4'-7 9/16"."""
    n = round(v * 192)
    frac = n % 16
    words = {0: '', 8: ' 1/2', 4: ' 1/4', 12: ' 3/4', 2: ' 1/8', 6: ' 3/8', 10: ' 5/8', 14: ' 7/8'}
    return '%d\'-%d%s"' % (n // 192, n % 192 // 16, words.get(frac, ' %d/16' % frac))


# Sheet A3.0 prints two roof heights: 14'-7" TOP OF ROOF, the main ridge, and 12'-4 1/2" at the garage's ridge. The
# model's garage ridge follows from the pitch and the eave and stands at 12.3806 ft, 1/16 in over the string. A
# height the model holds to 1/8 in is written as the sheet prints it, in the change list as on the roof drawing
# (tools/web/roof_drawing.py SHEET_HEIGHTS) and in the Design sheet's text.
SHEET_ROOF_HEIGHTS = (14.0 + 7.0 / 12.0, 12.0 + 4.5 / 12.0)


def roof_height(v):
    for h in SHEET_ROOF_HEIGHTS:
        if abs(v - h) <= 0.125 / 12.0 + 1e-9:
            return fi(h)
    return fi16(v)


def inch(v):
    """Inches to the nearest 1/8, as words: 5, 1 1/8, 3/8."""
    n = round(v * 96)
    whole, frac = n // 8, ['', '1/8', '1/4', '3/8', '1/2', '5/8', '3/4', '7/8'][n % 8]
    return ('%d %s' % (whole, frac)).strip() if whole and frac else frac or str(whole)


def inches(feet):
    """Inches to the nearest quarter, as '27', '30¼'."""
    n = round(feet * 48)
    return '%d%s' % (n // 4, ['', '¼', '½', '¾'][n % 4])


def upsert(rows, entry, key='id'):
    for i, r in enumerate(rows):
        if r.get(key) == entry[key]:
            rows[i] = entry
            return i
    rows.append(entry)
    return len(rows) - 1


# ============================================================================================ the schedule: rooms
# id -> (key of V19_ROOMS, basis, the stop "Visit in 3D" goes to). The order is the schedule's.
ROOM_ROWS = (('M01', 'primary_bedroom', 'P', 'P0'), ('M02', 'bedroom2', 'R', 'B2'), ('M03', 'primary_bath', 'P', 'A0'),
             ('M04', 'shared_bath', 'R', 'A1'), ('M05', 'walk_in_closet', 'P', 'C0'), ('M07', 'bedroom4', 'P', 'B4'),
             ('M08', 'bedroom3', 'P', 'B3'), ('M09', 'bed3_bath', 'P', 'A3'), ('M10', 'bed3_closet', 'P', 'B3'),
             ('M11', 'foyer', 'P', 'E0'), ('M12', 'bed4_closet', 'P', 'B4'), ('M13', 'laundry', 'P', 'LC'),
             ('M14', 'vestibule', 'P', 'S0'))
ROOMS_RETIRED = {'M15': 'the ninth round\'s hall closet; gone since the tenth round'}


def laundry_corner():
    """(width, depth) of the corner the laundry closet and its two walls take out of Bedroom 4's rectangle."""
    b4 = ROOMS['bedroom4']
    return b4['x'][1] - WALLS['laundry_west']['box'][0], WALLS['laundry_south']['box'][5] - b4['z'][0]


def door_size(did):
    w, h = DOORS[did]['leaf']
    return '%s × %s' % (ft(w), ft(h))


def shared_bath_shower():
    """The shared bathroom's walk-in shower as the schedule gives it (the row's `shower`, twentieth round), in plan
    feet: `bounds_ft` the rectangle the sheet draws, from wall to wall and from the front line to the south wall;
    `glass` the fixed panel's two ends along the front line; `opening` the walk-in opening beside it, from the
    panel's free end to the wall tile; `drain` the middle of the drain and `drain_side` its side."""
    room, sh = ROOMS['shared_bath'], SHARED_BATH_SHOWER
    (x0, x1), z1 = room['x'], room['z'][1]
    (g0, g1), (t0, t1), (dx, dz) = sh['glass_x'], sh['tile_x'], sh['drain']
    if not (x0 <= t0 <= g0 < g1 < t1 <= x1 and room['z'][0] < sh['front_z'] < dz < z1 and g1 < dx < t1 + 1e-6
            and abs(dx - (x0 + x1) / 2) < 0.005 and abs(dz - (sh['front_z'] + z1) / 2) < 0.005):
        raise SystemExit('%s: SHARED_BATH_SHOWER does not lie in V19_ROOMS[\'shared_bath\'] as the sheet draws it '
                         '(wall to wall at the south end, the drain in the middle)' % ROUND_20)
    return {'bounds_ft': [r4(x0), r4(x1), r4(sh['front_z']), r4(z1)], 'glass': [r4(g0), r4(g1)],
            'opening': [r4(g1), r4(t1)], 'drain': [r4(dx), r4(dz)], 'drain_side': r4(sh['drain_side'])}


def room_notes():
    """The note of each room, by id. Sizes come from the tables; what stands where is the sheet's arrangement as the
    build has it (bl/revision_spec.py V19_BATH_*, V19_BED3_BATH_*, bl/zones)."""
    cw, cd = laundry_corner()
    bath = ROOMS['primary_bath']
    vx0, vx1, vz0, vz1 = RV.V19_BATH_VANITY
    tx0, tx1, tz0, tz1 = RV.V19_BATH_TUB
    sx0, sx1, sz0, sz1 = RV.V19_BATH_SHOWER
    lx0, lx1, lz0, lz1 = RV.V19_BATH_LINEN
    w13, w11, w20 = WINDOWS['W13'], WINDOWS['W11'], SKY['W20']
    b3x0, b3x1, b3z0, b3z1 = RV.V19_BED3_BATH_VANITY
    shx0, shx1 = RV.V19_BED3_BATH_SHOWER[:2]
    bay, b3 = ROOMS['bay'], ROOMS['bedroom3']
    if bay['x'] != b3['x'] or bay['z'][0] != b3['z'][1]:    # (twentieth round: M08's note says so)
        raise SystemExit('%s: the bay is not the whole street end of Bedroom 3 any more (V19_ROOMS)' % ROUND_20)
    sb = shared_bath_shower()               # the shared bathroom's shower (the primary bathroom's is sx0 .. sz1)
    hx0, hx1, hz0, hz1 = sb['bounds_ft']
    vault = next(c for c in RV.V19_CEILINGS if c[0] == 'bedroom 3')[3]
    units = ' × '.join(inches(v) for v in (RV.LAUNDRY_UNIT_W, RV.LAUNDRY_UNIT_D, RV.LAUNDRY_UNIT_H))
    d10 = DOORS['D10']['cut']
    clo2 = ROOMS['bedroom2_closet']
    return {
        'M01': 'Clear interior size; excludes walls. Sheet A2.1: (N) PRI. BEDROOM. King bed with a low headboard on '
               'the west wall, between the two west windows (W15 and W14, one casement each), with a nightstand on '
               'each side; the rear sliding door W01 opens to the landing and the garden. Open to the vestibule at '
               f'the south-east corner (D10, {ft(d10[1] - d10[0])} wide, up to the ceiling, no door). The walk-in '
               'closet\'s hinged door D18 is in the south wall, west of that opening, and swings into the closet.',
        'M02': 'Clear interior size; excludes walls. Sheet A2.1: (E) BEDROOM #1. The south wall runs the room\'s full '
               'width: the hinged door D12 is at its west end and opens from the hall leg, and the closet '
               f'({ft(clo2["x"][1] - clo2["x"][0])} × {ft(clo2["z"][1] - clo2["z"][0])}) lies behind two sliding '
               'panels (D13) east of it. Bed on the east wall with a nightstand on each side; rear window W02.',
        'M03': 'Clear interior size; excludes walls and the linen cabinet at the north end of the east wall, a recess '
               f'{ft(lx1 - lx0)} × {ft(lz1 - lz0)} closed by a flush white front. Sheet A2.1: (N) PRI. BATH, laid out '
               f'as the sheet draws it. The door D08 ({door_size("D08")}) from the vestibule is at the east end of '
               'the north wall, hangs on its east jamb and swings into the bathroom. The '
               f'{ft(vz1 - vz0)} × {ft(vx1 - vx0)} double vanity stands on the east wall, from the south wall '
               'northward, with the stacked stone and the beam on that wall. The toilet, a floor-standing toilet '
               f'with a tank, is on the north wall, {ft(RV.V19_BATH_TOILET_X - bath["x"][0])} from the west wall. The '
               f'freestanding tub ({ft(round((tx1 - tx0) * 12) / 12)} × {ft(round((tz1 - tz0) * 12) / 12)}) stands in '
               f'the north-west corner under the window W13, a {ft(w13["range"][1] - w13["range"][0])} × '
               f'{ft(w13["y"][1] - w13["y"][0])} casement in satin obscure glass above a {ft(w13["y"][0])} sill, and '
               f'the skylight W20 ({ft(w20["frame"][1] - w20["frame"][0])} × {ft(w20["frame"][3] - w20["frame"][2])}) '
               f'is in the ceiling over the tub. The shower, {ft(sx1 - sx0)} × {ft(sz1 - sz0)}, is in the south-west '
               'corner behind frameless clear glass: a fixed panel on its north side, toward the tub, and a fixed '
               'panel with a hinged glass door on its east side; its drain is in the middle of its floor. Walls: '
               'natural stacked stone on the vanity wall (east); every other wall plain white from the floor to the '
               'ceiling above a white tile base; matte white tile in the shower; white ceiling. The tile floor is '
               f'{inch(BATH_FLOORS["M03"])} in above the oak floor.',
        'M04': 'Clear interior size; excludes walls. Sheet A2.1: (E) BATH #1. The hinged door D07 '
               f'({door_size("D07")}) is in the north wall, hangs on its east jamb and swings into the bathroom. The '
               f'basin cabinet ({ft(SHARED_BATH_CABINET[1] - SHARED_BATH_CABINET[0])} × '
               f'{ft(SHARED_BATH_CABINET[3] - SHARED_BATH_CABINET[2])}) stands on the west wall in the north-west '
               'corner, with its tap and mirror on that wall. A walk-in shower takes the south end of the room '
               f'from wall to wall, drawn {ft(hx1 - hx0)} × {ft(hz1 - hz0)} on the sheet, tagged (N) SHOWER: its floor is '
               'level with the room\'s floor, without a curb, and has a square drain in the middle. A fixed panel '
               f'of clear glass, {ft(sb["glass"][1] - sb["glass"][0])} long, stands on the shower\'s front line from '
               f'the west wall, and the walk-in opening east of it is {ft(sb["opening"][1] - sb["opening"][0])} '
               f'wide, without a door. The tile floor is {inch(BATH_FLOORS["M04"])} in above the oak floor.',
        'M05': 'Clear interior size; excludes walls. Sheet A2.1: (N) W.I.C. Entered from the primary bedroom through '
               f'the hinged door D18 ({door_size("D18")}) in its north wall, the bedroom\'s south wall, its only '
               'door: it hangs on its east jamb, swings into the closet and stands open along the east wall. Hanging '
               'rods and shelves on the west and south walls; no window; flush ceiling light.',
        'M07': 'Clear interior size overall; excludes walls. Sheet A2.1: (N) BEDROOM #2 / OFFICE. L-shaped: the '
               'laundry closet is taken out of the north-east corner, and the area leaves out '
               f'{ft(cw)} × {ft(cd)} for the closet and its two walls. Furnished as an office, with a desk and a '
               'chair and no bed. Window W12 on the west wall; the reach-in closet M12 lies behind two sliding '
               'panels (D16) in the south wall. Flat 8 ft ceiling.',
        'M08': 'Clear interior size; excludes walls and the bay. Sheet A2.1: (N) BEDROOM #3. The bay takes the whole '
               f'street end of the room: its mouth is the room\'s full width, {ft(bay["x"][1] - bay["x"][0])}, and '
               f'it projects {ft(bay["z"][1] - bay["z"][0])}, with a window seat 1′6″ high across the mouth, from '
               'wall to wall. Its three windows (W09), a fixed centre unit between two casements, run from a '
               f'{ft(WINDOWS["W09"]["y"][0])} sill to a {ft(WINDOWS["W09"]["y"][1])} head. The west wall has no '
               f'window. Vaulted ceiling: {ft(vault[0])} at the west and east walls, {ft(vault[1])} at the ridge. '
               'The bathroom\'s door D05 and the closet\'s sliding panels D06 are in the north wall.',
        'M09': 'Clear interior size; excludes walls. Sheet A2.1: (N) BATH #2, laid out as the sheet draws it. The '
               f'shower takes the west {ft(shx1 - shx0)} of the room over its whole depth, behind a fixed glass '
               'panel. The toilet, a floor-standing toilet with a tank, is on the north wall, and the '
               f'{ft(b3x1 - b3x0)} × {ft(b3z1 - b3z0)} vanity in the north-east corner. The hinged door D05 '
               f'({door_size("D05")}) is at the east end of the south wall, hangs on its east jamb and swings into '
               f'the bathroom. The window W11 in the shower is {ft(w11["range"][1] - w11["range"][0])} wide, from a '
               f'{ft(w11["y"][0])} sill to a {ft(w11["y"][1])} head: one casement in satin obscure glass. The stone '
               f'floor is {inch(BATH_FLOORS["M09"])} in above the oak floor.',
        'M10': 'Clear interior size. Sheet A2.1: (N) CLO. #3. A reach-in closet behind two sliding panels (D06) in '
               'Bedroom 3\'s north wall, shown with both panels at the east end and the west half open. Nobody '
               'stands in it: it is seen from the bedroom\'s stop.',
        'M11': 'Clear interior size, from the old front wall\'s line to the entry wall. Sheet A2.1: (N) FOYER. Flat '
               f'ceiling at {ft(RV.V19_FOYER_CEILING)}, with two skylights (W22 and W23), one on each side of the '
               'roof\'s ridge. The front door D01 with its sidelite W24 and the transom W17 above are in the entry '
               'wall; the doors to the laundry closet (D17), Bedroom 4 (D04) and Bedroom 3 (D03) are in the west '
               'wall, the door to the garage (D02) in the east wall.',
        'M12': 'Clear interior size. Sheet A2.1: (N) CLO. #2. A reach-in closet behind two sliding panels (D16) in '
               'Bedroom 4\'s south wall, shown with both panels at the east end and the west half open. Flat 8 ft '
               'ceiling.',
        'M13': f'Clear interior size: {ft(ROOMS["laundry"]["z"][1] - ROOMS["laundry"]["z"][0])} wide (north to south, '
               f'across the door) and {ft(ROOMS["laundry"]["x"][1] - ROOMS["laundry"]["x"][0])} deep (door wall to '
               'back wall). Sheet A2.1: W / D. Carved out of Bedroom 4\'s north-east corner; it opens east onto the '
               f'foyer through the one hinged door D17 ({door_size("D17")}), shown open '
               f'{DOORS["D17"]["deg"]:g} degrees. Stacked front-load washer and dryer, each {units} in (width × '
               f'depth × height), facing the foyer, under the {RV.V19_CEILING:g} ft ceiling.',
        'M14': 'Clear interior size; excludes walls. The entry of the primary suite: entered from the hall through '
               'the hinged door D09 in its east wall, which swings into the vestibule and stands open along the '
               f'bathroom wall; open to the bedroom over its full width (D10, {ft(d10[1] - d10[0])}, up to the '
               'ceiling, no door); the primary bathroom\'s door D08 is in its south wall. Its west wall, the '
               'walk-in closet\'s east wall, is plain and carries a tall mirror. No attic hatch.',
    }


def rooms():
    notes = room_notes()
    out = []
    for rid, key, basis, node in ROOM_ROWS:
        row = ROOMS[key]
        if row['id'] != rid:
            raise SystemExit('%s: V19_ROOMS[%r] has the id %r, the schedule expects %s' % (ROUND, key, row['id'], rid))
        (x0, x1), (z0, z1) = row['x'], row['z']
        w, d = x1 - x0, z1 - z0
        area = w * d
        if rid == 'M07':
            cw, cd = laundry_corner()
            area -= cw * cd
        name = 'Bedroom 3 closet' if rid == 'M10' else row['name']
        r = {'id': rid, 'kind': 'room', 'basis': basis, 'name': name, 'sheet': row['sheet'],
             'bounds_ft': [r4(x0), r4(x1), r4(z0), r4(z1)], 'width_ft': r4(w), 'depth_ft': r4(d),
             'area_sqft': round(area, 2), 'ceiling_ft': r4(RV.V19_CEILING if row['ceiling'] == 'vault' else row['ceiling']),
             'note': notes[rid], 'node': node}
        if row['ceiling'] == 'vault':           # springing at the two long walls, ridge
            r['ridge_ft'] = r4(next(c for c in RV.V19_CEILINGS if c[0] == 'bedroom 3')[3][1])
        if rid in BATH_FLOORS:
            r['floor'] = r4(BATH_FLOORS[rid])
        if key == 'shared_bath':                # twentieth round: its walk-in shower, which the plan drawing shows
            r['shower'] = shared_bath_shower()
        out.append(r)
    return out


# ============================================================================================ the schedule: doors
# id -> (name, the stop "Visit in 3D" goes to). The order is the schedule's. The stop is the room's own stop
# beside the door; the living room's rear door has the stop on its axis, 3.2 ft inside it (L4; the room's card L0
# stands 12.8 ft away).
DOOR_ROWS = (('D01', 'Front entrance', 'E0'), ('D02', 'Door between foyer and garage', 'G0'),
             ('D03', 'Bedroom 3 entry', 'B3'), ('D04', 'Bedroom 4 entry', 'B4'), ('D05', 'Bedroom 3 bathroom', 'B3'),
             ('D06', 'Bedroom 3 closet', 'B3'), ('D07', 'Shared bathroom entry', 'A1'),
             ('D08', 'Primary bathroom entry', 'A0'), ('D09', 'Primary suite entry', 'S0'),
             ('D10', 'Primary bedroom open connection', 'P0'), ('D12', 'Bedroom 2 entry', 'B2'),
             ('D13', 'Bedroom 2 closet', 'B2'), ('D14', 'Living room rear door', 'L4'),
             ('D15', 'Garage vehicle door', 'G0'), ('D16', 'Bedroom 4 reach-in closet', 'B4'),
             ('D17', 'Laundry closet door', 'LC'), ('D18', 'Walk-in closet door', 'C0'),
             ('D20', 'Garage side door', 'G0'))
PLACE = {'foyer': 'the foyer', 'garage': 'the garage', 'bedroom3': 'Bedroom 3', 'bedroom4': 'Bedroom 4',
         'bed3_bath': 'the bathroom', 'shared_bath': 'the bathroom', 'primary_bath': 'the bathroom',
         'vestibule': 'the vestibule', 'bedroom2': 'Bedroom 2', 'great_room': 'the living room',
         'walk_in_closet': 'the closet'}


def leaf_range(d):
    """The leaf of a door in a frame, along its wall: D01's is in its row, the others stand in the middle of the frame."""
    if 'leaf_range' in d:
        return d['leaf_range']
    side = ((d['cut'][1] - d['cut'][0]) - d['leaf'][0]) / 2
    return d['cut'][0] + side, d['cut'][1] - side


def door_type(did, d):
    low = inch(-L['garage'])
    if d['kind'] == 'open':
        return ('Open connection between the bedroom and the vestibule, the vestibule\'s full width and open to the '
                'ceiling; no door and no header')
    if d['kind'] == 'bypass':
        (_, (a0, a1)), (_, (b0, b1)) = d['panels']
        end, free = ('east', 'west') if min(a0, b0) - d['cut'][0] > d['cut'][1] - max(a1, b1) else ('west', 'east')
        return (f'Two bypass sliding panels of {fi(d["leaf"][0])}, inside the wall\'s thickness; shown with both '
                f'panels at the {end} end, the {free} half of the closet open')
    if d['kind'] == 'sectional':
        return (f'Sectional vehicle door in 3 x 4 flat cedar panels, shown closed: {fi(d["leaf"][0])} x '
                f'{fi(d["leaf"][1])} in the {fi(d["cut"][1] - d["cut"][0])} x {fi(d["y"][1] - d["y"][0])} opening '
                f'of the architect\'s sheet; it stands on the garage floor, {low} in below the house floor')
    swing = f'opening {d["swing"]} into {PLACE[d["into"]]}; shown open {d["deg"]:g} degrees'
    if did == 'D01':
        f0, f1 = d['cut']
        return (f'Hinged on the east side of its frame, {swing}. A {fi(d["leaf"][0])} x {fi(d["leaf"][1])} walnut '
                f'door in a white frame {fi(f1 - f0)} wide, with a fixed sidelite (W24) on its west side and the '
                'transom W17 above')
    if d['kind'] == 'unit':
        f0, f1 = d['cut']
        text = (f'Hinged on the {d["hinge"]} side of its frame, {swing}. A blank white door, {fi(d["leaf"][0])} x '
                f'{fi(d["leaf"][1])}, in a {fi(f1 - f0)} x {fi(d["y"][1] - d["y"][0])} frame')
        if d['y'][0] < 0:
            text += f' in the garage\'s east wall; it stands on the garage floor, {low} in below the house floor'
        return text
    text = f'Hinged on the {d["hinge"]} jamb, {swing}'
    if did == 'D02':
        text += (', folded back along the wall north of it so that the foyer stays open. The garage floor is '
                 f'{low} in below the house floor, with one step at the door on the garage side')
    if did == 'D17':
        text += '; one leaf'
    return text


def doors():
    out = []
    for did, name, node in DOOR_ROWS:
        d = DOORS[did]
        y0, y1 = d['y']
        a, b = d['cut']
        row = {'id': did, 'name': name, 'axis': d['axis'], 'c': r4(d['c'])}
        if d['kind'] == 'unit':                 # a door in a frame: the row is the leaf, the wall's hole the frame
            a, b = leaf_range(d)
            row.update(wall_start=r4(d['cut'][0]), wall_end=r4(d['cut'][1]), wall_head=r4(y1))
            y1 = y0 + d['leaf'][1]
        row.update(start=r4(a), end=r4(b), width=r4(b - a), height=r4(y1 - y0), sill=r4(y0), head=r4(y1),
                   type=door_type(did, d), node=node, kind='door', basis='P', leaf=d['kind'])
        if y0 < 0:
            row['floor'] = r4(y0)               # the level of the floor the door stands on
        if d.get('hinge'):
            row.update(hinge=d['hinge'], swing=d['swing'], deg=d['deg'], staged=[r4(v) for v in d['staged']])
        if d['kind'] == 'bypass':
            row['panels'] = [[r4(p[1][0]), r4(p[1][1])] for p in d['panels']]
        out.append(row)
    if len(out) != len(DOORS):
        raise SystemExit('%s: V19_DOORS has %d doors, the schedule lists %d' % (ROUND, len(DOORS), len(out)))
    return out


# ============================================================================================ the schedule: windows
# id -> (name, the stop "Visit in 3D" goes to): a stop of the window's own room that sees the whole of it. The
# living room's high window W05 is seen from L1, 8.5 ft in front of it, and the dining area's window W07 from D1,
# 8.7 ft in front of it (until the nineteenth round's check both went to K0 in the kitchen, 26.3 and 14.3 ft away,
# as in the eighteenth round, when W05 was a tall window).
WINDOW_ROWS = (('W01', 'Primary bedroom / rear sliding door', 'P0'), ('W02', 'Bedroom 2 / rear', 'B2'),
               ('W03', 'Living / rear left', 'L0'), ('W04', 'Living / rear right', 'L0'),
               ('W05', 'Living / east, high', 'L1'), ('W07', 'Dining / east', 'D1'), ('W08', 'Kitchen / east', 'K0'),
               ('W09', 'Bedroom 3 / front bay', 'B3'), ('W11', 'Bedroom 3 bathroom / west', 'A3'),
               ('W12', 'Bedroom 4 / west', 'B4'), ('W13', 'Primary bathroom / west', 'A0'),
               ('W14', 'Primary bedroom / west south', 'P0'), ('W15', 'Primary bedroom / west north', 'P0'),
               ('W17', 'Transom above the front entrance', 'E0'), ('W24', 'Front door sidelite', 'E0'))
SKY_ROWS = (('W20', 'Primary bathroom skylight', 'A0'), ('W21', 'Dining skylight', 'D1'),
            ('W22', 'Foyer skylight, east', 'H1'), ('W23', 'Foyer skylight, west', 'H1'))
# The only grid bars of the house (V19_WINDOWS `bars`): (lites wide, lites high) of each pane that has bars, in the
# order of the build log's `grids` (bl/revisions.white_windows; the bay's centre unit is W09b there).
WINDOW_GRIDS = {k: ((w['bars']['cols'], w['bars']['rows']),) * len(w['bars']['panes'])
                for k, w in WINDOWS.items() if w['bars']}
PLAIN = 'white frame, plain glass'


def window_type(wid, w):
    (a, b), (s, h) = w['range'], w['y']
    g = w['glass']
    if wid == 'W01':
        return (f'Two-panel sliding glass door to the rear landing (6068 SLD DOOR) in a {fi(b - a)} x {fi(h - s)} '
                f'frame: the east panel fixed, the west panel slides east; shown closed; {PLAIN}')
    if w['kind'] == 'casements_over_fixed':
        n = sum(1 for p in g if p[0].startswith('fixed'))
        return (f'Two casements over {"two fixed lites" if n == 2 else "one fixed lite"} ({w["tag"]}), from a '
                f'{fi(s)} sill to a {fi(h)} head; the casements hang on the outer jambs; {PLAIN}, white stone sill')
    if w['kind'] == 'fixed_over_panel':
        return (f'Fixed lite ({w["tag"]}), {fi(g[0][2] - g[0][1])} x {fi(g[0][4] - g[0][3])} of glass, over a closed '
                f'white slatted panel; head {fi(h)}; {PLAIN}')
    if w['kind'] == 'slider':
        return (f'High sliding window ({w["tag"]}), two sashes, from a {fi(s)} sill to a {fi(h)} head: the north '
                f'sash fixed, the south one slides; shown closed; {PLAIN}')
    if wid == 'W07':
        return (f'Full-height fixed lite ({w["tag"]}), {fi(g[0][2] - g[0][1])} x {fi(g[0][4] - g[0][3])} of glass, '
                f'from the floor to a {fi(h)} head; {PLAIN}')
    if w['kind'] == 'arched_over_slider':
        cols, rows = WINDOW_GRIDS[wid][0]
        return (f'Arched window over the sink (5040 CASE, drawn arched): a two-sash slider under a fixed arched lite, '
                f'above a {fi(s)} sill; the jambs run to {fi(w["arch"]["jamb_top"])} and the arch\'s crown is at '
                f'{fi(w["arch"]["crown"])}; white frame, white grid bars, {cols} lites wide × {rows} high in each '
                'sash, none in the arched lite')
    if w['kind'] == 'bay':
        cols, rows = WINDOW_GRIDS[wid][0]
        (px, pz), (qx, qz) = w['cants']['west']['opening']
        return (f'Three-sided canted bay ({w["tag"]}): a fixed centre unit {fi(b - a)} x {fi(h - s)} and a casement '
                f'{fi(math.hypot(qx - px, qz - pz))} x {fi(h - s)} on each cant, from a {fi(s)} sill to a {fi(h)} head; white frame, white grid '
                f'bars, {cols} lites wide × {rows} high in the centre unit, plain glass in the casements; white '
                'stone sills; window seat inside')
    if w['kind'] == 'casement_kit':
        glass = 'in satin obscure glass, ' if w['glass_kind'] == 'obscure' else ''
        return (f'One casement ({w["tag"]}), {glass}from a {fi(s)} sill to a {fi(h)} head, hung on the '
                f'{w["hinge"]["sash"]} jamb; white frame, no grid bars')
    if w['kind'] == 'transom':
        return (f'Transom over the front door: one fixed lite, {fi(g[0][2] - g[0][1])} x {fi(g[0][4] - g[0][3])} of '
                f'glass, from {fi(s)} to {fi(h)}; {PLAIN}')
    if w['kind'] == 'sidelite':
        return (f'Fixed sidelite of the front door ({w["tag"]}), {inch(g[0][2] - g[0][1])} in x '
                f'{fi(g[0][4] - g[0][3])} of glass, west of the leaf inside the door\'s frame; plain glass')
    raise SystemExit('%s: no text for window %s (%s)' % (ROUND, wid, w['kind']))


def windows():
    out = []
    for wid, name, node in WINDOW_ROWS:
        w = WINDOWS[wid]
        (a, b), (s, h) = w['range'], w['y']
        panes = [{'name': p[0], 'width': r4(p[2] - p[1]), 'height': r4(p[4] - p[3])} for p in w['glass']]
        row = {'id': wid, 'name': name, 'axis': w['axis'], 'c': r4(w['c']), 'start': r4(a), 'end': r4(b),
               'width': r4(b - a), 'height': r4(h - s), 'sill': r4(s), 'head': r4(h), 'type': window_type(wid, w),
               'node': node, 'kind': 'window', 'basis': 'P', 'tag': w['tag'], 'panes': panes,
               'glass': w['glass_kind'], 'bars': [list(c) for c in WINDOW_GRIDS.get(wid, ())]}
        if 'clear' in w:                        # W01: the way between the frame's jambs
            row.update(clear_start=r4(w['clear'][0]), clear_end=r4(w['clear'][1]))
        if w['kind'] == 'bay':                  # the two casements on the cants: their openings in plan, their panes
            row['cants'] = [[[r4(v) for v in p] for p in c['opening']] for c in w['cants'].values()]
            for side, c in w['cants'].items():
                row['panes'].append({'name': side, 'width': r4(c['glass_w']),
                                     'height': r4(c['glass_y'][1] - c['glass_y'][0])})
        if 'arch' in w:                         # (`panes` lists the two sashes; the arched lite is in `arch`)
            row['arch'] = {'spring': r4(w['arch']['jamb_top']), 'crown': r4(w['arch']['crown']),
                           'radius': r4(w['arch']['radius']), 'centre': [r4(v) for v in w['arch']['centre']],
                           'glass_radius': r4(w['arch']['glass_radius']), 'glass_crown': r4(w['arch']['glass_crown'])}
        out.append(row)
    if len(out) != len(WINDOWS):
        raise SystemExit('%s: V19_WINDOWS has %d windows, the schedule lists %d' % (ROUND, len(WINDOWS), len(out)))
    return out


def sky_text(wid, s):
    fx0, fx1, fz0, fz1 = s['frame']
    wx0, wx1, wz0, wz1 = s['well']
    unit = f'{fi(fx1 - fx0)} x {fi(fz1 - fz0)}'
    well = f'a white well, {fi(wx1 - wx0)} x {fi(wz1 - wz0)} clear, through the {fi(s["ceiling"])} ceiling'
    where = {'W20': 'on the main roof\'s west plane, over the tub',
             'W21': 'on the main roof\'s east plane, over the dining area on the great room\'s centre line',
             'W22': 'on the foyer roof\'s east plane, beside the ridge',
             'W23': 'on the foyer roof\'s west plane, beside the ridge'}[wid]
    return f'Roof glazing {where}: the unit is {unit} with {well}'


def skylights():
    out = []
    for wid, name, node in SKY_ROWS:
        s = SKY[wid]
        fx0, fx1, fz0, fz1 = s['frame']
        wx0, wx1, wz0, wz1 = s['well']
        y = round(sum(s['roof_y']) / 2 + SKY_GLASS_UP, 3)
        out.append({'id': wid, 'name': name, 'axis': 'roof', 'c': y, 'start': r4(fx0), 'end': r4(fx1),
                    'width': r4(fx1 - fx0), 'height': r4(fz1 - fz0), 'sill': None, 'head': None,
                    'type': sky_text(wid, s), 'node': node, 'kind': 'skylight', 'basis': 'P',
                    'p': [round((fx0 + fx1) / 2, 3), y, round((fz0 + fz1) / 2, 3)],
                    'frame': [r4(v) for v in s['frame']], 'well': [r4(v) for v in s['well']],
                    'ceiling': r4(s['ceiling']), 'panes': [{'width': r4(wx1 - wx0), 'height': r4(wz1 - wz0)}]})
    if len(out) != len(SKY):
        raise SystemExit('%s: V19_SKYLIGHTS has %d skylights, the schedule lists %d' % (ROUND, len(SKY), len(out)))
    return out


# ================================================================================ the schedule: spaces, levels, overall
def spaces():
    """What the plan shows but the schedule does not measure as a room (no tag, no stop of its own), in the form of
    the eighth round: `kind` 'closet', 'hall', 'level' (a floor that is not at the house floor), 'step', 'landing';
    `floor` is the level of its floor against the house floor."""
    def row(key, kind, name, rect, note, **more):
        x0, x1, z0, z1 = rect
        out = {'key': key, 'kind': kind, 'name': name, 'bounds_ft': [r4(x0), r4(x1), r4(z0), r4(z1)],
               'width_ft': r4(x1 - x0), 'depth_ft': r4(z1 - z0), 'area_sqft': round((x1 - x0) * (z1 - z0), 2),
               'note': note}
        out.update(more)
        return out

    def rect(key):
        return ROOMS[key]['x'] + ROOMS[key]['z']
    floors = {name: (y, r) for name, y, r in RV.V19_FLOORS}
    low, step = inch(-L['garage']), inch(-L['garage_step'])
    hall, leg, clo, lin = rect('hall'), rect('hall_leg'), rect('bedroom2_closet'), rect('linen_recess')
    gar = rect('garage')
    sy, srect = floors['garage step']
    py, prect = floors['porch slab']
    ly, lprim = floors['rear landing, primary']
    _, lliv = floors['rear landing, living']
    return [
        row('bed2_closet', 'closet', 'Bedroom 2 closet', clo,
            'Closet of Bedroom 2 (sheet A2.1: (E) CLO. #1) behind the two sliding panels D13 in the bedroom\'s south '
            'wall. Not on the tour.', label='CLO', door='D13'),
        row('linen', 'closet', 'Linen cabinet', lin,
            'Built-in linen cabinet of the primary bathroom, closed by a flush white front on the bathroom\'s east '
            'wall line. Not on the tour.', label='LINEN'),
        row('hall', 'hall', 'Hall', hall,
            f'The hall, {ft(hall[3] - hall[2])} wide between Bedroom 2\'s closet wall and the shared bathroom: the '
            'primary suite\'s entry D09 at its west end, the shared bathroom\'s door D07 in its south wall, the '
            'living room at its east end.', label=f'HALL {ft(hall[3] - hall[2])}'),
        row('hall_leg', 'hall', 'Hall leg at the Bedroom 2 door', leg,
            f'The leg of the hall in front of Bedroom 2\'s door D12, {ft(leg[1] - leg[0])} wide, open to the hall.',
            label=ft(leg[1] - leg[0])),
        row('garage', 'level', 'Garage', gar,
            f'Clear interior size (sheet A2.1: (E) GARAGE). The floor is {low} in below the house floor and the '
            f'ceiling {fi(RV.V19_CEILING - L["garage"])} above it. Side door D20 in the east wall, a tank water '
            'heater in the north-east corner.', floor=r4(L['garage']), ceiling=r4(RV.V19_CEILING)),
        row('garage_step', 'step', 'Garage step at the foyer door', srect,
            f'One step between the house floor and the garage floor, {fi(srect[1] - srect[0])} x '
            f'{fi(srect[3] - srect[2])}: two risers of {step} in.', floor=r4(sy)),
        row('porch', 'level', 'Entry recess', prect,
            f'Open recess at the front door, {fi16(prect[1] - prect[0])} wide between the wing and the garage, '
            f'without a canopy or posts. Its concrete slab is {inch(-py)} in below the house floor; a concrete '
            'landing in front of it joins the driveway.', floor=r4(py)),
        row('landing_living', 'landing', 'Rear landing, living room', lliv,
            f'Ipe landing outside the living room\'s rear door D14, {fi(lliv[1] - lliv[0])} x '
            f'{fi(lliv[3] - lliv[2])}, {inch(-ly)} in below the house floor; no steps.', floor=r4(ly)),
        row('landing_primary', 'landing', 'Rear landing, primary bedroom', lprim,
            f'Ipe landing outside the primary bedroom\'s sliding door W01, {fi(lprim[1] - lprim[0])} x '
            f'{fi(lprim[3] - lprim[2])}, {inch(-ly)} in below the house floor; no steps.', floor=r4(ly)),
    ]


def overall():
    """The house's outside sizes and its heights above the house floor."""
    x0, x1 = ROOF.XW_OUT, ROOF.XE_OUT
    rear = RV.V19_GRADE_REAR_Z
    wing, gar = ROOF.Z_WING_FACE, ROOF.Z_GAR_FACE
    return {'outer_width_ft': r4(x1 - x0), 'outer_depth_ft': r4(wing - rear), 'outer_depth_garage_side_ft': r4(gar - rear),
            'floor_above_ground_front_ft': r4(-L['grade_street']), 'floor_above_ground_rear_ft': r4(-L['grade_rear']),
            'garage_floor_ft': r4(L['garage']), 'garage_step_ft': r4(L['garage_step']), 'porch_floor_ft': r4(L['porch']),
            'landing_floor_ft': r4(L['landing']), 'ceiling_ft': r4(RV.V19_CEILING),
            'foyer_ceiling_ft': r4(RV.V19_FOYER_CEILING), 'main_ridge_ft': r4(ROOF.MAIN_Y),
            'garage_ridge_ft': r4(ROOF.GAR_Y), 'wing_ridge_ft': r4(ROOF.WING_Y), 'foyer_ridge_ft': r4(ROOF.ENTRY_Y),
            'chimney_top_ft': r4(ROOF.CH_TOP), 'roof_pitch_in_12': r4(ROOF.P * 12),
            'foyer_roof_pitch_in_12': round(ROOF.PF * 12, 2), 'eave_overhang_ft': r4(ROOF.OVH),
            'note': f'Outside faces: {fi(x1 - x0)} wide; {fi(wing - rear)} deep on the Bedroom 3 side and '
                    f'{fi(gar - rear)} on the garage side, to the stucco of the two street faces (the bay, which '
                    'takes the whole street end of the Bedroom 3 side, stands '
                    f'{fi(ROOMS["bay"]["z"][1] - ROOMS["bay"]["z"][0])} further out). Heights are above the house '
                    f'floor; the ground is {inch(-L["grade_street"])} in below it at the street and '
                    f'{fi(-L["grade_rear"])} at the rear.'}


def schedule(meas):
    """Write the nineteenth round's schedule into `meas` (the relaid concept's file): its rows replace the lists."""
    meas['rooms'] = rooms()
    meas['doors'] = doors()
    meas['windows'] = windows() + skylights()
    meas['spaces'] = spaces()
    meas['overall'] = overall()
    meas['retired'] = {'rooms': dict(ROOMS_RETIRED), 'doors': {'D11': 'never used', 'D19': 'the ninth round\'s hall '
                       'closet door; gone since the tenth round'}, 'windows': dict(RV.V19_WINDOWS_RETIRED)}
    for tag in RV.V19_DOORS_RETIRED:
        if tag not in meas['retired']['doors']:
            raise SystemExit('%s: retired door %s has no word in the schedule' % (ROUND, tag))
    ids = [r['id'] for r in meas['rooms'] + meas['doors'] + meas['windows']]
    gone = [t for group in meas['retired'].values() for t in group if t in ids]
    if gone or len(set(ids)) != len(ids):
        raise SystemExit('%s: the schedule uses a retired tag or a tag twice: %s' % (ROUND, gone or ids))
    return meas


# ================================================================================================ the built shell
def load_shell(path=SHELL):
    if not os.path.exists(path):
        raise SystemExit('%s is missing: run tools/render/dump_shell.py on the built model (see its head)' % path)
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def inside(outline, x, z):
    """True when the plan point lies in the convex outline (its edge counts)."""
    sign = 0
    n = len(outline)
    for i in range(n):
        (ax, az), (bx, bz) = outline[i], outline[(i + 1) % n]
        c = (bx - ax) * (z - az) - (bz - az) * (x - ax)
        if abs(c) < 1e-7:
            continue
        if sign and (c > 0) != (sign > 0):
            return False
        sign = 1 if c > 0 else -1
    return True


def wall_at(shell, x, y, z):
    """Name of a wall piece that holds the point, or None."""
    for p in shell['walls']:
        if p['y'][0] - 1e-6 <= y <= p['y'][1] + 1e-6 and inside(p['outline'], x, z):
            return p['name']
    return None


def check_shell(shell):
    """The built pieces against the schedules of bl/revision_spec.py. Each door and window: nothing stands in its
    hole; wall stands just beside both jambs, just above the head (below the ceiling) and just below a sill. Each
    wall of V19_WALLS that is a box: wall stands along its two faces just under its top. Returns the number of
    points tested; stops the tool at the first row the shell does not hold."""
    bad, n = [], 0
    # Twentieth round: the bay takes the wing's whole street end, and its two canted walls start on the side
    # walls' outer faces. The two ends of the old street wall's line (V19_WALLS['wing_street'], which is the
    # gable's and the header's line now) lie in front of those cants, outside the house: a point of a wall's box
    # that lies beyond a cant's outer face is not tested.
    cants = [WALLS[k]['outside'] for k in ('bay_cant_west', 'bay_cant_east')]

    def beyond_bay(x, z):
        for (ax, az), (bx, bz) in cants:
            if min(ax, bx) <= x <= max(ax, bx) and z > az + (x - ax) * (bz - az) / (bx - ax) + 1e-6:
                return True
        return False

    def point(axis, u, c, y):
        return (u, y, c) if axis == 'x' else (c, y, u)

    def want(label, axis, u, c, y, solid):
        nonlocal n
        n += 1
        x, yy, z = point(axis, u, c, y)
        got = wall_at(shell, x, yy, z)
        if bool(got) != solid:
            bad.append('%s at (%.3f, %.3f, %.3f): %s' % (label, x, yy, z, 'no wall' if solid else 'wall %r' % got))
    for kind, table in (('door', DOORS), ('window', WINDOWS)):
        for sid, row in table.items():
            if row['kind'] in ('open', 'sidelite'):     # D10 has no wall round it; W24 stands inside D01's frame
                continue
            (a, b), (y0, y1) = (row['cut'] if kind == 'door' else row['range']), row['y']
            c, axis = row['c'], row['axis']
            mid_u = (a + b) / 2
            ys = (y0 + 0.2, (y0 + y1) / 2, min(y1, row.get('arch', {}).get('jamb_top', y1)) - 0.2)
            for y in ys:
                for u in (a + 0.02, mid_u, b - 0.02):
                    want('%s: its hole' % sid, axis, u, c, y, False)
                want('%s: beside its low jamb' % sid, axis, a - 0.02, c, y, True)
                want('%s: beside its high jamb' % sid, axis, b + 0.02, c, y, True)
            top = RV.V19_FOYER_WALL_TOP if sid in ('D01', 'W17') else RV.V19_CEILING
            if y1 < top - 0.05:                         # (over D01's frame: the band below the transom W17)
                want('%s: above its head' % sid, axis, mid_u, c, y1 + 0.02, True)
            if kind == 'window' and y0 > 0.05:
                want('%s: below its sill' % sid, axis, mid_u, c, y0 - 0.02, True)
            for cant in row.get('cants', {}).values():      # the bay's two casements: the middle of each opening
                (px, pz), (qx, qz) = cant['opening']
                dx, dz = qx - px, qz - pz
                ln = math.hypot(dx, dz)
                nx, nz = dz / ln, -dx / ln              # across the wall; the outside lies to one side
                t = RV.V19_WALL_OUTER / 2
                cx, cz = (px + qx) / 2, (pz + qz) / 2
                sgn = 1 if (cx + nx - RV.V19_WING_CENTRE_X) ** 2 > (cx - nx - RV.V19_WING_CENTRE_X) ** 2 else -1
                mx, mz = cx + sgn * nx * t, cz + sgn * nz * t
                n += 3
                for y, solid in (((y0 + y1) / 2, False), (y0 - 0.02, True), (y1 + 0.02, True)):
                    got = wall_at(shell, mx, y, mz)
                    if bool(got) != solid:
                        bad.append('%s cant at (%.3f, %.3f, %.3f): %s' % (sid, mx, y, mz, got or 'no wall'))
    for key, w in WALLS.items():
        box = w.get('box')
        if not box or box[2] is None or w['t'] in (0, 0.0, None):
            continue
        x0, x1, y0, y1, z0, z1 = box
        along_x = (x1 - x0) >= (z1 - z0)
        lo, hi = (z0, z1) if along_x else (x0, x1)
        a, b = (x0, x1) if along_x else (z0, z1)
        steps = max(2, int((b - a) / 0.25))
        for k in range(steps + 1):
            u = a + 0.02 + (b - a - 0.04) * k / steps
            for c in (lo + 0.01, hi - 0.01):
                if beyond_bay(*((u, c) if along_x else (c, u))):
                    continue
                want('wall %s' % key, 'x' if along_x else 'z', u, c, y1 - 0.1, True)
    if bad:
        raise SystemExit('%s: tools/render/data/shell.json (the built model) does not hold the schedule of '
                         'bl/revision_spec.py at %d of %d points. Build, run tools/render/dump_shell.py again, or '
                         'bring the tables in line:\n  %s' % (ROUND, len(bad), n, '\n  '.join(bad[:40])))
    return n


# ---------------------------------------------------------------------------------------- outlines -> scene shapes
def outline_shape(outline):
    """How a piece's plan outline is written into the scene. Returns ('box', (cx, cz), (sx, sz), rot) for a rectangle
    (rot 0 when it lies along the axes) and for a four-cornered piece with two parallel sides, a wall piece with a
    mitred end: it becomes the rectangle along those sides that holds it, whose corner beyond the mitre lies inside
    the wall it meets. Returns ('mesh', outline) for anything else (a triangle)."""
    if len(outline) == 4:
        best = None
        for i in range(2):
            (ax, az), (bx, bz) = outline[i], outline[i + 1]
            (cx, cz), (dx, dz) = outline[i + 2], outline[(i + 3) % 4]
            ux, uz, vx, vz = bx - ax, bz - az, dx - cx, dz - cz
            lu, lv = math.hypot(ux, uz), math.hypot(vx, vz)
            if lu > 1e-6 and lv > 1e-6 and abs(ux * vz - uz * vx) <= 1e-4 * lu * lv:
                if best is None or max(lu, lv) > best[0]:
                    best = (max(lu, lv), ux / lu, uz / lu)
        if best:
            _, ex, ez = best
            if abs(ez) < 1e-3:                  # along an axis (the dump rounds to 4 decimals)
                ex, ez = 1.0, 0.0
            elif abs(ex) < 1e-3:
                ex, ez = 0.0, 1.0
            if ex < 0 or (ex == 0 and ez < 0):
                ex, ez = -ex, -ez
            us = [p[0] * ex + p[1] * ez for p in outline]
            vs = [-p[0] * ez + p[1] * ex for p in outline]
            cu, cv = (min(us) + max(us)) / 2, (min(vs) + max(vs)) / 2
            centre = (cu * ex - cv * ez, cu * ez + cv * ex)
            if ez == 0.0:
                return 'box', centre, (max(us) - min(us), max(vs) - min(vs)), 0
            if ex == 0.0:                       # along z: an unturned box whose x size is its thickness
                return 'box', centre, (max(vs) - min(vs), max(us) - min(us)), 0
            return 'box', centre, (max(us) - min(us), max(vs) - min(vs)), round(math.atan2(-ez, ex), 6)
    return 'mesh', outline


def prism_geometry(outline, lo, hi):
    """Unit-box vertices and flat normals (three.js layout: triangles, 9 numbers each) of the upright prism on
    `outline`, in the box lo .. hi (x, y, z)."""
    size = [max(hi[k] - lo[k], 1e-6) for k in range(3)]
    ctr = [(hi[k] + lo[k]) / 2 for k in range(3)]

    def loc(x, y, z):
        return [round((x - ctr[0]) / size[0], 6), round((y - ctr[1]) / size[1], 6), round((z - ctr[2]) / size[2], 6)]
    v, nrm = [], []

    def tri(a, b, c, normal):
        for p in (a, b, c):
            v.extend(loc(*p))
            nrm.extend(normal)
    n = len(outline)
    for k in range(1, n - 1):                   # bottom and top fans
        a, b, c = outline[0], outline[k], outline[k + 1]
        tri((a[0], lo[1], a[1]), (b[0], lo[1], b[1]), (c[0], lo[1], c[1]), [0.0, -1.0, 0.0])
        tri((a[0], hi[1], a[1]), (c[0], hi[1], c[1]), (b[0], hi[1], b[1]), [0.0, 1.0, 0.0])
    for k in range(n):                          # sides
        a, b = outline[k], outline[(k + 1) % n]
        ex, ez = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(ex, ez) or 1.0
        normal = [round(ez / ln, 6), 0.0, round(-ex / ln, 6)]
        tri((a[0], lo[1], a[1]), (b[0], lo[1], b[1]), (b[0], hi[1], b[1]), normal)
        tri((a[0], lo[1], a[1]), (b[0], hi[1], b[1]), (a[0], hi[1], a[1]), normal)
    return {'v': v, 'n': nrm}


def mesh_geometry(mesh, lo, hi):
    """Unit-box vertices and flat normals (three.js layout, as prism_geometry) of a built piece's own mesh
    (data/shell.json `mesh`: corners in plan feet and triangles wound outward), in the box lo .. hi (x, y, z)."""
    size = [max(hi[k] - lo[k], 1e-6) for k in range(3)]
    ctr = [(hi[k] + lo[k]) / 2 for k in range(3)]
    v, nrm = [], []
    for a, b, c in mesh['t']:
        pa, pb, pc = mesh['v'][a], mesh['v'][b], mesh['v'][c]
        e1, e2 = [pb[k] - pa[k] for k in range(3)], [pc[k] - pa[k] for k in range(3)]
        n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]]
        ln = math.sqrt(sum(q * q for q in n))
        if ln < 1e-9:                           # a triangle without area (two corners on one point)
            continue
        normal = [round(q / ln, 6) + 0.0 for q in n]
        for p in (pa, pb, pc):
            v.extend(round((p[k] - ctr[k]) / size[k], 6) + 0.0 for k in range(3))
            nrm.extend(normal)
    return {'v': v, 'n': nrm}


def under_recess(piece, pieces):
    """The top of the wall over a piece that stands below a RECESS (the laundry closet's outlet box, a shower niche):
    the build splits the wall there into the wall below the recess, a thinner back behind it and the wall above it,
    up to the ceiling. The wall is closed there, so the web scene writes the piece below to the wall's full height;
    the plan drawing, which cuts at 4 ft, then shows a wall and not a sill. A piece below a window has no such stack
    on it and keeps its height. Returns the piece's own top when it does not stand below a recess."""
    def box(p):
        xs, zs = [q[0] for q in p['outline']], [q[1] for q in p['outline']]
        return min(xs), max(xs), min(zs), max(zs)

    def area(p):
        x0, x1, z0, z1 = box(p)
        return (x1 - x0) * (z1 - z0)
    x0, x1, z0, z1 = box(piece)
    own = piece['y'][1]
    back = [q for q in pieces if q is not piece and q['prism'] and abs(q['y'][0] - own) <= 0.005
            and box(q)[0] >= x0 - 0.005 and box(q)[1] <= x1 + 0.005 and box(q)[2] >= z0 - 0.005
            and box(q)[3] <= z1 + 0.005 and area(q) < 0.9 * area(piece)]
    if not back:
        return own
    mid = max(q['y'][1] for q in back)
    over = [q for q in pieces if q['prism'] and abs(q['y'][0] - mid) <= 0.005 and q['y'][1] >= RV.V19_CEILING - 0.01
            and abs(box(q)[0] - x0) <= 0.005 and abs(box(q)[1] - x1) <= 0.005 and abs(box(q)[2] - z0) <= 0.005
            and abs(box(q)[3] - z1) <= 0.005]
    return max(q['y'][1] for q in over) if over else own


def without_skin(outline):
    """The scene's wall boxes end on the wall's face; the stucco skin outside it is not part of them. The build makes
    the two corner pieces of the garage's street wall out to the stucco's face (0.065 ft further): such a piece is
    cut back to the street wall's outer face, which is the vehicle door's wall face in the schedule."""
    face = DOORS['D15']['wall'][1]
    zs = [p[1] for p in outline]
    if len(outline) == 4 and face + 1e-4 < max(zs) <= face + RV.V19_STUCCO + 1e-3 and min(zs) < face:
        return [[p[0], min(p[1], face)] for p in outline]
    return outline


def mitre_meets_wall(outline, shape, piece, walls):
    """True when the rectangle outline_shape() gives for a four-cornered piece may stand for the piece: every corner
    of the rectangle that is not a corner of the piece lies inside another wall piece, the wall its mitred end
    meets. Twentieth round: the two corner pieces of the wing's street end (4137, 4138) are cut by the outer faces
    of the bay's canted walls, which start there; the corner of their rectangles beyond that cut would stand out of
    the house, so they are written as prisms on their own outline."""
    _, (cx, cz), (sx, sz), rot = shape
    c, s = math.cos(rot), math.sin(rot)
    y = (piece['y'][0] + piece['y'][1]) / 2
    for dx, dz in ((-sx / 2, -sz / 2), (sx / 2, -sz / 2), (sx / 2, sz / 2), (-sx / 2, sz / 2)):
        x, z = cx + dx * c + dz * s, cz - dx * s + dz * c
        if min(math.hypot(x - q[0], z - q[1]) for q in outline) < 0.01:
            continue                            # a corner of the piece itself
        d = math.hypot(cx - x, cz - z)
        x, z = x + (cx - x) * 0.02 / d, z + (cz - z) * 0.02 / d      # just inside the rectangle's corner
        if not any(q is not piece and q['y'][0] - 1e-6 <= y <= q['y'][1] + 1e-6 and inside(q['outline'], x, z)
                   for q in walls):
            return False
    return True


def put_piece(o, piece, top=None, walls=None):
    """Give the scene object `o` the place of the built piece: a box (turned when the piece is), or a prism mesh.
    `top` replaces the piece's own top (under_recess). `walls`: the shell's wall pieces, for a wall piece with a
    mitred end (mitre_meets_wall)."""
    y0, y1 = piece['y'][0], (piece['y'][1] if top is None else top)
    outline = without_skin(piece['outline'])
    xs, zs = [p[0] for p in outline], [p[1] for p in outline]
    if not piece['prism']:
        # not an upright prism (a gable triangle, the wall over the kitchen window's arch): the piece's box, and in
        # it the built piece's own mesh when the shell file has it (every wall piece of that kind: the gable's apex
        # stands on the ridge and the wall over the arch begins on the arc, as built). A piece without one (a
        # sloped ceiling) keeps the object's own geometry in the piece's box.
        lo, hi = (min(xs), y0, min(zs)), (max(xs), y1, max(zs))
        o['p'] = [r4((lo[k] + hi[k]) / 2) for k in range(3)]
        o['s'] = [r4(hi[k] - lo[k]) for k in range(3)]
        o['rot'] = 0
        if piece.get('mesh'):
            o['shape'] = 'mesh'
            o['geometry'] = mesh_geometry(piece['mesh'], lo, hi)
            return 'built mesh'
        return 'kept shape'
    shape = outline_shape(outline)
    if shape[0] == 'box' and o.get('shape') == 'box' and (       # (a concept mesh, the bay's foundation, stays a mesh)
            walls is None or mitre_meets_wall(outline, shape, piece, walls)):
        _, (cx, cz), (sx, sz), rot = shape
        o['p'], o['s'], o['rot'] = [r4(cx), r4((y0 + y1) / 2), r4(cz)], [r4(sx), r4(y1 - y0), r4(sz)], rot
        return 'box'
    lo, hi = (min(xs), y0, min(zs)), (max(xs), y1, max(zs))
    o['shape'] = 'mesh'
    o['p'] = [r4((lo[k] + hi[k]) / 2) for k in range(3)]
    o['s'] = [r4(hi[k] - lo[k]) for k in range(3)]
    o['rot'] = 0
    o['geometry'] = prism_geometry(outline, lo, hi)
    return 'mesh'


def new_wall(piece, top=None, walls=None):
    """A wall piece the build made new, as a scene object. A piece that ends at the house floor or below it (the
    garage walls' feet, down to the garage floor) goes into the group 'base': the plan drawing shows walls from the
    floor up and would draw such a piece as a sill, across the doorway to the garage too."""
    o = dict({'name': piece['name'], 'p': [0, 0, 0], 's': [1, 1, 1]}, **WALL_LOOK, rot=0, **BOX_LOOK)
    put_piece(o, piece, top, walls)
    if piece['y'][1] <= 0.01:
        o['group'] = 'base'
    return o


def leaf_rect(leaf):
    """(x0, x1, z0, z1) of a leaf's plan rectangle."""
    (cx, cz), (ln, th), rot = leaf['c'], leaf['size'], leaf['rot']
    c, s = math.cos(rot), math.sin(rot)
    pts = [(cx + dx * c + dz * s, cz - dx * s + dz * c)
           for dx, dz in ((-ln / 2, -th / 2), (ln / 2, -th / 2), (ln / 2, th / 2), (-ln / 2, th / 2))]
    return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts))


def leaves_by_door(shell):
    """{(door id, panel number or None): leaf} of the built leaves and panels, told by where they stand: a hinged
    leaf by its staged rectangle of V19_DOORS, a bypass panel by its wall and its range along it."""
    out, left = {}, list(shell['leaves'])
    for did, d in DOORS.items():
        if d.get('staged'):
            for leaf in left:
                if all(abs(a - b) <= TOL for a, b in zip(leaf_rect(leaf), d['staged'])):
                    out[(did, None)] = leaf
                    left.remove(leaf)
                    break
            else:
                raise SystemExit('%s: no built leaf stands at %s\'s staged place %s (data/shell.json)'
                                 % (ROUND, did, d['staged']))
        for k, (_, (a, b)) in enumerate(d.get('panels') or ()):
            for leaf in left:
                x0, x1, z0, z1 = leaf_rect(leaf)
                lo, hi, c0, c1 = (x0, x1, z0, z1) if d['axis'] == 'x' else (z0, z1, x0, x1)
                if abs(lo - a) <= TOL and abs(hi - b) <= TOL and d['wall'][0] - TOL <= c0 and c1 <= d['wall'][1] + TOL:
                    out[(did, k)] = leaf
                    left.remove(leaf)
                    break
            else:
                raise SystemExit('%s: no built panel of %s stands at %.3f .. %.3f (data/shell.json)' % (ROUND, did, a, b))
    if left:
        raise SystemExit('%s: built leaves without a door of the schedule: %s' % (ROUND, [l['name'] for l in left]))
    return out


def put_leaf(o, leaf):
    y0, y1 = leaf['y']
    o['p'] = [r4(leaf['c'][0]), r4((y0 + y1) / 2), r4(leaf['c'][1])]
    o['s'] = [r4(leaf['size'][0]), r4(y1 - y0), r4(leaf['size'][1])]
    o['rot'] = leaf['rot'] or 0


def new_leaf(leaf):
    o = dict({'name': leaf['name'], 'p': [0, 0, 0], 's': [1, 1, 1]}, **LEAF_LOOK, rot=0, **BOX_LOOK)
    put_leaf(o, leaf)
    return o


# The concept's door leaves (group 'door'), by index: each takes the place of the leaf of the same door, or of a
# panel of the same closet (indices are fixed and the name is checked; a concept object keeps its name).
LEAF_SLOTS = {3159: ('Primary suite entrance door — south hinged, open inward', ('D09', None)),
              3306: ('Centered front entrance — oak door open inward', ('D01', None)),
              3319: ('Garage interior access — solid door open into garage', ('D02', None)),
              3344: ('Bedroom 4 revised 32 inch entry door open inward', ('D04', None)),
              3351: ('Bedroom 3 entry door open inward', ('D03', None)),
              3360: ('Ensuite 32 inch pocket door open', ('D05', None)),
              3367: ('Walk-in closet 32 inch pocket door open', ('D06', 0)),
              4049: ('Bedroom 4 bypass closet door 1', ('D16', 0)),
              4051: ('Bedroom 4 bypass closet door 2', ('D16', 1)),
              4123: ('Primary bathroom privacy door — shown open', ('D08', None))}
# Five of them hang on a door that is another kind of door now, and the concept's name says the old one: the
# Bedroom 3 bathroom's hinged leaf was "Ensuite 32 inch pocket door open", the Bedroom 3 closet's north panel
# "Walk-in closet 32 inch pocket door open", the walnut front door "... oak door open inward", the foyer / garage
# door, which swings into the foyer, "... solid door open into garage", and the primary bathroom's leaf, which hangs
# on the east jamb and opens into the bathroom, "Primary bathroom privacy door — shown open". Each takes the name
# of the built leaf IN PLACE, as the appended leaves of D17 and D18 did; its index does not change and the
# concept's name stays on the object as `name_was` (tools/render/extract_scene.py and a re-run find it by that).
LEAF_RENAMED = (3306, 3319, 3360, 3367, 4123)
GARAGE_DOOR = (1899, 'Garage — front / vehicle door')
# The objects the rounds before this one appended, in their order (indices 5361 to 5373 of the eighteenth round's
# scene): each keeps its place. A wall piece is found in the build by its name; a leaf by its door; one piece the
# build no longer has (the laundry closet's second leaf) stays as a removed object.
LEGACY = (('wall', 'Laundry closet west wall'), ('wall', 'Laundry closet south wall'),
          ('wall', 'Laundry closet door wall north return'), ('wall', 'Laundry closet door header'),
          ('leaf', ('D17', None)), ('gone', ('Laundry closet door leaf south (open)', 'door',
                                             'the laundry closet has one leaf (D17)')),
          ('wall', 'Primary closet east wall'), ('wall', 'Primary closet north wall door header'),
          ('wall', 'Primary closet north wall east of the door'), ('leaf', ('D18', None)),
          ('wall', 'Primary bath north wall east of the door'), ('wall', 'Primary bath east wall north extension'),
          ('wall', 'Primary bath linen niche head'))


# The objects the nineteenth round appended after those thirteen, in their order (indices 5374 to 5431 of that
# round's scene, release 2026-12-11a): each keeps its place, as the thirteen do. A wall piece is found in the build
# by its name, a leaf or a panel by its door. Twentieth round: three wall pieces of the nineteenth round's bay are
# not in the build any more (the bay stands on a new outline; the kit names the end of a cant after the way the
# cant runs, and no wall is left beside the bay). Each stays as a removed object where it stood, as the box of the
# piece it was: ('gone', (name, group, middle, size, why)). What a build makes new is appended after this list.
ROUND19 = (
    ('wall', 'Rear wall — north-west corner'), ('wall', 'Rear wall — north-east corner'),
    ('wall', 'Bedroom 2 south wall (west of D12)'), ('wall', 'Foyer west wall above 8 ft'),
    ('wall', 'Chimney breast'), ('wall', 'Garage wall base — north'),
    ('wall', 'Garage wall base — east, north of the side door'),
    ('wall', 'Garage wall base — east, south of the side door'), ('wall', 'Garage — east side (above D20)'),
    ('wall', 'Garage — east side (south of D20)'), ('wall', 'Garage front wall — east corner'),
    ('wall', 'Garage front wall — recess corner'), ('wall', 'Garage wall base — front, east of the vehicle door'),
    ('wall', 'Garage wall base — front, west of the vehicle door'),
    ('wall', 'Primary bathroom west wall — above the window'),
    ('wall', 'Primary bathroom west wall — south solid (above the shower niche)'),
    ('wall', 'Primary bathroom west wall — south solid (behind the shower niche)'),
    ('wall', 'Primary bathroom west wall — south solid (below the shower niche)'),
    ('wall', 'Primary bathroom west wall — south solid (south of the shower niche)'),
    ('wall', 'Entry wall band over the transom'), ('wall', 'Foyer front corner above 8 ft (east)'),
    ('wall', 'Foyer front corner above 8 ft (west)'),
    ('wall', 'Foyer corner infill (garage west wall / kitchen wall)'), ('wall', 'Wall stub at the refrigerator'),
    ('wall', 'Foyer east wall above 8 ft'),
    ('wall', 'Garage interior access — south wall (beside the entry recess)'), ('wall', 'Garage wall base — west'),
    ('wall', 'Foyer drop wall on the hall line (8 ft to 10 ft)'),
    ('wall', 'Laundry closet west wall (above the outlet box)'),
    ('wall', 'Laundry closet west wall (behind the outlet box)'),
    ('wall', 'Laundry closet west wall (below the outlet box)'),
    ('wall', 'Laundry closet west wall (north of the outlet box)'),
    ('wall', 'Bedroom 4 service wall (back of the shower niche)'),
    ('wall', 'Bedroom 4 service wall — west solid (above the shower niche)'),
    ('wall', 'Bedroom 4 service wall — west solid (below the shower niche)'),
    ('wall', 'Bedroom 4 service wall — west solid (east of the shower niche)'),
    ('wall', 'Bedroom 3 bay east canted wall'), ('wall', 'Bedroom 3 bay east canted wall (above W09 east)'),
    ('wall', 'Bedroom 3 bay east canted wall (below W09 east)'),
    ('gone', ('Bedroom 3 bay east canted wall (south-west of W09 east)', 'walls', (10.8141, 4.0, 54.2801),
              (0.3182, 8.0, 0.4502),
              'the bay stands on a new outline; the east cant\'s end at the front is the new piece "Bedroom 3 bay east '
              'canted wall (west of W09 east)"')),
    ('wall', 'Bedroom 3 bay front wall'), ('wall', 'Bedroom 3 bay front wall (above W09)'),
    ('wall', 'Bedroom 3 bay front wall (below W09)'), ('wall', 'Bedroom 3 bay front wall (east of W09)'),
    ('wall', 'Bedroom 3 bay west canted wall'), ('wall', 'Bedroom 3 bay west canted wall (above W09 west)'),
    ('wall', 'Bedroom 3 bay west canted wall (below W09 west)'),
    ('gone', ('Bedroom 3 bay west canted wall (south-east of W09 west)', 'walls', (4.4959, 4.0, 54.2801),
              (0.3182, 8.0, 0.4502),
              'the bay stands on a new outline; the west cant\'s end at the front is the new piece "Bedroom 3 bay west '
              'canted wall (east of W09 west)"')),
    ('gone', ('Bedroom 3 front wall beside bay (corner at the entry recess)', 'walls', (15.31, 4.0, 52.3925),
              (0.45, 8.0, 0.225),
              'no wall stands beside the bay any more; the wing\'s corner at the entry recess is the piece 4138')),
    ('wall', 'Kitchen east wall over the arch of W08'),
    ('wall', 'Kitchen wall below arched window (under the frame of W08)'), ('leaf', ('D06', 1)),
    ('leaf', ('D07', None)), ('leaf', ('D12', None)), ('leaf', ('D13', 0)), ('leaf', ('D13', 1)),
    ('leaf', ('D14', None)), ('leaf', ('D20', None)),
)


def mark_removed(o, why, rnd=ROUND):
    if o.get('group') != 'removed':
        o['group_was'], o['group'] = o['group'], 'removed'
    o['removed'] = '%s: %s' % (rnd, why)


def restore(o):
    """A re-run: an object marked removed counts with its old group again until the round decides anew."""
    if o.get('group') == 'removed' and 'group_was' in o:
        o['group'] = o.pop('group_was')
        o.pop('removed', None)


def scene_objects(objs, concept_names, shell):
    """Bring the scene's boxes in line with the built shell (see the module's head). Returns a report dict."""
    n0 = len(concept_names)
    for o in objs[:n0]:                         # a re-run: a leaf renamed in place has its concept name again
        if 'name_was' in o:
            o['name'] = o.pop('name_was')
    if len(objs) < n0 or any(o.get('name') != nm for o, nm in zip(objs, concept_names)):
        raise SystemExit('%s: scene.json does not begin with the concept\'s %d objects' % (ROUND, n0))
    del objs[n0:]                               # what earlier runs appended is written again below, in one order
    for o in objs:
        restore(o)
    built = set(shell['indices'])
    own = {}
    for key in ('walls', 'base', 'slabs'):
        for p in shell[key]:
            if p['own']:
                if p['index'] in own:
                    raise SystemExit('%s: two built pieces carry the index %d' % (ROUND, p['index']))
                own[p['index']] = p
    copies = [p for p in shell['walls'] if not p['own']]
    names = [p['name'] for p in copies]
    if len(set(names)) != len(names) or [p for p in shell['base'] if not p['own']]:
        raise SystemExit('%s: the build\'s wall copies do not have one name each, or a foundation was copied' % ROUND)
    leaves = leaves_by_door(shell)
    rep = {'in place': [], 'removed': [], 'leaves': [], 'slabs': [], 'appended': [], 'mesh': [], 'built mesh': [],
           'recess': [], 'renamed': [], 'gone': [], 'new': []}

    def top_of(p):
        """The wall's top over a piece below a recess (None for every other piece)."""
        if not p['prism'] or p['y'][0] > 0.01 or p['y'][1] > RV.V19_CEILING - 0.01:
            return None
        top = under_recess(p, shell['walls'])
        if top > p['y'][1] + 0.005:
            rep['recess'].append(p['name'])
            return top
        return None
    for i, o in enumerate(objs):
        g = o['group']
        piece = own.get(i)
        if g in ('walls', 'base'):
            if piece:
                how = put_piece(o, piece, top_of(piece) if g == 'walls' else None,
                                shell['walls'] if g == 'walls' else None)
                if how in ('mesh', 'built mesh'):
                    rep[how].append(i)
                rep['in place'].append(i)
            elif i in built:
                raise SystemExit('%s: scene object %d %r has copies in the build but no piece of its own'
                                 % (ROUND, i, o['name']))
            else:
                mark_removed(o, 'the built model has no such piece')
                rep['removed'].append(i)
        elif g in ('floor', 'ceiling') and piece and piece['prism'] and o.get('shape') == 'box':
            shape = outline_shape(piece['outline'])
            if shape[0] == 'box' and shape[3] == 0:     # (the oak slabs the warp sheared stay as the relaid plan has them)
                put_piece(o, piece)
                rep['slabs'].append(i)
        elif g == 'door':
            if i not in LEAF_SLOTS or o['name'] != LEAF_SLOTS[i][0]:
                raise SystemExit('%s: scene object %d %r is a door leaf without a place in LEAF_SLOTS'
                                 % (ROUND, i, o['name']))
            leaf = leaves.pop(LEAF_SLOTS[i][1])
            put_leaf(o, leaf)
            if i in LEAF_RENAMED:
                o['name_was'], o['name'] = o['name'], leaf['name']
                rep['renamed'].append(i)
            rep['leaves'].append(i)
        elif g == 'garageDoor':
            if (i, o['name']) != GARAGE_DOOR or not shell.get('garage_door'):
                raise SystemExit('%s: scene object %d %r is not the vehicle door, or the build has none' % (ROUND, i, o['name']))
            x0, x1, y0, y1, z0, z1 = shell['garage_door']
            o['p'], o['s'], o['rot'] = [r4((x0 + x1) / 2), r4((y0 + y1) / 2), r4((z0 + z1) / 2)], \
                [r4(x1 - x0), r4(y1 - y0), r4(z1 - z0)], 0
            rep['leaves'].append(i)
    by_name = {p['name']: p for p in copies}
    for kind, what in LEGACY:
        if kind == 'wall':
            if what not in by_name:
                raise SystemExit('%s: the build has no wall piece %r any more (LEGACY)' % (ROUND, what))
            piece = by_name.pop(what)
            objs.append(new_wall(piece, top_of(piece), shell['walls']))
        elif kind == 'leaf':
            objs.append(new_leaf(leaves.pop(what)))
        else:
            name, group, why = what
            d17 = DOORS['D17']                  # where it hung: at the laundry closet's door
            o = dict({'name': name, 'p': [r4(d17['c']), 3.31, r4(sum(d17['cut']) / 2)], 's': [0.1, 6.58, 0.1]},
                     **LEAF_LOOK, rot=0, **BOX_LOOK)
            o['group'] = group
            mark_removed(o, why)
            objs.append(o)
        rep['appended'].append(len(objs) - 1)
    for kind, what in ROUND19:                  # twentieth round: what the nineteenth round appended, at its place
        if kind == 'wall':
            if what not in by_name:
                raise SystemExit('%s: the build has no wall piece %r any more (ROUND19)' % (ROUND_20, what))
            piece = by_name.pop(what)
            o = new_wall(piece, top_of(piece), shell['walls'])
            objs.append(o)
            if o['shape'] == 'mesh':
                rep['mesh' if piece['prism'] else 'built mesh'].append(len(objs) - 1)
        elif kind == 'leaf':
            if what not in leaves:
                raise SystemExit('%s: the build has no leaf or panel of %s any more (ROUND19)' % (ROUND_20, what))
            objs.append(new_leaf(leaves.pop(what)))
        else:
            name, group, middle, size, why = what
            if name in by_name:
                raise SystemExit('%s: the build has the wall piece %r, which ROUND19 lists as gone' % (ROUND_20, name))
            o = dict({'name': name, 'p': list(middle), 's': list(size)}, **WALL_LOOK, rot=0, **BOX_LOOK)
            o['group'] = group
            mark_removed(o, why, ROUND_20)
            objs.append(o)
            rep['gone'].append(len(objs) - 1)
        rep['appended'].append(len(objs) - 1)
    for p in copies:                            # the build's order: by the index of the piece it was copied from
        if p['name'] in by_name:
            o = new_wall(p, top_of(p), shell['walls'])
            objs.append(o)
            rep['appended'].append(len(objs) - 1)
            rep['new'].append(len(objs) - 1)
            if o['shape'] == 'mesh':
                rep['mesh' if p['prism'] else 'built mesh'].append(len(objs) - 1)
    for key in sorted(leaves, key=lambda k: (k[0], k[1] or 0)):
        objs.append(new_leaf(leaves[key]))
        rep['appended'].append(len(objs) - 1)
        rep['new'].append(len(objs) - 1)
    seen = {}
    for i, o in list(enumerate(objs[n0:], n0)) + [(i, objs[i]) for i in rep['renamed']]:
        if o['name'] in seen:
            raise SystemExit('%s: two scene objects of the round are called %r (%d and %d)'
                             % (ROUND, o['name'], seen[o['name']], i))
        seen[o['name']] = i
    return rep


# ================================================================================================ room regions
def regions(cls):
    """Room regions of scene_classification.json (meta.rooms; place_sweeps.py and tools/web/build_site_data.py read
    them; a point belongs to the smallest rectangle that holds it). A room of the table takes its inside faces; the
    open spaces keep the lines that divide the great room and take its faces. Returns {key: bounds}."""
    rooms_ = cls['meta']['rooms']

    def rect(key):
        return [r4(v) for v in ROOMS[key]['x'] + ROOMS[key]['z']]
    table = {'primary': ('primary_bedroom', ['P0']), 'primary_dressing': ('walk_in_closet', ['C0']),
             'entry_nook': ('vestibule', ['S0']), 'ensuite': ('primary_bath', ['A0']),
             'shared_bath': ('shared_bath', ['A1']), 'bed2': ('bedroom2', ['B2']),
             'bed2_closet': ('bedroom2_closet', ['B2']), 'bed4': ('bedroom4', ['B4']),
             'bed4_closet': ('bed4_closet', ['B4']), 'suite3_bath': ('bed3_bath', ['A3']),
             'suite3_wic': ('bed3_closet', ['B3']), 'bed3': ('bedroom3', ['B3']), 'bed3_bay': ('bay', ['B3']),
             'front_hall': ('foyer', ['E0', 'H1', 'GA']), 'garage': ('garage', ['G0']),
             'porch': ('entry_recess', ['E0'])}
    for key in ('kitchen', 'dining', 'living', 'common_hall'):
        if len((rooms_.get(key) or {}).get('bounds_ft_x0x1z0z1') or []) != 4:
            raise SystemExit('scene_classification.json has no region %r with bounds' % key)
    great, hall, leg = ROOMS['great_room'], ROOMS['hall'], ROOMS['hall_leg']
    stub = WALLS['fridge_stub']['box'][1]
    cut_ld, cut_dk = rooms_['living']['bounds_ft_x0x1z0z1'][3], rooms_['dining']['bounds_ft_x0x1z0z1'][3]
    hall_z1 = r4(ROOMS['foyer']['z'][0])        # the hall's run south ends where the foyer's rectangle begins
    out = {}
    def source(rk):
        # a room of the schedule: "audit M.." first, by which tools/web/build_site_data.py gives the room the
        # region's key as its id on the page (primary, bed2, ensuite, front_hall, ...)
        tag = ROOMS[rk]['id']
        return ('audit %s; ' % tag if tag else '') + 'bl/revision_spec.py V19_ROOMS[%r]' % rk
    for key, v in list(rooms_.items()):
        if key in table:
            rk, nodes = table[key]
            v.update(nodes=nodes, bounds_ft_x0x1z0z1=rect(rk), source=source(rk))
    extra = {
        'living': [r4(great['x'][0]), r4(great['x'][1]), r4(great['z'][0]), cut_ld],
        'dining': [r4(great['x'][0]), r4(great['x'][1]), cut_ld, cut_dk],
        # the kitchen ends at the east face of the wall stub beside the refrigerator
        'kitchen': [r4(stub), r4(great['x'][1]), cut_dk, r4(great['z'][1])],
        # the hall with its leg in front of Bedroom 2's door, and its run south to the foyer
        'common_hall': [r4(hall['x'][0]), r4(hall['x'][1]), r4(leg['z'][0]), hall_z1],
    }
    for key, b in extra.items():
        rooms_[key]['bounds_ft_x0x1z0z1'] = b
        rooms_[key]['source'] = 'bl/revision_spec.py V19_ROOMS (great_room, hall, hall_leg); open-plan lines as relaid'
    after = {'primary_dressing': 'entry_nook', 'bed2': 'bed2_closet'}     # regions the concept does not have
    ordered = {}
    for key, v in rooms_.items():
        ordered[key] = v
        new = after.get(key)
        if new and new not in rooms_:
            rk, nodes = table[new]
            ordered[new] = {'nodes': nodes, 'bounds_ft_x0x1z0z1': rect(rk), 'source': source(rk)}
    missing = [k for k in table if k not in ordered]
    if missing:
        raise SystemExit('%s: scene_classification.json has no place for the regions %s' % (ROUND, missing))
    cls['meta']['rooms'] = rooms_ = ordered
    rooms_['common_hall']['nodes'] = ['H2', 'H3']
    for key, v in rooms_.items():
        out[key] = list(v['bounds_ft_x0x1z0z1'])
    return out


# ================================================================================================ the change lists
def changes():
    """The nineteenth round's own list, in that round's words and numbers. Twentieth round: the tables hold another
    bay now, so what this list says of the bay is quoted from NINETEENTH; every other number it reads is one the
    twentieth round did not change. The foyer roof's hipped end and the bay's flat top were words already."""
    d, w, s = DOORS, WINDOWS, SKY
    clo, ves = ROOMS['walk_in_closet'], ROOMS['vestibule']
    hall, leg, clo2 = ROOMS['hall'], ROOMS['hall_leg'], ROOMS['bedroom2_closet']
    b4, b3, m10 = ROOMS['bedroom4'], ROOMS['bedroom3'], ROOMS['bed3_closet']
    foyer, lau = ROOMS['foyer'], ROOMS['laundry']
    vz0, vz1 = RV.V19_BATH_VANITY[2:]
    sx0, sx1, sz0, sz1 = RV.V19_BATH_SHOWER
    b3x0, b3x1, b3z0, b3z1 = RV.V19_BED3_BATH_VANITY
    shx0, shx1 = RV.V19_BED3_BATH_SHOWER[:2]
    floors = {name: (y, r) for name, y, r in RV.V19_FLOORS}
    _, step = floors['garage step']
    _, lprim = floors['rear landing, primary']
    _, lliv = floors['rear landing, living']
    _, porch = floors['porch slab']
    stub, breast = WALLS['fridge_stub']['box'], WALLS['chimney_breast']['box']

    def size(r):
        return f'{fi(r["x"][1] - r["x"][0])} x {fi(r["z"][1] - r["z"][0])}'

    def unit(k):
        return f'{fi(s[k]["frame"][1] - s[k]["frame"][0])} x {fi(s[k]["frame"][3] - s[k]["frame"][2])}'

    def span(row, key='range'):
        return fi(row[key][1] - row[key][0])
    low = inch(-L['garage'])
    return [
        'The whole house rebuilt on the architect\'s new set (sizes/latestDesign.pdf, HW Architecture, 08 DEC 2026: '
        'site and roof plan A2.0, floor plan A2.1, elevations A3.0 and the perspective of the front): "can you '
        'update the model and the design based on that design layout exactly?". Asked what wins where the set '
        'differs from earlier requests, the owner chose "The PDF everywhere". Every room has the size the floor '
        'plan gives, and every door, window, skylight, fixture and piece of furniture the set draws stands where it '
        'is drawn. What the set does not draw stays: finishes, the stacked stone wall, lights, art and plants',
        f'Primary suite: the walk-in closet is {size(clo)} and is entered through a hinged door ({span(d["D18"], "cut")} '
        'wide) in the bedroom\'s south wall, which swings into the closet; the pocket door, the drawer tower and '
        f'the open shelves are gone. The vestibule is {fi(ves["x"][1] - ves["x"][0])} wide, without the attic hatch, '
        'with a tall mirror on its west wall. The suite door from the hall swings into the vestibule (it swung out '
        f'into the hall). The rear sliding door is a {span(w["W01"])} x {fi(w["W01"]["y"][1])} unit of two panels, '
        'and the two west windows keep their place and size',
        'Primary bathroom, laid out as the floor plan draws it, which is the twelfth round\'s arrangement: the '
        f'{fi(vz1 - vz0)} double vanity on the east wall, with the stacked stone and the beam on that wall; the toilet '
        'on the north wall; the tub in the north-west corner under the window; the shower, '
        f'{fi(sx1 - sx0)} x {fi(sz1 - sz0)}, in the south-west corner behind frameless glass with a hinged glass '
        'door. The room\'s door hangs on its east jamb and swings into the bathroom. The window is a '
        f'{span(w["W13"])} x {fi(w["W13"]["y"][1] - w["W13"]["y"][0])} casement above a {fi(w["W13"]["y"][0])} sill, '
        f'all in satin obscure glass; the skylight is {unit("W20")}, over the tub. The open linen niche is a closed '
        'linen cabinet. The toilet is a floor-standing toilet with a tank again. Of the eighteenth round\'s nine '
        'refinements five stay in a fitting place (the paper holder, a towel rail on the south wall, the light in '
        'the shower niche, the exhaust grille over the shower, the outlet in the marble upstand) and four end with '
        'the layout they belonged to (the ledge with the wall-hung bowl, the frosted lower lites, the stay of the '
        'shower glass, the slot drain)',
        f'Bedroom 2: its south wall runs the room\'s full width. The door is a hinged door ({span(d["D12"], "cut")}) at '
        f'the west end of that wall, opening from a leg of the hall {fi(leg["x"][1] - leg["x"][0])} wide, and the '
        f'closet, {size(clo2)}, lies behind two sliding panels of {fi(d["D13"]["leaf"][0])}. The rear window is '
        f'{span(w["W02"])} wide from a {fi(w["W02"]["y"][0])} sill to a {fi(w["W02"]["y"][1])} head, two casements '
        'over two fixed lites. The bench at the foot of the bed is gone',
        f'Hall and shared bathroom: the hall is {fi(hall["z"][1] - hall["z"][0])} wide; the shared bathroom has a '
        f'hinged door ({span(d["D07"], "cut")}) that swings into it, where it had an open doorway, and its basin '
        'cabinet stands on the west wall',
        f'Living room: the rear wall has a blank white door ({fi(d["D14"]["leaf"][0])} x {fi(d["D14"]["leaf"][1])}) '
        f'to the landing and two fixed lites ({span(w["W03"])} wide, head {fi(w["W03"]["y"][1])}) over white slatted '
        'panels, where it had a glazed door and glass to 7\'-6". The east wall has one high sliding window '
        f'({span(w["W05"])} x {fi(w["W05"]["y"][1] - w["W05"]["y"][0])}, sill {fi(w["W05"]["y"][0])}) in place of two '
        f'tall windows, and a chimney breast {fi(breast[5] - breast[4])} wide and {inch(breast[1] - breast[0])} in '
        'deep, plain and painted like the wall. The sofa, the armchair, one side table with the lamp and the '
        'television stand as the plan draws them; the media console and the second side table are gone',
        f'Dining area and kitchen: a full-height fixed window ({span(w["W07"])} x {fi(w["W07"]["y"][1])}) on the east '
        f'wall and a skylight {unit("W21")} over the dining area, where the skylight was 6\'-0" x 4\'-0". The dining '
        'table stands between the living room and the island. The island is 8\'-0" x 4\'-0" with four stools on the '
        'dining side; a 36 in range replaces the cooktop and the wall oven is gone; the counters are '
        f'2\'-0" deep. A short wall, {inch(stub[1] - stub[0])} in thick and {fi(stub[5] - stub[4])} long, stands '
        f'west of the refrigerator. The kitchen window is {span(w["W08"])} wide with an arched head, its crown at '
        f'{fi(w["W08"]["arch"]["crown"])}, over a {fi(w["W08"]["y"][0])} sill',
        f'Bedroom 4, the plan\'s office: {size(b4)} (it was 8\'-0" deep), with a desk and a chair and no bed. The '
        f'window is {span(w["W12"])} wide from a {fi(w["W12"]["y"][0])} sill to a {fi(w["W12"]["y"][1])} head, two '
        'casements over a fixed lite. Its closet lies behind two sliding panels',
        f'Laundry closet: {fi(lau["z"][1] - lau["z"][0])} x {fi(lau["x"][1] - lau["x"][0])} clear behind one hinged '
        f'door ({span(d["D17"], "cut")}), shown open {d["D17"]["deg"]:g} degrees; it had a pair of narrow doors',
        f'Bedroom 3 bathroom, laid out as the floor plan draws it: the shower over the west {fi(shx1 - shx0)}, the '
        f'toilet on the north wall, the {fi(b3x1 - b3x0)} x {fi(b3z1 - b3z0)} vanity in the north-east corner, and a '
        f'hinged door ({span(d["D05"], "cut")}) at the east end of the south wall, where it had a pocket door. The '
        f'window is {span(w["W11"])} wide from a {fi(w["W11"]["y"][0])} sill to a {fi(w["W11"]["y"][1])} head, in '
        'satin obscure glass. With the door open the toilet is seen from the bedroom again: this undoes the '
        'sixteenth round, as the plan draws it',
        f'Bedroom 3: {size(b3)} (it was 11\'-0" deep). The bay has a mouth of {fi(NINETEENTH["bay_mouth"])} and '
        f'projects {fi(NINETEENTH["bay_depth"])}; its windows run from a {fi(w["W09"]["y"][0])} sill to a '
        f'{fi(w["W09"]["y"][1])} head, a fixed centre unit {fi(NINETEENTH["bay_centre"])} wide between two casements, '
        'with a window '
        'seat across the mouth; it was glazed to the floor. The west window is closed, the desk and the chair are '
        f'gone, and the closet is a reach-in closet {fi(m10["z"][1] - m10["z"][0])} deep behind two sliding panels',
        f'Foyer: {fi(foyer["z"][1] - foyer["z"][0])} long (it was 18\'-6"), with a flat ceiling at '
        f'{fi(RV.V19_FOYER_CEILING)} and two skylights of {unit("W22")}, one on each side of the roof\'s ridge. The '
        f'front door is {fi(d["D01"]["leaf"][0])} x {fi(d["D01"]["leaf"][1])} with a sidelite on its west side and a '
        f'transom above. The door to the garage ({span(d["D02"], "cut")}) stands further north and swings into the '
        f'foyer; it is shown folded back {d["D02"]["deg"]:g} degrees along the wall, so that the foyer stays open to '
        'the eye',
        f'Entry: an open recess {fi16(porch[1] - porch[0])} wide between the wing and the garage, without the '
        f'canopy and its two piers. Its slab lies {inch(-L["porch"])} in below the floor, and a concrete landing in '
        'front of it joins the driveway; the paver walk to the street and its two steps are gone',
        f'Garage: the floor lies {low} in below the house floor, with a step of {fi(step[1] - step[0])} x '
        f'{fi(step[3] - step[2])} at the foyer door. A side door ({fi(d["D20"]["leaf"][0])} x '
        f'{fi(d["D20"]["leaf"][1])}) is in the east wall, a tank water heater stands in the north-east corner, and '
        f'the vehicle door fills a {span(d["D15"], "cut")} x {fi(d["D15"]["y"][1] - d["D15"]["y"][0])} opening in '
        '3 x 4 flat cedar panels without glass',
        f'Roof: charcoal shingles on planes of {ROOF.P * 12:g} in 12, the main ridge at {roof_height(ROOF.MAIN_Y)}, '
        f'the garage\'s at {roof_height(ROOF.GAR_Y)}, the wing\'s at {fi(ROOF.WING_Y)}; a raised roof over the foyer, '
        f'hipped at the street end, with its ridge at {fi(ROOF.ENTRY_Y)}; eaves of {fi(ROOF.OVH)}; four skylights; a '
        'painted '
        f'brick chimney on the east wall to {fi(ROOF.CH_TOP)}; a flat top over the bay. No gutters, as the set '
        'draws none',
        f'Ground and landings: the ground lies {inch(-L["grade_street"])} in below the floor at the street and '
        f'{fi(-L["grade_rear"])} at the rear. The two rear landings are {fi(lprim[1] - lprim[0])} x '
        f'{fi(lprim[3] - lprim[2])} (primary bedroom) and {fi(lliv[1] - lliv[0])} x {fi(lliv[3] - lliv[2])} '
        f'(living room), {inch(-L["landing"])} in below the floor, in their ipe boards, without steps',
        'Windows: grid bars only where the elevations draw them, in the kitchen window\'s two sashes '
        f'({WINDOW_GRIDS["W08"][0][0]} lites wide x {WINDOW_GRIDS["W08"][0][1]} high each) and in the bay\'s centre '
        f'unit ({WINDOW_GRIDS["W09"][0][0]} x {WINDOW_GRIDS["W09"][0][1]}); every other window is plain glass in a '
        'white frame. This undoes the grid bars of the seventh round',
        'Doors: every leaf hangs on the jamb the plan draws and is shown open at the drawn angle; the garage door of '
        'the foyer is the one exception. Three doors that slid into the wall are hinged now (the walk-in closet\'s, '
        'the Bedroom 3 bathroom\'s) or are sliding panels (the Bedroom 3 closet\'s)',
        'Left as built, on purpose: the thickness of the walls that did not move (the set draws every wall 5 in); '
        'the house\'s place on the lot, the fences, the planting and the driveway; the shared bathroom\'s wall-hung '
        'toilet. Five of the set\'s dimension strings are missed by more than 1/8 in, because the rooms beside them '
        'hold theirs: the living room\'s west wall, the foyer\'s width, the entry recess\'s width and depth, and the '
        'bay\'s outside front',
    ]


# What the nineteenth round made of entries of the earlier rounds: {round number: {entry number: sentence}}. The
# entry keeps its own words and numbers (they are generated from the eighteenth round's frozen rows,
# tools/render/data/round18/measurements.json, and from constants of bl/revision_spec.py that no round changed) and
# ends with this sentence. An entry that is still true as it stands has no sentence.
_BATH = ('Superseded by the nineteenth round, which lays the bathroom out as the architect\'s floor plan A2.1 draws '
         'it: the vanity on the east wall, the toilet on the north wall, the tub in the north-west corner under the '
         'window, the shower in the south-west corner')
_SUITE = ('Superseded by the nineteenth round: the suite follows the architect\'s floor plan A2.1 (a closet of 6\'-0" x '
          '5\'-0" with a hinged door from the bedroom, a vestibule 4\'-8" wide, the suite door swinging into it)')
AFTER = {
    1: {0: 'Still so in the nineteenth round, which makes the room the plan\'s office, 7\'-6" deep',
        1: 'Superseded by the nineteenth round: the bay has sills at 2\'-0" and a window seat again, as the '
           'architect\'s set draws it',
        2: 'Nineteenth round: the foyer has two skylights again, one on each side of the ridge of its raised roof',
        3: 'Nineteenth round: the sliding door is the set\'s 6068 unit, 6\'-4" x 6\'-10"',
        4: 'Superseded by the nineteenth round: the window runs from a 1\'-0" sill to a 7\'-0" head',
        5: 'Nineteenth round: the bathroom\'s window is a 3\'-0" x 5\'-0" casement in obscure glass above a 2\'-0" sill',
        6: 'The nineteenth round has no kitchen skylight either',
        7: 'Superseded by the nineteenth round: the table stands between the living room and the island, and the '
           'island has four stools'},
    2: {0: 'Nineteenth round: the room\'s skylight is 1\'-10" x 2\'-6", over the tub',
        1: 'Nineteenth round: the wall stays on that line; the foyer is 17\'-6" long, the covered porch is an open '
           'recess, and the front door stands in a frame with a sidelite',
        2: 'Superseded by the nineteenth round: the landing is 4\'-6" x 3\'-0", at the living room\'s rear door'},
    3: {0: 'Superseded by the nineteenth round: Bedroom 2\'s window runs from a 1\'-0" sill to a 7\'-0" head',
        1: 'Superseded by the nineteenth round: the room is the plan\'s office and has no bed',
        2: 'Nineteenth round: the garage door has 3 x 4 flat cedar panels without glass, and the kitchen window is '
           'arched'},
    4: {},
    5: {0: 'Superseded in part by the nineteenth round: the closet stays in that corner, 3\'-0" x 3\'-0" clear behind '
           'one hinged door of 2\'-4"',
        1: 'Superseded by the nineteenth round: the room is 14\'-10 3/8" x 7\'-6" overall, an office with a desk and '
           'a chair',
        2: 'Superseded by the nineteenth round: the table stands between the living room and the island',
        3: 'Superseded by the nineteenth round: a 36 in range replaces the cooktop, the wall oven is gone, and a '
           'short wall stands west of the refrigerator'},
    6: {0: 'Superseded by the nineteenth round: the window runs from a 2\'-0" sill to a 7\'-0" head, one casement in '
           'obscure glass without grid bars',
        1: _SUITE, 2: _SUITE,
        3: 'Still so in the nineteenth round; the rear sliding door is the set\'s 6068 unit',
        4: _BATH,
        5: 'Nineteenth round: the stone and the beam are on the east wall, the vanity\'s wall'},
    7: {0: 'Superseded in part by the nineteenth round: the refrigerator stays; the tall unit beside it keeps its '
           'microwave, the wall oven is gone and a 36 in range has the oven',
        1: 'Superseded by the nineteenth round: the frames stay white, and grid bars remain only where the '
           'elevations draw them, in the kitchen window\'s two sashes and in the bay\'s centre unit',
        2: 'Nineteenth round: still so; the stone wall is the east wall',
        3: 'Superseded in part by the nineteenth round: a plain chimney breast stands on that wall, the sofa has one '
           'side table with one lamp, the armchair stands to the north-east and the television has no console under '
           'it',
        4: 'Nineteenth round: the rear glass is smaller and the living room\'s rear door is a blank leaf',
        5: 'Superseded by the nineteenth round, which builds the exterior the architect\'s set draws'},
    8: {},
    9: {0: _SUITE,
        1: 'Still so in the nineteenth round, without the grid bars',
        2: _SUITE, 3: _SUITE, 4: _BATH,
        5: 'Nineteenth round: a 3\'-0" x 5\'-0" casement over the tub, and a skylight 1\'-10" x 2\'-6"',
        6: 'Nineteenth round: its place is a closed linen cabinet of the primary bathroom'},
    10: {0: _SUITE, 1: _SUITE, 2: _SUITE,
         3: 'Superseded by the nineteenth round: the door swings into the vestibule and stands open along the '
            'bathroom wall',
         4: _BATH,
         5: 'Superseded by the nineteenth round: the niche is a linen cabinet behind a flush white front',
         6: 'Superseded by the nineteenth round: a 3\'-0" x 5\'-0" casement in obscure glass above a 2\'-0" sill, '
            'over the tub',
         7: 'Superseded by the nineteenth round: four skylights as the set draws them, 1\'-10" x 2\'-6" over the '
            'primary bathroom\'s tub, 3\'-10" square over the dining area and two of 1\'-10" x 3\'-10" in the foyer'},
    11: {0: _BATH, 1: _BATH, 2: _BATH, 3: _BATH, 4: _BATH},
    12: {0: 'The nineteenth round returns to this arrangement, with the sizes and places the architect\'s floor plan '
            'gives',
         1: 'Nineteenth round: the vanity, the stone and the beam are on the east wall again, the vanity being the '
            'fifteenth round\'s painted cabinet',
         2: 'Nineteenth round: the toilet is on the north wall again, a floor-standing toilet with a tank',
         3: 'Nineteenth round: the tub stands in the north-west corner under the window and the skylight again',
         4: 'Nineteenth round: the shower is in the south-west corner again, 3\'-0" x 4\'-0", its glass door in the '
            'east side',
         5: 'Nineteenth round: one ceiling light is over the shower and the exhaust grille over the shower'},
    13: {0: 'The nineteenth round lays the bathroom out as the architect\'s floor plan draws it'},
    14: {0: 'Superseded in part by the nineteenth round: the door stays in that wall and is a hinged door that '
            'swings into the closet',
         1: 'Nineteenth round: the wall stays plain, with a tall mirror on the vestibule side; the bathroom\'s door '
            'swings into the bathroom',
         2: 'Superseded by the nineteenth round: the drawer tower and the open shelves are gone'},
    15: {0: 'Nineteenth round: the cabinet stands on the east wall again, as in this round',
         3: 'Nineteenth round: the cabinet, the stone, the beam, the mirrors and the lamps are on the east wall '
            'again'},
    16: {0: 'Superseded by the nineteenth round: the bathroom is laid out as the architect\'s floor plan draws it, '
            'the vanity in the north-east corner and the toilet on the north wall beside it, and the open door '
            'shows the toilet from the bedroom again',
         1: 'Superseded by the nineteenth round: a floor-standing toilet on the north wall',
         2: 'Superseded by the nineteenth round: a hinged door of 2\'-4" at the east end of the wall',
         3: 'Nineteenth round: the room keeps its size and stands about 5 in further north, with the plan\'s '
            'rooms'},
    17: {0: _BATH, 1: _BATH, 2: _BATH, 3: _BATH,
         4: 'Nineteenth round: the room keeps its size; its door, window, skylight and fixtures follow the '
            'architect\'s floor plan'},
    18: {0: 'Superseded in part by the nineteenth round, which lays the room out as the architect\'s floor plan draws '
            'it: five of the nine stay in a fitting place and four end with the layout',
         1: 'Superseded by the nineteenth round: a floor-standing toilet with a tank on the north wall; the paper '
            'holder hangs beside it',
         2: 'Superseded by the nineteenth round: the window is one casement in obscure glass, and the towel rail '
            'hangs on the south wall between the shower and the vanity',
         3: 'Superseded in part by the nineteenth round: the niche light and the grille over the shower stay; the '
            'shower has a glass door and a drain in the middle of its floor',
         4: 'Still so in the nineteenth round, on the vanity\'s east wall'},
}


def reword(lists, after=None):
    """Append AFTER's sentences to the earlier rounds' lists ({key: {'date', 'changes'}}), in place. Stops when a
    sentence names an entry a list does not have. `after`: another round's sentences in AFTER's form (the
    twentieth round's, after_20())."""
    for rnd, notes in (AFTER if after is None else after).items():
        key = 'owner_changes' if rnd == 1 else 'owner_changes_%d' % rnd
        entries = lists[key]['changes']
        for k, words in notes.items():
            if k >= len(entries):
                raise SystemExit('%s: AFTER names entry %d of %s, which has %d' % (ROUND, k, key, len(entries)))
            entries[k] = entries[k].rstrip('. ') + '. ' + words
    return lists


# ================================================================================================ twentieth round
def _bay_now():
    """The bay as the tables have it (twentieth round): mouth, depth, the centre unit's width, a casement's width
    along its cant, the units' height, sill and head, the centre unit's grid."""
    w9, bay = WINDOWS['W09'], ROOMS['bay']
    (px, pz), (qx, qz) = w9['cants']['west']['opening']
    (ex, ez), (fx, fz) = w9['cants']['east']['opening']
    west, east = math.hypot(qx - px, qz - pz), math.hypot(fx - ex, fz - ez)
    if abs(west - east) > 0.002:
        raise SystemExit('%s: the bay\'s two casements are not one size (V19_WINDOWS[\'W09\'])' % ROUND_20)
    return {'mouth': bay['x'][1] - bay['x'][0], 'depth': bay['z'][1] - bay['z'][0],
            'centre': w9['range'][1] - w9['range'][0], 'casement': west, 'height': w9['y'][1] - w9['y'][0],
            'sill': w9['y'][0], 'head': w9['y'][1], 'grid': WINDOW_GRIDS['W09'][0]}


def changes_20():
    """The twentieth round's own list: one entry for each of the four changes, in the owner's words where the owner
    named the change, and one for the choice of ours that follows from the bay (the house number's place). The
    sizes are read from the tables; what stood there before is the nineteenth round's (NINETEENTH)."""
    b, old = _bay_now(), NINETEENTH
    cols, rows = b['grid']
    sb = shared_bath_shower()
    hx0, hx1, hz0, hz1 = sb['bounds_ft']
    t0, t1 = WINDOWS['W17']['y']
    o0, o1 = old['transom']
    further = ROOF.OVH_WING - old['wing_rake']
    if not (b['mouth'] > old['bay_mouth'] and b['depth'] < old['bay_depth'] and t1 > o1 and t0 == o0 and further > 0):
        raise SystemExit('%s: the tables no longer hold the round\'s bay, transom or wing rake (changes_20)' % ROUND_20)
    return [
        f'Bedroom 3\'s bay window, as the architect\'s newest set draws it ({SET_20}, HW Architecture, 09 DEC 2026; '
        'the owner: "the main diff between it and the current one is the window of bedroom 3"). The bay takes the '
        f'whole street end of the room: it is {fi(b["mouth"])} wide where it opens to the room, the room\'s full '
        f'width, and {fi(b["depth"])} deep; it was {fi(old["bay_mouth"])} wide and {fi(old["bay_depth"])} deep, with '
        f'a piece of wall on each side. A fixed centre window, {fi(b["centre"])} x {fi(b["height"])}, with white grid '
        f'bars, {cols} lites wide x {rows} high, stands between two plain casements of {fi(b["casement"])} x '
        f'{fi(b["height"])}, one on each canted side, all from a {fi(b["sill"])} sill to a {fi(b["head"])} head; the '
        f'centre window was {fi(old["bay_centre"])} wide and the casements {fi(old["bay_casement"])}. The window '
        'seat stays and runs the room\'s full width. Outside, the wing\'s roof reaches '
        f'{fi(further)} further forward, so that the bay stands under it',
        'Shared bathroom: a walk-in shower in place of the tub ("there is a shower in the shared bath instead of '
        'bathtub"). The shower takes the south end of the room from wall to wall, where the tub stood; the set '
        f'draws it {fi(hx1 - hx0)} x {fi(hz1 - hz0)}. Its floor is level with the room\'s floor, without a curb: a '
        '2 in mosaic in the look of the room\'s floor tile, with a square drain in the middle. One fixed panel of '
        f'clear glass, {fi(sb["glass"][1] - sb["glass"][0])} long, stands on the shower\'s front line from the west '
        f'wall, and the walk-in opening beside it is {fi(sb["opening"][1] - sb["opening"][0])} wide, without a door. '
        'The valve and the rain head stay on the west wall; the tub and its spout are gone. The towel bar on the '
        'east wall hangs nearer the door, clear of the opening, and the paper holder is on the side of the basin '
        'cabinet. The toilet, the basin cabinet, the mirror and the door are as they were. The set draws only the '
        'shower\'s outline and its drain: the glass panel, the mosaic and the places of the fittings are our choice',
        'Roof over the front door: the foyer\'s raised roof ends in a gable, where it had a hipped end. The '
        'comparison of the two sets found this difference, and the owner chose "Yes, match the PDF". The ridge runs '
        f'on level, at {fi(ROOF.ENTRY_Y)}, to the roof\'s edge {fi(ROOF.ENTRY_RAKE)} in front of the door wall, and '
        'the door wall rises under it to the roof as a gable wall. The set draws that wall plain; the entry\'s wood '
        'cladding runs up it, with white stucco on a narrow strip at each side, which is our choice',
        f'Transom over the front door: {fi(t1 - t0)} high, from {fi(t0)} to {fi(t1)} above the floor, as the set\'s '
        f'street elevation draws it; it was {fi(o1 - o0)} high, to {fi(o1)}. Its width and its place over the door '
        'are unchanged',
        # (bl/zones/exterior_garage.py HOUSE_NUMBER_H is 4.5 in, the digits' nominal size; their box on the build
        # measures 0.362 ft, about 4 3/8 in)
        'House number: "1095" stands on the garage\'s pier beside the entry, under the lantern, in digits about '
        '4 3/8 in high. The piece of wall beside the bay that carried it is gone with the old bay, and the set draws no '
        'house number: the new place is our choice',
    ]


def after_20():
    """What the twentieth round made of entries of the nineteenth round's list, in AFTER's form: {round number:
    {entry number: sentence}}. The entry keeps its own words and numbers and ends with this sentence. The sizes
    are read from the tables; the sheet's own strings are quoted as sizes/lastEdition.pdf prints them (they are
    tools/web/dimension_plan.py's 'bay west side', 'bay outside front' and 'bay east side')."""
    b = _bay_now()
    t0, t1 = WINDOWS['W17']['y']
    o0, o1 = NINETEENTH['transom']
    A, B, C, D = ROOF.BAY_OUT
    west, east = B[0] - ROOF.XW_OUT, ROOF.X_REC_W - C[0]
    if abs(west - east) > 0.002:
        raise SystemExit('%s: the bay does not stand in the middle of the wing\'s street end (bl/roof.py BAY_OUT)'
                         % ROUND_20)
    return {19: {
        4: 'Twentieth round: the shared bathroom has a walk-in shower in place of its tub',
        10: 'Superseded in part by the twentieth round: the bay takes the whole street end of the room, '
            f'{fi(b["mouth"])} wide at its mouth and {fi(b["depth"])} deep, with a fixed centre unit '
            f'{fi(b["centre"])} wide between two casements of {fi(b["casement"])}; the window seat stays and runs '
            'the room\'s full width',
        11: f'Twentieth round: the transom is {fi(t1 - t0)} high, from {fi(t0)} to {fi(t1)} (it was '
            f'{fi(o1 - o0)} high)',
        14: 'Superseded in part by the twentieth round: the foyer\'s raised roof ends in a gable over the front '
            f'door, and the wing\'s roof reaches {fi(ROOF.OVH_WING - NINETEENTH["wing_rake"])} further forward, over '
            'the bay, whose flat top stands under it',
        18: 'Twentieth round: the bay\'s outside front holds the new set\'s string, 6\'-2"; the two parts of the '
            f'wing\'s street end beside it, which the set prints 4\'-10", are {fi16(west)} each, so six strings are '
            'missed now',
    }}


# ================================================================================================ records
def records(scene):
    """The concept's own records of the design (design_revision, layout_revision): what the round replaces."""
    dr, lr = scene.setdefault('design_revision', {}), scene.setdefault('layout_revision', {})
    vault = next(c for c in RV.V19_CEILINGS if c[0] == 'bedroom 3')[3]
    bay = ROOMS['bay']
    dr['vaults'] = {'bedroom_3': {'eave_ft': r4(vault[0]), 'ridge_ft': r4(vault[1])},
                    'foyer': {'flat_ceiling_ft': r4(RV.V19_FOYER_CEILING)}}
    # (twentieth round: the bay's front is the wall between the two cants' inside corners; W09's range is the
    # centre unit, which stands in the middle of that wall with wall each side of it)
    front = WALLS['bay_cant_east']['inside'][1][0] - WALLS['bay_cant_west']['inside'][1][0]
    dr['bay'] = {'mouth_ft': r4(bay['x'][1] - bay['x'][0]), 'front_ft': r4(front),
                 'projection_ft': r4(bay['z'][1] - bay['z'][0]), 'sill_ft': r4(WINDOWS['W09']['y'][0]),
                 'head_ft': r4(WINDOWS['W09']['y'][1])}
    # (twentieth round: the wing's street rake stands further out than the eaves, and the foyer roof's street end
    # is a gable with a rake of its own)
    dr['roof'] = {'pitch': '%g:12' % (ROOF.P * 12), 'foyer_pitch': '%.2f:12' % (ROOF.PF * 12),
                  'main_ridge_ft': r4(ROOF.MAIN_Y), 'garage_ridge_ft': r4(ROOF.GAR_Y), 'wing_ridge_ft': r4(ROOF.WING_Y),
                  'foyer_ridge_ft': r4(ROOF.ENTRY_Y), 'eave_ft': r4(ROOF.EAVE_Y), 'eave_overhang_ft': r4(ROOF.OVH),
                  'wing_rake_overhang_ft': r4(ROOF.OVH_WING), 'foyer_street_end': 'gable',
                  'foyer_rake_overhang_ft': r4(ROOF.ENTRY_RAKE),
                  'roofing': 'charcoal shingles', 'skylights': len(SKY), 'chimney_top_ft': r4(ROOF.CH_TOP)}
    dr['roof_reference'] = f'{SET_20}, sheets A2.0 and A3.0'
    dr['roof_status'] = 'As the architect\'s set of 09 DEC 2026 draws it (for design development).'
    dr['bedroom_3_gable'] = 'Solid plaster inside and continuous white stucco outside, above the bay\'s flat top'
    superseded = (f'Nineteenth round ({DATE}): the whole house follows the architect\'s set {SET} (A2.0, A2.1, A3.0); '
                  'see design_revision.owner_changes_19 and the dimension schedule')
    for key in ('primary_suite_internal_layout', 'primary_bathroom', 'primary_bedroom_additional_west_window',
                'kitchen_island', 'kitchen_skylight', 'bathrooms', 'suite3', 'bedroom4_closet', 'shared_bath_toilet',
                'four_layout_refinements', 'primary_bedroom_side_garden'):
        if isinstance(lr.get(key), dict):
            lr[key]['superseded'] = superseded
    if isinstance(lr.get('architect_plan'), dict):
        lr['architect_plan'].pop('primary_suite', None)
        lr['architect_plan']['source'] = (f'{SET_20} (HW Architecture, "FOR DESIGN DEVELOPMENT", 09 DEC 2026): sheets '
                                          'A2.0 (N) SITE / ROOF PLAN, A2.1 (N) FLOOR PLAN, A3.0 (N) ELEVATIONS. It '
                                          f'is {SET} of 08 DEC 2026, the nineteenth round\'s set, with four '
                                          'changes (design_revision.owner_changes_20)')
        lr['architect_plan']['method'] = ('tools/render/relayout.py carries the concept\'s walls onto the sheet\'s room '
                                          'sizes; what the sheet draws differently is built after that, in plan '
                                          'feet (bl/rev19/), and the scene\'s boxes follow the built model '
                                          '(tools/render/data/shell.json)')
        lr['architect_plan']['outer_width_ft'] = r4(ROOF.XE_OUT - ROOF.XW_OUT)
    ids = lr.get('dimension_review', {}).get('room_ids')
    if isinstance(ids, list):
        ids[:] = [r[0] for r in ROOM_ROWS]


def audit(scene, meas):
    """The About sheet's room table: one row per room of the schedule, in its order."""
    scene['audit'] = [dict(r) for r in meas['rooms']]


def apply(meas, scene, cls, concept_names, lists):
    """The whole round: schedule, scene boxes, regions, records and change lists. `lists` are the change lists of
    rounds 1 to 18, {key: {'date', 'changes'}}, as apply_revisions_web.py generates them from the eighteenth
    round's frozen rows; the nineteenth round's list and the twentieth round's are added here. Returns the report
    for the printout."""
    shell = load_shell()
    points = check_shell(shell)
    schedule(meas)
    rep = scene_objects(scene['objects'], concept_names, shell)
    reg = regions(cls)
    records(scene)
    audit(scene, meas)
    dr = scene['design_revision']
    reword(lists)                               # the nineteenth round's sentences on the lists of rounds 1 to 18
    lists['owner_changes_19'] = {'date': DATE, 'changes': changes()}
    reword(lists, after_20())                   # the twentieth round's sentences on the nineteenth round's list
    lists['owner_changes_20'] = {'date': DATE_20, 'changes': changes_20()}
    for key, entry in lists.items():
        dr[key] = entry
    return {'shell': shell, 'points': points, 'objects': rep, 'regions': reg}
