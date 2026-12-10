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
    if (Array.isArray(s.p) && Math.abs(s.p[1] - tour.eye) > 0.01) bad.push(s.id + ': eye height ' + s.p[1]);
  }
  assert.deepEqual(bad, []);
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
// It is cut out of Bedroom 4's north-east corner and opens east onto the foyer through a pair of doors;
// nobody can stand in it, so it is seen from the sweep LC in the foyer, in front of the doors. The ids
// the design names are M13 (room), D17 (doors) and LC (sweep and design view); everything else is read
// from the data and held to the rule, not to coordinates.
test('laundry closet: room M13 is just large enough for the stacked pair and has the doors D17 in one of its sides', () => {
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
  assert.ok(Math.abs(door.width - 2.5) < 0.1 && Math.abs(door.height - 6.67) < 0.1, 'opening 2\'-6" x 6\'-8", got ' + door.width + ' x ' + door.height);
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

test('laundry closet: the sweep LC stands in the foyer in front of the doors and looks at them', () => {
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
  assert.ok(d >= 2 && d <= 6, 'LC stands 2 to 6 ft from the doors, got ' + d.toFixed(2) + ' ft');
  const outward = Math.sign(door.c - (door.axis === 'z' ? tr.at[0] : tr.at[1])), off = (door.axis === 'z' ? s.p[0] : s.p[2]) - door.c;
  assert.ok(off * outward > 0, 'on the side the doors open to, not behind the closet');
  const side = (door.axis === 'z' ? s.p[2] : s.p[0]) - mid;
  assert.ok(Math.abs(side) <= door.width / 2, 'in front of the opening, not beside it (' + side.toFixed(2) + ' ft off its axis)');
  const away = turn(s.yaw, bearing(s, dx, dz));
  assert.ok(away <= 15, 'LC opens looking at the doors (' + away.toFixed(1) + ' degrees off)');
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
  // no view still tells the fourth round's story, the closet in the kitchen's corner ("dishwasher" is not a washer)
  const stale = Object.entries(design.views).filter(([, o]) => /laundry|\bwasher\b/i.test(o.title + ' ' + o.text) && /kitchen/i.test(o.title + ' ' + o.text)).map(([k]) => k);
  assert.deepEqual(stale, [], 'views that mention the laundry closet together with the kitchen');
  // the rounds of owner's changes: numbered 1.., the laundry closet in the fourth, moved to Bedroom 4 in a later one
  const rounds = design.owner_changes || [];
  assert.deepEqual(rounds.map((r) => r.round), rounds.map((_, i) => i + 1), 'rounds are numbered from 1 without a gap');
  const about = rounds.filter((r) => r.changes.some((c) => /laundry|\bwasher\b/i.test(c)));
  assert.ok(about.some((r) => r.round === 4), 'the fourth round mentions the laundry closet (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  const last = about[about.length - 1];
  assert.ok(last.round >= 5 && last.changes.some((c) => /laundry|\bwasher\b/i.test(c) && /bedroom 4/i.test(c)), 'the latest round about the laundry closet (round ' + last.round + ') puts it at Bedroom 4');
  assert.ok(last.changes.some((c) => /dining table/i.test(c) && /island/i.test(c)), 'the same round moves the dining table to the island (round ' + last.round + ')');
});

// ---- the primary suite as the owner's hand-marked plan draws it (owner's tenth round, 2026-11-30) ------
// sizes/newOptionB.jpg: the architect's Option B (sheet SKA005, the ninth round) with the owner's marks.
// The suite is four rooms: the bedroom (13'-0" deep, as the ninth round left it), the vestibule behind the
// suite door (4'-7" wide; the "entry nook" of the ninth round), the walk-in closet (6'-1" x 5'-0") and the
// bathroom (9'-6" x 9'-5"). From the vestibule the bedroom is open to the north and the bathroom's hinged
// door is in its south side; the closet is a dead end, no longer the way to the bathroom. Its one door, the
// pocket door D18, is in its north side, the bedroom's south wall, and faces the bedroom and the garden
// (owner's fourteenth round, 2026-12-03: "the walkin closet in primary bedroom is facing the bed"; the tenth round
// had it in the closet's east side, from the vestibule, and that wall is plain now): one walks into the
// closet from the bedroom. The suite door swings out into the hall. The hall closet of the ninth
// round is gone (its place is an open linen niche of the bathroom), the bathroom's window stands further
// south, and the house has exactly three skylights: over the primary bathroom, over the dining area and
// in the foyer; none over the kitchen sink. The ids the design names are M01, M03, M05, M14 (rooms), D08,
// D09, D10, D18 (doors), W13, W14, W15, the skylights W20, W21, W22, the ids that left (M15, D19, W16, W18,
// W19), W11, the sixth round's shower window in another bathroom, and D05, that bathroom's door (sixteenth
// round); rooms are also found by their names, sweeps by where they stand. Sizes are held to the plan's
// figures within a tenth of a foot, positions to the rule (which side, which room beyond), not to coordinates.
const primarySuite = () => {
  const m = (id) => measurements.rooms.find((r) => r.id === id), t = (tag) => tour.rooms.find((r) => r.tag === tag), d = (id) => measurements.doors.find((x) => x.id === id);
  return { bed: m('M01'), bath: m('M03'), closet: m('M05'), nook: m('M14'), tBed: t('M01'), tBath: t('M03'), tCloset: t('M05'), tNook: t('M14'), door: d('D18'), bathDoor: d('D08') };
};
const sides = (r) => [r.bounds_ft[1] - r.bounds_ft[0], r.bounds_ft[3] - r.bounds_ft[2]];          // bounds_ft [x0, x1, z0, z1] -> [east-west, north-south]
const standing = (room) => tour.sweeps.filter((s) => !s.outdoor && holds(room, s.p[0], s.p[2]));    // sweeps that stand in a room of tour.json
const named = (re) => tour.rooms.find((r) => re.test(r.label));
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
  // and in that wall the closet's pocket door D18 (fourteenth round: the closet's door faces the bedroom)
  const south = doorsIn(bed, 'south'), pocket = south.filter((d) => /pocket/i.test(d.type));
  assert.deepEqual(pocket.map((d) => d.id), ['D18'], 'the closet\'s pocket door D18 is in the bedroom\'s south side');
  assert.equal(south.length, 2, 'one opening and one door in its south side (' + south.map((d) => d.id).join(', ') + ')');
  const open = south.find((d) => !pocket.includes(d));
  assert.ok(pocket[0].end < open.start, 'D18 is west of the opening to the vestibule (' + pocket[0].start + ' .. ' + pocket[0].end + ' against ' + open.start + ' .. ' + open.end + ')');
  assert.equal(roomAt((pocket[0].start + pocket[0].end) / 2, z1 + 1).id, tCloset.id, 'one foot south of that door is the walk-in closet');
  assert.match(bed.note, /D18/, 'the bedroom\'s note names the closet\'s door');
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

test('primary suite: the walk-in closet M05 is a room of about 6\'-1" x 5\'-0" whose only door is the pocket door D18, in its north side, facing the bedroom', () => {
  const { closet, tCloset, tBed, door, bathDoor } = primarySuite();
  assert.ok(closet, 'measurements.json has room M05');
  assert.match(closet.name, /walk-in closet/i, 'M05 is named after what it is');
  assert.doesNotMatch(closet.name + ' ' + closet.note, /dressing area|open wardrobe/i, 'nothing of the open dressing area is left in its entry');
  const [sx, sz] = sides(closet);
  assert.ok(Math.abs(sx - 6.083) <= 0.1 && Math.abs(sz - 5) <= 0.1, 'clear size about 6\'-1" x 5\'-0" (the owner\'s hand-marked plan), got ' + sx.toFixed(3) + ' x ' + sz.toFixed(3));
  assert.ok(Math.abs(closet.width_ft - sx) < 0.02 && Math.abs(closet.depth_ft - sz) < 0.02, 'width and depth are the sides of the bounds');
  assert.ok(Math.abs(closet.area_sqft - sx * sz) < 0.15, 'area ' + closet.area_sqft + ' sq ft is width x depth');
  assert.ok((measurements.audit || []).some((a) => a.id === 'M05' && /walk-in closet/i.test(a.name)), 'the room table (audit) lists it under that name');
  // the same room in tour.json
  assert.ok(tCloset, 'tour.json has a room with tag M05');
  assert.match(tCloset.label, /^walk-in closet$/i);
  const [x0, x1, z0, z1] = closet.bounds_ft;
  assert.deepEqual(tCloset.bounds.map((v) => v.toFixed(3)), [x0, z0, x1, z1].map((v) => v.toFixed(3)), 'tour.json and the schedule give the closet the same bounds');
  // one door: the sliding pocket door D18 from the bedroom, in the north side (the bedroom's south wall)
  assert.ok(door, 'measurements.json has door D18');
  assert.match(door.name, /closet/i);
  assert.match(door.name + ' ' + door.type, /pocket/i, 'D18 is a pocket door');
  assert.match(door.type, /only door/i, 'and its entry in the schedule says that it is the closet\'s only door');
  assert.ok(doorsIn(closet, 'north').includes(door), 'D18 lies in the closet\'s north side, in the wall just outside its clear face (axis ' + door.axis + ', line ' + door.c + ', ' + door.start + ' .. ' + door.end + ')');
  assert.equal(roomAt((door.start + door.end) / 2, door.c - 1).id, tBed.id, 'one foot north of the door is the primary bedroom: the door faces the bedroom');
  assert.ok(/bedroom/i.test(door.type) && /garden/i.test(door.type) && !/vestibule|east wall/i.test(door.type), 'its entry says that it faces the bedroom and the garden, and no longer names the vestibule or the east wall ("' + door.type + '")');
  assert.ok(/from the primary bedroom/i.test(closet.note) && !/from the vestibule|east wall, its only door/i.test(closet.note), 'the closet\'s note says that it is entered from the bedroom');
  assert.match(closet.note, /tower[^.;]*east wall/i, 'and that the drawer tower stands on the east wall');
  assert.ok(door.start > x0 && door.end < x1, 'within the width of that side (' + door.start + ' .. ' + door.end + ' in ' + x0 + ' .. ' + x1 + ')');
  assert.ok(door.width >= 2.3 && door.width <= 3 && Math.abs(door.end - door.start - door.width) < 0.02, 'a single door, 2\'-4" to 3\'-0" wide, got ' + door.width);
  assert.ok(Math.abs(door.height - 6.67) < 0.1, 'head at 6\'-8"');
  const doors = ['north', 'east', 'south', 'west'].flatMap((side) => doorsIn(closet, side).map((d) => side + ' ' + d.id));
  assert.deepEqual(doors, ['north D18'], 'D18 is the closet\'s only door: none in its east, south or west side');
  // the bathroom's door is no door of the closet any more: it is hinged, and east of the closet's east wall
  assert.ok(bathDoor, 'measurements.json has door D08');
  assert.ok(bathDoor.axis === 'x' && bathDoor.start > x1, 'D08 lies east of the closet (' + bathDoor.start + ' .. ' + bathDoor.end + ', the closet ends at ' + x1 + ')');
  assert.match(closet.note, /no longer the way/i, 'the closet\'s note says that it is no longer the way to the bathroom');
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

test('primary suite: the vestibule M14 is about 4\'-7" wide, beside the closet, between the bedroom and the hall, with the bathroom\'s hinged door D08 in its south side', (t) => {
  const { closet, nook, tNook, tCloset, tBed, tBath, door, bathDoor } = primarySuite();
  assert.ok(nook && tNook, 'measurements.json and tour.json have room M14');
  assert.match(nook.name, /^vestibule$/i);
  assert.match(tNook.label, /^vestibule$/i);
  const [sx, sz] = sides(nook);
  assert.ok(Math.abs(sx - 4.583) <= 0.1, 'about 4\'-7" wide (the owner\'s hand-marked plan), got ' + sx.toFixed(3) + ' ft');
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
  // south: the bathroom's door, hinged on its west jamb and opening into the vestibule
  assert.deepEqual(doorsIn(nook, 'south').map((d) => d.id), ['D08'], 'the bathroom\'s door D08 is the only door of its south side');
  assert.match(bathDoor.name, /bath/i);
  assert.ok(/hinged/i.test(bathDoor.type) && !/sliding|pocket/i.test(bathDoor.type), 'D08 is a hinged door, no longer a pocket door ("' + bathDoor.type + '")');
  assert.match(bathDoor.type, /west jamb/i, 'hinged on the west jamb');
  assert.match(bathDoor.type, /into the vestibule/i, 'and opening into the vestibule');
  assert.ok(Math.abs(bathDoor.width - 2.5) < 0.05 && Math.abs(bathDoor.end - bathDoor.start - bathDoor.width) < 0.02 && Math.abs(bathDoor.height - 6.67) < 0.1, '2\'-6" x 6\'-8", got ' + bathDoor.width + ' x ' + bathDoor.height);
  assert.equal(roomAt((bathDoor.start + bathDoor.end) / 2, bathDoor.c + 1).id, tBath.id, 'one foot south of that door is the primary bathroom');
  // east: the suite door from the hall, hinged, swinging out into the hall
  const east = doorsIn(nook, 'east');
  assert.ok(east.length === 1 && /entry|entrance/i.test(east[0].name), 'the suite entry is in its east side (' + east.map((d) => d.id + ' ' + d.name).join(', ') + ')');
  assert.ok(/hinged/i.test(east[0].type) && !/sliding|pocket/i.test(east[0].type), 'a hinged door ("' + east[0].type + '")');
  assert.match(east[0].type, /into the hall/i, 'that swings out into the hall, as the owner drew it');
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
  assert.match(bathDoor.type, /only door/i, 'and its entry in the schedule says so');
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
// place is an open linen niche on the bathroom's east side, and the hall wall is plain there.
test('hall closet: the ninth round\'s room M15 and its door D19 are gone; its place is the primary bathroom\'s linen niche and the hall wall has no door there', (t) => {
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
  // the niche: told in the bathroom's note, with its size; it is no room of its own
  assert.match(bath.note, /linen niche/i, 'the schedule\'s note of the primary bathroom tells of the linen niche');
  assert.match(bath.note, /hall closet was/i, 'and says that it is where the hall closet was');
  const at = roomAt(x1 + 0.8, z0 + 0.9);
  assert.ok(!at || !at.tag || at.tag === 'M03', 'no measured room of its own stands in the niche\'s place (' + (at && at.label) + ')');
  assert.deepEqual(tour.sweeps.filter((s) => !s.outdoor && s.p[0] > x1 && s.p[0] < hall.bounds[0] && s.p[2] > z0 && s.p[2] < z0 + 2).map((s) => s.id), [], 'sweeps standing in the niche');
  t.diagnostic('rooms ' + measurements.rooms.length + ', doors ' + measurements.doors.length + '; the niche is part of the note of ' + bath.id);
});

test('windows of the sixth round: W11 from a 3\'-0" sill to a 7\'-6" head', () => {
  const win = (id) => measurements.windows.find((w) => w.id === id), room = (re) => measurements.rooms.find((r) => re.test(r.name));
  const inWestWall = (w, r) => w.axis === 'z' && Math.abs(w.c - r.bounds_ft[0]) < 0.6 && w.start >= r.bounds_ft[2] - 0.05 && w.end <= r.bounds_ft[3] + 0.05;
  // the shower window of the front bedroom suite's bathroom: vertically larger, width and place as they were
  const w11 = win('W11'), bath3 = room(/^bedroom 3 bathroom$/i);
  assert.ok(w11 && bath3, 'the schedule has W11 and the Bedroom 3 bathroom');
  assert.ok(inWestWall(w11, bath3), 'W11 is in the west wall of the Bedroom 3 bathroom');
  assert.ok(Math.abs(w11.sill - 3.0) < 0.01 && Math.abs(w11.head - 7.5) < 0.01, 'sill 3\'-0", head 7\'-6" (the owner\'s answer), got ' + w11.sill + ' / ' + w11.head);
  assert.ok(Math.abs(w11.height - (w11.head - w11.sill)) < 0.01 && Math.abs(w11.height - 4.5) < 0.01, '4\'-6" tall, got ' + w11.height);
  assert.ok(Math.abs(w11.width - 3) < 0.05 && Math.abs(w11.end - w11.start - w11.width) < 0.02, 'still 3\'-0" wide, got ' + w11.width);
  assert.ok(w11.head <= 8 && (w11.panes || []).every((p) => p.height <= w11.height && p.width <= w11.width + 0.01), 'its panes fit the opening');
  assert.deepEqual(planHas('W11'), [], 'targets missing in dimension-plan.svg');
});

test('windows of the primary suite: W15 and W14 are 2\'-6" x 4\'-0" casements above a 3\'-0" sill; W13, 4\'-0" x 3\'-0" above a 4\'-0" sill, stands south of the vanity beside the skylight', (t) => {
  const win = (id) => measurements.windows.find((w) => w.id === id);
  const inWestWall = (w, r) => w.kind !== 'skylight' && w.axis === 'z' && Math.abs(w.c - r.bounds_ft[0]) < 0.6 && w.start >= r.bounds_ft[2] - 0.05 && w.end <= r.bounds_ft[3] + 0.05;
  const { bed, bath } = primarySuite();
  // 1. the primary bedroom's two west windows, the sheet's "2640 CASE" (the ninth round; the tenth leaves them)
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
  // 2. the primary bathroom's window: the same unit, moved south, clear of the vanity on the north wall
  const w13 = win('W13'), [, , bz0, bz1] = bath.bounds_ft;
  assert.ok(w13, 'the schedule has W13');
  assert.deepEqual(measurements.windows.filter((w) => inWestWall(w, bath)).map((w) => w.id), ['W13'], 'W13 is the one window in the west wall of the primary bathroom');
  assert.ok(Math.abs(w13.width - 4) < 0.02 && Math.abs(w13.end - w13.start - 4) < 0.02, '4\'-0" wide, got ' + w13.width + ' (' + w13.start + ' .. ' + w13.end + ')');
  assert.ok(Math.abs(w13.sill - 4) < 0.01 && Math.abs(w13.head - 7) < 0.01 && Math.abs(w13.height - 3) < 0.01, 'from a 4\'-0" sill to a 7\'-0" head, got ' + w13.sill + ' / ' + w13.head + ' (' + w13.height + ' tall)');
  assert.ok(Math.abs(w13.start - 20.85) < 0.05 && Math.abs(w13.end - 24.85) < 0.05, 'at z 20.85 .. 24.85, where the owner\'s plan has it (' + w13.start + ' .. ' + w13.end + ')');
  assert.ok(w13.start - bz0 >= 1.75, '1\'-9" or more south of the north wall, where the owner\'s plan has it (' + (w13.start - bz0).toFixed(3) + ' ft); since the seventeenth round the vanity stands on that wall again, and the window begins south of its front');
  assert.ok(w13.end < bz1 - 3, 'and it ends 3 ft or more north of the south wall (' + (bz1 - w13.end).toFixed(3) + ' ft): since the seventeenth round the toilet stands in that corner, south of the window');
  assert.match(bath.note, /window W13[^.]*over the open floor between the vanity and the toilet/i, 'the schedule\'s note of the primary bathroom says what lies under the window: open floor between the vanity and the toilet (seventeenth round)');
  assert.doesNotMatch(bath.note, /over the tub|tub[^.]*under the window/i, 'and no longer that the tub stands under it');
  assert.match(bath.note, /window W13[^.]*three lower lites frosted[^.]*towel rail on the wall under it[^.]*\(eighteenth round\)/i, 'and what the eighteenth round did there: the window\'s three lower lites are frosted and a towel rail hangs on the wall under it');
  assert.match(w13.type, /fixed/i, 'a fixed sash');
  assert.match(w13.type, /one sash[^;]*three upper lites clear[^;]*three lower lites frosted/i, 'its one sash has the three upper lites clear and the three lower lites frosted (eighteenth round)');
  assert.doesNotMatch(w13.type, /clear glazing/i, 'and its entry no longer calls the whole window clear glazing');
  assert.match(w13.type, /white frame, white grid bars, 3 lites wide × 2 high/, 'in the white frame with its grid of 3 lites by 2, as it was');
  assert.doesNotMatch(w13.type + ' ' + w13.name, /tub/i, 'its entry describes the window alone (what stands under it is in the room\'s note)');
  assert.ok((w13.panes || []).every((p) => p.width <= w13.width && p.height <= w13.height), 'its panes fit the opening');
  // the skylight of the bathroom lies beside it
  const sky = measurements.windows.filter((w) => w.kind === 'skylight' && overlaps(skyBox(w), [bath.bounds_ft[0], bz0, bath.bounds_ft[1], bz1]));
  assert.equal(sky.length, 1, 'one skylight over the primary bathroom (' + sky.map((w) => w.id).join(', ') + ')');
  const box = skyBox(sky[0]);
  assert.ok(box[2] >= w13.start - 0.5 && box[3] <= w13.end + 0.5 && box[0] - bath.bounds_ft[0] <= 1, 'beside the window: within its length and within a foot of the west wall (x ' + box[0] + ' .. ' + box[1] + ', z ' + box[2].toFixed(2) + ' .. ' + box[3].toFixed(2) + ')');
  assert.match(bath.note, /skylight/i, 'the schedule\'s note of the primary bathroom tells of the skylight');
  assert.doesNotMatch(bath.note, /no skylight/i, 'and no longer says that the room has none');
  assert.deepEqual(planHas('W13', 'W14', 'W15'), [], 'targets missing in dimension-plan.svg');
  t.diagnostic('W15 ' + w15.start + ' .. ' + w15.end + ', W14 ' + w14.start + ' .. ' + w14.end + ', W13 ' + w13.start + ' .. ' + w13.end + '; the bathroom\'s skylight: ' + sky[0].id);
});

// The owner drew three skylights on the plan, and the house has exactly those: the three it had before
// (W16 over the kitchen sink, W18 and W19 in the foyer) are gone and their tags stay retired.
test('tenth round: exactly three skylights, over the primary bathroom (W20), the dining area (W21) and the foyer (W22); none over the kitchen sink', (t) => {
  const sky = measurements.windows.filter((w) => w.kind === 'skylight');
  assert.deepEqual(sky.map((w) => w.id).sort(), ['W20', 'W21', 'W22'], 'the skylights of the schedule');
  for (const id of ['W16', 'W18', 'W19']) assert.ok(!measurements.windows.some((w) => w.id === id), 'the schedule has no ' + id);
  assert.deepEqual(planHas('W16', 'W18', 'W19'), ['W16', 'W18', 'W19'], 'dimension-plan.svg has no target for the skylights that left');
  assert.deepEqual(planHas('W20', 'W21', 'W22'), [], 'targets missing in dimension-plan.svg');
  const by = (id) => sky.find((w) => w.id === id), room = (re) => named(re);
  const bath = room(/^primary bathroom$/i), living = room(/^living room$/i), kitchen = room(/^kitchen/i), foyer = room(/^foyer$/i);
  assert.ok(bath && living && kitchen && foyer, 'tour.json has the primary bathroom, the living room, the kitchen and the foyer');
  const inside = (w, r) => { const b = skyBox(w); return b[0] >= r.bounds[0] && b[1] <= r.bounds[2] && b[2] >= r.bounds[1] && b[3] <= r.bounds[3]; };
  for (const [id, name, size, r, what] of [['W20', /primary bath/i, [2, 3.5], bath, 'the primary bathroom'], ['W21', /dining/i, [6, 4], living, 'the open living area north of the kitchen'], ['W22', /foyer/i, [2, 4], foyer, 'the foyer']]) {
    const w = by(id);
    assert.match(w.name, name, id + ' is named after its place ("' + w.name + '")');
    assert.ok(Math.abs(w.width - size[0]) < 0.02 && Math.abs(w.height - size[1]) < 0.02 && Math.abs(w.end - w.start - w.width) < 0.02, id + ' is ' + size[0] + ' x ' + size[1] + ' ft, got ' + w.width + ' x ' + w.height);
    assert.ok(Array.isArray(w.p) && inside(w, r), id + ' lies over ' + what + ' (x ' + w.start + ' .. ' + w.end + ', z ' + skyBox(w)[2].toFixed(2) + ' .. ' + skyBox(w)[3].toFixed(2) + ')');
    const s = byId.get(w.node);
    assert.ok(s && !s.outdoor && Math.hypot(s.p[0] - w.p[0], s.p[2] - w.p[2]) <= 6, '"Visit in 3D" of ' + id + ' stands within 6 ft of it (' + w.node + ')');
    assert.doesNotMatch(w.type, /grid|white frame/i, id + ' has no grid');
  }
  // none over the kitchen: the old one stood over the sink; the dining skylight is over the open floor north of the island
  assert.deepEqual(sky.filter((w) => overlaps(skyBox(w), kitchen.bounds) || /kitchen|sink/i.test(w.name)).map((w) => w.id + ' ' + w.name), [], 'skylights over the kitchen');
  assert.ok(skyBox(by('W21'))[3] < kitchen.bounds[1], 'the dining skylight ends north of the kitchen (z ' + skyBox(by('W21'))[3].toFixed(2) + ' against ' + kitchen.bounds[1] + ')');
  assert.equal(sky.filter((w) => overlaps(skyBox(w), foyer.bounds)).length, 1, 'one skylight over the foyer, not two');
  // the texts: the kitchen's view says that the skylight over the sink is removed, the tenth round lists the three,
  // and an earlier round's entry about a kitchen or foyer skylight says that the tenth round removed it
  const key = design.order.find((k) => /^kitchen$/i.test(design.views[k].label)), text = design.views[key].title + ' ' + design.views[key].text;
  assert.ok(text.split(/\.\s/).some((c) => /sink/i.test(c) && /skylight/i.test(c) && /removed|closed/i.test(c)), 'the kitchen\'s view says that the skylight over the sink is removed');
  const rounds = design.owner_changes || [], tenth = rounds.find((r) => r.round === 10);
  assert.ok(tenth && tenth.changes.some((c) => /skylight/i.test(c) && /primary bathroom/i.test(c) && /dining/i.test(c) && /foyer/i.test(c) && /removed/i.test(c) && /over the sink/i.test(c)), 'the tenth round has an entry about the three skylights and the ones removed');
  const old = rounds.filter((r) => r.round < 10).flatMap((r) => r.changes.filter((c) => /skylights?/i.test(c) && /^(kitchen|foyer)/i.test(c)).map((c) => [r.round, c]));
  assert.ok(old.length >= 2, 'earlier rounds tell of the kitchen skylight and of the foyer skylights (' + old.length + ' entries)');
  assert.deepEqual(old.filter(([, c]) => !/tenth round/i.test(c)).map(([n, c]) => 'round ' + n + ': ' + c.slice(0, 70)), [], 'entries of earlier rounds about the kitchen or foyer skylights that do not name the tenth round');
  t.diagnostic(sky.map((w) => w.id + ' ' + w.name + ' ' + w.width + ' x ' + w.height + ' -> ' + w.node).join('; '));
});

test('design sheet: the primary bathroom\'s view tells of the owner\'s hand-marked plan and of the fixtures as the seventeenth round lays them out; the tenth, eleventh and twelfth rounds keep their words and say so; the thirteenth round is one withdrawn line; the fourteenth turns the closet\'s door to the bedroom; the fifteenth replaces the vanity unit; the sixteenth turns the Bedroom 3 bathroom\'s vanity to its door, which is 2\'-6" wide; the seventeenth lays the primary bathroom out again: the vanity on the right, the toilet, the tub and a walk-in shower in a row on the far wall; the eighteenth, the latest, builds nine small refinements into that layout, which stays', () => {
  const key = design.order.find((k) => /^primary bathroom$/i.test(design.views[k].label));
  assert.ok(key, 'the Design sheet has a tab "Primary bathroom"');
  const v = design.views[key], text = v.title + ' ' + v.text;
  const bath = tour.rooms.find((r) => /^primary bathroom$/i.test(r.label));
  assert.ok(byId.has(v.node) && holds(bath, byId.get(v.node).p[0], byId.get(v.node).p[2]), '"Walk into this room" stands in the primary bathroom (' + v.node + ')');
  assert.match(text, /newOptionB|marked up by hand|hand-marked/i, 'the view says that the suite follows the owner\'s hand-marked plan');
  assert.match(text, /vestibule/i, 'it tells of the vestibule');
  assert.match(text, /hinged door[^.]*only door|only door[^.]*hinged/i, 'a hinged door from the vestibule is the bathroom\'s only door');
  assert.match(text, /closet is no longer (a|the) way/i, 'the closet is no longer a way through');
  assert.match(text, /closet[^.]*pocket door[^.]*bedroom's south wall[^.]*from the bedroom/i, 'the closet\'s pocket door is in the bedroom\'s south wall: one walks in from the bedroom (fourteenth round)');
  assert.doesNotMatch(text, /pocket door on the west|door on the west leads into the walk-in closet/i, 'no word of the closet\'s door in the vestibule\'s west wall');
  // seventeenth round: the vanity on the wall shared with the walk-in closet, on the right walking in; on the opposite
  // wall, the far wall, the toilet, the tub and a walk-in shower in a row, each lengthwise: the toilet at the window
  // end, the tub in the middle, the shower, 3′0″ × 5′0″ and without a door, straight ahead of the door
  assert.match(text, /vanity[^.]*on your right[^.]*wall shared with the walk-in closet/i, 'walking in, the vanity is on the right, along the wall shared with the walk-in closet');
  assert.match(text, /walk-in closet[^.]*stone[^.]*vanity wall/i, 'the stone is on that wall with it');
  assert.match(text, /opposite wall[^.]*toilet, the tub and the shower[^.]*in a row[^.]*lengthwise/i, 'the toilet, the tub and the shower stand in a row on the opposite wall, each lengthwise');
  assert.match(text, /toilet at the window end[^.]*tub[^.]*in the middle[^.]*walk-in shower, 3′0″ × 5′0″[^.]*straight ahead of the door/i, 'the toilet at the window end, the tub in the middle, the walk-in shower, 3′0″ × 5′0″, straight ahead of the door');
  assert.match(text, /shower has no door[^.]*open[^.]*one fixed panel of frameless glass/i, 'the shower has no door: its end is open, and one fixed glass panel stands between it and the tub');
  assert.match(text, /floor[^.]*window[^.]*between the vanity and the toilet[^.]*open[^.]*skylight/i, 'the floor in front of the window, between the vanity and the toilet, is open under the skylight');
  assert.doesNotMatch(text, /vanity[^.]*(on your left|east wall|shared bathroom)|(east wall|shared bathroom)[^.]*vanity/i, 'no word of the vanity on the east wall, the wall shared with the shared bathroom, on the left (twelfth round)');
  assert.doesNotMatch(text, /toilet[^.]*(on your right|north wall)|toilet in the middle/i, 'no word of the toilet on the north wall, on the right (twelfth round), or of a toilet in the middle (eleventh)');
  assert.doesNotMatch(text, /tub[^.]*under the window|tub and the shower[^.]*wall with the window/i, 'no word of the tub under the window');
  assert.doesNotMatch(text, /shower[^.]*(south-west|beyond the window)|glass door|door opens toward|4′0″ × 3′0″/i, 'no word of a shower in the south-west corner, of a shower door or of a 4′0″ × 3′0″ shower');
  assert.doesNotMatch(text, /toilet[^.]*(hidden|out of (sight|view)|not (seen|visible|in view)|cannot be seen|screened)|hides the toilet/i, 'and no word that the toilet is hidden: it is in view from the door');
  assert.doesNotMatch(text, /tub[^.]*south-east|toilet[^.]*east wall|compact/i, 'no word of the tenth round\'s places of the tub and the toilet');
  // eighteenth round: nine small refinements in that layout. The view tells of the wall-hung bowl on its ledge, of
  // the stay, the slot drain and the lit niche in the shower, of the window's frosted lower lites with the towel
  // rail under it, and of the second outlet at the vanity
  assert.match(text, /toilet is a wall-hung bowl without a tank[^.]*cistern[^.]*low white ledge with a stone cap on the far wall[^.]*flush plate/i, 'the toilet is a wall-hung bowl without a tank: its cistern is inside a low white ledge with a stone cap, and the flush plate lies on the cap (eighteenth round)');
  assert.match(text, /stay[^.]*free top corner of that glass[^.]*ceiling[^.]*slot drain[^.]*foot of the shower's back wall[^.]*warm light[^.]*head of the niche/i, 'in the shower a slim stay runs from the free top corner of the glass to the ceiling, a slot drain lies along the foot of the back wall, and a warm light glows under the head of the niche');
  assert.match(text, /window[^.]*three lower lites are frosted[^.]*three upper lites clear[^.]*towel rail with two folded bath towels[^.]*on the wall under it/i, 'the window\'s three lower lites are frosted, its three upper lites clear, and a towel rail with two folded bath towels hangs on the wall under it');
  assert.match(text, /second outlet[^.]*marble upstand between the two basins/i, 'a second outlet lies in the marble upstand between the two basins');
  assert.doesNotMatch(text, /its tank|top of its tank|paper stand|drain under the rain head|clear glazing/i, 'no word of the toilet\'s tank as a thing that is there, of the paper stand, of a drain under the rain head or of a window of clear glazing');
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
  assert.match(note, /as the owner laid them out \(seventeenth round\)/i, 'the schedule\'s note: the fixtures stand as the owner laid them out in the seventeenth round');
  assert.match(note, /vanity[^.]*north wall[^.]*walk-in closet[^.]*on the right/i, 'the vanity along the north wall, the wall shared with the walk-in closet, on the right as one walks in');
  assert.match(note, /toilet, the tub and the shower[^.]*in a row along the south wall[^.]*Bedroom 4[^.]*lengthwise/i, 'the toilet, the tub and the shower in a row along the south wall, the wall shared with Bedroom 4, each lengthwise');
  assert.match(note, /toilet at the west end[^.]*tub[^.]*in the middle[^.]*3′0″ × 5′0″ walk-in shower in the south-east corner[^.]*no door/i, 'the toilet at the west end, the tub in the middle, the 3′0″ × 5′0″ walk-in shower in the south-east corner, with no door');
  assert.match(note, /stone on the vanity wall \(north\)/i, 'the stone on the vanity wall, the north wall');
  assert.doesNotMatch(note, /vanity[^.]*east wall|shared bathroom|toilet[^.]*north wall|tub[^.]*under the window|over the tub|shower[^.]*south-west|glass door|4′0″ × 3′0″|twelfth round/i, 'and no word of their places in the twelfth round: the vanity on the east wall, the toilet on the north wall, the tub under the window, a 4′0″ × 3′0″ shower in the south-west corner with a glass door');
  assert.doesNotMatch(note, /compact|toilet is on the east wall|toilet in the middle|toilet[^.]*(hidden|out of (sight|view)|not (seen|visible))/i, 'no word of the tenth round\'s places or of a toilet in the middle, and none that the toilet is hidden');
  assert.match(note, /toilet at the west end, by the window wall, a wall-hung bowl on a low white ledge that holds its cistern \(eighteenth round\), facing north/i, 'the toilet at the west end is a wall-hung bowl on a low white ledge that holds its cistern (eighteenth round)');
  assert.doesNotMatch(note, /\btank\b|paper stand|clear glazing/i, 'and no word of a tank, of a paper stand or of clear glazing as the present state');
  assert.match(text, /linen niche/i, 'the linen niche where the hall closet was');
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
  assert.equal(rounds[rounds.length - 9], tenth, 'and it is the last but eight');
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
  assert.equal(rounds[rounds.length - 8], eleventh, 'and it is the last but seven');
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
  assert.equal(rounds[rounds.length - 7], twelfth, 'and it is the last but six');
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
  assert.equal(rounds[rounds.length - 6], thirteenth, 'and it is the last but five');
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
  assert.equal(rounds[rounds.length - 5], fourteenth, 'and it is the last but four');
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
  assert.equal(rounds[rounds.length - 4], fifteenth, 'and it is the last but three');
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
  assert.equal(rounds[rounds.length - 3], sixteenth, 'and it is the last but two');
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
  // the schedule and the tour follow: D05 is the 2'-6" pocket door in the wall between the bathroom and Bedroom 3,
  // and the straight step from the bathroom's stop into the bedroom passes through it, clear of both edges
  const d05 = measurements.doors.find((d) => d.id === 'D05'), bath3 = measurements.rooms.find((r) => /^bedroom 3 bathroom$/i.test(r.name)), bed3 = measurements.rooms.find((r) => /^bedroom 3$/i.test(r.name));
  assert.ok(d05 && bath3 && bed3, 'the schedule has the door D05, the Bedroom 3 bathroom and Bedroom 3');
  assert.ok(/pocket/i.test(d05.type) && Math.abs(d05.width - 2.5) < 0.01 && Math.abs(d05.end - d05.start - d05.width) < 0.01 && Math.abs(d05.head - 6.67) < 0.02, 'D05 is a pocket door 2\'-6" wide and 6\'-8" high, got ' + d05.type + ', ' + d05.width + ' x ' + d05.head);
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
  assert.equal(rounds[rounds.length - 2], seventeenth, 'and it is the last but one');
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
  // the owner's eighteenth round, the latest: nine small refinements of the primary bathroom, built at the owner's
  // word after a design review of the finished room; the seventeenth round's layout stays. The toilet is a
  // wall-hung bowl on a low ledge, the paper hangs on the wall, a towel rail hangs under the window, whose lower
  // lites are frosted; the shower has a stay, a slot drain and a lit niche, and the exhaust grille is over its
  // entrance; the vanity has a second outlet. The last entry says in plain words what one still sees of the toilet
  // and of the ledge behind it: no entry says that the toilet is hidden, that less white shows in that corner or
  // that nothing shows from the vestibule
  const eighteenth = rounds.find((r) => r.round === 18);
  assert.ok(eighteenth, 'design.json has the eighteenth round of the owner\'s changes (rounds: ' + rounds.map((r) => r.round).join(', ') + ')');
  assert.equal(rounds[rounds.length - 1], eighteenth, 'and it is the latest');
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
  assert.ok(Math.abs(bath.bounds[2] - bath.bounds[0] - 9.5) < 0.01 && Math.abs(bath.bounds[3] - bath.bounds[1] - 9.417) < 0.01, 'the bathroom is 9\'-6" x 9\'-5" as before the eighteenth round (' + bath.bounds.join(', ') + ')');
  // the tour follows: the room's own stop (the Design view's) stands by the window, between the vanity and the
  // toilet, and looks at the vanity wall west of the door; the stop inside the door looks straight ahead, at the shower
  const w13b = measurements.windows.find((w) => w.id === 'W13'), d08 = measurements.doors.find((d) => d.id === 'D08'), own = byId.get(v.node);
  assert.ok(own.p[0] - bath.bounds[0] <= 3 && own.p[2] >= w13b.start && own.p[2] <= w13b.end, v.node + ' stands by the window: within 3 ft of the west wall and within the window\'s length (' + own.p[0] + ', ' + own.p[2] + '; W13 ' + w13b.start + ' .. ' + w13b.end + ')');
  const ahead = leaves(bath, own);
  assert.ok(ahead && ahead.side === 'north' && ahead.x < d08.start, v.node + ' opens on the vanity wall: its line of sight meets the north wall west of the door (' + (ahead && ahead.side + ' at x ' + ahead.x.toFixed(2)) + ', door from ' + d08.start + ')');
  const inDoor = standing(bath).filter((s) => s.id !== v.node && Math.abs(s.p[2] - bath.bounds[1]) <= 3 && s.p[0] > d08.start && s.p[0] < d08.end);
  assert.equal(inDoor.length, 1, 'one other stop stands just inside the bathroom\'s door (' + inDoor.map((s) => s.id).join(', ') + ')');
  const far = leaves(bath, inDoor[0]);
  assert.ok(far && far.side === 'south' && far.x > d08.start && far.x < d08.end, inDoor[0].id + ' opens straight ahead, on the shower: its line of sight meets the south wall within the door\'s width (' + (far && far.side + ' at x ' + far.x.toFixed(2)) + ', door ' + d08.start + ' .. ' + d08.end + ')');
  assert.ok(own.links.includes(inDoor[0].id) && inDoor[0].links.includes(own.id), 'and the two are linked (' + own.id + ': ' + own.links.join(', ') + ')');
});

// ---- the owner's seventh round (2026-11-21) -------------------------------------------------------------
// The refrigerator stands in view beside the microwave, every window is white with grid bars, the primary
// bathroom's walls are white, the living room's fireplace is sealed with the sofa on that wall and the
// television opposite, and the sky is turned so that the yard faces north. No wall and no opening moves:
// the round is texts, and in the living room new sweeps around the new furniture for one that went (L5
// stood where the sofa is now). The only id written here is L5; rooms, cards, windows and views are found
// by their names, and places are held to the rule (which room, which side), not to coordinates.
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
  const room = named(/^living room$/i);
  assert.ok(room, 'tour.json has the room "Living room"');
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
  assert.ok(back >= 10, 'from far enough back to have the room in the picture (' + back.toFixed(1) + ' ft from the glass)');
  assert.ok(across > 0.3 && across < 0.7, 'from the middle of the room\'s width, a side wall to its left and to its right (at ' + (across * 100).toFixed(0) + ' % of the width)');
  assert.ok(card.pitch <= 0 && card.pitch >= -10, 'level or a little down (pitch ' + card.pitch + ')');
  t.diagnostic('Living room card ' + card.id + ' at (' + card.p[0] + ', ' + card.p[2] + '), yaw ' + card.yaw + ', ' + back.toFixed(1) + ' ft from the rear glass');
});

test('seventh round: the living room\'s sweeps are one piece, with a stop in front of each opening of the rear wall', (t) => {
  const room = named(/^living room$/i), here = standing(room).filter((s) => s.room === room.id);
  assert.ok(here.length >= 6, 'sweeps stand in the living room (' + here.map((s) => s.id).join(', ') + ')');
  // from the dining end to the rear glass and to every other stop without leaving the room
  const mine = new Set(here.map((s) => s.id)), start = cardNamed(/^open living area$/i)[0] || here[0];
  assert.ok(mine.has(start.id), 'the card "Open living area" stands in the room (' + start.id + ')');
  const seen = new Set([start.id]), queue = [start.id];
  while (queue.length) for (const id of byId.get(queue.shift()).links) if (mine.has(id) && !seen.has(id)) { seen.add(id); queue.push(id); }
  assert.deepEqual([...mine].filter((id) => !seen.has(id)), [], 'sweeps of the living room that cannot be reached from ' + start.id + ' over links inside the room');
  // the rear wall: a stop within 3 ft of each of its openings, in front of it
  const rear = [...measurements.windows, ...measurements.doors].filter((o) => /^living\b/i.test(o.name) && o.axis === 'x' && Math.abs(o.c - room.bounds[1]) < 1);
  const at = rear.map((o) => [o, here.filter((s) => s.p[0] >= o.start && s.p[0] <= o.end && s.p[2] - o.c <= 3)]);
  assert.deepEqual(at.filter(([, list]) => !list.length).map(([o]) => o.id + ' ' + o.name), [], 'openings of the rear wall without a stop in front of them');
  // and the stop the schedule names for them is still one of the room's
  for (const o of rear) assert.ok(mine.has(o.node), '"Visit in 3D" of ' + o.id + ' stands in the living room (' + o.node + ')');
  t.diagnostic(here.length + ' sweeps: ' + here.map((s) => s.id).join(' ') + '; at the rear wall: ' + at.map(([o, list]) => o.id + ' ' + list.map((s) => s.id).join('+')).join(', '));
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
  // the Design sheet's kitchen says what stands there
  const key = design.order.find((k) => /^kitchen$/i.test(design.views[k].label));
  assert.ok(key, 'the Design sheet has a tab "Kitchen"');
  const text = design.views[key].title + ' ' + design.views[key].text;
  assert.ok(text.split(/\.\s/).some((c) => /refrigerator/i.test(c) && /microwave/i.test(c) && /beside|next to/i.test(c)), 'the kitchen\'s view puts the refrigerator beside the microwave');
  assert.doesNotMatch(text, /pantry|behind (cabinet )?panels|panel-ready|integrated refrigerator|double (wall )?ovens?/i, 'no word of the refrigerator behind panels or of the second oven');
  t.diagnostic('card ' + card.id + ' yaw ' + card.yaw + ': its view meets the ' + out.side + ' wall at (' + out.x.toFixed(1) + ', ' + out.z.toFixed(1) + '), ' + (fromHall * 100).toFixed(0) + ' % from the hall end');
});

test('seventh round: every window and glazed door of the schedule has a white frame and grid bars; the skylights are as they were', (t) => {
  const glazed = [...measurements.windows.filter((w) => w.kind !== 'skylight'), ...measurements.doors.filter((d) => /glazed|glass/i.test(d.type))];
  assert.ok(glazed.length >= 15 && glazed.some((o) => o.kind === 'door'), 'the schedule lists the windows and the glazed garden door (' + glazed.length + ')');
  assert.deepEqual(glazed.filter((o) => !/white frame/i.test(o.type)).map((o) => o.id + ': ' + o.type), [], 'type texts that do not say "white frame"');
  assert.deepEqual(glazed.filter((o) => !/\bgrid\b/i.test(o.type)).map((o) => o.id + ': ' + o.type), [], 'type texts that do not mention the grid');
  // the grid is given as lites wide x high, so that a reader can count them on the picture
  assert.deepEqual(glazed.filter((o) => !/\d+ lites? wide\s*[×x]\s*\d+ high|one lite/i.test(o.type)).map((o) => o.id + ': ' + o.type), [], 'type texts without the number of lites');
  const sky = measurements.windows.filter((w) => w.kind === 'skylight');
  assert.deepEqual(sky.filter((w) => /grid|white frame/i.test(w.type)).map((w) => w.id), [], 'skylights have no grid');
  // nothing in the schedule or on the Design sheet still tells of black or steel frames, or of a picture window
  const all = [...measurements.windows, ...measurements.doors, ...measurements.rooms];
  assert.deepEqual(all.filter((o) => /black|steel|picture (window|glazing)/i.test((o.type || '') + ' ' + (o.note || '') + ' ' + o.name)).map((o) => o.id), [], 'schedule entries that mention black or steel frames');
  const dark = Object.entries(design.views).filter(([, v]) => (v.title + '. ' + v.text).split(/\.\s/).some((c) => /black|steel/i.test(c) && /window|frame|sash|mullion|grid|glazing/i.test(c))).map(([k]) => k);
  assert.deepEqual(dark, [], 'Design views with a sentence about black or steel windows');
  const says = (re) => design.order.filter((k) => (design.views[k].title + '. ' + design.views[k].text).split(/\.\s/).some((c) => /white/i.test(c) && /grid/i.test(c) && re.test(c)));
  assert.ok(says(/window|frame/i).length >= 3, 'the Design views that describe a window say white and grid (' + says(/window|frame/i).join(', ') + ')');
  t.diagnostic(glazed.length + ' glazed openings, ' + sky.length + ' skylights; views telling of white grid windows: ' + says(/window|frame/i).join(', '));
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
    const v = design.views[k], room = named(/^living room$/i);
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
