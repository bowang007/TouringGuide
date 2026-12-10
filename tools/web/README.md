# tools/web: site data, publishers, tests

The page (`index.html` + `assets/js/tour/`) holds no data. Everything it loads is a file written by
one of the tools here. The render side (the Blender build, the production run, the order of a
release) is in `tools/render/README.md`; this file covers what happens between `tools/render/` and
`assets/`.

## What the page loads, and who writes it

| File | Written by | From |
|---|---|---|
| `assets/data/tour.json` | `build_site_data.py` | `tools/render/data/scene.json` (tour, extent, foundations), `measurements.json`, `scene_classification.json` |
| `assets/data/measurements.json` | `build_site_data.py` | `tools/render/data/measurements.json` + the `audit` rows of the scene |
| `assets/data/design.json` | `build_site_data.py` | `tools/render/data/design.json` + the owner's change lists of the scene |
| `assets/plans/dimension-plan.svg` | `dimension_plan.py` | scene (walls, door leaves, foundations) + measurements |
| `assets/panos/{8k,4k,2k}/<ID>.webp`, `assets/panos/manifest.json`, `assets/thumbs/<ID>.webp` | `publish_panos.py` | `tools/render/.cache/panos/<ID>.png` |
| `assets/design/<key>.webp` | `publish_design.py` | `tools/render/.cache/heroes/<key>.png` |
| `assets/exterior/` (frames, `half/`, `manifest.json`) | `publish_exterior.py` | `tools/render/.cache/exterior/` |
| `assets/model/house.glb` | copied by hand | `tools/render/.cache/web/house.glb` |

Each tool documents its formats and options in the docstring at the top of its file.

## Site data

`sitedata.py` is the one helper every data tool uses: the canonical paths, loaders and savers. A save
is atomic and happens only when the bytes change, so re-running a tool on unchanged data touches
nothing.

```bash
python3 tools/web/sitedata.py                           # status: files, sizes, counts
python3 tools/web/dimension_plan.py [--check]           # the plan drawing
python3 tools/web/build_site_data.py [--version V] [--check] [--out DIR]
```

* **`build_site_data.py`** writes the three runtime files and prints the footprint and the room
  table. It checks walls, rooms and sweeps against the footprint and exits 2 on a problem.
  `--check` writes nothing and exits 1 when a file is out of date. `--version V` sets the release
  label in the three files and stamps `?v=V` on the site's own files that `index.html` names; that is
  the only place a tool writes to `index.html`.
* **`tour.json`** (SCENE feet; x west to east, y up, z north to south): `version`, `title`, `eye`,
  `extent`, `start`, `footprint` (at most 16 rectangles whose union is the house outline, the
  engine's limit; the canted bay becomes a fine staircase), `sweeps` (`id, label, room, p, floor,
  yaw, pitch, links, visible, outdoor`; angles in **degrees**, yaw 0 = north, clockwise), `rooms`
  (`id, label, bounds, at, sweep, tag`: the measured rooms, then living, kitchen + dining, hall and
  garage) and `highlights` (the reel: the entrance first, each caption once; a card opens its
  sweep at the sweep's own `yaw` and `pitch`, the view its thumbnail shows). A room nobody can
  stand in, such as the laundry closet, owns the sweep in front of it, but only when that sweep
  carries the room's name: `LC` is "Laundry closet" and belongs to the closet. (The hall closet
  of the ninth round, gone in the tenth, named the hall's sweep `H3`, "Common hall", which
  stayed the hall's.) A room may lie inside another room's rectangle (the laundry closet is cut out of
  Bedroom 4, whose entry stays a rectangle): a sweep belongs to the smallest room that contains
  it, and any other lookup by position has to choose the same way. There are 52 sweeps (since
  the seventh round; the ninth and the tenth each moved `S0`, `C0`, `S1` and `A0` and kept
  every id; the fourteenth moved `C0`, the sixteenth `Y1`, the seventeenth `A0`; the eighteenth moved none) and 17 rooms (since the tenth: the ninth round's `hall_closet` is gone, its place
  is the primary bath's linen niche). In
  the primary suite the walk-in closet keeps the id `primary_dressing` (tag M05, sweep `C0`,
  linked to the bedroom's `P4` only since the fourteenth round, when its door moved to the
  bedroom's south wall; to `S0` until then) from the open area it replaced in the sixth round; the vestibule beside
  it keeps the id `entry_nook` (M14, sweep `S0`, label "Vestibule"; "Entry nook" in the ninth
  round; `primary_vestibule` with the sweeps `S0` and `S1` from the sixth round to the
  seventh); the primary bath `ensuite` (M03) has the sweeps `A0`, the one the room names, and
  `S1` just inside its door, which is reached from `S0`. An open space (living room, kitchen + dining, hall, garage) is
  entered on the reel's card of its own name when that card stands in it, else on the sweep
  `OPEN_ROOMS` names: the living room on `L8` since the seventh round, so a click on its name
  in the floor plan opens the picture the reel shows.
* **`dimension_plan.py`** draws one hit target per room, window, skylight and door of the
  schedule (49 since the tenth round: 13 rooms, 19 windows and skylights, 17 doors; the
  skylights are W20 primary bath, W21 dining, W22 foyer). A room that
  cannot hold its label even at the smallest size gets it as a callout beside its door, and the
  room's target reaches over the callout (the ninth round's hall closet was the one case; no
  room needs it now). A room's label moves off a skylight over that room, so that it does not
  cover the skylight's tag (the foyer, the primary bath). The source line under the drawing
  names the architect's sheet SKA002 for the house and, for the primary suite and the
  skylights, the owner's marked plan `sizes/newOptionB.jpg`.
* **`design.json`** (`tools/render/data/`) is hand-edited: tab order, and per view `label`, `title`,
  `text`, `refs`, `node`, `opening`, `image`.
* **Release label.** `tour.json` is fetched without caching and names the release; the page appends
  it to the modules, the other data files, the model and the Design images. Panoramas and exterior
  frames carry the content hash of their own manifests.

### Rehearsing in a scratch root

Every tool here reads and writes under one root: `$SITEDATA_ROOT` when set (the publishers also take
`--repo ROOT`), else the repository. A root is any directory with the repository's layout. With a copy
of `tools/render/data` in it, the data tools run there without touching the checkout:

```bash
R=/tmp/tour-root; mkdir -p $R/tools/render $R/assets && cp -r tools/render/data $R/tools/render/
SITEDATA_ROOT=$R python3 tools/web/dimension_plan.py
SITEDATA_ROOT=$R python3 tools/web/build_site_data.py
```

`build_site_data.py --out DIR` alone builds the three runtime files from the checkout's data into
another directory; it never opens `index.html`, also with `--version`.

To look at the result in a browser, complete the root and serve it on another port:

```bash
cp index.html $R/                                   # a copy: --version rewrites its ?v= tokens
for d in js css model vendor design references exterior; do ln -s $PWD/assets/$d $R/assets/$d; done
cp -r assets/panos assets/thumbs $R/assets/         # copies: the publisher writes into them
(cd $R && python3 -m http.server 8766 --bind 127.0.0.1)
```

A new sweep has no panorama until the render is published, and a moved one still shows its old
place. For the rehearsal give each a stand-in: any `<ID>.png` equirect, for example a
low-resolution review render enlarged to 8192×4096 (a narrower source gets fewer levels; one under
2048 px is published as it is, and `data.test.js` then reports its width; the publisher's seam
warning on an enlarged picture can be ignored). Publish them into the root and stamp the root
with a label of its own (the ids are the seventh round's new sweeps):

```bash
tools/render/.cache/venv/bin/python tools/web/publish_panos.py <stand-ins> --repo $R --only L6,L7,L8,L9
SITEDATA_ROOT=$R python3 tools/web/build_site_data.py --version rehearsal
```

A sweep that left the tour (the seventh round's `L5`) is dropped from the root's manifest by that
call; its files stay until `--prune`. A sweep whose opening view changed (`D0`) keeps its old
thumbnail until its own panorama is published again.

The model, the Design stills and the exterior frames of such a root are still the published ones:
the dollhouse and the floor plan show a rebuilt room as it was, under its new name, and a move
projects the new panoramas onto the old walls.
To run the test suite against it, copy `tools/web/tests` (without `node_modules` and `out`) into
the root as well, because `data.test.js` reads the files of the tree it runs from. Run it there with
`TOUR_BASE=http://127.0.0.1:8766`, after `npm install` or with `NODE_PATH` set to a `node_modules`
that holds puppeteer-core.

## Publishers

Run them with the render venv (numpy + Pillow), from the repository root:

```bash
PY=tools/render/.cache/venv/bin/python
$PY tools/web/publish_panos.py tools/render/.cache/panos [--only K0,LC] [--prune]
$PY tools/web/publish_design.py tools/render/.cache/heroes
$PY tools/web/publish_exterior.py tools/render/.cache/exterior [--prune]
```

* **`publish_panos.py`** writes the three levels (8k only from a source at least 8192 px wide; WebP
  quality 84 for 8k, 88 for 4k and 2k), a thumbnail at the sweep's own opening view, and the manifest
  (`widths`, and per sweep `offset`, `levels`, `thumb`). Smaller levels are Lanczos-downsampled with
  the 0/360 seam wrapped; a faint column the renderer leaves at the seam is repaired first. Sweeps
  not in the input keep their entry. Entries of sweeps that left the tour are dropped; their files,
  and any other stray `.webp` in the level folders and `thumbs/`, are deleted only with `--prune`.
  Exit code 1 when a sweep of the tour has no panorama afterwards (`--allow-missing` while a render
  is still running).
* **`publish_design.py`** writes `assets/design/<key>.webp` (1600 px) for the design views that name
  such an image and puts the other stills in `assets/design/extra/`. Exit code 1 when a view's
  picture is missing.
* **`publish_exterior.py`** writes the frames at full and half size and the manifest with each
  frame's orbit position.
* `assets/model/` holds `house.glb` only. `adapt.json` and `collision.json` in `.cache/web/` are
  leftovers of the earlier free-walk page; the page requests neither (a test checks that).

Publish the data last (`build_site_data.py --version <new label>`): the page expects a panorama for
every sweep `tour.json` names.

## Mirror for visitors who cannot reach GitHub Pages

`github.io` is unreliable from mainland China. `deploy_mirror.sh` uploads `index.html` and `assets/` (nothing else)
to a second host:

```bash
tools/web/deploy_mirror.sh --dry-run     # build the upload folder, print file count and size, send nothing
tools/web/deploy_mirror.sh               # upload to https://mckinley-house-tour.netlify.app
```

* **Netlify** (default, in use): needs no domain; sign in once with `npx netlify-cli@17 login`. The site's
  "team login protection", which new free accounts switch on for every site, is off for this site. The free plan
  shows a "Powered by Netlify" badge in the lower right corner; on `*.netlify.app` the page lifts its controls
  clear of it (`main.js` sets `.host-badge`, `tour.css` raises `--bottom`). A `netlify.app` address was reachable
  from most mainland test locations in mid-2026 but can be slow: have someone there try it.
* **Tencent EdgeOne Pages** (`MIRROR_HOST=edgeone`, not set up): needs an API token and a domain name added to the
  project; its own address serves mainland visitors only through preview links that expire after 3 hours.

Run the script after every publish; GitHub Pages stays the address for everyone else.

**Not after the ninth round's publish.** The owner asked for the mirror to stay as it was, to
compare the two versions of the model: `https://mckinley-house-tour.netlify.app` is left on the
seventh round's release (2026-11-21c, the primary suite of the sixth and seventh rounds) on
purpose, while GitHub Pages shows the ninth round (the suite as the architect's Option B draws
it). Do not run `deploy_mirror.sh` until the owner says the comparison is over; from then on the
rule above holds again. (`tools/render/DESIGN.md`, "Ninth round", "Release and mirror".)
The tenth round's publish left the mirror alone as well: it is still on 2026-11-21c.

## Tests

```bash
python3 -m http.server 8765 --bind 127.0.0.1            # in another terminal, from the repository root
cd tools/web/tests
npm install                                             # once: puppeteer-core only
npm test                                                # the whole suite, about 10 minutes
npm run test:quick                                      # tools + data + smoke + rest, 30 s
npm run test:igpu                                       # everything on the integrated GPU
node --test data.test.js                                # the data checks alone, no browser
```

`TOUR_CHROME_ARGS` holds Chrome's GPU flags. The default
(`--use-angle=vulkan --enable-gpu --ignore-gpu-blocklist --enable-features=Vulkan`) uses the discrete
GPU; `--use-angle=gl-egl` (what `test:igpu` sets) uses the integrated one and is the choice while a
render is running. `TOUR_BASE` names another server, `TOUR_OUT` another output directory. What each
file covers, how "the frame equals the panorama" is measured and how to write a test:
`tests/README.md`.

`data.test.js` compares `assets/data`, the panorama manifest, the files on disk and the plan
drawing. It fails while they are out of step, for example after the data tools ran and before the
panoramas of new sweeps are published.

## Engine harness (`dev/`)

The engine's call reference (options, methods, units) is `assets/js/tour/ENGINE.md`; how it works is in the header
comment of `assets/js/tour/engine.js`.

`dev/engine_harness.html` loads `assets/js/tour/engine.js` alone, without the page
(`?demo=inside&sweep=K0`, `?demo=doll`, `?demo=plan`). `dev/run_engine_checks.js` drives it:

```bash
(cd tools/web/tests && npm install)                     # puppeteer-core, once
NODE_PATH=$PWD/tools/web/tests/node_modules node tools/web/dev/run_engine_checks.js --out /tmp/engine-checks \
    [--only rest,blend,pick,doll,plan,fly,overlay,levels,dirty,perf,exterior] [--gpu egl|vulkan|swiftshader]
```

It needs the same server on port 8765 (`--base` names another) and uses the integrated GPU unless
`--gpu vulkan` is given.

The runner compares the resting frame with the panorama file, checks moves for bake or black pixels,
picking against ray casts, the dollhouse and floor plan, the exterior view against its frame files,
and frame times. It writes `report.json` and screenshots, which still have to be looked at.

## Legacy one-offs

`update_copy.py` (the Design texts of the first restyle; reports only, unless `--force`) and
`extract_assets.py` (moved the embedded assets out of the old single-file page) are kept for the
record. Nothing in the pipeline calls them. `sitedata.py --seed git:ed664e0` recreates a missing data
file (for example `primitives.json`) from the last single-file page. `--compare` was the proof that
the move out of `index.html` lost nothing; the data has moved on since, so it no longer matches.
