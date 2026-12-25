#!/usr/bin/env python3
"""Install the sweeps of tools/render/data/sweeps.json (place_sweeps.py) as the tour of the scene.

  python3 tools/render/apply_sweeps.py [--sweeps FILE] [--root DIR] [--check]

Replaces `tour.nodes` and `tour.edges` of tools/render/data/scene.json (read and written through
tools/web/sitedata.py) with the sweeps; `tour.start` stays 'E0' and other keys of `tour` are kept. A node keeps
today's shape plus three keys:

  id, label, name (= label), room, p [x, y, z], look (p + 8 ft along yaw / pitch), neighbors (= links),
  yaw, pitch (RADIANS, as the scene's nodes always were; sweeps.json holds degrees), size (the caption of
  an old stop that keeps its id and label, else ''), visible, floor, outdoor

p[1] is the camera's height: the eye height of the file above the level the sweep stands on (the sweep's `level`:
0 on the house floor, -0.917 in the garage, -0.417 on the porch slab of the entry recess, -0.583 on the rear
landing; place_sweeps.py LEVELS), so the stops of the garage, the porch and the landing are lower than the others
and the eye is everywhere the same height above the floor a visitor stands on. `floor` is the surface under the
stop (rug, tile, slab, boards), where the page draws its ring.

`tour.edges` = every link once, as [a, b] in sweep order. The scene's `rooms` list, a mirror of `tour.nodes`
since the first version of the page, is updated with it (left alone when it holds something else).
An old stop that the sweeps leave in place (within 1e-4 ft / 1e-6 rad) keeps its exact numbers, so
re-installing changes nothing and a seed's authored view survives bit for bit.

It reports the kept / new / removed / moved ids against the scene it writes into (after apply_relayout.py that
is the concept's 27 stops) and, when the sweeps were placed with `place_sweeps.py --keep` (the file's "keep"
block), against that kept layout: the moved and new sweeps there are the ones that need a new panorama (a
renamed sweep does not: its label follows the scene file or, for an outdoor sweep, place_sweeps.py OUTDOOR).

The script is idempotent (a second run writes nothing) and refuses to write, with exit status 1, when
  * two sweeps share an id, or an id is not 2 characters,
  * a link or a visible entry names an unknown sweep, a sweep links to itself, or a link is one-way,
  * the link graph is not one connected component,
  * the start sweep 'E0' is missing, or a sweep has no position.

Run it after apply_relayout.py / apply_revisions_web.py (apply_relayout.py rebuilds the scene from the
concept plan and drops the sweeps) and before extract_scene.py (the check), tools/web/dimension_plan.py and
tools/web/build_site_data.py. --root DIR works on another tree with the repository's layout (sitedata's
$SITEDATA_ROOT), which is how it is tested without touching the working files; --check validates only.
"""
import argparse
import collections
import copy
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SWEEPS = 'tools/render/data/sweeps.json'
SCENE = 'tools/render/data/scene.json'
START = 'E0'
LOOK_FT = 8.0
SAME_FT, SAME_RAD = 1e-4, 1e-6
# Opening views chosen by eye on the rendered panoramas (degrees; None keeps the value of sweeps.json). They
# override place_sweeps.py's automatic yaw / pitch every time the sweeps are installed:
#   G0  look into the garage, not back at the foyer door
#   H2  toward the dining table, the island and the living room beyond
# Sixth round (the primary suite laid out as on the architect's sheet; a kept layout keeps the views of the rooms
# as they were before):
#   P5  at the foot of the bed: the bed on the west wall between the two west windows
# Tenth round (the suite planned again on the owner's hand-marked plan; the ninth round's views of S0, C0, S1 and
# A0 were of rooms that are gone). Chosen on test panoramas of the built model:
#   S0  in the vestibule, looking north: the bedroom through the 4'-7" opening, the bed and the rear sliding door,
#       the corner of the closet wall at the left edge (the closet's door is 60 degrees further left, the bath's
#       door behind the left shoulder, the suite door to the hall at the right hand)
#   C0  one step inside the walk-in closet's door, looking south-west: the hanging on the south wall at the left,
#       the double-hung west wall ahead, the edge of the drawer and shelf tower at the right
#   S1  just inside the bath's door, looking west along the vanity: the stone wall with a mirror and a lamp at the
#       right, the two basins, the window with the skylight above it ahead, the shower's glass at the left (the
#       room's best single view: window, skylight, vanity and stone in one picture)
#   A0  in the middle of the bath, looking north-west: the window at the left, the vanity with its basins, both
#       oak mirrors, the lamps and the beam on the stone wall. The skylight is overhead (above the frame), the
#       shower, the tub and the toilet behind
# Eleventh round (the bath's shower, toilet and tub in a row along the south wall). No stop moves:
#   S1  just inside the bath's door, turned to face the row as the owner described it walking in: the shower with
#       its glass door on the left, the toilet in the middle, the tub on the right under the window, the skylight
#       above it (it looked west along the vanity)
#   A0  keeps its view of the window, the vanity and the stone wall; the row is behind it, one turn away
# Twelfth round (the bath's fixtures laid out again: vanity on the east wall, toilet on the north wall, tub and
# shower along the window wall). No stop moves; chosen on test panoramas of the built model:
#   S1  just inside the bath's door, the owner's "when we enter" view: the vanity along the left with its basins,
#       the shower in the far corner ahead, the tub under the window and the skylight on the right (4 degrees
#       further right and 2 lower than the eleventh round's view of the row)
#   A0  in the middle of the bath, turned east-south-east to the vanity wall: the linen niche at the left, the
#       stacked stone with both oak mirrors and a lamp, the whole vanity with its two basins, the floor under and
#       beside it and the south wall with a robe hook at the right (its old view, north-west, is the plain north
#       wall above the toilet now); the tub and the window are behind it, the shower at the right hand
# Fourteenth round (the walk-in closet's door in its north wall, facing the bedroom). C0 alone moves, to one step
# inside the new door at (4.25, 14.5); chosen on a test panorama of the built model:
#   C0  looking south-south-west into the closet, as one walks in from the bedroom: the hanging on the south wall
#       at the left, the corner, the west wall's jackets over trousers at the right. The door and the bedroom are
#       behind the visitor; the drawer tower, 1.1 ft to the east, is out of the picture (its old view, (-130, -6)
#       from (5.25, 14.75), was of the same two walls)
#   S0  keeps its view north into the bedroom; the closet wall at its left edge is plain now (no door in it)
#   P4  keeps the automatic view, north-north-east over the bed to the rear sliding door; the closet's door is
#       behind it
# Seventeenth round (the bath laid out again: the vanity on the north wall, the toilet, the tub and the walk-in
# shower in a row on the south wall). A0 moves to (2.0, 23.5), by the window between the vanity and the toilet; S1
# stays. Both views were checked by rays on the built model with the page's field of view (68 degrees high, a 16:9
# screen); S1's was looked at in a test render:
#   S1  just inside the bath's door, the owner's "we can see the shower directly from the door": the open shower
#       straight ahead, its back wall with the niche on the middle third of the picture, the tub and the toilet to
#       its right, the robe hooks on the left wall (yaw 188, 8 degrees west of south, so that the whole row lies in
#       the picture's width; the twelfth round's view, yaw 214, looks at the middle of the tub now)
#   A0  by the window, looking north-north-east along the vanity wall: both oak mirrors, the lamps and the beam on
#       the stacked stone, then the door and the linen niche at the right; the tub, the toilet and the shower are
#       behind the visitor (the twelfth round's view, yaw 108, looks over the tub into the shower now, with the
#       plain east wall and the robe hooks at its left)
# Seventh round (the living room: fireplace sealed, sofa on the east wall, television on the west wall). The two
# new sweeps whose automatic view looked out of the living room, at the dining table and the hall:
#   L7  between the media console and the coffee table: the sofa on the wall where the fireplace was, its two
#       lamps, the canvas and the east windows, the rear glazing at the left edge
#   L8  at the south edge of the living room, looking north: the television on the left, the garden door and the
#       rear glazing in the middle, the armchair and the coffee table, the sofa on the right
# (L0, the stop of the reel's "Living room" card, keeps its authored view: it stands 3 ft in front of the sofa and
# looks at the television wall. L6 and L9 keep the automatic view, south across the room from the rear glazing.)
# (LC, the laundry sweep, has no entry any more: its view is place_sweeps.py LAUNDRY['pitch'].)
# Nineteenth round (the model brought to the architect's set sizes/latestDesign.pdf; 24 stops stand elsewhere, K5,
# LA and X1 are new, C3, L8 and L9 are gone). Every view below was looked at on stills of the built model
# (house_v19.blend) from the stop's own eye; the views of the earlier rounds that are not listed again are gone
# with their rooms' old layouts:
#   H1  on the foyer's centre line at the door to the garage, looking south: the foyer to the front door, the two
#       pictures on the left, the console and the round mirror on the right, the pendant (its seed looked north at
#       the laundry closet's open leaf, 3.6 ft away)
#   GA  in the middle of the foyer, looking south at the front door with its sidelite and transom (it looked east
#       through the old opening to the garage, which is a wall with a picture 2 ft away now)
#   H2  keeps its view: the hall's picture ledge, the dining table, the island and the kitchen window
#   S0  in the vestibule, looking north into the bedroom: the bed, the rear sliding door, the arched mirror (18
#       degrees further right: the stop stands 1 ft further west)
#   S1  just inside the bath's door: the vanity's end at the left, the towels and the shower ahead, the tub under
#       the window at the right (the sheet's arrangement; it looked at the row on the south wall)
#   A0  between the vanity and the shower, looking east-south-east at the vanity: both mirrors on the stacked
#       stone, the two basins, the beam
#   P4  at the bed's south side, looking north over the bed to the rear sliding door (the automatic view of its old
#       place, written down)
#   A1  in the shared bath, looking south-west: the tub and its glass at the left, the wood-look wall with its
#       shelf niche ahead, the cabinet on the west wall at the right (it looked 26 degrees down, south)
#   B4  the office from beside its door: the desk and its chair, the window in the west wall (its seed's view
#       looked 8 degrees up and 11 degrees further left)
#   A3  Bedroom 3's bath from the door side: the shower with its window at the left, the black fluted wall with
#       the pill mirror and the basin at the right
#   Y1 Y2 Y3 X1  the automatic directions, 3 or 4 degrees down, written down: the bay and its seat from the
#       bath's door; the bed, the bath's door and the closet from the window seat; the room from between the bed
#       and the seat; Bedroom 2 from its window corner
#   Y0  in Bedroom 3's doorway: the bay, the bed and the ring pendant. Ten degrees further left than the automatic
#       direction, which had the room's open leaf over the right 12 % of the picture (the leaf stands open inside
#       the room, 1.2 ft from the stop); now no part of it is in the picture and nothing in it is nearer than 3 ft
#   Z0  in the office's doorway: the desk, the chair and the west window. Twenty degrees further right than the
#       automatic direction, which had the room's open leaf over the left 28 % of the picture. The leaf lies along
#       the passage, so a sliver of it stays at the left edge (measured: 12 % of the picture at -70, 5 % at -65,
#       none at -60, where the wall with the peg rail takes the right half and the desk leaves the middle)
#   D0  the seventh round's rule again: south-south-west across the island's west end to the kitchen's tall wall
#       at its hall end, the refrigerator beside the microwave in the middle of the picture, the laundry closet at
#       the hall's end beside them (tools/web/tests/data.test.js holds the card "Open living area" to it). The
#       dining table stands north of the stop now, behind the visitor; the view across it to the living room, which
#       this table had for a while, is L2's and L4's
#   L1  the rear glazing, without the open leaf of the rear door at the left edge
#   L2  beside the dining table's west end, looking north-east: the sofa, the coffee table and the armchair (the
#       money tree stands 3 ft to the north; 19 degrees further right only the tips of its leaves are left at the
#       picture's edge)
#   L3  in the passage east of the dining table, looking north-west into the living room: the television, the rear
#       door and glazing, the coffee table and the sofa (the automatic view looked at the kitchen)
#   L4  inside the rear door, looking south-east down the great room: sofa, dining table, island, kitchen
#   L7  the stop of the reel's "Living room" card (L8 is gone), between the television and the sofa, looking
#       north-east: the two rear lites and the garden, the armchair, the sofa with the picture above it and the
#       high window, 24 degrees off the middle of the rear lites (the seventh round's rule for that card is the
#       rear glass ahead, within 30 degrees; its view east, at the sofa wall, was 59 degrees off, and at 15
#       degrees the sofa is cut off)
#   LA  on the television's side, looking east-north-east: the rear glazing, the armchair, the sofa
#   K5  at the west end of the island, looking south-east into the kitchen: the island, the range, the microwave
#   G0  on the garage floor inside the door from the foyer, looking south-east: the side door, the slat wall, the
#       vehicle door (20 degrees further right: less of the worktop beside the stop)
#   OD  on the rear landing, looking east-north-east: the garden and the house's rear face with the living room's
#       two lites. Its automatic view, south at its door, stood 2 ft in front of the frame: half of the picture was
#       the frame, the wall and the open leaf, with the room in a slot between them
# Twentieth round (the house brought to the architect's set sizes/lastEdition.pdf: Bedroom 3's bay over the whole
# street end of the room, a walk-in shower in the shared bath, a gable over the front door, a taller transom). No
# stop moves and no view changes. The views that see a change were looked at again, cut out of test panoramas of
# the built model (house_v20.blend) at the page's field of view; what they show now:
#   A1  the same view, south-west: the walk-in shower behind its fixed glass panel at the left, where the tub
#       stood, with the lit niche in its back wall; the wood-look wall with its shelf niche ahead; the cabinet on
#       the west wall at the right
#   Y0 Y1  the bay with its three windows and the window seat, which run the room's whole width now
#   Y2 Y3  as before (they look north, away from the bay)
#   GA H1  the front door with its sidelite and the transom, which is 2'-0" high now
OPENING = {'G0': (125.0, -3.0), 'H2': (40.0, -2.0),
           'P5': (-90.0, -3.0),
           'P2': (-124.0, -3.0),     # P2: toward the bed, not through the open bath door at the toilet (tenth round)
           'C0': (-150.0, -8.0),     # C0: the hanging on the south and west walls (fourteenth round)
           'H1': (180.0, -3.0), 'GA': (180.0, -3.0),
           'S0': (10.0, -4.0), 'S1': (-146.0, -10.0), 'A0': (108.0, -13.0), 'P4': (15.0, -3.0),
           'A1': (-125.0, -12.0), 'B4': (-80.0, -5.0), 'A3': (-30.0, -8.0),
           'Y0': (-120.0, -3.0), 'Z0': (-65.0, -3.0), 'Y1': (165.0, -3.0), 'Y2': (-40.0, -4.0), 'Y3': (35.0, -4.0),
           'X1': (165.0, -4.0),
           'D0': (-172.0, -3.0), 'L1': (-12.0, -2.0), 'L2': (50.0, -2.0), 'L3': (-35.0, -4.0), 'L4': (140.0, -3.0),
           'L7': (50.0, -4.0), 'LA': (65.0, -4.0), 'K5': (120.0, -5.0),
           'OD': (75.0, 0.0)}

sys.dont_write_bytecode = True      # keep tools/web free of __pycache__
sys.path.insert(0, os.path.join(REPO, 'tools', 'web'))
try:
    import sitedata  # noqa: E402
except ImportError:                 # the helper is part of v3; without it the files are read and written directly
    sitedata = None


class Refused(Exception):
    pass


# ----------------------------------------------------------------------------------------------- files
def load_scene(root):
    if sitedata is not None:
        return sitedata.load_scene(root)
    with open(os.path.join(root or REPO, SCENE), encoding='utf-8') as f:
        return json.load(f)


def save_scene(scene, root):
    """Write the scene; True when the file changed."""
    if sitedata is not None:
        return sitedata.save_scene(scene, root)
    path = os.path.join(root or REPO, SCENE)
    data = json.dumps(scene, separators=(',', ':')).encode('utf-8')
    if os.path.exists(path) and open(path, 'rb').read() == data:
        return False
    tmp = '%s.tmp%d' % (path, os.getpid())
    with open(tmp, 'wb') as f:
        f.write(data)
    os.replace(tmp, path)
    return True


def optional(name, root):
    """measurements / design, for the reference warnings only."""
    try:
        if sitedata is not None:
            return sitedata.read_json(sitedata.path(name, root))
        with open(os.path.join(root or REPO, 'tools/render/data/%s.json' % name), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError, KeyError):
        return None


# ----------------------------------------------------------------------------------------------- checks
def validate(doc, start=START):
    """Raise Refused with every problem of a sweeps document; returns (sweeps, warnings)."""
    bad, warn = [], []
    sweeps = doc.get('sweeps') if isinstance(doc, dict) else None
    if not isinstance(sweeps, list) or not sweeps:
        raise Refused('no "sweeps" list in the file')
    ids = [s.get('id') for s in sweeps]
    dup = sorted({i for i in ids if ids.count(i) > 1}, key=str)
    if dup:
        bad.append('duplicate sweep ids: %s' % ' '.join(map(str, dup)))
    for i in ids:
        if not isinstance(i, str) or len(i) != 2:
            bad.append('sweep id %r is not 2 characters' % (i,))
    known = set(ids)
    for s in sweeps:
        sid = s.get('id')
        p = s.get('p')
        if not (isinstance(p, list) and len(p) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                                           and math.isfinite(v) for v in p)):
            bad.append('sweep %s has no position p [x, y, z]' % sid)
        for key in ('yaw', 'pitch'):
            if not isinstance(s.get(key, 0.0), (int, float)) or not math.isfinite(s.get(key, 0.0)):
                bad.append('sweep %s: %s is not a number' % (sid, key))
        for key in ('links', 'visible'):
            v = s.get(key, [])
            if not isinstance(v, list):
                bad.append('sweep %s: %s is not a list' % (sid, key))
                continue
            for o in v:
                if o == sid:
                    bad.append('sweep %s names itself in %s' % (sid, key))
                elif o not in known:
                    bad.append('sweep %s: %s names unknown sweep %r' % (sid, key, o))
            if len(set(map(str, v))) != len(v):
                bad.append('sweep %s: %s repeats an id' % (sid, key))
    if start not in known:
        bad.append('the start sweep %s is missing' % start)
    if bad:
        raise Refused('; '.join(bad))
    links = {s['id']: list(s.get('links', [])) for s in sweeps}
    oneway = sorted('%s->%s' % (a, b) for a in links for b in links[a] if a not in links[b])
    if oneway:
        raise Refused('one-way links: %s' % ' '.join(oneway))
    seen, queue = {start}, collections.deque([start])
    while queue:
        for o in links[queue.popleft()]:
            if o not in seen:
                seen.add(o)
                queue.append(o)
    if len(seen) != len(ids):
        raise Refused('the link graph is not connected: %d of %d sweeps cannot be reached from %s: %s'
                      % (len(ids) - len(seen), len(ids), start, ' '.join(i for i in ids if i not in seen)))
    for s in sweeps:
        missing = [o for o in s.get('links', []) if o not in s.get('visible', s.get('links', []))]
        if missing:
            warn.append('sweep %s: links %s are not in `visible`; added' % (s['id'], ' '.join(missing)))
    eye = doc.get('eye')
    if isinstance(eye, (int, float)):
        # the eye is `eye` above the level the sweep stands on (place_sweeps.py LEVELS; 0 = the house floor)
        off = [s['id'] for s in sweeps
               if abs(s['p'][1] - (s.get('level') if isinstance(s.get('level'), (int, float)) else 0.0) - eye) > 0.01]
        if off:
            warn.append('sweeps not at the eye height %.4f above their level: %s' % (eye, ' '.join(off)))
        # ... and the surface under it is that level (a rug, a tile floor or a threshold at most 0.15 ft above it)
        off = [s['id'] for s in sweeps if isinstance(s.get('level'), (int, float)) and isinstance(s.get('floor'), (int, float))
               and not -0.06 <= s['floor'] - s['level'] <= 0.15]
        if off:
            warn.append('sweeps whose floor is not the level they stand on: %s' % ' '.join(off))
    return sweeps, warn


# ----------------------------------------------------------------------------------------------- nodes
def _same(a, b, tol):
    return isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) <= tol


def build_tour(doc, scene, start=START):
    """(nodes, edges, warnings, summary) for a validated sweeps document and the scene it goes into."""
    sweeps, warn = validate(doc, start)
    rad = (lambda v: v) if (doc.get('units') or {}).get('angle', 'deg') == 'rad' else math.radians
    old = {n.get('id'): n for n in (scene.get('tour') or {}).get('nodes') or []}
    order = {s['id']: k for k, s in enumerate(sweeps)}
    nodes, moved = [], []
    for s in sweeps:
        o = old.get(s['id'])
        p = [float(v) for v in s['p']]
        yaw, pitch = rad(float(s.get('yaw', 0.0))), rad(float(s.get('pitch', 0.0)))
        oy, op_ = OPENING.get(s['id'], (None, None))
        if oy is not None:
            yaw = math.radians(oy)
        if op_ is not None:
            pitch = math.radians(op_)
        if o is not None:
            op = o.get('p') or []
            if len(op) == 3 and all(_same(a, b, SAME_FT) for a, b in zip(op, p)):
                p = list(op)
            elif len(op) == 3:
                moved.append('%s %.2f ft' % (s['id'], math.hypot(op[0] - p[0], op[2] - p[2])))
            if _same(o.get('yaw'), yaw, SAME_RAD):
                yaw = o['yaw']
            if _same(o.get('pitch'), pitch, SAME_RAD):
                pitch = o['pitch']
        label = s.get('label') or (o or {}).get('label') or s['id']
        cp = math.cos(pitch)
        look = [p[0] + LOOK_FT * math.sin(yaw) * cp, p[1] + LOOK_FT * math.sin(pitch),
                p[2] - LOOK_FT * math.cos(yaw) * cp]
        links = sorted(s.get('links', []), key=order.get)
        visible = sorted(set(s.get('visible', [])) | set(links), key=order.get)
        nodes.append({
            'id': s['id'], 'label': label, 'name': label,
            'room': s.get('room') or (o or {}).get('room') or '',
            'p': p, 'look': [round(v, 4) for v in look], 'neighbors': links,
            'yaw': yaw, 'pitch': pitch,
            'size': o.get('size', '') if o is not None and o.get('label') == label else '',
            'visible': visible, 'floor': float(s.get('floor', 0.0)) + 0.0, 'outdoor': bool(s.get('outdoor', False)),
        })
    edges = [[n['id'], b] for n in nodes for b in n['neighbors'] if order[b] > order[n['id']]]
    new = set(order)
    summary = {
        'sweeps': len(nodes), 'edges': len(edges), 'outdoor': sum(1 for n in nodes if n['outdoor']),
        'kept': sorted(new & set(old), key=order.get), 'added': sorted(new - set(old), key=order.get),
        'removed': [i for i in old if i not in new], 'moved': moved,
    }
    return nodes, edges, warn, summary


def keep_report(doc):
    """Lines about the kept layout the sweeps were placed on (place_sweeps.py --keep), checked against the
    sweeps themselves; [] when the file has no such block."""
    k = doc.get('keep') if isinstance(doc, dict) else None
    if not isinstance(k, dict):
        return []
    ids = {s.get('id') for s in doc.get('sweeps', [])}
    moved = k.get('moved') if isinstance(k.get('moved'), dict) else {}

    def lst(key):
        return [i for i in (k.get(key) or []) if isinstance(i, str)]
    out = ['against the kept layout %s:' % k.get('from', '?'),
           '  unchanged   %d sweeps' % len(lst('unchanged')),
           '  moved       %s' % (', '.join('%s %.2f ft' % (i, d) for i, d in moved.items()) or '-'),
           '  new ids     %s' % (' '.join(lst('new')) or '-'),
           '  removed ids %s' % (' '.join(lst('removed')) or '-')]
    if lst('reaimed'):
        out.append('  view only   %s' % ' '.join(lst('reaimed')))
    renamed = k.get('renamed') if isinstance(k.get('renamed'), dict) else {}
    if renamed:
        out.append('  renamed     %s' % ', '.join('%s "%s"' % kv for kv in renamed.items()))
    stale = sorted((set(lst('unchanged')) | set(moved) | set(lst('new')) | set(lst('reaimed'))) ^ ids, key=str)
    back = sorted(set(lst('removed')) & ids)
    if stale or back:
        out.append('  warning: the "keep" block does not match the sweeps (%s): the file was edited after it was '
                   'placed' % ' '.join(map(str, stale + back)))
    return out


def references(root, ids):
    """Warnings for measurements / design entries that name a stop the tour no longer has."""
    out = []
    meas = optional('measurements', root)
    if isinstance(meas, dict):
        for r in (meas.get('rooms') or []) + (meas.get('windows') or []) + (meas.get('doors') or []):
            if r.get('node') and r['node'] not in ids:
                out.append('measurement %s names sweep %s, which the tour no longer has' % (r.get('id'), r['node']))
    design = optional('design', root)
    if isinstance(design, dict):
        for key, v in (design.get('views') or {}).items():
            if isinstance(v, dict) and v.get('node') and v['node'] not in ids:
                out.append('design view %s names sweep %s, which the tour no longer has' % (key, v['node']))
    return out


def apply(doc, scene, start=START):
    """Put the sweeps into `scene` (in place). Returns (warnings, summary)."""
    nodes, edges, warn, summary = build_tour(doc, scene, start)
    tour = scene.setdefault('tour', {})
    mirror = scene.get('rooms')
    was_mirror = isinstance(mirror, list) and all(isinstance(r, dict) and 'id' in r and 'p' in r for r in mirror)
    tour['nodes'] = nodes
    tour['edges'] = edges
    tour['start'] = start
    if isinstance(tour.get('highlights'), list):
        lost = [i for i in tour['highlights'] if i not in {n['id'] for n in nodes}]
        if lost:
            warn.append('tour.highlights names sweeps the tour no longer has: %s' % ' '.join(lost))
    if was_mirror:
        scene['rooms'] = copy.deepcopy(nodes)
    elif mirror is not None:
        warn.append('scene.rooms is not a copy of the tour nodes; left as it is')
    return warn, summary


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sweeps', help='sweeps file (default: <root>/%s)' % SWEEPS)
    ap.add_argument('--root', help='another tree with the repository layout (default: $SITEDATA_ROOT or the repo)')
    ap.add_argument('--check', action='store_true', help='validate and report, write nothing')
    a = ap.parse_args(argv)
    root = a.root or os.environ.get('SITEDATA_ROOT') or None
    path = a.sweeps or os.path.join(root or REPO, SWEEPS)
    try:
        with open(path, encoding='utf-8') as f:
            doc = json.load(f)
    except (OSError, ValueError) as e:
        print('apply_sweeps: cannot read %s: %s' % (path, e), file=sys.stderr)
        return 1
    scene = load_scene(root)
    try:
        warn, summary = apply(doc, scene)
    except Refused as e:
        print('apply_sweeps: REFUSED, nothing written. %s: %s' % (path, e), file=sys.stderr)
        return 1
    warn += references(root, {n['id'] for n in scene['tour']['nodes']})
    for line in warn:
        print('warning:', line)
    print('%d sweeps (%d outdoor), %d edges, start %s, from %s (%s)' % (
        summary['sweeps'], summary['outdoor'], summary['edges'], START, path, doc.get('generated_from', '?')))
    print('against the scene it is installed into:')
    print('  kept ids    %s' % (' '.join(summary['kept']) or '-'))
    print('  new ids     %s' % (' '.join(summary['added']) or '-'))
    print('  removed ids %s' % (' '.join(summary['removed']) or '-'))
    print('  moved       %s' % (', '.join(summary['moved']) or '-'))
    for line in keep_report(doc):
        print(line)
    if a.check:
        print('check only: nothing written')
        return 0
    changed = save_scene(scene, root)
    where = sitedata.rel(sitedata.path('scene', root), root) if sitedata is not None else SCENE
    print('%s %s' % (where, 'updated' if changed else 'unchanged (already installed)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
