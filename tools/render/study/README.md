# Main tour and layout comparisons

**Compare bedroom door** opens the new bedroom entrance in the main house (`?sweep=P0&yaw=180&pitch=-14&fov=64&compare=entry`). The 32-inch hinged door D09 is back at the A2.1 opening, 28½ inches closer to the bathroom. It swings into the primary suite and parks beside the bath opening. The hall linen cabinet is 22 inches wide. The door swing, hall and floor plan tabs compare this to the preceding entrance at `2137c05`.

**Enter the new primary bath** opens the view from the shower (`?sweep=A0`). Use `?sweep=S1` for the view from just inside the room or `?sweep=S0` for the approach from the bedroom. The closet has a separate entrance. The bathroom keeps the tub under the window and leaves the toilet open to the vanity and shower. The vanity end remains 21.7 inches from the toilet centerline. The bathroom pocket door D08 lines up with the back of the closet and slides west into its wall.

## Rebuild the main tour

Run the following from the repository root with [the render dependencies](../README.md) and the local asset cache.

```bash
export BLENDER=/path/to/blender
tools/render/study/openbath/main_tour.sh 2026-12-15d
```

The script loads `tools/render/.cache/house_v20.blend` or builds that baseline with `--architect-suite`. A regular full build applies the new suite automatically. The incremental build writes the new scene, fixture measurements and route checks to `tools/render/.cache/study/bedroom/`. It renders the suite, adjacent rooms and the Design photo. For distant views it reuses the original 8K frames in `tools/render/.cache/panos/` outside the hall render region, or renders the full panorama if the source is missing. It replaces the 18 affected mesh groups in a copy of the archived house. The scene data, camera centers, published panoramas, GLB and dimension plan must be deployed together.

**Compare layouts** uses the archived revision 20 model under `assets/study/original/`. The bathroom comparison (`?sweep=A0&compare=bath`) keeps the vanity, door and plan “before” images from `1c067e1`. To refresh the bedroom entrance baseline, render `landing hall suite` from the revision 22 scene with `shoot.py` into `bedroom/prior/` at 1280 pixels and 42 samples. Run `compare.py` on the bedroom render directory. The two comparisons share the same final plan. The swing overlay in `index.html` uses the landing camera in `shoot.py` and the hinge positions in the two models.

For a partial update from revision 22, `panoramas.py --previous <old-panos> <output> P0 P4 P2 P3 P5 A0 S1` uses the previous lossless renders outside the doorway. Run `sightlines.py` with the same output directory and IDs to assemble those frames. Render S0, T2 and H3 in full. The other house proposals below remain alternatives.

## December 14 layout study

The comparison at `assets/study/index.html` offers six pairs of Cycles renders, six paired panoramas and both complete 3D models. The version buttons keep the camera fixed. In the 3D plan, drag to turn, Shift-drag or use two fingers to move, and scroll or pinch to zoom. The straight-down view marks the measurement endpoints. Whole house frames the entire model. The main walkthrough has 52 stops and 67 links.

## What changes in Blender

* **Shared bath** — move the entrance partition and D07 six inches north. Extend the tiled surfaces to the new edges and shift the vanity. Recenter the toilet, flush plate, niche and lighting. Keep the shower screen fixed and show an entrance drain grate. The hall becomes about 62 inches wide at the bath. The adjacent primary bath linen cabinet becomes about 16 inches wide with one front. The grate is a visual study only. Confirm drainage, waterproofing, fixture positions and finished widths with the architect.
* **Primary entry** — model the D09 wall as two faces with a pocket and a 32-inch solid leaf parked toward the rear bedroom. Move the switch to the south side. The approach is measured across the vestibule from the west bath jamb to the obstruction or opposite jamb. The hinged D08 leaf still occupies part of the bath doorway. Check the pocket kit, wall framing, wiring and sound separation.
* **Living and dining** — seat six at the separate table, move the tree away from the yard route and slide the round table eight inches toward the television. The passage is measured to the dining furniture, independent of the rear door width.
* **Office** — a 60 × 20 inch desk, armless chair and 78 × 40 inch daybed with drawers. The 30 inch gap is measured between furniture edges. With the chair tucked in the gap is about 26 inches.
* **Front bedroom** — lower-glass privacy shades on the three bay windows, plus a removable cushion and pillows on the existing oak seat.

## Rebuild

Use the dependencies in [the render guide](../README.md) and run from the repository root. The input is the complete revision 20 scene produced by `tools/render/build_scene.py --architect-suite`. The study script checks its original dimensions, edits a copy in memory, checks the proposed dimensions and saves a separate Blender file. It writes intermediate files to `tools/render/.cache/study/`.

```bash
export BLENDER=/path/to/blender
export PY=tools/render/.cache/venv/bin/python
tools/render/study/build.sh tools/render/.cache/house_v20.blend
```

The editable result is `tools/render/.cache/study/option.blend`. Its textures still reference the local Blender asset cache. The measured spans in inches are in `option.json` alongside it. The script checks the shell with `check_holes.py`, renders both versions from the cameras in `views.py`, and bakes the whole study model with the tour's lighting balance. `pins.json` freezes revision 20 exposure and white balance for the six 4K views. The original 4K images come from the tour. `publish.py` encodes assets only in `assets/study/`. If the baseline changes, recheck the camera positions, text and dimension lines in `rooms.js`.

To regenerate the eight-page PDF, serve the project locally and use the test suite's Puppeteer installation, Chrome and Ghostscript.

```bash
# From the repository root, with the server running on port 8765
export NODE_PATH="$PWD/tools/web/tests/node_modules"
node tools/render/study/report.cjs
(cd tools/web/tests && npm run test:study)
```

`TOUR_BASE`, `TOUR_CHROME` and `TOUR_CHROME_ARGS` select another local server, Chrome executable or graphics backend. The PDF uses both GLBs for the measured plan comparisons on page 2 and the same captions and matched render pairs as the comparison page.

## Primary bath proposal

Open **Explore the primary bath** in the comparison, or use `assets/study/?study=primary&room=plan`. The study keeps the original layout available next to the revised full house. The new version adds the primary bath to the six changes above. The comparison retains the original model and the earlier six pairs.

From the project root, after building the six-room option, run the following with the same Blender and Python environment variables. The script creates a separate `tools/render/.cache/study/primary/primary.blend` and measures its finished openings in `primary.json`. It needs the original revision 20 scene at `tools/render/.cache/house_v20.blend` and its Blender texture library.

```bash
tools/render/study/primary/build.sh
export NODE_PATH="$PWD/tools/web/tests/node_modules"
node tools/render/study/primary/report.cjs
(cd tools/web/tests && npm run test:study)
```

The report and tests use the same local server as above. Matched views include a true overhead perspective and a parallel floor plan with the ceiling clipped. `primary/plan.js` projects the measurements onto the orthographic square from `shoot.py`. Two new 4K panoramas use the original A0 and S1 cameras. In the web model, `publish.py` replaces 12 named mesh groups, their Draco geometry and their baked textures in a copy of the six-room GLB. Recheck the mesh regions before expanding this study outside the bath. A full re-bake is also possible using the parent study's settings.

The 48″ × 48″ dimension is the nominal distance from wall to glass centerline. `fit.py` checks the clear surfaces, pocket location, screen and vanity dimensions. The drain grates are illustrative. Confirm the floor recess, falls, splash, waterproofing and drain connections in section. Check the D08 pocket for structure, water supply and mounting support on the closet and toilet sides. The screen gives partial privacy. The shared bath change can be evaluated independently.

## Bathroom and whole-house comparison

Open `assets/study/alternatives/` to compare the six sheets or switch between the full-size renders. Option A uses the primary bath study above. B adds the sliding enclosure, a foyer bench and cabinet, a reversed laundry door and a wider garden slider to the house in that study. C is the earlier revision 18 bathroom. The two whole-house plans compare revision 20 and the proposal with B.

Rebuild after the primary bath study, with the revision 18 and 20 scenes available at `tools/render/.cache/house_v18.blend` and `tools/render/.cache/house_v20.blend`. Use the same Blender installation and local texture cache. The report uses Chrome, Puppeteer and Ghostscript, with no server required.

```bash
tools/render/study/alternatives/pictures.sh
export NODE_PATH="$PWD/tools/web/tests/node_modules"
node tools/render/study/alternatives/report.cjs
```

The separate editable proposal is `tools/render/.cache/study/alternatives/review.blend`. The measured spans are in `review.json` beside it. The gallery exports JPEG sheets, original-size WebP frames and a six-page PDF. The existing GLBs and panoramas still show the earlier options. If geometry changes, review the plan annotations, camera positions and gallery captions.

The shower is staged open on the plan and closed in the perspective. The laundry comparison holds the garage door at 90° in both frames and shows the laundry door at 90° and 170° respectively. These are design concepts. Confirm the glass stack, jambs, splash control, floor falls, pocket framing, rear header and landing details with the project team.

## Earlier screen and storage proposal

The gallery's **Earlier proposal** tab at `assets/study/alternatives/#refinement` has three sheets and its own PDF. It starts from the saved option B scene, keeps the tub, toilet and sliding shower, and tests a longer screen, a shorter two-sink vanity and a hall cabinet. The wider garden slider is shown as an optional change.

With the same Blender, texture files, Chrome, Ghostscript and Puppeteer environment as the earlier studies, run `tools/render/study/proposal/build.sh` from the project root. It reads `tools/render/.cache/study/alternatives/review.blend` and writes a separate `tools/render/.cache/study/proposal/proposal.blend`. The adjacent JSON records model dimensions in inches. The measured turn is a diagonal between the screen edge and the vanity corner. The sightline test concerns the seat from the one camera marked “From the entrance”. Neither measurement establishes accessibility or construction feasibility.

The three sheets use full-resolution local frames. Changes are specific to this proposal and the original tour and other studies keep their existing geometry.

## Archived floor plan review based on the architect’s drawings

The previous walk-through study is archived at `assets/study/alternatives/#proposal/old`. The three comparison views use inch coordinates in `assets/study/floor/draw.js`. Their original reference is HW Architecture’s December 9, 2026 plan on page 6 of `sizes/lastEdition.pdf` (A2.1). The house before remodeling is on page 2 (A1.1). Both PDF sheets are available under **Original drawings**. Select **A2.1 detail** to compare the raw drawing directly to a proposed layout.

The suite comparison starts with the earlier 3′ × 5′ toilet room proposal. The newer 4′ × 5′ scheme moves the hall entry and creates a walk-through closet. Select **3D slide** for a fixed-camera width comparison or **Suite in 3D** for six views of the new design. Direct links end in `#proposal/width` and `#proposal/archived-views`. The width comparison holds the finishes and fixture constant and moves the side walls 6″ each in the render scene.

The other two changes are independent schematic studies. The front addition study shifts the entire bathroom and closet zone 12 inches, including the new shower window. The two sides of that comparison are furnished with identical test furniture, which differs from the office desk on A2.1. The island test assumes a 24-inch open dishwasher door.

Rebuild from the repository root with Poppler, Chrome and Puppeteer available. The crops assume the sheet size, plotting scale and location of this specific Vectorworks export. Verify them again if the architect issues a new set.

```bash
tools/render/study/floor/drawings.sh
export NODE_PATH="$PWD/tools/web/tests/node_modules"
node tools/render/study/floor/report.cjs
```

The export shares the browser diagrams and notes. It creates the seven-page PDF and high-resolution PNGs under `assets/study/floor/`. It uses the published WebP views from `assets/study/suite/`.

To regenerate the suite model, geometry checks, renderings, WebP files and report, set `BLENDER` to the Blender executable and run `tools/render/study/suite/build.sh` with the same Node setup. This starts with `tools/render/.cache/house_v20.blend` and writes a separate `suite.blend` and measured `suite.json` in `tools/render/.cache/study/suite/`. This variant retains the shared bath partition shown on A2.1, so the earlier shared bath widening is excluded.

## Direct bedroom access and integrated house design

Open `assets/study/alternatives/#proposal` for the current scheme. Compare the enclosed toilet and open shower side, the December 9 model and raw A2.1 detail. Open `assets/study/openbath/` for the three interactive panoramas or `assets/study/openbath/#model` for the downloadable 3D cutaway. The whole house at `#proposal/home` has eight numbered locations with matched baseline and revised overhead views. `#proposal/5` opens the new bath views and `#proposal/rooms` opens the room tour. The research and five-year priorities are under `#proposal/value`. The architect’s drawings are under `#proposal/source`. Earlier studies and PDFs remain available.

The model is a separate variant of the December 9 scene. The closet has an independent door and solid back wall. The toilet faces the shower across 24″ of open floor. The double vanity moves 18″ along its original wall. The end of the cabinet is about 55″ from the far wall. There is no divider between the vanity and the toilet. The paper holder attaches to the far wall. Check both compact basins, pocket hardware, drain locations, splash control, finished widths and wall construction with the architect. The house study includes the 6″ shared bath expansion, a hall storage run, the shifted island with its seating and lights, new foyer storage, the reversed laundry door, the daybed office, front suite shades and revised dining layout. The wider rear opening and patio are optional and need separate site and structural review. The laundry detail stages the garage door at 90°.

Rebuild from the repository root with the local Blender texture cache, current Chrome, Puppeteer and Ghostscript. The input is `tools/render/.cache/house_v20.blend`. The first pass saves the enclosed version at `tools/render/.cache/study/five/home.blend`. The second pass writes the full revised house to `tools/render/.cache/study/openbath/open.blend`, dimensions to `open.json` and the shell scan to `check.log`. The 3D viewer uses a cropped copy with baked lighting. To rebuild only the open version from the enclosed model and existing house images, run `tools/render/study/openbath/build.sh`.

```bash
export BLENDER=/path/to/blender
export NODE_PATH="$PWD/tools/web/tests/node_modules"
tools/render/study/five/build.sh
```

To update text and boards without rendering again, edit the shared definitions in `assets/study/five/` and run `node tools/render/study/five/report.cjs`. It reuses the published frames for the 10-page design review and exports the large PNG boards. The scaled drawing uses inches from the original closet’s northwest corner. Recheck the drawing and markers if the model or camera framing changes.
