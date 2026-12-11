'use strict';
// Data checks, no browser: the runtime files the page loads (design sections 4.1 and 4.2) agree with
// each other and with what is on disk and what the server hands out.
//
//   assets/data/tour.json           sweeps, links, rooms, footprint, highlights
//   assets/panos/manifest.json      panorama levels per sweep
//   assets/data/measurements.json   Dimensions sheet        assets/plans/dimension-plan.svg
//   assets/data/design.json         Design sheet            assets/exterior/manifest.json

const fs = require('node:fs');
const path = require('node:path');
const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const { config, ROOT, get, ensureServer, stopServer, LEVELS } = require('./lib/harness');

const disk = (rel) => path.join(ROOT, rel);
const read = (rel) => JSON.parse(fs.readFileSync(disk(rel), 'utf8'));
const exists = (rel) => fs.existsSync(disk(rel)) && fs.statSync(disk(rel)).size > 0;
const list = (v) => (v.length > 12 ? v.slice(0, 12).join(', ') + ' … (' + v.length + ')' : v.join(', '));
const isNum = (x) => typeof x === 'number' && Number.isFinite(x);

// Pixel size of a WebP file from its header (VP8, VP8L or VP8X chunk).
function webpSize(file) {
  const fd = fs.openSync(file, 'r'), b = Buffer.alloc(32);
  fs.readSync(fd, b, 0, 32, 0);
  fs.closeSync(fd);
  if (b.toString('latin1', 0, 4) !== 'RIFF' || b.toString('latin1', 8, 12) !== 'WEBP') return null;
  const kind = b.toString('latin1', 12, 16);
  if (kind === 'VP8 ') return { width: b.readUInt16LE(26) & 0x3fff, height: b.readUInt16LE(28) & 0x3fff };
  if (kind === 'VP8L') { const n = b.readUInt32LE(21); return { width: (n & 0x3fff) + 1, height: ((n >> 14) & 0x3fff) + 1 }; }
  if (kind === 'VP8X') return { width: b.readUIntLE(24, 3) + 1, height: b.readUIntLE(27, 3) + 1 };
  return null;
}

let tour, manifest, measurements, design, byId;
before(async () => {
  tour = read('assets/data/tour.json');
  manifest = read('assets/panos/manifest.json');
  measurements = read('assets/data/measurements.json');
  design = read('assets/data/design.json');
  byId = new Map(tour.sweeps.map((s) => [s.id, s]));
  await ensureServer();
});
after(() => stopServer());

test('tour.json has the fields of the contract', () => {
  for (const k of ['version', 'title', 'subtitle', 'start']) assert.equal(typeof tour[k], 'string', k);
  assert.equal(tour.units, 'ft');
  assert.ok(isNum(tour.eye) && tour.eye > 4 && tour.eye < 6.5, 'eye height in feet');
  assert.ok(Array.isArray(tour.extent) && tour.extent.length === 2 && tour.extent.every(isNum), 'extent [x, z]');
  assert.ok(Array.isArray(tour.footprint) && tour.footprint.length > 0, 'footprint rectangles');
  for (const r of tour.footprint) assert.ok(r.length === 4 && r.every(isNum) && r[0] < r[2] && r[1] < r[3], 'footprint rectangle [x0, z0, x1, z1]: ' + r);
  assert.ok(Array.isArray(tour.sweeps) && tour.sweeps.length >= 20, 'sweeps');
  assert.ok(Array.isArray(tour.rooms) && tour.rooms.length >= 10, 'rooms');
  assert.ok(Array.isArray(tour.highlights) && tour.highlights.length >= 5, 'highlights');
  assert.ok(byId.has(tour.start), 'start "' + tour.start + '" is a sweep');
});

test('sweeps: unique two-character ids and complete entries', () => {
  const ids = tour.sweeps.map((s) => s.id);
  assert.deepEqual(ids.filter((id, i) => ids.indexOf(id) !== i), [], 'duplicate sweep ids');
  assert.deepEqual(ids.filter((id) => !/^[A-Za-z0-9]{2}$/.test(id)), [], 'ids that are not two characters');
  const rooms = new Set(tour.rooms.map((r) => r.id));
  const bad = [];
  for (const s of tour.sweeps) {
    if (typeof s.label !== 'string' || !s.label) bad.push(s.id + ': label');
    if (!Array.isArray(s.p) || s.p.length !== 3 || !s.p.every(isNum)) bad.push(s.id + ': p');
    if (!isNum(s.yaw) || !isNum(s.pitch) || Math.abs(s.pitch) > 60) bad.push(s.id + ': yaw / pitch (degrees)');
    if (!isNum(s.floor)) bad.push(s.id + ': floor');
    if (typeof s.outdoor !== 'boolean') bad.push(s.id + ': outdoor');
    if (!Array.isArray(s.links) || !Array.isArray(s.visible)) bad.push(s.id + ': links / visible');
    if (typeof s.room !== 'string' || !s.room || (!s.outdoor && !rooms.has(s.room))) bad.push(s.id + ': room "' + s.room + '" is not in rooms');
    // the eye is tour.eye above the level the sweep stands on (since the nineteenth round the garage floor, the
    // porch slab of the entry recess and the rear landing lie below the house floor); `floor` is the surface
    // under the stop: that level, or a rug or a tile floor a little above it
    if (Array.isArray(s.p) && isNum(s.floor) && Math.abs(s.p[1] - s.floor - tour.eye) > 0.15) bad.push(s.id + ': eye ' + s.p[1] + ' is not ' + tour.eye + ' ft above its floor ' + s.floor);
  }
  assert.deepEqual(bad, []);
  // indoors, away from the garage, everybody stands on the house floor: the eye is tour.eye itself
  const off = tour.sweeps.filter((s) => !s.outdoor && Math.abs(s.floor) < 0.2 && Math.abs(s.p[1] - tour.eye) > 0.01).map((s) => s.id + ': eye ' + s.p[1]);
  assert.deepEqual(off, [], 'sweeps on the house floor whose eye is not tour.eye');
});

test('links are symmetric, without loops or duplicates, and point at sweeps', () => {
  const bad = [];
  for (const s of tour.sweeps) {
    if (new Set(s.links).size !== s.links.length) bad.push(s.id + ': duplicate links');
    for (const t of s.links) {
      if (t === s.id) bad.push(s.id + ': links to itself');
      else if (!byId.has(t)) bad.push(s.id + ' -> ' + t + ': unknown sweep');
      else if (!byId.get(t).links.includes(s.id)) bad.push(s.id + ' -> ' + t + ': not linked back');
    }
  }
  assert.deepEqual(bad, []);
});

test('visible contains links, is symmetric and points at sweeps', () => {
  const bad = [];
  for (const s of tour.sweeps) {
    for (const t of s.links) if (!s.visible.includes(t)) bad.push(s.id + ': link ' + t + ' is not in visible');
    for (const t of s.visible) {
      if (t === s.id) bad.push(s.id + ': sees itself');
      else if (!byId.has(t)) bad.push(s.id + ' sees unknown ' + t);
      else if (!byId.get(t).visible.includes(s.id)) bad.push(s.id + ' sees ' + t + ' but not the other way round');
    }
  }
  assert.deepEqual(bad, []);
});

test('the graph is connected from the start sweep', (t) => {
  const seen = new Map([[tour.start, 0]]), queue = [tour.start];
  while (queue.length) {
    const a = queue.shift();
    for (const b of byId.get(a).links) if (byId.has(b) && !seen.has(b)) { seen.set(b, seen.get(a) + 1); queue.push(b); }
  }
  const lost = tour.sweeps.map((s) => s.id).filter((id) => !seen.has(id));
  assert.deepEqual(lost, [], 'sweeps that cannot be reached over links');
  t.diagnostic(tour.sweeps.length + ' sweeps, farthest is ' + Math.max(...seen.values()) + ' hops from ' + tour.start);
});

test('a link is a short straight step', (t) => {
  const lens = [];
  for (const s of tour.sweeps) for (const id of s.links) if (byId.has(id) && s.id < id) lens.push({ pair: s.id + '-' + id, d: Math.hypot(s.p[0] - byId.get(id).p[0], s.p[2] - byId.get(id).p[2]) });
  const long = lens.filter((l) => l.d > 14).map((l) => l.pair + ' ' + l.d.toFixed(1) + ' ft');
  const tiny = lens.filter((l) => l.d < 1.5).map((l) => l.pair + ' ' + l.d.toFixed(1) + ' ft');
  assert.deepEqual(long, [], 'links longer than 14 ft');
  assert.deepEqual(tiny, [], 'links shorter than 1.5 ft');
  t.diagnostic(lens.length + ' links, ' + Math.min(...lens.map((l) => l.d)).toFixed(2) + ' .. ' + Math.max(...lens.map((l) => l.d)).toFixed(2) + ' ft');
});

test('indoor sweeps stand inside the footprint', () => {
  const inside = (x, z) => tour.footprint.some((r) => x >= r[0] - 0.05 && x <= r[2] + 0.05 && z >= r[1] - 0.05 && z <= r[3] + 0.05);
  const out = tour.sweeps.filter((s) => !s.outdoor && !inside(s.p[0], s.p[2])).map((s) => s.id + ' (' + s.p[0] + ', ' + s.p[2] + ')');
  assert.deepEqual(out, []);
});

// The engine clips the dollhouse and the floor plan to these rectangles and takes at most 16 of them
// (FOOT_MAX in assets/js/tour/engine.js). A wall that is not parallel to an axis (the canted sides of
// the Bedroom 3 bay) is a staircase of rectangles: its steps have to be fine, or the cut shows.
test('footprint: at most 16 rectangles, none overlapping, a canted wall in steps of a third of a foot at most', (t) => {
  const fp = tour.footprint;
  assert.ok(fp.length <= 16, fp.length + ' rectangles: the engine ignores all but the 16 largest');
  const over = [];
  for (let i = 0; i < fp.length; i++) for (let j = i + 1; j < fp.length; j++) {
    const a = fp[i], b = fp[j];
    if (Math.min(a[2], b[2]) - Math.max(a[0], b[0]) > 1e-6 && Math.min(a[3], b[3]) - Math.max(a[1], b[1]) > 1e-6) over.push(i + ' and ' + j);
  }
  assert.deepEqual(over, [], 'rectangles that overlap');
  // The outline south of the widest front wall face (the bay): its west and east edges against z.
  const front = Math.max(...fp.filter((r) => r[2] - r[0] > 10).map((r) => r[3])), south = Math.max(...fp.map((r) => r[3]));
  if (south - front < 0.5) { t.diagnostic('no bay beyond the front wall in this footprint'); return; }
  const edge = (z) => { const row = fp.filter((r) => r[1] <= z && z < r[3]); return row.length ? [Math.min(...row.map((r) => r[0])), Math.max(...row.map((r) => r[2]))] : null; };
  const steps = { west: [], east: [] };
  let last = null, lastZ = front;
  for (let z = front + 0.001; z < south; z += 0.002) {
    const e = edge(z);
    if (!e) continue;
    if (last) for (const [side, k] of [['west', 0], ['east', 1]]) if (Math.abs(e[k] - last[k]) > 1e-6) { steps[side].push({ dx: Math.abs(e[k] - last[k]), dz: z - lastZ[side] }); lastZ[side] = z; }
    if (!last) lastZ = { west: z, east: z };
    last = e;
  }
  for (const side of ['west', 'east']) {
    const st = steps[side];
    assert.ok(st.length >= 5, 'the ' + side + ' side of the bay is cut in ' + st.length + ' steps (a canted wall needs at least 5)');
    const big = st.filter((x) => x.dx > 0.34 || x.dz > 0.34);
    assert.deepEqual(big.map((x) => x.dx.toFixed(3) + ' x ' + x.dz.toFixed(3) + ' ft'), [], 'steps of the ' + side + ' side larger than a third of a foot');
  }
  t.diagnostic(fp.length + ' rectangles; bay ' + (south - front).toFixed(2) + ' ft deep in ' + steps.west.length + ' + ' + steps.east.length + ' steps of ' + Math.max(...steps.west.map((x) => x.dx)).toFixed(3) + ' x ' + Math.max(...steps.west.map((x) => x.dz)).toFixed(3) + ' ft at most');
});

test('every room has a sweep, bounds and a label point', (t) => {
  const ids = tour.rooms.map((r) => r.id);
  assert.deepEqual(ids.filter((id, i) => ids.indexOf(id) !== i), [], 'duplicate room ids');
  const tags = new Set(measurements.rooms.map((r) => r.id));
  const bad = [];
  for (const r of tour.rooms) {
    if (typeof r.label !== 'string' || !r.label) bad.push(r.id + ': label');
    if (!byId.has(r.sweep)) bad.push(r.id + ': sweep "' + r.sweep + '" does not exist');
    const b = r.bounds;
    if (!Array.isArray(b) || b.length !== 4 || !b.every(isNum) || b[0] >= b[2] || b[1] >= b[3]) bad.push(r.id + ': bounds');
    else if (!Array.isArray(r.at) || r.at[0] < b[0] || r.at[0] > b[2] || r.at[1] < b[1] || r.at[1] > b[3]) bad.push(r.id + ': label point outside the bounds');
    if (r.tag && !tags.has(r.tag)) bad.push(r.id + ': tag ' + r.tag + ' is not a measured room');
  }
  assert.deepEqual(bad, []);
  const empty = tour.rooms.filter((r) => !tour.sweeps.some((s) => s.room === r.id)).map((r) => r.id);
  if (empty.length) t.diagnostic('rooms seen only from a neighbouring sweep: ' + empty.join(', '));
});

test('highlights are sweeps, each once', () => {
  assert.deepEqual(tour.highlights.filter((id) => !byId.has(id)), [], 'unknown sweeps in highlights');
  assert.equal(new Set(tour.highlights).size, tour.highlights.length, 'duplicates in highlights');
});

// The reel shows one card per highlight, captioned with the sweep's label. Several sweeps of a room share
// a label ("Kitchen", "Living room", "Garage"): the reel must not show the same name twice.
test('the highlight reel starts at the entrance and names each place once', (t) => {
  assert.equal(tour.highlights[0], tour.start, 'the first highlight is the start sweep');
  const names = tour.highlights.map((id) => byId.get(id).label);
  assert.deepEqual(names.filter((n, i) => names.indexOf(n) !== i), [], 'captions that appear twice in the reel');
  assert.deepEqual(tour.highlights.filter((id) => byId.get(id).outdoor), [], 'highlights are rooms of the house');
  const shared = [...new Set(tour.sweeps.map((x) => x.label).filter((n, i, all) => all.indexOf(n) !== i))];
  t.diagnostic(tour.highlights.length + ' cards: ' + names.join(' | ') + (shared.length ? '; labels several sweeps share: ' + shared.join(', ') : ''));
});

test('panorama manifest: every sweep has an entry with at least one level', () => {
  assert.ok(manifest.nodes && typeof manifest.nodes === 'object', 'manifest.nodes');
  for (const l of LEVELS) assert.ok(isNum(manifest.widths[l]), 'manifest.widths.' + l);
  const bad = [];
  for (const s of tour.sweeps) {
    const e = manifest.nodes[s.id];
    if (!e) { bad.push(s.id + ': no manifest entry'); continue; }
    const levels = Object.keys(e.levels || {});
    if (!levels.length) bad.push(s.id + ': no level');
    for (const l of levels) if (!LEVELS.includes(l)) bad.push(s.id + ': unknown level ' + l);
    if (!isNum(e.offset)) bad.push(s.id + ': offset');
  }
  assert.deepEqual(bad, [], list(bad));
  const stale = Object.keys(manifest.nodes).filter((id) => !byId.has(id));
  assert.deepEqual(stale, [], 'manifest entries without a sweep');
});

test('panorama files exist on disk with the declared width and a 2:1 picture', (t) => {
  const bad = [];
  let files = 0;
  const count = {};
  for (const s of tour.sweeps) {
    const e = manifest.nodes[s.id];
    if (!e) continue;
    for (const [level, rel] of Object.entries(e.levels || {})) {
      const file = 'assets/panos/' + rel;
      if (!exists(file)) { bad.push(file + ': missing'); continue; }
      const size = webpSize(disk(file));
      if (!size) bad.push(file + ': not a WebP file');
      else if (size.width !== manifest.widths[level] || size.width !== size.height * 2) bad.push(file + ': ' + size.width + 'x' + size.height + ', expected ' + manifest.widths[level] + ' wide, 2:1');
      files++;
      count[level] = (count[level] || 0) + 1;
    }
    const thumb = path.posix.normalize('assets/panos/' + (e.thumb || '../thumbs/' + s.id + '.webp'));
    if (!exists(thumb)) bad.push(thumb + ': missing thumbnail');
  }
  assert.deepEqual(bad, [], list(bad));
  assert.ok(files >= tour.sweeps.length, 'at least one file per sweep');
  t.diagnostic('levels on disk: ' + JSON.stringify(count));
});

test('the server hands out the data files and every panorama level', { timeout: 120000 }, async () => {
  const urls = ['index.html', 'assets/data/tour.json', 'assets/data/measurements.json', 'assets/data/design.json', 'assets/panos/manifest.json', 'assets/plans/dimension-plan.svg', 'assets/model/house.glb', 'assets/exterior/manifest.json'];
  for (const s of tour.sweeps) {
    const e = manifest.nodes[s.id];
    if (!e) continue;
    for (const rel of Object.values(e.levels || {})) urls.push('assets/panos/' + rel);
    urls.push(path.posix.normalize('assets/panos/' + (e.thumb || '../thumbs/' + s.id + '.webp')));
  }
  const bad = [];
  for (const u of urls) {
    const r = await get(config.base + u, 'HEAD').catch((e) => ({ status: e.message }));
    if (r.status !== 200) bad.push(u + ': ' + r.status);
    else if (!(Number(r.headers['content-length']) > 0)) bad.push(u + ': empty');
  }
  assert.deepEqual(bad, [], list(bad));
  const served = JSON.parse((await get(config.base + 'assets/data/tour.json')).body.toString('utf8'));
  if (/^http:\/\/(127\.0\.0\.1|localhost)[:/]/.test(config.base)) assert.equal(served.version, tour.version, 'the server serves this checkout (tour.json version)');
});

test('measurements: unique ids, each item stands on a sweep and has a target on the plan', () => {
  const items = [...measurements.rooms, ...measurements.windows, ...measurements.doors];
  const ids = items.map((x) => x.id);
  assert.deepEqual(ids.filter((id, i) => ids.indexOf(id) !== i), [], 'duplicate measurement ids');
  assert.deepEqual(items.filter((x) => !byId.has(x.node)).map((x) => x.id + ' -> ' + x.node), [], 'items whose "Visit in 3D" sweep does not exist');
  const svg = fs.readFileSync(disk('assets/plans/dimension-plan.svg'), 'utf8');
  const hits = new Set([...svg.matchAll(/data-measure="([^"]+)"/g)].map((m) => m[1]));
  assert.deepEqual(ids.filter((id) => !hits.has(id)), [], 'items without a data-measure target in dimension-plan.svg');
  assert.deepEqual([...hits].filter((id) => !ids.includes(id)), [], 'plan targets without a measurement');
  for (const r of measurements.rooms) assert.ok(r.width_ft > 0 && r.depth_ft > 0 && r.area_sqft > 0, r.id + ' has a size');
  for (const o of [...measurements.windows, ...measurements.doors]) assert.ok(o.width > 0 && o.height > 0, o.id + ' has a size');
});

test('design views: tab order, pictures and links resolve', () => {
  const bad = [];
  const measured = new Set([...measurements.rooms, ...measurements.windows, ...measurements.doors].map((x) => x.id));
  for (const k of design.order) {
    const v = design.views[k];
    if (!v) { bad.push(k + ': in order but not in views'); continue; }
    for (const f of ['label', 'title', 'text']) if (typeof v[f] !== 'string' || !v[f]) bad.push(k + ': ' + f);
    if (v.image && !exists(v.image)) bad.push(k + ': image ' + v.image + ' missing');
    if (v.node && !byId.has(v.node)) bad.push(k + ': node ' + v.node + ' is not a sweep');
    if (v.opening && !measured.has(v.opening)) bad.push(k + ': opening ' + v.opening + ' is not measured');
    for (const ref of v.refs || []) {
      const file = design.references && design.references[ref];
      if (!file) bad.push(k + ': reference "' + ref + '" has no file');
      else if (!exists(file)) bad.push(k + ': reference file ' + file + ' missing');
    }
  }
  assert.deepEqual(bad, []);
});

test('exterior frames exist', () => {
  const m = read('assets/exterior/manifest.json');
  assert.ok(Array.isArray(m.frames) && m.frames.length >= 8, 'frames');
  const missing = [];
  for (const f of m.frames) for (const rel of [f.full, f.half]) if (!exists('assets/exterior/' + rel)) missing.push(rel);
  assert.deepEqual(missing, []);
});

test('the page is a slim shell stamped with the release of tour.json', () => {
  const html = fs.readFileSync(disk('index.html'), 'utf8');
  assert.ok(html.length < 100000, 'index.html is markup only (' + html.length + ' bytes)');
  assert.match(html, /<script type="module" src="assets\/js\/tour\/main\.js(\?v=[^"]*)?"/, 'index.html loads assets/js/tour/main.js as a module');
  const stamps = [...html.matchAll(/\?v=([^"'&\s]+)/g)].map((m) => m[1]);
  assert.ok(stamps.length >= 1, 'index.html stamps its files with ?v=');
  assert.deepEqual(stamps.filter((v) => v !== tour.version), [], 'every ?v= in index.html is tour.json version ' + tour.version);
  assert.equal(measurements.version, tour.version, 'measurements.json version');
  for (const f of ['main', 'viewer', 'inside', 'dollhouse', 'exterior', 'ui', 'dimensions', 'design', 'testapi', 'engine']) assert.ok(exists('assets/js/tour/' + f + '.js'), 'assets/js/tour/' + f + '.js');
  assert.ok(exists('assets/css/tour.css'), 'assets/css/tour.css');
});

// The model and the plan are fetched with their own content hash as ?v= (tour.json `files`, written by
// tools/web/build_site_data.py). A hash that does not match the file means the data was not rebuilt
// after the file changed: a returning visitor would keep the cached old model.
test('tour.json names the model and the plan by their content', (t) => {
  if (!tour.files) { t.diagnostic('tour.json has no `files` yet (it predates the content hashes): written by the next build_site_data.py run'); return; }
  const digest = (rel) => require('node:crypto').createHash('sha1').update(path.basename(rel) + '\0').update(fs.readFileSync(disk(rel))).digest('hex').slice(0, 12);
  for (const [key, rel] of [['model', 'assets/model/house.glb'], ['plan', 'assets/plans/dimension-plan.svg']]) {
    assert.ok(exists(rel), rel);
    assert.equal(tour.files[key], digest(rel), 'tour.json files.' + key + ' is the hash of ' + rel + ' (run tools/web/build_site_data.py after publishing it)');
  }
});

// ---- rooms inside rooms ----------------------------------------------------------------------------
// Room bounds are rectangles and may lie inside one another: the laundry closet is cut out of Bedroom 4's
// rectangle, and the rectangle of an open space reaches over its neighbours. A point belongs to the
// SMALLEST room that contains it (room_of in tools/web/build_site_data.py, roomAt in
// assets/js/tour/viewer.js).
const span = (b) => (b[2] - b[0]) * (b[3] - b[1]);                     // bounds [x0, z0, x1, z1]
const holds = (r, x, z, tol = 0) => x >= r.bounds[0] - tol && x <= r.bounds[2] + tol && z >= r.bounds[1] - tol && z <= r.bounds[3] + tol;
const roomAt = (x, z) => tour.rooms.filter((r) => holds(r, x, z)).sort((a, b) => span(a.bounds) - span(b.bounds))[0] || null;
const bearing = (from, x, z) => Math.atan2(x - from.p[0], -(z - from.p[2])) * 180 / Math.PI;      // yaw in degrees, 0 = north
const turn = (a, b) => Math.abs(((a - b + 540) % 360) - 180);                                    // degrees between two yaws

test('a sweep belongs to the smallest room that contains it; a room nobody stands in owns the sweep in front of it', (t) => {
  const stood = new Set(tour.sweeps.filter((s) => !s.outdoor).map((s) => roomAt(s.p[0], s.p[2])).filter(Boolean).map((r) => r.id));
  const bad = [];
  for (const s of tour.sweeps) {
    if (s.outdoor) continue;
    const at = roomAt(s.p[0], s.p[2]);
    if (!at || s.room === at.id) continue;             // (in a doorway, between two rooms: the nearest one)
    const own = tour.rooms.find((r) => r.id === s.room);
    // the only other case: the sweep in front of a room that holds no sweep, named by that room
    if (!own || stood.has(own.id) || own.sweep !== s.id) bad.push(s.id + ': room "' + s.room + '", stands in "' + at.id + '"');
  }
  assert.deepEqual(bad, []);
  const nested = tour.rooms.filter((r) => tour.rooms.some((o) => o !== r && span(o.bounds) > span(r.bounds) && holds(o, r.bounds[0], r.bounds[1], 0.01) && holds(o, r.bounds[2], r.bounds[3], 0.01)));
  const vacant = tour.rooms.filter((r) => !stood.has(r.id));
  t.diagnostic('rooms inside another room\'s rectangle: ' + (nested.map((r) => r.id).join(', ') || 'none') + '; rooms nobody stands in: ' + (vacant.map((r) => r.id + ' (seen from ' + r.sweep + ')').join(', ') || 'none'));
  // such a room is entered on its own sweep, which therefore has to see it: not farther than 8 ft from it
  for (const r of vacant) {
    const s = byId.get(r.sweep);
    const d = Math.hypot(Math.max(r.bounds[0] - s.p[0], 0, s.p[0] - r.bounds[2]), Math.max(r.bounds[1] - s.p[2], 0, s.p[2] - r.bounds[3]));
    assert.ok(d <= 8, r.id + ': its sweep ' + s.id + ' stands ' + d.toFixed(1) + ' ft from it');
  }
});

// A target of the Dimensions plan that lies inside a larger one (the closet inside Bedroom 4, a skylight
// inside its room) must be drawn after it, or the larger one takes its clicks.
test('plan targets: a target inside a larger one lies on top of it', () => {
  const svg = fs.readFileSync(disk('assets/plans/dimension-plan.svg'), 'utf8');
  const hits = [...svg.matchAll(/<rect\b([^>]*\bdata-measure="([^"]+)"[^>]*)>/g)].map((m) => {
    const num = (k) => Number((new RegExp('(?:^|\\s)' + k + '="(-?[\\d.]+)"').exec(m[1]) || [])[1]);      // (not stroke-width)
    return { id: m[2], x: num('x'), y: num('y'), w: num('width'), h: num('height') };
  });
  assert.ok(hits.length > 0 && hits.every((h) => [h.x, h.y, h.w, h.h].every(isNum) && h.w > 0 && h.h > 0), 'the targets are rectangles with a size');
  const under = [];
  hits.forEach((a, i) => hits.forEach((b, j) => {
    const cx = a.x + a.w / 2, cy = a.y + a.h / 2;
    if (i < j && a.w * a.h < b.w * b.h && cx > b.x && cx < b.x + b.w && cy > b.y && cy < b.y + b.h) under.push(a.id + ' lies under ' + b.id);
  }));
  assert.deepEqual(under, []);
});

// ---- the laundry closet (owner's fifth round, 2026-11-20) ---------------------------------------------
// It is cut out of Bedroom 4's north-east corner and opens east onto the foyer. Since the nineteenth round
// (sheet A2.1: "W / D", 3'-0" x 3'-0") it has one hinged door, 2'-4" x 6'-8", hung on the jamb nearer the
// bedroom door and shown open 45 degrees; until then it had a pair of narrow doors in a 2'-6" opening.
// Nobody can stand in it, so it is seen from the sweep LC in the foyer, which stands on the open side of the
// leaf. The ids the design names are M13 (room), D17 (door) and LC (sweep and design view); everything else
// is read from the data and held to the rule, not to coordinates.
test('laundry closet: room M13 is just large enough for the stacked pair and has the door D17 in one of its sides', () => {
  const room = measurements.rooms.find((r) => r.id === 'M13');
  assert.ok(room, 'measurements.json has room M13');
  assert.match(room.name, /laundry/i);
  const [x0, x1, z0, z1] = room.bounds_ft, sx = x1 - x0, sz = z1 - z0;
  // a stacked 27 in pair, 30 1/4 in deep with its hoses: at least 2'-6" each way, and no more than about 3.2 ft
  assert.ok(Math.min(sx, sz) >= 2.5 && Math.max(sx, sz) <= 3.2, 'clear size between 2\'-6" and about 3.2 ft each way, got ' + sx.toFixed(3) + ' x ' + sz.toFixed(3));
  // width (across the doors) and depth are the two sides of the bounds, in either order
  const named = [room.width_ft, room.depth_ft].sort(), sides = [sx, sz].sort();
  assert.ok(Math.abs(named[0] - sides[0]) < 0.02 && Math.abs(named[1] - sides[1]) < 0.02, 'width and depth are the sides of the bounds: ' + named + ' against ' + sides.map((v) => v.toFixed(3)));
  assert.ok(Math.abs(room.area_sqft - sx * sz) < 0.15, 'area ' + room.area_sqft + ' sq ft is width x depth');
  assert.ok((measurements.audit || []).some((a) => a.id === 'M13' || /laundry/i.test(a.name)), 'the room table (audit) lists the laundry closet');
  const door = measurements.doors.find((d) => d.id === 'D17');
  assert.ok(door, 'measurements.json has door D17');
  assert.match(door.name, /laundry/i);
  assert.ok(Math.abs(door.width - 2.333) < 0.02 && Math.abs(door.height - 6.67) < 0.1, 'opening 2\'-4" x 6\'-8" (sheet A2.1; 2\'-6" until the nineteenth round), got ' + door.width + ' x ' + door.height);
  assert.ok(door.leaf === 'hinged' && /one leaf/i.test(door.type) && !/pair|leaves/i.test(door.type), 'one hinged leaf, no longer a pair ("' + door.type + '")');
  assert.ok(Math.abs(door.end - door.start - door.width) < 0.02, 'start and end of the opening are its width apart');
  // the opening lies in one side of the room: within that side's length, in the wall just outside it
  const along = door.axis === 'z' ? [z0, z1] : [x0, x1], across = door.axis === 'z' ? [x0, x1] : [z0, z1];
  assert.ok(door.start >= along[0] - 0.05 && door.end <= along[1] + 0.05, 'the opening (' + door.start + ' .. ' + door.end + ') lies within the side of the room (' + along + ')');
  const out = door.c < across[0] ? across[0] - door.c : door.c - across[1];
  assert.ok(out > 0 && out <= 0.5, 'the door line is in the wall of one side of the room (' + out.toFixed(3) + ' ft outside the clear face)');
  assert.ok(door.width <= (along[1] - along[0]) + 0.01, 'the doors are not wider than the closet');
  // both on the plan
  const svg = fs.readFileSync(disk('assets/plans/dimension-plan.svg'), 'utf8');
  for (const id of ['M13', 'D17']) assert.ok(svg.includes('data-measure="' + id + '"'), 'dimension-plan.svg has a target for ' + id);
});

test('laundry closet: carved out of Bedroom 4\'s north-east corner, opening east onto the foyer', () => {
  const tr = tour.rooms.find((r) => r.tag === 'M13');
  assert.ok(tr, 'tour.json has a room with tag M13');
  assert.match(tr.label, /laundry/i);
  const m = measurements.rooms.find((r) => r.id === 'M13'), [x0, x1, z0, z1] = m.bounds_ft;
  assert.deepEqual(tr.bounds.map((v) => v.toFixed(3)), [x0, z0, x1, z1].map((v) => v.toFixed(3)), 'tour.json and the schedule give the closet the same bounds');
  // inside the rectangle of the room named Bedroom 4, in its north-east corner (x east, z south)
  const host = tour.rooms.find((r) => r !== tr && /^bedroom 4$/i.test(r.label));
  assert.ok(host, 'tour.json has the room "Bedroom 4"');
  assert.ok(holds(host, tr.bounds[0], tr.bounds[1], 0.01) && holds(host, tr.bounds[2], tr.bounds[3], 0.01), 'the closet lies inside Bedroom 4\'s rectangle (' + tr.bounds + ' in ' + host.bounds + ')');
  assert.ok(Math.abs(tr.bounds[2] - host.bounds[2]) < 0.01 && Math.abs(tr.bounds[1] - host.bounds[1]) < 0.01, 'in its north-east corner: the east and north sides coincide');
  assert.ok(span(tr.bounds) < span(host.bounds) / 5, 'and takes a small part of it');
  assert.equal(roomAt(tr.at[0], tr.at[1]).id, tr.id, 'a point in the closet belongs to the closet, not to Bedroom 4 (the smallest room wins)');
  const hostM = measurements.rooms.find((r) => r.id === host.tag);
  assert.ok(hostM.area_sqft < hostM.width_ft * hostM.depth_ft - span(tr.bounds) + 0.01, 'Bedroom 4\'s area (' + hostM.area_sqft + ' sq ft) leaves the closet out');
  // the doors are in the east side, and beyond them is the foyer
  const door = measurements.doors.find((d) => d.id === 'D17');
  assert.ok(door.axis === 'z' && door.c > x1, 'the doors D17 are in the closet\'s east side');
  const beyond = roomAt(door.c + 1, (door.start + door.end) / 2);
  assert.ok(beyond && /foyer/i.test(beyond.label), 'one foot east of the doors is the foyer, got ' + (beyond && beyond.label));
});

test('laundry closet: the sweep LC stands in the foyer on the open side of the door, sees the closet through the opening and looks at it', () => {
  const tr = tour.rooms.find((r) => r.tag === 'M13'), room = measurements.rooms.find((r) => r.id === 'M13'), door = measurements.doors.find((d) => d.id === 'D17');
  assert.equal(tr.sweep, 'LC', 'the closet is seen from the sweep LC');
  assert.equal(room.node, 'LC', '"Visit in 3D" of M13 goes to LC');
  assert.equal(door.node, 'LC', '"Visit in 3D" of D17 goes to LC');
  const s = byId.get('LC');
  assert.ok(s && !s.outdoor, 'LC is an indoor sweep');
  assert.ok(!holds(tr, s.p[0], s.p[2], 0.3), 'nobody can stand in the closet: LC stands outside it');
  // the middle of the opening on the plan, and which way is out
  const mid = (door.start + door.end) / 2, dx = door.axis === 'z' ? door.c : mid, dz = door.axis === 'z' ? mid : door.c;
  const d = Math.hypot(s.p[0] - dx, s.p[2] - dz);
  assert.ok(d >= 2 && d <= 6, 'LC stands 2 to 6 ft from the door, got ' + d.toFixed(2) + ' ft');
  const outward = Math.sign(door.c - (door.axis === 'z' ? tr.at[0] : tr.at[1])), off = (door.axis === 'z' ? s.p[0] : s.p[2]) - door.c;
  assert.ok(off * outward > 0, 'on the side the door opens to, not behind the closet');
  // One leaf since the nineteenth round, hung on one jamb and shown open 45 degrees into the foyer (until then a
  // pair of narrow doors, open flat against the wall): seen from the opening's axis the leaf covers half of the
  // stacked pair, so the stop stands on the leaf's open side, toward the free jamb. The rule: it stands no
  // further beside the opening's axis than the door is wide; its line of sight to the middle of the closet
  // passes through the opening, 0.3 ft clear of both jambs; and that line does not meet the open leaf.
  const side = (door.axis === 'z' ? s.p[2] : s.p[0]) - mid;
  assert.ok(Math.abs(side) <= door.width, 'in front of the opening or just beside it (' + side.toFixed(2) + ' ft off its axis, the door is ' + door.width + ' ft wide)');
  const sight = through(s, { p: [tr.at[0], 0, tr.at[1]] }, door);
  assert.ok(sight.ok, 'the line of sight from LC to the middle of the closet passes through the opening, clear of both jambs (it crosses the door line at ' + sight.at.toFixed(2) + ', opening ' + door.start + ' .. ' + door.end + ')');
  assert.ok(Array.isArray(door.staged) && door.staged.length === 4 && door.deg > 0 && door.deg < 90 && /north|south|east|west/.test(door.hinge), 'the schedule gives the leaf as it is shown: its hinge jamb (' + door.hinge + '), its angle (' + door.deg + ' degrees) and its place in plan');
  // the open leaf in plan: from the hinge, on the door line at the hinge jamb, to the far corner of its box
  const [lx0, lx1, lz0, lz1] = door.staged, low = /north|west/.test(door.hinge);
  const hinge = door.axis === 'z' ? [outward > 0 ? lx0 : lx1, low ? lz0 : lz1] : [low ? lx0 : lx1, outward > 0 ? lz0 : lz1];
  const tip = door.axis === 'z' ? [outward > 0 ? lx1 : lx0, low ? lz1 : lz0] : [low ? lx1 : lx0, outward > 0 ? lz1 : lz0];
  assert.ok(!crosses([s.p[0], s.p[2]], tr.at, hinge, tip), 'and it does not meet the open leaf, which stands from (' + hinge + ') to (' + tip + ')');
  assert.ok(side * (low ? 1 : -1) > 0, 'LC stands toward the free jamb, the ' + (low ? (door.axis === 'z' ? 'south' : 'east') : (door.axis === 'z' ? 'north' : 'west')) + ' one, away from the hinge');
  const away = turn(s.yaw, bearing(s, dx, dz));
  assert.ok(away <= 15, 'LC opens looking at the doorway (' + away.toFixed(1) + ' degrees off)');
  assert.ok(s.pitch <= 0 && s.pitch >= -25, 'level or a little down, so that both stacked units are in the picture (pitch ' + s.pitch + ')');
  // the sweep in front of the closet is the closet's: room chip, reel, a click on the room
  assert.equal(s.room, tr.id, 'LC belongs to the closet');
  assert.match(s.label, /laundry/i, 'and is named after it');
  assert.ok(tour.highlights.includes('LC'), 'the highlight reel has the laundry closet');
  assert.ok(s.links.length >= 2, 'it is a place on the way, not a dead end (links ' + s.links.join(', ') + ')');
  const standing = roomAt(s.p[0], s.p[2]);
  assert.ok(standing && /foyer/i.test(standing.label), 'LC stands in the foyer, got ' + (standing && standing.label));
});

test('design sheet: the view "LC" and the owner\'s rounds describe the closet at Bedroom 4 and the table at the island', () => {
  assert.ok(design.order.includes('LC') && design.views.LC, 'design.json has the view LC in its tab order');
  const v = design.views.LC;
  assert.match(v.label, /laundry/i);
  assert.ok(exists(v.image), 'the Laundry still exists: ' + v.image);
  assert.equal(v.node, 'LC', 'its "Walk into this room" goes to LC');
  assert.equal(v.opening, 'M13', 'its "Opening details" show M13');
  assert.match(v.title + ' ' + v.text, /bedroom 4/i, 'the text places the closet at Bedroom 4');
  assert.match(v.title + ' ' + v.text, /foyer/i, 'and says that it opens onto the foyer');
  assert.match(v.text, /single door, 2′4″ × 6′8″,[^.]*shown half open, at 45 degrees, into the foyer/i, 'behind a single door, 2′4″ × 6′8″, shown half open, at 45 degrees (nineteenth round)');
  assert.match(v.text, /3′0″ wide and 3′0″ deep inside, as the architect draws it/i, 'the closet is 3′0″ wide and 3′0″ deep inside, as the architect draws it');
  assert.doesNotMatch(v.title + ' ' + v.text, /pair of|two doors|double doors|2′10″|2′6″/i, 'no word of the pair of doors or of the earlier sizes');
  // no view still tells the fourth round's story, the closet in the kitchen's corner ("dishwasher" is not a washer)
  const stale = Object.entries(design.views).filter(([, o]) => /laundry|\bwasher\b/i.test(o.title + ' ' + o.text) && /kitchen/i.test(o.title + ' ' + o.text)).map(([k]) => k);
  assert.deepEqual(stale, [], 'views that mention the laundry closet together with the kitchen');
  // the rounds of owner's changes: numbered 1.., the laundry closet in the fourth, moved to Bedroom 4 in a later one
  const rounds = design.owner_changes || [];
  assert.deepEqual(rounds.map((r) => r.round), rounds.map((_, i) => i + 1), 'rounds are numbered from 1 without a gap');
  const about = rounds.filter((r) => r.changes.some((c) => /laundry|\bwasher\b/i.test(c)));
  assert.ok(about.some((r) => r.round === 4), 'the fourth round mentions the laundry closet (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  // the rounds that say where the closet is: the fourth built it in the kitchen's corner, the fifth moved it to
  // Bedroom 4, and no later round moves it
  const placing = about.filter((r) => r.changes.some((c) => /laundry|\bwasher\b/i.test(c) && /kitchen|bedroom 4/i.test(c)));
  const last = placing[placing.length - 1];
  assert.ok(last.round >= 5 && last.changes.some((c) => /laundry|\bwasher\b/i.test(c) && /bedroom 4/i.test(c)), 'the latest round that places the laundry closet (round ' + last.round + ') puts it at Bedroom 4');
  assert.ok(last.changes.some((c) => /dining table/i.test(c) && /island/i.test(c)), 'the same round moves the dining table to the island (round ' + last.round + ')');
  // the nineteenth round keeps the closet in that corner and rebuilds it to the architect's sheet: 3'-0" x 3'-0"
  // behind one hinged door of 2'-4", shown open 45 degrees; the dining table stands between the living room and
  // the island; the fifth round's entries keep their words and say so
  const latest = about[about.length - 1];
  assert.equal(latest.round, 19, 'the latest round about the laundry closet is the nineteenth');
  const mine = latest.changes.filter((c) => /^laundry closet/i.test(c));
  assert.equal(mine.length, 1, 'with one entry about it');
  assert.ok(/3'-0" x 3'-0" clear/.test(mine[0]) && /one hinged door \(2'-4"\)/.test(mine[0]) && /shown open 45 degrees/.test(mine[0]) && /it had a pair of narrow doors/.test(mine[0]), 'which gives its size 3\'-0" x 3\'-0", its one hinged door of 2\'-4", shown open 45 degrees, and says that it had a pair of narrow doors: "' + mine[0] + '"');
  assert.doesNotMatch(mine[0], /kitchen/i, 'and does not move it');
  assert.ok(latest.changes.some((c) => /dining table stands between the living room and the island/i.test(c)), 'the nineteenth round puts the dining table between the living room and the island');
  const fifth = rounds.find((r) => r.round === 5);
  assert.ok(fifth.changes.some((c) => /^laundry closet moved out of the kitchen/i.test(c) && /Superseded in part by the nineteenth round: the closet stays in that corner, 3'-0" x 3'-0" clear behind one hinged door of 2'-4"/.test(c)), 'the fifth round\'s entry about the closet keeps its words and says what the nineteenth made of it');
  assert.ok(fifth.changes.some((c) => /^dining table moved/i.test(c) && /Superseded by the nineteenth round: the table stands between the living room and the island/.test(c)), 'and so does its entry about the dining table');
});

// ---- the primary suite (owner's tenth round, 2026-11-30; as the architect's sheet A2.1 draws it since the
// nineteenth round, 2026-12-10) ------------------------------------------------------------------------
// The suite is four rooms, as the owner's hand-marked plan sizes/newOptionB.jpg laid them out in the tenth
// round and as sheet A2.1 of sizes/latestDesign.pdf sizes them now: the bedroom (11'-1" x 13'-0"), the
// vestibule behind the suite door (4'-8" wide; 4'-7" until the nineteenth round), the walk-in closet
// (6'-0" x 5'-0"; 6'-1" x 5'-0" until then) and the bathroom (9'-6" x 9'-5"). From the vestibule the bedroom
// is open to the north and the bathroom's hinged door is in its south side; the closet is a dead end, no way
// to the bathroom. Its one door D18 is in its north side, the bedroom's south wall, and faces the bedroom
// (owner's fourteenth round, 2026-12-03: "the walkin closet in primary bedroom is facing the bed"): one walks
// into the closet from the bedroom. Since the nineteenth round every leaf hangs as the sheet draws it: D18 is a
// hinged door that swings into the closet (a pocket door until then), the suite door D09 swings into the
// vestibule (out into the hall from the tenth round to the eighteenth), and the bathroom's door D08 hangs on
// its east jamb and swings into the bathroom (on its west jamb, into the vestibule, until then). The hall
// closet of the ninth round is gone; its place is the bathroom's linen cabinet behind a flush front (an open
// linen niche from the tenth round to the eighteenth). The bathroom's window is the sheet's 3'-0" x 5'-0"
// casement in obscure glass over the tub, and the house has the four skylights the set draws: over the
// primary bathroom's tub, over the dining area and two in the foyer; none over the kitchen sink. The ids the
// design names are M01, M03, M05, M14 (rooms), D08, D09, D10, D18 (doors), W13, W14, W15, the skylights W20 to
// W23, the ids that left (M15, D19, W16, W18, W19; W06 and W10 in the nineteenth round), W11, the shower
// window of another bathroom, and D05, that bathroom's door; rooms are also found by their names, sweeps by
// where they stand. Sizes are held to the sheet's figures, positions to the rule (which side, which room
// beyond), not to coordinates.
const primarySuite = () => {
  const m = (id) => measurements.rooms.find((r) => r.id === id), t = (tag) => tour.rooms.find((r) => r.tag === tag), d = (id) => measurements.doors.find((x) => x.id === id);
  return { bed: m('M01'), bath: m('M03'), closet: m('M05'), nook: m('M14'), tBed: t('M01'), tBath: t('M03'), tCloset: t('M05'), tNook: t('M14'), door: d('D18'), bathDoor: d('D08') };
};
const sides = (r) => [r.bounds_ft[1] - r.bounds_ft[0], r.bounds_ft[3] - r.bounds_ft[2]];          // bounds_ft [x0, x1, z0, z1] -> [east-west, north-south]
const standing = (room) => tour.sweeps.filter((s) => !s.outdoor && holds(room, s.p[0], s.p[2]));    // sweeps that stand in a room of tour.json
const named = (re) => tour.rooms.find((r) => re.test(r.label));
// The open space that holds the living room. Since the nineteenth round the dining table stands in it too, between
// the living room and the island, and the room's name on the page says so: "Living + dining" (it was "Living
// room", and the kitchen's rectangle, which holds no dining table any more, "Kitchen + dining"). The stops keep
// their labels, so the reel's card of this room is still "Living room".
const LIVING = /^living \+ dining$/i;
// doors of the schedule in one side of a room (bounds_ft): in the wall just outside its clear face, or on
// the face itself where the room is open to its neighbour without a wall (the vestibule to the bedroom)
function doorsIn(room, side) {
  const [x0, x1, z0, z1] = room.bounds_ft;
  const axis = side === 'east' || side === 'west' ? 'z' : 'x', face = { west: x0, east: x1, north: z0, south: z1 }[side], out = side === 'east' || side === 'south' ? 1 : -1;
  const along = axis === 'z' ? [z0, z1] : [x0, x1];
  return measurements.doors.filter((d) => d.axis === axis && (d.c - face) * out > -0.01 && (d.c - face) * out <= 0.5 && d.start >= along[0] - 0.05 && d.end <= along[1] + 0.05);
}
// Where the straight step between two sweeps crosses the line of a door: {ok, at}; ok when that is inside
// the opening, `clear` ft from either jamb.
function through(a, b, door, clear = 0.3) {
  const across = door.axis === 'z' ? 0 : 2, along = door.axis === 'z' ? 2 : 0;
  const k = (door.c - a.p[across]) / (b.p[across] - a.p[across]), at = a.p[along] + (b.p[along] - a.p[along]) * k;
  return { ok: k > 0 && k < 1 && at > door.start + clear && at < door.end - clear, at };
}
// True when the straight segments a-b and c-d cross (points [x, z]).
function crosses(a, b, c, d) {
  const turnOf = (p, q, r) => (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]);
  return turnOf(a, b, c) * turnOf(a, b, d) < 0 && turnOf(c, d, a) * turnOf(c, d, b) < 0;
}
const planHas = (...ids) => { const svg = fs.readFileSync(disk('assets/plans/dimension-plan.svg'), 'utf8'); return ids.filter((id) => !svg.includes('data-measure="' + id + '"')); };
// the rectangle of a skylight on the plan: [x0, x1, z0, z1] (start .. end along x, `height` along z about p)
const skyBox = (w) => [w.start, w.end, w.p[2] - w.height / 2, w.p[2] + w.height / 2];
const overlaps = (box, b) => box[0] < b[2] && box[1] > b[0] && box[2] < b[3] && box[3] > b[1];      // a skyBox against a room's bounds [x0, z0, x1, z1] of tour.json

test('primary suite: the primary bedroom M01 is 13\'-0" deep and 11\'-1" wide, open to the vestibule at its south-east corner', (t) => {
  const { bed, tBed, nook, tNook, tCloset } = primarySuite();
  assert.ok(bed && tBed, 'measurements.json and tour.json have room M01');
  assert.match(bed.name, /^primary bedroom$/i);
  assert.match(tBed.label, /^primary bedroom$/i);
  const [sx, sz] = sides(bed);
  assert.ok(Math.abs(sz - 13) <= 0.1, '13\'-0" deep (Option B), got ' + sz.toFixed(3) + ' ft');
  assert.ok(Math.abs(sx - 11.083) <= 0.1, '11\'-1" wide, got ' + sx.toFixed(3) + ' ft');
  assert.ok(Math.abs(bed.width_ft - sx) < 0.02 && Math.abs(bed.depth_ft - sz) < 0.02, 'width and depth are the sides of the bounds');
  assert.ok(Math.abs(bed.area_sqft - sx * sz) < 0.15, 'area ' + bed.area_sqft + ' sq ft is width x depth');
  assert.ok((measurements.audit || []).some((a) => a.id === 'M01' && Math.abs(a.depth_ft - 13) <= 0.1), 'the room table (audit) gives it the same depth');
  const [x0, x1, z0, z1] = bed.bounds_ft;
  assert.deepEqual(tBed.bounds.map((v) => v.toFixed(3)), [x0, z0, x1, z1].map((v) => v.toFixed(3)), 'tour.json and the schedule give the bedroom the same bounds');
  // its south side: the opening to the vestibule at the east end, a wall with the closet behind it west of that,
  // and in that wall the closet's door D18 (fourteenth round: the closet's door faces the bedroom; a hinged door
  // since the nineteenth round, a pocket door until then)
  const south = doorsIn(bed, 'south'), closetDoor = south.filter((d) => d.id === 'D18');
  assert.equal(closetDoor.length, 1, 'the closet\'s door D18 is in the bedroom\'s south side (' + south.map((d) => d.id).join(', ') + ')');
  assert.ok(closetDoor[0].leaf === 'hinged' && /hinged/i.test(closetDoor[0].type) && !/pocket|sliding/i.test(closetDoor[0].type), 'it is a hinged door, no longer a pocket door ("' + closetDoor[0].type + '")');
  assert.equal(south.length, 2, 'one opening and one door in its south side (' + south.map((d) => d.id).join(', ') + ')');
  const open = south.find((d) => !closetDoor.includes(d));
  assert.ok(closetDoor[0].end < open.start, 'D18 is west of the opening to the vestibule (' + closetDoor[0].start + ' .. ' + closetDoor[0].end + ' against ' + open.start + ' .. ' + open.end + ')');
  assert.equal(roomAt((closetDoor[0].start + closetDoor[0].end) / 2, z1 + 1).id, tCloset.id, 'one foot south of that door is the walk-in closet');
  assert.match(bed.note, /hinged door D18 is in the south wall[^.]*swings into the closet/i, 'the bedroom\'s note names the closet\'s hinged door in its south wall, which swings into the closet');
  assert.match(open.type, /no door/i, open.id + ' is an open connection, not a door');
  assert.ok(Math.abs(open.end - x1) < 0.05, 'at the east end of the south side (' + open.start + ' .. ' + open.end + ', the room ends at ' + x1 + ')');
  assert.ok(nook && Math.abs(open.width - sides(nook)[0]) < 0.1, 'as wide as the vestibule');
  assert.equal(roomAt((open.start + open.end) / 2, z1 + 1).id, tNook.id, 'one foot south of the opening is the vestibule');
  assert.equal(roomAt(x0 + 1, z1 + 1).id, tCloset.id, 'behind the rest of the south wall is the walk-in closet');
  // the sweeps of the bedroom stand in it and are named after it
  const here = standing(tBed);
  assert.ok(here.length >= 3 && here.some((s) => s.id === tBed.sweep) && here.some((s) => s.id === bed.node), 'sweeps stand in the bedroom, the room\'s own (' + tBed.sweep + ') and the schedule\'s (' + bed.node + ') among them');
  for (const s of here) assert.ok(s.room === tBed.id && /^primary bedroom$/i.test(s.label), s.id + ' belongs to the bedroom and is named after it');
  assert.deepEqual(planHas('M01', open.id), [], 'targets missing in dimension-plan.svg');
  t.diagnostic('bedroom ' + sx.toFixed(3) + ' x ' + sz.toFixed(3) + ' ft, sweeps ' + here.map((s) => s.id).join(' ') + ', open to the vestibule through ' + open.id);
});

test('primary suite: the walk-in closet M05 is a room of 6\'-0" x 5\'-0" whose only door is the hinged door D18, in its north side, facing the bedroom', () => {
  const { closet, tCloset, tBed, door, bathDoor } = primarySuite();
  assert.ok(closet, 'measurements.json has room M05');
  assert.match(closet.name, /walk-in closet/i, 'M05 is named after what it is');
  assert.doesNotMatch(closet.name + ' ' + closet.note, /dressing area|open wardrobe/i, 'nothing of the open dressing area is left in its entry');
  const [sx, sz] = sides(closet);
  assert.ok(Math.abs(sx - 6) <= 0.02 && Math.abs(sz - 5) <= 0.02, 'clear size 6\'-0" x 5\'-0" (sheet A2.1; 6\'-1" x 5\'-0" from the tenth round to the eighteenth), got ' + sx.toFixed(3) + ' x ' + sz.toFixed(3));
  assert.ok(Math.abs(closet.width_ft - sx) < 0.02 && Math.abs(closet.depth_ft - sz) < 0.02, 'width and depth are the sides of the bounds');
  assert.ok(Math.abs(closet.area_sqft - sx * sz) < 0.15, 'area ' + closet.area_sqft + ' sq ft is width x depth');
  assert.ok((measurements.audit || []).some((a) => a.id === 'M05' && /walk-in closet/i.test(a.name)), 'the room table (audit) lists it under that name');
  // the same room in tour.json
  assert.ok(tCloset, 'tour.json has a room with tag M05');
  assert.match(tCloset.label, /^walk-in closet$/i);
  const [x0, x1, z0, z1] = closet.bounds_ft;
  assert.deepEqual(tCloset.bounds.map((v) => v.toFixed(3)), [x0, z0, x1, z1].map((v) => v.toFixed(3)), 'tour.json and the schedule give the closet the same bounds');
  // one door: D18 from the bedroom, in the north side (the bedroom's south wall). Since the nineteenth round it is
  // a hinged door, hung on its east jamb and swinging into the closet, as sheet A2.1 draws it (a sliding pocket
  // door until then). The door's row gives the leaf, its hinge and its swing; that it is the closet's only door
  // is told in the closet's own entry.
  assert.ok(door, 'measurements.json has door D18');
  assert.match(door.name, /closet/i);
  assert.ok(door.leaf === 'hinged' && /hinged/i.test(door.type) && !/pocket|sliding/i.test(door.name + ' ' + door.type), 'D18 is a hinged door, no longer a pocket door ("' + door.type + '")');
  assert.match(closet.note, /D18[^.]*its only door/i, 'and the closet\'s entry in the schedule says that D18 is its only door');
  assert.ok(doorsIn(closet, 'north').includes(door), 'D18 lies in the closet\'s north side, in the wall just outside its clear face (axis ' + door.axis + ', line ' + door.c + ', ' + door.start + ' .. ' + door.end + ')');
  assert.equal(roomAt((door.start + door.end) / 2, door.c - 1).id, tBed.id, 'one foot north of the door is the primary bedroom: the door faces the bedroom');
  assert.ok(door.hinge === 'east' && door.swing === 'south' && /east jamb/i.test(door.type) && /into the closet/i.test(door.type) && !/vestibule|east wall/i.test(door.type), 'its entry says that it hangs on the east jamb and swings south into the closet, and names neither the vestibule nor the east wall ("' + door.type + '")');
  assert.ok(/from the primary bedroom/i.test(closet.note) && !/from the vestibule|east wall, its only door/i.test(closet.note), 'the closet\'s note says that it is entered from the bedroom');
  assert.match(closet.note, /hanging rods and shelves on the west and south walls/i, 'and that rods and shelves line the west and south walls');
  assert.doesNotMatch(closet.note, /tower|open shelves|pocket/i, 'with no word of the drawer tower, the open shelves or the pocket door, which the nineteenth round took out');
  assert.ok(door.start > x0 && door.end < x1, 'within the width of that side (' + door.start + ' .. ' + door.end + ' in ' + x0 + ' .. ' + x1 + ')');
  assert.ok(door.width >= 2.3 && door.width <= 3 && Math.abs(door.end - door.start - door.width) < 0.02, 'a single door, 2\'-4" to 3\'-0" wide, got ' + door.width);
  assert.ok(Math.abs(door.height - 6.67) < 0.1, 'head at 6\'-8"');
  const doors = ['north', 'east', 'south', 'west'].flatMap((side) => doorsIn(closet, side).map((d) => side + ' ' + d.id));
  assert.deepEqual(doors, ['north D18'], 'D18 is the closet\'s only door: none in its east, south or west side');
  // the bathroom's door is no door of the closet any more: it is hinged, and east of the closet's east wall
  assert.ok(bathDoor, 'measurements.json has door D08');
  assert.ok(bathDoor.axis === 'x' && bathDoor.start > x1, 'D08 lies east of the closet (' + bathDoor.start + ' .. ' + bathDoor.end + ', the closet ends at ' + x1 + ')');
  assert.doesNotMatch(closet.note, /bathroom|D08/i, 'the closet\'s note names no way to the bathroom: D18 is its only door');
  // no window (the plan shows none): no opening of the west wall meets the closet
  const lit = measurements.windows.filter((w) => w.axis === 'z' && Math.abs(w.c - x0) < 0.6 && w.end > z0 && w.start < z1).map((w) => w.id);
  assert.deepEqual(lit, [], 'windows in the closet\'s west wall');
  assert.deepEqual(planHas('M05', 'D18'), [], 'targets missing in dimension-plan.svg');
});

test('primary suite: a sweep stands in the walk-in closet; the closet is a dead end, reached from the bedroom through D18 and from nowhere else', (t) => {
  const { closet, tCloset, tNook, tBed, tBath, door } = primarySuite();
  const inCloset = standing(tCloset);
  assert.ok(inCloset.length >= 1, 'a sweep stands inside the closet (a room one can walk into)');
  for (const s of inCloset) {
    assert.equal(s.room, tCloset.id, s.id + ' belongs to the closet');
    assert.match(s.label, /walk-in closet/i, s.id + ' is named after it (the room chip, the reel)');
  }
  assert.ok(inCloset.some((s) => s.id === tCloset.sweep), 'the closet is entered on a sweep that stands in it (' + tCloset.sweep + ')');
  assert.ok(inCloset.some((s) => s.id === closet.node), '"Visit in 3D" of M05 stands in the closet (' + closet.node + ')');
  const beside = byId.get(door.node), at = beside && roomAt(beside.p[0], beside.p[2]);
  assert.ok(at && (at.id === tCloset.id || at.id === tBed.id), '"Visit in 3D" of D18 stands on one side of the door, got ' + door.node + ' in ' + (at && at.label));
  // every link that leaves the closet goes through D18 into the bedroom; none leads to the vestibule or the bathroom
  const out = [];
  for (const s of inCloset) for (const id of s.links) {
    const o = byId.get(id);
    if (holds(tCloset, o.p[0], o.p[2])) continue;
    const far = roomAt(o.p[0], o.p[2]);
    assert.ok(far && far.id !== tBath.id, 'the link ' + s.id + '-' + id + ' does not lead to the bathroom: the door between closet and bathroom is gone');
    assert.equal(far.id, tBed.id, 'the link ' + s.id + '-' + id + ' leads to the bedroom (the wall to the vestibule is closed), got ' + far.label);
    const x = through(s, o, door);
    assert.ok(x.ok, 'the link ' + s.id + '-' + id + ' passes through the opening of D18, clear of its jambs (it crosses the wall line at ' + x.at.toFixed(2) + ', opening ' + door.start + ' .. ' + door.end + ')');
    out.push(s.id + '-' + id + ' through D18 at ' + x.at.toFixed(2));
  }
  assert.ok(out.length >= 1, 'the closet is linked to the bedroom');
  // a dead end: without the bedroom's sweeps the closet is cut off, and nothing else is reached only through the closet
  const reach = (without) => {
    const seen = new Set([tour.start]), queue = [tour.start];
    while (queue.length) for (const id of byId.get(queue.shift()).links) if (!seen.has(id) && !without.has(id)) { seen.add(id); queue.push(id); }
    return seen;
  };
  const mine = new Set(inCloset.map((s) => s.id)), noBed = reach(new Set(standing(tBed).map((s) => s.id))), noNook = reach(new Set(standing(tNook).map((s) => s.id))), noCloset = reach(mine);
  assert.deepEqual(inCloset.filter((s) => noBed.has(s.id)).map((s) => s.id), [], 'sweeps of the closet that are reached without passing the bedroom');
  assert.deepEqual(inCloset.filter((s) => noNook.has(s.id)).map((s) => s.id), [], 'sweeps of the closet that are reached without passing the vestibule (the way from the hall to the bedroom)');
  assert.deepEqual(tour.sweeps.filter((s) => !mine.has(s.id) && !noCloset.has(s.id)).map((s) => s.id), [], 'sweeps that are reached only through the closet');
  t.diagnostic('sweeps in the closet: ' + inCloset.map((s) => s.id).join(', ') + '; ' + out.join(', '));
});

test('primary suite: the vestibule M14 is 4\'-8" wide, beside the closet, between the bedroom and the hall, with the bathroom\'s hinged door D08 in its south side', (t) => {
  const { closet, nook, tNook, tCloset, tBed, tBath, door, bathDoor } = primarySuite();
  assert.ok(nook && tNook, 'measurements.json and tour.json have room M14');
  assert.match(nook.name, /^vestibule$/i);
  assert.match(tNook.label, /^vestibule$/i);
  const [sx, sz] = sides(nook);
  assert.ok(Math.abs(sx - 4.667) <= 0.02, '4\'-8" wide (sheet A2.1; 4\'-7" from the tenth round to the eighteenth), got ' + sx.toFixed(3) + ' ft');
  assert.ok(Math.abs(sz - 5.36) <= 0.1, 'and about 5\'-4" long, got ' + sz.toFixed(3) + ' ft');
  assert.ok(Math.abs(nook.area_sqft - sx * sz) < 0.15, 'area ' + nook.area_sqft + ' sq ft is width x depth');
  // closet and vestibule stand side by side south of the bedroom, a partition wall between them
  const [cx0, cx1, cz0, cz1] = closet.bounds_ft, [x0, x1, z0, z1] = nook.bounds_ft, wall = x0 - cx1;
  assert.ok(Math.abs(cz1 - z1) < 0.02, 'the same south face as the closet');
  assert.ok(wall >= 0.3 && wall <= 0.6, 'east of the closet, a wall of 4 to 7 inches between them (' + wall.toFixed(3) + ' ft)');
  assert.deepEqual(doorsIn(nook, 'west').map((d) => d.id), [], 'that wall is plain: no door in the vestibule\'s west side (D18 is in the bedroom\'s south wall since the fourteenth round)');
  assert.ok(door.axis === 'x' && door.end < cx1, 'D18 lies west of that wall, in the closet\'s north side (' + door.start + ' .. ' + door.end + ')');
  assert.ok(!/D18/.test(nook.note) && /plain/i.test(nook.note), 'the vestibule\'s note names no closet door in its west wall');
  assert.ok(tBed && tBath, 'tour.json has the primary bedroom (M01) and the primary bathroom (M03)');
  assert.ok(Math.abs(cx0 - tBed.bounds[0]) < 0.02 && Math.abs(x1 - tBed.bounds[2]) < 0.02, 'closet + wall + vestibule are as wide as the bedroom (' + cx0 + ' .. ' + x1 + ' against ' + tBed.bounds[0] + ' .. ' + tBed.bounds[2] + ')');
  // north: the bedroom, open over the vestibule's whole width and up to the ceiling; no wall, so the two rooms share a face
  assert.ok(Math.abs(z0 - tBed.bounds[3]) < 0.02, 'the vestibule begins at the bedroom\'s south face (' + z0 + ' against ' + tBed.bounds[3] + ')');
  assert.equal(roomAt((x0 + x1) / 2, z0 - 1).id, tBed.id, 'one foot north of the vestibule is the primary bedroom');
  const open = doorsIn(nook, 'north');
  assert.ok(open.length === 1 && /no door/i.test(open[0].type) && Math.abs(open[0].width - sx) < 0.1, 'open to the bedroom over its full width, no door (' + open.map((d) => d.id + ' ' + d.width + ' ft: ' + d.type).join('; ') + ')');
  assert.ok(open[0].head >= 7.9, 'and up to the ceiling: no header (head ' + open[0].head + ')');
  // south: the bathroom's door, hinged on its east jamb and swinging into the bathroom, as sheet A2.1 draws it
  // (from the tenth round to the eighteenth it hung on its west jamb and opened into the vestibule)
  assert.deepEqual(doorsIn(nook, 'south').map((d) => d.id), ['D08'], 'the bathroom\'s door D08 is the only door of its south side');
  assert.match(bathDoor.name, /bath/i);
  assert.ok(/hinged/i.test(bathDoor.type) && !/sliding|pocket/i.test(bathDoor.type), 'D08 is a hinged door, no longer a pocket door ("' + bathDoor.type + '")');
  assert.ok(bathDoor.hinge === 'east' && /east jamb/i.test(bathDoor.type), 'hinged on the east jamb ("' + bathDoor.type + '")');
  assert.ok(bathDoor.swing === 'south' && /into the bathroom/i.test(bathDoor.type) && !/into the vestibule/i.test(bathDoor.type), 'and swinging south into the bathroom, not into the vestibule');
  assert.ok(Math.abs(bathDoor.width - 2.5) < 0.05 && Math.abs(bathDoor.end - bathDoor.start - bathDoor.width) < 0.02 && Math.abs(bathDoor.height - 6.67) < 0.1, '2\'-6" x 6\'-8", got ' + bathDoor.width + ' x ' + bathDoor.height);
  assert.equal(roomAt((bathDoor.start + bathDoor.end) / 2, bathDoor.c + 1).id, tBath.id, 'one foot south of that door is the primary bathroom');
  // east: the suite door from the hall, hinged, swinging into the vestibule as sheet A2.1 draws it (out into the
  // hall from the tenth round to the eighteenth)
  const east = doorsIn(nook, 'east');
  assert.ok(east.length === 1 && /entry|entrance/i.test(east[0].name), 'the suite entry is in its east side (' + east.map((d) => d.id + ' ' + d.name).join(', ') + ')');
  assert.ok(/hinged/i.test(east[0].type) && !/sliding|pocket/i.test(east[0].type), 'a hinged door ("' + east[0].type + '")');
  assert.ok(east[0].swing === 'west' && /into the vestibule/i.test(east[0].type) && !/into the hall/i.test(east[0].type), 'that swings into the vestibule, as the sheet draws it, and no longer out into the hall ("' + east[0].type + '")');
  assert.match(nook.note, /hinged door D09 in its east wall, which swings into the vestibule/i, 'and the vestibule\'s note says so');
  assert.ok(east[0].width >= 2.5 && east[0].width <= 3 && Math.abs(east[0].height - 6.67) < 0.1, 'about 2\'-8" x 6\'-8", got ' + east[0].width + ' x ' + east[0].height);
  const beyond = roomAt(east[0].c + 1.5, (east[0].start + east[0].end) / 2);
  assert.ok(beyond && /hall/i.test(beyond.label), 'beyond the suite entry is the hall, got ' + (beyond && beyond.label));
  // sweeps: at least one stands in it, named after it; from the vestibule one steps into the bedroom, the bathroom and the hall, through their openings, and nowhere else (not into the closet: its door is in the bedroom)
  const here = standing(tNook);
  assert.ok(here.length >= 1 && here.some((s) => s.id === tNook.sweep), 'a sweep stands in the vestibule and the room is entered on it (' + tNook.sweep + ')');
  for (const s of here) assert.ok(s.room === tNook.id && /^vestibule$/i.test(s.label), s.id + ' belongs to the vestibule and is named after it ("' + s.label + '")');
  const ways = new Map([[tBed.id, open[0]], [tBath.id, bathDoor], [beyond.id, east[0]]]), next = new Set();
  for (const s of here) for (const id of s.links) {
    const o = byId.get(id);
    if (holds(tNook, o.p[0], o.p[2])) continue;
    const far = roomAt(o.p[0], o.p[2]), d = far && ways.get(far.id);
    assert.ok(d, 'the link ' + s.id + '-' + id + ' leads to the bedroom, the bathroom or the hall, got ' + (far && far.label));
    const x = through(s, o, d);
    assert.ok(x.ok, 'the link ' + s.id + '-' + id + ' passes through the opening of ' + d.id + ' (it crosses the line at ' + x.at.toFixed(2) + ', opening ' + d.start + ' .. ' + d.end + ')');
    next.add(far.id);
  }
  for (const r of [tBed, tBath, beyond]) assert.ok(next.has(r.id), 'a link leads from the vestibule to ' + r.label);
  assert.deepEqual(planHas('M14', open[0].id, east[0].id, 'D08'), [], 'targets missing in dimension-plan.svg');
  t.diagnostic('vestibule ' + sx.toFixed(3) + ' x ' + sz.toFixed(3) + ' ft, sweeps ' + here.map((s) => s.id).join(', ') + '; doors: north ' + open[0].id + ', east ' + east[0].id + ', west none, south D08');
});

test('primary suite: the bathroom M03 is about 9\'-6" x 9\'-5" and is entered from the vestibule through D08: hall, vestibule, bathroom, without the closet', (t) => {
  const { bath, tBath, tCloset, tNook, bathDoor } = primarySuite();
  assert.ok(bath && tBath, 'measurements.json and tour.json have room M03');
  assert.match(bath.name, /^primary bathroom$/i);
  const [sx, sz] = sides(bath);
  assert.ok(Math.abs(sx - 9.5) <= 0.1 && Math.abs(sz - 9.417) <= 0.1, 'clear size about 9\'-6" x 9\'-5", got ' + sx.toFixed(3) + ' x ' + sz.toFixed(3));
  assert.ok(Math.abs(bath.width_ft - sx) < 0.02 && Math.abs(bath.depth_ft - sz) < 0.02, 'width and depth are the sides of the bounds');
  assert.ok(Math.abs(bath.area_sqft - sx * sz) < 0.15, 'area ' + bath.area_sqft + ' sq ft is width x depth');
  const [x0, x1, z0, z1] = bath.bounds_ft;
  assert.deepEqual(tBath.bounds.map((v) => v.toFixed(3)), [x0, z0, x1, z1].map((v) => v.toFixed(3)), 'tour.json and the schedule give the bathroom the same bounds');
  // one door, at the east end of the north side, and the vestibule behind it
  const doors = ['north', 'east', 'south', 'west'].flatMap((side) => doorsIn(bath, side).map((d) => side + ' ' + d.id));
  assert.deepEqual(doors, ['north D08'], 'the bathroom\'s only door is D08, in its north side');
  assert.ok(bathDoor.leaf === 'hinged' && bathDoor.hinge === 'east' && bathDoor.swing === 'south', 'and the schedule gives it as the sheet draws it: a hinged leaf on the east jamb that swings south, into the bathroom (' + bathDoor.leaf + ', ' + bathDoor.hinge + ', ' + bathDoor.swing + ')');
  assert.match(bath.note, /door D08[^.]*from the vestibule is at the east end of the north wall, hangs on its east jamb and swings into the bathroom/i, 'and the bathroom\'s note tells of the door from the vestibule, at the east end of the north wall');
  assert.ok((bathDoor.start + bathDoor.end) / 2 > (x0 + x1) / 2, 'in the east half of that side (' + bathDoor.start + ' .. ' + bathDoor.end + ' in ' + x0 + ' .. ' + x1 + ')');
  assert.equal(roomAt((bathDoor.start + bathDoor.end) / 2, bathDoor.c - 1).id, tNook.id, 'one foot north of the door is the vestibule');
  // sweeps: every one that stands in the bathroom is the bathroom's, and its links leave the room only through D08, into the vestibule
  const here = standing(tBath);
  assert.ok(here.length >= 1 && here.some((s) => s.id === tBath.sweep) && here.some((s) => s.id === bath.node), 'sweeps stand in the bathroom, the room\'s own (' + tBath.sweep + ') and the schedule\'s (' + bath.node + ') among them');
  for (const s of here) assert.ok(s.room === tBath.id && /^primary bathroom$/i.test(s.label), s.id + ' belongs to the bathroom and is named after it ("' + s.label + '")');
  const out = [];
  for (const s of here) for (const id of s.links) {
    const o = byId.get(id);
    if (holds(tBath, o.p[0], o.p[2])) continue;
    const far = roomAt(o.p[0], o.p[2]), x = through(s, o, bathDoor);
    assert.equal(far && far.id, tNook.id, 'the link ' + s.id + '-' + id + ' leads to the vestibule (there is no door from the closet or the hall)');
    assert.ok(x.ok, 'the link ' + s.id + '-' + id + ' passes through the opening of D08, clear of its jambs (it crosses the wall line at x ' + x.at.toFixed(2) + ', opening ' + bathDoor.start + ' .. ' + bathDoor.end + ')');
    out.push(s.id + '-' + id);
  }
  assert.ok(out.length >= 1, 'the bathroom is linked to the vestibule');
  // the way there: without the vestibule's sweeps no sweep of the bathroom is reached from the start; without the closet's every one still is
  const reach = (without) => {
    const seen = new Set([tour.start]), queue = [tour.start];
    while (queue.length) for (const id of byId.get(queue.shift()).links) if (!seen.has(id) && !without.has(id)) { seen.add(id); queue.push(id); }
    return seen;
  };
  const ids = (room) => new Set(standing(room).map((s) => s.id));
  assert.ok(!ids(tCloset).has(tour.start) && !ids(tNook).has(tour.start) && !ids(tBath).has(tour.start), 'the tour starts outside the suite');
  const noCloset = reach(ids(tCloset)), noNook = reach(ids(tNook));
  assert.deepEqual(here.filter((s) => noNook.has(s.id)).map((s) => s.id), [], 'sweeps of the bathroom that are reached without passing the vestibule');
  assert.deepEqual(here.filter((s) => !noCloset.has(s.id)).map((s) => s.id), [], 'sweeps of the bathroom that are reached only through the closet');
  // the shortest walk from the start ends hall, vestibule, bathroom
  const from = new Map([[tour.start, null]]), queue = [tour.start];
  while (queue.length) { const a = queue.shift(); for (const b of byId.get(a).links) if (!from.has(b)) { from.set(b, a); queue.push(b); } }
  const walk = [];
  for (let id = tBath.sweep; id; id = from.get(id)) { const r = roomAt(byId.get(id).p[0], byId.get(id).p[2]); if (r && walk[0] !== r.label) walk.unshift(r.label); }
  assert.deepEqual(walk.slice(-2), [tNook.label, tBath.label], 'the walk to ' + tBath.sweep + ' ends in the vestibule and the bathroom (' + walk.join(' > ') + ')');
  assert.match(String(walk[walk.length - 3]), /hall/i, 'and comes from the hall (' + walk.join(' > ') + ')');
  assert.ok(!walk.includes(tCloset.label), 'it does not pass the walk-in closet (' + walk.join(' > ') + ')');
  assert.deepEqual(planHas('M03', 'D08'), [], 'targets missing in dimension-plan.svg');
  t.diagnostic('bathroom ' + sx.toFixed(3) + ' x ' + sz.toFixed(3) + ' ft, sweeps ' + here.map((s) => s.id).join(', ') + '; links out: ' + out.join(', ') + '; walk: ' + walk.join(' > '));
});

// The tenth round in one short test of the links (the stops are found by the room they stand in).
test('tenth round: the bathroom\'s sweeps link to the vestibule\'s sweep and not to the closet\'s; fourteenth round: the closet\'s sweep links to the bedroom only', (t) => {
  const { tBath, tCloset, tNook, tBed } = primarySuite();
  const ids = (room) => standing(room).map((s) => s.id), bath = ids(tBath), closet = ids(tCloset), vest = ids(tNook), bed = ids(tBed);
  assert.ok(bath.length && closet.length && vest.length && bed.length, 'sweeps stand in the bathroom, the closet, the vestibule and the bedroom');
  const links = (from, to) => from.flatMap((a) => byId.get(a).links.filter((b) => to.includes(b)).map((b) => a + '-' + b));
  assert.ok(links(bath, vest).length >= 1, 'a sweep of the bathroom is linked to a sweep of the vestibule');
  assert.deepEqual(links(bath, closet), [], 'links between the bathroom and the walk-in closet');
  assert.deepEqual(links(closet, bath), [], 'links between the walk-in closet and the bathroom');
  for (const a of closet) assert.deepEqual(byId.get(a).links.filter((b) => !bed.includes(b) && !closet.includes(b)), [], 'links of the closet\'s sweep ' + a + ' that do not lead to the bedroom');
  assert.ok(links(closet, bed).length >= 1, 'a sweep of the closet is linked to a sweep of the bedroom');
  assert.deepEqual(links(closet, vest).concat(links(vest, closet)), [], 'links between the walk-in closet and the vestibule (the wall between them is closed)');
  for (const a of bath) assert.deepEqual(byId.get(a).links.filter((b) => !vest.includes(b) && !bath.includes(b)), [], 'links of the bathroom\'s sweep ' + a + ' that leave the room and do not lead to the vestibule');
  t.diagnostic('bathroom ' + bath.join(' ') + ' -> vestibule ' + links(bath, vest).join(', ') + '; closet ' + closet.join(' ') + ' -> bedroom ' + links(closet, bed).join(', '));
});

test('primary suite: the reel offers the bedroom, the walk-in closet and the bathroom once each; no place is still called a dressing area, an entry nook or a hall closet', () => {
  const cards = tour.highlights.map((id) => byId.get(id));
  for (const [name, re] of [['Primary bedroom', /^primary bedroom$/i], ['Walk-in closet', /^walk-in closet$/i], ['Primary bathroom', /^primary bathroom$/i]]) {
    const mine = cards.filter((s) => re.test(s.label));
    assert.equal(mine.length, 1, 'one card "' + name + '" in the reel (' + mine.map((s) => s.id).join(', ') + ')');
    const room = named(re);
    assert.ok(room && holds(room, mine[0].p[0], mine[0].p[2]), 'its sweep ' + mine[0].id + ' stands in that room');
  }
  const stale = [...tour.sweeps, ...tour.rooms, ...measurements.rooms.map((r) => ({ id: r.id, label: r.name })), ...measurements.doors.map((d) => ({ id: d.id, label: d.name + ' ' + d.type }))]
    .filter((x) => /dressing|entry nook|hall closet/i.test(x.label)).map((x) => x.id + ' "' + x.label + '"');
  assert.deepEqual(stale, [], 'sweeps, rooms and doors still named after the open dressing area, the entry nook or the hall closet');
});

// The small closet off the hall that the ninth round added (M15, behind the hinged door D19) is gone: its
// place is the primary bathroom's linen cabinet, a recess on the bathroom's east side closed by a flush white
// front since the nineteenth round (an open linen niche from the tenth round to the eighteenth), and the hall
// wall is plain there.
test('hall closet: the ninth round\'s room M15 and its door D19 are gone; its place is the primary bathroom\'s linen cabinet and the hall wall has no door there', (t) => {
  const { bath } = primarySuite();
  assert.deepEqual(measurements.rooms.filter((r) => r.id === 'M15' || /hall closet/i.test(r.name)).map((r) => r.id), [], 'rooms of the schedule that are the hall closet');
  assert.deepEqual((measurements.audit || []).filter((a) => a.id === 'M15' || /hall closet/i.test(a.name)).map((a) => a.id), [], 'rows of the room table (audit) that are the hall closet');
  assert.deepEqual(tour.rooms.filter((r) => r.tag === 'M15' || /hall closet/i.test(r.label)).map((r) => r.id), [], 'rooms of tour.json that are the hall closet');
  assert.deepEqual(measurements.doors.filter((d) => d.id === 'D19' || /hall closet/i.test(d.name)).map((d) => d.id), [], 'doors of the schedule that are the hall closet\'s');
  assert.deepEqual(planHas('M15', 'D19'), ['M15', 'D19'], 'dimension-plan.svg has no target for M15 or D19');
  assert.deepEqual(tour.sweeps.filter((s) => /hall closet/i.test(s.label)).map((s) => s.id), [], 'sweeps named after the hall closet');
  // the hall wall east of the bathroom: the only door of the suite in it is the suite entry, north of the bathroom
  const [, x1, z0, z1] = bath.bounds_ft, hall = named(/^hall$/i);
  assert.ok(hall, 'tour.json has the hall');
  const inHallWall = measurements.doors.filter((d) => d.axis === 'z' && d.c > x1 && d.c < hall.bounds[0] + 0.3 && d.end > z0 && d.start < z0 + 3);
  assert.deepEqual(inHallWall.map((d) => d.id + ' ' + d.name), [], 'doors in the hall wall where the hall closet\'s door was (z ' + z0 + ' .. ' + (z0 + 3).toFixed(2) + ')');
  // the cabinet: told in the bathroom's note, with its size, and listed under the schedule's `spaces`; it is no
  // room of its own and not on the tour
  assert.match(bath.note, /linen cabinet at the north end of the east wall, a recess 1′7″ × 1′10″ closed by a flush white front/i, 'the schedule\'s note of the primary bathroom tells of the linen cabinet: a recess 1′7″ × 1′10″ at the north end of the east wall, closed by a flush white front');
  assert.doesNotMatch(bath.note, /linen niche|open niche/i, 'and no longer of an open linen niche');
  const linen = (measurements.spaces || []).find((s) => /^linen/i.test(s.name));
  assert.ok(linen && linen.kind === 'closet' && /not on the tour/i.test(linen.note), 'the schedule lists the linen cabinet among its spaces, as a closet that is not on the tour');
  assert.ok(Math.abs(linen.bounds_ft[0] - x1) < 0.02 && Math.abs(linen.bounds_ft[2] - z0) < 0.02 && linen.bounds_ft[1] < hall.bounds[0] + 0.02 && linen.width_ft <= 2 && linen.depth_ft <= 2, 'it lies where the hall closet was: behind the bathroom\'s east wall line, from its north face, between the bathroom and the hall (' + linen.bounds_ft.join(', ') + ')');
  const at = roomAt(x1 + 0.8, z0 + 0.9);
  assert.ok(!at || !at.tag || at.tag === 'M03', 'no measured room of its own stands in the niche\'s place (' + (at && at.label) + ')');
  assert.deepEqual(tour.sweeps.filter((s) => !s.outdoor && s.p[0] > x1 && s.p[0] < hall.bounds[0] && s.p[2] > z0 && s.p[2] < z0 + 2).map((s) => s.id), [], 'sweeps standing in the niche');
  t.diagnostic('rooms ' + measurements.rooms.length + ', doors ' + measurements.doors.length + '; the niche is part of the note of ' + bath.id);
});

// The sixth round made this window taller at the owner's word (3'-0" to 7'-6"); since the nineteenth round it is
// the sheet's "3050 CASE": one casement in satin obscure glass from a 2'-0" sill to a 7'-0" head, 3'-0" wide.
test('window of the Bedroom 3 bathroom: W11 from a 2\'-0" sill to a 7\'-0" head, one casement in obscure glass (sheet A2.1; 3\'-0" to 7\'-6" from the sixth round to the eighteenth)', () => {
  const win = (id) => measurements.windows.find((w) => w.id === id), room = (re) => measurements.rooms.find((r) => re.test(r.name));
  const inWestWall = (w, r) => w.axis === 'z' && Math.abs(w.c - r.bounds_ft[0]) < 0.6 && w.start >= r.bounds_ft[2] - 0.05 && w.end <= r.bounds_ft[3] + 0.05;
  // the shower window of the front bedroom suite's bathroom
  const w11 = win('W11'), bath3 = room(/^bedroom 3 bathroom$/i);
  assert.ok(w11 && bath3, 'the schedule has W11 and the Bedroom 3 bathroom');
  assert.ok(inWestWall(w11, bath3), 'W11 is in the west wall of the Bedroom 3 bathroom');
  assert.ok(Math.abs(w11.sill - 2.0) < 0.01 && Math.abs(w11.head - 7.0) < 0.01, 'sill 2\'-0", head 7\'-0" (sheet A2.1), got ' + w11.sill + ' / ' + w11.head);
  assert.ok(Math.abs(w11.height - (w11.head - w11.sill)) < 0.01 && Math.abs(w11.height - 5) < 0.01, '5\'-0" tall, got ' + w11.height);
  assert.ok(Math.abs(w11.width - 3) < 0.02 && Math.abs(w11.end - w11.start - w11.width) < 0.02, '3\'-0" wide, got ' + w11.width);
  assert.ok(Math.abs(w11.start - bath3.bounds_ft[2] - 1) < 0.02, '1\'-0" south of the bathroom\'s north face (' + (w11.start - bath3.bounds_ft[2]).toFixed(3) + ' ft)');
  assert.ok(w11.tag === '3050 CASE' && /casement/i.test(w11.type) && (w11.panes || []).length === 1, 'the sheet\'s 3050 CASE: one casement ("' + w11.type + '")');
  assert.ok(w11.glass === 'obscure' && /satin obscure glass/i.test(w11.type), 'in satin obscure glass');
  assert.ok(Array.isArray(w11.bars) && w11.bars.length === 0 && /white frame, no grid bars/i.test(w11.type), 'white frame, no grid bars');
  assert.ok(w11.head <= 8 && (w11.panes || []).every((p) => p.height <= w11.height && p.width <= w11.width + 0.01), 'its panes fit the opening');
  assert.match(bath3.note, /window W11 in the shower is 3′0″ wide, from a 2′0″ sill to a 7′0″ head: one casement in satin obscure glass/i, 'the bathroom\'s note tells of it');
  assert.deepEqual(planHas('W11'), [], 'targets missing in dimension-plan.svg');
});

test('windows of the primary suite: W15 and W14 are 2\'-6" x 4\'-0" casements above a 3\'-0" sill; W13, a 3\'-0" x 5\'-0" casement in obscure glass above a 2\'-0" sill, stands over the tub, under the skylight', (t) => {
  const win = (id) => measurements.windows.find((w) => w.id === id);
  const inWestWall = (w, r) => w.kind !== 'skylight' && w.axis === 'z' && Math.abs(w.c - r.bounds_ft[0]) < 0.6 && w.start >= r.bounds_ft[2] - 0.05 && w.end <= r.bounds_ft[3] + 0.05;
  const { bed, bath } = primarySuite();
  // 1. the primary bedroom's two west windows, the sheet's "2640 CASE" (the ninth round; the tenth and the
  // nineteenth leave them)
  const w15 = win('W15'), w14 = win('W14');
  assert.ok(w15 && w14, 'the schedule has W15 and W14');
  const west = measurements.windows.filter((w) => inWestWall(w, bed)).sort((a, b) => a.start - b.start);
  assert.ok(west.length === 2 && west[0] === w15 && west[1] === w14 && w15.end < w14.start, 'the bedroom has two west windows, W15 the northern and W14 the southern one (' + west.map((w) => w.id + ' ' + w.start + ' .. ' + w.end).join(', ') + ')');
  for (const w of west) {
    assert.ok(Math.abs(w.width - 2.5) < 0.02 && Math.abs(w.end - w.start - 2.5) < 0.02, w.id + ' is 2\'-6" wide, got ' + w.width + ' (' + w.start + ' .. ' + w.end + ')');
    assert.ok(Math.abs(w.sill - 3) < 0.01 && Math.abs(w.head - 7) < 0.01 && Math.abs(w.height - 4) < 0.01, w.id + ' runs from a 3\'-0" sill to a 7\'-0" head, got ' + w.sill + ' / ' + w.head + ' (' + w.height + ' tall)');
    assert.match(w.type, /casement/i, w.id + ' is a casement');
    assert.ok((w.panes || []).length === 1 && w.panes[0].width <= w.width && w.panes[0].height <= w.height, w.id + ' has one sash, and its pane fits the opening');
  }
  // 2. the primary bathroom's window: since the nineteenth round the sheet's "3050 CASE", one casement in satin
  // obscure glass from a 2'-0" sill to a 7'-0" head, over the tub in the north-west corner (from the tenth round to
  // the eighteenth a fixed window 4'-0" x 3'-0" above a 4'-0" sill, further south, with a grid of 3 lites by 2)
  const w13 = win('W13'), [, , bz0, bz1] = bath.bounds_ft;
  assert.ok(w13, 'the schedule has W13');
  assert.deepEqual(measurements.windows.filter((w) => inWestWall(w, bath)).map((w) => w.id), ['W13'], 'W13 is the one window in the west wall of the primary bathroom');
  assert.ok(Math.abs(w13.width - 3) < 0.02 && Math.abs(w13.end - w13.start - 3) < 0.02, '3\'-0" wide, got ' + w13.width + ' (' + w13.start + ' .. ' + w13.end + ')');
  assert.ok(Math.abs(w13.sill - 2) < 0.01 && Math.abs(w13.head - 7) < 0.01 && Math.abs(w13.height - 5) < 0.01, 'from a 2\'-0" sill to a 7\'-0" head, got ' + w13.sill + ' / ' + w13.head + ' (' + w13.height + ' tall)');
  assert.ok(Math.abs(w13.start - 20.157) < 0.02 && Math.abs(w13.end - 23.157) < 0.02, 'at z 20.157 .. 23.157, where sheet A2.1 has it (' + w13.start + ' .. ' + w13.end + ')');
  assert.ok(Math.abs(w13.start - bz0 - 1.2135) < 0.02 && Math.abs(bz1 - w13.end - 5.2031) < 0.02, '1\'-2 9/16" south of the north wall and 5\'-2 7/16" north of the south wall (' + (w13.start - bz0).toFixed(3) + ' / ' + (bz1 - w13.end).toFixed(3) + ' ft)');
  assert.match(bath.note, /tub[^.]*stands in the north-west corner under the window W13, a 3′0″ × 5′0″ casement in satin obscure glass above a 2′0″ sill/i, 'the schedule\'s note of the primary bathroom says what stands under the window: the tub, in the north-west corner');
  assert.doesNotMatch(bath.note, /open floor between the vanity and the toilet|frosted|towel rail on the wall under it|eighteenth round|seventeenth round/i, 'and tells no longer of the open floor, the frosted lower lites or the towel rail under it, which belonged to the layout of the seventeenth and eighteenth rounds');
  assert.ok(w13.tag === '3050 CASE' && /casement/i.test(w13.type) && (w13.panes || []).length === 1, 'the sheet\'s 3050 CASE: one casement ("' + w13.type + '")');
  assert.ok(w13.glass === 'obscure' && /satin obscure glass/i.test(w13.type), 'in satin obscure glass');
  assert.doesNotMatch(w13.type, /clear glazing|fixed|frosted|lites/i, 'and its entry tells no longer of a fixed sash, of clear glazing or of frosted lower lites');
  assert.ok(Array.isArray(w13.bars) && w13.bars.length === 0 && /white frame, no grid bars/i.test(w13.type), 'in a white frame, without grid bars (it had a grid of 3 lites by 2 until the nineteenth round)');
  assert.doesNotMatch(w13.type + ' ' + w13.name, /tub/i, 'its entry describes the window alone (what stands under it is in the room\'s note)');
  assert.ok((w13.panes || []).every((p) => p.width <= w13.width && p.height <= w13.height), 'its panes fit the opening');
  // the skylight of the bathroom lies beside it, over the tub
  const sky = measurements.windows.filter((w) => w.kind === 'skylight' && overlaps(skyBox(w), [bath.bounds_ft[0], bz0, bath.bounds_ft[1], bz1]));
  assert.equal(sky.length, 1, 'one skylight over the primary bathroom (' + sky.map((w) => w.id).join(', ') + ')');
  const box = skyBox(sky[0]);
  assert.ok(box[2] >= w13.start - 0.5 && box[3] <= w13.end + 0.5 && box[0] - bath.bounds_ft[0] <= 1, 'beside the window: within its length and within a foot of the west wall (x ' + box[0] + ' .. ' + box[1] + ', z ' + box[2].toFixed(2) + ' .. ' + box[3].toFixed(2) + ')');
  assert.match(bath.note, /skylight/i, 'the schedule\'s note of the primary bathroom tells of the skylight');
  assert.match(bath.note, /skylight W20 \(1′10″ × 2′6″\) is in the ceiling over the tub/i, 'W20, 1′10″ × 2′6″, in the ceiling over the tub');
  assert.doesNotMatch(bath.note, /no skylight/i, 'and no longer says that the room has none');
  assert.deepEqual(planHas('W13', 'W14', 'W15'), [], 'targets missing in dimension-plan.svg');
  t.diagnostic('W15 ' + w15.start + ' .. ' + w15.end + ', W14 ' + w14.start + ' .. ' + w14.end + ', W13 ' + w13.start + ' .. ' + w13.end + '; the bathroom\'s skylight: ' + sky[0].id);
});

// The house has the four skylights the architect's set draws (nineteenth round): over the primary bathroom's
// tub, over the dining area, and two over the foyer, one on each side of its roof's ridge. A row gives the roof
// unit's frame, the rectangle the sheets draw (1'-10" x 2'-6", 3'-10" square, 1'-10" x 3'-10"); the clear well,
// 2 in inside the frame all round, is the row's `well`. The tenth round's three (2'-0" x 3'-6", 6'-0" x 4'-0",
// 2'-0" x 4'-0", one over the foyer) are replaced, and the three that round removed (W16 over the kitchen sink,
// W18 and W19 in the foyer) stay retired.
test('nineteenth round: exactly four skylights, over the primary bathroom (W20), the dining area (W21) and two over the foyer (W22, W23); none over the kitchen sink', (t) => {
  const sky = measurements.windows.filter((w) => w.kind === 'skylight');
  assert.deepEqual(sky.map((w) => w.id).sort(), ['W20', 'W21', 'W22', 'W23'], 'the skylights of the schedule');
  for (const id of ['W16', 'W18', 'W19']) assert.ok(!measurements.windows.some((w) => w.id === id), 'the schedule has no ' + id);
  assert.deepEqual(planHas('W16', 'W18', 'W19'), ['W16', 'W18', 'W19'], 'dimension-plan.svg has no target for the skylights that left');
  assert.deepEqual(planHas('W20', 'W21', 'W22', 'W23'), [], 'targets missing in dimension-plan.svg');
  const by = (id) => sky.find((w) => w.id === id), room = (re) => named(re);
  const bath = room(/^primary bathroom$/i), living = room(LIVING), kitchen = room(/^kitchen$/i), foyer = room(/^foyer$/i);
  assert.ok(bath && living && kitchen && foyer, 'tour.json has the primary bathroom, the living room with the dining area, the kitchen and the foyer');
  const inside = (w, r) => { const b = skyBox(w); return b[0] >= r.bounds[0] && b[1] <= r.bounds[2] && b[2] >= r.bounds[1] && b[3] <= r.bounds[3]; };
  for (const [id, name, size, r, what, ceiling] of [['W20', /primary bath/i, [1.833, 2.5], bath, 'the primary bathroom', 8], ['W21', /dining/i, [3.833, 3.833], living, 'the open living area north of the kitchen', 8],
    ['W22', /foyer/i, [1.833, 3.833], foyer, 'the foyer', 10], ['W23', /foyer/i, [1.833, 3.833], foyer, 'the foyer', 10]]) {
    const w = by(id);
    assert.match(w.name, name, id + ' is named after its place ("' + w.name + '")');
    assert.ok(Math.abs(w.width - size[0]) < 0.02 && Math.abs(w.height - size[1]) < 0.02 && Math.abs(w.end - w.start - w.width) < 0.02, id + ' is ' + size[0] + ' x ' + size[1] + ' ft, the frame the sheets draw, got ' + w.width + ' x ' + w.height);
    assert.ok(Array.isArray(w.p) && inside(w, r), id + ' lies over ' + what + ' (x ' + w.start + ' .. ' + w.end + ', z ' + skyBox(w)[2].toFixed(2) + ' .. ' + skyBox(w)[3].toFixed(2) + ')');
    // the clear well: 2 in inside the frame on every side, through the ceiling of the room below
    const box = skyBox(w), well = w.well;
    assert.ok(Array.isArray(well) && well.length === 4 && [well[0] - box[0], box[1] - well[1], well[2] - box[2], box[3] - well[3]].every((v) => Math.abs(v - 1 / 6) < 0.02), id + ': the clear well is 2 in inside the frame on every side (' + well + ' in ' + box.map((v) => v.toFixed(3)) + ')');
    assert.ok(Math.abs(w.ceiling - ceiling) < 0.01 && w.type.includes(ceiling === 10 ? '10\'-0" ceiling' : '8\'-0" ceiling'), id + ': through the ' + ceiling + ' ft ceiling (' + w.ceiling + ')');
    const s = byId.get(w.node);
    assert.ok(s && !s.outdoor && Math.hypot(s.p[0] - w.p[0], s.p[2] - w.p[2]) <= 6, '"Visit in 3D" of ' + id + ' stands within 6 ft of it (' + w.node + ')');
    assert.doesNotMatch(w.type, /grid|white frame/i, id + ' has no grid');
  }
  // none over the kitchen: the old one stood over the sink; the dining skylight is over the open floor north of the island
  assert.deepEqual(sky.filter((w) => overlaps(skyBox(w), kitchen.bounds) || /kitchen|sink/i.test(w.name)).map((w) => w.id + ' ' + w.name), [], 'skylights over the kitchen');
  assert.ok(skyBox(by('W21'))[3] < kitchen.bounds[1], 'the dining skylight ends north of the kitchen (z ' + skyBox(by('W21'))[3].toFixed(2) + ' against ' + kitchen.bounds[1] + ')');
  // two over the foyer, side by side, one on each side of the ridge that runs over the foyer's middle
  const pair = sky.filter((w) => overlaps(skyBox(w), foyer.bounds)).sort((a, b) => a.start - b.start), ridge = (foyer.bounds[0] + foyer.bounds[2]) / 2;
  assert.deepEqual(pair.map((w) => w.id), ['W23', 'W22'], 'two skylights over the foyer: W23 west of the ridge, W22 east of it');
  assert.ok(pair[0].end < ridge && pair[1].start > ridge && Math.abs((ridge - pair[0].end) - (pair[1].start - ridge)) < 0.02, 'one on each side of the ridge, the same distance from it (' + (ridge - pair[0].end).toFixed(3) + ' and ' + (pair[1].start - ridge).toFixed(3) + ' ft)');
  assert.ok(Math.abs(skyBox(pair[0])[2] - skyBox(pair[1])[2]) < 0.01 && /west/i.test(pair[0].name) && /east/i.test(pair[1].name), 'side by side, and each named after its side');
  // the texts: the kitchen's view says that the skylight over the sink is removed, the tenth round lists its three,
  // an earlier round's entry about a kitchen or foyer skylight says that the tenth round removed it, and the
  // nineteenth round tells of the four
  const key = design.order.find((k) => /^kitchen$/i.test(design.views[k].label)), text = design.views[key].title + ' ' + design.views[key].text;
  assert.ok(text.split(/\.\s/).some((c) => /sink/i.test(c) && /skylight/i.test(c) && /removed|closed/i.test(c)), 'the kitchen\'s view says that the skylight over the sink is removed');
  assert.match(text, /3′10″ square skylight sits over the open floor between the table and the island/i, 'and that a 3′10″ square skylight sits over the open floor between the table and the island');
  const rounds = design.owner_changes || [], tenth = rounds.find((r) => r.round === 10);
  assert.ok(tenth && tenth.changes.some((c) => /skylight/i.test(c) && /primary bathroom/i.test(c) && /dining/i.test(c) && /foyer/i.test(c) && /removed/i.test(c) && /over the sink/i.test(c)), 'the tenth round has an entry about the three skylights and the ones removed');
  assert.ok(tenth.changes.some((c) => /^skylights, exactly the three the owner drew/i.test(c) && /Superseded by the nineteenth round: four skylights as the set draws them, 1'-10" x 2'-6" over the primary bathroom's tub, 3'-10" square over the dining area and two of 1'-10" x 3'-10" in the foyer/.test(c)), 'and that entry says what the nineteenth round made of them');
  const old = rounds.filter((r) => r.round < 10).flatMap((r) => r.changes.filter((c) => /skylights?/i.test(c) && /^(kitchen|foyer)/i.test(c)).map((c) => [r.round, c]));
  assert.ok(old.length >= 2, 'earlier rounds tell of the kitchen skylight and of the foyer skylights (' + old.length + ' entries)');
  assert.deepEqual(old.filter(([, c]) => !/tenth round/i.test(c)).map(([n, c]) => 'round ' + n + ': ' + c.slice(0, 70)), [], 'entries of earlier rounds about the kitchen or foyer skylights that do not name the tenth round');
  const latest = rounds.find((r) => r.round === 19), tells = (...res) => latest.changes.some((c) => res.every((re) => re.test(c)));
  assert.ok(latest, 'design.json has the nineteenth round');
  assert.ok(tells(/^primary bathroom/i, /skylight is 1'-10" x 2'-6", over the tub/), 'nineteenth round: the primary bathroom\'s skylight is 1\'-10" x 2\'-6", over the tub');
  assert.ok(tells(/^dining area and kitchen/i, /skylight 3'-10" x 3'-10" over the dining area, where the skylight was 6'-0" x 4'-0"/), 'nineteenth round: a skylight 3\'-10" x 3\'-10" over the dining area, where it was 6\'-0" x 4\'-0"');
  assert.ok(tells(/^foyer/i, /two skylights of 1'-10" x 3'-10", one on each side of the roof's ridge/), 'nineteenth round: two skylights of 1\'-10" x 3\'-10" in the foyer, one on each side of the ridge');
  assert.ok(tells(/^roof/i, /four skylights/), 'nineteenth round: the roof has four skylights');
  t.diagnostic(sky.map((w) => w.id + ' ' + w.name + ' ' + w.width + ' x ' + w.height + ' -> ' + w.node).join('; '));
});

test('design sheet: the primary bathroom\'s view tells of the architect\'s floor plan and of the fixtures as sheet A2.1 draws them (nineteenth round); the tenth, eleventh and twelfth rounds keep their words and say so; the thirteenth round is one withdrawn line; the fourteenth turns the closet\'s door to the bedroom; the fifteenth replaces the vanity unit; the sixteenth turns the Bedroom 3 bathroom\'s vanity to its door, which is 2\'-6" wide; the seventeenth lays the primary bathroom out again: the vanity on the right, the toilet, the tub and a walk-in shower in a row on the far wall; the eighteenth builds nine small refinements into that layout; the nineteenth, the latest, lays the room out as the architect\'s sheet draws it, and every earlier round keeps its words', () => {
  const key = design.order.find((k) => /^primary bathroom$/i.test(design.views[k].label));
  assert.ok(key, 'the Design sheet has a tab "Primary bathroom"');
  const v = design.views[key], text = v.title + ' ' + v.text;
  const bath = tour.rooms.find((r) => /^primary bathroom$/i.test(r.label));
  assert.ok(byId.has(v.node) && holds(bath, byId.get(v.node).p[0], byId.get(v.node).p[2]), '"Walk into this room" stands in the primary bathroom (' + v.node + ')');
  // nineteenth round: the suite follows the architect's floor plan, sheet A2.1 (the owner's hand-marked plan from
  // the tenth round to the eighteenth), and the view gives the four rooms' sizes as the sheet has them
  assert.match(text, /primary suite follows the architect's floor plan \(sheet A2\.1\)/i, 'the view says that the suite follows the architect\'s floor plan, sheet A2.1');
  assert.doesNotMatch(text, /newOptionB|marked up by hand|hand-marked/i, 'and no longer names the owner\'s hand-marked plan');
  assert.match(text, /bedroom is 11′1″ × 13′0″, the walk-in closet is 6′0″ × 5′0″, the vestibule beside it is 4′8″ wide, and the bathroom is 9′6″ × 9′5″/, 'with the sizes of the four rooms as the sheet gives them');
  assert.match(text, /vestibule/i, 'it tells of the vestibule');
  assert.match(text, /suite door swings into the vestibule/i, 'the suite door swings into the vestibule');
  assert.match(text, /hinged door[^.]*only door|only door[^.]*hinged/i, 'a hinged door from the vestibule is the bathroom\'s only door');
  assert.match(text, /closet is not a way through/i, 'the closet is not a way through');
  assert.match(text, /walk-in closet has a hinged door in the bedroom's south wall[^.]*from the bedroom[^.]*swings into the closet/i, 'the closet\'s hinged door is in the bedroom\'s south wall: one walks in from the bedroom, and the door swings into the closet');
  assert.doesNotMatch(text, /pocket|door on the west leads into the walk-in closet/i, 'no word of a pocket door, or of the closet\'s door in the vestibule\'s west wall');
  // the fixtures as sheet A2.1 draws them, which is the arrangement of the twelfth round with the sheet's sizes: the
  // vanity along the east wall, on the left walking in, with the stone; the toilet on the right, against the wall
  // one came through; the tub in the corner under the window and the skylight; the shower, 3′0″ × 4′0″ behind
  // frameless glass with a hinged glass door, in the far right corner
  assert.match(text, /fixtures stand as the architect draws them, which is the arrangement of your design of 1 December/i, 'the fixtures stand as the architect draws them, which is the arrangement of the owner\'s design of 1 December (the twelfth round)');
  assert.match(text, /vanity is on your left[^.]*6′5″ floor-standing cabinet[^.]*along the east wall[^.]*stacked stone[^.]*vanity wall/i, 'walking in, the vanity is on the left, a 6′5″ cabinet along the east wall, with the stacked stone on that wall');
  assert.match(text, /on your right the toilet stands against the wall you came through[^.]*floor-standing one-piece toilet with a tank[^.]*paper holder on the wall beside it/i, 'on the right the toilet stands against the wall one came through: a floor-standing toilet with a tank, the paper holder on the wall beside it');
  assert.match(text, /tub, 2′7″ × 4′10″, stands lengthwise in the corner under the window[^.]*1′10″ × 2′6″ skylight is over the tub/i, 'the tub, 2′7″ × 4′10″, stands lengthwise in the corner under the window, and the 1′10″ × 2′6″ skylight is over it');
  assert.match(text, /window is 3′0″ wide, from a 2′0″ sill to a 7′0″ head: one casement of satin obscure glass in a white frame, without grid bars/i, 'the window is 3′0″ wide, from a 2′0″ sill to a 7′0″ head: one casement of satin obscure glass, without grid bars');
  assert.match(text, /shower, 3′0″ × 4′0″, is in the far right corner[^.]*fixed panel toward the tub and a fixed panel with a hinged glass door toward the room[^.]*drain in the middle of its floor[^.]*warm light under the head of the niche/i, 'the shower, 3′0″ × 4′0″, is in the far right corner behind frameless glass: a fixed panel toward the tub and a fixed panel with a hinged glass door toward the room, a drain in the middle of its floor, a warm light under the head of its niche');
  assert.match(text, /towel rail with two folded bath towels hangs on the far wall between the shower and the vanity[^.]*exhaust grille is in the ceiling over the shower/i, 'a towel rail with two folded bath towels hangs on the far wall between the shower and the vanity, and the exhaust grille is over the shower');
  // what became of the eighteenth round's nine refinements: five stay in a fitting place, four ended with the layout
  assert.match(text, /nine refinements of 9 December five remain in this layout \(the paper holder, a towel rail, the light in the shower niche, the exhaust grille over the shower and the second vanity outlet\); the other four belonged to the earlier layout and are gone/i, 'of the nine refinements of 9 December five remain (the paper holder, a towel rail, the light in the shower niche, the exhaust grille over the shower, the second vanity outlet) and four are gone with the earlier layout');
  assert.match(text, /second outlet[^.]*marble upstand between the two basins/i, 'a second outlet lies in the marble upstand between the two basins');
  // no word of the layout of the seventeenth and eighteenth rounds: the vanity on the right, on the wall shared with
  // the walk-in closet; the toilet, the tub and a walk-in shower without a door in a row on the far wall; the
  // wall-hung bowl on its ledge, the stay, the slot drain, the frosted lower lites
  assert.doesNotMatch(text, /vanity[^.]*(on your right|wall shared with the walk-in closet|north wall)/i, 'no word of the vanity on the right, on the wall shared with the walk-in closet (seventeenth round)');
  assert.doesNotMatch(text, /in a row|walk-in shower|shower has no door|3′0″ × 5′0″|open floor|toilet at the window end|toilet in the middle/i, 'no word of the row on the far wall, of a walk-in shower without a door, 3′0″ × 5′0″, or of the open floor under the window (seventeenth round), or of a toilet in the middle (eleventh)');
  assert.doesNotMatch(text, /wall-hung|ledge|cistern|slot drain|\bstay\b|frosted|upper lites|lower lites/i, 'no word of the wall-hung bowl on its ledge, of the stay, of the slot drain or of frosted lower lites (eighteenth round)');
  assert.doesNotMatch(text, /toilet[^.]*(hidden|out of (sight|view)|not (seen|visible|in view)|cannot be seen|screened)|hides the toilet/i, 'and no word that the toilet is hidden');
  assert.doesNotMatch(text, /tub[^.]*south-east|toilet[^.]*east wall|compact/i, 'no word of the tenth round\'s places of the tub and the toilet');
  assert.doesNotMatch(text, /paper stand|drain under the rain head|clear glazing/i, 'no word of the paper stand, of a drain under the rain head or of a window of clear glazing');
  // fifteenth round: the vanity unit is a floor-standing painted cabinet under a marble top, in the same place and
  // at the same size; the floating oak slab with its carved basins and the basket under it are gone; the stone,
  // the beam, the oak-framed mirrors and the lamps stay
  assert.match(text, /vanity[^.]*floor-standing cabinet[^.]*warm off-white[^.]*marble/i, 'the vanity is a floor-standing cabinet painted a warm off-white, under a marble top (fifteenth round)');
  assert.match(text, /sink bays[^.]*framed panel doors[^.]*drawer bay[^.]*reeded/i, 'two sink bays with framed panel doors and, between them, a drawer bay with a reeded drawer');
  assert.match(text, /basin[^.]*under the marble/i, 'the basins are under the marble');
  assert.doesNotMatch(text, /floating|solid-oak|oak slab|carved into the wood|basket/i, 'no word of the floating oak slab, of basins carved into the wood or of the basket under it');
  assert.match(text, /oak-framed mirrors[^.]*stone[^.]*lamp over each basin/i, 'the two oak-framed mirrors on the stone and a lamp over each basin stay');
  assert.match(text, /vanity follows your three photos/i, 'and the view says that the vanity follows the owner\'s three photos');
  const note = measurements.rooms.find((r) => /^primary bathroom$/i.test(r.name)).note;
  assert.match(note, /Sheet A2\.1: \(N\) PRI\. BATH, laid out as the sheet draws it/, 'the schedule\'s note: the room is laid out as sheet A2.1 draws it');
  assert.match(note, /6′5″ × 1′9″ double vanity stands on the east wall, from the south wall northward, with the stacked stone and the beam on that wall/i, 'the 6′5″ × 1′9″ vanity on the east wall, from the south wall northward, with the stone and the beam on that wall');
  assert.match(note, /toilet, a floor-standing toilet with a tank, is on the north wall/i, 'the toilet, a floor-standing toilet with a tank, on the north wall');
  assert.match(note, /freestanding tub \(2′7″ × 4′10″\) stands in the north-west corner under the window W13/i, 'the tub, 2′7″ × 4′10″, in the north-west corner under the window');
  assert.match(note, /shower, 3′0″ × 4′0″, is in the south-west corner behind frameless clear glass[^.]*fixed panel with a hinged glass door on its east side[^.]*drain is in the middle of its floor/i, 'the shower, 3′0″ × 4′0″, in the south-west corner behind frameless glass, with a hinged glass door on its east side and its drain in the middle of its floor');
  assert.match(note, /stacked stone on the vanity wall \(east\)/i, 'the stone on the vanity wall, the east wall');
  assert.doesNotMatch(note, /vanity[^.]*north wall|on the right|in a row|lengthwise|walk-in shower|no door|shower[^.]*3′0″ × 5′0″|wall-hung|ledge|cistern|frosted|slot drain|seventeenth round|eighteenth round/i, 'and no word of the layout of the seventeenth and eighteenth rounds: the vanity on the north wall, the row along the south wall, a walk-in shower without a door, the wall-hung bowl on its ledge');
  assert.doesNotMatch(note, /compact|toilet is on the east wall|toilet in the middle|toilet[^.]*(hidden|out of (sight|view)|not (seen|visible))/i, 'no word of the tenth round\'s places or of a toilet in the middle, and none that the toilet is hidden');
  assert.doesNotMatch(note, /paper stand|clear glazing/i, 'and no word of a paper stand or of clear glazing');
  assert.match(text, /linen cabinet with a flush white front closes the former niche/i, 'a linen cabinet with a flush white front closes the former linen niche, where the hall closet was');
  assert.match(text, /skylight/i, 'the room has a skylight');
  assert.doesNotMatch(text, /no skylight/i, 'no word of a room without a skylight');
  // the ninth round's layout, the sixth round's and the finishes of the third round are gone (the walls of the seventh round have a test of their own below)
  assert.doesNotMatch(text, /tub[^.]*north-west|toilet[^.]*south-east|entry nook|(entered|reached) (only )?(from|through) the (walk-in )?closet|closet[^.]*way into the bathroom/i, 'no word of the ninth round\'s layout');
  assert.doesNotMatch(text, /shower[^.]*north-west|vanity[^.]*south wall|south wall[^.]*vanity/i, 'no word of the sixth round\'s layout');
  assert.doesNotMatch(text, /sage|subway|encaustic|brass|blue-and-cream/i, 'no word of the green shower tile, the brass or the patterned floor');
  // no view describes the open dressing area, its wardrobes or the entry nook any more
  const stale = Object.entries(design.views).filter(([, o]) => /dressing area|open wardrobe|entry nook/i.test(o.title + ' ' + o.text)).map(([k]) => k);
  assert.deepEqual(stale, [], 'views that still describe the open dressing area or the entry nook');
  // the owner's sixth round is still listed, and its entries that later rounds overtook say so
  const rounds = design.owner_changes || [], sixth = rounds.find((r) => r.round === 6);
  assert.ok(sixth && sixth.changes.length >= 4, 'design.json has the sixth round of the owner\'s changes');
  const says = (round, ...res) => round.changes.some((c) => res.every((re) => re.test(c)));
  assert.ok(says(sixth, /walk-in closet/i, /door/i), 'sixth round: the walk-in closet is a room with a door');
  assert.ok(says(sixth, /shower/i, /window/i, /3'-0"/, /7'-6"/), 'sixth round: the front suite\'s shower window runs from a 3\'-0" sill to a 7\'-6" head');
  assert.ok(says(sixth, /stone/i, /vanity wall/i), 'sixth round: the stone is on the vanity wall');
  assert.ok(says(sixth, /primary bedroom/i, /both west windows/i), 'sixth round: both west windows of the primary bedroom are kept');
  assert.deepEqual(sixth.changes.filter((c) => /vestibule|6'-1" x 8'-0"|north-west corner/i.test(c) && !(/ninth round/i.test(c) && /tenth/i.test(c))).map((c) => c.slice(0, 80)), [], 'entries of the sixth round about the old closet, the old vestibule or the old bathroom layout that do not name the ninth round and the tenth');
  // the owner's ninth round is still listed, in its own words, and every entry the tenth round overtook says so
  const ninth = rounds.find((r) => r.round === 9);
  assert.ok(ninth && ninth.changes.length >= 5, 'design.json has the ninth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.ok(/option b/i.test(ninth.changes[0]) && /optionB\.pdf|SKA005/.test(ninth.changes[0]), 'its first entry names the architect\'s Option B and the sheet');
  assert.ok(says(ninth, /primary bedroom/i, /13'-0"/), 'ninth round: the primary bedroom is 13\'-0" deep');
  assert.ok(says(ninth, /walk-in closet/i, /7'-6" x 5'-0"/), 'ninth round: the walk-in closet was 7\'-6" x 5\'-0"');
  assert.deepEqual(ninth.changes.filter((c) => /entry nook|7'-6" x 5'-0"|hall closet|over the tub|north-west corner|option b/i.test(c) && !/tenth round/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the ninth round about the entry nook, the old closet, the hall closet or the old bathroom that do not name the tenth round');
  // the owner's tenth round
  const tenth = rounds.find((r) => r.round === 10);
  assert.ok(tenth, 'design.json has the tenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 10], tenth, 'and it is the last but nine');
  assert.match(String(tenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.ok(tenth.changes.length >= 6, 'with its entries (' + tenth.changes.length + ')');
  assert.ok(/hand-marked/i.test(tenth.changes[0]) && /newOptionB\.jpg/.test(tenth.changes[0]), 'its first entry names the owner\'s hand-marked plan and its file');
  assert.ok(/every other room/i.test(tenth.changes[0]) && /as (they|it) (were|was)|unchanged/i.test(tenth.changes[0]), 'and says that every other room and the exterior are as they were');
  assert.ok(says(tenth, /walk-in closet/i, /6'-1" x 5'-0"/, /one door/i, /no longer the way into the bathroom/i), 'tenth round: the walk-in closet, 6\'-1" x 5\'-0", has one door and is no longer the way into the bathroom');
  assert.ok(says(tenth, /^vestibule/i, /4'-7"/), 'tenth round: the vestibule is 4\'-7" wide');
  assert.ok(says(tenth, /^walk-in closet/i, /north end of that wall/i, /from the vestibule/i, /slides south/i), 'tenth round: the closet\'s door is told where that round built it, at the north end of the east wall, from the vestibule');
  assert.deepEqual(tenth.changes.filter((c) => /closet's sliding door|^walk-in closet/i.test(c) && !/fourteenth round/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the tenth round about the closet\'s door that do not name the fourteenth round');
  assert.ok(says(tenth, /suite door/i, /hinged/i, /into the hall/i), 'tenth round: the suite door swings out into the hall');
  assert.ok(says(tenth, /primary bathroom/i, /9'-6" x 9'-5"/, /from the vestibule/i, /hinged door/i), 'tenth round: the bathroom, 9\'-6" x 9\'-5", is entered from the vestibule through a hinged door');
  assert.ok(says(tenth, /vanity/i, /north wall/i, /stone/i), 'tenth round: the vanity and the stone are on the north wall');
  assert.ok(says(tenth, /shower/i, /south wall/i, /tub/i, /south-east/i, /toilet/i, /east wall/i), 'tenth round: the shower along the south wall, the tub in the south-east corner, the toilet on the east wall');
  assert.deepEqual(tenth.changes.filter((c) => /toilet/i.test(c) && !(/eleventh round/i.test(c) && /twelfth/i.test(c) && /seventeenth/i.test(c))).map((c) => c.slice(0, 80)), [], 'entries of the tenth round about the vanity, the shower, the tub and the toilet that do not name the eleventh, the twelfth and the seventeenth round');
  assert.ok(says(tenth, /^primary bathroom/i, /seventeenth, which lays them out as they stand now/i, /north wall again, as in this round/i, /in a row along the south wall/i), 'tenth round: the bathroom\'s entry says what the seventeenth round made of it: the vanity on the north wall again, the toilet, the tub and a walk-in shower in a row along the south wall');
  assert.ok(says(tenth, /linen niche/i, /hall closet/i), 'tenth round: the hall closet is a linen niche of the bathroom');
  assert.ok(says(tenth, /window/i, /4'-0" x 3'-0"/, /further south/i), 'tenth round: the bathroom\'s window stands further south');
  assert.ok(says(tenth, /skylights?/i, /three/i), 'tenth round: the three skylights');
  // the owner's eleventh round: the bath's shower, toilet and tub in a row, and nothing else
  const eleventh = rounds.find((r) => r.round === 11);
  assert.ok(eleventh, 'design.json has the eleventh round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 9], eleventh, 'and it is the last but eight');
  assert.match(String(eleventh.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.ok(/left most one is shower/i.test(eleventh.changes[0]) && /right most one is bath tub/i.test(eleventh.changes[0]) && /in between we have toilet/i.test(eleventh.changes[0]), 'its first entry quotes the owner: shower left most, tub right most, toilet in between');
  assert.ok(/every other room/i.test(eleventh.changes[0]) && /as (they|it) (were|was)|unchanged/i.test(eleventh.changes[0]), 'and says that the rest of the room and every other room are as they were');
  assert.ok(says(eleventh, /^shower/i, /left/i, /south-east/i, /3'-0" x 5'-0"/, /door/i), 'eleventh round: the shower, 3\'-0" x 5\'-0", on the left in the south-east corner, with its glass door');
  assert.ok(says(eleventh, /^toilet/i, /middle/i, /south wall/i), 'eleventh round: the toilet in the middle, on the south wall');
  assert.ok(says(eleventh, /^tub/i, /right/i, /south-west/i, /2'-7" x 4'-10"/, /window/i), 'eleventh round: the tub, 2\'-7" x 4\'-10", on the right in the south-west corner by the window');
  assert.deepEqual(eleventh.changes.filter((c) => !(/twelfth round/i.test(c) && /seventeenth round/i.test(c))).map((c) => c.slice(0, 80)), [], 'entries of the eleventh round that do not name the twelfth round, which overtook them all, and the seventeenth, which returned to a row on that wall');
  assert.ok(/seventeenth round returned to a row on this wall, with the toilet and the tub changed over and the shower open toward the door/i.test(eleventh.changes[0]), 'its first entry says that the seventeenth round returned to a row on that wall, with the toilet and the tub changed over and the shower open');
  assert.ok(says(eleventh, /^shower/i, /since the seventeenth round it stands in the south-east corner again, 3'-0" x 5'-0"/i, /walk-in shower/i, /glass door[^.]*gone/i) && says(eleventh, /^toilet/i, /since the seventeenth round[^.]*where this round had the tub/i) && says(eleventh, /^tub/i, /since the seventeenth round[^.]*where this round had the toilet/i), 'and its entries about the shower, the toilet and the tub say where the seventeenth round has each');
  assert.ok(says(eleventh, /^toilet/i, /its tank on the south wall/i, /eighteenth round replaced it there with a wall-hung bowl without a tank, on a low ledge/i, /hung the paper on the window wall/i) && says(eleventh, /^where the shower/i, /ceiling lights are where the twelfth round put them/i, /exhaust fan stayed where the twelfth round put it until the eighteenth, which moved its grille back over the shower, where it was in this round/i), 'eleventh round: the toilet\'s entry keeps its words and says that the eighteenth round replaced the toilet with a wall-hung bowl and hung the paper on the wall; the last entry says that the eighteenth moved the exhaust grille back over the shower');
  // the owner's twelfth round: the bath's fixtures laid out again, and nothing else
  const twelfth = rounds.find((r) => r.round === 12);
  assert.ok(twelfth, 'design.json has the twelfth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 8], twelfth, 'and it is the last but seven');
  assert.match(String(twelfth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.ok(/wall shared with the shared bathroom/i.test(twelfth.changes[0]) && /On the right hand side, there is the toilet/.test(twelfth.changes[0]) && /The shower and the bathtub are next to the wall with the window/.test(twelfth.changes[0]), 'its first entry quotes the owner: the double sinks at the wall shared with the shared bathroom, the toilet on the right hand side, the shower and the bathtub at the wall with the window');
  assert.ok(/every other room/i.test(twelfth.changes[0]) && /as (they|it) (were|was)|unchanged/i.test(twelfth.changes[0]), 'and says that the room and every other room are as they were');
  assert.ok(says(twelfth, /vanity/i, /east wall/i, /shared bathroom/i, /6'-5"/, /stone/i), 'twelfth round: the 6\'-5" vanity and the stone on the east wall, the wall shared with the shared bathroom');
  assert.ok(says(twelfth, /^toilet/i, /north wall/i, /walk-in closet/i, /right/i), 'twelfth round: the toilet on the north wall, the wall shared with the walk-in closet, on the right');
  assert.ok(says(twelfth, /^tub/i, /west wall/i, /2'-7" x 4'-10"/, /under the window/i), 'twelfth round: the tub, 2\'-7" x 4\'-10", along the west wall under the window');
  assert.ok(says(twelfth, /^shower/i, /south-west/i, /4'-0" x 3'-0"/, /door/i), 'twelfth round: the shower, 4\'-0" x 3\'-0", in the south-west corner, with its glass door');
  assert.ok(says(twelfth, /^double vanity/i, /floating oak vanity/i, /Superseded in part by the fifteenth round: the vanity unit is replaced/), 'twelfth round: the vanity\'s entry keeps its own words and says that the fifteenth round replaced the vanity unit');
  assert.deepEqual(twelfth.changes.filter((c) => !/Superseded by the seventeenth round/.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the twelfth round that do not say "Superseded by the seventeenth round", which laid the bathroom out again');
  assert.deepEqual(twelfth.changes.filter((c) => /thirteenth|fourteenth|sixteenth/i.test(c) || (/fifteenth/i.test(c) && !/^double vanity/i.test(c))).map((c) => c.slice(0, 80)), [], 'entries of the twelfth round that name the thirteenth, the fourteenth or the sixteenth round, or the fifteenth outside the vanity\'s entry (every entry names the seventeenth; the toilet\'s and the last also name the eighteenth)');
  assert.ok(says(twelfth, /^toilet/i, /Superseded by the seventeenth round, which put the toilet on the south wall/, /its paper on a floor stand against the window wall/i, /since the eighteenth round the toilet there is a wall-hung bowl without a tank, and the paper hangs on a holder on the window wall/i) && says(twelfth, /^where the row stood/i, /ceiling lights are where this round put them/i, /exhaust fan stayed where this round put it until the eighteenth, which moved its grille over the shower's entrance/i), 'twelfth round: the toilet\'s entry and the last entry say what the eighteenth round made of the toilet, the paper and the exhaust fan');
  assert.deepEqual(twelfth.changes.filter((c) => /eighteenth/i.test(c)).map((c) => c.slice(0, 6)), ['Toilet', 'Where '], 'and no other entry of the twelfth round names the eighteenth');
  assert.ok(says(twelfth, /^primary bathroom/i, /Superseded by the seventeenth round, which lays the bathroom's fixtures out again/, /vanity on the north wall/i, /in a row along the south wall/i) && says(twelfth, /^shower/i, /Superseded by the seventeenth round: a walk-in shower in the south-east corner, 3'-0" x 5'-0", without a door/), 'twelfth round: its entries say what the seventeenth round made of the layout and of the shower');
  // the thirteenth round (2026-12-02) was withdrawn at the owner's request, like the eighth: it keeps its number
  // and its date and is one line, which says what the round had done and what became of it
  const thirteenth = rounds.find((r) => r.round === 13);
  assert.ok(thirteenth, 'design.json has the thirteenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 7], thirteenth, 'and it is the last but six');
  assert.match(String(thirteenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.equal(thirteenth.changes.length, 1, 'the withdrawn thirteenth round is one line');
  assert.match(thirteenth.changes[0], /^Withdrawn at the owner's request/, 'which begins "Withdrawn at the owner\'s request"');
  assert.ok(/primary bathroom/i.test(thirteenth.changes[0]) && /walk-in closet's door/i.test(thirteenth.changes[0]), 'names what the round had done: the primary bathroom laid out again, the walk-in closet\'s door turned to the bedroom');
  assert.ok(/went back to the twelfth round/i.test(thirteenth.changes[0]) && /bathroom is as that round built it/i.test(thirteenth.changes[0]), 'says that the tour went back to the twelfth round and that the bathroom is as that round built it');
  assert.match(thirteenth.changes[0], /closet's door was turned to the bedroom again in the fourteenth round/i, 'and that the closet\'s door was turned to the bedroom again in the fourteenth round');
  assert.match(thirteenth.changes[0], /bathroom's fixtures were laid out again in the seventeenth/i, 'and that the bathroom\'s fixtures were laid out again in the seventeenth');
  // the owner's fourteenth round: the walk-in closet's door faces the bed, and nothing else
  const fourteenth = rounds.find((r) => r.round === 14);
  assert.ok(fourteenth, 'design.json has the fourteenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 6], fourteenth, 'and it is the last but five');
  assert.match(String(fourteenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.equal(fourteenth.changes.length, 3, 'with its three entries: the door, the closed east wall, the closet\'s inside');
  assert.ok(/update the layout of the walkin closet/.test(fourteenth.changes[0]) && /walkin closet in primary bedroom is facing the bed/.test(fourteenth.changes[0]), 'its first entry quotes the owner: update the layout of the walkin closet so that the walkin closet in primary bedroom is facing the bed');
  assert.ok(/every other room/i.test(fourteenth.changes[0]) && /as (they|it) (were|was)|unchanged/i.test(fourteenth.changes[0]), 'and says that the closet\'s size, the bedroom and every other room are as they were');
  assert.match(fourteenth.changes[0], /primary bathroom is as the twelfth round built it/i, 'and that the primary bathroom is as the twelfth round built it');
  assert.match(fourteenth.changes[0], /its fixtures were laid out again in the seventeenth/i, 'with the clause that its fixtures were laid out again in the seventeenth round');
  assert.ok(says(fourteenth, /pocket door/i, /north wall/i, /bedroom's south wall/i, /2'-4" x 6'-8"/, /garden/i), 'fourteenth round: the same 2\'-4" x 6\'-8" pocket door in the closet\'s north wall, the bedroom\'s south wall, facing the garden');
  assert.ok(says(fourteenth, /east wall/i, /closed/i, /vestibule side/i), 'fourteenth round: the old doorway in the east wall is closed, plain on the vestibule side too');
  assert.ok(says(fourteenth, /tower/i, /east wall/i, /open shelves/i, /north wall holds nothing but the door/i), 'fourteenth round: the tower and open shelves on the east wall, nothing on the north wall but the door');
  // the owner's fifteenth round: the primary bathroom's vanity unit after the owner's three photos, and nothing else
  const fifteenth = rounds.find((r) => r.round === 15);
  assert.ok(fifteenth, 'design.json has the fifteenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 5], fifteenth, 'and it is the last but four');
  assert.match(String(fifteenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.ok(/there are 3 images for the primary bath sink/.test(fifteenth.changes[0]) && /you should update the 3D model based on that primary bath sink/.test(fifteenth.changes[0]), 'its first entry quotes the owner: there are 3 images for the primary bath sink, you should update the 3D model based on that primary bath sink');
  assert.ok(/^primary bathroom, the vanity only/i.test(fifteenth.changes[0]) && /floor-standing cabinet/i.test(fifteenth.changes[0]) && /warm off-white/i.test(fifteenth.changes[0]) && /marble top/i.test(fifteenth.changes[0]), 'and names the vanity\'s make: a floor-standing cabinet painted a warm off-white, under a marble top');
  assert.ok(says(fifteenth, /vanity/i, /east wall/i, /shared bathroom/i, /6'-5"/, /3'-0" short of the door's wall/i), 'fifteenth round: in the same place and at the same size, 6\'-5" on the east wall, the wall shared with the shared bathroom');
  assert.ok(says(fifteenth, /sink bays/i, /framed panel doors/i, /drawer bay/i, /reeded/i, /knobs/i, /bronze/i, /plinth/i), 'fifteenth round: two sink bays with framed panel doors, a drawer bay with a reeded drawer, bronze knobs, a plinth');
  assert.ok(says(fifteenth, /marble/i, /grey veins/i, /basins/i, /under the marble/i, /tap set/i, /nickel/i), 'fifteenth round: the veined marble top, the basins under it, a tap set in nickel at each');
  assert.ok(says(fifteenth, /^gone/i, /floating oak slab/i, /carved into the wood/i, /basket/i), 'fifteenth round: what went, the floating oak slab with its carved basins and the basket under it');
  assert.ok(says(fifteenth, /stone wall/i, /timber beam/i, /mirrors/i, /lamps/i, /about 2 3\/4 in/, /every other room/i, /as (they|it) (were|was)|unchanged/i), 'fifteenth round: what stays, the stone wall, the timber beam, the mirrors and the lamps (moved about 2 3/4 in with the basins), and every other room is as it was');
  assert.deepEqual(fifteenth.changes.filter((c) => /cream|brass|subway|sage|compact|2\.7 in/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the fifteenth round with a word that is not this vanity\'s: the paint is a warm off-white, the knobs bronze, each basin about 2 3/4 in further out');
  assert.ok(says(fifteenth, /^primary bathroom, the vanity only/i, /Superseded in part by the seventeenth round: the same cabinet stands on the north wall/) && says(fifteenth, /^what stays/i, /Superseded in part by the seventeenth round, which lays the bathroom's fixtures out again/), 'fifteenth round: its first and its last entry say what the seventeenth round made of the vanity\'s place and of the rest of the bathroom');
  assert.ok(says(fifteenth, /^gone/i, /stand on the marble/i, /Since the eighteenth round the cactus stands 3 in further east on the marble/) && says(fifteenth, /^what stays/i, /The eighteenth round added a second outlet, in the marble upstand between the two basins, and replaced the toilet with a wall-hung bowl/), 'fifteenth round: its third entry says that the cactus stands 3 in further east since the eighteenth round, its last that the eighteenth added a second outlet in the upstand and replaced the toilet');
  // entries of earlier rounds that tell of the oak vanity keep their words and say that the fifteenth round replaced it
  const oak = rounds.filter((r) => r.round < 15).flatMap((r) => r.changes.filter((c) => /oak (trough )?vanity/i.test(c)).map((c) => [r.round, c]));
  assert.deepEqual([...new Set(oak.map(([n]) => n))], [3, 6, 7, 12], 'the third, sixth, seventh and twelfth rounds tell of the oak vanity');
  assert.deepEqual(oak.filter(([, c]) => !/fifteenth/i.test(c)).map(([n, c]) => 'round ' + n + ': ' + c.slice(0, 70)), [], 'entries of earlier rounds about the oak vanity that do not name the fifteenth round');
  // the owner's sixteenth round: the Bedroom 3 bathroom re-arranged so that its open door shows the vanity and not
  // the toilet, and nothing else. The door D05 is still a sliding pocket door, 2'-6" wide (it was 2'-11 1/4"); the
  // round says in plain words what it does not achieve (from the bed the front of the toilet shows at an angle)
  const sixteenth = rounds.find((r) => r.round === 16);
  assert.ok(sixteenth, 'design.json has the sixteenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 4], sixteenth, 'and it is the last but three');
  assert.match(String(sixteenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.equal(sixteenth.changes.length, 4, 'with its four entries: the vanity that faces the door, the toilet, the door, what stays');
  assert.ok(/I don't think it's a good idea to view the front suite to see the toilet direct in that suite, I mean, bedroom 3, can you redesign that part\?/.test(sixteenth.changes[0]), 'its first entry quotes the owner: I don\'t think it\'s a good idea to view the front suite to see the toilet direct in that suite, I mean, bedroom 3, can you redesign that part?');
  assert.ok(/^bedroom 3 bathroom/i.test(sixteenth.changes[0]) && /the front suite is Bedroom 3 with its bathroom/.test(sixteenth.changes[0]), 'names the room, the Bedroom 3 bathroom, and says once what the owner\'s "front suite" is');
  assert.ok(/vanity now faces the door/i.test(sixteenth.changes[0]) && /north wall/i.test(sixteenth.changes[0]) && /mirror/i.test(sixteenth.changes[0]) && /black fluted tile/i.test(sixteenth.changes[0]) && /open door frames the vanity/i.test(sixteenth.changes[0]), 'and names what the open door shows now: the vanity and its mirror on the north wall, on the black fluted tile, facing the door');
  assert.ok(says(sixteenth, /^toilet/i, /east wall/i, /beside the door/i, /facing the shower/i, /flush plate/i, /paper holder/i, /light porcelain tile/i), 'sixteenth round: the same toilet on the east wall beside the door, facing the shower, with its flush plate and the paper holder, and the light tile on that wall');
  assert.ok(says(sixteenth, /^door/i, /still a sliding pocket door/i, /2'-6" wide/, /it was 2'-11 1\/4"/, /6 7\/8 in further west/, /covers the toilet/i, /nothing of the toilet or its flush plate is seen/i), 'sixteenth round: the door is still a sliding pocket door, 2\'-6" wide (it was 2\'-11 1/4"), its east edge 6 7/8 in further west; the wall beside it covers the toilet');
  assert.ok(says(sixteenth, /^door/i, /does not achieve/i, /from the bed/i, /front of the toilet/i, /about a third/i, /about a fifth/i), 'and the same entry says what the round does not achieve: from the bed the front of the toilet shows, about a third of its width from one pillow and about a fifth from the other');
  assert.ok(says(sixteenth, /^what stays/i, /shower/i, /window/i, /same pieces/i, /8'-3" x 5'-0"/, /every other room/i, /as (they|it) (were|was)|unchanged/i), 'sixteenth round: what stays, the shower and its window, the same pieces in new places, the room\'s size 8\'-3" x 5\'-0", and every other room is as it was');
  assert.deepEqual(rounds.filter((r) => r.round < 16).flatMap((r) => r.changes.filter((c) => /sixteenth/i.test(c)).map((c) => 'round ' + r.round + ': ' + c.slice(0, 70))), [], 'entries of earlier rounds that name the sixteenth round: none described what it changed, so none is reworded');
  // the schedule and the tour: since the nineteenth round D05 is a hinged door, 2'-4" wide, hung on its east jamb
  // and swinging into the bathroom, as sheet A2.1 draws it (the sixteenth round's sliding pocket door, 2'-6" wide,
  // until then), in the wall between the bathroom and Bedroom 3; the straight step from the bathroom's stop into
  // the bedroom passes through it, clear of both edges. With the door open the toilet is seen from the bedroom
  // again, and the nineteenth round says so
  const d05 = measurements.doors.find((d) => d.id === 'D05'), bath3 = measurements.rooms.find((r) => /^bedroom 3 bathroom$/i.test(r.name)), bed3 = measurements.rooms.find((r) => /^bedroom 3$/i.test(r.name));
  assert.ok(d05 && bath3 && bed3, 'the schedule has the door D05, the Bedroom 3 bathroom and Bedroom 3');
  assert.ok(d05.leaf === 'hinged' && /hinged/i.test(d05.type) && !/pocket|sliding/i.test(d05.type) && Math.abs(d05.width - 2.333) < 0.01 && Math.abs(d05.end - d05.start - d05.width) < 0.01 && Math.abs(d05.head - 6.67) < 0.02, 'D05 is a hinged door 2\'-4" wide and 6\'-8" high (sheet A2.1; a pocket door 2\'-6" wide from the sixteenth round to the eighteenth), got ' + d05.type + ', ' + d05.width + ' x ' + d05.head);
  assert.ok(d05.hinge === 'east' && d05.swing === 'north' && /east jamb/i.test(d05.type) && /into the bathroom/i.test(d05.type), 'hung on its east jamb, swinging north into the bathroom ("' + d05.type + '")');
  const nineteenth = rounds.find((r) => r.round === 19);
  assert.ok(nineteenth && says(nineteenth, /^bedroom 3 bathroom, laid out as the floor plan draws it/i, /hinged door \(2'-4"\) at the east end of the south wall, where it had a pocket door/, /With the door open the toilet is seen from the bedroom again: this undoes the sixteenth round, as the plan draws it/), 'the nineteenth round says in plain words that the door is hinged where it was a pocket door, and that with the door open the toilet is seen from the bedroom again, which undoes the sixteenth round');
  assert.deepEqual(sixteenth.changes.filter((c) => !/nineteenth round/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the sixteenth round that do not name the nineteenth round, which undid it');
  assert.ok(d05.axis === 'x' && d05.c > bath3.bounds_ft[3] && d05.c < bed3.bounds_ft[2] && d05.start > bath3.bounds_ft[0] && d05.end < bath3.bounds_ft[1], 'in the wall between the bathroom (north of it) and Bedroom 3 (south of it), within the bathroom\'s width');
  assert.ok(Math.abs(bath3.width_ft - 8.25) < 0.01 && Math.abs(bath3.depth_ft - 5) < 0.01, 'the bathroom is 8\'-3" x 5\'-0" as before, got ' + bath3.width_ft + ' x ' + bath3.depth_ft);
  assert.deepEqual(planHas('D05'), [], 'targets missing in dimension-plan.svg');
  const tBath3 = named(/^bedroom 3 bathroom$/i), tBed3 = named(/^bedroom 3$/i), in3 = standing(tBath3);
  assert.equal(in3.length, 1, 'one sweep stands in the Bedroom 3 bathroom (' + in3.map((s) => s.id).join(', ') + ')');
  const out3 = in3[0].links.map((id) => byId.get(id));
  assert.ok(out3.length >= 1 && out3.every((s) => holds(tBed3, s.p[0], s.p[2])), 'it links to Bedroom 3 and to nothing else (' + in3[0].links.join(', ') + ')');
  assert.deepEqual(out3.filter((s) => !through(in3[0], s, d05, 0.5).ok).map((s) => in3[0].id + '-' + s.id + ' crosses the door\'s line at x ' + through(in3[0], s, d05, 0.5).at.toFixed(2) + ' (opening ' + d05.start + '..' + d05.end + ')'), [], 'links from the bathroom that do not pass through D05 at least 0.5 ft clear of both edges of its opening');
  // the owner's seventeenth round: the primary bathroom's fixtures laid out again to the owner's words, and nothing
  // else. The vanity is on the right walking in; the toilet, the tub and a walk-in shower stand in a row on the far
  // wall. The round says in plain words what the open doors show of the toilet, and no entry says that it is hidden.
  // Its entries keep their words (the toilet with its tank, the paper stand, the drain under the rain head are that
  // round's); three of them end with what the eighteenth round made of those pieces
  const seventeenth = rounds.find((r) => r.round === 17);
  assert.ok(seventeenth, 'design.json has the seventeenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 3], seventeenth, 'and it is the last but two');
  assert.match(String(seventeenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.equal(seventeenth.changes.length, 5, 'with its five entries: the request and the layout, the vanity, the row, what one sees, what stays');
  assert.deepEqual(seventeenth.changes.filter((c) => /eighteenth/i.test(c)).map((c) => c.slice(0, 8)), ['The row ', 'What one', 'What sta'], 'three of them name the eighteenth round: the row, what one sees, what stays');
  assert.ok(seventeenth.changes[0].includes('"when we enter the primary bathroom, the right hand side we have sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all placed vertically. The toilet is close to the window, the tub is in between, and we can see the shower directly from the door"'), 'its first entry quotes the owner word for word: when we enter the primary bathroom, the right hand side we have sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all placed vertically. The toilet is close to the window, the tub is in between, and we can see the shower directly from the door');
  assert.ok(/^primary bathroom, the fixtures only/i.test(seventeenth.changes[0]) && /toilet, the tub and a walk-in shower stand in a row/i.test(seventeenth.changes[0]) && /straight ahead of the door/i.test(seventeenth.changes[0]), 'names the room and the layout, and says "walk-in shower" outside the quote');
  assert.ok(says(seventeenth, /^double vanity/i, /north wall/i, /walk-in closet/i, /on the right as one walks in/i, /6'-5"/, /3 in short of the door's frame/i, /stacked stone/i, /timber beam/i, /mirrors/i, /lamps/i), 'seventeenth round: the same 6\'-5" vanity on the north wall, the wall shared with the walk-in closet, on the right, to 3 in short of the door\'s frame, with the stone, the beam, the mirrors and the lamps');
  assert.ok(says(seventeenth, /^the row/i, /south wall/i, /Bedroom 4/, /lengthwise/i, /toilet at the window end/i, /18 in from the window wall/, /5'-4" of floor before the bowl/, /paper stand stands against the window wall in front of the toilet/i, /tub in the middle/i, /2'-7" x 4'-10"/, /towel bar/i, /50 in above the floor/), 'seventeenth round: the row on the south wall, each piece lengthwise: the toilet at the window end, 18 in from the window wall with 5\'-4" of floor before the bowl, the tub, 2\'-7" x 4\'-10", in the middle, the towel bar at 50 in');
  assert.ok(says(seventeenth, /^the row/i, /walk-in shower/i, /south-east corner/i, /straight ahead of the door/i, /3'-0" x 5'-0"/, /it was 4'-0" x 3'-0"/, /with no door/i, /open toward the room's door/i, /one fixed panel of frameless glass/i, /niche in the far wall/i), 'and the walk-in shower in the south-east corner, straight ahead of the door: 3\'-0" x 5\'-0" (it was 4\'-0" x 3\'-0"), with no door, its north end open, one fixed glass panel, the niche in the far wall');
  assert.ok(says(seventeenth, /^what one sees/i, /9'-4"/, /3'-0" ahead of the door/, /toilet is in view from the bathroom's door/i, /far right corner beyond the tub/i, /top of its tank shows from the vestibule/i, /no longer shows from the hall/i), 'seventeenth round: what one sees, 9\'-4" of clear floor ahead where the vanity\'s end stood 3\'-0" ahead, and the plain sentence about the toilet: in view from the bathroom\'s door, the top of its tank from the vestibule, no longer from the hall');
  assert.deepEqual(seventeenth.changes.filter((c) => /toilet[^.]*(hidden|out of (sight|view)|not (seen|visible|in view)|cannot be seen|screened)|hides the toilet/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the seventeenth round that say or imply that the toilet is hidden');
  assert.ok(says(seventeenth, /^what stays/i, /9'-6" x 9'-5"/, /linen niche/i, /window/i, /skylight/i, /ceiling beam/i, /exhaust grille/i, /only the shower's glass door/i, /every other room is as it was/i, /second stop stands by the window/i), 'seventeenth round: what stays, the room and its size 9\'-6" x 9\'-5", the door, the linen niche, the window, the skylight, the ceiling beam, the lights and the exhaust grille, every piece itself but the shower\'s glass door, every other room; and the tour\'s second stop in the room stands by the window');
  assert.deepEqual(seventeenth.changes.filter((c) => /today's height|as before|cream|brass|compact|beside the (toilet|bowl)/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the seventeenth round with a word that is not true of it: the towel bar hangs at 50 in, the paper stand stands in front of the toilet, not beside it');
  // entries of earlier rounds that tell of this bathroom's layout keep their words and say what the seventeenth
  // made of it (rounds ten to fifteen); no entry of another earlier round names the seventeenth
  const names17 = rounds.filter((r) => r.round < 17).flatMap((r) => r.changes.filter((c) => /seventeenth/i.test(c)).map(() => r.round));
  assert.deepEqual([...new Set(names17)], [10, 11, 12, 13, 14, 15], 'the rounds whose entries name the seventeenth round: the tenth to the fifteenth, which tell of this bathroom\'s layout');
  assert.ok(says(seventeenth, /^the row/i, /Superseded in part by the eighteenth round: the toilet is a wall-hung bowl without a tank now, in the same place, on a low ledge that holds its cistern/, /5'-5" of floor before the bowl/, /paper hangs on a holder on the window wall and the floor stand is gone/i, /shower's drain is a slot drain along the foot of the far wall/i), 'seventeenth round: the row\'s entry ends with what the eighteenth round made of the toilet, the paper and the drain');
  assert.ok(says(seventeenth, /^what one sees/i, /Superseded in part by the eighteenth round: the toilet has no tank now/, /It is still in view from the bathroom's door/, /sliver of its seat still shows from the vestibule/i, /low white ledge, larger than the tank was, stands where the tank stood/i), 'seventeenth round: the entry about what one sees ends with the eighteenth round\'s plain sentence: no tank, the toilet still in view from the door, a sliver of its seat from the vestibule, and a ledge larger than the tank where the tank stood');
  assert.ok(says(seventeenth, /^what stays/i, /Since the eighteenth round the exhaust grille is over the shower's entrance, the window's three lower lites are frosted, and a second outlet lies in the vanity's marble upstand/), 'seventeenth round: the entry about what stays ends with what the eighteenth round changed of it: the exhaust grille, the window\'s lower lites, a second outlet');
  // the owner's eighteenth round, the last but one: nine small refinements of the primary bathroom, built at the owner's
  // word after a design review of the finished room; the seventeenth round's layout stays. The toilet is a
  // wall-hung bowl on a low ledge, the paper hangs on the wall, a towel rail hangs under the window, whose lower
  // lites are frosted; the shower has a stay, a slot drain and a lit niche, and the exhaust grille is over its
  // entrance; the vanity has a second outlet. The last entry says in plain words what one still sees of the toilet
  // and of the ledge behind it: no entry says that the toilet is hidden, that less white shows in that corner or
  // that nothing shows from the vestibule
  const eighteenth = rounds.find((r) => r.round === 18);
  assert.ok(eighteenth, 'design.json has the eighteenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 2], eighteenth, 'and it is the last but one');
  assert.match(String(eighteenth.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  assert.equal(eighteenth.changes.length, 6, 'with its six entries: the request and that the layout stays, the toilet, the window and the towel rail, the shower, the vanity, what one sees and what stays');
  assert.ok(eighteenth.changes[0].includes('("ok put these optimization into it")'), 'its first entry quotes the owner word for word: ok put these optimization into it');
  assert.equal(eighteenth.changes.join(' ').split('ok put these optimization into it').length - 1, 1, 'the quote stands once in the round');
  assert.deepEqual(eighteenth.changes.map((c) => c.replace('"ok put these optimization into it"', '')).filter((c) => /optimi[sz]/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the eighteenth round that say "optimization" outside the owner\'s quote: the round\'s own word is "refinements"');
  assert.ok(/^primary bathroom, nine small refinements built at the owner's word/i.test(eighteenth.changes[0]) && /after a design review of the finished room/i.test(eighteenth.changes[0]) && /seventeenth round's layout stays as it is/i.test(eighteenth.changes[0]) && /are where they were/i.test(eighteenth.changes[0]), 'names the room, says that the nine refinements follow a design review of the finished room, and that the seventeenth round\'s layout stays: the fixtures are where they were');
  assert.ok(says(eighteenth, /^toilet, in the same place/i, /wall-hung bowl/i, /without a tank/i, /18 in from the window wall and from the tub, as it was/i, /16 1\/2 in above the floor/, /5'-5" of floor/, /cistern is inside a low white ledge against the far wall, behind the bowl/i, /2'-9 1\/4" long/, /6 in deep and 34 in high/, /cap of white stone level with the vanity's top/i, /flush plate/i, /timber shelf is on the wall above the ledge/i), 'eighteenth round: the toilet is a wall-hung bowl without a tank, in the same place (18 in from the window wall and from the tub, 5\'-5" of floor before it), on a low white ledge 2\'-9 1/4" long, 6 in deep and 34 in high that holds the cistern, with a stone cap level with the vanity\'s top and the flush plate on it; the shelf is above the ledge');
  assert.ok(says(eighteenth, /^toilet/i, /paper roll hangs on a holder on the window wall, 26 in above the floor and 10 3\/4 in in front of the bowl/i, /Gone: the floor-standing toilet with its tank, and the floor stand for the paper/), 'and the paper roll hangs on a holder on the window wall, 26 in up and 10 3/4 in in front of the bowl; the toilet with its tank and the floor stand are gone');
  assert.ok(says(eighteenth, /^window and towel rail/i, /three lower lites are frosted glass now/i, /three upper lites stay clear/i, /frame, its grid bars, its stone sill and its size are as they were/i, /still fixed/i, /2'-6" towel rail in brushed nickel/i, /40 in above the floor and 7 1\/4 in under the sill/, /12 3\/4 in south of the vanity's front/, /two off-white bath towels, each folded in half lengthwise/i, /floor before the window stays open/i, /robe hooks stay/i), 'eighteenth round: the window\'s three lower lites are frosted and its three upper lites clear, in the same frame, still fixed; under it a 2\'-6" towel rail at 40 in with two folded off-white bath towels; the floor before the window stays open');
  assert.ok(says(eighteenth, /^shower, four things/i, /slim stay in brushed nickel, 3\/4 in thick/i, /free top corner/i, /6'-7" above the floor/, /8'-0" ceiling/, /7 in east of the ceiling beam/, /nothing stands in or across the shower's open end/i), 'eighteenth round: a slim nickel stay, 3/4 in thick, holds the shower\'s glass panel at its free top corner, from 6\'-7" to the 8\'-0" ceiling, 7 in east of the ceiling beam; nothing stands in or across the shower\'s open end');
  assert.ok(says(eighteenth, /^shower/i, /slot drain along the foot of the far wall, 2'-8" long and 2 3\/4 in wide, 3 in off that wall's tile/i, /floor's own mosaic/i, /replaces the square grate in the middle of the floor/i, /warm light, a 1'-4" strip under the head of the niche/i, /exhaust grille is in the ceiling over the shower's entrance, 5 1\/2 in east of the glass line and midway between the two east ceiling lights/i, /it was above the tub/i, /four ceiling lights are where they were/i), 'and the slot drain along the far wall (2\'-8" x 2 3/4 in, 3 in off the tile, in place of the square grate), the warm light under the head of the niche, and the exhaust grille over the shower\'s entrance, which was above the tub');
  assert.ok(says(eighteenth, /^vanity/i, /second outlet/i, /lying on its side in the marble upstand between the two basins/i, /its middle 14 in from each basin/, /cactus on the top stands 3 in further east/i, /outlet on the window wall at the end of the vanity stays/i, /as they were/i), 'eighteenth round: a second outlet lies on its side in the marble upstand between the two basins, 14 in from each; the cactus stands 3 in further east; the first outlet and the vanity itself stay');
  assert.ok(says(eighteenth, /^what one sees and what stays/i, /toilet is still in view from the bathroom's door, in the far right corner beyond the tub/i, /It has no tank now, so less of the toilet itself shows from the door/, /from the vestibule a sliver of its seat still shows/i, /low white ledge stands where the tank stood and is larger than the tank was/i, /it shows from the door and from the vestibule/i, /reads as wall/i, /about half as much of the view from the door as the square grate did/i), 'eighteenth round: what one sees, in plain words: the toilet is still in view from the bathroom\'s door; it has no tank, so less of it shows, and a sliver of its seat from the vestibule; the ledge where the tank stood is larger than the tank was and shows from both places; the slot drain takes about half the view the grate took');
  assert.ok(says(eighteenth, /^what one sees and what stays/i, /What stays: the layout and the room's size, 9'-6" x 9'-5"/, /place of every fixture/i, /size of the vanity, the tub and the shower/i, /shower's glass panel itself/i, /ceiling lights/i, /finishes/i, /skylight/i, /every other room is as it was/i, /every stop and every opening view of the tour/i), 'and what stays: the layout and the room\'s size 9\'-6" x 9\'-5", every fixture\'s place, the glass panel itself, the ceiling lights, the finishes, the door and the skylight, every other room, every stop and opening view of the tour');
  assert.deepEqual(eighteenth.changes.filter((c) => /toilet[^.]*(hidden|out of (sight|view)|not (seen|visible|in view)|cannot be seen|screened)|hides the toilet|less white|nothing[^.]*(shows|is seen|is in view)[^.]*vestibule|vestibule[^.]*nothing[^.]*(shows|is seen|is in view)/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the eighteenth round that say or imply that the toilet is hidden, that less white shows in that corner, or that nothing shows from the vestibule');
  assert.deepEqual(eighteenth.changes.filter((c) => /as before|cream|brass|compact|a third|a quarter|its tank on|paper stand|drain under the rain head|over the tub/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries of the eighteenth round with a word that is not true of it: the towels are off-white, the fittings nickel, the drain\'s cover takes about half of the grate\'s view (not a third or a quarter), the grille was above the tub');
  // entries of earlier rounds that tell of the pieces this round replaced keep their words and say what the
  // eighteenth made of them: the eleventh and the twelfth (the toilet, the paper, the exhaust fan), the fifteenth (the
  // cactus, the outlet, the toilet) and the seventeenth (above); no entry of another earlier round names the eighteenth
  const names18 = rounds.filter((r) => r.round < 18).flatMap((r) => r.changes.filter((c) => /eighteenth/i.test(c)).map(() => r.round));
  assert.deepEqual([...new Set(names18)], [11, 12, 15, 17], 'the rounds whose entries name the eighteenth round: the eleventh, the twelfth, the fifteenth and the seventeenth, which tell of the pieces it replaced');
  // the schedule follows: nothing of the room's size, its door or its window's size and place changes
  assert.ok(Math.abs(bath.bounds[2] - bath.bounds[0] - 9.5) < 0.01 && Math.abs(bath.bounds[3] - bath.bounds[1] - 9.417) < 0.01, 'the bathroom is 9\'-6" x 9\'-5", as before the eighteenth round and after the nineteenth (' + bath.bounds.join(', ') + ')');
  // the tour follows the nineteenth round's layout: the room's own stop (the Design view's) stands on the open
  // floor between the tub and the shower on the west and the vanity on the east, clear of the toilet on the north
  // wall, and opens on the vanity wall, the east wall; the stop inside the door opens on the shower, in the
  // south-west corner
  const d08 = measurements.doors.find((d) => d.id === 'D08'), own = byId.get(v.node);
  assert.ok(own.p[0] - bath.bounds[0] >= 3 && bath.bounds[2] - own.p[0] >= 2.5 && own.p[2] - bath.bounds[1] >= 3, v.node + ' stands on the open floor: 3 ft or more from the west wall (the tub and the shower), 2 1/2 ft or more from the east wall (the vanity) and 3 ft or more from the north wall (the toilet) (' + own.p[0] + ', ' + own.p[2] + ')');
  const ahead = leaves(bath, own);
  assert.ok(ahead && ahead.side === 'east' && ahead.z > bath.bounds[1] + 2, v.node + ' opens on the vanity wall: its line of sight meets the east wall south of the linen cabinet (' + (ahead && ahead.side + ' at z ' + ahead.z.toFixed(2)) + ')');
  const inDoor = standing(bath).filter((s) => s.id !== v.node && Math.abs(s.p[2] - bath.bounds[1]) <= 3 && s.p[0] > d08.start && s.p[0] < d08.end);
  assert.equal(inDoor.length, 1, 'one other stop stands just inside the bathroom\'s door (' + inDoor.map((s) => s.id).join(', ') + ')');
  const far = leaves(bath, inDoor[0]);
  assert.ok(far && far.side === 'south' && far.x - bath.bounds[0] <= 3, inDoor[0].id + ' opens on the shower: its line of sight meets the south wall within 3 ft of the west wall, in the shower\'s corner (' + (far && far.side + ' at x ' + far.x.toFixed(2)) + ')');
  assert.ok(own.links.includes(inDoor[0].id) && inDoor[0].links.includes(own.id), 'and the two are linked (' + own.id + ': ' + own.links.join(', ') + ')');
});

// ---- the owner's seventh round (2026-11-21) -------------------------------------------------------------
// The refrigerator stands in view beside the microwave, every window is white with grid bars, the primary
// bathroom's walls are white, the living room's fireplace is sealed with the sofa on that wall and the
// television opposite, and the sky is turned so that the yard faces north. No wall and no opening moved in
// that round: it was texts, and in the living room new sweeps around the new furniture for one that went (L5
// stood where the sofa is now). The only id written here is L5; rooms, cards, windows and views are found
// by their names, and places are held to the rule (which room, which side), not to coordinates.
// What the nineteenth round (2026-12-10) changed of it, as the architect's set draws the house: grid bars
// remain only in the kitchen window's two sashes and in the bay's centre unit; the living room's rear wall has
// two fixed lites over slatted panels and a blank door; the dining table stands between the living room and
// the island, where the reel's "Living room" card stood, and that card is the stop between the television
// and the sofa; an armchair and its side table fill the corner in front of the eastern rear lite.
const cardNamed = (re) => tour.highlights.map((id) => byId.get(id)).filter((s) => s && re.test(s.label));
// Where the line of sight of a sweep (its opening yaw) leaves a room's rectangle: {x, z, side} or null
// when it never enters the room.
function leaves(room, s) {
  const a = s.yaw * Math.PI / 180, d = [Math.sin(a), -Math.cos(a)], o = [s.p[0], s.p[2]], [x0, z0, x1, z1] = room.bounds;
  let t0 = 0, t1 = Infinity, side = null;
  for (const [k, lo, hi, low, high] of [[0, x0, x1, 'west', 'east'], [1, z0, z1, 'north', 'south']]) {
    if (Math.abs(d[k]) < 1e-9) { if (o[k] < lo || o[k] > hi) return null; continue; }
    const ta = (lo - o[k]) / d[k], tb = (hi - o[k]) / d[k], out = Math.max(ta, tb);
    t0 = Math.max(t0, Math.min(ta, tb));
    if (out < t1) { t1 = out; side = d[k] > 0 ? high : low; }
  }
  return t0 <= t1 ? { x: o[0] + d[0] * t1, z: o[1] + d[1] * t1, side } : null;
}

test('seventh round: sweep L5 is gone; the reel\'s "Living room" card stands in the living room and looks at the rear glass', (t) => {
  // the sweep that stood where the sofa is now: no sweep, and nothing still names it
  assert.ok(!byId.has('L5'), 'tour.json has no sweep L5');
  const naming = [...tour.sweeps.flatMap((s) => [...s.links, ...s.visible].map((id) => [s.id, id])), ...tour.highlights.map((id) => ['highlights', id]), ...tour.rooms.map((r) => [r.id, r.sweep]),
    ...[...measurements.rooms, ...measurements.windows, ...measurements.doors].map((x) => [x.id, x.node]), ...Object.entries(design.views).map(([k, v]) => ['view ' + k, v.node]), ...Object.keys(manifest.nodes).map((id) => ['panorama manifest', id])];
  assert.deepEqual([...new Set(naming.filter(([, id]) => id === 'L5').map(([who]) => who))], [], 'still naming L5');
  // one card "Living room", on a sweep that exists and stands in the living room
  const room = named(LIVING);
  assert.ok(room, 'tour.json has the room "Living + dining"');
  const cards = cardNamed(/^living room$/i);
  assert.equal(cards.length, 1, 'one card "Living room" in the reel (' + tour.highlights.filter((id) => !byId.has(id) || /^living room$/i.test(byId.get(id).label)).join(', ') + ')');
  const card = cards[0];
  assert.ok(!card.outdoor && holds(room, card.p[0], card.p[2]) && card.room === room.id, 'its sweep ' + card.id + ' stands in the living room');
  assert.equal(room.sweep, card.id, 'a click on the room\'s name on the floor plan enters where the card does');
  // it shows the room at a glance: the rear glass ahead, so the television wall and the sofa wall are left and right of it
  const rear = [...measurements.windows, ...measurements.doors].filter((o) => /^living\b/i.test(o.name) && o.axis === 'x' && Math.abs(o.c - room.bounds[1]) < 1);
  assert.ok(rear.filter((o) => o.kind === 'window').length >= 2 && rear.some((o) => o.kind === 'door'), 'the schedule has the living room\'s rear glazing and its garden door (' + rear.map((o) => o.id).join(', ') + ')');
  const glass = rear.filter((o) => o.kind === 'window'), mid = (Math.min(...glass.map((o) => o.start)) + Math.max(...glass.map((o) => o.end))) / 2, wall = glass[0].c;
  const off = turn(card.yaw, bearing(card, mid, wall)), back = card.p[2] - wall, across = (card.p[0] - room.bounds[0]) / (room.bounds[2] - room.bounds[0]);
  assert.ok(off <= 30, 'the card opens looking at the rear glass (' + off.toFixed(1) + ' degrees off its middle)');
  // (until the nineteenth round the card stood 14.75 ft back; the dining table stands there now, 12 ft and more
  // from the rear wall, and the card's stop is in the living room's own floor north of it)
  assert.ok(back >= 7, 'from far enough back to have the room in the picture: 7 ft or more (' + back.toFixed(1) + ' ft from the rear wall)');
  assert.ok(across > 0.3 && across < 0.7, 'from the middle of the room\'s width, a side wall to its left and to its right (at ' + (across * 100).toFixed(0) + ' % of the width)');
  assert.ok(card.pitch <= 0 && card.pitch >= -10, 'level or a little down (pitch ' + card.pitch + ')');
  t.diagnostic('Living room card ' + card.id + ' at (' + card.p[0] + ', ' + card.p[2] + '), yaw ' + card.yaw + ', ' + back.toFixed(1) + ' ft from the rear glass');
});

test('seventh round: the living room\'s sweeps are one piece, with a stop in front of each opening of the rear wall where the plan leaves floor', (t) => {
  const room = named(LIVING), here = standing(room).filter((s) => s.room === room.id);
  assert.ok(here.length >= 6, 'sweeps stand in the living room (' + here.map((s) => s.id).join(', ') + ')');
  // from the dining end to the rear glass and to every other stop without leaving the room
  const mine = new Set(here.map((s) => s.id)), start = cardNamed(/^open living area$/i)[0] || here[0];
  assert.ok(mine.has(start.id), 'the card "Open living area" stands in the room (' + start.id + ')');
  const seen = new Set([start.id]), queue = [start.id];
  while (queue.length) for (const id of byId.get(queue.shift()).links) if (mine.has(id) && !seen.has(id)) { seen.add(id); queue.push(id); }
  assert.deepEqual([...mine].filter((id) => !seen.has(id)), [], 'sweeps of the living room that cannot be reached from ' + start.id + ' over links inside the room');
  // the rear wall: a stop in front of each of its openings, within 3 1/2 ft of the wall (the rear door's leaf
  // stands open 2'-8" into the room since the nineteenth round, and the stop on the door's axis stands clear of
  // it). One opening has none since that round: the lite in the room's north-east corner, where the plan draws the
  // armchair and its side table (the stop that stood there is gone). It is seen from the stop in front of the
  // lite beside it, which stands within 3 ft of the corner lite's near edge.
  const rear = [...measurements.windows, ...measurements.doors].filter((o) => /^living\b/i.test(o.name) && o.axis === 'x' && Math.abs(o.c - room.bounds[1]) < 1);
  const at = rear.map((o) => [o, here.filter((s) => s.p[0] >= o.start && s.p[0] <= o.end && s.p[2] - o.c <= 3.5)]);
  const bare = at.filter(([, list]) => !list.length).map(([o]) => o);
  assert.ok(bare.length <= 1, 'openings of the rear wall without a stop in front of them: ' + bare.map((o) => o.id + ' ' + o.name).join(', '));
  for (const o of bare) {
    assert.ok(o.kind === 'window' && o.end === Math.max(...rear.map((x) => x.end)) && room.bounds[2] - o.end <= 2, o.id + ' is the lite in the room\'s north-east corner, where the armchair stands (' + o.start + ' .. ' + o.end + ', the room ends at ' + room.bounds[2] + ')');
    const near = here.filter((s) => s.p[2] - o.c <= 3.5 && s.p[0] < o.start && o.start - s.p[0] <= 3);
    assert.ok(near.length >= 1, 'a stop at the rear wall stands within 3 ft of ' + o.id + '\'s near edge, in front of the lite beside it');
    assert.deepEqual(here.filter((s) => s.p[0] > o.start && s.p[2] - o.c <= 3.5).map((s) => s.id), [], 'stops standing in that corner, where the plan draws the armchair and its side table');
  }
  // and the stop the schedule names for them is still one of the room's
  for (const o of rear) assert.ok(mine.has(o.node), '"Visit in 3D" of ' + o.id + ' stands in the living room (' + o.node + ')');
  t.diagnostic(here.length + ' sweeps: ' + here.map((s) => s.id).join(' ') + '; at the rear wall: ' + at.map(([o, list]) => o.id + ' ' + list.map((s) => s.id).join('+')).join(', '));
});

test('seventh round: the Design sheet\'s kitchen puts the refrigerator beside the microwave', () => {
  const key = design.order.find((k) => /^kitchen$/i.test(design.views[k].label));
  assert.ok(key, 'the Design sheet has a tab "Kitchen"');
  const text = design.views[key].title + ' ' + design.views[key].text;
  assert.ok(text.split(/\.\s/).some((c) => /refrigerator/i.test(c) && /microwave/i.test(c) && /beside|next to/i.test(c)), 'the kitchen\'s view puts the refrigerator beside the microwave');
  assert.doesNotMatch(text, /pantry|behind (cabinet )?panels|panel-ready|integrated refrigerator|double (wall )?ovens?/i, 'no word of the refrigerator behind panels or of the second oven');
  // the seventh round's entry keeps its words and says what the nineteenth round made of that wall
  const seventh = (design.owner_changes || []).find((r) => r.round === 7);
  assert.ok(seventh && /^refrigerator next to the microwave/i.test(seventh.changes[0]) && /Superseded in part by the nineteenth round: the refrigerator stays; the tall unit beside it keeps its microwave, the wall oven is gone and a 36 in range has the oven/.test(seventh.changes[0]), 'the seventh round\'s first entry tells of the refrigerator next to the microwave and of what the nineteenth round changed beside it');
});

test('seventh round: the card of the open living area looks at the kitchen\'s tall wall at its hall end, where the refrigerator stands beside the microwave', (t) => {
  const cards = cardNamed(/^open living area$/i);
  assert.equal(cards.length, 1, 'one card "Open living area" in the reel');
  const card = cards[0], kitchen = named(/^kitchen/i), hall = named(/^hall$/i), garage = named(/^garage$/i);
  assert.ok(kitchen && hall && garage, 'tour.json has the kitchen, the hall and the garage');
  // the tall cabinet wall is the wall the kitchen shares with the garage; its hall end is the end nearest the hall
  const out = leaves(kitchen, card);
  assert.ok(out, 'the card\'s line of sight (yaw ' + card.yaw + ') crosses the kitchen');
  const beyond = { north: [out.x, out.z - 1.5], south: [out.x, out.z + 1.5], west: [out.x - 1.5, out.z], east: [out.x + 1.5, out.z] }[out.side], behind = roomAt(beyond[0], beyond[1]);
  assert.ok(behind && behind.id === garage.id, 'it ends on the wall between the kitchen and the garage (the ' + out.side + ' side; beyond it: ' + (behind && behind.label) + ')');
  const along = out.side === 'north' || out.side === 'south' ? [out.x, kitchen.bounds[0], kitchen.bounds[2], hall.at[0]] : [out.z, kitchen.bounds[1], kitchen.bounds[3], hall.at[1]];
  const share = (along[0] - along[1]) / (along[2] - along[1]), fromHall = Math.abs(along[3] - along[1]) < Math.abs(along[3] - along[2]) ? share : 1 - share;
  assert.ok(fromHall <= 1 / 3, 'in the third of that wall nearest the hall (' + (fromHall * 100).toFixed(0) + ' % along it from the hall end)');
  assert.ok(card.pitch <= 0 && card.pitch >= -15, 'level or a little down (pitch ' + card.pitch + ')');
  t.diagnostic('card ' + card.id + ' yaw ' + card.yaw + ': its view meets the ' + out.side + ' wall at (' + out.x.toFixed(1) + ', ' + out.z.toFixed(1) + '), ' + (fromHall * 100).toFixed(0) + ' % from the hall end');
});

// The seventh round gave every window and glazed door a white frame and white grid bars. The nineteenth round
// keeps the white frames and draws grid bars only where the architect's elevations (sheet A3.0) do: in the two
// sashes of the kitchen window, 2 lites wide x 3 high each, and in the bay's centre unit, 3 x 3. Every other
// window is plain glass, and no door of the schedule is glazed any more: the living room's rear door is a blank
// white leaf. A window's row says which bars it has (`bars`: lites wide x high per sash; empty for none).
test('windows: every window has a white frame; grid bars only in the kitchen window\'s two sashes and in the bay\'s centre unit (nineteenth round; the seventh gave every window grid bars); the skylights have none', (t) => {
  const windows = measurements.windows.filter((w) => w.kind !== 'skylight');
  assert.equal(windows.length, 15, 'the schedule lists fifteen windows (' + windows.map((w) => w.id).join(' ') + ')');
  assert.deepEqual(measurements.doors.filter((d) => /glazed|\bglass\b/i.test(d.type) && !/without glass/i.test(d.type)).map((d) => d.id + ': ' + d.type), [], 'doors of the schedule that are glazed');
  const rear = measurements.doors.find((d) => /^living room rear door$/i.test(d.name));
  assert.ok(rear && /blank white door/i.test(rear.type), 'the living room\'s rear door, a glazed door until the nineteenth round, is a blank white door ("' + (rear && rear.type) + '")');
  // white frames: every window says so; the sidelite stands inside the front door's frame, which is white
  const unframed = windows.filter((w) => !/white frame/i.test(w.type));
  assert.deepEqual(unframed.map((w) => w.id + ' ' + w.name), ['W24 Front door sidelite'], 'type texts that do not say "white frame": the sidelite alone');
  const front = measurements.doors.find((d) => /^front entrance$/i.test(d.name));
  assert.ok(/inside the door's frame/i.test(unframed[0].type) && front && /white frame/i.test(front.type) && front.type.includes(unframed[0].id), 'the sidelite stands inside the front door\'s frame, and the door\'s entry names it and says that the frame is white');
  // grid bars: only the kitchen window and the bay have any
  assert.deepEqual(windows.filter((w) => !Array.isArray(w.bars)).map((w) => w.id), [], 'window rows that do not say which bars they have');
  const barred = windows.filter((w) => w.bars.length);
  assert.deepEqual(barred.map((w) => w.id).sort(), ['W08', 'W09'], 'the windows with grid bars');
  const kitchen = barred.find((w) => /^kitchen/i.test(w.name)), bay = barred.find((w) => /bay/i.test(w.name));
  assert.ok(kitchen && bay, 'they are the kitchen window and the bay (' + barred.map((w) => w.name).join(', ') + ')');
  assert.deepEqual(kitchen.bars, [[2, 3], [2, 3]], 'the kitchen window: 2 lites wide x 3 high in each of its two sashes');
  assert.match(kitchen.type, /white frame, white grid bars, 2 lites wide × 3 high in each sash, none in the arched lite/, 'and its entry says so, with none in the arched lite');
  assert.deepEqual(bay.bars, [[3, 3]], 'the bay: 3 lites wide x 3 high in the centre unit');
  assert.match(bay.type, /white frame, white grid bars, 3 lites wide × 3 high in the centre unit, plain glass in the casements/, 'and its entry says so, with plain glass in the two casements');
  const plain = windows.filter((w) => !barred.includes(w));
  assert.deepEqual(plain.filter((w) => !/plain glass|no grid bars/i.test(w.type)).map((w) => w.id + ': ' + w.type), [], 'type texts of the other windows that do not say plain glass or no grid bars');
  assert.deepEqual(plain.filter((w) => /white grid bars|lites? wide/i.test(w.type)).map((w) => w.id + ': ' + w.type), [], 'type texts of the other windows that still tell of grid bars');
  const sky = measurements.windows.filter((w) => w.kind === 'skylight');
  assert.deepEqual(sky.filter((w) => /grid|white frame/i.test(w.type)).map((w) => w.id), [], 'skylights have no grid');
  // nothing in the schedule or on the Design sheet still tells of black or steel frames, or of a picture window
  const all = [...measurements.windows, ...measurements.doors, ...measurements.rooms];
  assert.deepEqual(all.filter((o) => /black|steel|picture (window|glazing)/i.test((o.type || '') + ' ' + (o.note || '') + ' ' + o.name)).map((o) => o.id), [], 'schedule entries that mention black or steel frames');
  const dark = Object.entries(design.views).filter(([, v]) => (v.title + '. ' + v.text).split(/\.\s/).some((c) => /black|steel/i.test(c) && /window|frame|sash|mullion|grid|glazing/i.test(c))).map(([k]) => k);
  assert.deepEqual(dark, [], 'Design views with a sentence about black or steel windows');
  // the Design views: white frames, and grid bars told where they are (the bay's centre window on the front and in
  // Bedroom 3, the kitchen window's two sashes) and where a view's window has none
  const view = (re) => { const k = design.order.find((x) => re.test(design.views[x].label)); return k ? design.views[k].title + ' ' + design.views[k].text : ''; };
  assert.match(view(/^front/i), /window frames are white, and white grid bars divide only the bay's centre window, three lites by three/i, 'the front: the window frames are white, and white grid bars divide only the bay\'s centre window, three lites by three');
  assert.match(view(/^bedroom 3$/i), /fixed centre window, 6′0″ × 5′0″, in a white frame with white grid bars, three lites by three, and a plain casement, 2′6″ × 5′0″, on each cant/i, 'Bedroom 3: the bay\'s fixed centre window has white grid bars, three lites by three, and a plain casement stands on each cant');
  assert.match(view(/^kitchen$/i), /arched window, whose two sliding sashes have white grid bars, two lites wide and three high, in a white casing/i, 'the kitchen: the arched window\'s two sliding sashes have white grid bars, two lites wide and three high');
  assert.match(view(/^bedroom 4$/i), /in a white frame, without grid bars/i, 'Bedroom 4: its window has a white frame, without grid bars');
  assert.match(view(/^primary bathroom$/i), /in a white frame, without grid bars/i, 'the primary bathroom: its window has a white frame, without grid bars');
  assert.deepEqual(design.order.filter((k) => /grid bars (throughout|on every|in every)|every window[^.]*grid bars|all windows[^.]*grid/i.test(design.views[k].title + ' ' + design.views[k].text)), [], 'Design views that still give every window grid bars');
  // the change lists: the seventh round's entry keeps its words and says what the nineteenth round made of the grids
  const rounds = design.owner_changes || [], seventh = rounds.find((r) => r.round === 7), latest = rounds.find((r) => r.round === 19);
  assert.ok(seventh && seventh.changes.some((c) => /^all windows white, with grid lines/i.test(c) && /Superseded by the nineteenth round: the frames stay white, and grid bars remain only where the elevations draw them, in the kitchen window's two sashes and in the bay's centre unit/.test(c)), 'the seventh round\'s entry about the white windows with grid lines says that grid bars remain only where the elevations draw them');
  assert.ok(latest && latest.changes.some((c) => /^windows: grid bars only where the elevations draw them, in the kitchen window's two sashes \(2 lites wide x 3 high each\) and in the bay's centre unit \(3 x 3\); every other window is plain glass in a white frame/i.test(c) && /This undoes the grid bars of the seventh round/.test(c)), 'and the nineteenth round has an entry about the windows, which says that it undoes the grid bars of the seventh round');
  t.diagnostic(windows.length + ' windows, ' + barred.length + ' with grid bars (' + barred.map((w) => w.id + ' ' + JSON.stringify(w.bars)).join(', ') + '), ' + sky.length + ' skylights');
});

test('seventh round: the primary bathroom is white, no text tells of a fireplace, and the change list has the owner\'s five items', (t) => {
  // the bath: white walls and one stone wall, in the view and in the schedule's note
  const key = design.order.find((k) => /^primary bathroom$/i.test(design.views[k].label)), bath = design.views[key].title + ' ' + design.views[key].text;
  assert.match(bath, /wall[^.]*\bwhite\b|\bwhite\b[^.]*wall/i, 'the primary bathroom\'s view says its walls are white');
  assert.match(bath, /stone[^.]*(vanity|south) wall|(vanity|south) wall[^.]*stone/i, 'and keeps the stone on the vanity wall');
  assert.doesNotMatch(bath, /wainscot|grey-green|gray-green|green|cap rail|cream/i, 'no word of the green board wainscot, its cap rail or the cream plaster and tile');
  for (const [where, rows] of [['schedule', measurements.rooms], ['room table', measurements.audit || []]]) {
    const row = rows.find((r) => /^primary bathroom$/i.test(r.name));
    assert.ok(row && /\bwhite\b/i.test(row.note || '') && !/wainscot|green|cream/i.test(row.note || ''), 'the ' + where + '\'s note of the primary bathroom tells of white walls');
  }
  // the fireplace: sealed without a trace, so only the change list speaks of it
  const texts = [...Object.entries(design.views).map(([k, v]) => ['view ' + k, v.label + ' ' + v.title + ' ' + v.text]), ...tour.sweeps.map((s) => ['sweep ' + s.id, s.label]), ...tour.rooms.map((r) => ['room ' + r.id, r.label]),
    ...[...measurements.rooms, ...measurements.windows, ...measurements.doors, ...(measurements.audit || [])].map((o) => [o.id, o.name + ' ' + (o.type || '') + ' ' + (o.note || '')])];
  assert.deepEqual(texts.filter(([, text]) => /fire ?place|hearth|firebox|mantel/i.test(text)).map(([who]) => who), [], 'texts that still tell of a fireplace');
  // a view of the living room, when the sheet has one, shows the new arrangement from inside the room
  const living = design.order.filter((k) => /living/i.test(design.views[k].label));
  for (const k of living) {
    const v = design.views[k], room = named(LIVING);
    assert.match(v.title + ' ' + v.text, /sofa/i, 'view ' + k + ' tells of the sofa');
    assert.match(v.title + ' ' + v.text, /television|\bTV\b/, 'view ' + k + ' tells of the television');
    assert.ok(byId.has(v.node) && holds(room, byId.get(v.node).p[0], byId.get(v.node).p[2]), '"Walk into this room" of view ' + k + ' stands in the living room (' + v.node + ')');
  }
  // the owner's seventh round: the five items, in the owner's order, one entry each
  const rounds = design.owner_changes || [], round = rounds.find((r) => r.round === 7);
  assert.ok(round, 'design.json has the seventh round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.match(String(round.date), /^\d{4}-\d{2}-\d{2}$/, 'with its date');
  const items = [
    ['the refrigerator beside the microwave', [/refrigerator/i, /microwave/i]],
    ['white windows with grid lines', [/window/i, /\bwhite\b/i, /\bgrid\b/i]],
    ['the primary bathroom\'s white walls', [/primary bath/i, /\bwhite\b/i, /wall/i]],
    ['the fireplace sealed, the sofa on that side, the television opposite', [/fireplace/i, /sofa/i, /television|\bTV\b/]],
    ['daylight for a yard that faces north', [/north/i, /yard|garden/i, /sun|sky|daylight/i]],
  ];
  assert.ok(round.changes.length >= items.length, 'it lists the owner\'s five items (' + round.changes.length + ' entries)');
  items.forEach(([what, res], i) => assert.ok(res.every((re) => re.test(round.changes[i])), 'entry ' + (i + 1) + ' is about ' + what + ': "' + String(round.changes[i]).slice(0, 80) + '…"'));
  // an entry beyond the five is not a sixth change: it says what was set aside or stays as it was
  const more = round.changes.slice(items.length);
  assert.deepEqual(more.filter((c) => !/set aside|as (they|it) (were|was)|not part of this round|unchanged/i.test(c)).map((c) => c.slice(0, 80)), [], 'entries beyond the five that read as further changes');
  if (more.length) t.diagnostic('beyond the five items: ' + more.map((c) => '"' + c.slice(0, 70) + '…"').join(', '));
  if (!living.length) t.diagnostic('the Design sheet has no tab for the living room: the sealed fireplace, the sofa and the television are told in the change list only');
});

// ---- the owner's nineteenth round (2026-12-10) -----------------------------------------------------------
// The owner gave the architect's new set, sizes/latestDesign.pdf (HW Architecture, 8 December 2026: site and
// roof plan A2.0, floor plan A2.1, elevations A3.0), and asked for the model and the design to match it
// exactly; asked which wins over earlier requests, the owner chose "The PDF everywhere". The tables below are
// the set's own figures as the build's specification reads them from the sheets (the room table, the schedules
// of doors, windows and skylights), written out here so that the schedule is held to the drawing and not to
// itself. Plan feet: x west to east, z from the rear to the street, heights above the house floor. A size is
// held to a quarter of an inch (0.02 ft). Where the model misses a dimension string of the sheet on purpose
// (five strings, the lead's ruling: the foyer's width among them), the table has the size as built.
const R19 = {
  // id: [name, the sheet's label, x0, x1, z0, z1, ceiling, the size in words]
  rooms: {
    M01: ['Primary bedroom', '(N) PRI. BEDROOM', 0.225, 11.308, 0.225, 13.225, 8, '11\'-1" x 13\'-0"'],
    M02: ['Bedroom 2', '(E) BEDROOM #1', 11.668, 22.168, 0.225, 12.475, 8, '10\'-6" x 12\'-3"'],
    M03: ['Primary bathroom', '(N) PRI. BATH', 0.225, 9.725, 18.945, 28.362, 8, '9\'-6" x 9\'-5"'],
    M04: ['Shared bathroom', '(E) BATH #1', 10.085, 15.085, 21.195, 28.362, 8, '5\'-0" x 7\'-2"'],
    M05: ['Walk-in closet', '(N) W.I.C', 0.225, 6.225, 13.585, 18.585, 8, '6\'-0" x 5\'-0"'],
    M07: ['Bedroom 4', '(N) BEDROOM #2 / OFFICE', 0.225, 15.085, 28.722, 36.222, 8, '14\'-10 3/8" x 7\'-6"'],
    M08: ['Bedroom 3', '(N) BEDROOM #3', 0.225, 15.085, 42.055, 52.055, 8, '14\'-10 3/8" x 10\'-0"'],
    M09: ['Bedroom 3 bathroom', '(N) BATH #2', 0.225, 8.475, 36.639, 41.639, 8, '8\'-3" x 5\'-0"'],
    M10: ['Bedroom 3 closet', '(N) CLO. #3', 8.835, 15.085, 39.347, 41.639, 8, '6\'-3" x 2\'-3 1/2"'],
    M11: ['Foyer', '(N) FOYER', 15.445, 21.218, 28.722, 46.222, 10, '5\'-9 1/4" x 17\'-6"'],
    M12: ['Bedroom 4 reach-in closet', '(N) CLO. #2', 8.835, 15.085, 36.639, 38.930, 8, '6\'-3" x 2\'-3 1/2"'],
    M13: ['Laundry closet', 'W / D', 12.085, 15.085, 28.722, 31.722, 8, '3\'-0" x 3\'-0"'],
    M14: ['Vestibule', null, 6.642, 11.308, 13.225, 18.585, 8, '4\'-8" x 5\'-4 5/16"'],
  },
  // id: [axis of the wall, its centre line, start, end (the cut; the leaf for a door in a frame; the opening for the
  //      vehicle door), kind of leaf, hinge jamb, the way it swings, degrees shown open, head, floor it stands on]
  doors: {
    D01: ['x', 46.447, 17.415, 20.415, 'unit', 'east', 'north', 90, 7.0],
    D02: ['z', 21.398, 31.718, 34.718, 'hinged', 'north', 'west', 170, 6.667],
    D03: ['z', 15.265, 42.389, 45.055, 'hinged', 'north', 'west', 90, 6.667],
    D04: ['z', 15.265, 33.264, 35.930, 'hinged', 'south', 'west', 90, 6.667],
    D05: ['x', 41.847, 5.808, 8.142, 'hinged', 'east', 'north', 90, 6.667],
    D06: ['x', 41.847, 9.627, 14.293, 'bypass', null, null, null, 6.667],
    D07: ['x', 20.987, 12.418, 14.752, 'hinged', 'east', 'south', 90, 6.667],
    D08: ['x', 18.765, 6.856, 9.356, 'hinged', 'east', 'south', 90, 6.667],
    D09: ['z', 11.488, 15.428, 18.095, 'hinged', 'south', 'west', 90, 6.667],
    D10: ['x', 13.225, 6.642, 11.308, 'open', null, null, null, 8.0],
    D12: ['x', 12.655, 12.001, 14.668, 'hinged', 'west', 'north', 90, 6.667],
    D13: ['x', 12.655, 15.751, 21.751, 'bypass', null, null, null, 6.667],
    D14: ['x', 0.0, 23.8615, 26.5285, 'unit', 'west', 'south', 90, 6.667],
    D15: ['x', 52.560, 22.828, 37.828, 'sectional', null, null, null, 6.083, -0.917],
    D16: ['x', 36.431, 9.627, 14.293, 'bypass', null, null, null, 6.667],
    D17: ['z', 15.265, 29.055, 31.389, 'hinged', 'south', 'east', 45, 6.667],
    D18: ['x', 13.405, 3.272, 5.772, 'hinged', 'east', 'south', 90, 6.667],
    D20: ['z', 39.420, 35.7515, 38.0845, 'unit', 'south', 'west', 90, 5.583, -0.917],
  },
  // the three doors that stand in a frame: the frame is the hole in the wall [start, end, head]
  frames: { D01: [16.186, 20.477, 7.0625], D14: [23.695, 26.695, 6.833], D20: [35.585, 38.251, 5.750] },
  // id: [the sheet's tag, axis, centre line, start, end, sill, head, glass, bars (lites wide x high per sash)]
  windows: {
    W01: ['6068 SLD DOOR', 'x', 0.0, 2.439, 8.772, 0, 6.833, 'clear', []],
    W02: ['6060 CASE', 'x', 0.0, 13.866, 19.866, 1, 7, 'clear', []],
    W03: ['5054 FIXED', 'x', 0.0, 26.945, 31.945, 0, 6.667, 'clear', []],
    W04: ['5054 FIXED', 'x', 0.0, 32.528, 37.528, 0, 6.667, 'clear', []],
    W05: ['6020 SLD', 'z', 39.420, 0.368, 6.368, 4.667, 6.667, 'clear', []],
    W07: ['3070 FULL HEIGHT FIXED', 'z', 39.420, 17.314, 20.314, 0, 7, 'clear', []],
    W08: ['5040 CASE (drawn arched)', 'z', 39.420, 23.725, 28.725, 3, 7, 'clear', [[2, 3], [2, 3]]],
    W09: ['2650 CASE, 6050 FIXED, 2650 CASE', 'x', 54.280, 4.655, 10.655, 2, 7, 'clear', [[3, 3]]],
    W11: ['3050 CASE', 'z', 0.0, 37.639, 40.639, 2, 7, 'obscure', []],
    W12: ['5060 CASE', 'z', 0.0, 30.222, 35.222, 1, 7, 'clear', []],
    W13: ['3050 CASE', 'z', 0.0, 20.157, 23.157, 2, 7, 'obscure', []],
    W14: ['2640 CASE', 'z', 0.0, 10.257, 12.757, 3, 7, 'clear', []],
    W15: ['2640 CASE', 'z', 0.0, 0.694, 3.194, 3, 7, 'clear', []],
    W17: ['transom over the front door', 'x', 46.447, 16.186, 20.477, 7.5, 9, 'clear', []],
    W24: ['+1070 SIDELITE', 'x', 46.447, 16.248, 17.248, 0, 7, 'clear', []],
  },
  // what Bedroom 4's area leaves out of its rectangle: the laundry closet with its west and south walls
  laundryCut: [11.725, 15.085, 28.722, 32.139],
  // the levels a visitor stands on, against the house floor (0)
  levels: { garage: -0.917, step: -0.458, porch: -0.417, landing: -0.583 },
};
const near = (a, b, tol = 0.02) => isNum(a) && isNum(b) && Math.abs(a - b) <= tol;
const round19 = () => (design.owner_changes || []).find((r) => r.round === 19);

test('nineteenth round: the schedule has the thirteen rooms of sheet A2.1 at the sheet\'s sizes, in the room table and in tour.json too', (t) => {
  const want = Object.keys(R19.rooms);
  assert.deepEqual(measurements.rooms.map((r) => r.id).sort(), want, 'the rooms of the schedule');
  assert.deepEqual((measurements.audit || []).map((r) => r.id).sort(), want, 'the rows of the room table (audit)');
  for (const id of want) {
    const [name, sheet, x0, x1, z0, z1, ceiling, words] = R19.rooms[id], r = measurements.rooms.find((x) => x.id === id), a = measurements.audit.find((x) => x.id === id);
    assert.equal(r.name, name, id + ' is named ' + name);
    assert.equal(r.sheet, sheet, id + ': the sheet labels it ' + sheet);
    assert.ok([x0, x1, z0, z1].every((v, i) => near(r.bounds_ft[i], v)), id + ' ' + name + ': clear faces x ' + x0 + ' .. ' + x1 + ', z ' + z0 + ' .. ' + z1 + ' (' + words + '), got ' + r.bounds_ft.join(', '));
    const sides = [x1 - x0, z1 - z0].sort((p, q) => p - q), given = [r.width_ft, r.depth_ft].sort((p, q) => p - q);
    assert.ok(near(given[0], sides[0]) && near(given[1], sides[1]), id + ': width and depth are ' + words + ' (' + r.width_ft + ' x ' + r.depth_ft + ')');
    // the area is width x depth; Bedroom 4 is L-shaped and leaves out the laundry closet with its two walls
    const cut = id === 'M07' ? (R19.laundryCut[1] - R19.laundryCut[0]) * (R19.laundryCut[3] - R19.laundryCut[2]) : 0;
    assert.ok(Math.abs(r.area_sqft - (sides[0] * sides[1] - cut)) < 0.1, id + ': area ' + r.area_sqft + ' sq ft' + (cut ? ', less ' + cut.toFixed(2) + ' sq ft for the laundry closet and its two walls' : ''));
    assert.ok(near(r.ceiling_ft, ceiling, 0.01), id + ': ceiling at ' + ceiling + ' ft (' + r.ceiling_ft + ')');
    assert.ok(a.name === r.name && near(a.width_ft, r.width_ft, 0.001) && near(a.depth_ft, r.depth_ft, 0.001) && near(a.area_sqft, r.area_sqft, 0.001), id + ': the room table gives the same name and size');
    const tr = tour.rooms.find((x) => x.tag === id);
    assert.ok(tr && [x0, z0, x1, z1].every((v, i) => near(tr.bounds[i], v)) && tr.label === name, id + ': tour.json has the room under the same name with the same bounds (' + (tr && tr.label + ' ' + tr.bounds) + ')');
  }
  // the foyer's ceiling is the one that is not 8 ft; Bedroom 3 is vaulted, 8 ft at the walls and 11'-1 1/8" at the ridge
  const bed3 = measurements.rooms.find((r) => r.id === 'M08');
  assert.ok(near(bed3.ridge_ft, 11.096, 0.01) && /vaulted ceiling: 8′0″ at the west and east walls, 11′1⅛″ at the ridge/i.test(bed3.note), 'Bedroom 3: vaulted, 8′0″ at the walls and 11′1⅛″ at the ridge (' + bed3.ridge_ft + ')');
  // tour.json: the thirteen measured rooms, then the four open spaces
  // (the dining table stands north of the kitchen's rectangle, in the space that holds the living room: the two
  // are named for what they hold)
  assert.deepEqual(tour.rooms.filter((r) => !r.tag).map((r) => r.label), ['Living + dining', 'Kitchen', 'Hall', 'Garage'], 'the open spaces of tour.json');
  const dining = byId.get('D0'), kitchenRoom = named(/^kitchen$/i), livingRoom = named(LIVING);
  assert.ok(dining && /^open living area$/i.test(dining.label) && dining.room === livingRoom.id && dining.p[2] < kitchenRoom.bounds[1], 'the stop beside the dining table, ' + (dining && dining.id) + ', stands in "' + livingRoom.label + '", north of the kitchen\'s rectangle (z ' + (dining && dining.p[2]) + ' < ' + kitchenRoom.bounds[1] + ')');
  assert.ok(tour.sweeps.filter((s) => s.room === kitchenRoom.id).every((s) => /^kitchen$/i.test(s.label)), 'every stop of "Kitchen" is a kitchen stop (' + tour.sweeps.filter((s) => s.room === kitchenRoom.id).map((s) => s.id + ' ' + s.label).join(', ') + ')');
  assert.equal(tour.rooms.length, 17, 'tour.json has 17 rooms');
  // ids that left stay retired
  assert.deepEqual(Object.keys((measurements.retired || {}).rooms || {}), ['M15'], 'the schedule keeps the id of the hall closet retired');
  t.diagnostic(want.length + ' rooms: ' + want.map((id) => id + ' ' + R19.rooms[id][7]).join('; '));
});

test('nineteenth round: the schedule has the eighteen doors of sheet A2.1, each in its wall, with the hinge and the swing the sheet draws', (t) => {
  const want = Object.keys(R19.doors);
  assert.deepEqual(measurements.doors.map((d) => d.id).sort(), want, 'the doors of the schedule');
  assert.deepEqual(Object.keys((measurements.retired || {}).doors || {}).sort(), ['D11', 'D19'], 'the ids D11 (never used) and D19 (the hall closet\'s door) stay retired');
  for (const id of want) {
    const [axis, c, start, end, leaf, hinge, swing, deg, head, floor] = R19.doors[id], d = measurements.doors.find((x) => x.id === id);
    assert.ok(d.axis === axis && near(d.c, c, 0.01), id + ' ' + d.name + ': in the wall on ' + axis + ' ' + c + ' (' + d.axis + ' ' + d.c + ')');
    assert.ok(near(d.start, start, 0.01) && near(d.end, end, 0.01) && near(d.width, end - start), id + ': ' + start + ' .. ' + end + ', ' + (end - start).toFixed(3) + ' ft wide (' + d.start + ' .. ' + d.end + ', ' + d.width + ')');
    assert.ok(near(d.head, head, 0.01), id + ': head at ' + head + ' (' + d.head + ')');
    assert.equal(d.leaf, leaf, id + ': ' + leaf);
    assert.deepEqual([d.hinge || null, d.swing || null, d.deg || null], [hinge, swing, deg], id + ': hinge, swing and the angle it is shown open');
    if (hinge) {
      assert.ok(new RegExp('^Hinged on the ' + hinge + ' (jamb|side of its frame), opening ' + swing + ' into ').test(d.type) && d.type.includes('shown open ' + deg + ' degrees'), id + ': its entry says so in words ("' + d.type + '")');
      assert.ok(Array.isArray(d.staged) && d.staged.length === 4 && d.staged[0] < d.staged[1] && d.staged[2] < d.staged[3], id + ': and gives the open leaf\'s place in plan');
    } else assert.doesNotMatch(d.type, /hinged/i, id + ' has no hinged leaf ("' + d.type + '")');
    // a door of the garage stands on the garage floor: sill and head are above the house floor
    if (floor !== undefined) assert.ok(near(d.floor, floor, 0.001) && near(d.sill, floor, 0.001) && near(d.head - d.sill, d.height, 0.01), id + ' stands on the garage floor: floor and sill ' + floor + ', ' + d.height + ' ft high (' + d.floor + ', ' + d.sill + ' .. ' + d.head + ')');
    else assert.ok(!d.floor && d.sill === 0, id + ' stands on the house floor');
    if (R19.frames[id]) {
      const [f0, f1, fh] = R19.frames[id];
      assert.ok(near(d.wall_start, f0, 0.01) && near(d.wall_end, f1, 0.01) && near(d.wall_head, fh, 0.01), id + ': its frame is the hole in the wall, ' + f0 + ' .. ' + f1 + ' to ' + fh + ' (' + d.wall_start + ' .. ' + d.wall_end + ' to ' + d.wall_head + ')');
    }
  }
  // what the sheet changes of the doors' kinds
  const d = (id) => measurements.doors.find((x) => x.id === id);
  for (const id of ['D06', 'D13', 'D16']) assert.ok(/^Two bypass sliding panels of /.test(d(id).type) && Array.isArray(d(id).panels) && d(id).panels.length === 2, id + ': two bypass sliding panels');
  assert.match(d('D17').type, /one leaf/i, 'D17: one leaf, where the closet had a pair');
  assert.ok(/blank white door/i.test(d('D14').type) && /blank white door/i.test(d('D20').type), 'D14 and D20 are blank white doors');
  assert.ok(/sidelite \(W24\)/.test(d('D01').type) && /transom W17 above/.test(d('D01').type), 'D01 stands in a frame with the sidelite W24, under the transom W17');
  assert.match(d('D15').type, /3 x 4 flat cedar panels/, 'D15: a sectional door in 3 x 4 flat cedar panels');
  // the foyer's door to the garage is shown folded back along the wall, so that the foyer stays open (the lead's ruling)
  assert.ok([20.538, 21.158, 28.875, 31.770].every((v, i) => near(d('D02').staged[i], v, 0.01)) && /folded back along the wall north of it so that the foyer stays open/.test(d('D02').type), 'D02 is shown open 170 degrees, folded back along the wall north of it (' + d('D02').staged + ')');
  assert.deepEqual(planHas(...want), [], 'targets missing in dimension-plan.svg');
  t.diagnostic(want.length + ' doors; hinged: ' + want.filter((id) => R19.doors[id][5]).length + ', sliding panels: 3, open connection: D10, vehicle door: D15');
});

test('nineteenth round: the schedule has the fifteen windows of sheets A2.1 and A3.0 with their tags, sills and heads; W06 and W10 are retired', (t) => {
  const want = Object.keys(R19.windows), rows = measurements.windows.filter((w) => w.kind !== 'skylight');
  assert.deepEqual(rows.map((w) => w.id).sort(), want, 'the windows of the schedule');
  for (const id of want) {
    const [tag, axis, c, start, end, sill, head, glass, bars] = R19.windows[id], w = rows.find((x) => x.id === id);
    assert.equal(w.tag, tag, id + ' ' + w.name + ': the sheet\'s tag');
    assert.ok(w.axis === axis && near(w.c, c, 0.01), id + ': in the wall on ' + axis + ' ' + c + ' (' + w.axis + ' ' + w.c + ')');
    assert.ok(near(w.start, start, 0.01) && near(w.end, end, 0.01) && near(w.width, end - start), id + ': ' + start + ' .. ' + end + ' (' + w.start + ' .. ' + w.end + ', ' + w.width + ' wide)');
    assert.ok(near(w.sill, sill, 0.01) && near(w.head, head, 0.01) && near(w.height, head - sill), id + ': from ' + sill + ' to ' + head + ' (' + w.sill + ' .. ' + w.head + ', ' + w.height + ' high)');
    assert.equal(w.glass, glass, id + ': ' + glass + ' glass');
    assert.deepEqual(w.bars, bars, id + ': grid bars');
    assert.ok((w.panes || []).length >= 1 && w.panes.every((p) => p.width <= w.width + 0.01 && p.height <= w.height + 0.01), id + ': its panes fit the opening');
  }
  // the ids that left: the living room's second east window (W05 and W06 are one high slider now), Bedroom 3's
  // west window (the wall is solid), and the three skylights the tenth round removed
  const gone = ['W06', 'W10', 'W16', 'W18', 'W19'];
  assert.deepEqual(measurements.windows.filter((w) => gone.includes(w.id)).map((w) => w.id), [], 'windows of the schedule with a retired id');
  assert.deepEqual(planHas(...gone), gone, 'dimension-plan.svg has no target for them');
  assert.deepEqual(Object.keys((measurements.retired || {}).windows || {}).sort(), gone, 'and the schedule keeps their ids retired');
  // the kitchen window's arch, the bay's two canted casements, the sliding door's clear width
  const w = (id) => rows.find((x) => x.id === id);
  assert.ok(w('W08').arch && near(w('W08').arch.spring, 6, 0.01) && near(w('W08').arch.crown, 7, 0.01), 'W08: the jambs run to 6\'-0" and the arch\'s crown is at 7\'-0"');
  assert.ok(Array.isArray(w('W09').cants) && w('W09').cants.length === 2 && w('W09').panes.length === 3, 'W09: a centre unit and a casement on each cant');
  assert.ok(near(w('W01').clear_end - w('W01').clear_start, 6, 0.01) && /two-panel sliding glass door/i.test(w('W01').type), 'W01: a two-panel sliding glass door, 6\'-0" clear');
  assert.ok(/high sliding window/i.test(w('W05').type) && /^living/i.test(w('W05').name), 'W05: the living room\'s one high sliding window');
  assert.deepEqual(planHas(...want), [], 'targets missing in dimension-plan.svg');
  t.diagnostic(want.length + ' windows; obscure glass: ' + want.filter((id) => R19.windows[id][7] === 'obscure').join(', ') + '; grid bars: ' + want.filter((id) => R19.windows[id][8].length).join(', '));
});

// The garage floor lies 11 in below the house floor, with one step at the foyer's door; the slab of the entry
// recess lies 5 in below it and the two rear landings 7 in. A visitor's eye is tour.eye above the floor they
// stand on, so the stops of the garage, the porch stop and the stop on the rear landing are lower than the others.
test('nineteenth round: floor levels: the garage 11 in below the house floor with one step at the foyer\'s door, the entry recess 5 in, the rear landings 7 in; the stops there stand on those floors', (t) => {
  const space = (key) => (measurements.spaces || []).find((s) => s.key === key), o = measurements.overall || {};
  const g = space('garage'), step = space('garage_step'), porch = space('porch'), lands = (measurements.spaces || []).filter((s) => s.kind === 'landing');
  assert.ok(g && step && porch && lands.length === 2, 'the schedule\'s spaces list the garage, its step, the entry recess and the two rear landings');
  assert.ok(near(g.floor, R19.levels.garage, 0.001) && near(o.garage_floor_ft, g.floor, 0.001), 'the garage floor is 11 in below the house floor (' + g.floor + '), and `overall` gives the same level');
  assert.ok(near(step.floor, R19.levels.step, 0.001) && Math.abs(step.floor - g.floor / 2) < 0.01 && near(o.garage_step_ft, step.floor, 0.001), 'the step is half way down (' + step.floor + ')');
  assert.ok(near(porch.floor, R19.levels.porch, 0.001) && near(o.porch_floor_ft, porch.floor, 0.001), 'the slab of the entry recess is 5 in below the house floor (' + porch.floor + ')');
  for (const l of lands) assert.ok(near(l.floor, R19.levels.landing, 0.001) && near(o.landing_floor_ft, l.floor, 0.001), l.name + ' is 7 in below the house floor (' + l.floor + ')');
  // the sweeps of the garage: on its floor, the eye 11 in lower than in the house; nobody stands on the step
  const room = named(/^garage$/i), here = tour.sweeps.filter((s) => !s.outdoor && s.room === room.id);
  assert.equal(here.length, 4, 'four sweeps stand in the garage (' + here.map((s) => s.id).join(', ') + ')');
  for (const s of here) {
    assert.ok(Math.abs(s.floor - g.floor) < 0.05, s.id + ' stands on the garage floor (floor ' + s.floor + ')');
    assert.ok(Math.abs(s.p[1] - (tour.eye + g.floor)) < 0.02, s.id + ': the eye is 11 in lower than in the house (' + s.p[1] + ' against ' + tour.eye + ')');
    assert.ok(!(s.p[0] >= step.bounds_ft[0] && s.p[0] <= step.bounds_ft[1] && s.p[2] >= step.bounds_ft[2] && s.p[2] <= step.bounds_ft[3]), s.id + ' does not stand on the step');
  }
  const low = tour.sweeps.filter((s) => !s.outdoor && !here.includes(s) && s.floor < -0.2).map((s) => s.id);
  assert.deepEqual(low, [], 'indoor sweeps outside the garage that stand below the house floor');
  // the step: inside the garage against the wall of the foyer's door, as long as the door at least
  const door = measurements.doors.find((d) => /between foyer and garage/i.test(d.name));
  assert.ok(door && !door.floor, 'the door between the foyer and the garage stands on the house floor');
  assert.ok(near(step.bounds_ft[0], g.bounds_ft[0]) && step.bounds_ft[2] <= door.start && step.bounds_ft[3] >= door.end && step.bounds_ft[1] - step.bounds_ft[0] <= 1.5, 'the step lies in the garage against the wall of that door, over the door\'s whole width (' + step.bounds_ft.join(', ') + ' at ' + door.id + ' ' + door.start + ' .. ' + door.end + ')');
  assert.match(door.type, /garage floor is 11 in below the house floor, with one step at the door on the garage side/i, 'and the door\'s entry tells of the lower floor and the step');
  // down through that door: a link from the foyer to the garage passes through its opening, clear of the jambs
  const foyer = named(/^foyer$/i), down = [];
  for (const s of here) for (const id of s.links) {
    const b = byId.get(id);
    if (here.includes(b)) continue;
    assert.ok(holds(foyer, b.p[0], b.p[2]) && through(s, b, door).ok, 'the link ' + s.id + '-' + id + ' leads to the foyer through ' + door.id + ', clear of its jambs');
    down.push(id + '-' + s.id);
  }
  assert.ok(down.length >= 1, 'a link leads from the foyer down into the garage');
  // the porch stop on the slab of the entry recess, the stop of the rear landing on its boards
  const out = tour.sweeps.filter((s) => s.outdoor), on = (s, sp) => s.p[0] >= sp.bounds_ft[0] && s.p[0] <= sp.bounds_ft[1] && s.p[2] >= sp.bounds_ft[2] && s.p[2] <= sp.bounds_ft[3];
  assert.equal(out.length, 2, 'two outdoor sweeps (' + out.map((s) => s.id).join(', ') + ')');
  const onPorch = out.filter((s) => on(s, porch)), onLanding = out.filter((s) => lands.some((l) => on(s, l)));
  assert.ok(onPorch.length === 1 && onLanding.length === 1, 'one stands in the entry recess and one on a rear landing');
  for (const [s, level, what] of [[onPorch[0], porch.floor, 'the slab of the entry recess'], [onLanding[0], lands[0].floor, 'the rear landing']]) {
    assert.ok(Math.abs(s.floor - level) < 0.05 && Math.abs(s.p[1] - s.floor - tour.eye) < 0.02, s.id + ' stands on ' + what + ', the eye ' + tour.eye + ' ft above it (floor ' + s.floor + ', eye ' + s.p[1] + ')');
  }
  assert.match(onLanding[0].label, /^rear landing$/i, 'the stop on the landing is called "Rear landing" (it was "Rear deck")');
  const rearDoor = measurements.doors.find((d) => /^living room rear door$/i.test(d.name));
  assert.ok(onLanding[0].links.length >= 1 && onLanding[0].links.every((id) => through(onLanding[0], byId.get(id), rearDoor).ok), 'it is reached through the living room\'s rear door (' + onLanding[0].links.join(', ') + ')');
  // the nineteenth round says so
  const says = (...res) => round19().changes.some((c) => res.every((re) => re.test(c)));
  assert.ok(says(/^garage/i, /floor lies 11 in below the house floor, with a step of 1'-0" x 3'-8" at the foyer door/), 'the nineteenth round tells of the garage floor and its step');
  assert.ok(says(/^entry/i, /slab lies 5 in below the floor/), 'of the slab of the entry recess, 5 in below the floor');
  assert.ok(says(/^ground and landings/i, /two rear landings are 7'-0" x 3'-0" \(primary bedroom\) and 4'-6" x 3'-0" \(living room\), 7 in below the floor/), 'and of the two rear landings, 7 in below the floor');
  t.diagnostic('garage ' + g.floor + ' with ' + here.map((s) => s.id + ' (eye ' + s.p[1] + ')').join(', ') + '; step ' + step.floor + '; down: ' + down.join(', ') + '; porch ' + porch.floor + ' with ' + onPorch[0].id + '; landing ' + lands[0].floor + ' with ' + onLanding[0].id);
});

// The tour of the nineteenth round: 52 stops (50 indoors, the porch and the rear landing) and 66 links. Three
// stops left (C3, in Bedroom 3's closet, which is a reach-in closet now; L8, where the dining table stands; L9,
// in the corner where the armchair stands) and three are new (K5 in the kitchen, LA in the living room, X1 in
// Bedroom 2). The reel's "Living room" card is L7. Nothing of the tour names a stop that left; the panorama
// manifest is held by its own test above.
test('nineteenth round: the tour has 52 stops and 66 links; C3, L8 and L9 are gone and K5, LA and X1 are new; the walk from the porch reaches the hall without passing a bedroom\'s doorway', (t) => {
  assert.equal(tour.sweeps.length, 52, 'stops');
  assert.equal(tour.sweeps.filter((s) => s.outdoor).length, 2, 'two of them outdoors');
  assert.equal(tour.sweeps.reduce((n, s) => n + s.links.length, 0) / 2, 66, 'links');
  const gone = ['C3', 'L8', 'L9'];
  assert.deepEqual(gone.filter((id) => byId.has(id)), [], 'stops that left and are still in the tour');
  const naming = [...tour.sweeps.flatMap((s) => [...s.links, ...s.visible].map((id) => [s.id, id])), ...tour.highlights.map((id) => ['highlights', id]), ...tour.rooms.map((r) => [r.id, r.sweep]),
    ...[...measurements.rooms, ...measurements.windows, ...measurements.doors].map((x) => [x.id, x.node]), ...Object.entries(design.views).map(([k, v]) => ['view ' + k, v.node])];
  assert.deepEqual([...new Set(naming.filter(([, id]) => gone.includes(id)).map(([who, id]) => who + ' -> ' + id))], [], 'still naming a stop that left');
  for (const [id, label, re] of [['K5', 'Kitchen', /^kitchen$/i], ['LA', 'Living room', LIVING], ['X1', 'Bedroom 2', /^bedroom 2$/i]]) {
    const s = byId.get(id), room = named(re);
    assert.ok(s && s.label === label && s.room === room.id && holds(room, s.p[0], s.p[2]) && s.links.length >= 1, 'the new stop ' + id + ' "' + label + '" stands in ' + room.label + ' and is linked (' + (s && s.label + ', ' + s.room + ', ' + s.links.join(' ')) + ')');
  }
  // the reel: fifteen cards, the entrance first, the living room's on L7
  assert.deepEqual(tour.highlights, ['E0', 'L7', 'D0', 'K0', 'P0', 'B2', 'B3', 'B4', 'LC', 'A0', 'A1', 'A3', 'S0', 'C0', 'G0'], 'the reel');
  // Bedroom 3's closet is a reach-in closet behind two sliding panels: no stop of its own; it is seen from the
  // bedroom's stop, which stays the bedroom's
  const closet = tour.rooms.find((r) => r.tag === 'M10'), bed3 = named(/^bedroom 3$/i);
  assert.ok(closet && standing(closet).length === 0 && closet.sweep === bed3.sweep && byId.get(closet.sweep).room === bed3.id, 'Bedroom 3\'s closet has no stop inside and is seen from the bedroom\'s own stop ' + bed3.sweep);
  assert.deepEqual(tour.sweeps.filter((s) => /closet/i.test(s.label) && !/^(walk-in|laundry) closet$/i.test(s.label)).map((s) => s.id + ' ' + s.label), [], 'stops named after a reach-in closet');
  // the walk from the porch into the house: porch, foyer, laundry closet's stop, hall; no stop in a bedroom's doorway on it
  const from = new Map([[tour.start, null]]), queue = [tour.start];
  while (queue.length) { const a = queue.shift(); for (const b of byId.get(a).links) if (!from.has(b)) { from.set(b, a); queue.push(b); } }
  const hall = named(/^hall$/i), walk = [];
  for (let id = hall.sweep; id; id = from.get(id)) walk.unshift(id);
  const foyer = named(/^foyer$/i), laundry = tour.rooms.find((r) => r.tag === 'M13');
  assert.deepEqual(walk.filter((id) => ![foyer.id, laundry.id, hall.id].includes(byId.get(id).room)), [], 'stops on the shortest walk from the entrance to the hall that belong to another room than the foyer, the laundry closet or the hall (' + walk.join(' - ') + ')');
  assert.ok(byId.get(tour.start).links.some((id) => byId.get(id).outdoor), 'and the porch stop is linked to the entrance');
  // the release that carries the round is labelled with the round's date or a later one
  const r = round19();
  assert.ok(r && /^\d{4}-\d{2}-\d{2}[a-z]$/.test(tour.version) && tour.version.slice(0, 10) >= r.date, 'the release label ' + tour.version + ' is not older than the round (' + (r && r.date) + ')');
  assert.ok(design.version === tour.version && measurements.version === tour.version, 'and the three data files carry the same label');
  t.diagnostic('walk ' + walk.join(' - ') + '; release ' + tour.version);
});

// The Design sheet: the round is the latest of the owner's rounds, with one entry per part of the house, and the
// eight views tell of the house as the set draws it. Earlier rounds keep their words; an entry this round
// overtook ends with a sentence that names it.
test('nineteenth round: the Design sheet lists it as the latest round, in the owner\'s words, with one entry per part of the house; 76 entries of earlier rounds say what it made of them; the eight views tell of the house as the set draws it', (t) => {
  const rounds = design.owner_changes || [], r = round19();
  assert.ok(r, 'design.json has the nineteenth round of the owner\'s changes (rounds: ' + rounds.map((x) => x.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 1], r, 'and it is the latest');
  assert.equal(r.date, '2026-12-10', 'with its date');
  assert.deepEqual(rounds.map((x) => x.round), Array.from({ length: 19 }, (_, i) => i + 1), 'the rounds are numbered 1 to 19');
  // the first entry: the set, the owner's request word for word, the owner's choice, and what stays
  const first = r.changes[0];
  assert.ok(first.includes('sizes/latestDesign.pdf') && /A2\.0/.test(first) && /A2\.1/.test(first) && /A3\.0/.test(first), 'its first entry names the architect\'s set and its sheets');
  assert.ok(first.includes('"can you update the model and the design based on that design layout exactly?"'), 'quotes the owner word for word: can you update the model and the design based on that design layout exactly?');
  assert.ok(first.includes('the owner chose "The PDF everywhere"'), 'and the owner\'s choice: The PDF everywhere');
  assert.match(first, /What the set does not draw stays: finishes, the stacked stone wall, lights, art and plants/, 'and says what stays: what the set does not draw');
  // one entry per part of the house, in this order
  const heads = ['The whole house rebuilt', 'Primary suite:', 'Primary bathroom,', 'Bedroom 2:', 'Hall and shared bathroom:', 'Living room:', 'Dining area and kitchen:', 'Bedroom 4,', 'Laundry closet:',
    'Bedroom 3 bathroom,', 'Bedroom 3:', 'Foyer:', 'Entry:', 'Garage:', 'Roof:', 'Ground and landings:', 'Windows:', 'Doors:', 'Left as built, on purpose:'];
  assert.equal(r.changes.length, heads.length, 'it has ' + heads.length + ' entries');
  heads.forEach((h, i) => assert.ok(r.changes[i].startsWith(h), 'entry ' + (i + 1) + ' begins "' + h + '": "' + r.changes[i].slice(0, 50) + '…"'));
  const says = (...res) => r.changes.some((c) => res.every((re) => re.test(c)));
  assert.ok(says(/^primary suite/i, /walk-in closet is 6'-0" x 5'-0"/, /hinged door \(2'-6" wide\) in the bedroom's south wall, which swings into the closet/, /vestibule is 4'-8" wide/, /suite door from the hall swings into the vestibule \(it swung out into the hall\)/), 'the primary suite: the closet 6\'-0" x 5\'-0" behind a hinged door, the vestibule 4\'-8" wide, the suite door swinging into it');
  assert.ok(says(/^primary bathroom/i, /which is the twelfth round's arrangement/, /6'-5" double vanity on the east wall/, /toilet on the north wall/, /tub in the north-west corner under the window/, /shower, 3'-0" x 4'-0", in the south-west corner/, /3'-0" x 5'-0" casement above a 2'-0" sill, all in satin obscure glass/, /five stay in a fitting place/, /four end with the layout they belonged to/), 'the primary bathroom: the twelfth round\'s arrangement at the sheet\'s sizes, and what became of the eighteenth round\'s nine refinements');
  assert.ok(says(/^bedroom 2/i, /hinged door \(2'-8"\) at the west end of that wall/, /leg of the hall 3'-3" wide/, /closet, 6'-10" x 1'-11"/), 'Bedroom 2: the hinged door at the west end of the south wall, the hall\'s leg, the closet');
  assert.ok(says(/^hall and shared bathroom/i, /hall is 5'-8" wide/, /hinged door \(2'-4"\) that swings into it, where it had an open doorway/), 'the hall, 5\'-8" wide, and the shared bathroom\'s hinged door');
  assert.ok(says(/^living room/i, /blank white door \(2'-8" x 6'-8"\) to the landing/, /two fixed lites \(5'-0" wide, head 6'-8"\) over white slatted panels/, /one high sliding window \(6'-0" x 2'-0", sill 4'-8"\) in place of two tall windows/, /chimney breast 5'-0" wide and 4 in deep/), 'the living room: the blank rear door, the two fixed lites over slatted panels, the high sliding window, the chimney breast');
  assert.ok(says(/^dining area and kitchen/i, /island is 8'-0" x 4'-0" with four stools/, /36 in range replaces the cooktop and the wall oven is gone/, /arched head, its crown at 7'-0", over a 3'-0" sill/), 'the kitchen: the island 8\'-0" x 4\'-0" with four stools, the range, the arched window');
  assert.ok(says(/^bedroom 4, the plan's office/i, /14'-10 3\/8" x 7'-6" \(it was 8'-0" deep\)/, /a desk and a chair and no bed/), 'Bedroom 4, the plan\'s office: 14\'-10 3/8" x 7\'-6", a desk and a chair and no bed');
  assert.ok(says(/^bedroom 3:/i, /14'-10 3\/8" x 10'-0" \(it was 11'-0" deep\)/, /mouth of 10'-0" and projects 2'-0"/, /2'-0" sill to a 7'-0" head/, /window seat across the mouth/, /it was glazed to the floor/, /reach-in closet 2'-3 1\/2" deep behind two sliding panels/), 'Bedroom 3: 14\'-10 3/8" x 10\'-0", the bay with sills at 2\'-0" and a window seat, the reach-in closet');
  assert.ok(says(/^foyer/i, /17'-6" long \(it was 18'-6"\)/, /flat ceiling at 10'-0"/, /front door is 3'-0" x 7'-0" with a sidelite on its west side and a transom above/, /shown folded back 170 degrees along the wall, so that the foyer stays open to the eye/), 'the foyer: 17\'-6" long under a 10\'-0" ceiling, the front door with sidelite and transom, the garage door folded back');
  assert.ok(says(/^entry/i, /open recess 5'-8 3\/16" wide between the wing and the garage, without the canopy and its two piers/), 'the entry: an open recess, without the canopy and its piers');
  assert.ok(says(/^garage/i, /side door \(2'-4" x 6'-6"\) is in the east wall/, /15'-0" x 7'-0" opening in 3 x 4 flat cedar panels without glass/), 'the garage: the side door and the vehicle door');
  assert.ok(says(/^roof/i, /charcoal shingles on planes of 5 in 12/, /main ridge at 14'-7"/, /garage's at 12'-4 1\/2"/, /wing's at 11'-9 7\/8"/, /ridge at 12'-4 1\/8"/, /chimney on the east wall to 11'-0"/), 'the roof: shingles, 5 in 12, the ridges (the garage\'s as the sheet prints it, as in the Design text and on the roof drawing), the chimney');
  assert.ok(says(/^doors/i, /every leaf hangs on the jamb the plan draws and is shown open at the drawn angle; the garage door of the foyer is the one exception/), 'the doors: every leaf as the plan draws it, the foyer\'s garage door the one exception');
  assert.ok(says(/^left as built, on purpose/i, /Five of the set's dimension strings are missed by more than 1\/8 in/, /living room's west wall, the foyer's width, the entry recess's width and depth, and the bay's outside front/), 'and what is left as built: among it the five dimension strings the model misses');
  // earlier rounds keep their words; an entry the round overtook ends with a sentence that names it
  const naming = rounds.filter((x) => x.round < 19).map((x) => [x.round, x.changes.filter((c) => /nineteenth round/i.test(c)).length, x.changes.length]);
  assert.equal(naming.reduce((n, [, k]) => n + k, 0), 76, 'entries of earlier rounds that name the nineteenth round (' + naming.map(([n, k, all]) => n + ': ' + k + '/' + all).join(', ') + ')');
  assert.deepEqual(naming.filter(([, k]) => !k).map(([n]) => n), [4, 8], 'the rounds none of whose entries names it: the fourth, which the fifth had replaced, and the withdrawn eighth');
  for (const [n, c] of rounds.filter((x) => x.round < 19).flatMap((x) => x.changes.filter((c) => /nineteenth round/i.test(c)).map((c) => [x.round, c]))) {
    assert.ok(!/[.!?] [A-Z]/.test(c.slice(c.toLowerCase().lastIndexOf('nineteenth round'))), 'round ' + n + ': the sentence about the nineteenth round closes the entry: "…' + c.slice(-90) + '"');
  }
  // the eight views, as the set draws the house
  const view = (re) => { const k = design.order.find((x) => re.test(design.views[x].label)); return k ? design.views[k].title + ' ' + design.views[k].text : ''; };
  assert.deepEqual(design.order, ['front', 'roof', 'B3', 'B4', 'LC', 'K0', 'A0', 'A1'], 'the tabs of the Design sheet');
  const front = view(/^front/i);
  assert.match(front, /charcoal shingles/i, 'the front: charcoal shingles');
  assert.match(front, /open recess between the bedroom wing and the garage, under the foyer's raised roof with its hipped end/i, 'the entry is an open recess under the foyer\'s raised roof');
  assert.match(front, /walnut front door, 3′0″ × 7′0″, with a 1′0″ sidelite on its left and a transom above/i, 'the front door with its sidelite and transom');
  assert.match(front, /garage door fills the 15′0″ × 7′0″ opening with twelve flat panels without glass/i, 'the garage door: twelve flat panels without glass in the 15′0″ × 7′0″ opening');
  assert.match(front, /bay has sills at 2′0″/i, 'the bay has sills at 2′0″');
  assert.match(front, /architect's set of 8 December \(latestDesign\.pdf, sheets A2\.0, A2\.1 and A3\.0\)/i, 'and names the architect\'s set');
  assert.doesNotMatch(front, /standing-seam|canopy|glazed to the floor|carriage/i, 'no word of the standing-seam roof, the canopy, a bay glazed to the floor or carriage-house doors');
  const roof = view(/^roof/i);
  assert.ok(/ridge 14′7″/.test(roof) && /ridge 11′9⅞″/.test(roof) && /ridge 12′4½″/.test(roof) && /level ridge at 12′4⅛″/.test(roof), 'the roof: the four ridge heights (main house, bedroom wing, garage, foyer)');
  assert.ok(/pitch 5 in 12/.test(roof) && /eaves stand 1′0″ outside the walls/.test(roof) && /four skylights/.test(roof) && /chimney rises on the east side to 11′0″/.test(roof), 'the pitch, the eaves, the four skylights and the chimney');
  assert.doesNotMatch(roof, /inferred|aerial|proposed geometry|standing-seam/i, 'no word of a roof inferred from the aerial photo');
  const b3 = view(/^bedroom 3$/i);
  assert.ok(/10′0″ wide at the room, 2′0″ deep, with canted sides/.test(b3) && /between a 2′0″ sill and a 7′0″ head/.test(b3) && /window seat with an oak top fills the bay/.test(b3) && /west wall, which has no window now/.test(b3) && /14′10⅜″ × 10′0″, plus the bay/.test(b3), 'Bedroom 3: the bay 10′0″ x 2′0″ with sills at 2′0″ and a window seat, no west window, 14′10⅜″ × 10′0″');
  assert.doesNotMatch(b3, /glazed to the floor|floor-to-ceiling|pocket/i, 'no word of a bay glazed to the floor or of a pocket door');
  const b4 = view(/^bedroom 4$/i);
  assert.ok(/Bedroom #2 \/ Office/.test(b4) && /furnished as an office/.test(b4) && /bed, its nightstand and the wall desk are gone/.test(b4) && /14′10⅜″ wide/.test(b4) && /7′6″ deep/.test(b4), 'Bedroom 4: the plan\'s office, furnished with a desk and no bed, 14′10⅜″ × 7′6″');
  const k0 = view(/^kitchen$/i);
  assert.ok(/36″ stainless range with its own oven/.test(k0) && /island, 8′0″ × 4′0″/.test(k0) && /four stools/.test(k0) && /dining table for eight, 7′0″ × 3′6″, stands between the island and the living room/.test(k0) && /window is 5′0″ wide, from a 3′0″ sill to the crown of its arch at 7′0″/.test(k0), 'the kitchen: the range, the island 8′0″ × 4′0″ with four stools, the dining table between the island and the living room, the arched window');
  assert.doesNotMatch(k0, /cooktop|wall oven/i, 'no word of the cooktop or the wall oven');
  const a1 = view(/^shared bathroom$/i);
  assert.ok(/vanity, 1′10″ × 1′11″/.test(a1) && /door from the hall is hinged now, shown open into the room/.test(a1), 'the shared bathroom: the vanity 1′10″ × 1′11″ and the hinged door from the hall');
  // no view tells of a stop or an opening that left
  assert.deepEqual(Object.entries(design.views).filter(([, v]) => /\b(W06|W10|W16|W18|W19|M15|D19|C3|L8|L9)\b/.test(v.title + ' ' + v.text)).map(([k]) => k), [], 'views that name an id that left');
  t.diagnostic(r.changes.length + ' entries; earlier entries naming the round: ' + naming.map(([n, k]) => n + ':' + k).join(' '));
});

