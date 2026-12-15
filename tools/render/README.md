# 1095 W McKinley tour: render pipeline and site

A Matterport-style tour of the proposed remodel, served as a static site (`index.html` + `assets/`).
The visitor stands on **sweeps**: fixed points where a 360° panorama was path-traced in Blender/Cycles.
At rest the screen shows that panorama itself. A move glides to the next sweep while both
panoramas are projected onto a baked model of the house. The same model, seen from outside, is the
dollhouse and the floor plan; the exterior view orbits the house through path-traced frames.

This folder builds everything the site shows from the measured model of the house:

| Output | Script | Published as |
|---|---|---|
| 52 panoramas, 8192×4096 (50 indoor sweeps, `OP` in the entry recess, still called "Front porch", and `OD` on the rear landing, 66 links. Until the nineteenth round: 52 sweeps, 67 links, `OD` on the rear deck) | `render_panos.py` | `assets/panos/{8k,4k,2k}/<ID>.webp`, `assets/thumbs/`, by `tools/web/publish_panos.py` |
| 10 hero stills (7 used by the page) | `render_heroes.py` | `assets/design/<key>.webp` (landing page, Design sheet), by `tools/web/publish_design.py` |
| 32 exterior orbit frames, 3000×2000 | `render_exterior.py` | `assets/exterior/`, by `tools/web/publish_exterior.py` |
| Baked model (GLB with lightmap atlases) | `bake_web.py` | `assets/model/house.glb`: dollhouse, floor plan, and the surface the panoramas are projected on during a move |
| Tour graph, rooms, dimension schedule, design text, plan drawing | the data tools below | `assets/data/*.json`, `assets/plans/dimension-plan.svg` |

**The twenty-first round (2026-12-15) updates the primary suite in the main tour.** It gives the bathroom and walk-in closet separate entrances from the bedroom. The toilet faces the shower with an open floor between them. The double vanity moved 18 inches toward the toilet, with no divider. The twenty-second round moves it another 12 inches and aligns the bathroom pocket door with the back of the closet. The twenty-third round restores the hinged bedroom entrance D09 to the A2.1 opening, keeps the bathroom and closet entrances in place and gives the hall a 22-inch linen cabinet. The other rooms keep the December 9 layout.

**In the nineteenth round (2026-12-10) the architecture and every dimension followed the
architect's set (sheets A2.0 site / roof plan, A2.1 floor plan, A3.0 elevations), in every
room:** the owner's word was "The PDF everywhere", so the set wins over the owner's earlier
requests wherever it draws something. What it does not draw (finishes, fixtures, lighting,
decor, landscape) is ours and stays. That round built the set of 08 DEC 2026,
`sizes/latestDesign.pdf` (`DESIGN.md`, "Nineteenth round"). **Since the twentieth round
(2026-12-11) the set is its next edition, of 09 DEC 2026, `sizes/lastEdition.pdf`,** which
differs in four places: Bedroom 3's bay, a shower in place of the shared bathroom's tub, a
gable over the front door and a taller transom (`DESIGN.md`, "Twentieth round"). Both rounds
are in "Architect's plan and the owner's changes" below.

Until then the house followed the architect's first plan (`sizes/sizes.pdf`, sheet SKA002) plus
the owner's changes; since the ninth round the primary suite followed the architect's second set,
Option B (`sizes/optionB.pdf`, sheet SKA005), and since the tenth the owner's hand-marked copy of
that sheet (`sizes/newOptionB.jpg`: bedroom, vestibule, walk-in closet, bath with a linen niche;
and the house's three skylights).

Other documents: `DESIGN.md` (design brief, code contract for `bl/`, the decisions of each round),
`bl/MATERIALS.md` (material library), `ASSETS.md` (third-party assets), `tools/web/README.md` (site
data formats, publishers, tests), `tools/web/tests/README.md` (the browser test suite).

## Alternate layout study

**Enter the new primary bath** opens the walk-through at `?sweep=A0`. **Compare layouts** still offers the December 9 model and the earlier alternatives. See [the suite guide](study/README.md) for the measured changes, the incremental tour build and the archived comparisons.

## Repository layout

```
index.html                  markup only; loads assets/css/tour.css and assets/js/tour/main.js. No data.
assets/
  js/tour/                  the page: main, viewer, engine, inside, dollhouse, exterior, ui, dimensions,
                            design, testapi (see "The page")
  css/tour.css
  data/                     tour.json, measurements.json, design.json   (generated: build_site_data.py)
  plans/dimension-plan.svg  Dimensions sheet drawing                    (generated: dimension_plan.py)
  panos/{8k,4k,2k}/, panos/manifest.json, thumbs/                       (publish_panos.py)
  model/house.glb                                                       (bake_web.py)
  exterior/                 orbit frames, half-size copies, manifest    (publish_exterior.py)
  design/, references/      Design sheet images
  vendor/three/             three.js r170
tools/render/               this folder: Blender build, renders, bake, data tools
  data/                     source data: scene, sweeps, measurements, design, hero cameras
  data/concept/             the frozen concept plan the Blender build is written against
  bl/                       Blender modules: shell, zones, warp, revisions, rev19 (the nineteenth round's walls,
                            doors and windows), roof, garage, laundry, skylights, lighting, materials
  .cache/                   everything generated (git-ignored): house.blend, panos/, heroes/, web/,
                            exterior/, logs/, polyhaven/, venv/
tools/web/                  site data helper, publishers, dev harness, tests/
sizes/lastEdition.pdf       the architect's set of 09 DEC 2026 (A2.0, A2.1, A3.0, SKA005): the whole house since
                            the twentieth round
sizes/latestDesign.pdf      the set's edition of 08 DEC 2026 (A2.0, A2.1, A3.0, SKA004): the whole house in the
                            nineteenth round; the newer edition differs from it in four places
sizes/sizes.pdf             the architect's first plan (sheet SKA002, Option A): the house until the eighteenth round
sizes/optionB.pdf           the architect's Option B (six sheets, SKA004 to SKA009): the primary suite, ninth round
sizes/newOptionB.jpg        Option B's plan with the owner's hand marks (tenth round): the suite and three skylights
styles/                     the owner's style images (reference only; never copied into the site)
1095-mckinley-walkthrough-v2.html   an older single-file walkthrough; no tool touches it
```

## Requirements

* **Blender 5.2 LTS.** Cycles uses an NVIDIA GPU through OptiX; the CPU works but is slow. Set
  `BLENDER=/path/to/blender`.
* **Internet on the first build.** CC0 textures, models and the sky HDRI are fetched from Poly Haven
  into `.cache/polyhaven/`.
* **Python 3.** The data tools need only the standard library. Review sheets and the publishers need
  numpy and Pillow: `python3 -m venv tools/render/.cache/venv &&
  tools/render/.cache/venv/bin/pip install numpy pillow`.
* **Node 18.19+ and Google Chrome** for the browser tests.

Commands below are run from the repository root, with `PY=tools/render/.cache/venv/bin/python`.

## Data flow

```
tools/render/.cache/house.blend (the built model)
  │  dump_shell.py              (Blender, read only) -> data/shell.json, the built walls, leaves and foundations,
  │                             and data/room_inventory.json; after every build that changes a wall or a door
  ▼
tools/render/data/concept/{scene,measurements,scene_classification}.json     frozen concept plan
  │  apply_relayout.py          maps it onto the architect's plan (relayout.py)
  ▼
tools/render/data/{scene,measurements,scene_classification}.json
  │  apply_revisions_web.py     the owner's rounds: the change lists of rounds 1 to 18 as text, then the
  │                             nineteenth round (revisions_web_v19.py): the schedule from bl/revision_spec.py,
  │                             the scene's walls and leaves from data/shell.json, the room regions; and the
  │                             twentieth round's change list (the same module, on the same tables)
  │  place_sweeps.py            (Blender, on the built model) writes data/sweeps.json when the model or a seed
  │                             stop changed: place_sweeps.py --keep <the live release's sweeps.json> --max-sweeps 50
  │  apply_sweeps.py            installs data/sweeps.json as the tour (scene.tour.nodes / edges)
  │  extract_scene.py           consistency check; writes nothing
  ▼
tools/web/dimension_plan.py     ->  assets/plans/dimension-plan.svg
tools/web/roof_drawing.py       ->  assets/design/roof.svg   (from bl/roof.py and V19_SKYLIGHTS; nineteenth round)
tools/web/build_site_data.py    ->  assets/data/{tour,measurements,design}.json
```

```bash
# after a build that changed a wall or a door (CPU, a few seconds; the .blend is only read):
$BLENDER -b tools/render/.cache/house.blend -noaudio --python tools/render/dump_shell.py
python3 tools/render/apply_relayout.py
python3 tools/render/apply_revisions_web.py
# model or seed stops changed: place_sweeps.py --keep ... --max-sweeps 50 here ("Add or move sweeps")
python3 tools/render/apply_sweeps.py
python3 tools/render/extract_scene.py            # expect "site data check: ok"
python3 tools/web/dimension_plan.py
python3 tools/web/roof_drawing.py                # the Design sheet's roof drawing; "up to date" unless the roof changed
python3 tools/web/build_site_data.py --version <label>      # after publishing, see "Publish"
```

The roof drawing's generator (`tools/web/roof_drawing.py`, `assets/design/roof.svg`) is a step
of the sequence since the nineteenth round (ported back from the withdrawn eighth round). It
reads the model's numbers only (`bl/roof.py`, `V19_SKYLIGHTS`), so its place in the order does
not matter; `build_site_data.py` comes last because `tour.json` carries the plan drawing's
hash. The nineteenth round's run of the whole sequence on `house_v19.blend`, twice in a row
with the same checksums: 13 rooms, 18 doors, 15 windows, 4 skylights and 9 spaces in the
schedule; 52 stops and 66 links in the tour. The twentieth round's run on `house_v20.blend`,
twice with the same checksums as well, has the same counts: its four changes add and remove
no room, door, window or stop. The twenty-first round moved five stops and added one link. In round 23, the hall route passes through S0 at the new bedroom door. Removing the old T2 to P0 shortcut leaves 52 stops and 66 links.

* Every step is idempotent and writes only when the bytes change; the whole sequence run twice leaves
  the files as they were. All of them read and write through `tools/web/sitedata.py`.
* `apply_relayout.py` **replaces** `scene.json`, `measurements.json` and
  `scene_classification.json` from the concept data, so the next two steps must follow it every
  time. Between them the scene lacks the owner's changes and the sweeps (and the classification
  has the concept's room regions, without the vestibule's region `entry_nook`): do not run the sequence while a render,
  a bake or `place_sweeps.py` is reading `tools/render/data/`.
  To try it without touching the working files, set `SITEDATA_ROOT=<dir>` (see `tools/web/README.md`).
* `data/scene.json` is the full scene: objects, the tour, the audit rows, the revision notes. Object
  indices are stable (`scene_index` in the built model, which `bake_web.py` relies on): tools append
  objects, they never insert. `extract_scene.py` fails when an index shifted.
* `data/sweeps.json` is the source of truth for the tour graph. `place_sweeps.py` writes it from the
  built model (see "Add or move sweeps"); `apply_sweeps.py` only installs it. When the model or a seed stop
  changed, `place_sweeps.py` runs between `apply_revisions_web.py` and `apply_sweeps.py`: it reads
  the seed stops and the door schedule from the data files.
* `data/design.json` is hand-edited (Design sheet text). `apply_relayout.py` does not rebuild it.
  `apply_revisions_web.py` does not write it either; it reports a view that still has words
  of a replaced layout or finish (its list `SUPERSEDED`, which each round brings up to date).
* `data/shell.json` is written by `dump_shell.py` from the built model and never by hand.
  `apply_revisions_web.py` stops when it is missing, and before it writes anything it tests
  1,920 points of the schedules on it (1,926 until the twentieth round, whose bay has a
  shorter front; every door and window of `V19_DOORS` / `V19_WINDOWS` is
  a hole with wall beside, above and below it; every wall of `V19_WALLS` stands), so a shell
  file of another build stops the tool.
* The Blender build does not read `data/scene.json`: it builds on `data/concept/` and carries the
  house onto the architect's plan itself (see "Architect's plan and the owner's changes"). The renders,
  the bake and the publishers read the sweeps from `data/scene.json`.

## Production run

```bash
export BLENDER=/path/to/blender
tools/render/final_run.sh                 # 8192 px panoramas, 192 samples
SKIP="build probe smooth" tools/render/final_run.sh        # resume a run that stopped in the panoramas
```

`final_run.sh [width=8192] [samples=192]` runs the stages in order and stops at the first one that
fails (exit code, a Python traceback, or `FAILED` in the build log). It does not publish.

| Stage | What it does | Output in `.cache/` | Time on an RTX 5090 |
|---|---|---|---|
| `build` | `build_scene.py --zones all --strict` (ends with the sky check, see "How the look is controlled") | `house.blend` | about 1 min |
| `probe` | automatic exposure and white balance of every sweep, no panorama | `panos_probe/render_meta.json` | 125 s for 52 sweeps |
| `smooth` | `smooth_exposure.py` relaxes those values along the tour graph | `panos/pins.json` | 2 s |
| `panos` | `render_panos.py --pins --skip-existing` | `panos/<ID>.png`, `panos/render_meta.json` | about 3.2 min per sweep (2.6 to 3.9): 2 h 18 min for 43, so about 2 h 46 min for today's 52 |
| `heroes` | `render_heroes.py`, 2400 px, 1024 samples | `heroes/<key>.png` | about 16 min |
| `bake` | `bake_web.py --detail 2` | `web/house.glb`, `web/house.summary.json` | about 13 min |
| `adapt` | `adapt_web.py` | `web/adapt.json` | seconds |
| `exterior` | `render_exterior.py`, 3000 px, 512 samples | `exterior/` | about 18 min |

(Times: the fourth round's run of all 43 sweeps, 2026-11-19, 185 min from the panoramas to the
exterior frames. The fifth and the sixth round each rendered 32 sweeps again, see "Re-render a
subset"; the fifth took 131 min with the hero stills and the bake. The seventh round's run is a
full one with fresh pins, see "Render everything again". The ninth round's render list is 25 of
the 52 sweeps and one glimpse, the tenth's 42 that see a change and 6 that hardly do, see
"Re-render a subset".) A panorama PNG is 8-bit RGB, about
33 MB. While one renders, the card shows about 13.5 GB in use.

* **Environment:** `SKIP` (stage names to skip), `NODES` (comma list of sweeps for the probe and
  panorama stages; default all), `PANO_ARGS`, `SMOOTH_ARGS`, `BAKE_DETAIL` (default 2), `BAKE_ARGS`,
  `TG_CACHE` (output directory instead of `.cache/`).
* **Logs:** `.cache/logs/final_run.log` (timestamps, one line per sweep) and `.cache/logs/<stage>.log`
  (full output of a stage).
* **Resume:** the panorama stage skips a sweep whose PNG exists with the same width, samples, pins and
  scene file. An image is rendered to `_part_<ID>.png` and renamed when complete, so an `<ID>.png` is
  always a finished render. The scene file is compared by name and modification time: after a rebuild
  (or a `cp` onto `house.blend`) every panorama counts as stale.
* **Which build:** the sweeps in `data/sweeps.json` were placed on one particular build (the file's
  `generated_from`). If the build stage changes the model, re-run `place_sweeps.py` before rendering
  (with `--keep` when only part of the house changed). To render a build you already have, copy it
  to `.cache/house.blend` and add `build` to `SKIP`. (The twentieth round's build is
  `.cache/house_v20.blend`, and `.cache/house.blend` is a copy of it. The nineteenth round's
  build is `.cache/house_v19.blend`, the live release's until the twentieth round is
  published. `house_v19_r0.blend` is the
  same build before two baseboard ends at the primary bedroom's sliding door were set back
  (`skirting_ends`): the stills, the bake, the exterior frames and 49 of the 52 panoramas were
  rendered from it, and none of them sees those two ends. `house_v18.blend` is the eighteenth
  round's.)
* **Outdoor sweeps:** `OD` and `OP` get their white balance pinned by hand between `smooth` and
  `panos`. A run straight through renders them with the probe's balance (13999 K on the deck):
  for a release, run the stages as in "Render everything again".
* **GPU jobs** go through `tools/render/gpu.sh`, a machine-wide lock, so two jobs never share the card.
* **Alignment:** `render_panos.py` places each equirectangular camera at the sweep's `p` (eye height
  included) with yaw 0 = −z, which is what the page's projection assumes.
* `web/adapt.json` (the `adapt` stage) and `web/collision.json` (the bake) are leftovers of the
  earlier free-walk page. The page reads neither and they are not published.

## Publish

```bash
PY=tools/render/.cache/venv/bin/python
$PY tools/web/publish_panos.py tools/render/.cache/panos --prune    # assets/panos/{8k,4k,2k}, thumbs, manifest
$PY tools/web/publish_design.py tools/render/.cache/heroes          # assets/design/<key>.webp
cp tools/render/.cache/web/house.glb assets/model/                  # the baked model
$PY tools/web/publish_exterior.py tools/render/.cache/exterior      # assets/exterior/
python3 tools/web/build_site_data.py --version <YYYY-MM-DDx>        # assets/data/*.json, ?v= in index.html
```

* `build_site_data.py` comes last: it publishes the tour graph, and the page expects a panorama for
  every sweep it names.
* Use a new `--version` label for every publish. The model, the data files, the Design images and the
  modules are fetched with `?v=<label>`; panoramas and exterior frames carry the content hash of their
  own manifest.
* `--prune` deletes the files of sweeps that left the tour and every other `.webp` in
  `assets/panos/{8k,4k,2k}` and `assets/thumbs` that the manifest does not list.
* What each publisher writes, its options and exit codes: `tools/web/README.md`.
* Never commit third-party images (listing photos, the `styles/` images) into the site.

## Verify

1. **Build log** (`.cache/logs/build.log` in a production run). No `FAILED` on the `revisions:`
   line (36 steps since the nineteenth round; the ten steps of earlier rounds named in
   `revisions.SWITCHED_OFF` are not run); the `warp:` line has no `overflow` entry since the
   nineteenth round (until the eighteenth it had one known entry, `front bath + closets`); the line
   `[lighting] sky check: ...` ends in `(ok, tolerance 5)`. Then
   `python3 tools/render/apply_revisions_web.py --check-grids <build log>` (writes nothing; exit 1
   when the window grids of the Dimensions sheet's texts are not the built ones).
2. **Shell.** `$BLENDER -b tools/render/.cache/house.blend --python tools/render/check_holes.py`
   ray-casts ceilings, floors and floor seams and checks every baseboard for a wall behind it.
   Since the nineteenth round it prints a `scan:` line and `no holes`, and it knows the levels
   and ceilings that are not the house's 0 and 8 ft (`V19_FLOORS`, `V19_CEILINGS`: the garage
   floor and its step, the porch slab, the foyer's 10 ft ceiling, Bedroom 3's vault, the bay);
   run it on a `--zones all` build, or the porch slab is reported missing. (Until the
   eighteenth round one known line printed: `ceiling 5307 Coordinated entry rear gable ...`.)
   Its grid is 0.2 ft: a thinner gap passes (the fourth round found a 0.03 ft one along a ceiling
   edge only by a finer scan). It also cannot see two slabs that lie in one plane (they render as a
   dark band) or a bare strip of floor under a baseboard; the fifth round found both in renders.
   So look at renders of every new wall, floor and ceiling joint (`DESIGN.md`, "Fifth round", lists
   the finer scans).
3. **Renders.** Look at them: `review.sh` contact sheets before a long run, the panoramas after it
   (`pano_views.py` cuts ordinary views out of one).
4. **Data.** `python3 tools/render/extract_scene.py`, `python3 tools/web/dimension_plan.py --check`
   and `python3 tools/web/build_site_data.py --check` (exit 1 = `assets/data` is out of date).
5. **The site.** Serve the repository root and run the browser suite:

   ```bash
   python3 -m http.server 8765 --bind 127.0.0.1          # in another terminal, from the repository root
   cd tools/web/tests && npm install && npm test         # the whole suite, about 10 minutes
   ```

   It drives the page in headless Chrome like a visitor and holds it to its contract: at rest the
   frame equals the published panorama (PSNR ≥ 40 dB), a hop takes at most 1.2 s, every sweep is
   reached by ring clicks, no console errors, texture memory within budget, phone layout.
   `data.test.js` (no browser) checks the published data, panoramas and plan against each other: run
   it after every data or publish step. It fails while `assets/data`, the plan drawing and
   `tools/render/data` are out of step, which is the normal state between a data change and the
   publish.

   Chrome's GPU flags come from `TOUR_CHROME_ARGS`. The default
   (`--use-angle=vulkan --enable-gpu --ignore-gpu-blocklist --enable-features=Vulkan`) uses the
   discrete GPU. While a render owns it, run `npm run test:igpu` (`--use-angle=gl-egl`, the
   integrated GPU). Details and the other variables: `tools/web/tests/README.md`.

## Common jobs

### Change a room's design

1. Edit the zone module(s), `bl/zones/<zone>*.py` (rules in `DESIGN.md`). **Since the nineteenth
   round most rooms are written in plan feet**: a number in the code is the number in the built
   model, with no map and no inverse.
   * Built after the warp: the primary suite (`primary_suite.py`: bedroom, vestibule, walk-in
     closet), the primary bath (`baths_primary.py`), the whole Bedroom 3 bathroom
     (`baths_suite3.py`), the foyer (`hall_entry_garage_foyer.py`) and the laundry closet
     (`bl/laundry.py`). Their steps are `suite_fit_out`, `primary_bath_fit_out`,
     `bedroom3_bath_fit_out` and `laundry_fit_out` in `bl/revisions.py`.
   * Built with the zones, under a root Empty that the warp skips: the living room
     (`living.py`, `TG living root`, since the seventh round), Bedrooms 2, 3 and 4 with their
     closets (`bedrooms.py`: `TG bedroom 2 root`, `TG bedroom 3 root`, `TG bedroom 3 closet
     root`, `TG bedroom 4 root`) and the shared bath's basin corner and, since the twentieth
     round, its shower (`baths_shared.py`, `TG shared bath root`). A new piece must hang under
     its room's root.
   * The kitchen (`kitchen_dining_kitchen.py`, `_window.py`, `_kitchen_decor.py`, the lights and
     the runner) is written in plan feet too; `kitchen_dining.build()` carries what they built
     back onto the concept plan (`kitchen_dining_geo.plan_to_concept`), so that the warp returns
     every piece to its number.
   * Still in **concept-plan** feet, carried by `bl/warp.py`: the dining set
     (`kitchen_dining_dining.py`, `_decor.py`), the halls, the rest of the shared bath and most
     of the garage's fit-out (its water heater, switch, cable and hose are placed after the
     warp by `bl/garage.py`). The exterior zone is on the site plan and is not warped.

   The warp's name rules (fitted or loose) do not touch pieces in plan feet; the bake's name
   rules still do. Walls, doors, windows, skylights and the roof are not zone code: they are
   built after the warp by `bl/rev19/`, `bl/roof.py`, `bl/garage.py` and the suite's steps, from
   `bl/revision_spec.py` (`V19_ROOMS`, `V19_WALLS`, `V19_DOORS`, `V19_WINDOWS`,
   `V19_SKYLIGHTS`, and the rooms' own `V19_BATH_*`, `V19_SUITE_*`, `V19_BED3_BATH_*`,
   `V19_LAUNDRY_*`, `V19_FOYER_*`), which the zones read too. The constants of earlier rounds
   are all still there; many no longer describe what is built (`BATH_*` of the eighteenth
   round, `BED3_BATH_*`, `LAUNDRY_*`, `FOYER_SKY`). See "Architect's plan and the owner's
   changes".
2. Preview: `tools/render/dev_preview.sh kitchen_dining K0,D0,H2` builds only that zone and writes
   `.cache/dev_kitchen_dining/K0_sheet.png` (four 90° views) for each sweep named. The revisions
   run in every build, so `dev_preview.sh primary_suite P0,S0,C0` and `dev_preview.sh baths A0,S1`
   show those rooms fitted out; a fit-out whose zone was not asked for is skipped (the suite's
   walls, doors and windows are built all the same).
3. Full build (about a minute), then steps 1 and 2 of "Verify":

   ```bash
   $BLENDER -b --factory-startup -noaudio --python tools/render/build_scene.py -- \
       --zones all --strict --out tools/render/.cache/house.blend
   ```
4. If furniture moved or the walkable floor changed, place the sweeps again, keeping the layout
   (next job, `--keep`).
5. Re-render what sees the change ("Re-render a subset"), publish, run the tests.
6. Update the room's text in `tools/render/data/design.json` if it describes what changed.

### Add or move sweeps

`place_sweeps.py` ray-casts the built model (CPU only) and decides where the camera may rest. It keeps
the 19 seed stops (`SEEDS`: `E0 H1 H2 H3 B3 B4 K0 D0 L0 L1 L2 P0 S0 C0 A0 B2 A1 G0 A3`; `C3` was the
twentieth until the nineteenth round), keeps an old approach stop only where it joins the graph, puts
a sweep in every doorway that has none within 3 ft, fills the remaining reachable floor (≥ 1.2 ft
clearance, ≥ 4 ft between sweeps that see each other, at most 4 in the garage, no second sweep in a
bathroom that has one), and adds `LC` in the foyer, facing the laundry closet and looking 14° down at
the stacked units, and the outdoor sweeps `OP` (the porch slab of the entry recess) and `OD` (the
rear landing outside the living room's door) when their doors stand open. Two stops of the primary
suite have a rule of their own (ninth round; the closet's rewritten in the tenth): the walk-in
closet's `C0` stands one step inside the closet's one door (`WALKIN`), and `S1` is the stop just
inside the primary bath's door (`BATH_DOOR`); both are described below. It writes `links` (straight
lines a person can walk) and `visible` (line of sight, through clear glass). The result is
deterministic and ids are stable; the rules are in `DESIGN.md`.

On the nineteenth round's model (`house_v19.blend`): **52 sweeps (50 indoor, `OP`, `OD`), 66 links**,
one component, 16 hops across, links 2.7 to 10.4 ft; the twentieth round's model (`house_v20.blend`)
keeps every one of them where it stands. The ids `C3`, `L8` and `L9` are gone with the nineteenth
round (`GONE`, `RETIRED`), `K5`, `LA` and `X1` are new. From the seventh round to the eighteenth the
tour had 52 sweeps and 67 links; the old ids `T1 T3 T4 T6 P1 L5` went earlier.

What the nineteenth round changed in the tool (every number is read from the `V19_*` tables of
`bl/revision_spec.py`; no constant of an earlier round is read any more):

* **Floors at four levels** (`LEVELS`, `STEPS`, `level()`, `walk_levels()`, `on_level()`; from
  `V19_FLOORS`): the house floor is y 0, the garage floor 11 in lower, the porch slab of the entry
  recess 5 in, the two rear landings 7 in. Every height of a ray counts from the level of its place,
  a sweep's eye is 5.0853 ft above the level it stands on (`level` and `p[1]` in `sweeps.json`: 4.168
  in the garage, 4.668 on the porch slab, 4.502 on the landing), and a link between two levels
  slopes. The step at the door between the foyer and the garage is furniture for a sweep and floor
  for a walking line.
* **A link clears walls and open leaves by half a foot**: `WALK_OFFSETS` is (-0.5, 0, +0.5) ft (it
  was 0.45).
* **Stops set by hand** (`PLACED`: id, place and reason; 17 entries): the middle of a doorway beside
  an open leaf (`Y0`, `Z0`), the foyer's `H1` and the hall's `H2`, the stops beside the new
  furniture (`L3`, `L4`, `L7`, `LA`, `Y1`, `Y2`, `Y3`, `P4`, `S0`), and the four stops that stand
  2 ft or more square in front of the face of an open leaf since the round's check (`E0` 2.02 ft,
  `B2` 2.09, `A3` 2.08, `S1` 2.04). A placed stop goes to its place while the model leaves it 0.9 ft
  of clearance, whether the kept layout had it elsewhere or not at all; where the place is not
  free the usual rules decide, with a note. `C0` (1.36 ft from its leaf) and `A1` (1.22 ft) are
  left where they stand: the 6'-0" x 5'-0" closet and the 5'-0" wide bathroom have no better place.
* **Stops a round takes out** (`GONE`: `C3`, `L8`, `L9`, each with its reason) are passed over in a
  kept layout, and no new sweep takes one of their ids (`RETIRED`).
* **`LC`** stands at `LAUNDRY['at']`, (18.0, 28.9): 2.555 ft in front of the door wall's foyer face
  and 0.155 ft north of the opening's north jamb. The closet has one leaf, hung on the south jamb and
  staged open at 45 degrees, which hides the units from straight in front of the door; from that
  place rays reach the pair's front from z 29.17 to 31.32 of its 29.12 .. 31.37. (Until the
  eighteenth round: 4 ft in front of the door wall, on the opening's axis.)
* **`OD`** is "Rear landing" (the model has the architect's landing there, 4'-6" x 3'-0", not a
  deck; the id and the room key `deck` stay) and stands at the place `OUTDOOR` gives it,
  (25.19, -1.70), on the rear door's axis; `OP` at (18.90, 50.00) on the slab of the entry recess.
* `REGIONS` counts the two reach-in closets behind sliding panels (`bed2_closet`, `suite3_wic`) as
  covered by their rooms, and `FILL_ONE` keeps the fill out of a bathroom that has a sweep.

```bash
$BLENDER -b tools/render/.cache/house.blend -noaudio --python tools/render/place_sweeps.py -- \
    --keep tools/render/data/sweeps.json \
    --out tools/render/data/sweeps.json --overlay tools/render/.cache/sweeps_overlay.png      # CPU, about 80 s
python3 tools/render/apply_sweeps.py --check        # validate only
python3 tools/render/apply_sweeps.py                # install into data/scene.json
python3 tools/render/extract_scene.py && python3 tools/web/dimension_plan.py
```

* Look at `sweeps_overlay.png` and the `[sweeps] note:` lines before installing. Exit status 2 means
  the graph is not connected and nothing was written.
* Add `--max-sweeps 50` to keep the tour at its 52 stops (`sweeps.json` records the option in
  `params`). Since the seventeenth round the reason is the primary bath's walk-in shower: it has
  no door, so its mosaic floor is floor a visitor can reach, 6.5 ft from `S1`, and without the
  option the fill puts a 53rd stop, `A2` at (8.0, 27.0), inside the shower and links it to
  `S1`. **Reject a run that reports `new A2`**, or `new A4`: with `A0` left where it stood the
  fill added a second stop at (1.75, 24.25), in front of the toilet. (Run again without the
  option on the eighteenth round's `house_v18.blend`: `new A2` at the same place.) From the
  twelfth round to
  the sixteenth the option kept the fill off the open floor before the shower door of that
  layout, 4.04 ft from `A0`. Nineteenth round: the shower has a glass door again and the fill
  adds no stop to a bathroom that has one (`FILL_ONE`); the option stays, and the fill's three
  new stops are `K5`, `LA` and `X1`. **Reject a run that adds a stop in the primary bath.**
* **`--keep SWEEPS.json` keeps an installed layout** (normally the file the run overwrites; the tool
  writes the kept file's base name into `sweeps.json`, so name it `sweeps.json` to get the same bytes
  again), so that
  the panoramas of the untouched rooms stay valid after a change to part of the model. Every sweep
  of that file stays exactly where it is, with its id, yaw and pitch, while the new model
  leaves it at least 0.9 ft of clearance (`--keep-clear`). A seed the scene file has moved since
  (`NODE_MOVES`) follows the scene; a sweep that lost its place is nudged by up to 1.5 ft or
  dropped, with a note; `LC` follows the closet. A label follows the scene file too: a renamed
  seed takes its new name, and with it the kept sweeps that carried its old one. The usual rules
  then add sweeps only on floor the kept ones leave uncovered, with ids the kept file never used,
  and `links` / `visible` are computed afresh. The file's `"keep"` block (printed by
  `apply_sweeps.py`) lists the unchanged, moved, new, removed and renamed ids. Sixth round: 43
  unchanged; `C0` and `S1` moved; `P2 P3 P4 P5` new, on the floor the bed left uncovered when it
  moved to the west wall; none removed; `S0`, `S1` ("Primary vestibule") and `C0` ("Walk-in
  closet") renamed. Seventh round: 48 unchanged, none moved; `L5` removed (it stood where the
  sofa is now, with no free floor within 1.5 ft); `L6 L7 L8 L9` new in the living room. Ninth
  round (the primary suite on Option B, placed on `house_v8.blend`): 48 unchanged; `S0`, `C0`,
  `S1` and `A0` moved (1.63, 2.06, 2.02 and 2.64 ft); none new and none removed, so the tour
  keeps its 52 ids and `publish_panos.py` needs no `--prune`. `S0` and `A0` are seeds the
  scene moved (`NODE_MOVES`, below); `C0` and `S1` follow the two rules of the next bullets.
  Against the seventh round's graph one link changed: `S0`-`S1` went, `C0`-`S1` came. Tenth
  round (the suite planned again, placed on `house_v9i.blend`): again 48 unchanged; `S0`, `C0`,
  `S1` and `A0` moved (0.90, 2.80, 2.00 and 2.14 ft); none new, none removed, no `--prune`.
  One link changed back: `C0`-`S1` went, `S0`-`S1` came. A second run on its own result keeps
  all 52. Fourteenth round (the closet's door in its north wall, placed on
  `house_v14.blend` against the twelfth round's layout): 51 unchanged; `C0` moved 1.03 ft to
  (4.25, 14.5); one link changed: `S0`-`C0` went, `P4`-`C0` came. Fifteenth round (the primary
  bath's vanity unit rebuilt in the same rectangle, placed on `house_v15.blend` against the
  fourteenth round's layout): all 52 unchanged, no link changed. Sixteenth round (the Bedroom 3
  bathroom re-arranged and its door 2'-6" wide, placed on `house_v16.blend` against the
  fifteenth round's layout): 51 where they were; **`Y1` moved 0.56 ft, from (7.00, 43.75) to
  (6.50, 44.00), by hand in the kept file**; none new, none removed, no link and no `visible`
  pair changed. Why by hand: the door's east jamb stands 6 7/8 in further west, and the
  straight line from the bathroom's `A3` (4.5, 41.0) to `Y1` at its old place passes the jamb's
  corner at 0.19 ft, where the walk rule asks 0.45 ft a side. Left alone the tool keeps `Y1`,
  drops that link and joins the bathroom with a 53rd stop, `Y4` at (4.00, 44.00), in the strip
  between the bed's head and the bathroom wall, from which 46 % of the toilet's width is in
  plain view: the very thing the round was made to end. `Y1` is a bridge stop, not a seed, so
  `NODE_MOVES` does not reach it; its `p` was set to [6.5, 5.0853, 44.0] in the copy of
  `sweeps.json` given to `--keep` ("Move a stop that is not a seed", below), and the tool kept
  it there: clearance 1.56 ft, straight walks to `A3` and to `B3`, nothing of the toilet in
  view. The file's `"keep"` block therefore counts `Y1` among the 52 unchanged (it compares
  with the copy it was given). **Do not move `Y1` back, and reject a run that reports
  `new Y4`.** Seventeenth round (the primary bath laid out again, placed on `house_v17.blend`
  against the sixteenth round's layout): 51 unchanged; **`A0` moved 2.80 ft, from (4.75, 23.0)
  to (2.0, 23.5)**, as a seed the scene moved (`NODE_MOVES`, below); none new, none removed,
  no link changed (`S0`-`S1` and `S1`-`A0` as before). One `visible` pair went, `A0`-`S0`:
  from the window end `A0` does not see through the door. Where `A0` stood, the north end of
  the tub is 0.59 ft away; left alone the tool moves it to (6.0, 22.25). `S1` stays, and its
  clearance reads 1.60 ft (1.38 before: the vanity's end stood 1.5 ft south of it).
  Eighteenth round (nine small refinements of the primary bath, placed on `house_v18.blend`
  against the seventeenth round's layout): all 52 unchanged, none moved, none new, none
  removed, no link and no `visible` pair changed. `A0`'s clearance reads 1.41 ft (1.74
  before): the nearer of the two towels on the new rail under the window.
  **Nineteenth round** (the whole house on the architect's set, placed on `house_v19.blend`
  against the eighteenth round's layout, the live release's `sweeps.json`): 25 unchanged in
  plan (`H3 B3 K0 D0 L0 P0 C0 T2 A1 GA D1 G1 G2 G3 H0 H4 K1 K2 K3 K4 L6 P2 P3 P5 X0`; `G1`,
  `G2` and `G3` stand 11 in lower); 24 moved (`E0` 1.00 ft, `H1` 1.76, `H2` 1.04, `B4` 2.93,
  `L2` 3.00, `L1` 2.27, `S0` 1.03, `A0` 3.64, `B2` 0.50, `G0` 4.66, `A3` 1.61, `L3` 2.15,
  `L4` 1.61, `L7` 0.47, `LC` 1.90, `P4` 0.56, `S1` 1.21, `Y0` 0.53, `Y1` 1.39, `Y2` 1.45,
  `Y3` 2.50, `Z0` 0.15, `OD` 0.50, `OP` 1.99); new `K5` (the west end of the island), `LA`
  (the television's side of the living room) and `X1` (Bedroom 2's window corner); removed
  `C3` (Bedroom 3's closet is a reach-in closet), `L8` (the dining table stands there) and
  `L9` (the corner behind the armchair), so `publish_panos.py` needs `--prune`. Links: 13
  went (`C3-Y0`, six of `L8`, two of `L9`, `G0-GA`, `L0-L2`, `D1-K2`, `LC-Z0`) and 12 came
  (`G0-H1` through the door to the garage and over the step, `B2-X1`, `D0-K5`, `H0-K5`,
  `H2-K5`, `H4-K5`, `K4-K5`, `H4-K4`, `L1-L4`, `L4-LA`, `L7-LA`, `Y0-Y2`): 66. The walk from
  the porch to the hall is `OP - E0 - GA - H1 - LC - H2`; `H1 - H2` is no link because `LC`
  stands on that line. Every panorama is rendered again all the same: no room is as it was.
  The kept file is the LIVE release's, not the file the run overwrites: a run that keeps its
  own result reports 52 unchanged and changes nothing.
  **Twentieth round** (Bedroom 3's bay over the room's whole street end, a walk-in shower in
  the shared bath, a gable over the front door, a taller transom; placed on `house_v20.blend`
  against the live release's `sweeps.json`): all 52 unchanged, none moved, none new, none
  removed; 66 links, one component, and no link and no `visible` pair changed. Every
  clearance reads as before: the nearest thing to Bedroom 3's `Y2` is still the window seat's
  front, which stands on the same line, and the shared bath's `A1` stands 2.2 ft north of the
  shower's front line.
* **The walk-in closet's stop `C0` stands one step inside the closet's door** (`WALKIN`,
  `walkin_point`, `walkin_in`, `walkin_off`, `place_walkin`). Since the tenth round the closet
  has one door and is no longer the way into the bath; since the fourteenth round that pocket
  door is in the closet's north wall, the bedroom's south wall, and one walks in from the
  bedroom (it was at the north end of the east wall, from the vestibule). The tool reads the
  door's wall, axis and opening from the spec (`SUITE_CLOSET_DOOR_WALL`, `_AXIS`, `_SPAN`;
  `SUITE_CLOSET_DOOR_Z` is the wall's two faces now). A place serves when a body walks straight from it to the point 1 ft
  outside the door, on the axis of the door's clear passage (the opening less the strike liner
  and the 0.30 ft of leaf that shows, read from `bl/revision_spec.py`), and, 1.1 ft wide,
  straight to a stop outside the closet. When `C0`'s place does not serve or has lost its
  clearance, it goes to the serving cell nearest the point 1 ft inside the door wall on that
  axis, cells with 1.5 ft of clearance first, then 1.2, then 0.9: (4.25, 14.5), with 1.10 ft
  to the drawer tower on the east wall, on a straight line to `P4` at the bed's south side
  (the cells with more clearance stand west of the axis, where the open leaf's nose is in a
  body's way to `P4`). The rule
  also fires in a kept layout (the tenth round's (5.25, 14.75) is 0.10 ft from the tower
  now); a second run keeps `C0`. (Ninth round: the closet had two pocket doors and was the
  way into the bath, and `C0` stood where the two door passages crossed.)
  Nineteenth round: the door is a hinged leaf on the east jamb that stands open inside the
  closet, square to the wall (`V19_DOORS['D18']`; the closet is `V19_SUITE_CLOSET_CLEAR`,
  6'-0" x 5'-0", and the drawer tower is gone). The clear passage is the cut less the jamb
  liners and the open leaf at the hinge jamb. `C0` stays at (4.25, 14.5): 1.30 ft from the
  door's west jamb and 1.36 ft square in front of the leaf's face. No place in the closet
  stands 2 ft from the leaf with 1.2 ft of clearance and a free walk out to `P4`.
* **The stop just inside the primary bath's door is `S1`** (`BATH_DOOR`, `place_bath_door`):
  the cell nearest the point 1.5 ft into the room on the axis of the door's clear passage that
  has 1.5 ft of clearance and a walkable line to a sweep on each side of the door, (8.25, 20.5)
  since the tenth round: the door is the hinged door from the vestibule in the bath's north
  wall, and the passage is its opening less the liners and, at the hinge jamb, the open leaf's
  thickness. From the sixth round until the ninth `S1` was the stop in front of the bath's
  door, in the vestibule; since the ninth it stands inside the bath and has the bath's label
  and room. A kept `S1` that still stands free stays; a layout without `S1` gets it.
  Nineteenth round: the door hangs on the east jamb and its leaf stands open inside the bath,
  along the linen cabinet (`V19_DOORS['D08']`). The rule's own place is (7.75, 20.5), on the
  axis of the clear passage and 1.44 ft square in front of the leaf's face, so `S1` is set
  by hand (`PLACED`) at (7.15, 21.0): 2.04 ft from the leaf, 1.33 ft from the vanity, and the
  walk from the vestibule's `S0` passes the door's west jamb at 0.60 ft.
* **Opening views chosen by eye** are in `OPENING` in `apply_sweeps.py` and override the automatic
  or kept yaw and pitch at every install: `G0`, `H2`; since the sixth round `P5` (the bed
  between the two windows) and `A3` (the taller shower window); since the seventh `L7` (the
  sofa wall), `L8` (the television on the left, the rear glass, the sofa on the right) and
  `D0` (across the dining table at the refrigerator and the microwave); since the ninth, with
  the tenth round's angles, `S0` (yaw −8°, pitch −4°: the bedroom through the vestibule's
  opening), `C0` (since the fourteenth round −150°, −8°: the hanging on the south and west
  walls as one walks in from the bedroom, the door behind the camera), `S1` (since the seventeenth
  round −172°, −10°, which is yaw 188°: the open walk-in shower straight ahead, its back wall
  on the middle third of the picture, the tub and the toilet to its right, the robe hooks on
  the left wall; from the twelfth round to the sixteenth −146°) and `A0` (since the seventeenth
  round 25°, −5°, from its place by the window: the vanity wall in perspective with both
  mirrors, the lamps and the beam on the stacked stone, then the door and the linen niche;
  from the twelfth round to the sixteenth 108°, −13°). A card of the
  highlight reel opens its sweep at this view and its thumbnail shows it, so the views of the
  reel's "Living room" and "Open living area" cards are in this table too (`HIGHLIGHTS` in
  `apply_revisions_web.py` names `L7` for the living room since the nineteenth round, `L8`
  from the seventh to the eighteenth, `L0` before), and `A0` is the reel's "Primary bathroom"
  card and what the Dimensions and Design sheets open for the bath.
  **Nineteenth round: 29 entries**, each with its reason above the table and each looked at
  on a still of the built model. Those of the sentences above that changed: `L7` (50°, −4°:
  the reel's "Living room" card, the two rear lites, the armchair, the sofa and the high
  window, 24° off the middle of the rear lites; the seventh round's rule for that card is the
  rear glass within 30°), `D0` (−172°, −3°: the reel's "Open living area" card, the kitchen's
  tall wall at its hall end with the refrigerator beside the microwave, the seventh round's
  rule), `S1` (−146°, −10°: the vanity's end at the left, the towels and the shower ahead,
  the tub under the window at the right), `A0` (108°, −13°: the vanity wall with both mirrors
  on the stacked stone), `C0` (−150°, −8° as before). New: the foyer's `H1` and `GA` look at
  the front door (180°), the doorway stops `Y0` (−120°) and `Z0` (−65°) are turned off their
  rooms' open leaves, `OD` (75°, 0°) looks along the house's rear face into the garden and not
  at its own door frame 2 ft away. `L8` is gone.
  **Twentieth round: no entry changes.** The views that see one of that round's changes were
  looked at again on test panoramas of the build: `A1` (−125°, −12°) shows the walk-in shower
  behind its glass panel where the tub stood, `Y0` and `Y1` the bay with its three windows
  and the seat over the room's whole width, `GA` and `H1` the front door under the taller
  transom.
* **Without `--keep`** the whole tour is laid out afresh from the seeds: fill sweeps may land
  elsewhere, and then every panorama has to be rendered again.
* **More or fewer sweeps** (a fresh layout): `--min-sep` (default 4.0 ft between sweeps that see each
  other; on the fourth-round model 3.75 gave 45 sweeps and 3.5 gave 50), `--garage-max`,
  `--max-sweeps`, `--outdoor both|each|off`, `--laundry auto|on|off`.
* **Move one of the 19 seed stops:** add it to `NODE_MOVES` in `apply_revisions_web.py`, run
  `apply_relayout.py` and `apply_revisions_web.py`, then `place_sweeps.py`, then the sequence from
  `apply_sweeps.py` on. The placement keeps a seed where the scene has it (and nudges it only when it
  has less than 1.2 ft of clearance), so the old `sweeps.json` must not be installed in between.
  The look point travels with the seed, so it keeps its authored view. The nineteenth round's
  fourteen entries, each with its reason above the table: `K0` (27.6, 26.9), `S0` (9.0, 15.75),
  `A0` (5.5, 24.5: between the vanity and the shower; the seventeenth round's (2.0, 23.5) is
  inside the tub), `L2` (23.97, 14.14), `L1` (31.0, 4.4), `E0` (18.25, 44.25), `H1` (17.7, 34.4),
  `H2` (17.65, 27.04), `B4` (12.2, 34.0), `A3` (5.9, 40.2), `G0` (24.38, 33.3: on the garage
  floor), `B3` (10.571, 44.208), `GA` (19.021, 38.102), `B2` (14.25, 10.3). Three of these seeds
  stand elsewhere in the tour, at the places `PLACED` in `place_sweeps.py` gives them, which win:
  `H1` (18.331, 33.218), `H2` (17.65, 26.0) and `S0` (8.0, 16.0). `E0`, `B2` and `A3` have the
  same place in both tables. The seed `C3` is taken out of the scene (`NODES_GONE`). `C0` and
  `S1` need no entry: their rules are above.
* **By hand:** `data/sweeps.json` can be edited (degrees; links must be listed on both ends) and
  `apply_sweeps.py` refuses a broken graph, but the next `place_sweeps.py` run regenerates the file.
  A lasting rule belongs in `place_sweeps.py`.
* **Move a stop that is not a seed** (the sixteenth round's `Y1`): copy the installed
  `sweeps.json` (the copy keeps the base name `sweeps.json`, which `params.keep` records), set
  the stop's `p` there and give that copy to `--keep`. The tool keeps a stop where the kept
  file has it while the model leaves it 0.9 ft of clearance, and computes `links` and
  `visible` afresh. Then compare the result with the installed file: among the sweeps only that
  stop's place and clearance may differ (`generated_from`, the kept layout's name and `stats`
  follow the model and the move), and the links must be the ones wanted. The move stays in
  later rounds because they keep the installed file; the `"keep"` block does not show it.
* A sweep that is new or has moved needs a panorama, and so does every sweep that sees a changed
  part of the model ("Re-render a subset"); a removed one is dropped from the site by
  `publish_panos.py --prune`. Ids named by `measurements.json`, `design.json` or the highlight reel
  must survive: `apply_sweeps.py` and `extract_scene.py` warn when one is gone.

### Add an owner's revision

A plan change has three records that must agree:

1. `bl/revision_spec.py`: the numbers (pure Python, no `bpy`), on the architect's plan.
2. `bl/revisions.py`: the Blender geometry. Add a function and put it in the list of
   `steps()` before `floor_gaps` and `skirting_trim`. (Since the nineteenth round the walls,
   holes, ceilings, doors, window units and baseboards of every room but the primary suite are
   in `bl/rev19/<area>.py`, in the four functions `walls`, `ceilings`, `units`, `baseboards`
   that `steps()` calls for north, great, south and foyer in that order, with the shared
   helpers in `bl/rev19/kit.py`; a change to one of those rooms goes into its area file, and
   its numbers into the `V19_*` block of the spec.)
   Copy an existing wall for a new wall (`_like`), so it keeps a
   `scene_index` and bakes as a wall. Raise when a piece is not where the spec expects it: that
   shows as `FAILED` on the `revisions:` line. A zone that must make room reads the same spec:
   zones are written in concept feet, so Bedroom 4 carries the closet wall's face back with the
   inverse of `relayout.X_FRONT_ROOMS` (`bedrooms._b4_desk_x`). Anything put into the `openings`
   collection stays below 7 ft or carries "ceiling" in its name: `check_holes.py` casts its
   ceiling rays up from 7 ft (the suite's door head trims end at 6.73 ft and its window liners at
   7.00 ft; the attic hatch on the vestibule's ceiling is named `Vestibule ceiling attic access
   ...`). A new or moved window
   gets its frame members in `black_aluminum`, like the shell's, and its pane in `glass_clear`
   or `glass_frosted`, both in `openings`: `white_windows`, which alone runs after
   `skirting_trim`, finds it by those materials and makes it white; since the nineteenth round
   it gives a grid only to a window whose row in `V19_WINDOWS` has `bars` ("Change a window's
   grid"). A pane has its own transform, with its origin at its centre:
   `lighting.add_window_portals` makes its light portal there.
3. `apply_revisions_web.py`: the web data. A new change list (`CHANGES_<n>`, or a function like
   `changes_10()` when the text quotes the spec's numbers; it becomes
   `design_revision.owner_changes_<n>` and shows in the Design sheet by itself), rooms / doors /
   windows in the measurements, wall boxes **appended** to `scene.objects` by name (an existing wall
   that gets or loses part of an opening is reshaped in place and keeps its index; a door that
   moves keeps its leaf object, moved in place; a piece the build no longer has stays inside the
   wall it belonged to), a `scene.audit` row, the room regions of
   `data/scene_classification.json` when a room is new or changes its rectangle, and the Design
   view if the change gets one. A change list that a later round overrides stays, reworded to say
   so; when the override gives the spec's constants new values, the older list's numbers become
   literals in the tool (`SIXTH`, `NINTH`), so that it still tells what that round built. Run the tool
   twice and compare: it reads its own output, and a text that takes "it was" from the file it
   writes is wrong on the second run.

The smallest complete example is the Bedroom 3 bathroom's taller window (sixth round):
`BED3_BATH_WIN_Y` in the spec; `revisions.bedroom3_bath_window` reshapes the wall, the frame and the
pane; `baths.build_suite3` cuts its tile and builds the sill and the jamb returns from the same
constant; `apply_revisions_web.py` reads it for W11.

For a design still: a camera in `data/hero_cameras.json`, its key in `KEYS` of
`tools/web/publish_design.py`, and `views.<key>` in `data/design.json`.

Before any of it, put what the request leaves open to the owner as direct questions, each with a
recommended answer (`DESIGN.md`, "Sixth round": two of four recommendations were wrong). Then, in
this order: build and verify; `apply_relayout.py` and `apply_revisions_web.py`;
`place_sweeps.py --keep` on the new build (look at the overlay); the sequence from `apply_sweeps.py`
on; render what the change touches ("Re-render a subset"); publish; tests. Add the round to
`DESIGN.md`.

### Change a window's grid

**Since the nineteenth round** every window and glazed door has a white frame, and grid bars
stand only where the architect's elevations draw them: in the two sashes of the kitchen window
W08 (2 lites wide by 3 high in each) and in the centre unit of Bedroom 3's bay (3 by 3). One
revision does it on the built model, `bl/revisions.white_windows`, the last step of all:

* It reads the window schedule `V19_WINDOWS` in `bl/revision_spec.py`. A row with `bars` gets
  bars on the centre lines the row gives (`verticals`, `horizontals`), `WINDOW_BAR_W` wide, one
  mesh per window (`W08 window grid bars`, `W09b window grid bars`). To give a window a grid,
  or to change one, edit its row; nothing else gets a grid, and every other object named
  `... window grid bars` is removed.
* A pane is found by its place (a piece of window glass in `openings` whose rectangle in the
  wall's plane is the row's pane), not by its name. When the area that owns the window has
  built its units and the pane is missing, the step raises and the build shows `FAILED`.
* Frames: every frame piece in `openings` that carries the frames' black aluminium becomes
  `window_white`, and so do the pieces named in `WINDOW_WHITE_ALSO`. The skylights keep their
  black frames (`WINDOW_SKIP`). A frame piece left black is an error.
* Afterwards: build, read the `revisions:` line, and run the data sequence: the Dimensions
  sheet takes the grids from the same rows. `revisions_web_v19.WINDOW_GRIDS` is made from
  `V19_WINDOWS` (`bars`: lites wide and high for each pane that has bars; today
  `{'W08': ((2, 3), (2, 3)), 'W09': ((3, 3),)}`), every window row of `measurements.json`
  carries it as `bars`, and the row's `type` text names the bars or says "plain glass".
  `python3 tools/render/apply_revisions_web.py --check-grids <build log>` compares that table
  with the `grids` the build printed on its `revisions:` line and exits 1 when they differ
  (on the final build's log: "window grids: 2 in the build log, 2 in WINDOW_GRIDS: the same").
  Every sweep, still and exterior frame that sees the window is rendered again.

*From the seventh round to the eighteenth* every window and glazed door had grid bars, from the
block `WINDOW_*` at the end of `bl/revision_spec.py` (the rule and its departures:
`DESIGN.md`, "Seventh round"). That rule is the step `white_windows_v7`, which is switched off
and stays in the file; what follows describes it.

* **One window:** add its pane's name to `WINDOW_GRID_KEEP` as a regular expression with
  `(columns, rows)` per sash, as the kitchen's `r'^W08 glass$': (2, 4)`. A transom above keeps
  those columns in one row. The pane is the window's glass object in the `openings` collection
  (`whatis.py` names it; the shell's panes carry their scene index, as
  `1894 Bedroom 4 west addition`; a window built by a revision or a zone is named after its
  tag: `W08 glass`, and since the ninth round `W13 glass`, `W14 glass`, `W15 glass`; since
  the eighteenth round W13's glass is two pieces in the one sash, `W13 glass upper` and
  `W13 glass lower`, which `white_windows` lays out as the one pane they make:
  `WINDOW_PANE_PARTS` in `bl/revision_spec.py` names such pieces).
* **All windows:** `WINDOW_LITE` (the house's lite, 14 × 16 1/2 in), `WINDOW_LITE_MAX_RATIO`,
  `WINDOW_TRANSOM_RATIO`; the bars' section is `WINDOW_BAR_W`, `WINDOW_BAR_PROUD`,
  `WINDOW_BAR_BEVEL`.
* **A piece that should be white too** (a stool, a pull, a post built by a zone): its name in
  `WINDOW_WHITE_ALSO`. The kitchen window's casing and stool are white in the zone itself
  (`WHITE` in `kitchen_dining_window.py`).
* **Left alone:** the skylights (`WINDOW_SKIP`; their frames stay `black_aluminum`), and whatever
  is not in the `openings` collection: shower glass, mirrors, cabinet glass, the garage door's
  lites, the front door.
* **Afterwards:** build; the revision reports `grids` (columns × rows per sash and the lite
  sizes) on the `revisions:` line and fails when a glass opening is not a rectangle, a mullion
  named in `WINDOW_MULLION_CENTRE` is missing, or a frame piece in `openings` is left black.
  Copy the new grid into `WINDOW_GRIDS` in `apply_revisions_web.py` (the window's text in the
  Dimensions sheet states it), run the data sequence and
  `apply_revisions_web.py --check-grids <build log>`. The bars are named after the window's id
  in `data/measurements.json` (`W08 window grid bars`), so a new or moved window is entered in
  the schedule before the build whose log is checked. (The ninth round's `house_v8.blend` was
  built while the schedule still had W13 at its old place: its bars are called
  `W13 glass window grid bars` and its log's key is `W13 glass` (the name of W13's one pane
  until the eighteenth round), on which `--check-grids`
  fails. A build of the same code after the data sequence calls them `W13 window grid bars`
  and is otherwise identical, object by object.) Every sweep, still and exterior frame that
  sees the window is rendered again.

### Re-render a subset

* **A few sweeps, same build:** delete their PNGs in `.cache/panos/` (a sweep whose pin changed is
  redone without that), then
  `NODES=K0,LC SKIP="build probe smooth heroes bake adapt exterior" tools/render/final_run.sh`.
* **After a rebuild that changed part of the house** (the procedure of the fifth and the sixth
  round; the sweeps were placed with `--keep` first):
  1. *Which sweeps.* The moved and new ones of the `"keep"` block, and every kept sweep whose eye
     has a line of sight to a changed part of the model, on the old build or on the new one,
     through open doorways and clear glass. The `visible` lists do not answer that: they say which
     sweeps see each other, and the entrance sweep sees into the Bedroom 3 bathroom through two
     doorways (a strip of its shower; until the sixteenth round the south edge of its window too)
     without seeing the sweep in that bathroom. Both rounds cast rays from every sweep to
     a 7×7×7 lattice of points in a box around each changed part, on both builds (one-off scripts,
     not in the repository). A changed part is a room as well as a wall: where a window grew, the
     room is brighter, and every sweep that sees into it is rendered. When in doubt, render: a
     sweep costs three minutes.
     * Fifth round, 32 of 45: the laundry closet, the dining set, the re-planned cabinetry,
       Bedroom 4's east half, the repaired ceiling and floor strips.
     * Sixth round, 32 of 49: the nine sweeps of the primary suite; sixteen in the hall, Bedroom 2,
       the shared bath, the dining area, the kitchen and the living room, because the suite entry
       wall closes the hall's long axis and is seen from as far as the living room; `A3 Y1 B3` and
       the entrance `E0`, which see the taller window; `Y0 Y2 Y3`, which see into that bathroom.
       The 17 kept: `H1 H2 GA LC B4 Z0 C3 G0 G1 G2 G3 L1 L2 L4 L5 OP OD`.
     * Ninth round, 25 of 52 and one glimpse. The list came from whole panoramas of rays
       instead of a lattice: from each of the 52 eye points the panorama's own projection
       (1440 × 720 rays; the stops with nothing or little again at 2880 × 1440) is cast in the
       new build and in the published one (mesh caches written by `place_sweeps.py
       --mesh-cache`), through clear glass to the first opaque surface. A pixel counts when
       that surface is at another distance and belongs to an object the other build does not
       have. Result: the nine sweeps of the suite (`P0 P2 P3 P4 P5 S0 C0 S1 A0`); sixteen that
       see the hall face of the suite wall (the sliding panel and its track are gone, a hinged
       door frame and the hall closet's door stand there) or into the entry nook, 0.3 % of the
       view or more: `T2 H3 H0 A1 B2 D0 H4 D1 L8 L3 K2 K0 K3 K4 X0 K1`; and `L0`, which sees a
       1.3° strip of that face (0.05 % of its view: a glimpse, three minutes if rendered).
       The other 26 see no changed surface: `E0 H1 H2 B3 B4 L2 L1 G0 A3 C3 GA G1 G2 G3 L4 L6 L7
       L9 LC Y0 Y1 Y2 Y3 Z0 OD OP`. For the weakest ones, cut the changed part out of the
       published panorama and render the same view on the new build with the stop's pin
       before deciding. The test knows surfaces only: it leaves out mirrors, and the light a
       kept panorama was rendered in (the hall end at `T2` probes 0.27 stop brighter on the
       new build; the kept neighbours of the hall were not probed). The scripts were one-off
       and are not in the repository.
     * Tenth round (the suite again and the skylights), the same rays, in tiers. 36 stops are in
       the suite or have 0.3 % of the view or more on a changed surface: `P0 P2 P3 P4 P5 S0 C0
       S1 A0 T2 H3 H0 H4 H2 H1 GA E0 LC Z0 Y0 G0 A1 B2 K0 K1 K2 K3 K4 D0 D1 L0 L1 L2 L3 L7
       L8`. A skylight also moves direct sun: rays along the sunlight through each new and
       each removed pane, then from every eye to the sunlit points, add `L4 L6 L9 OD` (the
       dining skylight's patch on the television console) and `OP G3` (the patch of the
       removed vaulted-entry skylight on the foyer's west wall, gone). `X0` sees a 2° slot of
       the vestibule (0.16 %). `B3 B4 C3 G1 Y1` see no changed surface and only look into the
       foyer, whose light changed by about one level of 255; `A3 G2 Y2 Y3` see nothing of
       it. With the old pins the open living area is 11 to 21 levels of 255 brighter (the
       dining skylight), the kitchen at the sink 12 darker, the foyer end 4 to 8 darker.
       Which tiers the round's run rendered: `DESIGN.md`, "Tenth round", "Release".
     * Sixteenth round (the Bedroom 3 bathroom re-arranged), the same rays from the 52 eye
       points, `Y1` at its new place (the 45 stops with nothing again at 2880 × 1440). Seven
       see a changed surface, each in 0.16 % of the view or more: `A3` (24.3 %), `Y1` (7.9 %;
       it also moved), `B3` (0.94 %), `Y3` (0.79 %), `Y2` (0.50 %), `Y0` (0.26 %) and the
       entrance `E0` (0.16 %), which looks through the bedroom's door along the door wall at
       the bathroom door's jambs and the filled wall. The other 45 see none: `C3` and every
       hall stop among them. Followed through the nine mirror panes, no stop sees a changed
       surface in a mirror only. The bathroom's own mirror faces the door now: it is in the
       view of `A3`, `Y1` and `Y3`, shows the bedroom to `A3` and `Y3`, and the toilet to
       none. Of the hero stills `front` (0.40 % of the frame, through the bay window); of the
       32 exterior frames `o16` to `o21`, each under 0.03 % of the frame. What was rendered:
       `DESIGN.md`, "Sixteenth round", "Release".
     * Seventeenth round (the primary bath laid out again), the same rays from the 52 eye
       points, `A0` at its new place (the 44 stops with nothing again at 2880 × 1440). Eight
       see a changed surface, each in 0.09 % of the view or more: `A0` (48.8 %; it also
       moved), `S1` (38.3 %), `S0` (4.3 %), `P0` (0.98 %), `P5` (0.52 %), `T2` (0.44 %), `P2`
       (0.32 %) and `P3` (0.09 %: a slot through the vestibule and the open bath door). The
       other 44 see none. `B4`, `GA` and `Z0` look at Bedroom 4's face of the wall the shower
       niche is cut into from the bath side: the same plane and the same finish, so no new
       panorama. Followed through the nine mirror panes, `P2` alone sees a changed surface in
       a mirror only (0.05 % of its view, in the arched mirror on the bedroom's east wall),
       and it is one of the eight. The vanity's two mirrors face south into the room now: a
       pane of them is in the view of `A0` and `S1` only (on the live build `S0` and `P3` saw
       one too). Of the hero stills only the bath's own; of the 32 exterior frames nineteen
       look in through W13 or through the skylight, each under 0.05 % of the frame. What was
       rendered: `DESIGN.md`, "Seventeenth round", "Release".
     * Eighteenth round (nine small refinements of the primary bath), the same rays from the 52
       eye points, every stop at the place it keeps (the 48 stops other than `A0 S1 T2 S0`
       again at 2880 × 1440). **Frosted glass is not passed in this list:** the ray tools take
       their glass from `place_sweeps.py`'s mesh cache, where every material with "glass" in
       its name is glass, so the frosted lower piece of W13 would count as no change; the tools
       were run with the two frosted panes of the house (`W13 glass lower`, and the Bedroom 3
       bathroom's `3379 Ensuite privacy window glazing`) taken out of the glass set. Four see
       a changed surface in 0.05 % of the view or more: `A0` (10.7 %), `S1` (1.76 %), `T2`
       (0.21 %: the two towels on the rail and the frosted lites, through both doors) and `S0`
       (0.14 %). `P0`, `P5` and `P2` see a few pixels of the stay over the shower glass
       (0.002 %, 0.001 %, 0.0002 %), under the threshold; they look at the shower niche's
       back, which a lamp lights now, and `P0` and `P5` at the slot drain in the plane of the
       floor. `P3` sees no changed surface and not the niche; the other 44 see none.
       Followed through the nine mirror panes, `A0` and `S1` see more of the change in the
       vanity's own mirrors (0.24 % and 0.44 % of the view); no stop outside the bathroom sees
       a changed surface in a mirror. The bath's inside is in the view of the same eight
       stops as before (`A0 S1 S0 P0 T2 P5 P2 P3`); the niche's back in that of
       `A0 S1 S0 P0 P5 P2`. Of the hero stills only the bath's own (9.9 % of the frame); of
       the 32 exterior frames fourteen (`h00 h01 h05 h06 h07`, `o14` to `o22`) see the frosted
       piece or a changed surface behind the clear upper lites or the skylight, each at most
       0.026 % of the frame. What was rendered: `DESIGN.md`, "Eighteenth round", "Release".
  2. *Pins.* A sweep without an entry in `.cache/panos/pins.json` is rendered with its own
     automatic values (`render_panos.py` prints `NOT pinned`), which would show as a step in the
     cross-fade; and a room that was rebuilt no longer fits its old pins. So probe the render list
     on the new build into a scratch directory (`render_panos.py` with the probe stage's options:
     `--nodes <ids> --preview-only --preview-width 480 --samples 16 --out <dir>`) and compare with
     the automatic values of the published run (`auto` in `.cache/panos/render_meta.json`).
     * Where the probes repeat (the fifth round), the pins stay, and each new sweep gets the
       average of its linked neighbours' pins (`ev`, `kelvin`, `tint`; new sweeps linked to each
       other are solved together). A sweep whose id is reused at another place (`LC`) is pinned
       like a new one.
     * Where a room's probe moved by more than 0.3 stop (the sixth round: the walk-in closet, now
       an enclosed room with its own light, probed 1.35 stop lower, the bedroom 0.45), re-solve
       the sweeps of the changed rooms: `smooth_exposure.py --fix <all other ids>` on a metadata
       file in which the other sweeps carry their pins as probe values, so no kept panorama
       changes. The nine suite sweeps needed `--move-kelvin 2600` to close every link. With the
       old pins and the neighbours' average, the closet and the four new bedroom sweeps would
       have come out about a stop too bright.
     * A sweep that moved keeps a pin under its id, but the pin belongs to the old place
       (the ninth round: no id is new, so `render_panos.py` prints no `NOT pinned`). Probes
       on `house_v8.blend` against the published pins: `S0` 1.44 against 1.700, `C0` 1.71
       against 1.400, `S1` 2.01 against 1.771 (it stood in the vestibule), `A0` 2.08 against
       1.871, `P0` 2.08 against 1.820, and `T2` in the hall 0.96 against 1.529. So probe the
       render list and re-solve the suite's nine sweeps and `T2` as in the sixth round, with
       the others fixed (what the round's run did: `DESIGN.md`, "Ninth round"). Along the
       walk the probes step `S0` 1.44, `C0` 1.71, `S1` 2.01, `A0` 2.08: the bath lost its
       skylight and got a smaller window, which is why its four cans carry a stronger lamp
       (`DESIGN.md`, "Ninth round"). Tenth round, probe less pin on `house_v9i.blend`: `C0`
       −0.79, `A0` −0.68, `T2` −0.54, `S1` −0.40 stop, `S0` level but 915 K cooler; and the
       pins of the living area, the kitchen and the foyer were made for the old skylights.

     Either way every link must end inside the smoothing limits (0.3 stop, 300 K, 6 tint), and a
     sweep whose pin changed is rendered.
  3. *Render.* Copy the new build to `.cache/house.blend`, then
     `NODES=<ids> SKIP="build probe smooth exterior" tools/render/final_run.sh` renders those
     panoramas, all hero stills and the bake (add `heroes` to `SKIP` when no still shows the change).
     Drop `exterior` from `SKIP` when something outside changed: the stage renders all 32 frames,
     which share one exposure. The sixth round did (the taller and the wider west window, the
     moved skylight), and the ninth has the same reason: three west windows at new places and
     sizes, no skylight on the west roof plane, the evergreen screen moved to the new bath
     window. Its hero stills `primary` and `A0` have new cameras (`data/hero_cameras.json`).
     The tenth has it too: three skylights at new places on three roof planes, the bath window
     and the evergreen 1'-4 1/2" further south; its still `A0` has a new camera again, and
     `K0`, `living` and `front` show a skylight that came or went.
     Every sweep of `NODES` is redone, because its metadata names the old build; the others
     are not touched.
  4. Until the next full render `render_meta.json` names two builds, so a run without `NODES` would
     redo the kept sweeps as well: keep passing `NODES`.
* With `NODES`, always skip `probe` and `smooth`: the probe stage starts a fresh metadata file and
  `smooth` would write a `pins.json` that holds only those sweeps. Probing and smoothing all
  sweeps again instead (`SKIP="build panos heroes bake adapt exterior"`, 2 minutes) is the other
  way to follow a change in brightness, but it may move the pins of kept sweeps, which then have
  to be rendered too, and it resets the outdoor sweeps' hand-set pins ("Render everything
  again").
* **Publish only those:** `$PY tools/web/publish_panos.py tools/render/.cache/panos --only K0,LC`
  (the other manifest entries are kept).
* **One hero still:** `tools/render/gpu.sh -b tools/render/.cache/house.blend -noaudio --python
  tools/render/render_heroes.py -- --only LC`, then `publish_design.py`.
* **Review renders, not for publishing:** `tools/render/review.sh tools/render/.cache/house.blend
  K0,D0,H2 /tmp/x 1536 128 --pins tools/render/.cache/panos/pins.json`.
* **The model:** always a full bake for the site. `bake_web.py --groups REGEX --out <scratch>.glb`
  bakes and exports only the matching groups (a test); `--prep-only` prints the atlas plan without
  the GPU.

### Render everything again

When a change shows in every picture, nothing of the last run is kept: all panoramas, the hero
stills, the bake and the exterior frames are rendered, with pins from a fresh probe. The seventh
round was such a change (white window frames and grids, and the sky turned to the sun), and the
nineteenth is another (every room, the roof and the ground changed; against the eighteenth
round's model the probe's exposure moved by up to 0.68 stop, so no old pin is kept). Place
the sweeps (`--keep`), put the reviewed build at `.cache/house.blend`, then:

```bash
SKIP="build panos heroes bake adapt exterior" tools/render/final_run.sh       # probe all sweeps, smooth
SMOOTH_ARGS="--move-kelvin 2600" SKIP="build probe panos heroes bake adapt exterior" \
    tools/render/final_run.sh                                                 # smooth again, if links stayed open
# set the outdoor sweeps' white balance in .cache/panos/pins.json (below)
SKIP="build probe smooth" tools/render/final_run.sh                           # render everything
```

* **Smoothing.** In the `smooth` table (`.cache/logs/smooth.log`) `links over a limit` must end at
  0. In the seventh round's run, with the default limits, five links of the primary suite stayed
  over (up to 536 K apart: the bedroom's sweeps probed at 6300 to 9000 K, those of the vestibule
  of that time at 4400 to 4700 K, the closet's at 3900 K). `--move-kelvin 2600` closed all 65
  indoor links (the largest move: −1963 K at `P3`).
* **Outdoor pins, by hand.** The smoothing leaves `OD` and `OP` at their probe values, and the
  probe's white balance is no daylight balance out there (`OD` 13999 K, the upper limit of
  `WB_LIMITS`; `OP` 8107 K). After the last `smooth`, set them in `pins.json` to `OD` 6300 K,
  tint 4 and `OP` 6500 K, tint 0, the values of the earlier runs; `ev` stays the probe's. The
  `smooth` stage rewrites the file, so it stays in `SKIP` from then on.
* **Pins of the last run are worthless after a change of the sky.** With the sky corrected, the
  north rooms lost sky fill (the primary bedroom's probe median fell to 0.64 of its value, its
  automatic exposure rose by 0.6 stop) and the south and east rooms gained a little.

## Architect's plan and the owner's changes

### Since the nineteenth round: the architect's set, in every room

The tour follows the architect's set (HW Architecture, "FOR DESIGN DEVELOPMENT"): A2.0 site /
roof plan, A2.1 floor plan, A3.0 elevations, and the perspective. The nineteenth round built
the edition of 08 DEC 2026, `sizes/latestDesign.pdf` (perspective SKA004). The twentieth round
brought the model to the edition of 09 DEC 2026, `sizes/lastEdition.pdf` (perspective SKA005),
which is the same drawing with four places drawn again; they are listed after the bullets
below, which describe the house as it stands. The owner chose "The PDF everywhere": the set
wins over every earlier round wherever it draws something; what it does not draw stays. How
the set is read, what was decided where it is silent, the full room, door, window and skylight
tables and the list of earlier choices it undoes: `DESIGN.md`, "Nineteenth round" and
"Twentieth round". In short:

* **Frame.** A wall that stays keeps its place and thickness (partitions 4.32 in, outer walls
  5.4 in); a partition the round builds or moves is 5 in, as drawn. Every room's inside size
  is the sheet's dimension string to 1/8 in.
* **Rooms** (`V19_ROOM_TABLE`): M01 primary bedroom 11'-1" × 13'-0"; M05 walk-in closet 6'-0" ×
  5'-0"; M14 vestibule 4'-8" × 5'-4 5/16"; M03 primary bathroom 9'-6" × 9'-5"; M02 Bedroom 2
  10'-6" × 12'-3"; M04 shared bathroom 5'-0" × 7'-2"; M07 Bedroom 4 14'-10 3/8" × 7'-6"; M13
  laundry closet 3'-0" × 3'-0"; M09 Bedroom 3 bathroom 8'-3" × 5'-0"; M12 Bedroom 4 reach-in
  closet 6'-3" × 2'-3 1/2"; M10 Bedroom 3 closet 6'-3" × 2'-3 1/2"; M08 Bedroom 3 14'-10 3/8" ×
  10'-0"; M11 foyer 5'-9 1/4" × 17'-6". Without a tag: the great room (living room, dining
  area, kitchen) 16'-8" × 30'-10", the hall 5'-8" wide with a leg in front of Bedroom 2's door
  and a south run to the foyer, the garage 17'-7 3/8" × 20'-11", Bedroom 2's closet, the bay of
  Bedroom 3 (since the twentieth round the room's whole street end, 14'-10 3/8" at its mouth
  and 1'-6" deep; 10'-0" and 2'-0" in the nineteenth) and the open entry recess.
* **Doors** (`V19_DOORS`): 18, D01 to D20 without D11 and D19. Hinged leaves stand open 90
  degrees, the laundry door D17 45 degrees, the foyer / garage door D02 170 degrees (folded
  back along the wall); D06, D13 and D16 are pairs of bypass panels; D10 is an opening without
  a leaf; D15 is the vehicle door; D20, the garage's side door, is new.
* **Windows** (`V19_WINDOWS`): 15, W01 to W24; W06 and W10 are retired, W24 (the front door's
  sidelite) is new. White frames; grid bars only in W08's two sashes and the bay's centre
  unit; clear glass, satin obscure in the two bathroom casements W11 and W13. Since the
  twentieth round the bay W09 is "3050 CASE, 5050 FIXED, 3050 CASE" (the fixed unit 5'-0" wide,
  a 3'-0" casement in the middle of each canted wall; "2650 CASE, 6050 FIXED, 2650 CASE" in the
  nineteenth) and the transom W17 runs from 7'-6" to 9'-6" (to 9'-0").
* **Skylights** (`V19_SKYLIGHTS`): 4: W20 over the primary bath's tub, W21 over the dining
  area, W22 and W23 over the foyer.
* **Levels** (`V19_LEVELS`, `V19_FLOORS`): house floor 0; garage floor -0.917 with a step at the
  foyer door at -0.458; porch slab -0.417; both rear landings -0.583; ground -0.917 at the street,
  -1.167 at the rear. **Ceilings** (`V19_CEILINGS`): 8 ft; the foyer 10 ft; Bedroom 3 vaulted,
  8.000 at the west and east walls, 11.096 at the ridge; its bay 7.6 ft.
* **Roof** (`bl/roof.py`): 5 in 12; a hip over the main block (ridge 14'-7"), gables over the
  wing (11'-9 7/8") and the garage (12'-4 9/16"), the foyer's raised roof (12'-4 1/8") with a
  gable at its street end since the twentieth round (a hip in the nineteenth); charcoal
  shingles; a painted brick chimney on the east wall; no gutters. The wing's street rake
  stands 2'-0" in front of its gable since the twentieth round, over the bay (`OVH_WING`;
  1'-0" before), and the foyer's 2'-0" in front of the entry wall (`ENTRY_RAKE`).
* **The twentieth round's four changes** (`DESIGN.md`, "Twentieth round"): Bedroom 3's bay
  (inside outline (0.225, 52.055) - (4.655, 53.555) - (10.655, 53.555) - (15.085, 52.055),
  walls to 8.000 with a flat stucco top, the wing's gable wall above it where it was, the
  window seat from wall to wall); a walk-in shower on the rectangle the sheet draws at the
  shared bathroom's south end (x 10.085 .. 15.085, z 25.362 .. 28.362: a level mosaic floor,
  the drain at (12.585, 26.862), one fixed glass panel 2'-4 1/2" long, no door;
  `V20_SHARED_BATH_SHOWER`); the foyer roof's gable with the entry wall rising to it as a
  gable wall, clad in the entry's wood; the transom. The house number "1095" stands on the
  garage's west pier beside the entry (its piece of street wall is gone). The `V19_*` tables
  keep their names and hold the new values.

How the build makes it:

* `relayout.py` moves whole rooms where the set moves them (the south-west wing's chain of
  rooms, the entry wall); `bl/warp.py` carries the concept-plan build onto that plan as before.
* `bl/revisions.py`, `steps()`: 36 steps in one fixed order, each in its own try / except (a
  step that raises shows as `FAILED` on the `revisions:` line and the build goes on): the
  repairs that still hold (`ceiling_seam`, `ceiling_overlap`, `floor_seam`, `floor_overlap`,
  `foyer_corner`, `kitchen_ceiling`, `bedroom4_flat`); the suite's walls and windows
  (`suite_rooms`, `primary_bedroom_windows`, `bath_window`, `primary_slider`,
  `_bath_linen_niche`); `walls`, then `ceilings`, then `units` of `bl/rev19/north.py`,
  `great.py`, `south.py` and `foyer.py`; `outside_v19` (`bl/roof.py`, the four skylights of
  `bl/skylights.py`, `bl/garage.py`); the fit-outs (`suite_fit_out`, `primary_bath_fit_out`,
  `bedroom3_bath_fit_out`, `laundry_fit_out`, which also fits out the foyer); `baseboards` of
  the four areas; `floor_gaps`, `skirting_trim`, `white_windows`.
* Ten steps of earlier rounds are switched off and stay in the file (`SWITCHED_OFF`:
  `bay_to_floor`, `bedroom2_tall_window`, `bedroom3_bath_window`, `bedroom3_bath_door`,
  `kitchen_skylight`, `foyer_skylights`, `primary_bath_skylight`, `entry_vault_closure`,
  `laundry_closet`, `white_windows_v7`).
* Rules for code after the warp are in the docstring of `bl/rev19/__init__.py`: plan feet; a
  new wall is a copy of an existing wall, so that it keeps a `scene_index` and bakes as a
  wall; a piece in `openings` stays below 7 ft or carries "ceiling" in its name; a pane has
  its own transform.

**The web data's side of the round** (what each tool of the data sequence writes; run on
`house_v19.blend` twice in a row with the same checksums; the numbers are the nineteenth
round's, and what the twentieth round's run on `house_v20.blend` changed of them follows the
list):

* **`dump_shell.py`** (new; in Blender, read only): `data/shell.json`, the built shell in plan
  feet: 157 wall pieces (61 of them copies the build made, with names of their own), 20 floor
  and ceiling slabs, 6 foundations, 19 door leaves and bypass panels, the vehicle door, 4
  skylight panes and the 192 `scene_index` values the build has. A wall piece is its plan
  outline and its two heights; the three pieces that are not upright prisms (the two gable
  triangles of Bedroom 3 and the wall over the kitchen window's arch) also carry their own
  mesh. And `data/room_inventory.json`: what stands in each of the 22 rooms and spaces of
  `V19_ROOM_TABLE` in the built model (nothing reads it; the concept's inventory is
  `data/concept/room_inventory.json`).
* **`apply_relayout.py`**: as before; it resets `scene.json`, `measurements.json` and
  `scene_classification.json` to the relaid concept, so the tour is the concept's seed stops
  again until `apply_sweeps.py` has run.
* **`apply_revisions_web.py`**: first the change lists of rounds 1 to 18, each entry in its own
  words and numbers (`history()`; the sizes they quote are read from
  `data/round18/measurements.json`, the schedule as release 2026-12-09a published it, frozen).
  Then `revisions_web_v19.apply()`:
  * `data/measurements.json`: 13 rooms, 18 doors, 15 windows and 4 skylights, each number read
    from `V19_ROOMS`, `V19_DOORS`, `V19_WINDOWS`, `V19_SKYLIGHTS`, `V19_FLOORS`, `V19_LEVELS`,
    `V19_CEILINGS`, `bl/roof.py` and `bl/garage_spec.py`; `spaces` (nine: two closets, the hall
    and its leg, the garage with its floor level and its step, the entry recess, the two rear
    landings), `overall` (outside sizes, levels, ridges) and `retired` (M15; D11, D19; W06, W10,
    W16, W18, W19). A door row has `leaf`, `hinge`, `swing`, `deg`, `staged` and, for bypass
    doors, `panels`; a window row `tag`, `glass`, `bars`, `panes`; a skylight row `frame`, `well`
    and `ceiling`. The stop "Visit in 3D" goes to is in `ROOM_ROWS`, `DOOR_ROWS`, `WINDOW_ROWS`
    and `SKY_ROWS`.
  * `data/scene.json` objects (append only, reshape in place; indices never shift): 102 wall
    and foundation objects take the place of the built piece that carries their index; 84
    whose piece the build no longer has are marked removed (`group` 'removed', the old group in
    `group_was`, the reason in `removed`); the concept's 10 door leaves and the vehicle door
    take the place of the built leaf of the same door, five of them with the built leaf's name
    (`LEAF_RENAMED`; the concept's name stays as `name_was`); 14 floor and ceiling slabs that
    are plain boxes take their box; 71 objects are appended (5361 to 5431: the eighteen
    rounds' 13 at their places, the build's 51 other wall copies, 7 leaves and panels). Three
    rules where a scene box is not the built piece's box: a wall piece below a recess is written
    to the wall's full height (the laundry closet's outlet box, the two shower niches); the six
    `Garage wall base` pieces are in the group 'base'; the two corner pieces of the garage's
    street wall end on the wall's face z 52.785, without the 0.065 ft of stucco. The three
    pieces that are not prisms are meshes taken from the built pieces (4133, 5359, 5423).
    Known and left: the box of the foundation object 0 holds a skewed piece, so a wedge of
    2.7 sq ft under the kitchen's south wall is foundation in the data and not in the model.
  * `data/scene_classification.json`: 20 room regions from `V19_ROOMS` (new: `bed2_closet`;
    `entry_nook` from x 6.642; the hall with its leg; `porch` is the entry recess). The lines
    that divide the great room into `living`, `dining` and `kitchen` are the relaid concept's
    (z 16.810 and 20.567); the dining table stands north of the second one, in the region
    `living`, which is why the page names its two open spaces "Living + dining" and "Kitchen"
    (`tools/web/build_site_data.py`).
  * the audit rows, `design_revision` (`owner_changes_19`, 19 entries; the entries of rounds 1
    to 18 that the round overrides each end with a sentence about it, 76 sentences,
    `revisions_web_v19.AFTER`) and `layout_revision`.
  * the tour's seeds (`NODE_MOVES`, 14 entries), the seed that left (`NODES_GONE`: `C3`) and
    the reel (`HIGHLIGHTS`: `E0 L7 D0 K0 P0 B2 B3 B4 LC A0 A1 A3 S0 C0 G0`). On an installed
    tour (after `apply_sweeps.py`) a re-run leaves every stop where it stands.
  The functions that wrote rows and boxes for rounds 4 to 18 are no longer called and stay in
  the file as the record.
* **`place_sweeps.py`** and **`apply_sweeps.py`**: "Add or move sweeps" above. `data/sweeps.json`:
  52 stops, 66 links; each stop with its `level` (0, -0.917 in the garage, -0.417 on the porch
  slab, -0.583 on the rear landing), `p[1]` = level + 5.0853 and `floor`, the surface under it.
* **`extract_scene.py`**: also checks the removed marks, the names kept as `name_was`, the
  appended names and the retired tags; "site data check: ok" without a warning.
* **`tools/web/dimension_plan.py`**, **`tools/web/roof_drawing.py`**,
  **`tools/web/build_site_data.py`**: `tools/web/README.md`.

**The twentieth round's run** (on `house_v20.blend`; what changed against the list above):

* **`dump_shell.py`**: 156 wall pieces, 60 of them copies. The two pieces of street wall
  beside the old bay are the wing's two corner pieces now, and one copy, the corner at the
  entry recess, is gone. Slabs, foundations, leaves, panes and the 192 indices are as before.
* **`apply_revisions_web.py`** with `revisions_web_v19.py`: the schedule comes out of the same
  tables, which hold the new values (W09, W17, the notes of M08, M04 and `overall`). The row
  of M04 carries `shower`: the drawn rectangle, the glass panel, the walk-in opening and the
  drain, read from `bl/revision_spec.py` `V20_SHARED_BATH_SHOWER`; the plan drawing draws it.
  `check_shell()` tests 1,920 points and leaves out a point of a wall's box that lies beyond a
  canted wall's outer face. Scene objects: the nineteenth round's appended objects keep their
  indices (`ROUND19`, as `LEGACY` keeps the thirteen before them); three of them are marked
  removed (5413, 5421, 5422) and two are appended (5432, 5433), so 73 objects are appended
  (5361 to 5433) and 88 are marked removed in all. The wing's two street corners 4137 and
  4138, which the canted walls cut, are prism meshes on their own outline
  (`mitre_meets_wall()`). The region `bed3_bay` is x 0.225 .. 15.085, z 52.055 .. 53.555.
  `owner_changes_20` has five entries; the nineteenth round's list keeps its own words and
  numbers (`NINETEENTH`), and five of its entries end with a sentence about the twentieth
  round (`after_20()`). `SUPERSEDED` lists the words of the nineteenth round's bay, tub,
  hipped end and set, and no longer "walk-in shower".
* **`place_sweeps.py --keep`** and **`apply_sweeps.py`**: 52 stops unchanged, 66 links; no
  entry of `OPENING` changes.
* **The drawings and the site data**: `tools/web/README.md`.

### Rounds one to eighteen

*History. This part describes the model as the rounds up to the eighteenth built it, in those
rounds' words, and `relayout.py`, the warp and the general repairs, which work as they did.
Where it differs from the part above, the part above is the model.*

The tour followed the architect's floor plan (`sizes/sizes.pdf`, sheet SKA002, Option A). It has the
same rooms in the same arrangement as the earlier concept model, but different sizes. The primary
suite alone follows the architect's later set, Option B (`sizes/optionB.pdf`, dated Nov 24 2026:
SKA004 site plan, SKA005 floor plan, SKA006 elevations, SKA007 and SKA008 axonometrics, SKA009
perspective), by the owner's choice in the ninth round ("primary suite only"). Where Option B
differs from the tour outside the suite, the tour was deliberately left as it is: the list is in
`DESIGN.md`, "Ninth round". In the tenth round the owner marked that plan by hand
(`sizes/newOptionB.jpg`): the suite south of the bedroom is planned again and the house has the
three skylights drawn there (`DESIGN.md`, "Tenth round").

* **`relayout.py`:** maps every concept-plan coordinate onto the plan's clear dimensions, region
  by region. Its breakpoints are the wall faces.
  * Owner's change (second round): the foyer-side wall of the office and the front bedroom lines up
    with the shared bath's east wall (`FOYER_WALL`). Both rooms and the closets between them are
    1'-2 3/4" wider; the foyer and porch are 5'-9 1/4" wide, and the foyer is the plan's 18'-6" long.
    The 3'-0" front door keeps its width and stays centred.
  * Rigid things keep an edge on a wall they touch (`shift_box`), so they don't sink into a wall
    where a room narrows.
  * Roof vertices on the entry gable's front band use the foyer's map in the bedroom and garage
    columns, and the bedroom-wing ridge keeps one line over the primary bath and the office
    (`remap_xz(..., roof=True)`), so the roof planes meet without folding.
  * `REGION_BY_NAME` pins pieces whose centre falls on the wrong side of a region edge.
* **Blender build:** it reads the concept data (`data/concept/`), because the room modules are
  written against it. After the zones are built, `bl/warp.py` carries the house onto the new plan
  with the same map:
  * architecture and fitted pieces are reshaped;
  * loose furniture moves in clusters and keeps its size (a cluster stays within one room; the
    build prints any cluster that would run into a wall as `overflow`);
  * flat slabs follow the rooms on each side. Each corner takes the map of the room it borders,
    so two slabs that met on one concept line can part, or overlap, where that line crosses into a
    room with a different map. `bl/revisions.py` repairs the known cases first: `ceiling_seam` (the
    wedge in the ceiling over Bedroom 2, the bedroom hall and the shared bath; and the front edge
    of the central ceiling panel, squared onto the kitchen / garage wall line), `floor_seam` (the
    strip across the foyer floor), and `ceiling_overlap` / `floor_overlap` (fifth round: at the
    foyer's north end two ceiling slabs, and two floor slabs, lay in one plane, which renders as a
    dark band; each pair now ends on one line). `foyer_corner` fills the 0.18 ft notch the garage's
    west wall and the kitchen / garage wall leave in the corner beside the refrigerator, and lays
    an oak patch at its foot. Two general repairs run last: `floor_gaps` patches thinner floor
    seams and the bare strips under door openings, and `skirting_trim` cuts every baseboard back
    to the stretches with a wall behind it. Its last part, `skirting_ends`, looks for two boards
    of one wall face (the room's own board over the shell's skirting) that end on the same open
    line and sets the taller one back 0.01 ft, so that the two end faces do not lie in one plane
    (the nineteenth round's final render showed them as a black slot at the foot of the primary
    bedroom's sliding door; an end that butts a wall, a casing or the next wall's board is left).

  The exterior zone is built directly on the new site plan and is not warped.
* **`bl/revisions.py`:** applies the owner's changes on the new plan, after the warp. The positions
  live in `bl/revision_spec.py`. `apply_revisions_web.py` records the same changes in the web data.
  * Bedroom 4: flat ceiling.
  * Front bedroom: bay glazed to the floor.
  * Skylights (tenth round, `bl/skylights.py`; `PRIMARY_BATH_SKY`, `DINING_SKY`, `FOYER_SKY`):
    three, each a clear well cut through ceiling and roof with a white lining, a metal-clad
    curb and a black frame: over the primary bath (2'-0" × 3'-6", W20), over the open floor
    north of the kitchen island (6'-0" × 4'-0", W21) and one in the foyer on the entry roof's
    east slope (2'-0" × 4'-0", W22). Until then: one over the kitchen's sink run (W16) and two
    in the foyer (W18, W19); they are simply no longer cut, and their ceilings and roof planes
    are whole.
  * Primary bedroom: sliding door to the garden.
  * Bedroom 2: tall window from a 2'-0" sill to the ceiling (third round; it ran to the floor before).
  * Garage: the north cabinet run is fitted into the plan's narrower garage (`relayout.X_GARAGE_RUN`).
  * Bedroom 3 bathroom (sixth round, `bedroom3_bath_window`): the shower window W11 runs from a
    3'-0" sill to a 7'-6" head (`BED3_BATH_WIN_Y`; 5'-0" to 7'-0" before). Width, frosted glass
    and frame stay; the bath zone builds tile, jamb returns and sill from the same constant.
    Since the sixteenth round two more revisions are this room's. `bedroom3_bath_door` makes
    the sliding pocket door D05 2'-6" wide (opening x 3.630..6.130, `BED3_BATH_DOOR_X`; the
    shell builds 3.7725..6.7058, 2'-11 1/4") by reshaping the fourteen pieces of its wall: the
    wall east of the door is carried west over the stretch that is filled, the pocket's two
    faces and its header, the two jambs, the head casing, the leaf and six skirtings follow.
    Nothing is added or removed; `revision_spec.bed3_bath_door_wall()` lists the pieces as
    they are afterwards and the revision fails when the model differs from that list.
    `bedroom3_bath_fit_out` calls `zones/baths_suite3.build_room`: the black fluted tile on the
    north wall, the light tile on the east wall, the door wall's tile with its hole between
    the jambs, the vanity with its mirror on the north wall on the door's axis, the toilet on
    the east wall in the corner beside the door, the towel bar, the outlet and the paper
    holder (`BED3_BATH_*`). Why, and what it does to the view from the bedroom: `DESIGN.md`,
    "Sixteenth round".
  * **Laundry closet** (fifth round, `laundry_closet`): carved out of Bedroom 4's north-east
    corner, opening east onto the foyer. The revision cuts a 2'-6" × 6'-8" opening into the
    Bedroom 4 / foyer wall and builds the closet's west and south walls as copies of that wall,
    the baseboards, jamb liners, head trim, an oak threshold, a pair of leaves standing open
    against the foyer wall, and the recess for the washer outlet box. `bl/laundry.py` builds the
    stacked washer and dryer (facing east), hookups, vent, ceiling light and the leaves' hinges
    and pulls (collection `heg_laundry`). Bedroom 4 is L-shaped after it: `bl/zones/bedrooms.py`
    stands the desk in the niche beside the closet and dresses the closet's two bedroom faces
    (`bed4_closet_faces`, called by the revision after the warp). Numbers, naming rules and the
    fourth round's closet in the kitchen, which this one replaces: `DESIGN.md`, "Fifth round".
  * **Primary suite** (ninth round, on Option B's sheet SKA005; planned again south of the
    bedroom in the tenth, on the owner's marked copy `sizes/newOptionB.jpg`; `suite_rooms`,
    `primary_bedroom_windows`, `suite_fit_out`; numbers `SUITE_*`. The sixth round had divided
    an 8 ft zone after sheet SKA002; nothing of that division is built any more). South of the
    bed the suite is:
    * the **bedroom**, 11'-1" × 13'-0" (z 0.225..13.225), open at its south-east corner into
      the vestibule over the vestibule's whole 4'-7" and up to the ceiling (D10: no door, jamb
      or header);
    * the **vestibule** (M14; the ninth round's 3'-2" entry nook), 4'-7" × 5'-4 3/8"
      (x 6.725..11.308, z 13.225..18.585), with the attic access hatch in its ceiling. From it
      the bedroom is to the north and the bath's door to the south; its west wall, the closet's
      east wall, is plain since the fourteenth round (the closet's door was at its north end);
    * the **suite entry** (D09), a 2'-8" opening in the hall wall (z 15.428..18.095) with a
      flush leaf hinged on the south jamb at the hall face, swinging out into the hall, shown
      folded back 175° against the hall wall (in the ninth round it swung into the nook);
    * the **walk-in closet** (M05), 6'-1" × 5'-0" (x 0.225..6.308, z 13.585..18.585), behind a
      5 in wall (x 6.308..6.725). Its only door is a pocket door from the bedroom, in the
      closet's north wall (D18, x 3.000..5.333, 2'-4", the leaf slides west; fourteenth round:
      "the walkin closet in primary bedroom is facing the bed"; until then it was at the north
      end of the east wall, z 13.650..15.983, from the vestibule), shown
      0.30 ft out of its pocket, which leaves 2.00 ft to walk through. It is no longer the way
      into the bath (in the ninth round it was 7'-6" wide with a second pocket door to the
      bath);
    * the **closet / bath wall**, one straight wall (z 18.585..18.945) from the west wall to
      the hall wall, with the **bath's door** in it (D08, x 6.925..9.425, 2'-6"): hinged on the
      west jamb, swinging north into the vestibule, shown open 90° along the closet wall;
    * the ninth round's small hall closet (M15, D19) is gone: its door in the hall wall is
      closed up and its space is the bath's open linen niche;
    * the bedroom's two **west windows** as the sheet's "2640 CASE": one casement sash each,
      2'-6" × 4'-0", sill 3'-0", head 7'-0"; W15 at z 0.694..3.194, W14 at z 10.257..12.757.

    `suite_rooms` calls `bl/zones/primary_suite_rooms.build`: walls as copies of the existing
    walls (same paint, same `scene_index`, baked as walls), the three doors with liners, leaves
    and hardware, baseboards on every new face, the hatch. It raises when a shell piece is not
    where the spec expects it. `primary_bedroom_windows` puts the west wall's pieces on the new
    jambs and sills and builds both windows alike (painted liners through the wall, a white
    stone sill, a slim sash, one pane). `bl/zones/primary_suite.fit_out` builds the bedroom's
    furniture, which stands where it stood (the sheet draws the bed and the nightstands at the
    same places), the vestibule's mirror (on its south wall) and light, and the closet's
    fit-out: hanging on the west and south walls and a drawer and shelf tower with a bay of open
    shelves on the east wall (fourteenth round; the tower stood on the north wall until then).
    It reports on the `revisions:` line anything in front of window
    glass, within 3 ft of the bedroom's east wall, in a door opening (the swing of the open
    bath door's leaf in the vestibule included) or in a wall.
  * **Primary bath** (ninth round, in Option B's walls; re-laid inside them in the tenth, on
    the owner's marked plan; shower, toilet and tub put in a row on the south wall in the
    eleventh; all fixtures laid out again in the twelfth; the vanity unit replaced in the fifteenth;
    all fixtures laid out again in the seventeenth, to the owner's words: the vanity on the
    north wall, the toilet, the tub and a walk-in shower in a row on the south wall; nine
    small refinements built into that layout in the eighteenth, which moves no fixture;
    `bath_window`, `primary_bath_skylight`, `primary_bath_fit_out`;
    numbers `BATH_*`, `PRIMARY_BATH_*`; its walls and its door are the suite's revision). The
    room is 9'-6" × 9'-5" (x 0.225..9.725, z 18.945..28.362) and is entered from the
    vestibule, through the hinged door D08 at the east end of its north wall. The
    double vanity (6'-5"), its two mirrors, the timber beam and the lamps are on the north
    wall, the wall shared with the walk-in closet (seventeenth round; `BATH_VANITY`,
    x 0.225..6.642, z 18.945..20.695), from the west wall to 3 in short of the door's frame:
    on the right as one walks in. Since the fifteenth round the vanity is a floor-standing
    break-front cabinet painted a warm off-white under one white marble top
    (`baths_primary._vanity()`, which takes its wall, after the owner's photos
    `styles/primarybathSink1.PNG` to `primarybathSink3.PNG`): along the wall from the west
    wall a 2 in filler, a sink bay 28 1/2 in wide, a drawer bay 18 in wide that stands 3 in
    back and a second sink bay, whose frame-and-panel end is free at the door
    (`BATH_VANITY_BAYS_X`, `BATH_VANITY_SETBACK`); an undermount basin in the middle of each
    sink bay (`BATH_BASINS_X`, x 1.5795 and 5.4545) with a three-piece deck tap set, and a
    mirror and a lamp over each; since the eighteenth round a second outlet lies on its side
    in the marble upstand between the two basins (`BATH_VANITY_OUTLET_X`, x 3.52), and the
    cactus on the top stands clear of it. From the twelfth round to the sixteenth the vanity
    stood on
    the east wall (`BATH_VANITY_V12`; the cabinet's bays and basins there:
    `BATH_VANITY_BAYS_V15_Z`, `BATH_BASINS_V15_Z`); until the fifteenth it was a floating oak
    slab with two carved basins, their centres at `BATH_BASINS_V12_Z`, and a basket under it.
    Beside the door, where the hall closet was, an open **linen
    niche** (x 9.725..11.308, z 18.945..20.835, head 6'-8", four shelves) opens the north end
    of the east wall. The toilet, the tub and the shower stand in a row along the south wall,
    the wall shared with Bedroom 4, each lengthwise north to south (seventeenth round). The
    toilet is at the west end, facing north (centre line x 1.725, 18 in from the west wall and
    from the tub; `BATH_TOILET_X`, `BATH_TOILET_WALL`). Since the eighteenth round it is a
    wall-hung bowl without a tank (`baths_kit.wall_hung_wc`; its front at z 26.097,
    `BATH_WC_FRONT_Z`), hung on a low ledge that holds the cistern: against the south wall,
    x 0.225..3.0, 6 in deep, 34 in high, painted like the walls, with a cap of the window
    sill's white stone level with the vanity's top and the flush plate lying on the cap
    (`BATH_WC_LEDGE`, `BATH_WC_LEDGE_Y`, `BATH_WC_LEDGE_CAP`, `BATH_FLUSH_PLATE`). The paper
    hangs on a holder on the west wall, the roll's middle at z 25.20, 26 in up (`BATH_PAPER`).
    In the seventeenth round the toilet stood there with its tank on the south wall and a
    paper stand against the west wall in front of it. The freestanding oval tub (2'-7" ×
    4'-10", `BATH_TUB`, x 3.225..5.802, z 23.445..28.278) is in the middle, with its
    floor-standing filler on its east side (`BATH_TUB_FILLER`) and the towel bar on the south
    wall over its south end, at 50 in. The walk-in shower, 3'-0" × 5'-0", is in the south-east
    corner, straight ahead of the door (`BATH_SHOWER`, x 6.725..9.725, z 23.362..28.362): it
    has no door, its whole north end is open toward the room's door, and one fixed panel of
    frameless glass stands on its west side, held at its free top corner by a slim nickel
    stay that runs up to the ceiling (eighteenth round, `BATH_GLASS_STAY`; nothing stands in
    or across the open end); the exposed set is on the east wall (`BATH_SHOWER_SET_Z`), and a
    tiled niche is recessed into the south wall (`BATH_SHOWER_NICHE`,
    `BATH_SHOWER_NICHE_WALL`; `bath_window` leaves the west wall whole, where the niche was
    until the seventeenth round), with a warm lamp under its head since the eighteenth
    (`BATH_NICHE_LIGHT`: light only, no mesh). The drain is a tile-in slot drain along the
    foot of the south wall since the eighteenth round (`BATH_SHOWER_DRAIN`, the middle of its
    2'-8", and `BATH_SHOWER_DRAIN_SIZE`); the seventeenth round's square drain lay under the
    rain head (`BATH_SHOWER_DRAIN_V17`). The exhaust grille is over the shower's entrance,
    midway between the two east cans (`BATH_EXHAUST`; from the twelfth round to the
    seventeenth above the tub, `BATH_EXHAUST_V12`). Where the fixtures stood from the
    twelfth round to the sixteenth (the toilet on the north wall, the tub under the window, a
    4'-0" × 3'-0" shower with a glass door in the south-west corner) is kept in the spec as
    the `*_V12` names, which the change lists of those rounds read. Window W13,
    4'-0" wide × 3'-0" high above a 4'-0" sill, stands at z 20.85..24.85, one fixed sash
    without a shade; since the eighteenth round its glass is two pieces that meet on the
    middle grid bar, the three upper lites clear and the three lower lites frosted
    (`BATH_WIN_GLASS`; `W13 glass upper`, `W13 glass lower`), and a 2'-6" towel rail with two
    bath towels hangs on the wall under it (`BATH_TOWEL_RAIL`); an evergreen screens it in the
    fenced side yard. Beside it
    in the ceiling is the **skylight** W20, 2'-0" × 3'-6" (`PRIMARY_BATH_SKY`,
    x 0.725..2.725, z 21.05..24.55; the ninth round had none). `bath_window` puts the wall's pieces
    on the new jambs, so the wall is whole, painted inside and stuccoed outside, where the
    window stood in the ninth round (z 19.478..23.478).
    `primary_bath_fit_out` carries the bath's floor slab 2'-3" north, opens the niche
    (`_bath_linen_niche`) and calls
    `bl/zones/baths_primary.build_room` for the room: white, with one stone wall (seventh
    round). Stacked stone on the north wall, behind the vanity, from the west wall to a white
    stop at the door's frame (seventeenth round; on the east wall from the twelfth round to
    the sixteenth), after the owner's
    image `styles/primary bathroom wall style.jpg`; dark timber beams (one on the stone, one
    across the ceiling, north-south); a plain grey stone floor; matte white tile in the
    shower; every other wall is the shell's own white painted wall, floor to ceiling, above a
    5 5/8 in base of the shower's tile, under the shell's white ceiling. The zone builds
    nothing on those walls.
  * **White windows with grid bars** (seventh round, `white_windows`; numbers `WINDOW_*`). The
    last step of `apply()`, after `skirting_trim`, and the one place that knows about it: on
    the built model every window and glazed door (W01 to W15, W17 and the living room's garden
    door D14; 21 pieces of glass in 19 windows since the eighteenth round, when W13's pane
    became two pieces that are laid out as one; 20 panes in 19 grids from the ninth round to
    the seventeenth, 24 panes before) gets the satin white
    `window_white` on its frame pieces and white bars on both faces of the glass, in lites as
    near 14 × 16 1/2 in as each sash allows. The three skylights (the primary bath's, the dining
    area's and the foyer's since the tenth round) keep their black frames. It
    also centres two mullions the warp had left off centre (W02, W11) and seats the roller
    shades on the room side of the bars. How
    to change a grid: "Change a window's grid"; the rule: `DESIGN.md`, "Seventh round"; each
    window's grid: `WINDOW_GRIDS` in `apply_revisions_web.py`.

  **Built after the warp.** Since the sixth round these two rooms are not written on the concept
  plan: `primary_suite.build()` and `baths_primary.build_primary()` only register the zone, and
  the revisions above build the rooms in plan feet, because they must sit on the sheet's lines
  and the warp moves loose furniture in clusters. Editing them: "Change a room's design".
  The order in `apply()`: `suite_rooms` and `primary_bedroom_windows` first, then
  `bath_window` and `primary_bath_skylight`, which build on those walls, then, after the
  laundry closet, `suite_fit_out` and `primary_bath_fit_out`, all before `floor_gaps` and
  `skirting_trim`. Decisions, numbers, what the sketch left open and the departures from it:
  `DESIGN.md`, "Tenth round" (the layouts it replaces: "Ninth round", "Sixth round").
  Since the sixteenth round part of a third room is built after the warp as well: the
  re-arranged pieces of the Bedroom 3 bathroom (`bedroom3_bath_fit_out`, which calls
  `baths_suite3.build_room`), because the warp reshapes fitted pieces (in this room 1.1 times
  along x and unevenly along z) and moves loose ones rigidly, in clusters: on the old vanity
  it had left the basin 0.26 ft off the middle of its top. `baths.build_suite3` still builds
  the shower, the west wall, the window returns and the exhaust grille on the concept plan.
  In `apply()` `bedroom3_bath_door` runs right after `bedroom3_bath_window`, and
  `bedroom3_bath_fit_out` after `primary_bath_fit_out` (it cuts the door wall's tile to the
  built jambs), both before `floor_gaps` and `skirting_trim`.

  Changes made in the zones themselves:
  * The dining table (`kitchen_dining_dining.build_rect`) continues the island's west end, toward
    the hall and the shared bathroom (fifth round): 6'-0" × 2'-9", long axis east-west on the
    island's centre line, three chairs on each long side, none at the ends, no rug, the brass
    lantern over its middle. The floor between the island and the living room, where the table
    stood before, is open.
  * The kitchen's south wall, west to east: the refrigerator's bay at the hall end, the oven
    tower, the counter under three glass-front uppers, the cooktop under the hood (the
    third-round layout). Since the seventh round the bay holds a visible stainless French-door
    refrigerator with a bottom freezer drawer under a two-door cabinet, and the tower a built-in
    microwave over one wall oven (`_refrigerator`, `_microwave`, `_wall_oven` in
    `kitchen_dining_kitchen.py`; `appliance_plan()` prints their built numbers on the
    `zone kitchen_dining:` line). The refrigerator is the one fitted appliance: it is
    dimensioned in plan feet (`kitchen_dining_cabs.PlanFace`) and its parts are named
    `kd refrigerator ... panel`. `APPL_HANDLE` sets the handle finish of all three.
  * The living room (seventh round, `living.py`, in plan feet under `TG living root`): no
    fireplace. The east wall is the shell's plain painted wall with its baseboard; the sofa
    stands against it and a 75 in television hangs on the west wall opposite, over a low oak
    console (`living_media.py`). `build()` reports the layout's clearances on the `zone living:`
    line and lists in `notes` what does not hold: a piece through a wall, a sightline to the
    screen crossed, the sofa rising into the window's glass, a tour stop closer than 1.2 ft to
    furniture (today `L0`, 0.93 ft from the coffee table).
  * Third round: Bedroom 4's bed is turned across the room (`bedrooms.build_bed4`), and the
    kitchen, the shared bath (`baths_shared.py`) and the garage door follow the owner's style
    images in `styles/`. Of the primary bath's third-round restyle nothing remains: the sixth
    round replaced all of it but the oak trough vanity, and the fifteenth replaced that.
* **Web data:** `apply_revisions_web.py` writes the opening list, the room notes and the change
  lists (`design_revision.owner_changes[_N]`; the fourth round's entries say that the fifth
  superseded them). The laundry closet comes from `bl/revision_spec.py`: room M13 (2'-10" wide
  north to south, 3'-0" deep) and door D17 (a pair of leaves) in the measurements, while Bedroom 4
  (M07) keeps its overall size and loses the closet and its two walls from its area. In
  `scene.objects` the wall the doors are cut into (object 3338) is shortened in place, and the
  closet's four wall boxes and two open leaves are appended (5361 to 5366). The tool also sets
  the highlight reel (`LC` after `B4`), adds the Design view `LC` when it is absent, prints a note
  when a hand-edited view still carries words of a superseded layout (`SUPERSEDED`), and moves
  the seed stops that the model no longer suits (`NODE_MOVES`: K0, S0, A0; see "Add or move sweeps").
  The sixth round gave the suite its tags: M05 became the walk-in closet and kept its tag, M14
  and D18 were new (the vestibule and the closet's pocket door), and the Bedroom 3 bathroom's
  window W11 took its taller extent, which it still has. `reshape()` moves a wall piece of
  `scene.objects` in place and refuses one that is not where the spec expects it; a door that
  moves keeps its leaf object (the plan draws every box of group `door`, and objects are never
  removed). The suite's numbers of that round are gone from the data: the ninth round writes
  the same rows again.
  (The next paragraph is the ninth round's state; the one after it says what the tenth replaced.)
  The ninth round rebuilds the primary suite on Option B, and the tool writes it from the same
  `SUITE_*` / `BATH_*` / `PRIMARY_BATH_*` constants: the bedroom (M01) is 13'-0" deep and the
  bath (M03) 9'-6" × 9'-5" (only the face that moved is written), the walk-in closet (M05) is
  7'-6" × 5'-0", M14 is the "Entry nook", and the hall closet is the new room M15, whose stop
  is the hall's H3 (its door is closed; H3 looks at it). D09 is a hinged door, D18 and D08 are
  pocket doors (D08, from the closet, is the bath's only door), D10 is the 3'-2" opening on the
  line z 13.225 with its head at the ceiling, D19 is the hall closet's door. W15 and W14 are
  the sheet's "2640 CASE", W13 is the bath's window (over the tub in that round), each with its one pane as built
  (since the eighteenth round W13's glass is built as two pieces, and its `panes` row stays
  the sash's one glazed opening);
  the skylight W20 is no longer in the schedule (it would come back by itself if
  `PRIMARY_BATH_SKY` held a rectangle again). Nothing in the schedule says any more that the
  suite entry stands off the sheet: it stands where Option B draws it. In `scene.objects` the
  west wall round the three windows is reshaped by index (`WEST_WALL`: three of its pieces
  share a name), the suite's partitions and the bath's floor slab in place, the two old door
  leaves take the place of their successors once more (3159 is the hinged suite leaf, 4123
  the bath's pocket leaf), each window's pane follows the built glass, and the closet's east
  wall and leaf (5367 to 5370, at the indices they had), the bath's north wall east of its
  door, the piece that carries the bath's east wall north, the hall closet door's header,
  return and closed leaf (5371 to 5375) are appended: 5376 objects. A piece the build no
  longer has stays inside the wall it belonged to (the header 1901 over the old bedroom
  opening, the sill wall 3167 of the sixth round's tall window), where nothing draws it. The
  tool also writes the suite's room regions into `data/scene_classification.json`
  (`primary_dressing` is the closet alone, `entry_nook` is new; `place_sweeps.py` and
  `build_site_data.py` read them), names S0 "Entry nook" (`NODE_NAMES`), writes
  `owner_changes_9`, one line for the withdrawn eighth round (`owner_changes_8`: the rounds
  are numbered without a gap), and a clause on each entry of rounds one, two, three and six
  that the ninth overtakes. The sixth round's own numbers are literals in the tool (`SIXTH`),
  because the spec's constants hold Option B's now. The Design view A0 (title and text) is a
  hand edit of `data/design.json`.
  The tenth round plans the suite again on the owner's hand-marked plan
  (`sizes/newOptionB.jpg`) and changes the skylights; what the ninth round's paragraph says
  about the closet, the nook, the hall closet, D08, D18, W13, W20 and the appended objects is
  replaced by this. The walk-in closet (M05) is 6'-1" × 5'-0" with one door, D18, since the
  fourteenth round in its north wall, between the bedroom (M01) and the closet (axis x, c
  13.405, 3.000..5.333; `suite_doors()` reads `SUITE_CLOSET_DOOR_SPAN`); M14 is the "Vestibule", 4'-7" wide (`NODE_NAMES` names S0 so;
  the region key stays `entry_nook`); the bath (M03) keeps its rectangle and its note names
  the open linen niche where the hall closet was; M15 and D19 are gone. D08 is a hinged door
  from the vestibule, D09 swings out into the hall, D10 is 4'-7" wide, W13 stands at
  `BATH_WIN_Z`. The skylights are the table `SKYLIGHTS`: W20 (primary bath, the room's old
  tag, stop `A0`), W21 (dining, `D1`) and W22 (foyer, `H1`); W16, W18 and W19 are dropped
  (`SKYLIGHTS_GONE`) and their tags stay retired. In `scene.objects` seven pieces follow the
  laundry closet's: the closet's plain east wall, the header over its door in the north wall,
  the north wall east of that door and the door's leaf (5367 to 5370; until the fourteenth
  round the first three were the east wall's three pieces, which `suite_walls()` replaces in
  place on a scene that still has them), the
  bath's north wall east of its door, the stub of the bath's east wall south of the niche
  and the niche's head (5371 to 5373): 5374 objects; 3159 is the suite leaf on the hall
  face, 4123 the bath's hinged leaf. `owner_changes_18` is the eighteenth round's: nine small
  refinements of the primary bath, built at the owner's word into the seventeenth round's
  layout, which stays (six entries, `changes_18()`: the request with the owner's word and
  that the layout stays; the toilet; the window and the towel rail; the shower; the vanity;
  what one sees and what stays). That round rewrites the note of M03 (`suite_rooms()`: the
  wall-hung bowl on its ledge, the frosted lower lites, the towel rail) and the `type` of W13
  (`window_types()`: the three upper lites clear, the three lower lites frosted); W13's
  `panes` row stays one glazed opening, 3.706 × 2.65, although the model's glass is two
  pieces (`suite_panes()`). It moves no stop and writes no room, door, wall or scene object
  differently. `changes_18()`, the note and the window's text check the spec's live
  constants before they write; `changes_17()` reads `BATH_SHOWER_DRAIN_V17` and
  `BATH_EXHAUST_V12` now. The entries of the eleventh, twelfth, fifteenth and seventeenth
  rounds that tell of the toilet with its tank, the paper stand, the drain, the exhaust fan,
  the cactus and the outlet keep their own words, and each ends with what the eighteenth
  made of it. `owner_changes_17` is the seventeenth round's: the
  primary bath's fixtures laid out again to the owner's words (five entries, `changes_17()`:
  the request and the layout, the vanity, the row on the south wall, what one sees, what
  stays). That round rewrites the note of M03 (`suite_rooms()`) and moves the stop `A0`
  (`NODE_MOVES`); it writes no room, door, window or scene object differently, because the web
  scene never had the pieces of the two walls the shower niche is cut into. `changes_17()` and
  the note check the spec's live `BATH_*` constants before they write, so a later change of
  the spec stops the tool. The entries of the tenth to the fifteenth round that tell of this
  bathroom read the spec's `*_V12` and `*_V15_Z` names now, keep their own words, and each
  ends with what the seventeenth made of it. `owner_changes_16` is the sixteenth round's: the
  Bedroom 3 bathroom re-arranged so that its open door shows the vanity and not the toilet
  (four entries, `changes_16()`: the vanity that faces the door, the toilet, the door, what
  stays). That round writes the start, end and width of door D05 (`bed3_bath_door()`:
  3.630..6.130, 2'-6", from `BED3_BATH_DOOR_X`; its line, head and type stay) and reshapes
  fourteen scene objects in place, by index (`bed3_bath_door_wall()`, from
  `revision_spec.bed3_bath_door_wall()`: the wall east of the door 3355, the pocket's faces
  3357 and 3358, its header 3359, the leaf 3360, the jambs 3361 and 3362, the head casing
  3363, the skirtings 4024, 4025 and 4028 to 4031). It writes no room, window or other door
  differently and rewords no entry of an earlier round: none described what it changed. The
  concept's fixtures of that bathroom (scene objects 3527 to 3542) stay where they were,
  like all the concept's furniture. `owner_changes_15` is the fifteenth round's: the
  primary bath's vanity unit (four entries, `changes_15()`: the cabinet, the top and the
  basins, what went, what stays). That round writes no room, door, window or scene object
  differently (the note of M03 tells of the vanity's place and length, which that round left
  as they were), and the entries of the third, sixth, seventh and twelfth rounds that tell of
  the oak vanity name it.
  `owner_changes_14` is the fourteenth round's: the
  closet's door (three entries, `changes_14()`). `owner_changes_13` is one line (`ROUND_13`):
  the thirteenth round, which had re-laid the primary bath and turned the closet's door, was
  withdrawn at the owner's request, as the eighth was (`ROUND_8`, `owner_changes_8`), and
  nothing of its bath is in the data. `owner_changes_12` (six entries) is the twelfth
  round's, the bath's fixtures laid out again; `owner_changes_11` (five entries) is the eleventh
  round's, the bath's shower, toilet and tub in a row. Both rounds changed the note of M03 and
  nothing else in the schedule, and the tenth and eleventh rounds' entries about those fixtures
  name the round that overtook them.
  `owner_changes_10` is new (eight entries);
  `owner_changes_9` keeps its seven entries in that round's own words and numbers (literals,
  `NINTH`), each with what the tenth round made of it, and entries of rounds one, two and six
  about the old skylights and the suite got the same clause. The schedule has 13 rooms, 17
  doors, 19 windows and skylights. The Design views `A0` and `K0` are hand edits of
  `data/design.json`.
  The seventh round moves no wall and no opening, so the tool changes texts only: the `type` of
  every window and of the garden door D14 ("white frame, white grid bars" and the grid as lites
  wide × high per sash), the notes of the primary bath (M03) and the Bedroom 3 bath (M09), the
  change list `owner_changes_7` and the entries of earlier rounds that it overtakes. The grids
  are laid out on the built model by `white_windows`; the tool's table `WINDOW_GRIDS` repeats
  them and `--check-grids <build log>` compares the two. The concept's fireplace stays in
  `scene.objects` (indices are fixed, and nothing on the web side draws furniture); the tool
  stops if one of its objects is ever in a group that is drawn. The reel's "Living room" card
  is `L7` (`HIGHLIGHTS`; it was `L8` until the nineteenth round took that stop away). The Design views `front`, `B3`, `K0` and `A0` are hand edits of
  `data/design.json`; there is no Design view of the living room (the hero still `living`
  goes to `assets/design/extra/`).
  `tools/web/dimension_plan.py` redraws the Dimensions sheet from the scene and the measurements;
  the seventh round left the drawing byte for byte as it was. The ninth redraws the suite (the
  west dimension chain reads 13'-0" / 5'-0" / 9'-5"), names both sheets in the drawing's source
  line, and sets the label of a room that cannot hold it, the hall closet, as a callout beside
  the room's door; the room's hit target reaches over the callout. The tenth redraws the suite
  and the three skylights (49 hit targets; the hall closet and its callout are gone), names
  `sizes/newOptionB.jpg` in the source line, and moves a room's label off a skylight over
  that room (the foyer's and the primary bath's).

## How the look is controlled

* **Daylight.** A Poly Haven sky HDRI with its own sun clamped out, plus a sun lamp (late morning,
  south-east: azimuth 128° clockwise from north, elevation 42°). The garden faces north (SCENE
  −z), the street south. The HDRI is turned until its bright side stands at the lamp's azimuth:
  the glow and the brightest clouds over the street, the deep-blue side over the garden. The
  rear facade, the two landings by the house (a deck until the nineteenth round) and the near
  lawn are in the house's shade, and direct sun enters only through east and south glass and
  the skylights, never through the north-facing glass of the rear wall (the primary bedroom's
  slider, Bedroom 2's window, the living room's two fixed units and its rear door). The
  nineteenth round leaves the lot's bearing and the sun as they were. Window portals help
  interiors converge. Constants are in
  `bl/lighting.py`.
* **The sky is measured at build time.** Until the seventh round `_hdri_sun_rotation()` took
  the image's centre column for −X (Cycles puts it at +X), so the sky stood 180° off the lamp,
  with its glow in the north-west over the garden; no check caught it. `setup_daylight()` now
  ends with `check_sky()`: it renders the finished world alone (512 × 256, CPU, about a second,
  the clamp lifted so that the peak is the HDRI's sun), compares the brightest direction with
  the sun lamp object and prints
  `[lighting] sky check: sky bright side measured at azimuth 128.1 deg (elevation 48.0), sun lamp at 128.0 deg (elevation 42.0), clockwise from north; difference +0.1 deg (ok, tolerance 5)`.
  Both azimuths and the difference are stored on the world (`tg_sky_az`, `tg_sun_az`,
  `tg_sky_az_diff`), readable from the `.blend`. Above `SKY_CHECK_TOLERANCE_DEG` (5°) the line
  says `MISMATCH` and the build stops with a `RuntimeError` before the portals and before the
  `.blend` is saved, for the default HDRI and for the physical-sky fallback; with a caller's
  own `--hdri` it is only logged. If the measurement itself cannot render, the build goes on
  and prints `WARNING sky check could not run ... NOT verified`.
* **Light balance.** `lighting.apply_balance()` runs in every render script and scales the built
  scene at render time: fixture lamps ×0.12, emission shaders ×0.4, sky ×2 and sun ×2. The result is
  daylight-led, with the lights visibly on (a listing-photo look). Override per run with
  `--interior-gain / --emission-gain / --sky-gain / --sun-gain`.
* **Exposure and white balance per sweep.** A 512×256 probe (24 samples) sets the exposure: the median
  luminance of the horizon band maps to `TARGET_MEDIAN`. White painted surfaces (walls, ceilings,
  trim, white doors, stucco) are masked with a one-off emission-swap render; their median
  chromaticity (counted per pixel, so hot pools under downlights don't dominate) is brought to
  `WB_TARGET`, a slightly warm white, as a photographer would. `WB_NODE` fixes the balance of a sweep
  whose only white paint is lit by the room's own warm materials (the shared bath).
* **Smoothing along the graph.** The viewer cross-fades between linked sweeps, so the production run
  works in two passes. The probe pass writes the automatic values; `smooth_exposure.py` relaxes them
  so linked sweeps differ by at most 0.3 stop, 300 K and 6 tint (rooms keep one look, the change
  happens at doorways, no sweep moves more than 0.7 stop / 1200 K from its probe, and links between
  an indoor and an outdoor sweep are left alone); the final pass renders with those values pinned
  (`--pins`). On the fourth round's 43-sweep run the largest step between linked sweeps went from
  1.36 to 0.30 stops and from 1912 to 300 K. `render_meta.json` records both the values used and the
  automatic ones. `--move-kelvin` (default 1200) is how far a sweep's white balance may be pulled
  from its probe, and that limit wins over the link limit: `SMOOTH_ARGS="--move-kelvin 900"` if a
  room turns too warm (its links then stay further apart), a larger value when links stay open.
  The seventh round's run used `SMOOTH_ARGS="--move-kelvin 2600"`, which closed all 65 indoor
  links (1.38 to 0.30 stops, 1885 to 300 K). The outdoor sweeps' white balance is then pinned by
  hand to daylight ("Render everything again").
* **Colour pipeline.** AgX with the Base Contrast look. The web bake uses one house-wide exposure and
  white balance, the upper medians of the sweeps' values (`render_panos.house_look`).

## Web model contract (`bake_web.py`)

`bake_web.py --out house.glb --detail 2` groups the model by visibility class and plan region, one GLB
node per group, with `extras.tg_class`:

| `tg_class` | Contents | Inside | Dollhouse / floor plan | Exterior |
|---|---|---|---|---|
| `base` | Floors, foundations, built-ins, base cabinets, appliances (washer / dryer) | shown | shown, cut at the footprint | shown |
| `wall`, `glass` | Walls, trim, windows, doors, the house's garage door, wall tile; glazing | shown | cut at 7.45 ft (`DOLL_CUT` in `main.js`) and capped; the viewer's side culled | shown |
| `furniture` | Furniture and low decor | shown | shown | shown |
| `decor_high` | Wall art, uppers, mirrors, sconces (centre above 4.8 ft) | shown | shown | shown |
| `ceiling` | Ceilings, ceiling lights, pendants, skylight frames and shaft linings | shown | hidden (fades during a flight) | hidden |
| `exterior` | Roof, fascia, facade skins | hidden | hidden | shown |
| `landscape` | Grounds, the rear landings (a deck until the nineteenth round), fences, paths, the street and the neighbours | shown (through windows) | hidden | shown; "Hide garden" |

**Floors at four levels** (nineteenth round). The garage floor lies 11 in below the house floor,
with a step at the foyer door; the slab of the entry recess lies 5 in and the two rear landings
7 in below it (`bl/revision_spec.py` `V19_FLOORS`).

* `bake_web.py` (`floor_level`, `cull_hidden_faces`): an upward face of a `base` piece is
  dropped only when it lies below the level of its place. So the garage slab (384.3 sq ft at
  -0.917) and the step (3.6 sq ft at -0.458) are kept as floors, and a foundation's top under
  a floor is dropped as before. Measured on the model's triangles; the nineteenth round's bake keeps
  them (the two tests of a lower floor in `tools/web/tests` hold the garage slab at -0.917 ft
  in the published `house.glb`).
* The tour: a stop's eye is 5.0853 ft above the level it stands on and its `floor` is the
  surface under it (`place_sweeps.py` `LEVELS`, `apply_sweeps.py`). The four garage stops
  stand at -0.917, `OP` at -0.417, `OD` at -0.583.
* The page draws a stop's ring (inside view) and its dot (dollhouse, floor plan) at the stop's
  `floor` and tests it against the baked model. With a model that has no floor at that level
  the mark is hidden: against the eighteenth round's bake the garage's four dots lay under
  that model's garage floor (0.025 against -0.897) and were not drawn, and the rings of `G0` to
  `G3`, `OD` and `OP` were not shown. With the nineteenth round's bake they show.
* The Dimensions sheet: a door on another floor (D15, D20) shows sill and head above its own
  floor and "Floor it stands on: 11″ below the house floor"; under the rooms it lists the
  schedule's nine `spaces` with their levels (`assets/js/tour/dimensions.js`).

An object or a parent can force its class with a custom property `tg_class` (the primary bath's
wall finishes do: the stone, the shower tile and the tile base are `wall`). Name rules worth
knowing: anything named "door", "leaf", "jamb", "baseboard" ... is filed under walls (`WALL_PART`),
so the washer's round door is called "hatch"; objects named `laundry closet ...` are `base`; a
zone object named "cabinet", "closet", "vanity" ... is a built-in (`base`), so furniture and wall art
must not carry such a word; a material named "glass" is exported as a transparent pane.

* **Lighting** is the full Cycles result (GI, soft shadows, materials), baked into per-group atlases,
  saved display-referred and shown unlit by three.js. The nineteenth round's bake at `--detail 2`
  gave 68 atlases (59 MP, about 315 MB of GPU texture memory as RGBA8 with mipmaps) in a GLB of
  about 7 MB (84 groups, 2.98 million triangles).
* **`--detail`** raises the texel density of floors / built-ins and furniture, because in the
  dollhouse and the floor plan the bake is the picture. `--tex-budget` (default 320 MB) caps the total;
  boosted atlases step down until it fits, so atlas sizes are not always powers of two.
* **Compression:** Draco geometry and WebP textures.
* **Metals:** a bake records diffuse light only, so each metal gets its diffuse equivalent (base
  colour, metallic 0). Mirrors and polished chrome get a mid silver-grey, so they don't come out black.
* **Black atlases:** an atlas comes out black when its UV islands cannot have the requested pixel
  margin (thousands of leaf-sized islands in a small atlas). The script measures every layout, steps
  the margin down, gives leafy objects one planar projection, and exits non-zero if a bake still
  wrote less than 2 % of an atlas.
* **Not baked:** vegetation. Lawn surfaces are baked in the grass blades' green (`lawn_green`), not
  the olive thatch under the blades.
* Next to the GLB: `<name>.summary.json` (size, texture memory, the exposure and white balance used),
  `<name>.bake.json` (per-group statistics) and, from a full bake, `collision.json` (unused).

## The page (`index.html` + `assets/js/tour/`)

`index.html` is markup only. The modules do not import each other: each exports one `create*`
function and `main.js` loads them with the release label, so a deploy never mixes old code with new
data. Each file starts with a comment that documents its interface.

| Module | Role |
|---|---|
| `main.js` | Boot, data loading, URL parameters, the link in the address bar, GPU budgets, the look of the dollhouse (`DOLL_CUT`, `DOLL_CAP`, `DOLL_TONE`) |
| `viewer.js` | Mode machine, the one animation loop, input routing, events, the sweep graph, panorama URLs. A mode is a controller (`enter`, `leave`, `depart`, `frame`, pointer / wheel / key handlers, `state`) |
| `engine.js` | three.js r170 on WebGL 2: draws the baked model unlit and projects panoramas and exterior frames onto it |
| `inside.js` | Sweep navigation: look, zoom, rings, cursor ring, hops, flights, panorama loading |
| `dollhouse.js` | Dollhouse and floor plan (one camera), and the flights between the views |
| `exterior.js` | Photoreal exterior orbit |
| `ui.js` | Toolbar, highlight reel, room chip, floor-plan names, landing page, sheets, menu, first-run hint, fallback |
| `dimensions.js`, `design.js` | Dimensions and Design sheets |
| `testapi.js` | `window.TOUR`, the contract with the tests |

* **Inside.** The camera rests only on sweeps, where the frame is the published panorama (one
  full-screen lookup, no geometry). Drag looks (inertia), wheel / pinch / `+` `-` zoom 35 to 80°.
  White rings on the floor mark the sweeps in view; a ring under the mouse lies on the surface it is
  over. A click on a ring, or toward a place, glides there in 0.55 to 1.1 s (350 ms + 55 ms per foot)
  while both panoramas are projected on the model and cross-faded; the look direction is kept. A
  double click is one move. Arrow keys / WASD step, left / right turn 45°. A destination out of view is
  flown through the sweeps between without stopping; more than five hops, or reduced motion, fade.
* **Panorama levels.** 2k on arrival if nothing better is loaded, 4k after 80 ms at rest, 8k after
  700 ms. The 2k level of the sweeps in view is loaded ahead and the nearest get their depth cube, so a
  hop starts at once; a move never waits more than 300 ms for a download. A missing level falls back
  to another one; the picture is never black and never the bare bake.
* **Budgets.** Desktop: one 8k, two 4k, twelve 2k panoramas and six 1024² depth cubes. Touch or
  low-memory devices: no 8k, one 4k, six 2k, four 512² cubes.
* **Dollhouse.** The baked model alone on a dark background; drag orbits, wheel / pinch zooms at the
  cursor, right-drag / Shift-drag / two fingers slide, `0` frames the house again. Dots mark the
  sweeps; a click flies in, to the dot under it or else to the nearest sweep of the room clicked (the
  smallest room of `tour.json` that contains the point). A room nobody can stand in (the laundry
  closet, Bedroom 4's reach-in closet and, since the nineteenth round, Bedroom 3's closet, which
  is a reach-in closet behind bypass panels now) is entered on the
  sweep in front of it, looking at the room.
  **Floor plan:** the same model in orthographic projection, north up, with the room names of
  `tour.json`.
* **Flights.** Inside ↔ dollhouse / floor plan is one camera move of 1.2 s: the ceilings fade, the
  sweep's panorama stays projected on the model and fades into the baked textures on the way out, and
  back in before the landing. Dollhouse ↔ floor plan takes 0.9 s. Exterior ↔ these views cross-fade.
* **Drawn on demand.** A view that stands still draws nothing, in every mode.
* **Links.** The address bar names the place the visitor is at, rewritten in place:
  `?sweep=ID&yaw=&pitch=` (degrees; `&fov=` when zoomed) inside, `?mode=dollhouse|floorplan|exterior`
  (`&view=front|left|rear|right|roof`) otherwise. Also `?pano=2k|4k|8k` (pin the level),
  `?exterior=model`, `?webgl=off` (show the fallback).
* **Chrome.** Title top left, round dark buttons bottom left (Rooms, Dollhouse, Floor plan, Inside) and
  bottom right (Exterior, Dimensions, Design, fullscreen, menu); a highlight reel of room thumbnails;
  a room-name chip on arrival; a one-line hint on the first visit. Sheets are modal for the keyboard.
  With `prefers-reduced-motion` nothing flies: moves fade, changes of view cross-fade.
* **No WebGL 2, or the model fails to load:** a static page with the design stills; Dimensions and
  Design still work. There is no second renderer. The page needs http(s); it does not run from `file://`.

**Engine in brief** (`createEngine(canvas, opts)`; SCENE feet, radians; it never fetches and never
runs a loop):

* `load(url)`, `setMode('inside'|'dollhouse'|'floorplan'|'exterior')`, `setBackground`,
  `setFootprint`, `render(view)` with `view = {eye, aim, fovY, ...}` or `{ortho: {halfHeight}, ...}`,
  `dirty()` / `invalidate()`.
* Sweeps: `setSweeps`, `setPanorama(id, image, level)`, `prepare(id)` (texture upload and depth cube
  ahead of a move), `setSweepBlend(a, b, t)` (deterministic; `setSweepBlend(id)` at rest is the pure
  panorama), `hasPanorama`, `setWanted`.
* `pick(ndcX, ndcY)` gives the surface point, normal and class under a pixel: from the resting
  sweep's depth cube inside, by ray cast in the dollhouse and floor plan.
* `overlay`: a `THREE.Group` in feet for rings and the reticle, depth-tested against the model, or
  against the depth cube at rest.
* Fly controls: `setProjectionFade`, `setClassOpacity('ceiling', a)`, `setAdaptation(k, ko, instant)`.
* The exterior orbit uses the older calls (`setPanorama(..., frame)`, `setProjection`,
  `applyVisibility`, `render(eye, aim, ...)`), which are kept.

Development harness: `tools/web/dev/` (see `tools/web/README.md`).

## Photoreal exterior (orbit frames)

The Exterior view orbits a fixed target. `render_exterior.py` renders perspective frames from orbit
positions the page can reach exactly:

* **Rings:** 24 frames at drone height (~50 ft, every 15°) and 8 roof-overview frames (~95 ft, every 45°).
* **Framing:** 90° horizontal, 3:2. That is wider than any screen, so a window of any shape is a crop
  of the frame.
* **Look:** one shared exposure and white balance, so neighbouring frames blend without a step.

The page (`assets/js/tour/exterior.js`) projects them onto the baked model:

* **Settling:** the camera settles on the nearest frame when you let go; a short drag moves one frame
  that way. On a frame the picture is that render.
* **Zoom:** zoom narrows the field of view from the frame position, so the view stays exact.
* **Occluders:** every occluder counts outside, and the depth cubes reach 700 ft.
* **Double-sided neighbourhood:** the neighbours' houses in the web model are partly inside out.
  Cycles renders both sides, so the bake never showed it. The Exterior view therefore draws the
  `landscape` class double-sided.

`?exterior=model` shows the baked model alone, and so does hiding the garden.

From the air the whole neighbourhood is in view. `bl/zones/exterior_far.py` fills it out:

* **Streets:** parallel streets every ~240 ft, laid out like the aerial photo of the street
  (`assets/references/img-3202.webp`; its 219 ft spacing is stretched to the site plan's 100 ft deep lot),
  cross streets, and street trees.
* **Lots:** about 1,250 ranch lots with houses, driveways, fences, backyard trees and the odd pool.
* **Horizon:** a tree belt to the horizon and the hills around the valley.

It lives in the `ext_far` collection, excluded from the view layer. Only `render_exterior.py`
switches it on, so the panoramas, hero stills and the web bake are unchanged.

The neighbouring houses' roof colours follow the aerial photo (`NEIGHBOUR_ROOFS` in
`exterior_context.py`): red-brown next door to the east, grey to the west, orange-tan behind.

## Review tools

| Tool | Purpose |
|---|---|
| `review.sh <blend> <sweeps\|all> <out> [width] [samples] [render args]` | Renders panoramas and 4-view contact sheets (`<ID>_sheet.png`); non-zero exit when one is missing |
| `dev_preview.sh <zones> <sweeps>` | Builds only some zones, then review renders |
| `top_view.py -- --rect=x0,x1,z0,z1 --out top.png` | Orthographic plan check (ceilings / roof hidden) |
| `whatis.py -- --node K0 --at y=90,p=-10` | Names the object, material and owning zone at a view direction |
| `pano_views.py PANO --base-yaw R --yaws 0,90` | Cuts rectilinear views out of an equirect |
| `check_holes.py` | Holes in ceilings and floors, floor seams, baseboards without a wall |
| `place_sweeps.py ... --overlay sweeps.png` | Top-down picture of clearance, furniture, walls, links and sweeps |
| `check_glb.py <glb> <out.png> [hide] [view]` | Quick unlit render of a baked GLB |
| `gpu.sh <blender args>` | Runs a Blender GPU job under a machine-wide lock |

## Files

* **`bl/` modules:**
  * `common.py`: scene context and geometry helpers.
  * `shell.py`: exact architecture with modern finishes.
  * `warp.py`: concept plan to architect's plan, inside Blender.
  * `revision_spec.py`, `revisions.py`, `laundry.py`, `skylights.py`,
    `zones/primary_suite_rooms.py`: the owner's changes (numbers, the nineteenth round's in the
    block `V19_*`, which holds the house as built, with the twentieth round's values and its
    one new table `V20_SHARED_BATH_SHOWER`; geometry after the warp and the order of its steps;
    the laundry closet's contents; the skylights, four since the nineteenth round; the primary
    suite's walls and doors).
  * `rev19/` (nineteenth round): `kit.py` (shared helpers: wall copies and reshapes, holes, the
    door kit, window units, baseboards) and the area files `north.py`, `great.py`, `south.py`,
    `foyer.py`, each with `walls`, `ceilings`, `units`, `baseboards`: every wall, door and
    window outside the primary suite, built after the warp in plan feet.
  * `roof.py` (nineteenth round): the roof of the architect's set, after the warp; its numbers
    are plain Python that the data tools can read without Blender. Since the twentieth round
    the foyer's roof ends in a gable and the wing's street rake stands 2'-0" in front of its
    gable (`ENTRY_RAKE`, `OVH_WING`).
  * `garage.py`, `garage_spec.py` (nineteenth round): the garage's floor 11 in down, the step,
    the side door, the corners and the entry recess; the numbers.
  * `lighting.py`: sky, sun, the sky check, portals, fixtures and balance.
  * `materials.py` + `materials_pbr.py`: material library (`KEYS` contract).
  * `assets.py`: Poly Haven fetch, cache and attribution.
  * `zones/<zone>*.py`: one module family per area (kitchen_dining, living, primary_suite, bedrooms, baths,
    hall_entry_garage, exterior). `primary_suite.py` and `baths_primary.py` build after the warp,
    in plan feet, and so do `baths_suite3.py` (the whole Bedroom 3 bathroom since the
    nineteenth round) and `hall_entry_garage_foyer.py` (the foyer, nineteenth round);
    `living.py` is in plan feet too, under a root the warp skips, and since the nineteenth
    round so are the bedrooms (`bedrooms.py`) and the shared bath's basin corner (since the
    twentieth round its shower too); the kitchen's
    files are written in plan feet and carried back to the concept plan before the warp
    ("Change a room's design").
* **`data/`** (read and written through `tools/web/sitedata.py`):
  * `scene.json`: the tour's full scene. `sweeps.json`: the sweeps (`place_sweeps.py`).
  * `measurements.json`: the dimension schedule. `design.json`: Design sheet views, text, image paths.
  * `primitives.json`: unit primitives; static; the Blender build (`bl/common.py`) reads it.
  * `scene_classification.json`: room regions and roles. `room_inventory.json`: what stands in
    each room of the built model (`dump_shell.py`; until the nineteenth round the concept's
    inventory, which is `concept/room_inventory.json` now).
  * `shell.json`: the built shell (walls, slabs, foundations, leaves, the vehicle door,
    skylight panes), written by `dump_shell.py`; `apply_revisions_web.py` reads it.
  * `round18/measurements.json`: the schedule as release 2026-12-09a published it, frozen; the
    change lists of rounds 5 to 18 quote their sizes from it.
  * `hero_cameras.json`: cameras of the hero stills (all ten tested on the nineteenth round's
    model; eight were set again: `DESIGN.md`, "Nineteenth round". The twentieth round set `A1`
    again, for the walk-in shower, and widened `front` to 71.7 degrees).
  * `concept/`: the frozen concept plan (scene, measurements, classification, room inventory).
* **Data tools:** `relayout.py` (the map), `dump_shell.py` (the built shell, in Blender),
  `apply_relayout.py`, `apply_revisions_web.py` with `revisions_web_v19.py` (the nineteenth
  round and the twentieth, called by it), `apply_sweeps.py`, `extract_scene.py` (check). `classify_scene.py` is
  the original scene audit that assigned rooms and roles; it reads and writes `data/concept/`
  only, writes only with `--write`, and is not part of the sequence.
* **Render tools:** `build_scene.py`, `place_sweeps.py`, `render_panos.py`, `smooth_exposure.py`,
  `render_heroes.py`, `render_exterior.py`, `bake_web.py`, `adapt_web.py`, `final_run.sh`.
