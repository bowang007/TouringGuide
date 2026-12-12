# 1095 W McKinley: modern photoreal restyle (design brief and code contract)

The tour's panoramas are path-traced in Blender/Cycles from the **exact** remodel geometry: the
architect's plan plus the owner's changes. Since the nineteenth round that plan is the architect's
set for the whole house (sheets A2.0, A2.1 and A3.0), and the set wins over the owner's earlier
requests wherever it draws something: in that round `sizes/latestDesign.pdf` of 08 DEC 2026, and
since the twentieth its next edition, `sizes/lastEdition.pdf` of 09 DEC 2026, which differs from
it in four places. (Until the nineteenth round:
`sizes/sizes.pdf`, sheet SKA002; for the primary suite since the ninth round the architect's
Option B, `sizes/optionB.pdf`, sheet SKA005, and since the tenth the owner's hand-marked copy of
that sheet, `sizes/newOptionB.jpg`.) The architecture (walls,
openings, ceilings, vaults, roof massing, every dimension in the Dimensions sheet) is fixed. What we
design is the **look**: finishes, fixtures, furniture, lighting and landscape. The design language
comes from the neighbouring modern new build at 1077 W McKinley Ave; the owner's rounds below override
it where they say so. How to run things is in `README.md`.

| Round | Date | What changed | Where it is described |
|---|---|---|---|
| First | 2026-11-17/18 | Modern restyle; the architect's plan replaces the concept plan; the owner's first changes (flat ceiling in Bedroom 4, glazed bay, skylights, garden door, tall windows) | "Design language" below; `README.md`, "Architect's plan and the owner's changes" |
| Second | 2026-11-19 | Aligned foyer wall, shower skylight, seam repairs | `README.md`, same section |
| Third | 2026-11-19 | The owner's style images; Bedroom 4 bed turned; 2 ft window sills; grounded baseboards | "Owner's style images" below |
| Fourth | 2026-11-19 evening | Matterport-style tour; a laundry closet, built in the kitchen's south-west corner (the wrong place) | "Fourth round" below |
| Fifth | 2026-11-20 | The laundry closet moved into Bedroom 4's north-east corner, opening onto the foyer; the dining table moved to the island's west end; the kitchen's south wall back to the third round's | "Fifth round" below |
| Sixth | 2026-11-20 afternoon | The primary suite on the architect's sheet: the walk-in closet a room of its own behind a pocket door, a vestibule, a sliding suite entry, the bed on the west wall. The primary bath rebuilt to the sheet and restyled after the owner's wall image. A taller shower window in the Bedroom 3 bathroom. The owner's four answers: that window from a 3'-0" sill to a 7'-6" head; the bath laid out as on the sheet; the second west window of the primary bedroom (W14) kept although the sheet omits it; the stone on the vanity wall, not in the shower | "Sixth round" below |
| Seventh | 2026-11-21 | A visible stainless refrigerator beside a built-in microwave. Every window and glazed door white, with grid bars. The primary bath a white room with one stone wall. The living room without its fireplace: sofa on the east wall, television on the west wall. The sky turned to the sun, for a yard that faces north. The owner also asked for an exterior after 1073 W McKinley Ave and then set it aside | "Seventh round" below |
| Eighth | 2026-11-24 | **Reverted at the owner's request.** The whole model was rebuilt on the architect's first sheet (SKA002) in every room and went live; the owner: "I don't like the changes you made". The tour went back to the seventh round's release the next day (commit fc89edd reverts afbf829). Nothing of it is in the model, the data or these documents, except one line in the Design sheet's change lists | "Eighth round" below |
| Ninth | 2026-11-28/29 | The owner asked for the model to follow the architect's new set, Option B (`sizes/optionB.pdf`, sheets SKA004 to SKA009), "pay more attention to the primary bathroom and the walkin closet next to it", and, asked how far, chose **"primary suite only"**; asked about the stone wall, the skylight and the windows: **"use the design in the optionB pdf"**. Built: the primary bedroom 13'-0" deep; an entry nook where the vestibule was; the walk-in closet 7'-6" × 5'-0", the only way into the bath, with two pocket doors; the primary bath 9'-6" × 9'-5" with a freestanding tub, a corner shower, vanity and stone on the east wall and the toilet in the south-east corner, a window over the tub and no skylight; a hinged suite door instead of the sliding panel; a small hall closet. Left open by the set and decided here: the stone on the east wall behind the vanity, brighter lamps in the bath's four cans, the closet's tower across the corner, how the doors are staged. Every other room, all furniture and the exterior are unchanged: Option B's other differences from the tour were deliberately not applied. The Netlify mirror was left on the seventh round's release on purpose. (The suite south of the bedroom was planned again in the tenth) | "Ninth round" below |
| Tenth | 2026-11-30 | The owner marked changes by hand on the Option B plan (`sizes/newOptionB.jpg`): "update the floor plan based on that image entirely ... pay more attention to the primary bath and the walkin closet part. Also, you need to udpate the skylight part". Asked how much of the image, the owner chose **"What I drew by hand"**; asked where the closet's door is: **"east side of that new wall"**; shower and tub were left to the suggestion. Built: the walk-in closet 6'-1" × 5'-0" with one sliding door from a 4'-7" vestibule; the bath entered from the vestibule by a hinged door, with vanity and stone on its north wall, a linen niche where the hall closet was, the toilet on the east wall, a 5'-0" shower along the south wall, a compact tub, the window further south and a skylight; the suite door swinging out into the hall. Skylights: added over the primary bath, the dining area and the foyer; removed over the kitchen sink and both old foyer ones. Not done: Bedroom 3's front, the rest of the printed plan. Only the stops whose view visibly changes were rendered. The Netlify mirror is still on the seventh round's release | "Tenth round" below |
| Eleventh | 2026-11-30 afternoon | The owner: "when we enter the primary bath, the left most one is shower, the right most one is bath tub, and in between we have toilet", shower and tub "vertically"; asked which side is left: **"left as I walk in"**. Built: the three fixtures in a row along the bath's south wall, the 3'-0" × 5'-0" shower in the south-east corner, the toilet in the middle, the full-size tub in the south-west corner by the window, shower and tub lengthwise. Nothing else changed. (The bath's fixtures were laid out again in the twelfth; the seventeenth returned to a row on that wall, with the toilet and the tub changed over and the shower open) | "Eleventh round" below |
| Twelfth | 2026-12-01 | The owner's new design for the primary bath: the double vanity at "the wall shared with the shared bathroom", the toilet "on the right hand side", at the wall shared with the walk-in closet, the shower and the tub "next to the wall with the window". Built: the vanity with its stone and beam on the east wall, lengthwise; the toilet on the north wall west of the door; the full-size tub under the window; a 4'-0" × 3'-0" shower in the south-west corner. The same pieces, re-arranged; nothing else changed. (The vanity unit was replaced in the fifteenth; the fixtures were laid out again in the seventeenth) | "Twelfth round" below |
| Thirteenth | 2026-12-02 | **Reverted at the owner's request.** Two changes went live in one release: the primary bath laid out again on the plan the owner chose out of three drawn ones (the vanity on the far wall, a low wall hiding the toilet, a smaller tub), and the walk-in closet's door turned to the bedroom. The next day the owner: "can you revert to previous version?" and, asked which, chose "the whole previous version". The tour went back to the twelfth round's release (commit 658bfd1 reverts 81094c5). Nothing of that bath is in the model, the data or the page; the closet's door was turned to the bedroom again in the fourteenth round. In the Design sheet's change lists the round is one line | "Thirteenth round" below |
| Fourteenth | 2026-12-03 | The owner: "can you update the layout of the walkin closet so that the walkin closet in primary bedroom is facing the bed?" It is the closet door of the withdrawn thirteenth round, without that round's bath. Built: the closet's one pocket door in its north wall, the bedroom's south wall, the leaf sliding west; the old doorway in the closet's east wall closed, plain on both faces; the drawer tower and a bay of open shelves on the east wall. Stop C0 moves one step inside the new door and links to P4 in the bedroom. Nothing else changes: the primary bath is as the twelfth round built it (its fixtures were laid out again in the seventeenth) | "Fourteenth round" below |
| Fifteenth | 2026-12-04 | The owner put three photos of a sink into `styles/` (`primarybathSink1.PNG` to `primarybathSink3.PNG`): "there are 3 images for the primary bath sink, you should update the 3D model based on that primary bath sink". Built: the primary bath's vanity unit as the three photos have it, a floor-standing break-front cabinet painted a warm off-white under a white marble top, with two undermount basins and deck taps, in the place and at the size of the floating oak slab it replaces; the basket under the slab is gone. The two mirrors and the two lamps moved about 2 3/4 in with the basins. Nothing else changes: the stone wall, its beam, the rest of the bath and every other room are as they were | "Fifteenth round" below |
| Sixteenth | 2026-12-07 | The owner: "I don't think it's a good idea to view the front suite to see the toilet direct in that suite, I mean, bedroom 3, can you redesign that part?" Shown three drawn layouts, the owner chose **"A: vanity faces the door"**. Built in the Bedroom 3 bathroom: the vanity with its mirror and the black fluted tile on the north wall, on the door's centre line; the toilet on the east wall in the corner beside the door, with light tile on that wall; the sliding pocket door 2'-6" wide (it was 2'-11 1/4"), its east edge 6 7/8 in further west, so that the wall covers the toilet. With the door open nothing of the toilet is seen from the bedroom's five stops, the bedroom door, the desk or 3 ft and more straight in front of the bathroom door; from the bed its front still shows at an angle. Stop Y1 moves 0.56 ft so that its line into the bathroom clears the door's jamb. Nothing else changes: the shower and its window, the room's size, the bedroom and every other room are as they were | "Sixteenth round" below |
| Seventeenth | 2026-12-08 | The owner: "when we enter the primary bathroom, the right hand side we have sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all placed vertically. The toilet is close to the window, the tub is in between, and we can see the shower directly from the door". Built in the primary bath, with the same pieces: the double vanity with its stone and beam on the north wall, the wall shared with the walk-in closet, on the right as one walks in; on the south wall, each lengthwise, the toilet at the window end, the tub in the middle and a walk-in shower, 3'-0" × 5'-0" and without a door, in the south-east corner straight ahead of the door. From the door the floor is clear for 9'-4" to the shower's back wall, where the vanity's end stood 3'-0" ahead. The toilet has left the hall's view; it is in view from the bathroom's door, and through the open door the top of its tank shows from the vestibule, which the owner was told. Stop A0 moves to the open floor by the window. Nothing else changes: the room, its door, the linen niche, the window, the skylight, the lights and every other room are as they were. (The eighteenth round built nine small refinements into this layout; since then the toilet is a wall-hung bowl without a tank) | "Seventeenth round" below |
| Eighteenth | 2026-12-09 | The owner asked "do you think there is any other good desgin suggestions?"; a paper review of the as-built primary bath found the layout right and gave a numbered list of seven small refinements plus builder's notes. The owner: "ok put these optimization into it" and, asked which, chose **"Seven + fan and outlet"** and, for the window, **"Frosted lower panes"**. Built in the primary bath, in the seventeenth round's layout, which does not move: a wall-hung toilet without a tank on a low white ledge that holds the cistern, in the toilet's place; the paper on a wall holder; a towel rail with two bath towels under the window; the window's three lower lites frosted; a nickel stay from the free top corner of the shower's glass panel to the ceiling; a tile-in slot drain along the foot of the shower's back wall; a warm light in the shower niche; the exhaust grille over the shower's entrance; a second outlet in the vanity's marble upstand. The toilet is still in view from the bathroom's door: without its tank 59 % less of it shows from the doorway and 88 % less from the vestibule, and the ledge that stands where the tank stood is larger than the tank was, white on a white wall. No stop and no opening view moves. Nothing else changes | "Eighteenth round" below |
| Nineteenth | 2026-12-10 | The owner pushed the architect's new set, `sizes/latestDesign.pdf` (08 DEC 2026), and asked for the model and the design to follow it exactly: "the pdf includes everything". Asked which wins where the set differs from earlier requests, the owner chose **"The PDF everywhere"**. Built, in every room: the rooms at the sheet's sizes (the south-west wing's rooms moved, the foyer 17'-6" long with a 10'-0" ceiling); doors and windows as drawn, 18 doors and 15 windows, grid bars only in the bay's centre unit and the kitchen window; the primary bath back on the drawn arrangement (the twelfth round's), the walk-in closet's door hinged; Bedroom 4 an office without a bed; Bedroom 3's bay with sills and a window seat; the rear wall with fixed glass over solid panels and a plain door to a landing; the kitchen with a range and an island with stools; four skylights; a hip roof in charcoal shingles with gabled wing and garage and a raised foyer roof; an open entry recess, the front door with a sidelite and a transom; the garage floor 11 in lower, with a side door. What the set does not draw (finishes, the stone wall, lights, decor) stays. The round undoes owner choices of rounds 1, 2, 3, 5, 6, 7, 9, 10, 14, 16, 17 and 18. Not published when this was written: the owner sees before / after pictures first. (The twentieth round brought four places to the set's next edition: Bedroom 3's bay, the shared bathroom's tub, the roof over the front door and the transom) | "Nineteenth round" below |
| Twentieth | 2026-12-11 | The owner pushed the set's next edition, `sizes/lastEdition.pdf` (09 DEC 2026): "I think the main diff between it and the current one is the window of bedroom 3, and there is a shower in the shared bath instead of bathtub, update these changes". A comparison of the two sets found two more differences, both at the front door; asked about the roof there, the owner chose **"Yes, match the PDF"**. Built, and nothing else: Bedroom 3's bay over the room's whole street end, 1'-6" deep, with a 5'-0" fixed unit between two 3'-0" casements, and the wing's roof 1'-0" further forward over it; a walk-in shower in place of the shared bathroom's tub; a gable in place of the hip at the street end of the foyer's raised roof; the transom over the front door 2'-0" high. Ours, where the set is silent: the window seat stays; the house number moves to the garage's pier beside the entry; the shower's glass, mosaic, paper holder and towel bar; the wood cladding up the entry gable. No tour stop moves. Published as release 2026-12-11b on the owner's yes, after a page of before / after pictures | "Twentieth round" below |

## Design language (1077 W McKinley)

- **Light and calm.** Warm-white matte walls, flat white ceilings dotted with small 4" recessed
  LED downlights (warm 3000K), slim linear slot diffusers. No crown moulding and no raised
  panels. Doors are flush white slabs with matte-black levers. Casings are minimal.
- **Floors.** Wide-plank (≈9") light white oak with a matte, natural-oil look, used everywhere
  except wet rooms. Wet rooms get large-format 24×48 warm-grey porcelain.
- **Glazing.** Slim frames and clear panes. Since the seventh round every window and glazed door
  is satin white with white grid bars (matte black without divided lights until then); only the
  skylights keep black frames. Since the nineteenth round the frames stay white and grid bars
  stand only where the architect's elevations draw them: in the kitchen window's two sashes
  and in the centre unit of Bedroom 3's bay.
- **Kitchen.**
  - Cabinetry: flat-slab walnut with horizontal grain and integrated finger-pull channels.
  - Surfaces: white Calacatta-look quartz worktops with a full-height quartz backsplash.
  - Island: waterfall quartz with a walnut base, plus saddle-tan leather counter stools on
    black pedestal bases.
  - Appliances: stainless and in plain view (seventh round): a French-door refrigerator beside a
    built-in microwave over a wall oven, and a cooktop under the hood. Since the nineteenth
    round a 36 in range stands under the hood and the microwave sits over three drawers; the
    wall oven and the cooktop are gone.
  - Hood: minimal white plaster or integrated.
  - Lighting: a linear LED pendant (or ring pendants) over the island, warm LED strips under
    the uppers and at the toe kick.
- **Living** (as furnished since the seventh round, which removed the fireplace and its stone
  feature wall; layout in "Seventh round").
  - The east wall is a plain white wall. A white bouclé sofa with ochre and cream pillows stands
    against it, a round walnut side table with a ceramic lamp at each end, an abstract canvas in
    neutral/ochre/charcoal above it.
  - Opposite, on the west wall, a 75 in television over a low white-oak console on black steel
    legs.
  - A round walnut coffee table on a round cream wool rug, one bouclé barrel chair, a money tree
    in a fluted planter beside the console, a few ceramic vases.
  - Since the nineteenth round the pieces stand as sheet A2.1 draws them: one 2'-0" square side
    table with the lamp in the north-east corner, north of the sofa; the armchair beside it at
    the rear glass, turned 45 degrees; the television on the west wall with nothing under it
    (the console and the second side table are gone); the money tree stays.
- **Dining.** A walnut or oak table, curved bouclé dining chairs, and a double-ring LED chandelier.
- **Bedrooms.** Upholstered low platform beds in light grey/cream with layered white linen
  bedding and a throw. Cream or white-oak nightstands with ceramic lamps. A soft grey or
  cream rug and one large abstract piece above the bed. Flush ring LED ceiling lights or cans.
- **Bathrooms.**
  - Vanity and mirror: floating walnut vanities with white quartz tops and undermount or
    vessel sinks, plus backlit LED mirrors.
  - Fixtures: matte-black faucets and shower trim, wall-hung or skirted one-piece toilets.
  - Shower: frameless glass, a linear drain, and a recessed niche with an LED strip.
  - Walls: the primary bath is white with one wall of stacked stone (sixth and seventh rounds;
    the east wall in the ninth, the north wall since the tenth, the east wall again since the
    nineteenth); black fluted or large-format marble-look porcelain in the
    secondary baths.
- **Exterior.**
  - Facade: smooth warm-white stucco with a warm wood (cedar/thermo-ash) cladding accent at the
    recessed entry, charcoal fascia and a charcoal standing-seam roof (since the nineteenth
    round charcoal shingles, as the architect's set draws the roof).
  - Garage door: modern black aluminium with frosted glass (stained cedar since the third
    round; since the nineteenth twelve flat cedar panels without glass).
  - Fence and hardscape: charcoal horizontal slat fences, a broad concrete driveway with grass
    or gravel joints, and large concrete pavers.
  - Back garden: an ipe deck off the living room (since the nineteenth round two ipe landings,
    at the living room's rear door and at the primary bedroom's slider), a lawn and
    river-pebble borders.
  - Planting: ornamental grasses and Mediterranean shrubs, plus multi-stem trees (birch, olive,
    crape myrtle).
- **Staging.** Real-estate-listing calm: few, well-chosen objects, nothing cluttered, everything
  touching the floor or wall it rests on. The palette is warm white, oak, walnut, black,
  ochre and sage.

Daylight is a late-morning sun from the south-east plus a sky HDRI whose bright side stands at
the sun, so the sky over the north-facing garden is the deep-blue side ("Seventh round"), with
the interior lights on (warm). The renders are white-balanced neutral with a slightly warm tilt,
like a listing photographer's.

## Owner's style images (third round, 2026-11-19)

The owner's reference photos in `styles/` (reference only; never copied into the site) override the
language above in four places:

- **Kitchen** (`kitchen_dining_*.py`): warm vintage-American in soft layered neutrals. Cream shaker
  cabinetry with unlacquered brass cup pulls and knobs, glass-front uppers and a greige tall wall
  (the code's "pantry wall") for the refrigerator and the oven tower; since the seventh round a
  stainless refrigerator stands in it in plain view, beside a built-in microwave. A cream plaster
  hood with a dentil band over a scalloped marble splash and a brass pot filler; walnut open
  shelves on whitewashed brick. A fireclay farmhouse sink under a three-sash grid window after
  `styles/kitchen window.jpg` (black steel in this round, white since the seventh; since the
  nineteenth the arched window the architect draws, a fixed arched lite over two sliding
  sashes with grid bars) with brass sconces and linen cafe curtains. A white-oak island with a honed quartzite top, brass pendants,
  a Persian runner, and a warm oak dining set under a brass lantern.
- **Primary bath** (`baths_primary.py`): the floating solid-oak double vanity with two carved basins
  (`styles/primary bathroom sink.jpg`), which stood until the fifteenth round. The rest of this
  round's bath was replaced in the sixth
  round, which rebuilt the room after `styles/primary bathroom wall style.jpg`, and the seventh
  made its other walls white: see "Sixth round" and "Seventh round". The ninth round arranged
  the same pieces on Option B's plan (the vanity and the stone on the east wall) and added a
  freestanding tub: "Ninth round". The tenth re-laid them on the owner's marked plan (vanity and
  stone on the north wall, a compact tub): "Tenth round". The eleventh put the shower, the
  toilet and the tub, full size again, in a row on the south wall: "Eleventh round". The twelfth
  laid the fixtures out again (vanity and stone on the east wall, toilet on the north wall, tub
  and shower along the window wall): "Twelfth round". The fifteenth replaced the vanity unit
  with a painted cabinet under a marble top, after the owner's three photos
  `styles/primarybathSink1.PNG` to `primarybathSink3.PNG`: "Fifteenth round". The seventeenth
  laid the fixtures out once more, to the owner's words (vanity and stone on the north wall;
  the toilet, the tub and a walk-in shower in a row on the south wall): "Seventeenth round".
  The nineteenth put them back on the twelfth round's arrangement, which is the one the
  architect's set draws (vanity and stone on the east wall, toilet on the north wall, tub
  under the window, a 3'-0" x 4'-0" shower in the south-west corner): "Nineteenth round",
  which is where each piece stands now.
- **Shared bath** (`baths_shared.py`): a rustic-oak wood-look tile wall with a lit niche behind the WC,
  warm Spanish-cream stone-look porcelain, a light-oak vanity with a travertine trough basin and a
  limestone-look floor. Since the twentieth round a walk-in shower stands where the alcove tub
  stood, as the architect's set draws it: a level floor of 2 in limestone-look mosaic, one
  fixed glass panel, the rain head and the lit niche; the room's finishes stay.
- **Garage door** (`exterior_garage.py`): a stained-cedar carriage-house door with a top row of glass
  lites, flanked by black coach lanterns. Since the nineteenth round the door is 15'-0" x
  7'-0" in twelve flat panels, three wide and four high, without glass, in the same stained
  cedar; the lanterns stay.

## Fourth round (2026-11-19 evening): Matterport-style tour

The owner's request: the tour "feels very unreal" compared with a day earlier; rebuild it as needed to
feel like a Matterport space; and add a small room "on the right of Bedroom 4" for a stacked washer
and dryer, sized to fit them just right. This section describes the tour. The closet was built in
the wrong place and moved a day later: see "Fifth round".

### Why the tour looked unreal

The page let the camera rest anywhere ("walk freely") and showed the two nearest panoramas projected
onto the baked model. Standing exactly on a stop, that picture equalled the path-traced panorama
(PSNR 49 to 56 dB). 1.5 ft off a stop it fell to 15 to 19 dB: two panoramas on a simplified mesh double
and smear everything thin, and the third round had just filled the rooms with thin things (pendants,
plants, glass-front cabinets, window muntins). A Matterport tour never rests between sweeps. Three
smaller causes: the panoramas were 4096 px wide (11 px per degree, soft on a desktop; the reference
serves about 23), a hop took up to 2.7 s, and the top view was the raw bake with a neon lawn and black
neighbours.

### The redesign and its rules

1. **The camera rests only on a sweep, and there the frame is the panorama itself.** No free walking,
   no touch pad, no minimap, no guided tour, no second renderer. Requirement: at rest PSNR ≥ 40 dB
   against the published file (measured 55 to 61 dB).
2. **Many sweeps, short hops.** Sweeps are placed by a tool on the built model (rules below), about
   4 ft apart with at least 1.2 ft of clearance: 43 instead of 27 (49 since the sixth round, 52
   since the seventh). Soft
   white rings on the floor mark the sweeps in view; a cursor ring lies on the surface under the
   mouse.
3. **A click moves.** To the ring clicked, else to the sweep that best matches the clicked point or
   direction. A hop takes 0.55 to 1.1 s (limit 1.2 s), eased, with both panoramas projected on the
   model and cross-faded while the camera glides. The look direction is kept. Far targets are flown
   through the sweeps between without stopping.
4. **Sharper panoramas.** 8192×4096 (23 px per degree), published as 8k / 4k / 2k; the page shows the
   best level the device can hold.
5. **One look along the way.** Because linked sweeps are cross-faded, their exposure and white balance
   are smoothed along the graph (within 0.3 stop and 300 K across a link).
6. **Dollhouse and floor plan are the baked model, house only**, on a dark background: no lawn,
   neighbours, roof or ceilings; the walls on the viewer's side are culled; the floor plan is the same
   model straight down in orthographic projection with room names. Going between the inside view and
   these is one continuous camera move.
7. **Minimal dark chrome**, like the reference: a small title, round translucent buttons, a highlight
   reel of room thumbnails, a room-name chip on arrival.
8. **Kept:** the landing page, the photoreal exterior orbit, the Dimensions sheet (the architect's
   numbers) and the Design sheet.
9. **Structure.** `index.html` is a shell without data; the data lives in JSON files written by the
   tools through one helper (`tools/web/sitedata.py`); the page is a set of ES modules; no tool patches
   `index.html` any more (except the `?v=` release tokens).
10. **The requirements are executable.** `tools/web/tests` compares the resting frame with the view cut
    out of the published panorama on the CPU (independent of the engine), times hops inside the page,
    walks the sweep graph by ring clicks and counts texture memory.

Where the build departs from the first plan, on purpose: 43 sweeps in that round, not 45 to 50 (the
default 4 ft spacing); walls in the dollhouse are cut at 7.45 ft, below the skylight wells, not at
8 ft; the near-wall rule steps 0.9 ft, not 0.6 (the garage door's panels sit 0.62 ft inside the
outline); there is no double-click zoom, because a click always moves.

### Sweep placement (`place_sweeps.py`)

*Since the nineteenth round* (the model on the architect's set of 08 DEC 2026) the rules below hold
with these changes, and every number of the tool is read from the `V19_*` tables of
`bl/revision_spec.py`; the bullets tell how each rule came about and name the earlier rounds' places.

- **Levels.** A place has a level: the house floor 0, the garage floor -0.917, the porch slab of the
  entry recess -0.417, the two rear landings -0.583 (`LEVELS`, from `V19_FLOORS`). The floor band of
  a standable cell, the clearance heights and the walking heights count from the level of the
  place; a sweep's eye is 5.0853 ft above its level; a link between two levels slopes, and the step
  at the foyer's door to the garage (-0.458) is floor for a walking line and furniture for a sweep.
- **A link clears walls and open leaves by 0.5 ft** (`WALK_OFFSETS`; 0.45 until then).
- **Seeds**: nineteen. `C3` is gone with Bedroom 3's walk-in closet (`GONE`, with `L8` and `L9`;
  their ids are `RETIRED`). `NODE_MOVES` has fourteen entries (README, "Add or move sweeps").
- **Stops set by hand** (`PLACED`, seventeen, each with its reason): a placed stop stands at its
  place while the model leaves it 0.9 ft of clearance. Among them `S1`, which the bath door's rule
  would put 1.44 ft in front of the door's open leaf, and `A3`, `B2` and `E0`: a stop does not stand
  within 2 ft square in front of the face of a leaf staged open beside it where the room has such a
  place (`C0` and `A1` have none).
- **`LC`** stands at `LAUNDRY['at']`, (18.0, 28.9), 2.555 ft in front of the door wall and 0.155 ft
  north of the opening's north jamb: the closet's one leaf stands open at 45 degrees and hides the
  pair from the opening's axis.
- **`C0`**: the closet is 6'-0" x 5'-0" (`V19_SUITE_CLOSET_CLEAR`) and its door a hinged leaf that
  stands open inside it (`V19_DOORS['D18']`); the stop stays at (4.25, 14.5).
- **`OD`** is "Rear landing" and stands at (25.19, -1.70); `OP` at (18.90, 50.00), on the slab of
  the entry recess (`OUTDOOR` `at`).
- **Result**: 52 sweeps, 66 links ("Nineteenth round", "Tour data and the Design sheet").

- **Standable cell** (0.25 ft grid): a ray down from eye height (5.0853 ft) lands at y −0.03..0.15 ft
  and a ray up hits a ceiling. Clearance = the nearest surface in 16 directions at 0.6 / 2.0 / 3.5 ft
  and eye height, limited by the distance to the nearest cell with furniture below the eye.
  Reachable = flood fill from the existing stops over cells with ≥ 0.9 ft clearance.
- **Rules:** clearance ≥ 1.2 ft (≥ 0.8 ft only for a seed or a room that would otherwise have no
  sweep); ≥ 4 ft between sweeps that see each other, ≥ 3 ft for doorway, bridge and kept approach
  sweeps; a cell with < 1.5 ft clearance that is not the middle of a passage needs ≥ 5 ft; at most 4 in
  the garage; every room region with standing room has a sweep.
- **Seeds** (E0 H1 H2 H3 B3 B4 K0 D0 L0 L1 L2 P0 S0 C0 A0 B2 A1 G0 A3, and C3 until the nineteenth round) keep their id and position;
  one with less than 1.2 ft clearance is nudged by up to 1.5 ft. A stop the model no longer suits is
  moved in `apply_revisions_web.py` (`NODE_MOVES`), not in `sweeps.json`: `apply_relayout.py` rebuilds
  the stops from the concept plan and the placement keeps a seed where the scene has it. Today's
  entries: K0, moved to (27.6, 26.9) at the west end of the work aisle, because since the fifth
  round the dining chairs stand 0.4 ft from where the concept had it; since the tenth round
  S0 at (9.0, 15.75) ("Tenth round"; the ninth had it at (9.75, 16.25)); and since the
  seventeenth A0 at (2.0, 23.5) ("Seventeenth round"; the ninth had it at (5.5, 25.0), the
  tenth to the sixteenth at (4.75, 23.0)): S0 where straight lines lead to T2 in the hall, to
  P0 in the bedroom and through the bath's door to S1 (until the fourteenth round also through
  the closet's door to C0); A0 on the bath's open floor by the window, between the vanity and
  the toilet.
- **The laundry sweep** `LC` stands in the foyer on the axis of the closet's opening,
  `LAUNDRY['dist']` (4 ft) in front of the door wall, and looks at the units with a pitch of
  `LAUNDRY['pitch']` (−14°). From 3 ft the stacked pair spans 79°, more than the page's 68° picture
  holds; from 4 ft it spans 67° and both units are in the opening view. The closet's rectangle and
  opening come from `bl/revision_spec.py`.
- **The walk-in closet's stop** `C0` (`WALKIN`, `walkin_point`, `walkin_in`, `walkin_off`,
  `place_walkin`; ninth round, rewritten in the tenth, turned to the north wall in the
  fourteenth) is a seed with a rule of its own. Since the tenth round the closet
  (`SUITE_CLOSET_CLEAR`, 6'-1" × 5'-0") has one door and is no longer a passage; since the
  fourteenth round that pocket door is in its north wall, the bedroom's south wall
  (`SUITE_CLOSET_DOOR_WALL`, `_AXIS`, `_SPAN`). C0 stands one step inside that
  door: the cell nearest the point 1 ft inside the door wall on the axis of the door's clear
  passage from which a body walks straight to the point 1 ft outside the door and, 1.1 ft wide,
  to a stop outside the closet; cells with 1.5 ft of clearance first, then 1.2, then 0.9. The
  free floor in front of the door is 3.2 ft wide between the west wall's garments and the
  drawer tower, so the place is (4.25, 14.5) with 1.10 ft to the tower's drawer fronts. The
  rule fires whenever C0's place has
  lost its clearance or its way out, in a kept layout too, and for a kept C0 that the closet's
  wall has moved onto; a second run keeps C0. The clear passage is read from the spec with the
  leaf as staged (0.30 ft shown): the link C0-P4 passes a body 1.1 ft wide and no wider, so a
  leaf staged further out breaks that link first. (From the tenth round until the fourteenth:
  the door was at the north end of the closet's east wall, from the vestibule, and C0 stood at
  (5.25, 14.75), linked to S0. Ninth round: the closet was the passage to the bath, and
  C0 stood where its two door passages crossed, (6.5, 17.25). Sixth round: a dead end hung on
  three sides, C0 in the middle of its aisle, (4.50, 16.75).)
- **The stop inside the primary bath's door** `S1` (`BATH_DOOR`, `place_bath_door`; ninth round):
  the cell nearest the point 1.5 ft into the room on the axis of the door's clear passage, with
  1.5 ft of clearance and a walkable line to a sweep on each side of the door. Since the tenth
  round the door is the hinged door from the vestibule (the passage is `SUITE_BATH_DOOR_X` less
  the liners and, at the hinge jamb, the open leaf's thickness) and S1 stands at (8.25, 20.5),
  between the vanity's east end and the linen niche. It is not a seed. The id is the one of
  the stop at the bath's door since the sixth round; it moved with the door, so no panorama,
  pin or published file is left under a dead name. The bath's seed A0 stands on the room's
  open floor by the window, between the vanity and the toilet, at (2.0, 23.5) since the
  seventeenth round (from the tenth to the sixteenth in the middle of the room, at
  (4.75, 23.0)), and A0 is the sweep the room's schedule entries, the reel and the Design view
  name.
- **The suite's links** (tenth round; the closet's since the fourteenth): T2-S0 through the
  suite door, S0-P0 through the 4'-7" opening, S0-S1 through the bath's door, S1-A0 inside the
  bath, and P4-C0 through the closet's pocket door in the bedroom's south wall. C0 links to P4
  only: no link leads from the closet into the vestibule or the bath.
- **Keeping a layout** (`--keep`). A panorama stays valid only while its sweep does not move and
  nothing it sees changes. So after a local change the placement starts from the installed sweeps
  instead of the seeds, and only the sweeps that moved, are new or have a line of sight to a change
  are rendered again (README, "Add or move sweeps" and "Re-render a subset"). Kept sweeps are not
  held to the spacing rule among themselves: K0, moved by the scene, now stands 2.9 ft from K3, the
  tour's shortest link. A kept sweep's name follows the scene file (`kept_renames`): a renamed seed
  takes its new label, and so do the kept sweeps that carried its old one (in the sixth round
  S1 had S0's). A seed the scene has moved follows the scene, and C0 and S1 follow their rules:
  in the ninth round and again in the tenth 48 sweeps stayed and S0, C0, S1 and A0 moved, with
  no id new or lost.
- **Opening views.** A seed keeps its authored view, a new sweep looks in its most open direction,
  a kept sweep keeps what it had. `OPENING` in `apply_sweeps.py` overrides that at every install
  with views chosen by eye on renders: G0 and H2; since the sixth round P5 (the bed between the
  two windows) and A3 (the taller shower window); since the seventh L7, L8 and D0 ("Seventh
  round"); since the ninth S0, C0, S1 and A0 (today's angles: "Tenth round"; S1's and A0's: "Seventeenth round"; C0's: "Fourteenth round"). A card of the highlight reel opens
  its sweep at this view.
- **Link** = a straight line up to 11 ft that a person can walk (rays at four heights and three
  lateral offsets, bare floor under all three lines), dropped when a third sweep gives two shorter
  legs with less than 20 % detour. Links never pass through glass and must form one component.
  **Visible** = a clear line at eye height and 1 ft below, up to 40 ft, through clear glass; always
  a superset of the links. The page draws rings at the visible sweeps.
- **Ids:** two characters, the first a letter. Seeds keep theirs. New ones are the region's letter plus
  the first free character: L living, D dining, K kitchen, G garage, F foyer, H halls, P primary
  bedroom, S the primary suite's vestibule (region `entry_nook`, the ninth round's name), A baths, C closets (the
  walk-in closet's region `primary_dressing` among them, since the ninth round; until then the
  vestibule and the closet were one region with the letter S), X / Y / Z = Bedroom 2 / 3 / 4.
  `LC`, `OP` (porch) and `OD` (the rear landing; a deck until the nineteenth round) are fixed, and
  `S1` is the bath's door stop whatever its letter says. No new id reuses an old one.
- **Angles:** `sweeps.json` and `assets/data/tour.json` hold degrees; nodes in `scene.json` hold
  radians, as they always did. Yaw 0 looks toward −z (north), positive clockwise seen from above.
- The outdoor sweeps exist only while a walkable line through an open door joins them to an indoor
  sweep. The exposure smoothing leaves indoor / outdoor links alone.

### How the page is built

- **Engine** (`assets/js/tour/engine.js`). One perspective and one orthographic camera. At rest the
  backdrop sphere alone is drawn (the model is not), so the frame is the equirect lookup. During a move
  each fragment takes weight × visibility of the two panoramas, normalised: a surface one sweep cannot
  see shows the other at full strength, a surface neither sees takes the panoramas without the depth
  test. Never the bake, never black. Visibility comes from a depth cube rendered from each sweep
  (distance packed in RGB, the class in A); its CPU copy answers `pick` in about a microsecond.
  Weights come straight from the page's clock, so the same call and camera give the same bytes.
- **Dollhouse and floor plan** are per fragment, driven by uniforms (no clipping planes, no program
  switch on a mode change): a cut height, the footprint rectangles of `tour.json` (at most 16), and the
  near-wall rule: discard a wall or glass fragment when stepping 0.9 ft toward the viewer, along its
  normal or along a plan axis, leaves the footprint. Seen from straight above nothing points to the
  viewer, so the floor plan keeps all four sides. The walls have no top faces, so a cap mesh is
  generated from the wall outlines at the cut. Floors end 0.03 ft outside the footprint; furniture may
  overhang 0.5 ft.
- **Panorama levels.** Per-level caps and a byte budget, least recently used first; the sweeps of the
  current move are never evicted. A higher level is uploaded in slices behind the one on screen (an 8k
  panorama in one call froze the page for a third of a second).
- **Inside navigation** (`inside.js`). A move is a flight along a route of sweeps: distance and speed
  are integrated per frame with constant acceleration and exact braking for the end of the route and
  for corners. One hop derives its acceleration from the hop time, which gives a quadratic ease
  in-out; position within the hop drives the blend (smoothstep 0.2..0.8). Rings and the cursor ring
  are meshes in `engine.overlay`, so the depth cube hides them behind walls; which ring a click means
  is decided in screen space plus depth probes on the ring.
- **Dollhouse camera** (`dollhouse.js`). One camera for both views: a point looked at, heading,
  elevation, the half height of the picture, and a flattening factor z (the eye stands z times farther
  and the lens is z times narrower). z = 1 is the dollhouse (38° lens); at a 0.8° lens the
  orthographic camera takes over, which differs by less than a pixel. A flight between a sweep and the
  orbit moves the eye on a curve that leaves the sweep straight up, while the engine fades the
  projection into the bake and the ceilings out. The way runs against time as smoothstep^1.6, because
  the picture changes most near the sweep. A mode makes its own way out (`controller.depart`), which
  is how the Inside button, a room name, the reel and `goTo` become a fly-in.
- **Shared things have one owner.** `viewer.js`: `util`, the cursor ring, `insets` (the part of the
  screen the chrome covers). `ui.js`: what is inert (`syncInert`) and where the menu opens. `main.js`:
  the link to the current place (`placeUrl()`) and the `?v=` suffix. Modules never import each other.

### Rules that came out of this round

- A plan change has three records that must agree: `bl/revision_spec.py` (numbers), `bl/revisions.py`
  (Blender geometry) and `apply_revisions_web.py` (web data). The web side appends wall boxes to
  `scene.objects` by name and never inserts, because object indices are `scene_index` in the built
  model.
- `check_holes.py` works on a 0.2 ft grid. The warp maps the two front corners of the central ceiling
  panel with different rooms, which left a hairline up to 0.03 ft wide, open to the attic, along the
  kitchen / garage wall at the hall end of the kitchen's tall wall; only a scan at 0.015 ft pitch found it
  (`revisions.ceiling_seam` now squares that edge). After changing walls or ceilings near a new room,
  scan its faces finely or look closely at renders of the joints.
- A black atlas in the bake means its UV islands could not have their pixel margin, not bad normals.
- Anything rendered or baked from a build older than the sweeps' build must be redone; the panorama
  metadata records the scene file for that reason.

## Fifth round (2026-11-20): the closet in Bedroom 4, the dining table at the island's west end

The owner, on seeing the fourth round: "you are doing it very wrong". The washer and dryer belong
"right next to bedroom 4", in "a space of bedroom 4" taken out of that room, "on the left side of
the passway"; and the dining table, which made "the family room area very crowded", belongs "on the
shared bathroom side of the island".

**The first reading of "on the right of Bedroom 4" was wrong.** It was taken to mean the "W / D"
closet that the architect's sheet SKA002 draws across the foyer's north end from the office, in the
kitchen's south-west corner. The closet was built there and the kitchen's south wall was re-planned
around it. The owner meant a space taken out of Bedroom 4 itself, on the left (west) side of the
"passway": the foyer, which runs north from the front door past Bedroom 4. The closet is now the
room's north-east corner, next to the bedroom door, and opens east onto the foyer. Nothing of the
kitchen closet is left in the model or the data; its change list (`owner_changes_4`) stays in the
Design sheet and says that the fifth round superseded it, and its numbers are in commit ac91072.

### Laundry closet

All numbers are in `bl/revision_spec.py` (`LAUNDRY_*`, new-plan SCENE feet). The Blender revision, the
Bedroom 4 zone, the sweep placement and the web data derive from them.

- **Position and size.** Bedroom 4's north-east corner. Clear inside 3'-0" deep (east-west) ×
  2'-10" wide (north-south): `LAUNDRY_CLEAR`, x 12.085..15.085, z 28.72..31.553, 8.5 sq ft, under the
  room's flat 8 ft ceiling. The north side is Bedroom 4's north wall, the east side the
  Bedroom 4 / foyer wall (`LAUNDRY_HOST_WALL`, shell piece 3338). Two new walls, 0.36 ft thick,
  floor to ceiling: west (the units' back wall, x 11.725..12.085) and south (z 31.553..31.913).
  `laundry_walls()` and `laundry_host_wall()` give the boxes, `LAUNDRY_OUTER` the rectangle over the
  walls.
- **Doors (D17).** An opening 2'-6" × 6'-8" in the host wall, centred on the units
  (`LAUNDRY_DOOR_Z`, z 28.8865..31.3865). A pair of flush white leaves, 1.204 ft each, hinged on the
  two jambs, swung out into the foyer and shown open 160° (`LAUNDRY_DOOR_OPEN_DEG`), nearly flat
  against the foyer wall, where they take 0.58 ft of the foyer's 5.77 ft. The brief said "about
  150°"; at 150 the nearer leaf hides most of the units from further down the foyer. Painted jamb
  liners and head trim like the other interior doors, an oak threshold strip, three black knuckle
  hinges and one bar pull per leaf. `laundry_leaf(side, open_deg)` / `laundry_leaves()` turn the
  leaves about their hinge pins and `bl/laundry.door_hardware` places hinges and pulls from the
  result, so any angle stays consistent.
- **Units.** A stacked front-load pair, washer below and dryer on top, each 27 × 30 1/4 × 39 in,
  facing east, centred in the width (0.29 ft free on each side, 0.38 ft behind for hoses and the
  vent), with a stacking trim between (`laundry_units()`). `bl/laundry.py` models them procedurally
  (round hatch with a chrome ring and dark glass, control strip with a lit display, detergent drawer,
  kick panel) in a local frame and turns that a quarter turn onto the plan: a rotation, not a mirror,
  so the displays read correctly. They are generic models of a typical pair, not a selected product,
  and the Design sheet says so.
- **Services.** On the back (west) wall: a recessed outlet box (`LAUNDRY_HOOKUP_RECESS`,
  z 28.84..29.50, y 3.50..4.10, 0.24 ft deep; the wall is split around it) with valves and hoses,
  the dryer's vent duct to a wall collar at 7.25 ft, a 240 V receptacle. A flush ceiling light sits
  just inside the door head (`LAUNDRY_LIGHT`).
- **The revision** (`revisions.laundry_closet`, after the warp, before `floor_gaps` and
  `skirting_trim`). The host wall keeps its part south of the opening; the return north of the
  opening, the header and the two new walls are copies of it (`_like`), so they carry its paint and
  `scene_index` and bake as walls. The host wall's two baseboards are cut at the jamb liners; new
  runs go on every new face, with a block at the outside corner. An oak patch lies just under the
  floor over the closet's footprint, because the floor slab stops short of the north wall under that
  wall's baseboard.
- **Bedroom 4** is L-shaped: 14'-10 3/8" × 8'-0" overall as before, less 3'-4 3/8" × 3'-2 1/4" for the
  closet and its two walls (108.15 sq ft, 118.87 before). Bed, nightstand, rug and pendant stay. The
  desk group moved out of the corner into the niche on the north wall, between the nightstand and
  the closet's west wall: `bedrooms._b4_desk_x` inverts `relayout.X_FRONT_ROOMS` so that the warp
  lands the desk 0.05 ft off that wall. `bedrooms.bed4_closet_faces`, called by the revision after
  the warp, hangs a slim print on the closet's west face and an oak peg rail on its south face,
  behind the open bedroom door. 5.07 ft stay clear between the desk chair's back and the reach-in
  closet's wall.
- **In the tour.** Room M13 and doors D17 in the Dimensions sheet, the closet's walls and open
  leaves on the plan, the Design view and hero still `LC` (from the foyer's east side, looking
  north-west, Bedroom 4's door on the left), and the sweep `LC` in the foyer facing the doors
  ("Sweep placement" above).
- **Limits.** From the front door the open leaves show but the units do not (they stand 0.46 ft
  behind the wall face); they come into view from about z 40 northward. With the leaves open, their
  pulls face the foyer wall. The dryer vent enters the wall shared with Bedroom 4; a real duct would
  turn up into the attic inside it.

Naming rules the closet depends on: its contents are named `laundry closet ...` (the bake files them
as `base`, the sweep placement looks for `laundry` / `washer` / `dryer` inside `LAUNDRY_OUTER`);
nothing with a glass-named material goes into the `openings` collection (it would get a light
portal); appliance parts are not named "door" (the bake files those under walls), hence "hatch"; the
art on the closet's bedroom faces has no "closet" in its names (the bake would file it as a
built-in).

### Dining table and kitchen

- **The table** continues the island's west end, toward the hall: 6'-0" × 2'-9", built
  x 21.43..27.43, z 21.86..24.61, on the island's centre line, its east end 0.02 ft short of the
  island worktop (x 27.45..33.22). Six chairs, three on each long side (backs at z 20.80 and 25.67),
  none at the ends, no rug, the brass lantern over the middle. From the south chairs' backs it is
  3.21 ft to the tall wall's cabinet fronts (z 28.88), 3.01 ft to the oven's handle and to the
  refrigerator's doors, and 2.81 ft to the refrigerator's handles (seventh round); nothing stands
  west of x 21.43 (the hall line is x 21.2). The floor between the island and the living room is
  open and stays so.
- **How it is placed.** The set is loose furniture: `bl/warp.py` moves its cluster by the shift of
  the cluster's centre and keeps its size, while the island is fitted and shrinks with the room. So
  `kitchen_dining_dining._rect_centre()` states the position on the built plan (`RECT_GAP` short of
  the island worktop's west edge, `kitchen_dining_kitchen.ISLAND`) and carries the centre back to
  the concept plan with the inverse of `relayout.X_HALL`. Keep the set symmetric about the table's
  centre (the lantern's fitted rod is mapped by the same point) and put no recessed can over it (cans
  are loose and would join the cluster). After a change, compare `'dining': {'plan': ...}` in the
  build log with the built objects.
- **Kitchen south wall:** the third-round layout again, west to east: end panel toward the hall
  (x 21.83) | refrigerator bay (21.90..24.82) | oven tower (24.87..27.12) | counter with three
  glass-front uppers (27.22..32.06) | cooktop under the hood (32.07..35.15) | base run to the
  corner. What stands in the bay and the tower changed in the seventh round.
- **Hero stills.** `K0` stands in the hall and looks east along the table to the island and the
  tall wall; `B4` takes in the desk niche.

### Repairs found in review

- **Coplanar slabs.** Two faces of different objects in one plane shade each other in Cycles (a
  darker band with sharp edges) and flicker in the web model. The slab warp had left two such
  overlaps, both in front of the new closet. `revisions.floor_overlap` puts the north edge of the
  oak slab under the Bedroom 4 / foyer row on the south edge of the slab north of it (a wedge up to
  0.16 ft wide across Bedroom 4 and the foyer). `revisions.ceiling_overlap` starts the bedroom-hall
  ceiling on the central ceiling panel's front edge (z 31.24; they overlapped over the foyer's north
  end, x 15.27..21.40, z 28.54..31.24); it runs after `ceiling_seam`, which squares that edge, and
  before the skylight cuts. Both end the two slabs on one line. Offsetting one of them instead
  leaves walls in the air, or two surfaces a fraction of a millimetre apart.
- **Foyer / kitchen wall corner.** The garage's west wall and the kitchen / garage wall each stop on
  the other's centre line, which leaves a 0.18 × 0.18 ft notch, floor to ceiling, beside the
  refrigerator's end panel (`revision_spec.FOYER_CORNER_INFILL`). The kitchen closet had filled it.
  `revisions.foyer_corner` fills it with a copy of the garage wall and lays an oak patch under the
  baseboard at its foot, where the floor slab's skewed edge stops short of the kitchen wall.
- **Checks to repeat after any change to slabs or walls:** `check_holes.py` (baseline line only); a
  scan for coplanar first surfaces (rays up from 6.9 ft and down from 1.2 ft against each shell
  object separately; flag two objects hit within 0.0006 ft); a fine scan of the changed faces
  (0.012 ft pitch). `floor_gaps` only finds strips its downward probes can reach: a strip under a
  baseboard needs a patch of its own. The scans of this round were one-off scripts and are not in
  the repository.

### Rules that came out of the correction

- A request that places a room is read against the tour's own plan and room names first, the
  architect's sheet second. Where two readings put the room in different places, ask before
  building.
- A room cut out of another room keeps both schedule entries rectangular: the host room's
  `bounds_ft`, width and depth stay, its area and note say what was taken out, and the new room's
  bounds lie inside the host's. Anything that looks a room up by position must take the smallest
  room that contains the point (`build_site_data.room_of`, `viewer.js` `roomAt`). M13's `width_ft`
  is its north-south size, across the doors, and its `depth_ft` the east-west one (the owner's
  2'-10" × 3'-0"); the other rooms' width is their x extent.
- `tools/web/dimension_plan.py` lays the room labels out before the door tags: a tag that would
  cover a label moves across its wall, away from that room (the closet is no bigger than its
  label).

## Sixth round (2026-11-20 afternoon): the primary suite on the architect's sheet

**The suite and the bath that this round built were replaced in the ninth round**, which follows
the architect's Option B. This section is the record of what was asked, what the owner decided
and what was learnt. The rooms as they are built now, with their numbers and constants, are in
"Ninth round". This round's layout is in commit 4597c24: the constants `SUITE_*`, `BATH_*` and
`PRIMARY_BATH_*` of `bl/revision_spec.py` hold Option B's values today, and those that remain
from this round's bath door (`PRIMARY_BATH_NORTH_WALL_Z`, `BATH_DOOR_*`, `BATH_NICHE`,
`bath_door_leaf()`) describe a door and a niche that nothing builds or reads any more. The
Bedroom 3 bathroom's window is as this round made it.

The owner: in "the bathroom in the front bedroom suite" the window in the shower "is too small,
make it vertically larger"; "the walk in closet in the primary bedroom is not correct, you should
refer to the floor plan of sizes.pdf last page for that, there should be a door since it's a small
room"; "refer to the sizes and floor plans for the primary bedroom, bathroom and the walk in closet
to make it more accurate"; and for the primary bathroom "apply the style in styles folder, there is
a image of primary bathroom wall".

### Asked before building

Four points of the request could be built in more than one way. They went to the owner as direct
questions, each with concrete options and one of them recommended, before the long render:

| Question | Recommended | The owner's answer |
|---|---|---|
| How tall the Bedroom 3 bathroom's shower window becomes | sill 3'-0", head 7'-6" | as recommended |
| Whether the primary bath is rebuilt to the sheet's layout | yes | yes: shower north-west, toilet south-west, double vanity on the south wall, door at the east end of the north wall; the skylight moves with the shower, the west window to the sheet's place, 3 ft wide |
| Whether the primary bedroom's second west window (W14), which the sheet does not show, goes | remove it | **keep it** |
| Where the stacked stone of the wall image goes | the two shower walls | **the vanity wall** (the south wall, behind the vanity and the mirrors); plain tile in the shower (cream then, white since the seventh round) |

Two of the four recommendations were wrong. The answers override everything else, the sheet
included (W14); where the answers and the request are silent, the sheet decides. The first, the
third and the fourth answer still stand after the ninth round: the Bedroom 3 bathroom's window,
both west windows of the bedroom (Option B draws both), and the stone on the vanity wall, which
was the east wall in the ninth round and is the north wall since the tenth. The second was
overtaken by Option B's layout.

### Primary suite (as this round built it; replaced in the ninth)

The clear sizes of the primary bedroom (11'-1" × 12'-3") and the primary bath (9'-6" × 7'-2")
already matched sheet SKA002. The 8'-0" zone between them (z 12.835..20.835), one open area with
wardrobes until the fifth round, became two rooms as on that sheet:

- a **walk-in closet** (M05, sweep C0), 6'-1" × 8'-0", behind a new 5 in wall (x 6.308..6.725)
  with a pocket door centred on the closet (D18, z 15.585..18.085, the leaf sliding south), hung
  on its north, west and south walls with a drawer tower in the middle of the west wall;
- a **vestibule** (M14, sweeps S0 S1), 4'-7" × 8'-0", open to the bedroom over its whole width
  under a header (D10), with the sheet's "(E) 30X22 ATTIC ACCESS" as a flush panel on its ceiling
  and one mirror on the closet wall;
- a **suite entry** (D09), a 2'-8" opening with a flush sliding panel on a slim black track on
  the hall face. It stood 1'-8" south of its place on sheet SKA002 (z 15.21..17.877 against
  13.56..16.20): this model has Bedroom 2's entry alcove (the concept's layout, z 12.835..14.75,
  behind the doorless opening D12) where that sheet has hall, and the hall begins at z 15.11.
- The **bedroom** was furnished as drawn: a king bed with its headboard on the west wall between
  the two west windows, a nightstand each side, a rug, nothing on the east wall. Both west
  windows stayed, **W14 by the owner's decision**, although sheet SKA002 shows only W15.

What of it holds after the ninth round:

- **The bedroom's furniture stands where this round put it**, and the rule that nothing on the
  west wall rises above the sills where glass is behind it ("Ninth round", "Bedroom").
- **The attic hatch** (`SUITE_ATTIC_HATCH`; nothing is cut) is where it was: it lies inside the
  vestibule's ceiling.
- **Read a pocket door by its jambs.** The brief of this round had the closet door at the wall's
  south end, sliding north: it had taken the leaf, which sheet SKA002 draws open inside its
  pocket, for the opening. At 1200 dpi that sheet shows a full jamb, a split jamb 2'-6" south of
  it, and the leaf in a pocket sleeve beyond with its nose out. (Option B does draw that door at
  the south end of its wall, sliding north.)
- **How far a pocket leaf shows:** 0.30 ft out of the pocket (`SUITE_CLOSET_LEAF_SHOWN`,
  `SUITE_BATH_LEAF_SHOWN`; sheet SKA002 draws about 0.27), which leaves a 2.17 ft passage. "About
  a third out" would leave 1.67 ft, and the sweep placement, which floods the floor with a 0.9 ft
  body radius on a 0.25 ft grid, needs about 2.05 ft to pass a door.
- **How it is built:** new walls are copies of an existing wall (`_like`: same `scene_index`,
  baked as a wall); the revision raises when a wall is not where the spec expects it; the
  fit-out's audit (`notes` on the `revisions:` line) must stay empty.
- **Names and a repair.** New wall and door parts are called `Primary closet ...` and
  `Primary suite entry ...` (since the ninth round also `Primary bath ...` and `Hall closet ...`);
  the SCENE's "Walk-in closet pocket ..." door pieces belong to Bedroom 3's closet, and shell
  piece 1833, "Walk-in closet — west wall", is the west wall of the primary closet and of the
  bath's north end. On the hall face of the suite wall, Bedroom 2's entry header stopped
  0.113 ft short of the wall, a slot from 6'-8" to the ceiling that the old door's casing had
  hidden; it runs to the wall (`SUITE_BED2_HEADER`).

### Primary bath (as this round built it; re-arranged in the ninth)

Until the fifth round the room was mirrored north to south. Two things changed at once.

**Layout, after sheet SKA002** (replaced by Option B's in the ninth round). Door D08, a 2'-6"
leaf hinged at the east end of the north wall, from the vestibule; a 5'-0" × 3'-0" curbless
shower in the north-west corner with a niche in the north wall and a linear drain, under the
skylight W20 of the second round, which moved with the shower; the toilet in the south-west
corner; the 6'-6" double vanity along the south wall; window W13 at that sheet's place, 3'-0"
wide (z 22.89..25.89), with the owner's vertical size of the third round, a 2'-0" sill to the
ceiling, a transom at 6 ft and its mullion on the shower's south glass line.

**Style, after `styles/primary bathroom wall style.jpg`** (rustic, warm, low saturation), with the
stone where the owner put it, on the vanity wall, and since the seventh round with white walls
where the image and this round had green boards ("Seventh round"). The style is what the ninth
round kept; where each piece stands now is in "Seventeenth round". Materials are
`Z_baths_primary_*` (`baths_primary_mats.py`).

- Vanity wall (the south wall in this round, the east wall in the ninth, the north wall in the
  tenth and eleventh, the east wall from the twelfth to the sixteenth, the north wall again
  since the seventeenth): stacked natural
  stone over the full width and height, in true displacement (Poly Haven Rustic Stone Wall 02;
  `STONE_SIZE`, `STONE_STRETCH` and `STONE_MID` set the size of the stones and the flush sandy
  mortar bed). On it two oak-framed mirrors, and above them a rough dark timber beam with an
  enamel lamp over each basin.
- Shower: plain matte white tile, 24 × 48 in, on its two solid walls, a white mosaic floor,
  off-white stone trims and low-iron glass. No stone, nothing glazed.
- Other walls: the house's plain white painted wall from the floor to the ceiling, above a
  5 5/8 in base of the shower's tile; the house's white ceiling, with one timber beam across it.
- Floor: quiet warm-grey stone, 24 × 24 in, no pattern. Fittings in brushed nickel. A timber shelf
  on iron brackets with bottles, a botanical print and a trailing plant; striped towels, a cactus
  in a zinc pot, a fringed mat.
- Finishes take room: the shower tile and the tile base 0.065 ft on a wall, the stone up to
  0.15 ft, so the toilet's tank stands 0.19 ft off the structural wall it backs onto.
- What differs from the image: the walls beside the stone are white, not green boards (the
  owner's seventh round); the room is lit by daylight with the lamps as warm accents, the image
  by one lamp at dusk; the stone's courses are more regular; the floor is lighter; the window
  has a white frame with grid bars, like the house's.

The room is fitted out by `baths_primary.build_room` after the warp (see "Which plan" in the code
contract), so its patterns are laid out on the built room: tile courses start at the floor and the
niche's sill sits on a joint, the floor grid is centred on the room.

### Bedroom 3 bathroom: the taller shower window

W11 on the west wall keeps its 3'-0" width, its frosted glass and its two-sash frame (black in
this round, white with grid bars since the seventh). Sill
3'-0", head 7'-6" (`BED3_BATH_WIN_Y`; 5'-0" and 7'-0" before), measured from the house's floor
datum; the bath's tile floor is 0.1 ft higher. `revisions.bedroom3_bath_window` moves the wall
below and the header above, stretches frame and pane, and checks the bath zone's tile, jamb
returns and sill against the opening.

- Two old defects showed in the taller window and are repaired in it. The shell's pane stops 0.03
  to 0.04 ft short of each jamb section, a clear slit beside the frosted glass; the pane now runs
  into the jambs. (Every other window still has the slit, harmless where it shows sky.) And the
  quartz sill, named "stool", was moved by the warp as loose furniture and stood 0.18 ft off the
  opening; as `A3 window return sill` it is reshaped with the wall.
- The window has no shade and got none: privacy rests on the obscured glass, with the sill now at
  hip height in the shower.
- On the west facade its head stands 6 in above the heads of the bedroom windows beside it. That
  is the size the owner confirmed.

### Sweeps, pins, renders

- 49 sweeps and 58 links in this round (52 and 67 since the seventh). Placed with `--keep`: 43
  stayed; C0 moved to the middle of that closet's aisle and S1 in front of that bath door; P2
  to P5 were new, on the bedroom floor the bed left uncovered when it moved to the west wall,
  and they stand there today. The suite's links of this round: T2-S0 through the suite entry,
  S0-P0, S0-C0 through the pocket door, S0-S1, S1-A0 through the bath door (today's: "Sweep
  placement" above).
- The nine suite sweeps got new pins, solved from probes of the new rooms with all other pins
  fixed (README, "Re-render a subset"): an enclosed closet and a re-furnished bedroom do not fit
  the exposure of the rooms they replace.
- Rendered again: 32 of the 49 panoramas; the hero stills (the cameras of `primary` and `A0`
  were re-aimed); the bake; all 32 exterior frames, because the two changed west windows (W11,
  W13) and the moved skylight show on the facade and on the roof.

### Process notes

- **Ask before a long render, and offer a recommended answer to each question.** A choice the
  request leaves open (how tall, which wall, the sheet or the tour as it stands) goes to the owner
  as a direct question with concrete options before the render: a round costs about two and a
  half hours of rendering, and the fifth round was the price of not asking. A recommendation speeds
  the answer; it is a guess, not a decision. This time two of four were wrong (W14, the wall the
  stone goes on), and both would have been built wrong without the question.
- **Read a door off the sheet by its jambs and its pocket**, not by the leaf, which is drawn open,
  or by the wall hatch, which runs through every opening on this sheet. Read at 1200 dpi before
  writing a number into a brief.
- **Where the model cannot follow the sheet, say so in the tour**, not only in notes: D09's type
  in the Dimensions sheet and the round's change list stated the 1'-8" and its reason. Both
  texts were computed from the spec, so they went when the entry moved: in the ninth round it
  stands where Option B draws it, and D09's type says only what the door is.
- **A room that must sit on the sheet's lines is fitted out after the warp**, in plan feet. The
  warp moves loose pieces in clusters and decides by name what is loose; that is fine for
  furniture in a room and wrong for a glass line that has to meet a mullion.
- **A door that moves keeps its SCENE leaf**: the old leaf box is moved in place, because the plan
  draws every box of group `door` and objects are never removed. `tools/web/dimension_plan.py`:
  a door tag with a room label on both sides of its wall (D18, between the closet and the
  entry nook) slides along the wall to the nearer end of those labels.

## Seventh round (2026-11-21): refrigerator, white windows, white bath, no fireplace, north light

The owner: "put the refrigerator next to the microwave, there is no refrigerator now"; "Set all
windows to white color, and it should have grid line for these windows"; "The walls in primary
bathroom, it's not coherent, some of the wall are green, make it coherent be removing these green
walls and set it to white"; "Seal off the fireplace so that we could put sofa on the fireplace
side, and put a TV on the other side of the wall so that we could watch TV"; and in a second
message: "I think the light is not correct in your model, the yard is facing north".

**The exterior was asked for and set aside.** With the first message the owner asked for an
exterior after 1073 W McKinley Ave, then wrote "forget the exterior now". No photos of that house
were found online. Roof, massing, entry and facade are as they were; outside, only the white
frames and grid bars are new. The round's change list in the Design sheet says so.

How each sentence was read went to the owner before the build, and there was no objection. No
wall and no opening moved: every number in the Dimensions sheet is as it was.

### Refrigerator and microwave

The refrigerator was integrated: greige shaker panels at the hall end of the kitchen's tall wall,
beside a tower of two wall ovens. The owner read the panels as a pantry and the tower's upper
unit as the microwave.

- The bay (x 21.90..24.82) is open to the wall and holds a stainless French-door refrigerator
  with a bottom freezer drawer: 34.8 in wide, 70.6 in to the hinge covers, the case flush behind
  the cabinet fronts (z 28.88), the door faces 0.20 ft in front of them and the handles 0.40 ft.
  Above it a two-door cabinet from y 6.03, on one line with the tower's top door.
- The tower's upper unit is a built-in microwave in a 27 in trim kit (y 3.92..5.50; black glass
  door, control strip with a lit clock), over the unchanged wall oven (y 1.60..3.78). The
  refrigerator's door edge is 0.7 in from the trim kit. All three share the library's `stainless`.
- **Fitted, in plan feet.** The relayout map's slope changes inside the bay, so a refrigerator
  written in concept feet comes out lopsided. `_refrigerator()` and the cabinet doors over it are
  dimensioned on the architect's plan through `kitchen_dining_cabs.PlanFace` (the inverse of
  `relayout.X_HALL` / `Z_RIGHT`), and every part is named `kd refrigerator ... panel`, which
  `bl/warp.py` treats as fitted. Keep the warp's loose words out of those names (`fridge`,
  `freezer`, `handle`, `pull`, `hinge`, `post`, `bar` ...). The microwave is loose like the oven,
  as `kd microwave oven ...`: "microwave" alone contains the fitted word "wave".
- **Departures.** 34.8 in, not a 36 in unit: the bay is 35.1 in and nothing else was to move.
  The handles are brass like the kitchen's hardware and the oven's since the third round
  (`APPL_HANDLE = 'stainless'` turns all three). The walkway from the south chairs is 2.81 ft at
  the refrigerator's handles (3.06 ft at the old pulls).
- The `K0` still is aimed 5° further right, so that the refrigerator is whole in the frame.

### White windows with grid bars

One late revision on the built model, `revisions.white_windows` (numbers `WINDOW_*` in
`bl/revision_spec.py`). A window is every upright pane of `glass_clear` or `glass_frosted` in the
`openings` collection whose name has no "skylight", whoever built it: no window builder was
edited, and a window added later is covered. How to change a grid: README, "Change a window's
grid".

- **White.** Every frame piece in `openings` that carried `black_aluminum` (heads, sills, jambs,
  mullions, transom bars, the stiles and rails of the slider and of the garden door) takes the
  new library material `window_white` (#f5f4f1, satin). So does the slider's pull bar
  (`WINDOW_WHITE_ALSO`; the list also names the stool and the mullion post of the primary
  bath's tall window, which the ninth round removed: those two patterns match nothing now),
  and in the kitchen zone W08's casing and stool. Not touched: the skylights' frames, shower glass, mirrors, cabinet glass, the
  garage door and its lites, the front door, shades and curtains, the charcoal fascia.
- **Bars.** 7/8 in wide, 0.03 ft proud of each face of the glass, chamfered. A bar is one piece
  through the pane, so no bar face lies in a glass face. Vertical bars run through, horizontal
  bars between them, and all end inside the frame members; where a sash is shallower than the
  bars are proud (the slider, the garden door) they stop just inside it. The panes stay light
  portals. The bars take at most 5 % of a room's light (0.07 stop).
- **The lite rule.** The house's lite is 14 × 16 1/2 in (`WINDOW_LITE`). Each daylight opening,
  the glass between two frame members, gets the whole numbers of columns and rows that bring its
  lites closest to that (in log space), with no lite wider than 1.2 × its height. The sashes of
  one window share their rows. An upper tier lower than 0.6 × the tier under it is a transom:
  one row, the columns of the sash below. So the bars run on in line across mullions and
  transoms, and windows of one height have their bars at the same heights round the house.
- **W08** keeps the 2 × 4 lites per sash it had as a black steel window, after the owner's
  `styles/kitchen window.jpg` (`WINDOW_GRID_KEEP`); the rule alone gives 2 × 3.
- **Repairs on the way.** The centre mullions of W02 and W11, which the warp had left 0.13 and
  0.18 ft off centre, are back in the middle (`WINDOW_MULLION_CENTRE`): with a grid the two
  sashes would show lites of two widths. The bay's three roller shades stood outside the glass
  or askew to it, and the cassettes of W10 and W12 reached into the bars' depth: each is set
  square to its pane, 0.01 ft on the room side of the bars.

Each window's grid is in `WINDOW_GRIDS` (`apply_revisions_web.py`, checked against the build with
`--check-grids`) and, with its lite sizes, on the `revisions:` line of every build: for example
1 × 3 lites per sash in the narrow east and west windows, 4 × 5 in the living room's rear glazing.

**Departures.** The lite is not one size (10.6 to 17.3 in wide, 12.7 to 17.6 in tall), because
the sashes differ. (Until the ninth round the range was 10.6 to 18.1 in by 12.7 to 24.4 in:
W14 had two stacked sashes and so only a cross of bars, with lites 15.4 × 24.4 in, and the
tall W13's unequal sashes gave the 18.1 in. As Option B's casement W14 has one sash with 2 × 3
lites of 13.2 × 14.6 in, like W15; W13 over the tub has 3 × 2 of 14.8 × 15.8 in.)
The frames are the old slim profiles, so a two-sash window reads as one grid. D14, a hinged
glazed door, is treated as a window. W08's casing and the slider's pull are white although the
request names the windows.

### Primary bath: white, with one stone wall

- Removed: the grey-green board wainscot, its cap rail, and the cream plaster skins on walls
  and ceiling, with their materials.
- Every wall except the vanity wall is the shell's own painted wall (`paint_wall`, the house's
  wall white) from the floor to the ceiling; the zone builds nothing on it. At the floor runs a
  5 5/8 in base of the shower's tile, 0.065 ft thick: it covers the shell's skirting (which in
  this round's room had gaps where an older door and window had been). The ceiling is the
  shell's, at y 8.0.
- Shower: matte white tile, a white 2 × 2 in mosaic floor, off-white stone threshold and sills,
  white edge profiles where the tile ends, and low-iron glass (`baths_primary_kit.glass_panel`):
  through the house's `glass_clear` the white tile read pale aqua.
- Kept: the stacked stone, both beams, the mirrors, the vanity, the lamps, the shelf, the floor,
  the fittings and the layout (the sixth round's then; Option B's in the ninth and the owner's
  marked plan since the tenth, with the same pieces).
- What remains uneven: the white is warmer near the two 2900 K lamps and dimmer beside the
  stone (bounced light, not paint). The door's jamb liners stand 0.085 ft proud of the painted
  wall on the bath side (`SUITE_BATH_DOOR_LINER_PROUD` since the ninth round's pocket door;
  the number was sized for the wainscot and must stay at least 0.065, because the base ends on
  the liner). The shelf's green bottle and the plants stay.

### Living room: no fireplace, sofa east, television west

The fireplace was a mass that the living zone built in front of the east wall: stone surround,
firebox, flames, a walnut ledge. The wall behind it was never cut and the shell has no chimney.
So the zone no longer builds it (`living_fireplace.py` and `living_fire_mats.py` are gone), and
the east wall is the shell's painted wall with one unbroken baseboard.

- **Furnished as the architect's sheet draws it**, on the axis z 8.05. The sofa stands against the
  east wall (z 4.40..11.70), facing west, under the south-east window and below its glass, with a
  side table and a lamp at each end and the canvas over its south half. Opposite, on the west
  wall, a 75 in television (z 5.31..10.79, y 2.32..5.44; dark, not emissive) over a low white-oak
  console (z 4.30..11.80). A round coffee table on a round rug, one armchair to the north-west, a
  money tree beside the console, twelve cans in an even field of 4 × 3. Every position is in
  the docstring and the constants of `living.py`.
- Clear: 7.58 ft between the coffee table and the console (the walk from the dining area to the
  garden door), 4.50 ft between the rug and the console, 2.33 ft between the armchair and the
  rear glass; every line from a sofa seat to the screen. Furniture covers 55 of the room's
  249 sq ft (71 before).
- **In plan feet, under one root.** `living.py` is written in SCENE feet on the architect's plan
  and builds with the other zones; every object hangs under the Empty `TG living root` at the
  origin, and `bl/warp.py` skips objects named `TG ...` and objects with a parent. `build()`
  measures the clearances on the built meshes and lists in `notes` what does not hold.
- **Departures from the sheet and the request.** The sofa is 7.3 ft long (7.9 before), to stand
  on the sheet's z 4.4..11.7. The rug and the coffee table are new, round as drawn. One armchair
  instead of two, at (30.4, 3.75) and not at the sheet's (33.5, 2.3), where it would stand 0.9 ft
  from the rear glass and on sweep L1; it stands in front of the west rear glazing, 2.33 ft off
  it. The television is 75 in; the sheet's symbol is about 69 in. The canvas is smaller and
  hangs over the sofa's south half, because the window takes the north half. The floor lamp, the
  pampas and the ledge's vases are gone; the tree moved from the north-east corner to the west
  wall. The sheet's "(N) SKYLIGHT" over the sofa is not in the model and was not asked for.
- The still `living` looks north from (30.9, 4.8, 20.3): the television wall on the left, the
  rear glass, the sofa wall on the right. The Design sheet has no view of the living room.

### Daylight: the yard faces north

The plan was oriented correctly (garden = north = SCENE −z) and so was the sun lamp: azimuth 128°
clockwise from north, elevation 42°, a late-morning sun near an equinox in Sunnyvale, with the
house's shadow on the near lawn. The sky was wrong. `_hdri_sun_rotation()` took the equirect
image's centre column for −X; Cycles has it at +X. The HDRI's glow therefore stood at azimuth
−52°, in the north-west over the garden, exactly opposite the lamp, in every published render
with this sky.

- **Fix:** one line in `bl/lighting.py` (the Mapping rotation goes from 183.77° to 3.77°). The
  physical-sky fallback had an error of the same kind (the Sky Texture's `sun_rotation` is a
  compass azimuth; the code took it counter-clockwise) and is corrected too; it was in no
  published image. Sun azimuth, elevation and strength are unchanged.
- **The sky is now measured:** every build renders the finished world alone, logs where its
  bright side stands against the lamp and stops on a mismatch (README, "How the look is
  controlled").
- **A north-facing yard, checked by ray casts on the built model** (28 panes, 600 points each):
  no direct sun through any north or west pane. Sun enters through the four east panes (living
  room ×2, dining, kitchen), the bay's centre and east sashes, the window above the front door
  and the four skylights (three since the ninth round, which removed the primary bath's; since
  the tenth another three: primary bath, dining area, foyer). The
  rear facade and the deck by the house are in open shade; the one lit patch on the deck is
  the east window's beam leaving through the glass corner.
- The sky over the garden is half as bright as it was, so the north rooms lost sky fill and
  every pin of the earlier runs was stale.
- Left as it is: the HDRI's own sun stands 48° up, the lamp 42° (the azimuths agree).

### Sweeps, pins, renders

- 52 sweeps, 67 links. Placed with `--keep`: 48 stay and none moves; L5 goes (it stood where the
  sofa is); L6 to L9 are new, all in the living room: L6 at the rear glazing behind the armchair,
  L7 between the console and the coffee table, L8 at the room's south edge, L9 in the corner
  north of the sofa. The round coffee table stands on the old link L0-L1; the bridge rule placed
  L6 to rejoin L1 before the fill added L7, which joins it as well. The layout was kept as the
  tool made it.
- Close stops: L0 is 0.93 ft from the coffee table's rim (the limit for a kept sweep is 0.9),
  L6 and L9 are 1.2 ft from the rear glazing's grid bars, K4 is 1.48 ft from the refrigerator's
  handles.
- Opening views (`OPENING` in `apply_sweeps.py`): L7 (yaw 85°, pitch −4°) the sofa wall; L8
  (0°, −4°) the television on the left, the rear glass, the sofa on the right; D0 (−172°, −3°)
  across the dining table at the refrigerator and the microwave.
- **The reel.** The "Living room" card is L8 (`HIGHLIGHTS` in `apply_revisions_web.py`). It was
  L0, which stands in front of the sofa and looks at the television with the sofa behind the
  camera. `build_site_data.py` enters an open space on its card of the reel, so the living room's
  name on the floor plan opens L8 as well; W03, W04 and D14 in the Dimensions sheet still stand
  on L0. The "Open living area" card, D0, now shows the refrigerator and the microwave. The
  "Kitchen" card, K0, still opens east along the work aisle, with the refrigerator behind the
  camera.
- Rendered again: everything. All 52 panoramas, the hero stills (the cameras `K0` and `living`
  changed), the bake and the 32 exterior frames, with pins from a fresh probe; the smoothing
  needed `--move-kelvin 2600`, and the outdoor sweeps' white balance was pinned by hand (README,
  "Render everything again").

### Process notes

- **Measure what a formula sets.** The sky stood half a circle off until the owner said so,
  because its rotation was derived and never compared with the lamp in a picture. The build now
  measures it and refuses a mismatch.
- **A finish that runs through the whole house is one late revision on the built model**, found
  by collection and material, not an edit in every builder.
- **Before removing a thing, find who builds it.** The fireplace was the zone's furniture in
  front of an uncut wall: no revision, no wall repair.
- **Where two places state one fact, a tool compares them.** The Dimensions sheet's texts give
  each window's grid, which the build computes: `apply_revisions_web.py --check-grids`.
- **The owner's words name what they see.** A panelled refrigerator was "no refrigerator", the
  upper oven "the microwave": the answer was to make the thing read as what it is.

## Eighth round (2026-11-24): withdrawn

After an audit of the model against `sizes/sizes.pdf` the owner asked for every mismatch to be
fixed, and the whole model was rebuilt on sheet SKA002: every wall 5 in thick on the sheet's
lines, Bedroom 2's closet block and hall, the kitchen island, the Bedroom 3 bath, the living
room's rear wall, the roof, the ground levels, 53 sweeps, everything rendered again (commit
afbf829, release 2026-11-25a). The owner on seeing it live: "I don't like the changes you made",
and asked for the last version. Commit fc89edd restored the tree of the seventh round exactly
(release 2026-11-21c: its model, 52 sweeps, panoramas, stills, web model and exterior frames).

- **Nothing of the eighth round is in the model, the data, the page or these documents.** Its
  code, its documentation and its notes are in commit afbf829 and nowhere else.
- The Design sheet's change lists carry it as one line (`owner_changes_8`, `ROUND_8` in
  `apply_revisions_web.py`): "Withdrawn at the owner's request ...". The rounds are numbered
  without a gap, and the next one is the ninth.
- **What it taught, and what binds every round since:** the owner does not want layout or
  decoration changed beyond what they ask. A sheet that differs from the tour is a question for
  the owner, not a list of defects. Change only what the request names; report the rest.

## Ninth round (2026-11-28/29): the primary suite as the architect's Option B draws it

**The tenth round planned this suite again south of the bedroom** (closet, entry nook, hall
closet, bath) and changed the house's skylights; each part below that it replaced carries a note,
and the bedroom, the frame of numbers and the list of what was not applied still hold.

The owner: "there is a new file optionB.pdf in sizes folder, I want you to update the model of the
house based on the optionB.pdf, you should pay more attention to the primary bathroom and the
walkin closet next to it, since I think this is the most importatnt changes. After you are done
with it, don't update the netlify.app so that I can compare these 2 different versions of model".

Option B is the architect's second set (`sizes/optionB.pdf`, six sheets dated Nov 24 2026: SKA004
site plan, SKA005 "(N) FLOOR PLAN", SKA006 elevations, SKA007 and SKA008 axonometrics, SKA009
perspective). Its plan sits at the same place and scale on the page as Option A's. It re-plans
the primary suite south of the bed; outside the suite it mostly draws what the owner had already
decided, or contradicts something the owner had asked for.

### Asked before building

After the eighth round the first question was how far to go. The whole set was compared with the
tour as built, and the owner got two pictures (the suite before and after; the whole plan with
Option B's walls over today's) and four questions, each with a recommended answer:

| Question | Recommended | The owner's answer |
|---|---|---|
| How far the tour follows Option B | the primary suite only | **"Primary suite only"**: bedroom, walk-in closet and bathroom as Option B draws them, plus the small hall closet; every other room, all furniture and the exterior stay as they are |
| Which wall of the bath gets the stacked stone (Option B moves the vanity to the east wall) | the east wall, behind the vanity | "use the design in the optionB pdf". The set draws no finishes, so the sixth round's answer decides: the stone is on the vanity wall, which is the east wall now |
| The skylight over the shower (Option B draws none in this room, and the shower moves) | move it over the new shower | "use the design in the optionB pdf": **no skylight**. The recommendation was wrong |
| The suite's windows (Option B: 4'-0" × 3'-0" over the tub at a 4'-0" sill; two 2'-6" × 4'-0" bedroom windows at 3'-0" sills) | as Option B draws them, white with grid bars | "use the design in the optionB pdf": as drawn. The set is silent on frames and grids, so the seventh round's white windows with grid bars stay the rule |

Told without asking, because the sheet leaves no choice: the bath is reached only through the
walk-in closet; the suite door is hinged and swings into the nook; the closet is smaller (37.5
against 48.7 sq ft) and hangs on two walls instead of three.

### Sheet numbers and build numbers

Numbers: `bl/revision_spec.py`, `SUITE_*` (walls, doors, bedroom windows, hall closet), `BATH_*` and
`PRIMARY_BATH_*` (the bath's inside, its window, the skylight), all SCENE feet. The sheet draws
every wall 5 in thick. This model's partitions are 0.36 ft (4.32 in); only the walk-in closet's
east wall is 5 in. The printed clear sizes are kept, and the outer walls, the hall wall
(x 11.308 / 11.668), the bath's east wall (x 9.725 / 10.085) and the old front wall
(z 28.362 / 28.722) stay where they are. So:

- x as on the sheet;
- z as on the sheet up to the bedroom's south face, 13.225;
- sheet z − 0.057 from there to the closet / bath wall;
- sheet z − 0.113 in the bath.

13'-0" + 0.36 + 5'-0" + 0.36 + 9'-5" = 28.362 − 0.225: Option B's three depths fill the strip
that the sixth round's 12'-3" + 8'-0" + 7'-2" filled, and nothing outside the suite has to move.
On page 2 of the PDF, x = (X − 1107.075) / 18 and z = (Y − 361.808) / 18 in points.

### Rooms, walls, doors

*Replaced in the tenth round, except the bedroom, the depths, the bath's rectangle and the suite
entry's opening: the closet is 6'-1" wide behind a wall at x 6.308 / 6.725 with one door, the nook
is a 4'-7" vestibule, the bath's door is a hinged door from the vestibule, the suite leaf hangs on
the hall face, and the hall closet is the bath's linen niche ("Tenth round").*

| Room | Clear size | x | z | In the tour |
|---|---|---|---|---|
| Primary bedroom | 11'-1" × 13'-0" (was 12'-3" deep) | 0.225..11.308 | 0.225..13.225 | M01, sweeps P0 P2 P3 P4 P5 |
| Entry nook (the vestibule until now) | 3'-2" × 5'-4 3/8" | 8.142..11.308 | 13.225..18.585 | M14 "Entry nook", sweep S0, room id `entry_nook` |
| Walk-in closet | 7'-6" × 5'-0" (was 6'-1" × 8'-0") | 0.225..7.725 | 13.585..18.585 | M05, sweep C0, room id `primary_dressing` |
| Primary bath | 9'-6" × 9'-5" (was 7'-2" deep) | 0.225..9.725 | 18.945..28.362 | M03, sweeps S1 A0 |
| Hall closet (new) | 1.223 × 1.89 ft (1'-2 5/8" × 1'-10 5/8" in the schedule) | 10.085..11.308 | 18.945..20.835 | M15, no sweep: seen from the hall's H3 |

All walls stand to the flat 8'-0" ceiling.

- **Bedroom south wall** = closet north wall: z 13.225 / 13.585, from the west wall to x 8.142
  (shell piece 1836, moved 9 in south and carried east). The header over the old opening (1901)
  is gone: east of x 8.142 the bedroom is open into the nook to the ceiling.
- **Closet east wall** (`SUITE_CLOSET_WALL_X`, x 7.725 / 8.142, 5 in), z 13.585..18.585, in three
  pieces: the door pocket, the header, the return south of the door.
- **Closet / bath wall** (`SUITE_BATH_WALL_Z`, z 18.585 / 18.945): one straight wall from the west
  wall to the hall wall, solid across the nook's south end. The shell's bath north wall (1885
  and its door header 1903) is moved 2'-3" north onto it; a new piece runs on east of the door.
- **Bath east wall** (x 9.725 / 10.085): a new piece carries it north from z 21.015 to the
  closet / bath wall. The shared bath's north wall (1845) keeps its place and ends on it; east
  of x 9.725 it is the hall closet's south wall.
- **Hall wall** (x 11.308 / 11.668): its three shell pieces are reshaped onto the suite entry;
  a header and a south return are new, round the hall closet's door.

| Door | Clear opening | Kind | As staged |
|---|---|---|---|
| D09 suite entry, hall to nook | z 15.428..18.095 (2'-8"), head 6'-8" (`SUITE_ENTRY_Z`) | flush leaf hinged on the south jamb at the nook face, swings west into the nook; three black butt hinges, a lever on each face | open 90° along the nook's south wall, 0.537 ft off it, its tip 0.527 ft from the closet wall (the sheet draws 6 in each) |
| D10 bedroom to nook | x 8.142..11.308 (3'-2") on the line z 13.225, head at the ceiling | no door, no jamb, no header | |
| D18 closet door, nook to closet | z 15.915..18.415 (2'-6"), head 6'-8" (`SUITE_CLOSET_DOOR_Z`) | pocket door in the closet's east wall, the leaf slides north | leaf 0.30 ft out of the pocket: 2.17 ft to walk through |
| D08 bath door, closet to bath | x 5.022..7.522 (2'-6"), head 6'-8" (`SUITE_BATH_DOOR_X`) | pocket door in the closet / bath wall, the leaf slides west, over an oak saddle. **The bath's only door** | leaf 0.30 ft out of the pocket: 2.17 ft |
| D19 hall closet (new) | z 18.945..20.612 (1'-8"), head 6'-8" (`SUITE_HALL_CLOSET_DOOR_Z`) | flush leaf hinged on the south jamb at the hall face, swings east into the hall; bar pull | closed (the sheet draws it 45° open) |

- The suite entry stands where Option B draws it (sheet z 15.485..18.152, `SUITE_ENTRY_SHEET_Z`,
  less the 0.057). The sixth round's entry stood 1'-8" off sheet SKA002, and its sliding panel,
  track and floor guide on the hall face are gone. Bedroom 2's entry alcove is as it was.
- Each pocket door: a full strike jamb, a split jamb at the pocket mouth, split head trim with
  the black track between, a flush pull on both faces and an edge pull, two floor guides. The
  leaves are 2.56 ft wide (the sheet draws 2'-6"): closed, a leaf laps 0.09 ft into its pocket.
- A walk through the suite: hall, hinged door, nook; from the nook north into the bedroom, or
  west through the pocket door into the closet and at once south through the second pocket door
  into the bath, arriving between the tub (west) and the vanity (east). Both closet doors are in
  the closet's south-east corner. The open suite leaf stands in front of the south 0.48 ft of the
  closet door's opening, as the sheet draws it: between the pocket leaf's nose and the suite leaf
  the way into the closet is 1.72 ft wide (1.54 ft at the lever).

**How it is built.** `revisions.suite_rooms` calls `bl/zones/primary_suite_rooms.build` (it
replaces the sixth round's `suite_rooms` and `bath_door`): new walls are copies of existing ones
(`_like`: same paint, same `scene_index`, baked as walls), ends run 0.01 ft into the walls they
meet, shell pieces are checked against the spec before they move, baseboards go on every new
face, with a plinth block at the outside corner of the bedroom's opening. The bath-side faces
carry the shell's baseboard section; the bath's tile base covers it.
`revisions.primary_bedroom_windows` rebuilds the west wall round W15 and W14. Then come the
bath's own steps: `bath_window`, `primary_bath_skylight`, and after the laundry closet
`suite_fit_out` and `primary_bath_fit_out`.

### Bedroom, entry nook, walk-in closet, hall closet

*The bedroom and its windows stand as described; the nook's mirror and can, the closet's hanging,
tower and light and the hall closet's shelves were re-arranged in the tenth round.*

Built by `bl/zones/primary_suite.fit_out` (`revisions.suite_fit_out`), after the warp, in plan
feet. Its audit on the `revisions:` line must stay empty: nothing above the sills in front of
window glass, within 3 ft of the bedroom's east wall, in a door opening or in the swing of the
suite leaf, or in a wall.

- **Bedroom: nothing moved.** Option B draws the bed and the nightstands where Option A drew
  them, so the king bed still stands with its headboard on the west wall on the axis z 6.35
  (headboard z 2.82..9.88, nightstands z 0.81..2.81 and 9.89..11.89, rug, canvas, arch mirror
  and print as they were). The room is 9 in deeper at its south end, so the bed is 0.375 ft
  north of the room's middle. 3.59 ft stay clear between the bed's foot and the east wall.
- **West windows** (`SUITE_WIN_Z`, `SUITE_WIN_Y`): the sheet's "2640 CASE", one casement sash
  each, 2'-6" × 4'-0", sill 3'-0", head 7'-0"; W15 at z 0.694..3.194, W14 at z 10.257..12.757
  (they were 2'-10" and 2'-10 1/2" wide above 2'-6" sills, at z 1.107..3.937 and 9.197..12.071).
  Both are built alike: painted liners through the wall, a white stone sill, a slim white sash,
  one pane of 2.20 × 3.65 ft with 2 × 3 lites, a folding operator and a lock; each sash is
  hinged on the stile away from the bed (`SUITE_WIN_HINGE`). The pier between them is 7.06 ft
  (z 3.194..10.257), as wide as the headboard, which reaches 0.37 ft in front of W15 and stops
  0.38 ft short of W14. Nothing on that wall rises above the sills where glass is behind it:
  the headboard is 2'-4 1/2" high, the nightstands 1'-4 3/4" with small dome lamps. The roller
  shades are refitted between the new jamb liners.
- **Entry nook.** The vestibule's black-framed mirror hangs on the closet wall north of the
  closet door (x 8.14..8.21, z 13.725..15.495, on the door's pocket); one recessed can at
  (9.725, 17.2); the switch on the east wall north of the suite door. The attic access hatch
  (`SUITE_ATTIC_HATCH`, x 8.65..10.49, z 13.33..15.82; Option B is silent, Option A drew it)
  lies inside the nook's ceiling and stays; its pieces are still named `Vestibule ceiling attic
  access ...`.
- **Walk-in closet**: an L of hanging on the north and west walls only, in the earlier
  finishes (warm-white lacquer uprights, oak shelves, black rods 1.1 ft off the walls, 4000 K
  strips). North wall: a double-hang bay (x 2.87..5.29) and a single-hang bay over a low shelf
  (x 5.35..7.58). West wall: a long-hang bay (z 16.23..18.44). The drawer and shelf tower
  stands across the north-west corner between the two runs, its 1.70 ft front on the diagonal,
  facing the room and the two doors. Nothing on the east and south walls but the door frames.
  A flush ceiling light at (4.95, 17.0) over the free floor (x 2.2..7.7, z 15.5..18.6).
- **Hall closet**: four shelves on cleats (`ps hall closet shelf ...`), no light; its door is
  closed, so the tour shows the door and nothing inside.

### Primary bath

Built by `bl/zones/baths_primary.build_room` (`revisions.primary_bath_fit_out`), which first
carries the bath's floor slab 2'-3" north. The room is entered only through D08, in its north
wall. Every material and fixture type is the seventh round's; only the tub, its filler and the
shower's drain grate are new.

*Re-laid in the tenth round inside the same walls: vanity and stone on the north wall, the toilet
on the east wall, a 5'-0" shower and a compact tub along the south wall, the window 1'-4 1/2"
further south, a skylight again, the door from the vestibule (`BATH_BASINS_Z` is `BATH_BASINS_X`
now).*

- **Freestanding tub** (`BATH_TUB`): a rounded oval 2'-7" × 4'-10", x 0.302..2.879,
  z 19.062..23.895, in the north-west corner, long axis north-south, under the window; white,
  23 in to the rim (`BATH_TUB_RIM_Y`). A floor-standing brushed-nickel filler stands on its room
  side at mid-length (`BATH_TUB_FILLER`, (3.11, 21.4785)), 2.2 ft clear of the door pocket in
  the north wall.
- **Shower** (`BATH_SHOWER`), 3'-0" × 4'-0", x 0.225..3.225, z 24.362..28.362, in the south-west
  corner: frameless low-iron glass on its north side (one fixed panel) and its east side (a
  1.66 ft fixed return at the corner and a 2.20 ft door at the south end, hinged on the south
  wall); the exposed nickel set on the south wall; a tiled niche recessed into the west wall
  (`BATH_SHOWER_NICHE`, z 25.662..27.062, y 4.03..5.23; `bath_window` splits the wall round it);
  matte white tile on the west and south walls; a white mosaic floor behind flush stone
  thresholds; the sheet's centre drain at (1.725, 26.362) as a square nickel grate.
- **Vanity** (`BATH_VANITY`, `BATH_BASINS_Z`): the floating solid-oak slab with its two carved
  basins, 6'-5" × 1'-9", on the east wall from the north wall down (z 18.945..25.362, front at
  x 7.975, top 2'-10"), basins centred at z 20.355 and 23.776, deck taps; over each basin an
  oak-framed mirror on the stone and an enamel lamp under the wall beam.
- **Stone** (`BATH_STONE_WALL = 'east'`): the stacked stone covers the whole east wall, floor to
  ceiling, with the rough timber beam across it at y 6.70..7.34. The north, south and west
  walls are the shell's white painted wall above the 5 5/8 in tile base.
- **Toilet** in the south-east corner, its tank on the east wall, facing west, centre line
  z 26.860 (`BATH_TOILET_Z`), 1'-6" from the south wall and from the vanity's end.
- **Window W13** (`BATH_WIN_Z`, `BATH_WIN_Y`; `revisions.bath_window`): one fixed lite of clear
  glass over the tub and centred on it, 4'-0" wide × 3'-0" high, z 19.478..23.478, sill 4'-0",
  head 7'-0", built like the bedroom's two (liners, white stone sill, slim white sash), glass
  3.71 × 2.65 ft with 3 × 2 lites, no shade. The sixth round's tall window (z 22.89..25.89,
  2'-0" sill to the ceiling) is closed: the wall is solid there, painted inside and stuccoed
  outside. The evergreen screen in the side yard stands in front of the new window
  (`exterior_plants.BATH_SCREEN_Z`, 21.478).
- **No skylight.** W20 (second round: "over the shower"; moved with the shower in the sixth) is
  removed: `PRIMARY_BATH_SKY` is `None`, `revisions.primary_bath_skylight` cuts nothing and
  raises if a piece of it is left. A skylight was a cut into the shell as built, so not cutting
  leaves the ceiling slab and the west roof plane whole. `PRIMARY_BATH_SKY_OLD` is where it was.
- **Ceiling**: the shell's, with the timber beam north-south on the line it has had since the
  sixth round (x 5.63..6.13), re-spanned over the room's 9'-5"; four cans at (2.6, 21.3),
  (7.35, 21.3), (2.6, 26.1), (7.35, 26.1); the exhaust between the two south cans.
- On the walls: the timber shelf with its still life on the north wall over the tub's end, the
  switch and the outlet on the north wall east of the door, the towel bar and the paper holder
  on the south wall; the mat lies along the vanity.

### What follows outside the suite, and nothing more

Compared object by object with the seventh round's build (7262 objects then, 7202 now), 6538 are
identical. Outside the suite's zone (x −0.30..11.70, z 0..28.80) 42 objects differ, every one a
consequence of the suite:

- **The hall face of the suite wall:** the sliding panel, its pulls, track, brackets and floor
  guide are gone (12 objects); the suite door's frame stands 0.218 ft further south; the hall
  closet's door with its frame, hinges and pull is new (18 objects), and a baseboard on the pier
  between the two doors. This face closes the hall's long axis, which is why stops as far as
  the living room see the change.
- **The shared bath's north wall** (1845) and its two baseboards end on the bath's east wall.
  The shared bath itself is untouched: all 107 of its objects are identical.
- **The ceiling slab** over the suite and **the west roof plane** have no skylight hole.
- **The west facade:** three window openings at new places and sizes, stucco where the old ones
  were. No stop stands outside on that side; the exterior frames and the dollhouse show it.
- **One plant:** the evergreen screen, 2.37 ft further north.

No light outside the suite differs. Bedroom 2, the hall, Bedroom 4 and every other room are as
they were.

*Since the tenth round the hall closet's door is gone again, the suite leaf stands on the hall
face, the west roof plane is cut for the bath's skylight, W13 and the evergreen stand 1'-4 1/2"
further south.*

### What the set left open, and what was built

Option B's sheets carry no materials, colours, grids, trim, door heights or light fittings, and
SKA005 does not draw the shower's glass, the tub's filler or anything inside the hall closet.
The rule of the round: inside the suite keep the house's existing look and pieces and arrange
them on Option B's plan; new pieces match their neighbours.

*The tenth round overtook these rows: the stone's wall (north now), the skylight (one again), the
closet's light (22 W) and tower, the door staging, the shower glass, the tub, the vanity's and
the toilet's places, the nook mirror; the bath's 26 W cans, the wall thickness, the window type
and the door heads stand.*

| Left open, or departed from | Built | Why |
|---|---|---|
| Which wall carries the stone (no finishes drawn) | the whole east wall, behind the vanity; the wall beam with it | the owner's sixth-round answer: the vanity wall |
| The skylight | none | Option B draws none; the owner: "use the design in the optionB pdf" |
| **The bath's light** (not in the set, not in the brief) | the four cans keep their places and get a stronger, wider lamp: 26 W, 160° (`CAN_WATTS`, `CAN_BEAM` in `baths_primary.py`; they were 9 W, 120°) | without its skylight, with 0.91 m² of glass instead of 1.41 and 31 % more floor, the room probed 0.85 to 1.0 stop darker than the published bath and read as unlit from the closet. Now 0.08 to 0.22 stop under the published level. More cans with the old lamp did nothing; no new fitting on the ceiling |
| The closet's light | the same flush fitting, 34 W (`CLOSET_WATTS` in `primary_suite.py`; it was 60 W) | the same lamp over 23 % less floor made the closet 0.66 stop brighter than before, and it is the room the bath is entered from |
| **The closet's tower** (the brief: "in the north-west corner") | across the corner on the diagonal (x 0.31..2.87, z 13.67..16.23) | square to either wall it would be hidden behind the first garments of the other run. Hanging therefore starts at x 2.87 and z 16.23 (the sheet's hangers start at x 1.85 and z 15.06) |
| **Door staging** | suite door open 90° as the sheet draws it; both pocket leaves 0.30 ft out, flush pulls showing; hall closet door closed (drawn 45° open) | a visitor sees each door and walks through; a closed, unlit closet shows as a door |
| Wall thickness (the sheet: 5 in everywhere) | partitions 0.36 ft, the closet's east wall 5 in | the printed clear sizes hold and nothing outside the suite moves |
| Window frames, grids, operation, sills and heads | white, with grid bars; casements in the bedroom, a fixed lite in the bath; sills and heads scaled from SKA006 (3'-0" / 4'-0" / 7'-0") | the seventh round's rule; nothing is printed on the elevation |
| Inside sill of W15 | white stone, like W14's (it was painted) | the two windows are one type now |
| Shower glass, door, niche, set, drain | glass north and east, the door in the east side (the only side with floor in front of it); niche in the west wall, set on the south wall; a new square centre drain, the floor flat | the south wall is shared with Bedroom 4 and was not to be cut; the sheet's four falls to the drain are not modelled |
| Tub height, filler | 23 in rim; filler in brushed nickel at mid-length | the bath's fittings are nickel |
| Vanity height, basin line | top 2'-10" as before (the axonometric reads about 3'-0"); basins 1 in forward of the sheet's line (x 8.723), so the deck taps stand behind them; the slab ends in the stone's mortar bed (x 9.673) | the existing piece, turned onto the east wall |
| Toilet | x 7.40..9.53: the tank stands 0.19 ft off the structural wall, on the stone | finishes take room |
| Ceiling beam | north-south as it was, longer | "ceiling as now" |
| Door heads, ceilings | 6'-8" leaves; flat 8'-0" | as the house has them; the axonometrics agree |
| Nook mirror, attic hatch | the mirror on the closet wall's pocket part; the hatch where it was | Option B is silent on both |
| Baseboards | the bedroom's east profile runs on 2.17 ft into the nook, to the suite door's jamb; the bedroom's west baseboard is closed at its joints | a profile that stopped in the middle of a plain wall; two slots that the new window places would show |

In the tour's data, decided here: the nook is called "Entry nook" (the label on the picture the
owner was shown); the hall closet's stop is the hall's H3 and stays the hall's; in the bath A0
stands at the far end and S1 inside the door ("Sweep placement"); the withdrawn eighth round is
one line in the change lists.

### Option B's other differences from the tour: deliberately NOT applied

The owner chose "primary suite only". The comparison of the whole set with the tour (the seventh
round's build) found 52 differences outside the suite's re-plan: in 10 Option B draws what the
owner had already decided, 11 **contradict** an owner's decision of an earlier round, 31 are
plain differences of the sheet (most of them existed against Option A as well). None was
applied. A later round that takes one up starts here, and asks first where it contradicts:

*The tenth round took up two rows, on the owner's own marks: "Kitchen, skylights" (the tour now
has one over the dining area and none over the sink) and "Foyer, skylights" (one, on the east
slope). Every other row stands, Bedroom 3's front window among them.*

*The sixteenth round re-arranged the Bedroom 3 bath on the owner's own request, not after this
table: its vanity is on the north wall since then, where Option B draws it; its door is still
the sliding pocket door D05, 2'-6" wide now, and the room's place is unchanged.*

| Where | Option B draws | The tour keeps | Kind |
|---|---|---|---|
| Shared bath | a skylight 1'-10" × 2'-6" (plan only); a hinged 2'-4" door; a vanity 1'-10" × 1'-11" | no skylight; a framed opening without a leaf; the third round's vanity | plain |
| Bedroom 2, entry and closet | a 3'-3" hall leg, then a hinged 2'-8" door; closet 6'-10" wide with 6'-0" bypass doors | an open entry alcove behind the doorless opening D12; closet 4'-9" wide | plain |
| Bedroom 2, rear window | "EXST." 6'-0" wide, sill 2'-6", head 6'-6" | W02, from a 2'-0" sill to the ceiling | **contradicts** rounds 1 and 3 |
| Living room, rear wall | a 3'-0" door frame and two 5'-0" fixed windows, floor to 6'-8", 5 to 12 in further west | D14, W03, W04, heads 7'-6" | plain |
| Living room, rear landing | 4'-6" × 3'-0" at the door only | the deck, 14'-6" × 3'-0" | **contradicts** round 2 |
| Living room, east wall | one high slider 6'-0" × 2'-0" in the north; a 3'-0" full-height fixed window south of the fireplace; the sealed fireplace's breast 4 in × 5'-0" and a chimney outside | two windows W05, W06; W07 3'-11" wide above a 2'-6" sill; a flat wall, no chimney | plain (sealing the fireplace agrees with round 7) |
| Living room, furniture | sofa and television 1'-2" further north, one side table, no rug | as furnished in round 7 | plain |
| Dining | a table 7'-0" × 3'-6" for eight between the living room and the island | 6'-0" × 2'-9" for six at the island's west end | **contradicts** round 5 |
| Kitchen, island | 8'-0" × 4'-0" (dimensioned 7'-0") with four stools | 5'-9 1/4" × 2'-11 5/8", no stools | **contradicts** rounds 1 and 5 |
| Kitchen, range wall | the range 1'-4" further west under upper cabinets, no hood | cooktop under the hood, glass-front uppers, open shelves | **contradicts** rounds 3 and 5 |
| Kitchen, sink window | "EXST." 4'-0" wide, sill 3'-6", head 6'-6" | W08, three sashes, 5'-11" wide | **contradicts** round 3 |
| Kitchen, skylights | two, 3'-10" × 1'-10" each | one, W16, 3'-6" × 4'-0" over the sink run | **contradicts** round 1 |
| Bedroom 4 (the set's office) | 6 in shallower; west window "5040 SLD", sill 3'-0"; one leaf on the laundry closet; the entry door hinged on the south jamb | 8'-0" deep; W12 4'-3" wide, sill 2'-6"; a pair of leaves; hinge north | plain (closet and door places agree with round 5) |
| Bedroom 4, furniture | a desk in the middle of the room, no bed | the bed across the room, the desk in the niche | **contradicts** rounds 3 and 5 |
| Bedroom 3 bath | vanity on the north wall, a hinged door at the east end of the south wall, the room 3 in further north | vanity on the north wall since the sixteenth round (on the east wall until then); the pocket door D05, 2'-6" wide since that round | plain |
| Bedroom 3 bath, window | "4030 SLD": 4'-0" wide, sill 4'-0", head 7'-0" | W11, 3'-0" wide, sill 3'-0", head 7'-6" | **contradicts** round 6 |
| Bedroom 3 | bypass closet doors; the room 3 in further north; no west window; another hinge side | a step-in closet behind the pocket door D06; W10 | plain |
| Bedroom 3, front window | 8'-0" × 4'-0" in a square box projecting 1'-0" | the canted bay glazed to the floor | **contradicts** round 1 |
| Foyer | a front door with sidelights and a full-width transom; the console on the east wall; the garage door 9 in further north with a step; a raised entry roof | a plain 3'-0" door under W17; console west; flat ceiling with an entry vault | plain |
| Foyer, skylights | two pairs of 1'-10" squares across the ridge | two single skylights on the east slope | **contradicts** round 1 |
| Porch, garage | an arched portal, the porch slab 5 in down; a garage side door, a water heater tank, the floor 11 in down | a flat canopy, level paving; no side door, a wall-hung heater, a level floor | plain |
| Whole house | 5 in 12 roofs with 1'-0" eaves and other ridge heights; the ground 11 in and 1'-2" below the floor; every wall 5 in | the roof and the site as built; partitions 4.32 in, outer walls 5.40 in | plain |
| Primary bedroom, rear slider and landing | a 6'-4" unit with a 6'-8" head; a landing 7'-0" long | W01 6'-8" wide with a 7'-0" head; 7'-4" | plain; unchanged from Option A |

Agreeing already, where Option A differed: the 5'-8" hall without furnace and storage closets, a
hinged rear door with two fixed windows in the living room, no skylight over the living room.
The set is unclear or contradicts itself in places a later round would have to ask about: the
island (drawn 8'-0", dimensioned 7'-0"), the number of skylights (seven on the plan, six on the
site plan, none on the elevations), the foyer's ceiling, whether Bedroom 3's window box opens
into the room, and the roof (the site plan keeps Option A's wing ridge).

### Sweeps, hero cameras, renders

*The places, links and opening views of S0, C0, S1 and A0 and the hero camera `A0` given here were
replaced in the tenth round; the counts (52 sweeps, 67 links) and the bedroom's stops stand.*

- **52 sweeps, 67 links, the same 52 ids.** Placed with `--keep` on the new build: 48 stay; S0,
  C0, S1 and A0 move; none is new or removed, so `publish_panos.py` needs no `--prune` and every
  id that the schedule, the Design sheet and the reel name exists. One link changed against the
  seventh round: S0-S1 went, C0-S1 came. Rules and places: "Sweep placement" above.

  | Sweep | Label | x, z | Opening view (yaw, pitch) |
  |---|---|---|---|
  | S0 | Entry nook | 9.75, 16.25 | −5°, −4°: the bedroom through the opening |
  | C0 | Walk-in closet | 6.5, 17.25 | −70°, −6°: the L of hanging with the tower |
  | S1 | Primary bathroom | 6.25, 20.5 | 170°, −8°: south down the bath: stone wall and vanity, toilet, shower |
  | A0 | Primary bathroom | 5.5, 25.0 | −8°, −8°: back north: window, tub, the door to the closet, vanity on the stone wall |

  P0 and P2 to P5 stand where they stood (the nearest surface below the eye is 1.34 ft at P3 and
  1.35 ft at P4, between the bed, the nightstands and the walls; 1.5 ft or more elsewhere in the
  suite).
- **The reel**: "Primary bedroom" P0, "Primary bathroom" A0, "Entry nook" S0, "Walk-in closet"
  C0 (`HIGHLIGHTS` is unchanged). A0 is also what the room chip, the Dimensions sheet's visit
  for M03, W13 and D08 and the Design view open.
- **Hero cameras** (`data/hero_cameras.json`): `primary` stands back with the deeper room, eye
  (10.45, 4.8, 12.75), aim (2.05, 3.3, 5.5), 88°, so both west windows, the bed and the whole
  slider are in the frame; `A0` looks north from the south-east corner, eye (6.6, 5.1, 27.6),
  aim (4.77, 3.7, 19.0), 95°, exposure bias 0.3: window, tub, the door, the vanity on the stone
  wall. Every such view looks past the corner of the shower's glass, whose edge shows as a fine
  line at the left. No other camera changed.
- **Render list**: 25 of the 52 panoramas, P0 P2 P3 P4 P5 S0 C0 S1 A0, T2 H3 H0 A1 B2 D0 H4 D1
  L8 L3 K2 K0 K3 K4 X0 K1, and one glimpse, L0 (README, "Re-render a subset"); the hero stills
  `primary` and `A0`; the bake; all 32 exterior frames (the west facade, the roof plane, the
  evergreen). The other 26 panoramas see no changed surface and are kept.
- **Pins**: the four moved sweeps carry pins of their old places and the bath is another room
  now, so the suite and T2 have to be probed on the new build and re-solved with all other
  pins fixed (README, same section). What the run did is recorded under "Release and mirror".

### Web data and the page

*The counts and the entries below are the ninth round's; the tenth round's are in "Tenth round",
"Web data and the page".*

- `apply_revisions_web.py` writes the suite from the spec again: README, "Architect's plan and
  the owner's changes", "Web data". 14 measured rooms (M15 new), 18 doors (D19 new), 19 windows
  and skylights (W20 gone), 5376 scene objects; `tour.json` has 18 rooms.
- The change list `owner_changes_9` has seven entries: the scope, the bedroom, the entry nook
  and the suite door, the walk-in closet, the bathroom, its window and the skylight, the hall
  closet. Six entries of rounds one, two, three and six got a clause saying that the ninth
  overtakes them.
- The Design view A0 has a new title and text; it opens "The primary suite follows your
  architect's Option B (optionB.pdf)".
- The plan drawing names both sheets in its source line.

### Release and mirror

- **The Netlify mirror was left on the seventh round's release (2026-11-21c) on purpose.** The
  owner asked for it, to compare the two versions of the model:
  `https://mckinley-house-tour.netlify.app` shows the suite of the sixth and seventh rounds,
  GitHub Pages the ninth. `tools/web/deploy_mirror.sh` was not run in this round; run it only
  when the owner says the comparison is over. *(Still so after the tenth round; and the owner's
  force-push of `main` on 2026-11-30 dropped this round's commit, f185199, from `main`: the
  branch `modern-photoreal-tour` kept it.)*

- **Release:** `2026-11-29a` (GitHub Pages only).
- **Tests:** 161 of 161 browser tests pass on the published tree (2026-11-29, 13 min 26 s).
- **Rendered:** 26 panoramas: the 25 that see a changed surface and the glimpse `L0`
  (`P0 S0 C0 A0 T2 H3 B2 A1 K0 D0 D1 H0 H4 K1 K2 K3 K4 L3 L8 P2 P3 P4 P5 S1 X0 L0`); the other 26
  are the seventh round's files, untouched. Pins: the 26 were probed on the new build; the nine
  suite stops were re-solved with `smooth_exposure.py --fix <the other 43> --move-kelvin 2600`
  (all 65 indoor links inside the limits; `T2` kept its published pin). After the picture check
  `S0` was set by hand to 1.75 stop, between `T2` (1.529) and `P0` (1.916), because the nook
  read 0.3 stop darker than the bedroom on the same surfaces, and `A0` was moved from z 26.0 to
  25.0 so a visitor arriving from `S1` does not face the blank south wall; both were rendered
  again. All ten hero stills were rendered and only `A0` and `primary` published; the bake and
  the 32 exterior frames are new. Render time 127 min for the run and 7 min for the two repeats.

### Process notes

- **After a rejected round, ask how far before anything else,** and show the owner the change
  as a picture: the suite before and after, at one scale, with the way to the bath drawn in.
- **A second sheet is compared with the tour as built, not with the first sheet.** Each
  difference is filed as: agrees with an owner's decision, contradicts one, or plain. Only the
  second kind needs a question; none is applied unasked.
- **"Use the design in the PDF" answers what the PDF draws.** Where it is silent (finishes,
  frames, grids, fittings), the owner's earlier answers and the house's existing look decide,
  and the list of what was decided that way goes into the round's record (the table above).
- **A recommendation is a guess.** The skylight was recommended to move with the shower, as in
  the sixth round; the owner's answer removed it.
- **Taking away a skylight changes the light, and the exposure pins hide it.** Probe a rebuilt
  room against its published level before the review, not after: the bath was the darkest room
  of the tour until its lamps were changed.
- **Stage every door for the walk.** The sweep placement reads the staged leaves from the spec;
  0.30 ft of pocket leaf leaves a body's width with 0.1 ft to spare on each side.
- **A change list quotes what its round built, not what the spec says today.** The sixth
  round's entries read their numbers from `bl/revision_spec.py`; when the ninth gave those
  constants new values the entries would have told a different history. They are literals now.
- **A data tool runs on its own output.** A sentence that takes "it was" from the row it is
  about to rewrite is wrong on the second run. Run every data tool twice and compare.
- **A room nobody stands in owns the sweep in front of it only when that sweep carries its
  name** (`build_site_data.py`): the laundry sweep was placed for its closet; the hall closet is
  merely seen from the hall's stop.
- **A room smaller than its label** gets the label as a callout beside its door
  (`dimension_plan.py`); centred, the label hid the walls beside the room.
- **Which panoramas a change touches is a question for rays on both builds,** pixel by pixel
  from each stop, not for boxes round the change or for the `visible` lists.

## Tenth round (2026-11-30): the owner's hand-marked plan: the suite planned again, three skylights

The owner: "there is a new file newOptionB.jpg, I want you to update the floor plan based on that
image entirely, you should pay more attention to the primary bath and the walkin closet part. Also,
you need to udpate the skylight part", to be finished by noon the same day.

`sizes/newOptionB.jpg` is the architect's Option B plan (sheet SKA005) with the owner's hand marks
on it: black walls, doors and fixtures, red sizes, blue skylight boxes, and white patches where
the owner erased what was printed.

### How the marks were read

Two readers measured the image independently and agreed on every mark (image px =
222.88 + 16.195 x and 190.04 + 16.198 z; 1 px = 0.74 in). A hand stroke places an object to 3 to
6 in, so a written number governs over a stroke. The owner was shown the reading as two pictures:
the sketch beside the reading of the suite, and the tour's plan with its skylights and the drawn
ones.

| Mark | Read as |
|---|---|
| A black band with a zigzag between closet and vestibule; red "6-0" in the closet; red 4'7" with an arrow onto the band | the closet's east wall, placed by the numbers and not by the stroke: 5 in thick at x 6.308 / 6.725 (the sixth round's wall), so the vestibule is 4'-7" as written and the closet 6'-1", one inch over the written 6-0 |
| A leaf and an arc beside that wall | the bath's door: 2'-6", in the bath's north wall, hinged on the west jamb, swinging north into the vestibule (the leaf is drawn standing open, as the owner's other door is) |
| A leaf and an arc in the hall | the suite door: the same opening and hinge jamb (south), the leaf now on the hall face, swinging east into the hall |
| A line with two basins along the bath's north wall | the double vanity on the north wall |
| A brace "}" on the bath's east wall, over the erased hall closet | an open linen niche of the bath where the hall closet was. The one mark that stayed "unsure"; built as read |
| A line with a tick at each end in the west wall | the bath's window, moved south |
| A toilet on the east wall, a box with an X in the south-west corner, an oval in the south-east | toilet, shower, tub |
| Blue box in the bath, "sky" | a skylight, 2'-0" × 3'-6", beside the window |
| Blue box north of the island, no label (5'-11" × 4'-1" drawn) | a skylight, 6'-0" × 4'-0" |
| Blue box in the foyer, "sky" (2'-8" × 4'-0", centred on the foyer's width) | one foyer skylight |
| White patches | erased: all seven skylights of the print, the hall closet with its door, the window over the tub. Option B's pocket door between closet and bath is still printed, but the new wall lands in its opening and the vanity covers it: gone |
| Two thick diagonals across Bedroom 3's front corners | a canted front. Not built: "Deliberately not done" below |

### Asked before building

| Question | The owner's answer |
|---|---|
| How much of the image to build (from the hand marks alone to the whole printed plan) | **"What I drew by hand"**: the primary suite (closet, vestibule, bathroom) and the three skylights as marked. Bedroom 3 keeps the angled bay the tour already has; every other room and all furniture stay as they are |
| Where the door into the walk-in closet is (the sketch draws the new wall solid, and the open bath door stands against its south half) | **"east side of that new wall"**: in the new closet wall, on its vestibule side. Built as a sliding pocket door at the wall's north end |
| Shower and tub share the 9'-6" south wall; as drawn (5'-4" and a 3'-0" oval) no real tub fits | left to the suggestion: a shower 5'-0" × 3'-0" and a compact tub 4'-0" × 2'-4" |

### Rooms, walls, doors

Numbers: `bl/revision_spec.py`, read by the zones, the sweep placement and the web data. The frame
is the ninth round's ("Sheet numbers and build numbers"). Unchanged: the outer walls, the hall
wall, the bath's east wall south of the niche, the bath's south wall, the three depths, and the
bedroom with its windows, sliding door and furniture.

*Since the fourteenth round the closet's door D18 is in the closet's north wall, the bedroom's
south wall, and the closet's east wall is plain ("Fourteenth round"); the closet's wall, door
and tower below are as this round built them.*

| Room | Clear size | x | z | Constant | In the tour |
|---|---|---|---|---|---|
| Walk-in closet | 6'-1" × 5'-0" (was 7'-6" wide) | 0.225..6.308 | 13.585..18.585 | `SUITE_CLOSET_CLEAR` | M05, sweep C0, room id `primary_dressing` |
| Vestibule (the ninth round's entry nook) | 4'-7" × 5'-4 3/8" (was 3'-2" wide) | 6.725..11.308 | 13.225..18.585 | `SUITE_VESTIBULE_CLEAR` | M14 "Vestibule", sweep S0; the room id stays `entry_nook` |
| Primary bath | 9'-6" × 9'-5" (unchanged) | 0.225..9.725 | 18.945..28.362 | `PRIMARY_BATH_CLEAR` | M03, sweeps S1 A0 |
| Linen niche of the bath (the ninth round's hall closet) | 1'-7" deep × 1'-10 5/8" wide, head 6'-8" | 9.725..11.308 | 18.945..20.835 | `BATH_LINEN_NICHE`, `BATH_LINEN_NICHE_HEAD` | in M03's note, not in its rectangle; M15 is gone |

6'-1" + 5 in + 4'-7" = 11'-1", the bedroom's width.

- **Closet east wall** (`SUITE_CLOSET_WALL_X`, x 6.308 / 6.725, 5 in), z 13.585..18.585: 1'-5"
  further west, in three pieces round its door.
- **Bedroom south wall** = closet north wall: ends at x 6.725 (`SUITE_NORTH_WALL_X1`), 1'-5"
  shorter. East of it the bedroom is open into the vestibule over 4'-7" and up to the ceiling
  (`SUITE_BED_OPENING_X`).
- **Bath north wall** (`SUITE_BATH_WALL_Z`, z 18.585 / 18.945): solid from the west wall to the
  hall wall except the bath door. The ninth round's pocket opening (`SUITE_BATH_DOOR_OLD_X`,
  x 5.022..7.522) is closed.
- **Bath east wall**: open over z 18.945..20.835, the niche. `revisions.suite_rooms` still builds
  the ninth round's piece (`SUITE_BATH_EAST_WALL_EXT`) whole; `revisions._bath_linen_niche` alone
  cuts it back to a stub (z 20.835..21.015), sets the head at 6'-8" and carries the bath's floor
  in.
- **Hall wall**: the hall closet's door opening (`SUITE_HALL_CLOSET_OLD_DOOR_Z`,
  z 18.945..20.612) is closed up; the hall face is plain wall with one baseboard.

| Door | Clear opening | Kind | As staged |
|---|---|---|---|
| D09 suite entry, hall to vestibule | z 15.428..18.095 (2'-8"), head 6'-8", unchanged (`SUITE_ENTRY_Z`) | hinged on the south jamb at the hall face, swings east into the hall (`SUITE_ENTRY_FACE`, `SUITE_ENTRY_SWING`); hinges, levers, latch, a baseboard stop | folded back 175° against the hall wall (`SUITE_ENTRY_OPEN_DEG`): the leaf stands at z 18.05..20.64, where the hall closet's door was |
| D10 bedroom to vestibule | x 6.725..11.308 (4'-7") on the line z 13.225, head at the ceiling | no door, jamb or header | |
| D18 closet door, vestibule to closet | z 13.650..15.983 (2'-4"), head 6'-8" (`SUITE_CLOSET_DOOR_Z`) | pocket door at the north end of the closet's east wall, the leaf slides south (`SUITE_CLOSET_DOOR_POCKET`). The closet's only door | 0.30 ft of leaf showing (`SUITE_CLOSET_LEAF_SHOWN`), flush pull: 2.00 ft to walk through |
| D08 bath door, vestibule to bath | x 6.925..9.425 (2'-6"), head 6'-8" (`SUITE_BATH_DOOR_X`) | hinged on the west jamb at the vestibule face, swings north into the vestibule (`SUITE_BATH_DOOR_HINGE`, `SUITE_BATH_DOOR_SWING`), over an oak saddle. The bath's only door | open 90° along the closet wall, 3 in off it (z 16.11..18.53), its lever on a wall bumper; its tip ends 0.13 ft south of the closet door's pocket jamb |
| D19 hall closet; the pocket door closet / bath | removed | | |

A walk through the suite: hall, suite door, vestibule; from there north into the bedroom, west
through the sliding door into the closet, or south through the bath door into the bath's
north-east corner, with the vanity on the right, the niche on the left and the toilet ahead on
the east wall. The closet is no longer a passage.

**Fit-out** (`bl/zones/primary_suite.fit_out`). Closet: hanging on the west wall (double-hang)
and the south wall, rods 1.1 ft off the wall under a top shelf; a drawer and shelf tower on the
north wall (x 2.22..3.62); the flush light at `CLOSET_LIGHT` (4.45, 15.55). Vestibule: the
black-framed mirror on the south wall east of the bath door; one can at (9.017, 17.2); the attic
hatch where it was. Bedroom: nothing moved; only the baseboards of its shorter south wall differ.

### Primary bath

Built by `bl/zones/baths_primary.build_room` (`revisions.primary_bath_fit_out`). Materials and
fixture types are the earlier rounds'; only the compact tub is new.

*The eleventh round re-laid the toilet, the shower and the tub of this list, with the shelf, the
paper holder and the shower's niche ("Eleventh round"); their places below, and the rows "Shower
and tub" and "Shower glass" of the next table, are this round's, kept in the spec as
`BATH_SHOWER_V9`, `BATH_TUB_V9`, `BATH_SHOWER_NICHE_V9` and `BATH_TOILET_V9_Z`. The twelfth
round re-laid the vanity, the stone and the rest of the fit-out ("Twelfth round"): this round's
vanity and stone are kept as `BATH_VANITY_V10`, `BATH_BASINS_V10_X` and `BATH_STONE_WALL_V10`.
The seventeenth round brought the vanity and the stone back to this round's wall, with the
fifteenth round's cabinet, and laid the rest out again ("Seventeenth round"). The room, the
door, the niche, the window and the skylight stand. Of the constants the list below cites,
`BATH_SHOWER_DRAIN` holds the eighteenth round's slot drain now, and `BATH_EXHAUST` is at
this round's place again since the eighteenth, (7.58, 24.53); the window's lower lites are
frosted since then ("Eighteenth round").*

- **Vanity** (`BATH_VANITY_V10`, `BATH_BASINS_V10_X`): the 6'-5" × 1'-9" floating oak slab on the north
  wall from the west wall, x 0.225..6.642, z 18.945..20.695, basins at x 1.81 and 5.23, an
  oak-framed mirror and a lamp over each.
- **Stone** (`BATH_STONE_WALL_V10 = 'north'`): the stacked stone and the wall beam follow the vanity
  to the north wall, from the west wall to a white stop at the bath door's frame
  (x 6.835..6.895). The east wall is white again.
- **Linen niche**: open front, no casing, the hall closet's four shelves (`BATH_LINEN_SHELVES_Y`)
  with towels, the bath's tile base round its three sides.
- **Toilet** on the east wall, tank on the wall, facing west, centre line z 23.80
  (`BATH_TOILET_Z`), x 7.40..9.63.
- **Shower** (`BATH_SHOWER`), 5'-0" × 3'-0", x 0.225..5.225, z 25.362..28.362, in the south-west
  corner along the south wall. Frameless glass: on the north side a 2.2 ft door at the west end
  (`BATH_SHOWER_DOOR_W`) and a fixed panel, on the east side a fixed panel. The niche in the west
  wall (`BATH_SHOWER_NICHE`), the set on the south wall, a centre drain (`BATH_SHOWER_DRAIN`).
- **Tub** (`BATH_TUB`, `BATH_TUB_AXIS`): a compact freestanding oval, 4'-0" × 2'-4", x 5.475..9.475,
  z 25.695..28.028, in the south-east corner, long axis east-west, 24 in to the rim
  (`BATH_TUB_RIM_Y`); the floor-standing filler on its north side (`BATH_TUB_FILLER`). 3 in to
  the shower glass and to the east wall, 4 in to the south wall.
- **Window W13** (`BATH_WIN_Z`): the same 4'-0" × 3'-0" unit (sill 4'-0", head 7'-0", white, grid
  bars), 1'-4 1/2" further south at z 20.85..24.85. The wall is made good inside and outside
  where it stood (`BATH_WIN_V8_Z`); the evergreen outside follows
  (`exterior_plants.BATH_SCREEN_Z`, 22.85).
- **Ceiling**: four cans (`BATH_CANS`) and the exhaust (`BATH_EXHAUST`), every light at least
  1 ft clear of the skylight well (`BATH_LIGHT_CLEAR`).
- On the walls: the timber shelf over the toilet and the paper holder on the east wall, the
  towel bar under the window, the switch south of the niche, the outlet over the vanity's west
  end; the mat in front of the vanity.

### Skylights

The image shows exactly three and erases every other one, so the tour's three went and three
came. `bl/skylights.py` builds them (`build`; `kitchen_dining`, `foyer`, `primary_bath`, called
by `revisions.kitchen_skylight`, `foyer_skylights`, `primary_bath_skylight`).

| Skylight | Clear well | Constant | Roof plane | In the schedule |
|---|---|---|---|---|
| Primary bath, **added** | 2'-0" × 3'-6": x 0.725..2.725, z 21.05..24.55, beside the west window, 6 in off the wall | `PRIMARY_BATH_SKY` | west plane of the bedroom wing | W20 (the room's old tag), stop A0 |
| Dining, **added** | 6'-0" × 4'-0": x 27.67..33.67, z 14.15..18.15, over open floor north of the island | `DINING_SKY` | east plane of the main hip | W21, stop D1 |
| Foyer, **added** | 2'-0" × 4'-0": x 18.75..20.75, z 35.8..39.8, halfway along the foyer | `FOYER_SKY` (one rectangle now) | east slope of the entry roof | W22, stop H1 |
| Kitchen, over the sink run, **removed** | was 3'-6" × 4'-0": x 34.9..38.4, z 23.6..27.6 | `KITCHEN_SKY = None`, `KITCHEN_SKY_OLD` | | W16, retired |
| Foyer, hall end and vaulted entry, **removed** | were x 18.75..20.75, z 31.4..34.4 and z 41.9..44.7 | `FOYER_SKY_OLD` | | W18, W19, retired |

- A skylight is a cut into the shell as built, so a removed one is simply not cut: its ceiling
  and roof plane stay whole, with no patch.
- Each new one: a hole through ceiling and roof on the lining's outer outline (the well plus
  0.12 ft a side), a white lining from the ceiling up to the curb, a metal-clad curb with
  flashing and apron, a black frame, one clear pane with its light portal on the glass. No two
  faces share a plane (the earlier wells showed dark wedges at their rims for that reason).
- What stood in a new well moved: the two dining cans to the row z 19.571
  (`DINING_SKY_CAN_ROW_Z`), 1.30 ft south of the rim; the foyer's slot diffuser to z 33.80
  (`FOYER_DIFFUSER_Z`), 1.77 ft north of the rim. Over the sink run the two cans that the old
  well had displaced come back into the closed ceiling (`KITCHEN_SKY_OLD_CANS_OUT = False`).
- The shared bath has no skylight, as before.

### Decided where the sketch was silent

The rule of the ninth round holds: keep the house's existing look and pieces and re-arrange them.

| Open, or departed from | Built | Why |
|---|---|---|
| The closet wall's inch | 5 in at x 6.308 / 6.725: closet 6'-1" against the written 6-0, vestibule 4'-7" as written | the 4'-7" is written with an arrow onto the wall; the wall of rounds six and seven |
| The closet door (none drawn) | a 2'-4" pocket door at the wall's north end, sliding south behind the open bath leaf | the owner's answer names the wall; the bath leaf parks on its south half |
| Shower and tub | a 5'-0" × 3'-0" shower and a 4'-0" × 2'-4" tub, rim 24 in | the order of sizes the owner drew; left to the suggestion |
| Shower glass (none drawn) | the door at the west end of the north side, fixed panels north and east | swinging out the door meets the window's stone sill at about 78°; it opens fully inward |
| Staging of the suite door | 175°, flat against the hall wall | at 90° it stands across the hall's end. From the hall the folded leaf reads like a second, closed door |
| The brace | an open niche the full depth of the old closet: shelves 1.44 ft deep with towels, one head block at 6'-8", tile base | the hall side becomes plain wall |
| Stone and beam | on the north wall behind the vanity, ending on a 0.06 ft white stop at the door frame | the owner's sixth-round answer: the stone is on the vanity wall |
| Bath skylight | 6 in in from the west wall face (drawn touching the wall) | the roof is only 6 1/2 in above the ceiling at the wall |
| Dining skylight | where it is drawn, over open floor; the dining table is not moved under it | moving the table is the printed plan, which was not chosen |
| Foyer skylight | one unit 2'-0" wide on the east slope, 1'-4" east of the drawn place (drawn 2'-8" wide) | the entry roof's ridge (x 18.35) runs through the drawn box |
| Skylight construction | a low metal-clad curb, the frame 0.21 ft above the roofing, the daylight opening 0.03 ft less on each side than the well | no earlier skylight is left to match |
| Lights beside the new wells | the dining cans on the neighbouring row; the diffuser between the smoke detector and the middle can; the foyer can at (18.33, 38.64) left where it is, its trim 1 5/8 in from the hole | nothing nearer is free; that can is not in the footprint |
| Lamps | closet 22 W (`CLOSET_WATTS`; 34 W in the larger closet); vestibule can 8 W; the bath's cans keep the ninth round's 26 W | the bath with its skylight probes about half a stop brighter than before |
| Vestibule mirror | on the south wall, east of the bath door | the closet wall now carries the closet door and the open bath leaf |
| Closet tower | on the north wall at x 2.22..3.62, not in the corner | the west run's garments reach x 2.12 |
| Toilet, vanity | the tank 0.095 ft off the wall, clear of the tile base; the slab ends in the stone's mortar bed | finishes take room |
| Names in the tour | S0 and M14 are "Vestibule"; the bath's skylight takes its old tag W20, the new ones W21 and W22 | a removed item's tag stays retired |

**A consequence that reaches a room that was to stay as it is:** at the model's one sun position
22 % of the dining skylight's pane throws direct sun onto the living room's television console,
the vase on it and the floor in front. It follows from the skylight where the owner drew it and
was left as it is; whether it is wanted is the owner's call.

### Deliberately not done

- **Bedroom 3's front.** The two diagonals would cut off the front corners and change the street
  front. The owner's answer left them out: the tour keeps the canted bay glazed to the floor
  (first round).
- **The rest of the printed plan.** Under the marks the image is plain SKA005. Its differences
  from the tour are the ninth round's table "Option B's other differences from the tour:
  deliberately NOT applied", which still stands except its two skylight rows (kitchen, foyer),
  now replaced by the owner's own blue boxes. Nothing else of it was applied.
- **A whole re-render.** For the noon deadline only the stops whose view visibly changes were
  rendered: "Release" below.

### Sweeps, hero cameras, renders

- **52 sweeps, 67 links, the same 52 ids.** Placed with `--keep`: 48 stay (all outside the suite,
  and the bedroom's P0, P2 to P5); S0, C0, S1 and A0 move; `publish_panos.py` needs no `--prune`.
  One link changed: C0-S1 went, S0-S1 came. Rules: "Sweep placement" above.

  | Sweep | Label | x, z | Links | Opening view (yaw, pitch) |
  |---|---|---|---|---|
  | S0 | Vestibule | 9.0, 15.75 | P0 C0 T2 S1 | −8°, −4° |
  | C0 | Walk-in closet | 5.25, 14.75 | S0 | −130°, −6° |
  | S1 | Primary bathroom | 8.25, 20.5 | S0 A0 | −97°, −3° |
  | A0 | Primary bathroom | 4.75, 23.0 | S1 | −38°, −2° |

  *From the twelfth round to the sixteenth S1 opened at (−146°, −10°) and A0 at (108°, −13°)
  ("Twelfth round"); no stop moved. Since the fourteenth C0 stands at (4.25, 14.5), links to P4
  instead of S0 and opens at (−150°, −8°) ("Fourteenth round"). Since the seventeenth A0 stands
  at (2.0, 23.5) and opens at (25°, −5°), and S1 opens at (−172°, −10°) ("Seventeenth round");
  the next paragraph is this round's.*

- **C0 has 1.11 ft to the nearest surface** (the north wall's baseboard, behind the camera in
  its opening view), under the 1.5 ft the other suite stops have: the closet's free floor is
  2.9 ft deep. The links T2-S0 and S0-C0 pass a body 0.10 ft wider than the 0.9 ft the tool
  walks, so a closet leaf staged further out than 0.30 ft loses the closet's link first.
- **The reel** is unchanged (`HIGHLIGHTS`): "Primary bathroom" A0, "Entry nook" is now
  "Vestibule" S0, "Walk-in closet" C0.
- **Hero camera `A0`** (`data/hero_cameras.json`): eye (8.9, 5.1, 22.6), aim (2.2, 4.4, 22.9),
  98°, exposure bias 0.3: shower, window, the skylight, the vanity with both mirrors on the
  stone wall. `primary` and the other cameras are unchanged. *(The eleventh round moved this
  camera into the doorway and the twelfth re-aimed it: "Twelfth round". The seventeenth set it
  again: `data/hero_cameras.json`.)*
- **Which panoramas the change touches** (rays from every stop on both builds, and the sun
  patches of the new and removed panes): 42 see a changed surface or a changed sun patch
  (P0 P2 P3 P4 P5 S0 C0 S1 A0 T2 H3 H0 H4 H2 H1 GA E0 LC Z0 Y0 G0 A1 B2 K0 K1 K2 K3 K4 D0 D1 L0
  L1 L2 L3 L7 L8 L4 L6 L9 OD OP G3); X0 sees a 2° slot of the vestibule; B3 B4 C3 G1 Y1 only
  look into the foyer, whose daylight changed by about one level of 255; A3 G2 Y2 Y3 see
  nothing of it. Hero stills that show a change: `A0`, `K0`, `living`, and `front` by a few
  pixels through the window over the front door.

### Web data and the page

- `apply_revisions_web.py` writes the suite and the skylights from the spec: README, "Web data".
  13 measured rooms (M15 gone), 17 doors (D19 gone), 19 windows and skylights (W16, W18, W19
  gone; W20, W21, W22), 5374 scene objects; `tour.json` has 17 rooms.
- `owner_changes_10` has eight entries. `owner_changes_9` keeps its seven in that round's own
  words and numbers (literals now), each overtaken one with a clause naming the tenth round;
  entries of rounds one, two and six about the old skylights and the suite got the same clause.
- Design views: `A0` has a new title and text, `K0` a new skylight sentence.
- The plan drawing has 49 targets, names the marked plan in its source line, and moves a room's
  label off a skylight over that room.

### Release

- **Release:** `2026-11-30a` (GitHub Pages only).
- **Rendered:** 43 panoramas: the 42 of tier 1 and `X0`
  (`P0 P2 P3 P4 P5 S0 C0 S1 A0 T2 H3 H0 H4 H2 H1 GA E0 LC Z0 Y0 G0 A1 B2 K0 K1 K2 K3 K4 D0 D1 L0 L1 L2
  L3 L7 L8 L4 L6 L9 OD OP G3 X0`). Kept from the ninth round's release, for the owner's noon
  deadline: `A3 G2 Y2 Y3` (they see nothing that changed) and `B3 B4 C3 G1 Y1` (only a faint
  change of the foyer's daylight, about one level of 255). All ten hero stills were rendered;
  `A0`, `K0`, `LC`, `front`, `back`, `living` and `primary` are published, `B3`, `B4` and `A1`
  are the earlier files. The bake and the 32 exterior frames are new. Render time 160 min
  (panoramas 130, bake 13, exterior 17) and 8 min for the stills.
- **Pins:** the 43 were probed on the final build and the 41 indoor ones re-solved with
  `smooth_exposure.py --fix <the nine kept stops, OD, OP> --move-kelvin 2600 --move-ev 1.2`
  (all 65 indoor links inside the limits; 40 pins changed); `OD` and `OP` keep their hand-set
  daylight pins. After the picture check `P2`'s opening view was turned to (−124°, −3°), toward
  the bed: the kept view looked through the open bath door at the toilet.
- **Tests:** 163 of 163 browser tests pass on the published tree (2026-11-30, 12 min 48 s).
- **The Netlify mirror is still on the seventh round's release (2026-11-21c).** The owner asked
  in the ninth round for it to be left alone and has not said otherwise;
  `tools/web/deploy_mirror.sh` was not run in this round either.
- **Git.** On 2026-11-30 the owner force-pushed `main` with one new commit, a433a55, which adds
  `sizes/newOptionB.jpg` on top of ca8dc76. That dropped the ninth round's commit (f185199) from
  `main`. The branch `modern-photoreal-tour` kept it and merged the new `main` into itself
  (3c9f9e9); this round is built on that merge.

### Process notes

- **A hand sketch is read twice, independently, and shown back as a picture before anything is
  built.** Written numbers govern over strokes; what cannot be built as drawn becomes a question
  with a suggested answer, everything else a listed default.
- **"Entirely" was a question, not a scope.** Asked, the owner chose the hand marks; the printed
  plan under them would have undone nine earlier decisions.
- **A removed item's tag stays retired; an item that comes back takes its old tag.** W20 is the
  bath's skylight again; the dining and foyer skylights are W21 and W22, not W16 or W18.
- **A round that is overtaken twice keeps its own words.** The ninth round's change list read
  the spec; the tenth gave those constants new values, so its entries are literals now.
- **A change list states only what the build has.** A sentence that depends on a switch of the
  spec (`KITCHEN_SKY_OLD_CANS_OUT`) is checked against the build that is rendered.
- **A skylight moves sunlight into rooms that were to stay as they are.** Cast the sun through
  every new and removed pane and list who sees the patch, before the render list is fixed.
- **A room's label keeps off a skylight over the room** (`dimension_plan.py`); the plan's source
  line may not be wider than the drawing.
- **Under a deadline the render list is tiered by what a visitor can see,** and the record says
  which tier was left on the earlier release.

## Eleventh round (2026-11-30 afternoon): the primary bath's shower, toilet and tub in a row

The owner: "I don't like the floor plan of the primary bath now, can you update it so when we
enter the primary bath, the left most one is shower, the right most one is bath tub, and in
between we have toilet, in this senario, you can put the shower and the bathtub vertically so
that we could puut them all".

Asked which side is "left", the owner chose **"left as I walk in"**: standing in the bath's
doorway and facing the far (south) wall, the shower is on the left (east), the toilet in the
middle, the tub on the right (west, by the window).

Only these three fixtures and what hangs on them changed: a round that changed more than the
owner meant was taken back ("Eighth round").

*The seventeenth round returned to a row on this wall, with the toilet and the tub changed over
and the shower, in the same corner at the same size, made a walk-in shower that is open toward
the door ("Seventeenth round").*

### Built

Numbers in `bl/revision_spec.py` ("v10 bath"), built by `bl/zones/baths_primary.py`.

*The twelfth round laid all of this out again ("Twelfth round"); the places below are this
round's, kept in the spec as `BATH_SHOWER_V10`, `BATH_SHOWER_NICHE_V10` and `BATH_TUB_V10`.
Since the seventeenth round the live `BATH_SHOWER` and `BATH_SHOWER_NICHE` hold this round's
numbers again; the live `BATH_TUB` and `BATH_TOILET_X` are the seventeenth round's. The live
`BATH_SHOWER_DRAIN` is the eighteenth round's slot drain along the back wall (this round's
drain lay in the middle of the floor, at (8.225, 25.862)), and since the eighteenth the live
`BATH_EXHAUST` is at this round's place again, (7.58, 24.53).*

- **Shower** (`BATH_SHOWER`): 3'-0" × 5'-0", x 6.725..9.725, z 23.362..28.362, in the south-east
  corner, lengthwise. Frameless glass: a 5'-0" fixed panel on the west side; on the north side
  a 2'-4" door (`BATH_SHOWER_DOOR_W`) that faces the room's door, hinged at the east wall, and
  a 0.51 ft fixed strip. The door is built closed and opens 85° outward. The set is on the east
  wall, the niche in the south wall (`BATH_SHOWER_NICHE`, `BATH_SHOWER_NICHE_WALL`), the drain
  in the middle of the mosaic floor (`BATH_SHOWER_DRAIN`).
- **Toilet** (`BATH_TOILET_X`, 4.80): tank on the south wall, facing north, half way between the
  tub's rim and the shower's glass, with 15 in or more clear to each side as built
  (`BATH_TOILET_CLEAR` is its clear floor space). The paper stand is on its west side, the
  timber shelf on the wall above it.
- **Tub** (`BATH_TUB`, `BATH_TUB_AXIS`): the ninth round's full-size oval again, 2'-7" × 4'-10",
  x 0.302..2.879, z 23.445..28.278, in the south-west corner, lengthwise, 23 in to the rim
  (`BATH_TUB_RIM_Y`), its north end under the window. The filler stands on its east side at
  (3.07, 25.0) (`BATH_TUB_FILLER`). The 2'-4" way along the tub ends at the toilet's front: the
  toilet stands beside the tub's south half.
- **Added:** two robe hooks on the east wall beside the shower door, a bath mat in front of it.
- **Made good:** stone floor, white wall and tile base where the three stood. The west wall
  has no niche any more (`revisions.bath_window`); the south wall has the new one.
- The tenth round's places stay in the spec as `BATH_SHOWER_V9`, `BATH_TUB_V9`,
  `BATH_SHOWER_NICHE_V9` and `BATH_TOILET_V9_Z` (that round's change list quotes them).
  `BATH_TOILET_Z` is gone.

### What stayed

The room (9'-6" × 9'-5"), its door D08, the vanity with its mirrors, lamps, stone wall and beam,
the linen niche, the window W13, the skylight W20, the four cans and the exhaust
(`BATH_CANS`, `BATH_EXHAUST`), the towel bar, the finishes, and every other room.

### Tour data

- **No stop moved:** 52 sweeps, 67 links. S1 (8.25, 20.5) has 1.44 ft and A0 (4.75, 23.0)
  2.00 ft to the nearest surface on the build. S1's opening view turned to (−150°, −8°): the
  row as the owner described it, with the window and the skylight on the right. A0 keeps
  (−38°, −2°).
- **Hero camera `A0`:** eye (8.2, 5.1, 19.6), aim (3.75, 4.66, 26.2), 100°, exposure bias 0.3:
  from the doorway looking south-west at the row, the window and the skylight.
- **Texts:** the note of M03, the Design view `A0`, `owner_changes_11` (five entries), and a
  clause on the tenth round's entry about the fixtures. The plan drawing draws no fixtures and
  is unchanged.
- **Which panoramas the change touches** (rays from every stop on both builds): A0, S1, S0, P0,
  P5 and P2 see it (0.05 % of the view or more); T2 and P3 see a glimpse (under 0.01 %); the
  other 44 see nothing of it. Of the hero stills only `A0` shows the bath.

### Release

- **Release:** `2026-11-30b` (GitHub Pages only).
- **Rendered:** 8 panoramas, the six that see the change and the two that glimpse it
  (`A0 S1 S0 P0 P5 P2 T2 P3`), at 8192 px and 192 samples on the final build; the other 44 are
  the files of the earlier releases. The hero still `A0` is new (2400 px, 1024 samples); the
  other stills and the 32 exterior frames are untouched (nothing changes outside). The bake is
  new. Render time 34 min (panoramas 19, bake 13, the still 2). In the first run the graphics
  card dropped out during `A0` (a CUDA launch timeout; the file came out black): `A0` was
  deleted and rendered again, then the remaining five.
- **Pins:** unchanged. The probe on the new build moved the two bath stops by 0.03 EV or less
  (`S1` +1.55 from +1.58, `A0` +1.32 from +1.34), so the tenth round's `pins.json` was kept.
- **Tests:** 163 of 163 browser tests pass on the published tree (2026-11-30, 12 min 47 s).
- **The Netlify mirror is still on the seventh round's release (2026-11-21c)**;
  `tools/web/deploy_mirror.sh` was not run in this round either.

## Twelfth round (2026-12-01): the primary bath's fixtures laid out again

The owner: "can you adjust the primary bath again? I came out a new design now, layout is: when
we enter the primary bath, the double sink is vertically there, in other words, the double sinks
sits right next to the wall shared with the shared bathroom. On the right hand side, there is
the toilet. In other words, the toilot is next to the wall shared with the walkin closet. The
shower and the bathtub are next to the wall with the window. Adapt these layout to the primary
bath floor plan".

Read on the plan: the shared bathroom is east of the primary bath, the walk-in closet north of
it, the window in its west wall, the door at the east end of its north wall. So the vanity runs
north-south on the east wall (on the left walking in), the toilet is on the north wall west of
the door (on the right), and the tub and the shower stand along the west wall. The window
leaves one sound order there: the tub under the window and the skylight, the shower in the
south-west corner beyond the window. Only the fit-out changed, with the same pieces: a round
that changed more than the owner meant was taken back ("Eighth round").

*The seventeenth round overtook this layout ("Seventeenth round"): the vanity and the stone are
on the north wall, the toilet, the tub and a walk-in shower stand in a row on the south wall,
and stop A0 and the two opening views of this section were replaced. What follows is this
round's, as it stood until 2026-12-08; its places are kept in the spec as the `*_V12` names
(`BATH_VANITY_V12`, `BATH_STONE_WALL_V12`, `BATH_TOILET_V12_X`, `BATH_TOILET_V12_WALL`,
`BATH_TUB_V12`, `BATH_TUB_FILLER_V12`, `BATH_SHOWER_V12`, `BATH_SHOWER_DRAIN_V12`,
`BATH_SHOWER_NICHE_V12`, `BATH_SHOWER_NICHE_V12_WALL`), and the live names it cites hold the
seventeenth round's numbers. The ceiling lights are still where this round put them. The
exhaust grille stayed there until the eighteenth round: its place of this round is
`BATH_EXHAUST_V12` now, and the live `BATH_EXHAUST` and `BATH_SHOWER_DRAIN` are the eighteenth
round's (the grille over the shower's entrance, the slot drain).*

### Built

Numbers in `bl/revision_spec.py` ("v12 bath"), built by `bl/zones/baths_primary.py`.

- **Vanity** (`BATH_VANITY`, `BATH_BASINS_Z`): the same 6'-5" × 1'-9" floating oak slab on the
  east wall, x 7.975..9.725, z 21.945..28.362, from the south wall to 3'-0" short of the door's
  wall (a finished free end), basins at z 26.777 and 23.357, a mirror and a lamp over each.
  (Since the fifteenth round, which replaced the unit in the same rectangle, those two centres
  are `BATH_BASINS_V12_Z`; that round's own are `BATH_BASINS_V15_Z` since the seventeenth, and
  the name `BATH_BASINS_Z` is gone.)
- **Stone and beam** (`BATH_STONE_WALL = 'east'`): the east wall from the linen niche's south
  jamb to the south wall, floor to ceiling, with a white stop at the jamb. The north wall is
  plain white above a tile base.
- **Toilet** (`BATH_TOILET_X` 4.80, `BATH_TOILET_WALL = 'north'`): tank on the north wall,
  facing south; the shelf on the wall above it, the paper stand on its west side
  (`BATH_TOILET_CLEAR`).
- **Tub** (`BATH_TUB`): the full-size oval, 2'-7" × 4'-10", x 0.302..2.879, z 19.737..24.570,
  lengthwise under the window and the skylight; the filler on its east side at (3.07, 23.0)
  (`BATH_TUB_FILLER`). The 2'-4" way along the tub holds for its south 3.4 ft; the toilet
  stands beside its north end.
- **Shower** (`BATH_SHOWER`): 4'-0" × 3'-0", x 0.225..4.225, z 25.362..28.362, in the
  south-west corner, 6 in south of the window. Frameless glass: one fixed panel on the north
  side; on the east side a 2'-4" door (`BATH_SHOWER_DOOR_W`) hinged at the south wall, built
  closed (it opens 89° outward), and a 0.55 ft fixed strip. The set is on the south wall, the
  niche in the west wall (`BATH_SHOWER_NICHE`, `BATH_SHOWER_NICHE_WALL = 'west'`, the tenth
  round's place), the drain in the middle (`BATH_SHOWER_DRAIN`).
- **Re-placed, the same pieces:** two robe hooks on the south wall beside the shower door, the
  bath mat in front of it, the vanity's mat, the towel bar on the north wall at the tub's end,
  the switch on the north wall west of the door, the outlet on the south wall at the vanity.
  One can moved to (3.25, 26.86), over the shower, and the exhaust to (4.18, 24.53)
  (`BATH_CANS`, `BATH_EXHAUST`).
- **Made good:** the south wall is whole again (no niche), with stone floor, white wall and
  tile base where the row stood.
- The eleventh round's places stay in the spec as `BATH_SHOWER_V10`, `BATH_SHOWER_NICHE_V10`,
  `BATH_TUB_V10`, `BATH_VANITY_V10`, `BATH_BASINS_V10_X` and `BATH_STONE_WALL_V10` (the tenth
  and eleventh rounds' change lists quote them). `BATH_BASINS_X` was gone from this round to
  the sixteenth; the seventeenth uses the name again, for the cabinet's basins on the north
  wall.

### What stayed

The room (9'-6" × 9'-5"), its door D08, the linen niche, the window W13, the skylight W20 and
its well, the ceiling beam, the floor and wall finishes, three of the four cans, and every other
room. `bl/revisions.py` is unchanged.

### Tour data

- **No stop moved:** 52 sweeps, 67 links. S1 (8.25, 20.5) has 1.34 ft and A0 (4.75, 23.0)
  1.64 ft to the nearest surface on the build (the niche's tile base; the tub filler's lever).
  `place_sweeps.py` ran with `--max-sweeps 50`: without it the fill adds a 53rd stop on the
  floor before the shower door, 4.04 ft from A0, which nobody asked for.
- **Opening views:** S1 (−146°, −10°), the owner's view walking in: the vanity along the left,
  the shower ahead, the tub under the window on the right. A0 (108°, −13°): the vanity wall with
  its stone, both mirrors and the whole vanity, the linen niche at the left, the floor and the
  south wall at the right (its old view faces the plain north wall now).
- **Hero camera `A0`:** eye (7.2, 5.1, 19.15), aim (5.0, 4.2, 26.0), 96°, exposure bias 0.3:
  from the doorway, the vanity on its stone wall at the left, the shower, the tub under the
  window and the skylight.
- **Texts:** the note of M03, the Design view `A0`, `owner_changes_12` (six entries), and a
  clause naming the twelfth round on the tenth round's entry about the fixtures and on all five
  entries of the eleventh. The plan drawing draws no fixtures and is unchanged.
- **Which panoramas the change touches** (rays from every stop on both builds): A0, S1, S0, P0,
  P5, T2, P2 and P3 see it (0.05 % of the view or more); the other 44 see nothing of it, also
  at twice the resolution. Of the hero stills only `A0` shows the bath. From outside the bath
  shows through W13 in the west side yard, where no stop stands; 19 of the 32 exterior frames
  see a patch of it through W13 or the skylight, at most 0.04 % of the frame (an upper bound:
  the side yard's fence and evergreen are not in the test).

### Release

- **Release:** `2026-12-01a` (GitHub Pages only).
- **Rendered:** 8 panoramas, every stop that sees the change (`A0 S1 S0 P0 P5 T2 P2 P3`), at 8192 px
  and 192 samples on the final build; the other 44 are the files of the earlier releases. The
  hero still `A0` is new (2400 px, 1024 samples); the other stills and the 32 exterior frames are
  untouched (19 exterior frames see a patch of the bath through W13 or the skylight, each under
  0.04 % of the frame; left as in the eleventh round). The bake is new. The exposure pins are
  unchanged. Render time 40 min (panoramas 25, bake 13, the still 2).
- **Tests:** 163 of 163 on the local site.

## Thirteenth round (2026-12-02): withdrawn

Two changes went live in one release (commit 81094c5, release 2026-12-02a). The walk-in closet's
door: the owner had asked "can you make the walkin closet door facing the bedroom? in other
words, make it facing the backyard", and the door was moved from the closet's east wall to its
north wall, the bedroom's south wall. The primary bath: the owner had asked "can you think out a
floor plan of the primary bath to make it more user friendly, better?", was shown three drawn
plans and chose "C: vanity on the far wall"; the fixtures were laid out again with the vanity
and its stone wall on the south wall, a low wall beside the door that hid the toilet, and the
compact tub. The next day the owner wrote "can you revert to previous version?" and, asked
which, chose "the whole previous version". Commit 658bfd1 reverts 81094c5 and restored the tree
of the twelfth round exactly (commit f5afb2f, release 2026-12-01a: its model, 52 sweeps,
panoramas, stills and web model). The owner gave no reason.

- **Nothing of the bath's plan C is in the model, the data or the page.** The primary bath was
  as the twelfth round built it ("Twelfth round"); its vanity unit was replaced later, in the
  fifteenth, and its fixtures were laid out again in the seventeenth.
- The round's code and documents are in commit 81094c5. Its builds and renders are kept in
  `tools/render/.cache`: `house_v13.blend`, `panos_r13/`, `heroes_r13/`, `web_r13/`.
- The Design sheet's change lists carry it as one line (`owner_changes_13`, `ROUND_13` in
  `apply_revisions_web.py`): "Withdrawn at the owner's request ...". The rounds are numbered
  without a gap, and the next one is the fourteenth.
- The closet's door was turned to the bedroom again on 2026-12-03, the day of the revert,
  asked for by itself ("Fourteenth round"). That
  round uses the model source, the rule for stop C0 and the texts that were written for this
  round's closet door.

## Fourteenth round (2026-12-03): the walk-in closet's door faces the bed

The owner: "can you update the layout of the walkin closet so that the walkin closet in primary
bedroom is facing the bed?" It is the closet door of the thirteenth round, which had been
withdrawn earlier the same day together with that round's bath ("Thirteenth round"). The design
is older. On 2026-11-30 the owner had asked to see it: "can you redesign the walkin closet to
make it facing north? in other words, it should be facing the bed in the primary bedroom, let
me see what would it be look like". A preview model was built and shown, and the thirteenth
round built it ("can you make the walkin closet door facing the bedroom? in other words, make
it facing the backyard"). This round builds the same design again, exactly as previewed, on the
twelfth round's model. Only the closet's door, the two walls it concerns and the closet's
fit-out change, and the primary bath is not touched: a round that changed more than the owner
meant was taken back ("Eighth round").

### Built

Numbers in `bl/revision_spec.py` (marked "v11 closet", the preview's name), built by
`bl/revisions.suite_rooms` (`bl/zones/primary_suite_rooms.py`) and `bl/zones/primary_suite.py`.
The source is the thirteenth round's closet stage, unchanged, and the build `house_v14.blend` is
equal, object for object, to that stage's build of 2026-12-01 (`house_v13_closet.blend`: 7341
objects, none added, removed or changed).

- **Door D18** (`SUITE_CLOSET_DOOR_WALL = 'north'`, `SUITE_CLOSET_DOOR_AXIS = 'x'`,
  `SUITE_CLOSET_DOOR_C` 13.405, `SUITE_CLOSET_DOOR_SPAN` = `SUITE_CLOSET_DOOR_X` 3.000..5.333):
  the same white sliding pocket door, 2'-4" × 6'-8", in the closet's north wall, which is the
  bedroom's south wall (faces z 13.225 / 13.585). The leaf slides west into the wall
  (`SUITE_CLOSET_DOOR_POCKET = 'west'`, pocket x 0.607..3.000) and is shown open with 0.30 ft of
  leaf (`SUITE_CLOSET_LEAF_SHOWN`): 2.0 ft to walk through. Liners, head trim, track and flush
  pulls as the door had them. `SUITE_CLOSET_DOOR_Z` now holds the wall's two faces, not the
  opening.
- **East wall** (`suite_closet_walls()`: `Primary closet east wall`): one plain piece,
  x 6.308..6.725, z 13.585..18.585, baseboards run through on both faces. Where the door was is
  kept as `SUITE_CLOSET_DOOR_OLD_Z` / `_OLD_C`. The bath door's bumper on the vestibule face stays.
- **Fit-out:** hanging on the west and south walls as before; the drawer tower and a bay of open
  shelves on the east wall, 10 1/2 in deep (x 5.348..6.223, z 13.670..16.410); nothing on the
  north wall but the door; the flush ceiling light at (3.75, 15.10), 22 W as before. The floor
  in front of the door is free for 3.0 ft; the aisle is 3.17 ft wide.

### What stayed

The closet's size (6'-1" × 5'-0"), the bedroom and all its furniture, the vestibule, the primary
bath as the twelfth round built it and its door D08, the suite door, and every other room. (The
bath's vanity unit was replaced afterwards, in the fifteenth round.)

### Tour data

- **Stops:** 52 sweeps, 67 links, one graph. Only C0 moves, from (5.25, 14.75), where the tower
  now stands 0.10 ft away, to (4.25, 14.5): 1.10 ft to the tower's drawer fronts. The link C0-P4
  through the new door is added (3.40 ft, a body 1.1 ft wide passes); C0-S0 is dropped. Not
  walkable, as it must be: C0-S0, C0-S1, C0-A0, C0-P0. `place_sweeps.py` reads the door's wall,
  axis and span from the spec (`WALKIN`, `walkin_point`) and ran with `--max-sweeps 50` on
  `house_v14.blend`, keeping the twelfth round's layout: 51 sweeps unchanged, C0 moved 1.03 ft.
- **Opening views:** C0 (−150°, −8°), south-south-west into the closet: the hanging on the south
  wall, the corner, the west wall's jackets over trousers. P4 and S0 keep theirs.
- **Texts:** D18 (axis x, c 13.405, 3.000..5.333; "between the primary bedroom and the walk-in
  closet"), the notes of M05, M14 and M01, one sentence of the Design view `A0`,
  `owner_changes_14` (three entries, `changes_14()`), the withdrawn thirteenth round's one line
  (`owner_changes_13`, `ROUND_13`), and a clause naming the fourteenth round on the tenth round's
  entries about the closet and the vestibule (`TENTH` holds what that round built). The note of
  M03 and the bath's sentences of the Design view are the twelfth round's, word for word (the
  vanity's sentences were rewritten in the fifteenth round). In
  `scene.objects` wall 1836 ends at x 3.000, the three pieces 5367..5369 are the east wall, the
  door's header and the wall east of the door, and leaf 5370 lies in the north wall. The plan
  drawing shows D18 in the bedroom's south wall and the vestibule's west wall closed; the bath
  is drawn as it was.
- **Exposure:** only C0's pin changes. Solved by `smooth_exposure.py` with every other pin
  held (on 2026-12-01, on the identical closet-only build): +1.842 EV, 5329 K, tint −13.6 (it
  was +1.251, 5575 K, −19.7; the probe at the new place is +1.835 EV, 4129 K, −23.1). The step
  to P4 is 0.03 EV and tint 6.0; the white balance stays 1146 K apart (limit 300 K), because the
  closet has its own warm light and a stop moves at most 1200 K from its probe. The tool's pin
  is used, as it was in the thirteenth round: the pin that would close the step (6175 K) turned
  the closet orange on a test render.
- **Which panoramas the change touches** (rays from every stop on the twelfth round's build and
  on the identical closet-only build, cast on 2026-12-01): C0, P4, S0, P0, T2, P5, H3, P2, P3,
  H0, S1, D0, H4, K0, K3, K1, D1 and K2 see it (0.05 % of the view or more; the ten outside the
  suite saw the old door through the open suite door); K4 and L3 glimpse it (0.03 % and
  0.02 %); the other 32 see nothing of it. Of the hero stills only `primary` (1.1 % of the
  frame, the door's jamb at the left edge). Of the 32 exterior frames only `o16` (0.011 % of
  the frame, through the rear sliding door).

### Release

- **Release:** `2026-12-03a` (GitHub Pages only).
- **Rendered:** for this release 20 panoramas, every stop that sees the change (`C0 P4 S0 P0 T2
  P5 H3 P2 P3 H0 S1 D0 H4 K0 K3 K1 D1 K2`) and the two that glimpse it (`K4 L3`), the hero still
  `primary` and the web model's bake. Thirteen of the panoramas (`C0 P4 H3 H0 D0 H4 K0 K3 K1 D1
  K2 K4 L3`) and the still were rendered on 2026-12-01/02 for the thirteenth round from the
  identical closet-only model and are used again. Seven panoramas (`S0 P0 T2 P5 P2 P3 S1`) are
  rendered new, at 8192 px and 192 samples on the final build: the thirteenth round's files of
  these stops showed the withdrawn bath. The other 32 panoramas are the files of the earlier
  releases; A0 is one of them (it does not see the change). The 32 exterior frames are not
  rendered (`o16` changes by 0.011 % of the frame). Of the exposure pins only C0's changed.
  Render time 35 min (panoramas 22, bake 13).
- **One repair in a panorama:** the new render of `P2` drew a dark hairline, 4 px wide, down the
  garden door where its two leaves meet (the slot between them, which the renders of the
  twelfth and thirteenth rounds did not resolve from this stop; found by the picture check).
  A strip of 22 x 1391 px there (x 2742..2764, y 1774..3165, feathered) is copied from the
  twelfth round's `P2`: the same model, camera and exposure pin, and equal to today's render
  to under half a level on both sides of the strip. The unrepaired render is kept as
  `.cache/panos_v14_raw/P2.png`.
- **Tests:** 163 of 163 on the local site (12 min 44 s); after the repair of `P2` the data,
  smoke and budget tests were run again.

## Fifteenth round (2026-12-04): the primary bath's vanity after the owner's three photos

The owner: "pull the latest main branch, there are some new photos in styles folder, these are
primarybathSink1.png and so on, there are 3 images for the primary bath sink, you should update
the 3D model based on that primary bath sink". The photos are `styles/primarybathSink1.PNG`,
`styles/primarybathSink2.PNG` and `styles/primarybathSink3.PNG` (`styles/primarybathSink.PNG` is
a byte copy of the first): phone screenshots of other designers' rooms. They are reference
only: no copy and no crop of them is in `assets/`, the site or a document, and the Design view
`A0` lists no reference image (`refs` is empty). The three rooms differ in everything but the
sink (mirrors, lamps, walls, floors, tubs), so the round is the sink, that is the vanity unit,
and nothing else: a round that changed more than the owner meant was taken back ("Eighth
round").

### What the three photos have in common

1. A floor-standing painted cabinet in a warm off-white, satin.
2. A break-front: the two sink bays stand forward, the drawer bay between them a few inches back.
3. Each sink bay has a pair of frame-and-panel doors with a small moulding step, set in a face
   frame, and one round knob on each door near the meeting line.
4. The drawer bay has a fluted (reeded) top drawer front with one knob and two framed drawer
   fronts under it.
5. Small round knobs in dark aged bronze (black in the second photo).
6. A white marble top with soft grey veins: a thick front, about 5 in tall, with returns over
   each sink bay; a thin edge, about 1 1/4 in, over the drawer bay; a low upstand at the back.
7. Undermount rectangular white basins with rounded corners.
8. Taps on the deck (in the wall in the second photo): a three-piece widespread set, a tall
   curved spout between two lever handles, in nickel.
9. A recessed plinth.

### Built

Numbers in `bl/revision_spec.py` ("v15 vanity") and in the `VAN_*` constants of
`bl/zones/baths_primary.py`, whose `_vanity()` is rebuilt; new builders in
`bl/zones/baths_primary_kit.py` (`slabs`, `panel_front`, `panel_inset`, `fluted_front`, `knob`,
`rrect`, `rrect_prism`, `undermount_basin`, `drain_stopper`, `widespread_tap`), new materials
in `bl/zones/baths_primary_mats.py`. No existing builder or material changed. The build is
`house_v15.blend`.

*The seventeenth round turned this cabinet onto the north wall ("Seventeenth round"). The places
below are this round's; the constants it names are `BATH_VANITY_V12`, `BATH_VANITY_BAYS_V15_Z`
and `BATH_BASINS_V15_Z` in the spec now (`BATH_VANITY_BAYS_Z` and `BATH_BASINS_Z` are gone, and
the live `BATH_VANITY` is the north wall's rectangle).*

- **Place and size** (`BATH_VANITY`, unchanged by this round): the east wall, x 7.975..9.725,
  z 21.945..28.362, 6'-5" × 1'-9", from the south wall to 3'-0" short of the door's wall. Nothing
  stands west of x 7.975, the old slab's front (the build checked it: `vanity front x` on the
  `revisions:` line; since the seventeenth round the key is `vanity front z`), so the floor in
  front and the walking lines are as they were. The top of the marble is at y 2.830 (34 in),
  as the slab's was.
- **Bays** (`BATH_VANITY_BAYS_Z` = 21.945, 24.320, 25.820, 28.195; `BATH_VANITY_SETBACK` 0.25),
  from the free north end: a sink bay 28 1/2 in wide, a drawer bay 18 in wide that stands 3 in
  back, a sink bay 28 1/2 in wide, and a 2 in filler to the south wall.
- **Cabinet** (`A0 vanity cabinet`, `A0 vanity plinth`, `A0 vanity bay 0 / 1 front 0 / 1`,
  `A0 vanity drawer front 0 / 1 / 2`, `A0 vanity knobs`, `A0 vanity reveal`): face frames with
  1 3/8 in stiles; four hinged frame-and-panel fronts, 12.44 × 21.69 in, their faces at
  x 8.058, 1 in behind the marble's front, meeting on the basins' centre lines; in the drawer
  bay (faces at x 8.308) a reeded front, 15.47 × 6.50 in with 24 upright half-round ribs, over
  two framed fronts, 15.47 × 8.86 in; a frame-and-panel end at the free north end; seven knobs,
  1 1/4 in across; 1/8 in gaps with dark boards behind them; a plinth to y 0.360, 2 in behind
  the fronts.
- **Marble top** (`A0 vanity top`, one mesh over all three bays and the filler): 1 1/4 in thick
  (y 2.726..2.830); over each sink bay a front 5 in tall (down to y 2.413) with returns at the
  bay's sides (the south bay's front runs on over the filler to the wall); over the drawer bay
  the plain edge at x 8.225; at the back an upstand 4 in tall (to y 3.163), its face 3/4 in in
  front of the proudest stones.
- **Basins** (`BATH_BASINS_Z` = 27.0075, 23.1325; `A0 vanity basin 0 / 1` and their drains):
  undermount, white, rectangular with rounded corners, 19 × 12 1/2 in at the rim under the
  stone and 5 1/2 in deep, the cut-out in the marble 18.64 × 12.14 in, a domed nickel stopper in
  a ring. Each is centred in its sink bay: 3'-10 1/2" between the centres. It was 3'-5"
  (`BATH_BASINS_V12_Z` = 26.777, 23.357), so they are 5 1/2 in further apart, each basin about
  2 3/4 in further out (the north one 0.2245 ft, the south one 0.2305 ft).
- **Taps** (`A0 tap 0 / 1`, one mesh each): a three-piece set on the marble at each basin, in the
  bath's brushed nickel (`M.nickel()`, the shower set's metal): a curved spout 9 in tall on the
  basin's centre line, a lever valve 4 in to each side, 3 1/4 in under the mirrors.
- **Mirrors and lamps:** the same pieces, placed from `BATH_BASINS_Z` as before, so each moved
  with its basin and nothing else about them changed: `A0 mirror 0` z 26.0075..28.0075,
  `A0 mirror 1` z 22.1325..24.1325; the two lamp lights at z 27.0075 and 23.1325, 10 W each. The
  south mirror ends 4 1/4 in from the south wall and clears the outlet.
- **On the top:** the cactus in its bucket, the two hand towels and the soap bottle that stood
  on the slab (the soap 11/16 in further south, clear of the wider bowl and of the tap).
- **Materials:** `Z_baths_primary_marble` (white `#efede9`, grey veins, roughness 0.16),
  `Z_baths_primary_cabinet_paint` (`#e4dbc8`, roughness 0.40), `Z_baths_primary_bronze`
  (`#6e553a`, metal, roughness 0.42), `Z_baths_primary_reveal` (`#14110e`).

### What went

The floating oak slab with its two carved basins, its drains and its two deck taps; the seagrass
basket with five rolled towels that stood under it (`A0 basket`, `wicker_basket_01`,
`A0 basket towel 0` to `4`; the material `wicker_basket_01` and its three images are no longer
in the file). The stone wall behind the cabinet is whole from the floor up.

### What stayed

The stone on the east wall and its timber beam (`A0 tile east stone`: the same mesh), the mat in
front of the vanity (x 6.225..8.125, z 23.367..26.767; its east edge lies in the toe space,
1.2 in before the sink bays' plinth), the outlet, the switch, the hooks, the toilet, the tub, the
shower, the linen niche, the door, the window, the skylight, the ceiling, the floor, and every
other room. The two mirrors and the two lamps are the same and moved as said above.

### Worth knowing

- **Paint:** `#e4dbc8`, not the `#e6e0d2` the design started from: beside the white walls the
  lighter value read as a second white in the renders.
- **Knobs:** `BRONZE = '#6e553a'`, a dark brown aged bronze. The first build's `#4a3829` read as
  near black and was made lighter after the reviews. The knobs stand 15/16 in out, so that
  nothing passes x 7.975.
- **Filler:** the 2 in filler and the south bay's south stile are one flush painted strip,
  3.68 in wide, without a joint line (a scored joint would read as another door gap).
- **Face frame:** the hinged fronts are set in it, between a rail on the plinth and a rail under
  the marble's front; the reeded front lies 0.55 in under the marble, below a 3/8 in rail.
- **Marble material:** it calls the library's `materials_pbr._calacatta` (a private helper of
  another module, called and not edited), read at three times the world scale, with a grey
  clouding added in `baths_primary_mats.marble`.
- **`slabs()`** (`baths_primary_kit.py`) calls `bm.normal_update()` before it dissolves coplanar
  faces. Without that call the faces were not merged, an edge crossed the sink bays' tops at
  x 8.225, and the bevel folded there: a black hairline along the front rim of both cut-outs.
- **The top's Bevel modifier has loop slide off** (`_vanity()`), so every arris of the merged
  mesh keeps the full 0.01 ft round-over.
- **Taps:** brushed nickel, the bath's metal, where the photos show polished nickel; the levers
  are plain bars.
- **Left in place and unused by this room now:** `baths_primary_kit.deck_tap`,
  `baths_kit.sink_cutter`; the material `oak` stays for the mirror frames.

### Model check

`house_v15.blend` against `house_v14.blend`, object by object (place, size, mesh and
materials): 7337 objects where there were 7341; 23 removed (the basket and its mesh, five
basket towels, the slab's two drains, the twelve parts of the two old taps, the two lamp lights
under their old names), 19 added (the cabinet, the plinth, the reveal boards, four hinged
fronts, three drawer fronts, the knobs, two basins and their drains, two taps, the two lamp
lights under names that carry their new place), 37 changed (`A0 vanity top` and its two hidden
cutters, the twelve pieces of the two mirrors and the fourteen of the two lamps, each moved
along z and otherwise equal, and the eight pieces of the cactus, the towels and the soap on the
top). All 79 are in the collection `zone_baths_primary` (263 objects, 267 before). Nothing
outside it differs: no other room, no wall, no opening, no light. `check_holes.py` prints its
one baseline line.

### Tour data

- **Stops:** no stop moved. 52 sweeps, 67 links, one graph; `place_sweeps.py --max-sweeps 50`
  on `house_v15.blend`, keeping the fourteenth round's layout: 52 sweeps unchanged. The
  vanity's plan rectangle did not change, so S1 (8.25, 20.5) and A0 (4.75, 23.0) have the
  clearances they had. `sweeps.json` differs in `generated_from`, in its record of the kept
  layout (all 52 unchanged; the fourteenth round's file recorded C0's move, with two notes) and
  in one statistic (`reachable_sqft` 817.6, it was 817.2: six grid cells of floor in front of
  the drawer bay, which stands 3 in back); every sweep is equal, leaf by leaf.
- **Texts:** `owner_changes_15` (four entries, `changes_15()` in `apply_revisions_web.py`: the
  cabinet with the owner's words, the top and the basins, what went, what stays); a clause
  naming the fifteenth round on the entries of the third, sixth, seventh and twelfth rounds
  that tell of the oak vanity; in the Design view `A0` the sentences about the vanity and the
  one that names the style images. The lines of the thirteenth and fourteenth rounds that say
  the bathroom is as the twelfth round built it keep those words, which are true of their
  rounds, and end with a clause that the vanity unit was replaced in the fifteenth. The
  schedule is unchanged (the note of M03 tells of the vanity's place and length, not of its
  make), and so is the plan drawing, which draws no fixture.
- **Web model:** every `A0 vanity ...` object is a built-in (`base`), the two taps are
  `furniture`, as the old tap parts were; the two cutters stay hidden. The cabinet's built-in
  surfaces are larger than the slab's were, so the group they share with the bath's floor
  (`base__0_1`) grew from 46.4 m2 to 55.2 m2 on the same 1536 px atlas: about 9 % fewer texels
  per foot there (measured in the bake). The model as a whole is unchanged in size: 7.5 MB,
  66 atlases, 58.5 MP, 312 MB of texture memory.
- **Which panoramas the change touches** (rays from every stop on `house_v14.blend` and on
  `house_v15.blend`): A0 (4.29 % of the view), S1 (3.47 %), S0 (0.74 %), P0 (0.18 %),
  P5 (0.11 %) and P2 (0.07 %) see it (0.05 % of the view or more); P3 glimpses it (0.024 %);
  the other 45 see no changed surface, also at twice the resolution. T2, which was on the
  twelfth round's list, sees the tub, the toilet and the west wall of the bath through the two
  doors (1.1 % of its view) and not the vanity.
  Followed through the mirrors, S1 and S0 also see it in the bath's own mirrors; no stop sees
  it in the vestibule's or the bedroom's mirror. Of the hero stills only `A0` (8.8 % of the
  frame). Of the 32 exterior frames `o16`, `o17` and `o18` see it through W13, each at most
  0.014 % of the frame (an upper bound: the side yard's fence and evergreen are not in the
  test).

### Release

- **Release:** `2026-12-05a` (GitHub Pages only).
- **Rendered:** 8 panoramas at 8192 px and 192 samples on the final build: the six that see
  the change, the one that glimpses it and `T2` (`A0 S1 S0 P0 P5 P2 P3 T2`). `T2` sees the
  bath's west part and no changed surface; it was rendered before the ray list was known and
  is used, so that its light is the new room's. The other 44 are the files of the earlier
  releases. The new `A0` also shows the vestibule through the door as the fourteenth round
  left it (a little darker low on the wall: the closet's lit doorway is gone from there); the
  `A0` published until now was the twelfth round's render. The hero still `A0` is new
  (2400 px, 1024 samples); the other stills and the 32
  exterior frames are untouched (`o16`..`o18` see the vanity in at most 0.014 % of the frame).
  The bake is new. Render time 44 min (panoramas 29, the still 2, bake 13).
- **Two repairs in panoramas** (the unrepaired renders are kept in `.cache/panos_v15_raw/`):
  `P2`, as in the fourteenth round: the new render drew the dark hairline down the garden
  door's meeting stiles again (x 2751..2753). The same strip (x 2742..2764, y 1774..3165,
  feathered) is copied from the fourteenth round's published `P2`, which carries the twelfth
  round's render there: the same model, camera and exposure pin.
  `S0`: the panorama's left / right edge (due south of the stop) runs down the vanity's top
  and north basin, and the render steps by up to 4 levels across it there. Every panorama has
  such a step and `publish_panos.py` removes its slowly varying part; on the oak slab the rest
  was lost in the grain, on the white marble it showed as a faint line in a zoomed view (found
  by the picture check). In rows 2384..2979, where both sides of the edge are smooth, half of
  the step is taken off each side, ramped over 24 columns; at most 3 levels change. `S1` and
  `P5` have the same line-up with a step of about 1 level on the marble and are left as
  rendered.
- **Pins:** unchanged. The probe on the new build moved the two bath stops by 0.10 EV or less
  (`A0` +1.08 from +1.18, `S1` +1.66 from +1.73: the white marble is brighter than the oak
  slab) and the other six by 0.015 EV or less. The fourteenth round's `pins.json` was kept, so
  that every unchanged surface of the bath renders as it did; nothing burns out on the marble.
- **Tests:** 163 of 163 browser tests pass on the published tree (2026-12-05, 12 min 45 s);
  after the repair of `S0` the data, smoke and budget tests were run again (58 of 58).
- **The Netlify mirror is still on the seventh round's release (2026-11-21c)**;
  `tools/web/deploy_mirror.sh` was not run in this round either.
- **Git.** On 2026-12-04 the owner's push of the photos replaced `main` with an older history
  (be15e6f: the commit a433a55 of 2026-11-30, see "Tenth round", and two commits on it that add
  the four photos). Its tree is the seventh round's release, so the site served 2026-11-21c for
  some hours. On 2026-12-05 `main` was put back on the fourteenth round's release by merging
  that history into the branch `modern-photoreal-tour` (45058b1, which adds only the four
  photos to 89583dd); this round is built on that merge.

## Sixteenth round (2026-12-07): the Bedroom 3 bathroom's open door shows the vanity, not the toilet

The owner: "I don't think it's a good idea to view the front suite to see the toilet direct in
that suite, I mean, bedroom 3, can you redesign that part?" The front suite is Bedroom 3 with
its bathroom (room M09, stop `A3`). Until this round the toilet hung on the bathroom's far wall,
straight opposite the door, and the stop `Y3` at the south end of the bedroom opens on that
door: the whole toilet stood in the middle of the doorway. The round is this bathroom's door,
its vanity wall, its toilet wall and what hangs on them, and nothing else: a round that changed
more than the owner meant was taken back ("Eighth round", "Thirteenth round").

### The design study

1. The room is 8'-3" × 5'-0" with the shower in its west end and the door in the long south
   wall, so whatever hangs on the north wall is 5 ft behind the doorway and in its frame. With
   the toilet on the north wall no place of the door hides it.
2. Seven layouts were worked out on paper and measured with one checker: sight lines from the
   five stops of the bedroom, from the two pillows and from a grid over the bedroom floor, and
   twenty rules of use (clearances, door widths, the tour's walk). All seven hang the toilet on
   the solid east wall.
3. Three were drawn for the owner, each as a plan of the bathroom and a plan of the bedroom
   with the floor shaded from which the toilet shows: **A**, the vanity faces the door (the
   vanity and the toilet change places, the sliding door is 2'-6" wide and stands further
   west); **B**, only the toilet moves, round the corner to the far end of the east wall
   behind a thin panel, and the vanity and the door stay; **C**, the fixtures of A behind a
   hinged door that opens into the bathroom and stands open in front of the toilet.
4. A was recommended and the owner chose it ("A: vanity faces the door"). Its limit was told
   with it: from the bed the front of the toilet shows at an angle past the door's edge, about
   a third of its width from the pillow nearer the bathroom and a fifth from the other.
5. B hides the toilet from the bed as well, but for a sliver from the nearer pillow; it stands
   in a recess 2'-7" wide behind the panel, and the open door frames a towel. C hides it from
   everywhere, but the door has to be shut before the toilet can be reached. The owner was
   told both.

### Built

Numbers in `bl/revision_spec.py` ("v16", `BED3_BATH_*`). `bl/zones/baths_kit.py` is unchanged:
every fixture is made by the helper that made it before, at the same size. The build is
`house_v16.blend`. All numbers are plan feet on the built model.

- **The door** D05, still a sliding pocket door that slides west into the wall and stands
  open: wall opening x 3.630..6.130, 2'-6" (it was 3.7725..6.7058, 2'-11 1/4"), head 6.67 as
  before. Its east edge stands 0.576 ft (6 7/8 in) further west, its west edge 0.1425 ft
  (1 3/4 in). The two jambs keep the shell's section, 0.066 wide, centred on the edges
  (x 3.597..3.663 and 6.097..6.163): 2.434 ft (29.2 in) clear between them. East of the door
  the wall `3355 Suite service wall middle` is carried west to x 6.130: the stretch that is
  filled is that wall itself, one piece from floor to ceiling with its two faces and its
  paint, so the bedroom wall has no joint. The pocket's two faces (`3357`, `3358`) end at
  x 3.630, the header (`3359`) at 6.130, the head casing (`3363`) spans the opening. The leaf
  (`3360`) is 2.470 wide (it was 2.904), at x 1.1325..3.6025 in its pocket, 2.8825 ft of wall.
- **Skirtings:** on the bedroom face the run east of the door (`4025`) starts on the strike
  jamb's outer face and runs unbroken along the filled wall; the run west of it (`4031`) ends
  on the pocket jamb's outer face. On the bath face (`4024`, `4028`) the runs end behind the
  tile, 0.02 ft short of the tile's edge at the door; the two inside the pocket (`4029`,
  `4030`) end 0.022 ft short of the faces' end, as before.
- **North wall:** `A3 fluted north`, the black fluted porcelain (`Z_baths_fluted_black`), from
  the shower's wet wall (x 3.5305) to the east tile (x 8.4035) and from the floor finish to
  the ceiling: bed 0.0605, ribs 0.0385 deep, crests at z 37.181, 49 whole ribs with a valley
  at each end. It replaces the plain `A3 tile north 0`.
- **East wall:** `A3 tile east 0`, the room's large light porcelain (`Z_baths_porcelain`),
  0.0715 thick like the west wall's, over the whole length; its face is x 8.4035. It replaces
  `A3 fluted east`.
- **Door wall:** `A3 tile south 0 / 1 / 2`, the same tile as before, face z 42.025, with its
  hole between the jambs' outer faces (x 3.597..6.163) up to the casing's top (y 6.72).
- **Vanity** on the north wall, centred on the door (x 4.880): the same floating vanity
  (walnut front, white top, one basin, black tap), its top x 3.8175..5.9425 (2.125, 25 1/2 in)
  and 1.557 deep from the rib crests, 0.289 ft (3 1/2 in) clear of the shower glass. The basin
  is centred on the top now (the old one sat 0.26 ft off the middle, a leftover of the warp),
  with the drain at (4.880, 37.981) and the tap at the wall on the same line. The pill mirror
  is centred above it (frame x 4.080..5.680, y 3.675..6.325) with its backlight. On the top:
  the two hand towels at the west end, the soap at the east end, its pump toward the basin.
  The outlet is on the wall east of the vanity (centre x 6.120, y 3.45).
- **Toilet** on the east wall's tile, in the corner beside the door, facing the shower: the
  same wall-hung toilet, pan x 6.6535..8.4035 (1'-9" out from the tile), z 40.1725..41.3725.
  Its centre line is z 40.7725: 1.2525 ft (15 in) from the door wall's tile, 43.1 in from the
  fluted wall; 3'-1 1/2" from the pan's front to the line of the shower glass. The flush plate
  is above it on the same line (y 3.18..3.72). The paper holder is on the door wall between
  the door and the toilet (x 6.330..6.840 at y 2.25), 0.167 ft clear of the strike jamb.
- **Towel bar** with the bath towel on the north wall east of the vanity: bar x 6.331..7.891
  at y 3.95, its posts at x 6.361 and 7.861.

### What it achieves and what it does not

Measured on the built model by rays from each viewer to a dense set of points on the toilet's
pan, seat and flush plate, through clear glass, on both builds; three independent checks (the
engineer's, the same after the repair, the verifier's own) agree. Eye height 5.085 ft unless
said; shares are of the pan's width as that viewer sees it.

| Viewer | Until this round | Now |
|---|---|---|
| Stops `Y0` (15.25, 44.25) and `B3` (10.57, 44.21) | nothing | nothing |
| Stop `Y1` | 70 %, and 58 % of the flush plate | nothing, from (7.00, 43.75) and from its new place (6.50, 44.00) |
| Stop `Y2` (10.25, 51.75) | 30 % | nothing |
| Stop `Y3` (5.00, 53.25) | all of it, in the middle of the doorway | nothing |
| Square in front of the door, 3, 4, 8 and 11 ft from the wall | all of it | nothing |
| The desk chair (12.5, 49.2), eye 4.0; the bedroom door (15.0, 44.2) | nothing | nothing |
| Pillow nearer the bathroom (1.2, 47.5), eye 3.0 | nothing | **35 %**; nothing of the flush plate |
| The other pillow (1.2, 49.8), eye 3.0 | 38 % | **18 %**; nothing of the flush plate |

- **Achieved:** from the five stops, the bedroom door, the desk chair and from 3 ft and more
  square in front of the bathroom door, the wall `3355` and the strike jamb are the first
  thing on every line to the toilet. From `Y3` the doorway frames the black fluted wall (37 %
  of the doorway), the bath's floor (21 %), the vanity (12 %, its middle at 51 % of the
  doorway's width), the mirror (10 %, its middle at 52 %: `Y3` stands 0.12 ft east of the
  door's centre line) and the shower's wet wall at the left (9 %).
- **Not achieved, and told to the owner before the choice:** from the bed the front of the
  toilet shows at an angle past the door's east edge: about a third of its width from the
  pillow nearer the bathroom, where nothing of it showed before, and about a fifth from the
  other pillow. From the strip of floor between the bed's head and the bathroom wall, west of
  the door, it is in plain view: 63 % of the pan's width at (2.5, 44.5), 72 % by the west
  nightstand at (1.0, 45.0). The change list says so in one sentence.
- **Margins:** at 3 ft on the centre line the sight line clears the seat's front by about
  1/2 in. At 3 ft and 3 in west of the centre line 4 % of the pan's width shows, 1 ft west
  20 %; on the centre line nearer the door 3 % at 2'-6", 10 % at 2 ft, 36 % at 1 ft.

### What stayed

The shower with its glass, channel, clamps, niche, rain head, valve, drain and floor; the west
wall's tile and the window W11 with its returns and sill; the floor, the ceiling, the exhaust
grille, both recessed cans and every light (energy, colour, place); the room's four walls and
its size; Bedroom 3 with its furniture, the closets, and every other room.

### Worth knowing

- **The doorway reads darker from `Y3`.** The black wall faces the door now, where the light
  tile was: at `Y3`'s pinned look the median luminance of the doorway went from 61 to 21 of
  255 (mean 60 to 36), with the bedroom wall beside the door at 119 in both pictures. No
  light was touched: the round forbade it. What reads in the doorway is the lit mirror, the
  white top with the basin and the walnut front.
- **The mirror faces the door and the bedroom.** `A3` and `Y3` stand square in front of it
  (the camera is not drawn): to `A3` it shows the bedroom through the open door (the bed, the
  front wall, the bay), to `Y3` the bay behind the stop. `Y1` sees the door wall's tile in
  it. No stop sees the toilet in it.
- **Paper holder:** its east end is x 6.840, where the drawing's place ended at 6.78. The
  kit's holder is 0.51 ft long and the place was 0.45; the west limit, clear of the jamb, was
  kept. A shorter holder would have been a new fixture.
- **Rib pitch 0.09945** over the whole north wall. The old east wall had no one rhythm: the
  warp had left 20 ribs at 0.116, 3 at 0.100 and 26 at 0.088. The tile's own pitch, 0.10, is
  also their mean; fitted to 49 whole ribs it is 0.09945.
- **Towel bar:** 0.036 ft east of the drawing's place (x 6.30..7.85). Centred there, a strip
  of the bath towel 0.04 ft wide showed from `Y3` along the strike jamb, a pale line on the
  black wall in the view the tour opens on. Where it hangs now, 0.003 ft of the hem is still
  in `Y3`'s line (0.3 px of an 8k panorama), and both posts stand on a rib's crest.
- **Jambs:** the shell's 0.066 section, so their faces are 3.597 / 3.663 and 6.097 / 6.163,
  and the door wall's tile is cut to those. That tile now runs east to the east tile's face
  (8.4035; it ended on the fluted ribs at 8.376), and its face is z 42.025 (42.0246 as the
  warp had left it).
- **The toilet's centre line** is 1.2525 ft from the tile, not 1.250: 15 in with a margin
  and not by a rounding. Every inch more would show more of it to the bed.
- **The vanity's inner proportions** are the helper's for a 1.557 ft depth, not the warp's
  leftovers: the carcass 1.477 deep (1.469), the front 0.060 thick (0.066), the toe glow 0.08
  to 0.16 behind the front (the warp had left it 0.20 ft inside the door wall).
- **The leaf's name** is still `3360 Ensuite 32 inch pocket door open`, on the leaf of a 2'-6"
  door: the name is the SCENE's and bears the id. The leaf cannot be seen in its pocket: the
  jamb closes the pocket's mouth, as it did.
- **Dollhouse:** walls are cut at 7.45 ft and furniture is not; the fluted sheet is
  `furniture` by its name, so it stands 0.55 ft above the cut on the north wall, as it did on
  the east wall.

### How it is built

- `baths.build_suite3` (concept plan, before the warp) still builds what stayed: the west
  tile, the wet wall with its niche, the window returns, the shower floor, drain, glass and
  fittings, the exhaust grille. 45 objects, the same calls in the same order as before.
- `revisions.bedroom3_bath_door` (right after `bedroom3_bath_window`): the door wall. Every
  piece is the shell's own, found by name, checked against the place the shell builds it at
  before the first one is touched, and reshaped; nothing is added or removed. At its end the
  revision compares the model with `revision_spec.bed3_bath_door_wall()` and fails when they
  differ; `apply_revisions_web.py` writes the web data from the same list.
- `revisions.bedroom3_bath_fit_out` (after `primary_bath_fit_out`, before `floor_gaps` and
  `skirting_trim`) calls the new `zones/baths_suite3.build_room`: the 47 pieces that changed,
  in plan feet. It reads the room from the floor slab, the west tile's face and the wet wall's
  return from the built pieces, and the tile's hole from the built jambs, and refuses to build
  when one of them is not where the spec has it.
- Why after the warp: in this room the warp reshapes fitted pieces 1.1 times along x and
  unevenly along z, and moves loose ones rigidly, in clusters. A vanity written on the concept
  plan would have its top stretched against a rigid basin, tap and mirror. In plan feet every
  number above is written down as it is built.

### Model check

`house_v16.blend` against `house_v15.blend`, object by object (place, size, mesh and
materials): 7337 objects in both. 2 removed (`A3 fluted east`, `A3 tile north 0`), 2 added
(`A3 fluted north`, `A3 tile east 0`), 59 changed: the fourteen pieces of the door wall in
`shell` and `openings`, each in its extent only, and 45 in `zone_baths_suite3` (the vanity
with basin, tap, mirror and outlet, the towels and the soap, the towel bar, the toilet with
its flush plate, the paper holder, the door wall's three tiles), moved or reshaped with the
same names, counts and materials. 7276 are identical, among them the 45 kept pieces of this
bathroom, both cans, all 118 lights, the floor, the ceiling and the 624 objects of the
bedrooms. Nothing off the round's list differs. `check_holes.py` prints its one baseline line.

### Tour data

- **Schedule:** door D05 has start 3.63, end 6.13 and width 2.5 (`bed3_bath_door()` in
  `apply_revisions_web.py`, from `BED3_BATH_DOOR_X`); its line, head and type stay. No other
  row of `measurements.json` differs: the note of M09 tells of the room's size and of W11.
- **Scene:** the fourteen pieces of the door wall take their new extent along x in place, by
  index (`bed3_bath_door_wall()`: 3355, 3357 to 3363, 4024, 4025, 4028 to 4031). The concept's
  fixtures of this bathroom (objects 3527 to 3542) stay where the concept had them, like all
  the concept's furniture: nothing on the web side draws them and an index may not shift.
- **Stops:** 52 sweeps, 67 links, one graph, with the same links and the same `visible` pairs
  as before. **`Y1` moved 0.56 ft, from (7.00, 43.75) to (6.50, 44.00)**; no other stop moved,
  none is new, none is gone. Why: with the door's east jamb 6 7/8 in further west, the
  straight line from `A3` (4.5, 41.0) to `Y1` at its old place passes the jamb's corner at
  0.19 ft, and `place_sweeps.py` asks 0.45 ft a side for a link. Left alone, the tool keeps
  `Y1`, drops the link and joins the bathroom to the tour with a 53rd stop, `Y4` at
  (4.00, 44.00), in the strip between the bed's head and the bathroom wall: 46 % of the
  toilet's width is in plain view from there, which would have put the owner's complaint back
  into the tour. That run was rejected. `Y1` is a bridge stop, not a seed (`NODE_MOVES` does
  not reach it), so its place was set in the copy of `sweeps.json` given to `--keep`
  (`README.md`, "Add or move sweeps"), and the tool kept it there. At the new place it has
  1.56 ft of clearance (1.31 before), walks straight to `A3` (the widest body that passes is
  0.50 ft a side; the jamb's corner is 0.51 ft off the line) and to `B3`, sees `Y2` and `Y3`,
  and sees nothing of the toilet. Its opening view is the one it had (yaw 165°, level: across
  the bedroom to the bay). `Y3`'s opening view is the one it had too (yaw 15°: the bathroom
  door is in it, left of its middle), and so is `A3`'s (yaw −75°: the shower window).
- **`sweeps.json`** differs in `Y1`'s place and clearance, in `generated_from`, in the name of
  the kept layout and in one statistic (`reachable_sqft` 816.6, it was 817.6: 22 grid cells of
  floor fewer east of the door's centre line, in the bathroom and in the doorway, and 7 more,
  in the doorway west of them and in front of the vanity). Its `"keep"` block counts all 52 as
  unchanged, `Y1` among them, because it compares with the copy it was given.
- **Texts:** `owner_changes_16` (four entries, `changes_16()`: the vanity that faces the door,
  with the owner's words; the toilet; the door, with what it hides and the one sentence about
  the bed; what stays). No entry of an earlier round describes what this round changed (the
  sixth round's entry about the shower window is still true), so none is reworded. No Design
  view shows this bathroom: `design.json` is unchanged, and view `B3`'s "The bathroom and
  compact closet remain on the opposite wall" holds.
- **Plan drawing:** eight elements differ, all at D05: the wall east of the door, the pocket's
  two faces, the leaf, the door's dashed line, its tag (box and text) and its hit rectangle.
- **Web model:** by the bake's name rules (`bake_web.classify`, run on both builds) the
  classes are what they were: `A3 fluted north` is `furniture` as `A3 fluted east` was,
  `A3 tile east 0` is `wall` as `A3 tile north 0` was, the vanity's pieces are `base`, the
  mirror's `decor_high`, the fourteen pieces of the door wall `wall`. Two things changed
  region: the paper holder's rose (`0_3`, on the door wall) and the soap (`0_2`).
- **Which panoramas the change touches** (rays from every stop on `house_v15.blend` and on
  `house_v16.blend`, `Y1` at its new place): `A3` (24.3 % of the view), `Y1` (7.9 %), `B3`
  (0.94 %), `Y3` (0.79 %), `Y2` (0.50 %), `Y0` (0.26 %) and the entrance `E0` (0.16 %: through
  the bedroom's door it looks along the door wall at the bathroom door's jambs and the filled
  wall). The other 45 see no changed surface, also at twice the resolution: `C3` and the hall
  stops among them. Followed through the nine mirror panes of the house, no stop sees a
  changed surface in a mirror only. Of the hero stills `front` (0.40 % of the frame: through
  the bay window and the open bathroom door); `B3`'s looks away. Of the 32 exterior frames
  `o16` to `o21`, each at most 0.028 % of the frame, most of it through the obscured glass of
  W11.

### Release

- **Release:** `2026-12-07a` (GitHub Pages only).
- **Rendered:** 7 panoramas at 8192 px and 192 samples on the final build, the seven that see
  the change: `A3 Y1 B3 Y3 Y2 Y0 E0`, `Y1` from its new place. The other 45 are the files of
  the earlier releases. The hero still `front` is new (2400 px, 1024 samples): through the
  bay window it sees the bathroom door, darker now, with the mirror's edge in it. The other
  stills and the 32 exterior frames are untouched (`o16`..`o21` see the change in at most
  0.028 % of the frame). The bake is new. Render time 38 min (panoramas 23, the still 2,
  bake 13). No panorama was repaired by hand: the step across each one's left / right edge is
  what it was in the live file.
- **What the new panoramas show besides the bathroom** (found by the picture check). The
  live `A3 Y1 B3 Y2 Y3` were still the seventh round's renders (the model of 2026-11-21);
  the live `Y0` and `E0` date from 2026-11-30. So the new `B3` and `Y1` show the entrance,
  seen through the bedroom's own door, in the light `Y0` and `E0` have shown since then: its
  wall is 6 to 14 levels darker and warmer than in the live `B3` (182/174/165 to 174/160/144
  around the line drawing). `Y2` and `Y3` carry a trace of the same on the floor by the entry
  door (at most 9 levels over 0.6 % of the view, not seen side by side). Nothing was changed
  there; the pictures were published as rendered and the owner was told on the preview page.
- **Pins:** unchanged. The render's own metering moved the bathroom's stop by 0.08 EV (`A3`
  +1.79 from +1.70: the room's median is a little darker with the black wall facing the stop),
  the moved `Y1` by 0.02 EV and the other five by 0.005 EV or less. The fifteenth round's
  `pins.json` was kept, so that every unchanged surface renders as it did. From the bedroom
  the doorway is darker than it was (it frames the black fluted wall); no light was changed.
- **Tests:** 163 of 163 browser tests pass on the published tree (2026-12-07, 12 min 57 s).
- **The Netlify mirror is still on the seventh round's release (2026-11-21c)**;
  `tools/web/deploy_mirror.sh` was not run in this round either.

## Seventeenth round (2026-12-08): the primary bath laid out again to the owner's words

The owner: "can you do this? when we enter the primary bathroom, the right hand side we have
sinks, and the on the opposite wall, we have tubs, walking shower and toilet, they are all
placed vertically. The toilet is close to the window, the tub is in between, and we can see the
shower directly from the door". The round is this bathroom's fit-out, with the pieces the room
already had, and nothing else: a round that changed more than the owner meant was taken back
("Eighth round", "Thirteenth round").

### How the words were read

The room (M03, stops `S1` and `A0`) is 9'-6" × 9'-5"; its door is at the east end of the north
wall, the walk-in closet is behind the north wall, the window W13 is in the west wall, Bedroom 4
is behind the south wall.

- **"the right hand side we have sinks":** the double vanity on the north wall, the wall shared
  with the walk-in closet, west of the door: on the right hand as one walks in. The owner used
  "On the right hand side" for exactly this wall on 2026-12-01 ("Twelfth round") and "left as I
  walk in" for the east side on 2026-11-30 ("Eleventh round").
- **"the opposite wall":** the far wall, the south wall.
- **"placed vertically":** each piece lengthwise, north to south. It is this owner's word for
  that: the eleventh round's "put the shower and the bathtub vertically", the twelfth's "the
  double sink is vertically there".
- **"walking shower":** a walk-in shower, one that is entered without a door.
- **"The toilet is close to the window, the tub is in between, and we can see the shower
  directly from the door":** the toilet at the west end of the row, the tub in the middle, the
  shower at the east end, straight ahead of the door (the door's opening is x 6.925..9.425, the
  shower x 6.725..9.725).
- **No other reading fits the room.** A row along the west wall needs 10'-4" in 9'-5". With
  the sinks on the window wall the opposite wall has no place "close to the window".
- The reading was put back to the owner on a page with plan drawings before the build, and
  before the renders eight before / after pictures of the model with what the layout costs
  ("What it achieves and what it costs").

### The layout's place in the history

It is the eleventh round's row (2026-11-30, commit 949859f) with the toilet and the tub changed
over and the shower made a walk-in, and the fifteenth round's cabinet on the tenth and eleventh
rounds' vanity wall. The shower is open toward the door for a reason of that time: after the
eleventh round the owner asked "why I feel the primary bath is smaller than the actual size?",
and the cause found then was the shower's glass front and door, which stood 4'-5" in front of
the room's door. So this shower has no glass door and no return panel: with its north end open
the eye runs from the door to the far wall.

### Built

Numbers in `bl/revision_spec.py` ("v17 bath"), built by `bl/zones/baths_primary.py`
(`revisions.primary_bath_fit_out`). `baths_primary_kit.py` and `baths_primary_mats.py` are
unchanged: every piece is made by the helper that made it before. The build is
`house_v17.blend`. All numbers are plan feet on the built model.

*The eighteenth round built nine small refinements into this layout ("Eighteenth round"). Of
the list below it replaced the toilet (a wall-hung bowl without a tank, on a low ledge; the
bowl's front at z 26.097), the paper stand (a holder on the west wall) and the point drain (a
slot drain along the shower's back wall: `BATH_SHOWER_DRAIN` holds its place now, and this
round's is `BATH_SHOWER_DRAIN_V17`), moved the exhaust grille over the shower's entrance
(`BATH_EXHAUST`; its place until then is `BATH_EXHAUST_V12`) and the cactus 3 in east, and
added a stay on the glass panel, a light in the niche, a towel rail under the window, frosted
glass in the window's lower lites and a second outlet in the vanity's upstand. What follows is
this round's, as it stood until 2026-12-09.*

- **Vanity** on the north wall (`BATH_VANITY`, `BATH_VANITY_BAYS_X`, `BATH_BASINS_X`): the
  fifteenth round's cabinet, turned. Envelope x 0.225..6.642 (6'-5"), z 18.945..20.695 (1'-9"),
  the marble's top at y 2.830. A 2 in filler closes it to the west wall; its frame-and-panel
  end is free at x 6.642, 3 in west of the door's frame; the fronts and the break-front face
  south. Bays along x: 0.392 | 2.767 | 4.267 | 6.642 (sink bay, drawer bay standing 3 in back,
  sink bay). Basins, taps, mirrors (y 3.85..6.35) and lamps on x 1.5795 and 5.4545. On the top
  the cactus, the two hand towels and the soap, as they stood relative to the cabinet.
- **Stone and beam:** `A0 tile north stone` on the north wall behind the vanity, floor to
  ceiling, x 0.225..6.835, with a white stop (`A0 stone end stop`) x 6.835..6.895 at the door's
  frame; the hewn wall beam x 0.205..6.875, y 6.70..7.34. The west end of the stone meets the
  west wall north of the window (the window's north jamb is at z 20.85, the vanity's front at
  z 20.695). The east wall south of the linen niche is the shell's painted wall with the white
  tile base, as far as the shower's tile.
- **Outlet** on the west wall over the vanity's end (z 19.785..20.015, y 3.41..3.79); **light
  switch** on the east wall just south of the linen niche (z 20.995..21.375): the eleventh
  round's places. **Vanity mat** x 1.817..5.217, z 20.830..22.730, centred on the two basins.
- **Toilet** at the west end of the row (`BATH_TOILET_X`, `BATH_TOILET_WALL`): centre line
  x 1.725, 18 in from the west wall (17.2 in from its tile base) and 18.0 in from the tub; tank
  on the south wall, the bowl's front at z 26.037, facing north; 64 in of floor before the bowl,
  to the vanity. The timber shelf with its still life is above the tank. The paper stand stands
  against the west wall just in front of the bowl's line (base x 0.330..0.870,
  z 25.030..25.570), its arm toward the bowl; it does not stand beside the bowl.
- **Tub** in the middle (`BATH_TUB`): the same freestanding oval, 2'-7" × 4'-10",
  x 3.225..5.802, z 23.445..28.278, 1 in off the south wall, 10 7/8 in from the shower's glass.
  Its floor-standing filler stands on its east side at (5.83, 24.25) (`BATH_TUB_FILLER`). The
  towel bar is on the south wall over the tub's south end, centred on x 4.5135, at y 4.167
  (50 in).
- **Walk-in shower** in the south-east corner, straight ahead of the door (`BATH_SHOWER`):
  x 6.725..9.725, z 23.362..28.362, 3'-0" × 5'-0". It has no door: the whole north end is open
  toward the room's door, 2'-11" clear between the glass and the east wall's tile. One fixed
  frameless glass panel (`A0 shower glass west`) stands on its west side, on x 6.725 from
  z 23.362 to the south wall, y 0.078..6.6, in a floor channel and a wall channel; its north
  edge is free. Matte white tile on the east wall (from z 23.23, ended with the white edge
  profile) and on the south wall, mosaic floor, flush stone thresholds across the open end and
  under the glass. The exposed set (rain head, hand shower, valve) is on the east wall, rain
  head and centre drain at z 26.50 (`BATH_SHOWER_DRAIN` (8.225, 26.50), 3.14 ft from the open
  end). The tiled niche is recessed into the south wall (`BATH_SHOWER_NICHE`, x 7.525..8.925,
  y 4.03..5.23, 0.25 deep; `BATH_SHOWER_NICHE_WALL` 'south') and faces the door.
- **Robe hooks:** two, on the east wall between the linen niche and the shower's tile, at
  z 21.9 and 22.5, y 5.6. **Bath mat** before the open end, x 7.225..9.225, z 21.882..23.232.
- **The old places made good:** the east wall where the vanity, the mirrors, the lamps, the
  stone, its stop and the beam were; the north wall where the toilet, the shelf, the paper
  stand and the towel bar were; the floor under the window where the tub stood; the south-west
  corner where the shower stood with its glass, tile, niche, mosaic and thresholds: the room's
  stone floor, painted white wall and white tile base, with no trace. The niche's recess in the
  west wall is closed and that wall is whole.
- **Gone:** the shower's glass door, the narrow fixed strip beside it and their fittings (a
  channel, two hinges with their plates, two corner clamps, the door pull): thirteen objects.
  Nothing else of the room's fit-out went, and nothing new was invented.
- **Ceiling:** nothing moved. The four cans at (4.18, 22.2), (7.58, 22.2), (3.25, 26.86) and
  (7.58, 26.86) and the exhaust grille at (4.18, 24.53) are where the twelfth round put them;
  the nearest can stands 0.855 ft from the glass line, and the grille is over the tub.

### What it achieves and what it costs

Measured on the built model and on the live one (`house_v16.blend`) by the engineer and again,
by another method, by the verifier; the two agree within one point and 1 in. Eye height
5.085 ft, both doors open as built, clear glass passed, direct view; shares of the toilet are of
its outline as that viewer sees it.

*The rows of the toilet are of this round's toilet with its tank. The eighteenth round
replaced it with a wall-hung bowl on a ledge and measured again, in picture area ("Eighteenth
round", "What it achieves and what it costs"). Since then there are 65 in of floor before the
bowl, the largest clear circle on the floor is 43 in, the open floor outside the shower
47 sq ft, and the last step to the toilet 30 1/2 in between the paper roll and the tub.*

| | New | Until this round |
|---|---|---|
| Straight ahead of the door, the first thing on the plan | 9.35 ft (9'-4") on the door's centre line: the shower's own back wall | 2.99 ft: the vanity's end, over more than half the door's width |
| The toilet from the doorway's middle (8.175, 18.945) | 63 % (11.4 ft away; the tub hides the rest) | 91 % (5.1 ft away) |
| The toilet from `S1` (8.25, 20.5) | 60 % | all of it |
| The toilet from the vestibule's stop `S0` (9.0, 15.75) | **30 %, and 83 % of its tank's top**, at the right edge of the doorway over the tub's rim | nothing (the open door's leaf) |
| The toilet from the hall's stop `T2` | nothing | 46 % |
| The toilet from the bedroom's stops `P0` and `P4` | nothing | nothing |
| Floor before the bowl | 64 in, to the vanity | 49 in, to the shower's glass |
| Shower floor | 14 sq ft, open | 11 sq ft |
| Open floor outside the shower | 48 sq ft | 51 sq ft |
| Largest clear circle on the floor | 45 in, between the vanity, the window's sill and the tub | 55 in, mid-room |
| The way from the door to the bowl's front, at the narrowest | 32 in, between the vanity's free corner and the edge of the shower glass; the last step, between the paper roll and the tub, 29 in | 34 in |

- **Achieved:** the owner's "we can see the shower directly from the door". Going south from
  the door nothing stands on the centre line before the shower's back wall. The toilet stands
  11 ft from the doorway instead of 5 and has left the hall's view. There are 64 in before the
  bowl and a larger shower.
- **What it costs, told to the owner before the renders:** through the open bath door the
  toilet is in view from the vestibule's stop, where none of it showed (the top of its tank at
  the right edge of the doorway, over the tub's rim). The way to the toilet and the tub passes
  the sinks: 2'-9" between the vanity's front and the tub's north end. The open floor is 3 sq ft
  smaller and the largest clear circle 10 in smaller. The tub no longer stands under the
  window; 10 7/8 in lie between the tub and the glass panel. The west basin's centre line is
  16.3 in from the window wall. The change list says the part about the toilet in one
  sentence; no text says that the toilet is hidden.
- **What the doorway frames** (rays through the bath's clear opening): from `S0` the stone
  floor, the shower's white tile on its south and east walls with the niche, the painted south
  wall west of the shower, the shower's mosaic, the tub, the vanity's free end, the bath mat
  and, in under 1 % of the opening, the toilet. From `T2` the vanity's free end, top and front,
  the west wall, the window W13, the floor, the door's west jamb and the stone's white stop;
  nothing of the toilet, which filled 12 to 14 % of the opening before.

### What stayed

The room's four walls and its size; the door D08 from the vestibule with its frame, leaf and
swing; the linen niche with its shelves and towels; the window W13 with frame, grid and glass;
the skylight W20 and its well; the ceiling beam; the four cans, their lights and the exhaust
grille; the floor and wall finishes; every piece itself (the cabinet with its top, basins and
taps, the mirrors, the lamps, the stone, the beam, the toilet, the tub and its filler, the
shower's set, tile, niche, mosaic and thresholds, the shelf, the towel bar, the hooks,
the mats, the paper stand, the switch, the outlet); the vestibule, the closet, the bedroom and
every other room. The shower's glass is the one exception among the pieces: the door, the
narrow pane beside it and the 4'-0" fixed pane are gone, and the one fixed panel on the tub's
side is a new, longer pane of the same frameless glass.

*Of this list the eighteenth round changed the window's glass (its three lower lites are
frosted), the exhaust grille's place, the toilet (a wall-hung bowl) and the paper stand (gone:
a holder on the wall), and it added a second outlet.*

### Worth knowing

- **Towel bar at 50 in (y 4.167), not at the 3.3 ft it had.** On the south wall at 3.3 ft the
  towel hung 6.6 in below the tub's rim and through it (the tub stands 1 in off that wall). At
  50 in its hem is 3.8 in above the rim.
- **Filler at (5.83, 24.25):** 0.08 ft east of the place first drawn, where its flange stood
  0.31 in from the rim. Where it stands it is 0.228 ft off the rim, as it has been since the
  eleventh round, and 9 in from the glass. Its lever is on its far side: the piece was moved
  without being turned.
- **Paper stand:** against the west wall just in front of the bowl's line, its arm turned
  south, toward the bowl, so that the roll hangs 1.76 ft from the middle of the bowl. It
  stands in the passage down to the toilet: 29 in are left between the roll and the tub
  (2'-4" was wanted). Beside the bowl there are only 10 3/4 in. (Gone in the eighteenth
  round: the paper hangs on a wall holder, and 30 1/2 in are left.)
- **Rain head** centred on x 8.18, 0.045 ft west of the drain: the set's reach is what it was.
  (The drain of this round; the eighteenth round's slot drain lies along the back wall, and
  the set's z is `BATH_SHOWER_SET_Z` now.)
- **East wall tile:** its one joint is on z 26.50, behind the riser. It starts at z 23.23,
  0.12 ft north of the open end's line, with the white edge profile; without the hinge plates
  that covered it, the profile's north face reads as a thin warm line from the door (it faces
  the stone wall and the lamps).
- **Bath mat** laid across the open end, its 2.0 ft along it, as it lay along the shower door
  before.
- **The east lamp** follows the east basin: its arm stands 0.15 ft west of the ceiling beam and
  its top 0.15 ft under it.
- **The soap pump's nozzle** was not turned with the cabinet; it points east along the wall.
- **The cabinet's mesh** is divided otherwise than on the east wall (133 vertices against 129)
  and is the same solid: built on the live model, the turned `_vanity` gives 57 pieces
  identical to the live ones.
- **Thirteen far objects** outside the bath have another face order from build to build; their
  places, sizes and materials are equal. A stricter signature than the one used will show them
  in any pair of builds.
- **Reflections:** the glass panel and the nickel wall channel mirror the window, the skylight
  and the stone; from the door a second, faint niche beside the real one is its reflection in
  the glass.

### How it is built

- **Constants that changed meaning** (back to the tenth and eleventh rounds'): `BATH_VANITY`
  (x0 the west wall, x1 the free end, z1 the front: x1 − x0 is the length again), `BATH_SHOWER`
  (x0 the west glass line, x1 the east wall, z0 the line of the open north end, z1 the south
  wall), `BATH_SHOWER_NICHE` (x0, x1, y0, y1, depth). **New values:** `BATH_SHOWER_DRAIN`,
  `BATH_SHOWER_NICHE_WALL` ('south'), `BATH_TUB`, `BATH_TUB_BASIN`, `BATH_TUB_FILLER`,
  `BATH_TOILET_X`, `BATH_TOILET_WALL` ('south'), `BATH_TOILET_CLEAR`, `BATH_STONE_WALL`
  ('north'). **Added:** `BATH_BASINS_X`, `BATH_VANITY_BAYS_X`. **Kept for the older rounds'
  texts:** `BATH_SHOWER_V12`, `BATH_SHOWER_DRAIN_V12`, `BATH_SHOWER_NICHE_V12`,
  `BATH_SHOWER_NICHE_V12_WALL`, `BATH_TUB_V12`, `BATH_TUB_FILLER_V12`, `BATH_TOILET_V12_X`,
  `BATH_TOILET_V12_WALL`, `BATH_VANITY_V12`, `BATH_STONE_WALL_V12`, `BATH_BASINS_V15_Z`,
  `BATH_VANITY_BAYS_V15_Z` (and, as before, `BATH_BASINS_V12_Z` and every `*_V10` / `*_V9`
  name). **Gone:** `BATH_BASINS_Z`, `BATH_VANITY_BAYS_Z` (their numbers are the two `*_V15_Z`
  names). **Unchanged:** `BATH_CANS`, `BATH_EXHAUST`, `BATH_VANITY_SETBACK`, the window, the
  skylight, the door, the linen niche. `BATH_SHOWER_DOOR_W` stays for the older rounds' texts;
  nothing is built from it. (Since the eighteenth round `BATH_SHOWER_DRAIN` and `BATH_EXHAUST`
  hold that round's values; this round's are `BATH_SHOWER_DRAIN_V17` and `BATH_EXHAUST_V12`.)
- **`baths_primary._vanity(ctx, wall, env, bays, basins, send)`** is one function that takes
  its wall, so that a later round can turn the cabinet again; `_vanity_front` returns a pair.
  The mat's rule is new (centred on the two basins, 0.135 ft before the front line).
- **The niche recess** is in the south wall again (`_niche_recess`, the eleventh round's code
  path): the shell's `1853 Old front wall below ensuite` is cut to x 0..7.525 and four pieces
  with its name and materials stand east of, below, above and behind the niche; 0.110 ft of
  wall is left behind it, and Bedroom 4's face is one plane. The west wall's piece 3166 (its
  solid part south of the window) is one box again (z 24.85..28.542).
  `revisions.bath_window` needed no code: its guard of the eleventh round leaves the west wall
  whole when the niche is not in it. `bl/revisions.py` differs in docstrings and one comment.
- **`apply_revisions_web.py` stops on a changed spec:** `changes_17()` and the note of M03
  check the live constants before they write; the entries of the eleventh, twelfth and
  fifteenth rounds read the `*_V12` and `*_V15_Z` names and check, besides their own round's
  layout, what their closing clause says of the seventeenth.

### Model check

`house_v17.blend` against `house_v16.blend`, object by object (place, size, mesh and
materials): 7337 objects before, 7324 now. 33 removed, 20 added, 191 changed, 7113 identical.
Outside `zone_baths_primary` exactly ten objects differ, all in `shell`, the pieces of the two
re-cut walls: wall 1853 changed and its four niche pieces added (the recess opens in the south
wall), wall 3166 changed and its four niche pieces removed (the recess closes in the west
wall). In the zone 189 changed, 29 removed, 16 added, 45 identical (the ceiling beam, the
exhaust and its slots, the linen niche's 34 pieces, two runs of tile base). The four cans with
their lenses, trims and lights are identical; all 118 lights have their energy, colour and
size, the two vanity lamps' lights at their new places. 509 materials in both: no shared
material differs; of the bath's own, `striped_hand_ns` is no longer made, `shower_tile_east` is
made again, and two differ in node settings (`jute`: the mats' stripes run along x;
`shower_tile_south`: a joint offset). No zone object has "door", "leaf", "jamb" or "baseboard"
in its name, and the 20 wall-finish pieces carry `tg_class = 'wall'`. `check_holes.py` prints
its one baseline line.

### Tour data

- **Schedule:** the note of M03 is written for the new layout (`suite_rooms()` in
  `apply_revisions_web.py`, from the live constants, after a check of them). It says "over the
  open floor between the vanity and the toilet" of the window W13, where it said "over the
  tub". No other row of `measurements.json` differs.
- **Scene:** no object differs. The web scene never had the pieces of the two walls the niche
  is cut into: 1853 and 3166 are whole boxes there.
- **Stops:** 52 sweeps, 67 links, one graph, with the links it had (`S0`-`S1`, `S1`-`A0`).
  **`A0` moved 2.80 ft, from (4.75, 23.0) to (2.0, 23.5)** (`NODE_MOVES`); no other stop moved,
  none is new, none is gone. Why: where it stood, the north end of the tub is 0.59 ft away (at
  0.6 ft height, due south), and `place_sweeps.py` asks 0.9 ft of a kept stop; left alone the
  tool moves it to (6.0, 22.25). The new place is the room's largest piece of clear floor, in
  front of the window and under the skylight, between the vanity and the toilet: 1.74 ft to
  the tub, 1.78 ft to the window wall. From there one looks back over the room. Its straight
  line to `S1` is 6.93 ft and passes 0.52 ft from the corner of the vanity's top; the widest
  body that walks it both ways is 0.52 ft a side, 0.07 ft over the rule's 0.45. `S0`-`S1` has
  0.36 ft to spare, as before. One `visible` pair went: `A0`-`S0`. `S1` stays at (8.25, 20.5);
  its clearance reads 1.60 ft (1.38 before, when the vanity's end stood south of it). A place
  in the passage between the vanity and the tub, (4.5, 22.2), passes the rules too; it stands
  1.5 ft from the vanity's front, too close to see the vanity wall, and was not used.
- **`--max-sweeps 50` stays, for a new reason.** Without it the fill puts a 53rd stop, `A2` at
  (8.0, 27.0), inside the walk-in shower, whose floor has no door before it now, and links it
  to `S1`. With `A0` left at its old place the fill also put a stop `A4` at (1.75, 24.25), in
  front of the toilet. Both runs were rejected (`README.md`, "Add or move sweeps").
- **Opening views** (`OPENING` in `apply_sweeps.py`), each checked by rays on the built model
  with the page's field of view (68° high; a 16:9 screen is 100° wide). `S1` (−172°, −10°),
  which is yaw 188°, the owner's "we can see the shower directly from the door": the shower's
  back wall with the niche lies on the middle third of the picture (35 to 53 % of its width),
  the tub and the toilet to its right (to 89 %), the robe hooks at the left edge; the toilet
  and the shower set are whole in the frame, and the tub's near end runs out of the bottom
  edge. `A0` (25°, −5°): the vanity wall in perspective, both mirrors whole (9 to 37 % and 53
  to 66 % of the width), the lamps and the beam on the stacked stone, then the door (66 to
  78 %) and the linen niche (77 to 94 %), each from its head down to the floor line, which
  lies at the bottom edge of the picture (the door's 1 % of the height under it, the niche's
  5 %); nothing of the toilet, which is behind the visitor. On a 3:2 screen the niche's right
  edge is cut by 3 % of the width, on a 4:3 screen by 9 %.
- **Hero still `A0`:** its camera is set again (`data/hero_cameras.json`): eye (9.0, 5.2, 22.6),
  aim (2.725, 4.35, 19.5), 82°, exposure bias 0.45, white balance 6475 K / −6.7, which is the
  stop's own pin (the still's automatic balance, 7130 K, made the lamp-lit marble and cabinet
  warmer than the tour shows them). It stands by the east wall and looks at the
  vanity wall: both basins, both mirrors and both lamps on the stacked stone, the window and the
  skylight, the door's casing at the right edge. No tub and no toilet are in the frame; in this
  round's picture the right mirror shows the window and the paper stand (the stand is gone
  since the eighteenth round, which renders the still again from the same camera). The eye is
  0.76 ft north of the free edge of the
  shower's glass panel, so that the edge is out of the frame: from (9.0, 5.1, 23.2), tried
  first, the edge drew a hairline down the picture, across the window.
- **`sweeps.json`** differs in `A0`'s place, clearance and `visible`, in `S0`'s `visible`, in
  `S1`'s clearance, in `generated_from`, in its record of the kept layout (51 unchanged, `A0`
  moved 2.8 ft, with a note) and in three statistics: `reachable_sqft` 819.2 (it was 816.6),
  the median link 5.07 ft (5.05) and the median clearance 1.83 ft (1.87).
- **Texts:** `owner_changes_17` (five entries, `changes_17()`: the request with the owner's
  words and the layout; the vanity; the row; what one sees, with the sentence about the
  toilet; what stays). The entries of earlier rounds that tell of this bathroom keep their
  words and say what the seventeenth made of them: the tenth round's entry about the bath, all
  five of the eleventh, all six of the twelfth, the thirteenth round's line, the fourteenth's
  first entry, the fifteenth's first and last. The Design view `A0` has the sentences that
  place the fixtures rewritten (`design.json`, hand-edited). `SUPERSEDED` lost five phrases
  that are true again ('in a row along', 'the vanity wall, the north wall', 'south-east corner
  behind', 'along the south wall', 'the south wall, behind') and gained seven of the twelfth
  round's view.
- **Plan drawing:** byte for byte what it was. It draws no fixture, and `A0` stays east of the
  west wall, so W13's tag keeps its side.
- **Web model:** by the bake's name rules (`bake_web.classify`, run on both builds) no piece
  that keeps its name changes class: the stone, its stop, the shower tile with its profiles
  and the niche's lining and the tile base are `wall` by `tg_class`, the vanity's pieces
  `base`, the mirrors and the lamps `decor_high`, the toilet, the tub and the shower's fittings
  `furniture`, the pieces of walls 1853 and 3166 `wall`. One pane is `glass` where three were.
  66 pieces changed region with their place. (Since the eighteenth round W13's glass is two
  pieces, both `glass`.)
- **Which panoramas the change touches** (rays from every stop on `house_v16.blend` and on
  `house_v17.blend`, `A0` at its new place): `A0` (48.8 % of the view), `S1` (38.3 %), `S0`
  (4.3 %), `P0` (0.98 %), `P5` (0.52 %), `T2` (0.44 %), `P2` (0.32 %) and `P3` (0.09 %). The
  other 44 see no changed surface, also at twice the resolution. `B4`, `GA` and `Z0` look at
  Bedroom 4's face of wall 1853, the same plane and finish in both builds. Followed through
  the nine mirror panes of the house, `P2` sees a changed surface in a mirror only (0.05 % of
  its view, in the arched mirror on the bedroom's east wall); no stop outside the eight does.
  The vanity's two mirrors face south now: `A0` and `S1` see them, `S0` and `P3` no longer do.
  Of the hero stills only `A0`'s own sees the change. Of the 32 exterior frames nineteen see a
  patch of the bath through W13 or the skylight, at most 0.040 % of the frame (an upper bound:
  the side yard's fence and evergreen are not in the test).

### Release

- **Release:** `2026-12-08a` (GitHub Pages only).
- **Rendered:** 8 panoramas at 8192 px and 192 samples on the final build, the eight that see
  the change: `A0 S1 S0 P0 P5 T2 P2 P3`, `A0` from its new place. The other 44 are the files of
  the earlier releases. The hero still `A0` is new (2400 px, 1024 samples), from the camera
  given under "Tour data". The other stills and the 32 exterior frames are untouched (nineteen
  frames see the bath in at most 0.040 % of the frame). The bake is new. Render time 41 min
  (panoramas 26, the still 2, bake 13).
- **Two repairs in panoramas**, both found by the picture check (the unrepaired renders are
  kept in `.cache/panos_v17_raw/`).
  `P2`, as in the fourteenth and fifteenth rounds: the new render drew the dark hairline down
  the garden door's meeting stiles again (x 2751..2753). The same strip (x 2742..2764,
  y 1774..3165, feathered) is copied from the live `P2`, the fifteenth round's repaired file:
  the same model there, the same camera and exposure pin; on both sides of the strip the two
  files agree to 0.3 of a level.
  `A0`: through the window W13 the stop's new place sees a near-black triangle under the low
  end of the west neighbour's eave, 44 x 38 px (1.8° x 1.5°) at yaw −62°, pitch +12.5°. A
  face is missing in the neighbour's massing model there and one looks into the hollow box;
  from the stop's old place only a sliver of it showed at the window's jamb. The exterior
  model is not this round's and was left as it is. In the panorama the triangle (inside
  x 2664..2712, y 1735..1778; 1208 px changed) is filled with the wall face that lies under
  and beside it. No other stop of the eight sees it, and the hero still does not. It is worth
  closing in the model when the exterior is next worked on.
- **Pins:** unchanged; `pins.json` is the file the sixteenth round used. The render's own
  metering moved `S1` by 0.20 EV (+1.43 from +1.63: the stone wall beside the stop gave way to
  a white one), the moved `A0` by 0.07 EV (+1.02 from +1.09) and the other six by 0.03 EV or
  less, all under the 0.3 EV at which the pins are solved again. So every unchanged surface
  renders as it did.
- **Tests:** 163 of 163 browser tests pass on the published tree (2026-12-08, 12 min 42 s),
  run again after the two repairs, the still and the two corrected sentences of the change
  list (the eleventh round's shower entry; this round's "What stays").
- **The Netlify mirror is still on the seventh round's release (2026-11-21c)**;
  `tools/web/deploy_mirror.sh` was not run in this round either.

## Eighteenth round (2026-12-09): nine small refinements of the primary bath

On 2026-12-09 the owner asked "do you think there is any other good desgin suggestions?". A
paper review of the as-built bathroom (four designers, three sceptics, nothing built, every
number checked on the built model) found the layout right and gave a numbered list of seven
small refinements plus builder's notes. The owner answered "ok put these optimization into it"
and chose, when asked which, **"Seven + fan and outlet"** and, for the window, **"Frosted lower
panes"**. The seven numbered refinements, the exhaust grille and the second outlet are the nine
things this round builds. Each is a fitting or a fixture in the seventeenth round's layout,
which does not move, and nothing else: a round that changed more than the owner meant was
taken back ("Eighth round", "Thirteenth round").

### The review's verdict

- **The layout is right as built** (the seventeenth round's: the vanity on the right, the
  toilet, the tub and the walk-in shower in a row on the far wall, the shower straight ahead
  of the door). The owner's sentence of 2026-12-08 stays true in every clause.
- **Seven refinements, numbered for the owner:** a stay for the shower's long glass panel, a
  toilet without a visible tank, the paper on the wall, a towel rail under the window, privacy
  glass in the window's lower lites, a slot drain along the shower's back wall, a light in the
  shower niche. **Asked which to build, the owner chose the seven and two more:** the
  exhaust grille over the shower's entrance and a second outlet at the vanity.
- **Weighed and dropped:** marble on the shower's back wall, a darker shower floor, the tub
  moved 3 in off the far wall, a foot rest in the shower, the ceiling beam moved over the
  glass, a wet zone, a built-in tub, another door, a shorter vanity, a skylight over the
  shower.
- **Never to be built here** (parts of plans the owner withdrew or complained about): a
  partition beside the toilet, a smaller tub, any glass toward the door, anything in or across
  the shower's open north end.

### Built

Numbers in `bl/revision_spec.py` ("v18 bath"), built by `bl/zones/baths_primary.py`
(`revisions.primary_bath_fit_out`) with seven new helpers in `baths_primary_kit.py`; the
window's glass by `revisions.bath_window`. The build is `house_v18.blend`. All numbers are plan
feet on the built model; heights are plan y, and the bath's floor tile lies at y 0.028.

1. **Stay** (`A0 shower stay`, `A0 shower stay clamp`, `A0 shower stay rose`;
   `BATH_GLASS_STAY`): one round rod in the room's brushed nickel, 0.0625 thick (3/4 in), on
   the glass line x 6.725 at z 23.420, 0.058 ft inside the glass's free north edge, from the
   glass's top edge (y 6.600, 6'-7") straight up to the ceiling (y 8.000); 16.4 in show
   between the clamp and the rose. The clamp grips the top 0.9 in of the glass; the rose
   (radius 0.060) lies on the ceiling. The rod stands 7.1 in east of the ceiling beam's east
   face (x 6.1325). Nothing goes to a wall, and nothing stands in or across the shower's open
   end. The glass panel, its two channels and the thresholds are the identical objects.
2. **Wall-hung toilet on a ledge** (`A0 WC pan`, `A0 WC seat+lid`; `A0 ledge`, `A0 ledge cap`;
   `A0 flush plate`, `A0 flush plate btn L`, `A0 flush plate btn R`; `A0 tile base ledge 0`,
   `A0 tile base ledge return 0`; `BATH_WC_LEDGE`, `BATH_WC_LEDGE_Y`, `BATH_WC_LEDGE_CAP`,
   `BATH_FLUSH_PLATE`, `BATH_WC_FRONT_Z`): the house's own wall-hung bowl
   (`baths_kit.wall_hung_wc`, as in the hall bathroom and the Bedroom 3 bathroom), white, on
   the same centre line x 1.725, facing north: 18.0 in to the west wall and 18.0 in to the tub.
   Pan x 1.125..2.325, z 26.112..27.862; seat and lid reach z 26.097, the bowl's front; the
   seat's top is at y 1.398, 16.4 in above the floor tile. 64.8 in of floor lie before the
   bowl, to the vanity's front (z 20.695). The ledge holds the cistern: x 0.225..3.000
   (2'-9 1/4" from the window wall), z 27.862..28.362 (6 in), painted like the walls, under a
   cap of the window sill's white stone (`quartz_white`), 3/4 in thick with a 1/4 in nose, its
   top at y 2.830 (34 in), level with the vanity's marble. The flush plate (8 × 5 1/2 in, matt
   white, two buttons) lies on the cap, centred on x 1.725. The room's white tile base goes
   round the ledge's face and its east return; the south wall's base (`A0 tile base south 0`)
   starts at the return now (x 3.000). The timber shelf with its still life is where it was,
   its brackets' feet 17.8 in above the cap. 6.7 in lie between the ledge and the tub. Gone:
   the floor-standing toilet with its tank and flush button (`A0 WC body`, `A0 WC tank`,
   `A0 WC flush button`).
3. **Paper holder** (`A0 paper rose`, `A0 paper arm`, `A0 paper bar`, `A0 paper roll`,
   `A0 paper roll core`; `BATH_PAPER`): on the west wall, the roll's middle at z 25.200,
   y 2.170 (26 in), 10.8 in in front of the bowl's front and 4.2 in south of the window's
   south jamb; the rose and the arm are on the roll's north side. The floor under it is clear.
   Gone: the floor stand (`A0 paper stand base`, `post`, `collar`, `A0 paper bar end`).
4. **Towel rail** (`A0 towel rail bar`, two posts, two roses; `A0 rail towel 0`,
   `A0 rail towel 1`; `BATH_TOWEL_RAIL`): on the west wall under the window, z 21.750..24.250
   (2'-6"), its axis at y 3.330 (40 in), 3 in off the wall; 7.3 in under the sill's underside
   (y 3.936), its north end 12.7 in south of the vanity's front, its south end 7.2 in short of
   the window's south jamb. Two bath towels in the linen niche's off-white terry, each folded
   in half lengthwise, hang side by side over it: 13.2 in wide, their hems 12.8 and 13.3 in
   above the floor, their fronts 4.6 in into the room. The bar on the far wall behind the tub,
   its striped towel and the two robe hooks are the identical objects.
5. **Window W13** (`W13 glass upper`, `W13 glass lower`; `BATH_WIN_GLASS`,
   `WINDOW_PANE_PARTS`): the glass is two pieces in the one sash, each 3.706 × 1.325: the
   upper (y 5.500..6.825) clear, the lower (y 4.175..5.500) in the house's frosted glass
   (`M_glass_frosted`, as in the Bedroom 3 bathroom's window). They meet at y 5.500, behind
   the middle grid bar. So the three lower lites are obscure from both sides and the three
   upper lites clear. The frame, the sash, the grid bars, the liners and the stone sill are
   the identical objects, in the same place at the same size; the window is still fixed.
6. **Slot drain** (`A0 shower drain`, `A0 shower drain slot N`, `A0 shower drain slot S`,
   `A0 shower drain insert`; `BATH_SHOWER_DRAIN`, `BATH_SHOWER_DRAIN_SIZE`): along the foot of
   the south (niche) wall, x 6.8915..9.5585 (2'-8"), z 27.9325..28.1615 (2 3/4 in), its centre
   line 3.0 in off that wall's tile face (z 28.297). The cover is tile-in: a strip of the
   floor's own mosaic between two dark slots of 1/4 in, in a nickel frame whose rim shows
   1/16 in, flush with the floor. Gone: the square point drain at (8.225, 26.50) with its
   grate (twelve objects). The mosaic floor (`A0 shower floor`) is the identical object: one
   flat box, whole where the grate lay. The floor was modelled flat and stays flat.
7. **Niche light** (`A0 niche light`; `BATH_NICHE_LIGHT`): one area lamp, 1.333 × 0.042 ft
   (1'-4" long), under the head of the shower niche and centred on it (x 8.225), 0.5 W,
   3500 K (the house's LED accents), leaning 40° toward the niche's back; it is not seen by
   the camera and not in reflections. There is no strip mesh.
8. **Exhaust grille** (`A0 exhaust` and its seven slots; `BATH_EXHAUST`): centre
   (7.580, 24.530), plate x 7.190..7.970, z 24.140..24.920: 0.465 ft (5 1/2 in) east of the
   glass line, on the shower's side of the ceiling beam, midway between the two east cans,
   0.405 ft from the stay's rose. It was at (4.18, 24.53), above the tub. The four cans are
   the identical objects; the ceiling at the old place is the shell's plain ceiling.
9. **Second outlet** (`A0 outlet upstand plate`, `A0 outlet upstand face`,
   `A0 outlet upstand btn 0`, `A0 outlet upstand btn 1`; `BATH_VANITY_OUTLET_X`): a duplex
   outlet lying on its side in the marble upstand between the two basins: its plate
   x 3.330..3.710 (centre 3.520), y 2.882..3.112, flat on the upstand's face; its middle is
   13.8 and 13.7 in from the two basins' 19 in openings (14 in to the nearest inch). The
   cactus (pot x 3.860..4.370) stands 0.248 ft (3 in) further east, 0.150 ft clear of the
   plate. The soap, the hand towels and the outlet on the west wall are the identical objects.

### What it achieves and what it costs

Measured on `house_v18.blend` and on the live `house_v17.blend` by the repair engineer and
again, by another method, by the verifier; the two agree within 1.5 %. Eye height 5.085 ft,
both doors open as built, clear glass passed, frosted glass not, direct view. Picture area in
square degrees (true solid angle), live → new.

| Eye | Toilet (bowl, seat, lid; live: with its tank) | Of it the tank, live | Ledge, cap and flush plate (new) | Toilet and ledge together |
|---|---|---|---|---|
| The doorway's middle (8.175, 18.945) | 57.7 → 23.6 (59 % less) | 31.9 | 96.5 | 57.7 → 120.0 |
| `S1` (8.25, 20.5) | 68.5 → 29.2 (57 % less) | 38.5 | 114.2 | 68.5 → 143.3 |
| The vestibule's stop `S0` (9.0, 15.75) | 16.5 → 1.9 (88 % less: a sliver of the seat) | 14.9 | 36.6 | 16.5 → 38.6 |
| The hall's stop `T2`, the bedroom's `P0` and `P4` | none → none | | none | |
| The bath's own stop `A0` (2.0, 23.5) | 344.5 → 182.0 (47 % less) | 140.0 | 542.3 | |

| Eye | Drain's cover (nickel and dark) | Stay | Grille | Towels | Frosted glass | Paper | Outlet |
|---|---|---|---|---|---|---|---|
| The doorway's middle | 3.91 → 2.10 (46 % less) | 11.2 | 14.8 → 23.8 | 182 | 161 | 11.3 → 5.9 | none (the door's west jamb) |
| `S1` | 6.07 → 3.13 (48 % less) | 18.5 | 22.9 → 47.3 | 212 | 191 | 13.4 → 6.9 | none (the cactus) |
| `S0` | 1.74 → 1.02 (41 % less) | 4.6 | 5.5 → 7.5 | none | none | none | none |
| `T2` | none | none | none | 52 | 35 | none | none |
| `P0` | 0.62 → 0.35 (44 % less) | 1.0 | none | none | none | none | none |
| `A0` | 4.67 → 1.56 | 10.2 | 109.2 → 23.3 | 970 | 2430 | 69.7 → 45.2 | 9.9 (all of it) |

| The owner's numbers | New | Until this round |
|---|---|---|
| Floor before the bowl, to the vanity's front | 65 in (64.8) | 64 in |
| Toilet's centre line to the window wall and to the tub | 18 in each | 18 in each |
| The last step to the toilet, between the paper roll and the tub | 30 1/2 in, the floor under the roll clear | 29 in, beside the stand |
| Largest clear circle on the floor | 43 in, between the vanity, the tub and the rail's towels | 45 in, between the vanity, the window's sill and the tub |
| Open floor outside the shower | 47 sq ft | 48 sq ft |
| The way from the door to the bowl's front, at the narrowest | 32 in, between the vanity's free corner and the edge of the shower glass, as before | 32 in |

- **Achieved:** the toilet has no tank: 59 % less of it is in the picture from the doorway,
  57 % less from `S1` and 88 % less from the vestibule's stop, where a sliver of the seat
  remains. The long glass panel has a holder that leaves the shower's open end open. The
  drain's cover, its nickel and its dark slots, takes about half of the old grate's picture
  area from the door, and the mosaic runs through where the grate lay. The niche's back, until
  now the darkest patch of the shower's back wall, reads brighter than the tile round it (in
  the doorway picture, display values at the same exposure: its upper part 0.49 → 0.64, the
  tile round it unchanged): a glow, no source to be seen. The exhaust grille is over the
  shower's entrance, on the shower's side of the ceiling beam. Two bath towels have a rail,
  the paper has left the floor, the second basin has an outlet, and the lower half of the
  window is obscure.
- **What it costs, and what no text may claim:** the toilet is still in view from the
  bathroom's door, in the far right corner beyond the tub. The low white ledge stands where
  the tank stood and is LARGER than the tank was: toilet and ledge together take about twice
  the picture area the toilet with its tank took, from all three places (the first table's
  last column). It is white on a white wall and reads as wall, not as a fixture. So no text
  says that the toilet is hidden, that less white shows in that corner, or that nothing shows
  from the vestibule; the change list says it in plain words. The largest clear circle on the
  floor is 2 in smaller and the open floor 1 sq ft smaller, by the rail and its towels. The
  window's lower half no longer shows the side yard.
- **Ways:** by the verifier's measure no way from the door is narrower (31.9 in to both
  basins, to the tub's north end and to the toilet, at the vanity's free corner). By the
  engineers' disc measure the way to the window-side basin is 31.5 in (32.1), by the north
  towel, and the disc that touches the bowl's front is 31.6 in (32.1), because the roll hangs
  4.6 in further north than the stand's roll did: one grid step of that measure each.

### What stayed

The layout and every fixture's place: the room's four walls and its size; the door D08 with
its frame, leaf and swing; the linen niche; the skylight W20 and its well; the ceiling beam;
the four cans and their lights; the vanity cabinet with its top, basins, taps, mirrors and
lamps; the stone wall and its beam; the tub and its filler; the towel bar behind the tub with
its towel; the two robe hooks; both mats; the shelf with its still life; the shower's glass
panel itself, its tile, niche recess and lining, mosaic, thresholds and exposed set; the
switch; the outlet on the west wall; every finish; the window's frame, sash, grid bars,
liners, sill, size and place; the vestibule, the closet, the bedroom and every other room;
every stop of the tour and every opening view.

### Worth knowing

- **The bowl's front is at z 26.097**, 0.057 ft south of the 26.04 first drawn: the house's
  bowl reaches 1.765 ft from the ledge's face. So the roll's middle is 10.8 in in front of it
  (10 3/4 in in the texts) and 64.8 in of floor lie before the bowl.
- **The paper holder is hung mirrored** (`Q.mirrored`): its rose and arm are on the roll's
  north side, toward the room, where they are seen; as the helper hangs it, they stood behind
  the roll and the roll looked stuck to the wall. `BATH_PAPER` is the ROLL's middle.
- **`A0 tile base west 0` is still one piece:** its last 0.435 ft lie inside the ledge's body,
  out of sight, and the ledge's own base butts on its face.
- **The cap's nose** stands 0.02 ft beyond the ledge's face and its east return, and the ledge
  and the cap run 0.01 ft into the west and south walls, so that no slit shows at the wall.
- **The ledge's face base has a tile material of its own**
  (`Z_baths_primary_shower_tile_ledge`): the shower tile with its joints on the ledge's
  outside corner, so that the face is one tile without a joint. With the south wall's tile a
  joint stood on the face 4 in from the corner.
- **The niche light is a lamp, not an emissive strip** as in the hall bathroom's and the
  Bedroom 3 bathroom's niches: light only, no mesh and no material, out of the camera's sight
  and out of reflections. No part of it stands in the head's tile.
- **The towels** are hung by `K.draped` and then rebuilt by `Q.doubled_towel`, each as one
  closed mesh of 5,468 triangles: the fold round and full at the south edge, the two layers
  showing at the north edge (the one seen from the door), a woven border in relief 3 to
  5 1/2 in above the hem. As `K.draped` leaves them, plain white, they read as two boards.
- **The outlet has no slots**, like the room's other one; white on white marble, it reads
  quietly.
- **The outlet is hidden by the cactus from `S1` and from the hero still's camera;** from `A0`
  all of it shows. The cactus stands east of the plate as specified.
- **Reflections in the clear glass panel:** a second, warm rectangle beside the lit niche and
  the drain's dark line seeming to run on west of the glass's foot are their mirror images
  (the live pictures have the niche's image in grey). The drain ends inside the glass.
- **The stay's rose** reaches 1/2 in east of the glass's east face at the ceiling; nothing of
  it is in the open end.
- **Heights:** 26 in, 34 in and 40 in are plan y (the paper, the cap, the rail), as the
  seventeenth round's 50 in of the towel bar is; the seat's 16 1/2 in is from the floor tile,
  which lies 1/3 in higher.

### How it is built

- **Constants whose value changed:** `BATH_EXHAUST`, (4.18, 24.53) → (7.58, 24.53);
  `BATH_SHOWER_DRAIN`, (8.225, 26.50) → (8.225, 28.047), still (x, z), now the middle of the
  linear drain. **Kept for the older rounds' texts:** `BATH_EXHAUST_V12` (the file names a
  kept value after the round that set it; it stood from the twelfth round to the seventeenth)
  and `BATH_SHOWER_DRAIN_V17`. **New:** `BATH_SHOWER_DRAIN_SIZE`, `BATH_SHOWER_SET_Z` (the z
  of the exposed set and of the east tile's joint, which the zone had read from the old
  drain), `BATH_GLASS_STAY`, `BATH_NICHE_LIGHT`, `BATH_WC_LEDGE`, `BATH_WC_LEDGE_Y`,
  `BATH_WC_LEDGE_CAP`, `BATH_FLUSH_PLATE`, `BATH_WC_FRONT_Z`, `BATH_PAPER`, `BATH_TOWEL_RAIL`,
  `BATH_VANITY_OUTLET_X`, `BATH_WIN_GLASS`, `WINDOW_PANE_PARTS`. **Unchanged:**
  `BATH_TOILET_X`, `BATH_TOILET_WALL`, `BATH_TOILET_CLEAR`, `BATH_CANS`, `BATH_SHOWER`,
  `BATH_SHOWER_NICHE`, `BATH_TUB`, the vanity's constants, `BATH_WIN_Z`, `BATH_WIN_Y` and
  every `WINDOW_*` number.
- **Seven helpers added to `baths_primary_kit.py`** (the helpers that were there are
  untouched): `glass_stay`, `top_flush_plate`, `tile_in_drain`, `niche_light`, `mirrored`,
  `outlet_sideways` and `doubled_towel`. In `baths_primary.py`: `_floor`, `_walls`, `_shower`,
  `_toilet` (rewritten), `_walls_fittings`, `build_room`, `_vanity` (a new argument
  `outlet=None`: without it the cabinet is the fifteenth round's, piece for piece) and a new
  `_fit_check`, which reads the paper roll, the rail and the cactus' pot off the built model
  and puts `FAILED` on the `revisions:` line when one is not where its constant says.
- **The window:** `revisions.bath_window` builds the pane as two boxes.
  `revisions.white_windows` lays the pieces named in `WINDOW_PANE_PARTS` out as the ONE pane
  they make (after checking that they lie in one plane, have one width and meet), so that
  `W13 window grid bars` is the identical object and the build log's grid is
  `'W13': '3x2 lites 14.8x15.8 in'` as before; read apart, the two pieces would be two rows
  of one lite each and the window would lose its middle bar. A pane of which only one piece
  is found stops the build. The build reports 21 pieces of glass in 19 windows (20 before).
- **`apply_revisions_web.py` stops on a changed spec:** `changes_18()`, the note of M03 and
  the text of W13 check the live constants before they write. `changes_17()` reads
  `BATH_SHOWER_DRAIN_V17` and `BATH_EXHAUST_V12` now (with the live names it stopped), and the
  entries of the eleventh, twelfth and fifteenth rounds check what their closing clause says
  of the eighteenth.

### Model check

`house_v18.blend` against `house_v17.blend`, object by object (place, size, mesh and
materials): 7324 objects before, 7336 now. 20 removed, 32 added, 17 changed, 7287 identical.
In `zone_baths_primary` (250 → 260 objects) 18 removed (the toilet's body, tank and button,
four pieces of the paper stand, the point drain's grate and its ten slots), 28 added, 17
changed (`A0 WC seat+lid`; `A0 paper bar`, `roll`, `roll core`; `A0 shower drain`;
`A0 tile base south 0`; `A0 exhaust` and its seven slots; the cactus, its pot and its soil),
215 identical. Outside the zone six objects differ, all W13's glass: `W13 glass` and
`portal W13 glass` are gone, `W13 glass upper`, `W13 glass lower`, `portal W13 glass upper`
and `portal W13 glass lower` are new; none changed. Every other window with its bars and its
portal, the four cans, the suite's and the closet's collections and every other room are
identical.

- **The window's two light portals.** `portal W13 glass` is replaced by
  `portal W13 glass upper` and `portal W13 glass lower` (collection `portals`), one for each
  piece of glass, made by the unedited `lighting.add_window_portals`; each is 3.706 × 1.325 ft
  and stands upright on the window's middle, as that function turns every west-wall pane's
  portal (the live one: 3.706 × 2.65 ft upright); energy and flags as before; measured on the
  build: brightness and noise of the bath's pictures are the same with the two, with the live
  one, with an exact one and with none. The quarter turn is older than this round and outside
  its scope. Accepted as built.
- **Lights** 118 → 120: the niche lamp and the two portals for the one portal; no other light
  differs in any property. **Materials** 509 → 511: `Z_baths_primary_flush_plate_white` and
  `Z_baths_primary_shower_tile_ledge`, both the bath's own; no shared material differs (the
  frosted glass, the nickel, the white stone and the paint are used, not edited).
- No new object has "door", "leaf", "jamb" or "baseboard" in its name; the ledge, its cap and
  its two base pieces carry `tg_class = 'wall'`. `check_holes.py` prints its one baseline
  line.

### Tour data

- **Schedule:** the note of M03 tells of the wall-hung bowl on its low white ledge, of the
  window's three frosted lower lites and of the towel rail on the wall under it
  (`suite_rooms()` in `apply_revisions_web.py`, after a check of the spec); "(seventeenth
  round)" stays with the layout. The `type` of W13 reads "Fixed glazing, one sash, from a
  4'-0" sill to a 7'-0" head, the three upper lites clear, the three lower lites frosted;
  white frame, white grid bars, 3 lites wide × 2 high" (`window_types()`). **W13's `panes` row
  stays ONE glazed opening, 3.706 × 2.65:** the schedule gives the glazed opening of the sash;
  the model's glass is two pieces of 3.706 × 1.325 that meet on the middle grid bar. No other
  row of `measurements.json` differs.
- **Scene:** no object differs. The web scene has the concept's furniture only, and its pane
  of W13 is one box (3178).
- **Stops: nothing moves.** 52 sweeps, 67 links, one graph; no stop moved, none is new, none
  is gone; every link, every `visible` pair and every opening view is what it was. `A0` stays
  at (2.0, 23.5): by the tool's rule its clearance is 1.41 ft (1.74 before), to the south
  towel on the rail, above the 0.9 ft a kept stop needs; `S1` keeps 1.60 ft.
- **`--max-sweeps 50` stays.** Without it the fill still puts a 53rd stop, `A2` at
  (8.0, 27.0), on the mosaic inside the walk-in shower and links it to `S1` (run once in
  scratch on this build and rejected).
- **`sweeps.json`** differs in `generated_from` (`house_v18.blend`), in its record of the kept
  layout (`sweeps.json (house_v17.blend)`, 52 unchanged, none moved), in `A0`'s clearance, in
  `stats.reachable_sqft` (818.7, it was 819.2) and in `notes` (the note about `A0`'s move of
  the last round is gone).
- **Texts:** `owner_changes_18` (six entries, `changes_18()`: the request with the owner's
  word and that the layout stays; the toilet; the window and the towel rail; the shower; the
  vanity; what one sees and what stays). Entries of earlier rounds that tell of the pieces
  this round replaced keep their words and say what the eighteenth made of them: the
  eleventh round's third and last entry (the toilet; the exhaust fan), the twelfth's third and
  last (the same), the fifteenth's third and last (the cactus; the outlet and the toilet), the
  seventeenth's third, fourth and fifth. The Design view `A0` has three sentences and one clause
  more (`design.json`, hand-edited): the second outlet, the wall-hung bowl on its ledge, the
  stay with the slot drain and the lit niche; the clause, on the window's sentence: the
  frosted lower lites with the towel rail.
  `SUPERSEDED` gained four phrases of the seventeenth round ('its tank on the south wall',
  'top of its tank', 'paper stand', 'the drain under the rain head').
- **Plan drawing:** byte for byte what it was. It draws no fixture.
- **Web model** (the dollhouse and the walk-through model): the frosted piece is exported as
  an ordinary transparent pane, like the clear one, because the bake takes a material with
  "glass" in its name as glass (as for the Bedroom 3 bathroom's window, the web model shows no
  frost). The niche light is a lamp, not a mesh: the web model has no light fitting in the
  niche, and no light is exported; what its tile shows of the glow is what the bake's own
  lighting records there. By the bake's name rules (`bake_web.classify`, called read-only by
  the craft review on the first build; names and `tg_class` are the same on the final one)
  the two pieces of glass are `glass`, the ledge, its cap and its two base pieces `wall`, the
  stay and its clamp `decor_high`, the stay's rose and the grille `ceiling`, the rest
  `furniture`. The zone has 102,095 vertices and 198,320 triangles (96,495 and 187,156
  before); the two towels are 10,936 of the triangles.
- **Which panoramas the change touches** (rays from every stop, at the places they keep, on
  `house_v17.blend` and on `house_v18.blend`; the frosted piece counted as an opaque changed
  surface, which the ray tool's own glass rule would have passed): `A0` (10.7 % of the view),
  `S1` (1.76 %), `T2` (0.21 %: through both doors it sees the two towels and the frosted
  lites) and `S0` (0.14 %) see a changed surface in 0.05 % of the view or more. `P0`, `P5` and
  `P2` see a few pixels of the stay over the glass (0.002 %, 0.001 % and 0.0002 %), under the
  threshold; all three look at the niche's back, which is lit now, and `P0` and `P5` at the
  drain in the plane of the floor. `P3`, one of the eight of the seventeenth round, sees no
  changed surface (0 pixels at 1440 × 720 and at 2880 × 1440) and not the niche. The other 44
  see none. Followed through the nine mirror panes, `A0` and `S1` see more of the change in
  the vanity's own two mirrors (0.24 % and 0.44 % of the view); no stop outside the bathroom
  sees a changed surface in a mirror (`P2` sees the bathroom in the bedroom's arched mirror,
  nothing changed in it). Of the hero stills only `A0`'s own sees the change (9.9 % of the
  frame). Of the 32 exterior frames fourteen (`h00 h01 h05 h06 h07`, `o14` to `o22`) see the
  frosted piece or a changed surface behind the clear upper lites or the skylight, at most
  0.026 % of the frame (an upper bound: the side yard's fence and evergreen are not in the
  test).
- **Hero still `A0`:** the still keeps its camera (`data/hero_cameras.json`) and is rendered
  again.

### Builder's notes (not built)

From the review, for the real room. None of them is in the model, and the visitor texts do
not mention them.

- **A quiet wall to Bedroom 4:** the headboard of that room's bed is behind the wall the
  toilet and the tub stand at.
- **A curbless shower floor sloped to the slot drain,** with the waterproofing that needs. The
  model's shower floor is flat.
- **The window:** safety glass in W13, and whether one sash should open. The frosted lites are
  the tour's picture of privacy glass; whether the real window gets obscure glass, a film or a
  shade is the builder's to settle.
- **Blocking** in the ceiling for the stay, and in the wall for the towel rail, the paper
  holder and the carrier frame inside the ledge (a low carrier, 34 in).
- **Electrical and comfort:** a dimmer; an outlet by the toilet; a warm floor.
- **Tile on the wall behind the tub.**
- **The glass panel's thickness with the stay:** the panel is 59 in long and 3/8 in thick in
  the model.

### Release

- **Release:** `2026-12-09a` (GitHub Pages only).
- **Rendered:** 7 panoramas at 8192 px and 192 samples on the final build: the four that see
  the change (`A0 S1 T2 S0`) and the three bedroom stops that look through both open doors at
  the shower (`P0 P5 P2`). By the ray test those three only glimpse the stay (14, 9 and 1
  pixels of a changed surface), but their pictures show the niche's glow and the shower floor
  without the square grate, so they are published new with the rest. `P3` sees no changed
  surface and keeps its file; the other 44 are the files of the earlier releases too. The hero
  still `A0` is new (2400 px, 1024 samples), from its unchanged camera; the new outlet is
  behind the cactus in it. The other stills and the 32 exterior frames are untouched (fourteen
  frames see the frosted piece or a changed surface in at most 0.026 % of the frame). The bake
  is new. Render time 38 min (panoramas 23, the still 2, bake 13).
- **One repair in a panorama** (the unrepaired render is kept in `.cache/panos_v18_raw/`).
  `A0`, as in the seventeenth round: the near-black triangle under the low end of the west
  neighbour's eave, seen through an upper lite of W13 (inside x 2664..2712, y 1735..1778;
  1207 px changed), is filled with the wall face that lies under and beside it; the fill
  agrees with the live file's to 8 levels. `P2` needed none this time: the new render has no
  hairline on the garden door's meeting stiles (it agrees with the live, repaired file to
  10 levels at most there) and is published as rendered.
- **Pins:** unchanged; `pins.json` is the file the sixteenth round used. The render's own
  metering moved `A0` by 0.08 EV (+0.94 from +1.02: the white towels beside the stop), `S1` by
  0.02 EV and the other five by 0.01 EV or less, all under the 0.3 EV at which the pins are
  solved again. So every unchanged surface renders as it did: outside the bathroom's doorway
  the five outside stops equal the live pictures to render noise (mean difference 0.34 to
  0.41 of a level).
- **Picture check** (independent reviewers, read-only): the seven panoramas against the live
  ones, no defect. Things a visitor may notice, all physically right and left as they are:
  the clear glass panel mirrors the lit niche (a second pale warm rectangle beside it) and
  the drain's line; the stay's small clamp mirrors the warm stone wall and reads tan from the
  vestibule and the bedroom (it is the bath's nickel, like the rod); from the hall the
  vanity's polished top is a little darker, because it mirrored the bright view through the
  lower lites and mirrors the frosted glass now; from `S1` the soap bottle shows beside the
  cactus, which hid it before it moved 3 in.
- **Tests:** 163 of 163 browser tests pass on the published tree (2026-12-09, 12 min 46 s).
- **The Netlify mirror is still on the seventh round's release (2026-11-21c)**;
  `tools/web/deploy_mirror.sh` was not run in this round either.

## Nineteenth round (2026-12-10): the whole house on the architect's set of 08 DEC 2026

On 2026-12-10 the owner pushed the architect's new drawing set, `sizes/latestDesign.pdf` (HW
Architecture, "FOR DESIGN DEVELOPMENT", 08 DEC 2026; commit b04049d), and asked: "can you
update the model and the design based on that design layout exactly? You should try to make it
same to what is shown in the pdf, the pdf includes everything". Asked which wins where the set
differs from the owner's earlier requests (the question named the primary bathroom), the owner
chose **"The PDF everywhere"**. So the set is the authority for everything it draws, in every
room, and an earlier round does not protect anything the set draws differently. What the set
does not draw (finishes, the stone wall, lights, decor) stays, fitted to what moved. The owner
sees before / after pictures before anything goes live: two rounds that changed more than the
owner meant were taken back ("Eighth round", "Thirteenth round").

The round's binding specification (the rules and the lead's rulings, five area files, the
schedules) was written outside the repository; this section is its record. The numbers are in
`bl/revision_spec.py`, the block "nineteenth round": every name starts with `V19_`, and no
earlier constant was renamed, removed or changed. All numbers below are plan feet on the built
model.

### The set and how it is read

- **Sheets.** A2.0 (N) site / roof plan, A2.1 (N) floor plan, A3.0 (N) elevations, SKA004
  perspective of the front. Sheets A1.0 to A1.3 show the existing house; nothing is built from
  them.
- **Precedence inside the set.** Dimension strings and tags first. Then measured vectors: A2.1
  for plan places, A3.0 for heights, A2.0 for the roof and the ground. Where sheets disagree,
  A2.1, A3.0 south, A2.0 and the perspective win over A3.0's east and west elevations at the
  street end, which still carry Option B's porch portal: no portal, no posts and no canopy are
  built. A tag against its own drawing: the drawing gives shape and division, the tag the
  nominal size (the kitchen's "5040 CASE" is drawn arched with two sashes and built so; "5060
  CASE" and "6060 CASE" are drawn as casements over fixed lites and built so).
- **The model's frame stays.** The sheet draws every wall 5 in; the model has 4.32 in
  partitions and 5.4 in outer walls. A wall that stays keeps its place and its thickness. A
  partition this round builds or moves is 5 in, an outer wall 5.4 in. Every room's inside size
  equals the sheet's dimension string to 1/8 in (where the sheet has no string, the measured
  vector). Places inside a room (doors, windows, fixtures, furniture) are taken from the sheet
  as offsets from that room's own faces.
- **Five of A2.1's 42 dimension strings are missed by more than 1/8 in,** because walls stay;
  they are on the owner's list: the living room's west wall to the hall corner 14'-10 5/8"
  (sheet 15'-0"), the foyer 5'-9 1/4" wide (5'-9"), the entry recess 5'-8 3/16" wide (5'-9")
  and 6'-1 3/8" deep (6'-0"), the bay's outside front 6'-5 1/8" (6'-4"). The hall holds its
  5'-8": the shared bath's north wall is 5 in thick on its hall face (z 20.778 .. 21.195).
  *(Twentieth round: the new set prints 6'-2" for the bay's outside front, which the model
  holds, and 4'-10" for each side of the bay, which is 4'-9 9/16": six strings are missed
  now.)*

### Rooms

Inside faces, from `V19_ROOM_TABLE` (walls left out). Room and stop names stay the tour's; the
second column is the sheet's label.

| Room (tour name) | Sheet A2.1 | Tag | x | z | Inside size | Ceiling |
|---|---|---|---|---|---|---|
| Primary bedroom | (N) PRI. BEDROOM | M01 | 0.225 .. 11.308 | 0.225 .. 13.225 | 11'-1" × 13'-0" | 8'-0" |
| Walk-in closet | (N) W.I.C | M05 | 0.225 .. 6.225 | 13.585 .. 18.585 | 6'-0" × 5'-0" | 8'-0" |
| Vestibule |  | M14 | 6.642 .. 11.308 | 13.225 .. 18.585 | 4'-8" × 5'-4 5/16" | 8'-0" |
| Primary bathroom | (N) PRI. BATH | M03 | 0.225 .. 9.725 | 18.945 .. 28.362 | 9'-6" × 9'-5" | 8'-0" |
| Linen cabinet recess of the primary bath |  |  | 9.725 .. 11.308 | 18.945 .. 20.778 | 1'-7" × 1'-10" | 6'-8" |
| Bedroom 2 | (E) BEDROOM #1 | M02 | 11.668 .. 22.168 | 0.225 .. 12.475 | 10'-6" × 12'-3" | 8'-0" |
| Bedroom 2 closet | (E) CLO. #1 |  | 15.335 .. 22.168 | 12.835 .. 14.750 | 6'-10" × 1'-11" | 8'-0" |
| Hall leg in front of the Bedroom 2 door |  |  | 11.668 .. 14.918 | 12.835 .. 15.110 | 3'-3" × 2'-3 5/16" | 8'-0" |
| Hall |  |  | 11.668 .. 22.528 | 15.110 .. 20.778 | 10'-10 5/16" × 5'-8" | 8'-0" |
| Hall, south run to the foyer |  |  | 15.445 .. 22.528 | 20.778 .. 28.362 |  | 8'-0" |
| Shared bathroom | (E) BATH #1 | M04 | 10.085 .. 15.085 | 21.195 .. 28.362 | 5'-0" × 7'-2" | 8'-0" |
| Great room | (E) LIVING ROOM, (N) DINING ROOM, (N) KITCHEN |  | 22.528 .. 39.195 | 0.225 .. 31.058 | 16'-8" × 30'-10" | 8'-0" |
| Bedroom 4 | (N) BEDROOM #2 / OFFICE | M07 | 0.225 .. 15.085 | 28.722 .. 36.222 | 14'-10 3/8" × 7'-6" | 8'-0" |
| Laundry closet | W / D | M13 | 12.085 .. 15.085 | 28.722 .. 31.722 | 3'-0" × 3'-0" | 8'-0" |
| Bedroom 3 bathroom | (N) BATH #2 | M09 | 0.225 .. 8.475 | 36.639 .. 41.639 | 8'-3" × 5'-0" | 8'-0" |
| Bedroom 4 reach-in closet | (N) CLO. #2 | M12 | 8.835 .. 15.085 | 36.639 .. 38.930 | 6'-3" × 2'-3 1/2" | 8'-0" |
| Bedroom 3 closet | (N) CLO. #3 | M10 | 8.835 .. 15.085 | 39.347 .. 41.639 | 6'-3" × 2'-3 1/2" | 8'-0" |
| Bedroom 3 | (N) BEDROOM #3 | M08 | 0.225 .. 15.085 | 42.055 .. 52.055 | 14'-10 3/8" × 10'-0" | vault |
| Bay of Bedroom 3 |  |  | 0.225 .. 15.085 | 52.055 .. 53.555 | mouth 14'-10 3/8", front 6'-0", 1'-6" deep (twentieth round; this round built x 2.655 .. 12.655, z 52.055 .. 54.055: mouth 10'-0", front 6'-0", 2'-0" deep) | 7'-7 3/16" |
| Foyer | (N) FOYER | M11 | 15.445 .. 21.218 | 28.722 .. 46.222 | 5'-9 1/4" × 17'-6" | 10'-0" |
| Entry recess |  |  | 15.535 .. 21.218 | 46.672 .. 52.570 | 5'-8 3/16" wide | open |
| Garage | (E) GARAGE |  | 21.578 .. 39.195 | 31.418 .. 52.335 | 17'-7 3/8" × 20'-11" | 8'-0" |

Levels (`V19_LEVELS`, the surface a person stands on): house floor 0, garage floor -0.917
(-0'-11") with a step at the foyer door at -0.458, the porch slab in the entry recess -0.417
(-0'-5"), both rear landings -0.583 (-0'-7"); the ground -0.917 at the street and -1.167 at the
rear wall.

### Doors, windows, skylights

18 doors (`V19_DOORS`): D01 to D20 without D11, which was never used, and D19, the hall
closet's door that the tenth round took away. D20 is new. Hinged leaves are staged open 90
degrees as the sheet draws every swing, with two exceptions: the laundry door D17 at 45
degrees, as drawn, and the foyer / garage door D02 at 170 degrees, folded back along the wall
north of it, by the lead's ruling (at 90 degrees the leaf stood across the foyer and closed the
tour's first view; hinge, swing and frame are the sheet's).

| Door | Between | Sheet tag or kind | Opening | Hinge jamb, swing | Staged |
|---|---|---|---|---|---|
| D01 | foyer / entry recess | 3070 DOOR +1070 SIDELITE | x 16.186 .. 20.477 (4'-3 1/2") | east, into the foyer | 90 degrees |
| D02 | foyer / garage | hinged | z 31.718 .. 34.718 (3'-0") | north, into the foyer | 170 degrees |
| D03 | foyer / Bedroom 3 | hinged | z 42.389 .. 45.055 (2'-8") | north, into Bedroom 3 | 90 degrees |
| D04 | foyer / Bedroom 4 | hinged | z 33.264 .. 35.930 (2'-8") | south, into Bedroom 4 | 90 degrees |
| D05 | Bedroom 3 / Bedroom 3 bathroom | hinged | x 5.808 .. 8.142 (2'-4") | east, into the Bedroom 3 bathroom | 90 degrees |
| D06 | Bedroom 3 / Bedroom 3 closet | bypass | x 9.627 .. 14.293 (4'-8") |  | two bypass panels, both at one side |
| D07 | hall / shared bathroom | hinged | x 12.418 .. 14.752 (2'-4") | east, into the shared bathroom | 90 degrees |
| D08 | vestibule / primary bathroom | hinged | x 6.856 .. 9.356 (2'-6") | east, into the primary bathroom | 90 degrees |
| D09 | hall / vestibule | hinged | z 15.428 .. 18.095 (2'-8") | south, into the vestibule | 90 degrees |
| D10 | primary bedroom / vestibule | open | x 6.642 .. 11.308 (4'-8") |  | no leaf, open to the ceiling |
| D12 | hall leg / Bedroom 2 | hinged | x 12.001 .. 14.668 (2'-8") | west, into Bedroom 2 | 90 degrees |
| D13 | Bedroom 2 / Bedroom 2 closet | bypass | x 15.751 .. 21.751 (6'-0") |  | two bypass panels, both at one side |
| D14 | great room / rear landing | 2868 DOOR | x 23.695 .. 26.695 (3'-0") | west, into the great room | 90 degrees |
| D15 | garage / driveway | sectional | x 22.828 .. 37.828 (15'-0") |  | closed |
| D16 | Bedroom 4 / Bedroom 4 closet | bypass | x 9.627 .. 14.293 (4'-8") |  | two bypass panels, both at one side |
| D17 | foyer / laundry closet | hinged | z 29.055 .. 31.389 (2'-4") | south, into the foyer | 45 degrees |
| D18 | primary bedroom / walk-in closet | hinged | x 3.272 .. 5.772 (2'-6") | east, into the walk-in closet | 90 degrees |
| D20 | garage / east side yard | 2868 DOOR | z 35.585 .. 38.251 (2'-8") | south, into the garage | 90 degrees |

15 windows and glazed doors (`V19_WINDOWS`). W06 is retired (with W05 it is the one high slider
that keeps the id W05), and so is W10 (Bedroom 3's west wall is solid); W24, the front door's
sidelite, is new. Every frame is white. Grid bars stand only where A3.0 draws them: in the two
sashes of the kitchen window and in the centre unit of the bay. The glass is clear, except the
two bathroom casements, which are satin obscure glass.

| Window | Room | Sheet tag | Wall opening | Sill .. head | Built as | Glass | Grid bars |
|---|---|---|---|---|---|---|---|
| W01 | primary bedroom | 6068 SLD DOOR | x 2.439 .. 8.772 (6'-4") | 0'-0" .. 6'-10" | two-panel sliding door | clear | none |
| W02 | Bedroom 2 | 6060 CASE | x 13.866 .. 19.866 (6'-0") | 1'-0" .. 7'-0" | two casements over two fixed lites | clear | none |
| W03 | great room | 5054 FIXED | x 26.945 .. 31.945 (5'-0") | 0'-0" .. 6'-8" | fixed lite over a white slatted panel | clear | none |
| W04 | great room | 5054 FIXED | x 32.528 .. 37.528 (5'-0") | 0'-0" .. 6'-8" | fixed lite over a white slatted panel | clear | none |
| W05 | great room | 6020 SLD | z 0.368 .. 6.368 (6'-0") | 4'-8" .. 6'-8" | two-sash slider | clear | none |
| W07 | great room | 3070 FULL HEIGHT FIXED | z 17.314 .. 20.314 (3'-0") | 0'-0" .. 7'-0" | one fixed lite | clear | none |
| W08 | great room | 5040 CASE (drawn arched) | z 23.725 .. 28.725 (5'-0") | 3'-0" .. 7'-0" | fixed arched lite over a two-sash slider | clear | 2 x 3 in each sash |
| W09 | Bedroom 3, the bay | 3050 CASE, 5050 FIXED, 3050 CASE (twentieth round; 2650 CASE, 6050 FIXED, 2650 CASE in this round) | x 5.155 .. 10.155 (5'-0"; in this round x 4.655 .. 10.655, 6'-0") | 2'-0" .. 7'-0" | fixed centre unit, a casement on each cant | clear | 3 x 3 in the centre unit |
| W11 | Bedroom 3 bathroom | 3050 CASE | z 37.639 .. 40.639 (3'-0") | 2'-0" .. 7'-0" | one casement | satin obscure | none |
| W12 | Bedroom 4 | 5060 CASE | z 30.222 .. 35.222 (5'-0") | 1'-0" .. 7'-0" | two casements over one fixed lite | clear | none |
| W13 | primary bathroom | 3050 CASE | z 20.157 .. 23.157 (3'-0") | 2'-0" .. 7'-0" | one casement | satin obscure | none |
| W14 | primary bedroom | 2640 CASE | z 10.257 .. 12.757 (2'-6") | 3'-0" .. 7'-0" | one casement | clear | none |
| W15 | primary bedroom | 2640 CASE | z 0.694 .. 3.194 (2'-6") | 3'-0" .. 7'-0" | one casement | clear | none |
| W17 | foyer | transom over the front door | x 16.186 .. 20.477 (4'-3 1/2") | 7'-6" .. 9'-6" (twentieth round; 7'-6" .. 9'-0" in this round) | one fixed lite | clear | none |
| W24 | foyer | +1070 SIDELITE | x 16.248 .. 17.248 (1'-0") | 0'-0" .. 7'-0" | one fixed lite in the door's frame | clear | none |

4 skylights (`V19_SKYLIGHTS`; W23 is new). The rectangle A2.1 draws is the roof unit's frame;
the pane and the clear well in the ceiling are 2 in inside it all round. The wells of the tenth
round's three skylights are no longer cut.

| Skylight | Over | Frame, outer edge (the drawn rectangle) | Pane and clear well | Roof plane | Ceiling under it |
|---|---|---|---|---|---|
| W20 | primary bathroom, centred on the tub | x 0.806 .. 2.639, z 20.405 .. 22.905 (1'-10" x 2'-6") | x 0.972 .. 2.472, z 20.572 .. 22.738 (1'-6" x 2'-2") | main roof, west plane (5 in 12) | 8'-0" |
| W21 | dining area, on the great room's centre line | x 28.945 .. 32.778, z 16.225 .. 20.058 (3'-10" x 3'-10") | x 29.111 .. 32.611, z 16.392 .. 19.892 (3'-6" x 3'-6") | main roof, east plane (5 in 12) | 8'-0" |
| W22 | foyer, east of the ridge | x 18.503 .. 20.337, z 37.139 .. 40.972 (1'-10" x 3'-10") | x 18.670 .. 20.170, z 37.305 .. 40.805 (1'-6" x 3'-6") | foyer roof, east plane (4.96 in 12) | 10'-0" |
| W23 | foyer, west of the ridge | x 16.326 .. 18.160, z 37.139 .. 40.972 (1'-10" x 3'-10") | x 16.493 .. 17.993, z 37.305 .. 40.805 (1'-6" x 3'-6") | foyer roof, west plane (4.96 in 12) | 10'-0" |

### Built, by area

- **Primary suite.** The walk-in closet's east wall stands 1 in further west: the closet is
  6'-0" x 5'-0", the vestibule 4'-8" wide and open to the bedroom over that width. The closet's
  door D18 is a hinged leaf in the bedroom's south wall, swinging into the closet (it was a
  pocket door); the closet keeps its hanging rods on the west and south walls, and its drawer
  tower and open shelves go. The suite door D09 hangs on the vestibule face and swings into the
  vestibule (it swung out into the hall). The attic hatch in the vestibule's ceiling goes. The
  bedroom's two west casements stay; the rear slider W01 is the sheet's "6068 SLD DOOR", with a
  landing 7'-0" x 3'-0" outside it. No window of the suite has grid bars.
- **Primary bathroom.** The sheet's arrangement, which is the twelfth round's with the sheet's
  own numbers (`V19_BATH_*`): the double vanity 6'-5" x 1'-9" on the east wall, with the
  fifteenth round's cabinet, marble top, mirrors and lamps, the stacked stone and the wall
  beam; the toilet on the north wall, a floor-standing one-piece toilet with a tank; the
  freestanding tub in the north-west corner under the window W13 ("3050 CASE", sill 2'-0", one
  casement of satin obscure glass); the skylight W20 over the tub; the shower 3'-0" x 4'-0" in
  the south-west corner behind frameless clear glass, fixed toward the tub, a fixed panel and a
  glass door hinged on that panel toward the room, with a point drain at the drawn centre. The
  door D08 is hinged on the east jamb and swings into the bath. The open linen niche is closed
  by a built-in linen cabinet with a flush white front. Of the eighteenth round's nine
  refinements five stay in a fitting place (the paper holder beside the toilet, a towel rail on
  the south wall between shower and vanity with two robe hooks, the lit shower niche, the
  exhaust grille over the shower, the second vanity outlet) and four end with the layout they
  belonged to (the wall-hung toilet on its ledge, the frosted lower lites, the glass stay, the
  slot drain).
- **Bedroom 2, hall, shared bathroom.** Bedroom 2's south wall runs the room's full width and
  the entry alcove leaves the room: a hall leg 3'-3" wide lies in front of the hinged door D12.
  The closet is 6'-10" x 1'-11" behind two bypass panels (D13). The rear window W02 is the
  sheet's "6060 CASE", from a 1'-0" sill to a 7'-0" head. The bench at the bed goes; the bed is
  rebuilt to its drawn outline. The shared bathroom gets a hinged door (D07; it was a framed
  opening) and its basin cabinet is rebuilt as drawn, 1'-10" x 1'-11" in the north-west corner
  with tap and mirror on the west wall; its tub and its wall-hung toilet stay. *(Twentieth
  round: a walk-in shower stands where the tub stood; the toilet stays.)*
- **Great room.** Rear wall: a blank door D14 ("2868 DOOR") to a landing 4'-6" x 3'-0", and two
  fixed units W03 and W04 ("5054 FIXED"), each a fixed lite over a closed white slatted panel.
  East wall: one high slider W05 ("6020 SLD", sill 4'-8") where two tall windows stood; a plain
  chimney breast 5'-0" wide and 4 in deep, floor to ceiling; the full-height fixed lite W07;
  the kitchen window W08, a fixed arched lite over a two-sash slider. A wall stub 5 in thick
  stands west of the refrigerator. Kitchen as drawn: refrigerator, a tall unit with the
  microwave, a 36 in range in place of the cooktop and the wall oven, dishwasher and a 2'-0"
  sink, counters 2'-0" deep, an island 8'-0" x 4'-0" with a 1'-0" seating overhang and four
  stools; the hood, the upper cabinets, the shelves, the splash and the lights are not drawn
  and stay, re-fitted. A dining table 7'-0" x 3'-6" for eight stands between the island and the
  living room; the skylight W21 is over the floor between the table and the island. Living room
  as drawn: sofa on the east wall, one 2'-0" square side table with the lamp in the
  north-east corner, the armchair beside it at the rear glass, round coffee table, the
  television on the west wall with nothing under it; the console, the second side table and
  the olive tree go.
- **South-west wing.** Bedroom 4 is the sheet's "BEDROOM #2 / OFFICE", 7'-6" deep, furnished as
  drawn with a 6'-0" x 3'-0" desk and a chair and no bed; its window W12 is the "5060 CASE".
  The laundry closet is 3'-0" x 3'-0" behind one leaf (D17). South of a 5 in partition lie the
  Bedroom 3 bathroom, 8'-3" x 5'-0" (shower over the west 3'-0", toilet on the north wall,
  vanity 2'-9" x 1'-9" in the north-east corner, a hinged door D05 at the east end of the south
  wall, the window W11 a "3050 CASE" of obscure glass) and two reach-in closets 6'-3" x 2'-3
  1/2" with bypass panels, one to Bedroom 4 (D16) and one to Bedroom 3 (D06; the walk-in closet
  of earlier rounds). Bedroom 3 is 10'-0" deep with the bay as drawn: mouth 10'-0", 2'-0" deep,
  cants at 45 degrees, windows from a 2'-0" sill to a 7'-0" head, solid wall below and above, a
  flat top outside at 8'-0", a flat ceiling inside at 7.6 ft; no west window; the vault's ridge
  on the room's centre line (8.000 at the west and east walls, 11.096 at the ridge). Its desk
  and chair go. *(Twentieth round: the bay is the room's whole street end, 1'-6" deep, with
  cants at 18.7 degrees; its sills and heads, its flat top at 8'-0" and its ceiling at 7.6 ft
  stay.)*
- **Foyer and entry.** The foyer is 17'-6" long with a flat ceiling at 10'-0" from the old
  front wall's line (z 28.362) to the entry wall, and two skylights; the hall north of that
  line stays 8'-0", with a plain drop face on the line. The front door D01 is 3'-0" x 7'-0"
  (the walnut slab stays) with a 1'-0" sidelite on its west and a transom 4'-3 1/2" x 1'-6"
  from 7'-6" to 9'-0" *(since the twentieth round 2'-0" high, to 9'-6")*. The door to the
  garage D02 stands at the drawn place and swings into the
  foyer. The entry is an open recess, clad in wood on every wall face, with a slab 5 in below
  the floor: the canopy and its two piers go.
- **Outside.** Roof as A2.0 and A3.0 (`bl/roof.py`): every plane 5 in 12; a hip over the main
  block, ridge 14'-7"; the wing's gable, ridge 11'-9 7/8"; the garage's gable, ridge 12.381 ft,
  12'-4 9/16" (the sheet's string is 12'-4 1/2", which the model holds to 1/16 in and which the
  Design text, the roof drawing and the change list print; the model's garage front is 1/8 in
  wider); the
  foyer's raised roof with a hipped street end, ridge 12'-4 1/8", roof edge 10'-4 5/8", which
  is 4.96 in 12; eaves 1'-0" with a 6 1/2 in fascia and a level soffit at 7'-7", 6 in on the
  two gables' entry sides, 1'-6" at the foyer roof *(twentieth round: the foyer's roof ends
  in a gable, its rake 2'-0" in front of the entry wall, with plain slab edges and no boxed
  fascia or level soffit; the wing's rake stands 2'-0" in front of its gable, over the
  bay)*; laminated shingles in the roof's charcoal,
  plain charcoal sheet metal in the valleys and round the skylights; no gutters. The chimney,
  2'-8" x 5'-0" to 11'-0", is brick painted the stucco's warm white. The garage's street gable
  is smooth painted boards with four joints; every outer corner of the house is a plain arris.
  Garage (`bl/garage.py`): floor 11 in below the house, a step 1'-0" x 3'-8" at the foyer door,
  a floor tank water heater in the north-east corner, a side door D20 in the east wall, a
  vehicle door 15'-0" x 7'-0" in twelve flat panels, three wide and four high, in the stained
  cedar the owner chose. Ground 11 in below the floor at the street and 1'-2" at the rear; the
  stucco ends on a screed line 5 in below the floor with a concrete band below it. In front of
  the entry a concrete landing 3'-0" deep joins the driveway; the paver walk and its steps go.
  Both rear landings keep their ipe boards and have no step ring.

### Decided where the set is silent

Defaults chosen here; each is told to the owner with the pictures.

- **Furniture.** Floor-standing furniture follows A2.1: what is drawn stands at the drawn size
  and place, and a piece the sheet does not draw in a room where it draws furniture is removed.
  Rugs, art, mirrors, lamps, plants, curtains, shades and small decor stay and move to suit. A
  bed's frame is rebuilt to the drawn outline and its mattress and bedding are fitted to it.
  The four island stools stand evenly between the two drawn end stools.
- **Glass and frames.** Frames stay white (the set gives no colour). The two bathroom casements
  W11 and W13 are obscure glass: both stand at a tub or a shower with a 2'-0" sill. The lower
  panel of the two "5054 FIXED" units is a white slatted panel. The two "2868 DOOR" leaves are
  blank, as drawn. A window whose sill stands above the floor in a bedroom or a bathroom has
  the house's stone sill.
- **Doors.** Heights the set does not give: interior doors 6'-8", the "3070" front door 7'-0",
  "2868" doors 6'-8". Bypass panels stand at the drawn side.
- **Bathrooms.** The toilets of the primary bath and of the Bedroom 3 bathroom are
  floor-standing with a tank, as the symbol shows. The closed box in the primary bath's
  north-east corner is read as a linen cabinet. The primary shower's glass door hangs on the fixed panel.
  The Bedroom 3 bathroom's niche is recessed into the partition.
- **Bedroom 3's bay.** The solid line across the bay's mouth is read as a built-in window seat,
  1'-6" high with a white front and an oak top. The bay's three roller shades are staged rolled
  up, so that from the street the centre unit reads three by three.
- **Ceilings.** The foyer's 10'-0" ceiling ends on the old front wall's line. The great room is
  flat at 8'-0"; the unlabelled dashed rectangle round it is not built.
- **Fireplace.** Inside, the breast stays as a plain painted projection; the dashed 3'-6" lines
  are not built.
- **Left as built, on purpose:** the thickness of walls that do not move; the house's place on
  the lot and its bearing, and with it the sun; fences, planting, the driveway's width and
  joints, the planter strip, meters and the crawl space access; the shared bath's toilet;
  neighbours and street.

### Earlier choices of the owner that the set undoes

All of them are on the list told to the owner with the pictures.

- **Rounds 1 to 3 and 5:** Bedroom 3's bay glazed to the floor without a seat; Bedroom 2's rear
  window; the dining table beside the island, without stools; the foyer 18'-6" long with the
  front door centred; the living room's rear landing as it was; the kitchen, the garage door
  and the shared bathroom after the owner's style images; Bedroom 4's bed and wall desk.
- **Rounds 6 and 7:** the Bedroom 3 bathroom's window; white windows with grid bars on every
  window; the living room's sofa and television as arranged then; the refrigerator, microwave
  and wall oven as built then.
- **Rounds 9 and 10:** the primary bath's window; the bath door swinging out into the
  vestibule; the suite door swinging out into the hall; the open linen niche; three skylights
  at the hand-drawn places.
- **Round 14:** the closet's pocket door facing the bed. The door still faces the bed; it is a
  hinged door now.
- **Round 16:** the Bedroom 3 bathroom re-arranged so that its open door shows the vanity and
  not the toilet. As the sheet draws the room, the open door shows the vanity with the toilet
  beside it.
- **Rounds 17 and 18:** the primary bath's arrangement to the owner's words, and four of its
  nine refinements.
- The round also builds again much of what the withdrawn eighth round built (the rebuild on the
  architect's sheet).

### Worth knowing

- The suite door's leaf, open 90 degrees into the vestibule, stands before the east part of the
  bath door (the way past it is 1.80 ft). It is as the sheet draws it.
- Through the open door of the Bedroom 3 bathroom the toilet shows from the bedroom, and the
  bathroom's mirror shows from the sidewalk through the bay.
- By the inside checker's pictures the washer and dryer show from the dining table and the
  kitchen through the half-open laundry door.
- With plain glass, lower window heads, one high strip in place of two tall windows, a blank
  rear door and a skylight half the size, the great room is about half a stop darker than it
  was (the checker's probe: living room +0.68 stop of exposure, dining +0.52, kitchen +0.42).
- The model has six light switch plates, as before; none was added.
- The set tags both hinged outside doors "2868 DOOR", and the model reads the tag two ways, each
  as its item specifies. The living room's rear door D14 has a leaf of 2'-8" x 6'-8" in a frame
  of 3'-0" x 6'-10" (the tag is the leaf); the garage's side door D20 has a leaf of 2'-4" x
  6'-6" in a frame of 2'-8" x 6'-8" (the tag is the frame). The schedule's rows say both sizes.
  For the owner's list.
- The entry recess is 6'-1 3/8" deep to the garage front wall's own face and 6'-2 1/8" to the
  stucco on it, 2 1/8 in more than the sheet's 6'-0"; the plan drawing prints the first, starred,
  and names the second in its legend.

### How it is built

- **Numbers:** `bl/revision_spec.py`, block "nineteenth round": `V19_ROOM_TABLE` / `V19_ROOMS`,
  `V19_WALLS`, `V19_DOORS`, `V19_WINDOWS`, `V19_SKYLIGHTS`, `V19_LEVELS`, `V19_FLOORS`,
  `V19_CEILINGS` and the fit-out constants (`V19_BATH_*`, `V19_SUITE_*`, `V19_BED3_BATH_*`,
  `V19_LAUNDRY_*`, `V19_FOYER_*`). The constants of earlier rounds are untouched; many no
  longer describe what is built (`BATH_*` of the eighteenth round, `BED3_BATH_*`, `LAUNDRY_*`,
  `FOYER_SKY`, `SUITE_CLOSET_DOOR_*`). The roof's numbers are plain Python in `bl/roof.py`, the
  garage's in `bl/garage_spec.py`.
- **The map:** `relayout.py` moves whole rooms where the set moves them (the south-west wing's
  chain of rooms, the entry wall). Everything else of the plan is built after the warp, in plan
  feet.
- **After the warp:** the package `bl/rev19/`: `kit.py` (wall copies and reshapes, holes, the
  door kit, window units, baseboards), and one file per area with the same four functions
  `walls`, `ceilings`, `units`, `baseboards`: `north.py` (Bedroom 2, hall, shared bath),
  `great.py` (living, dining, kitchen), `south.py` (the wing west of its east wall), `foyer.py`
  (the foyer, the wing's east wall, the laundry closet's walls, the entry wall, the foyer /
  garage wall). The primary suite keeps its own steps in `bl/revisions.py`. The outside is the
  step `outside_v19`: `bl/roof.py` takes the concept's roof off and builds the drawn one,
  `bl/skylights.py` cuts the four skylights, `bl/garage.py` builds the garage's floor, step,
  side door, corners and the entry recess.
- **Order** (`revisions.steps()`, 36 steps, each in its own try / except): the repairs that
  still hold; the suite's wall steps; `walls` of the four areas; `ceilings`; `units`;
  `outside_v19`; the fit-out steps (`suite_fit_out`, `primary_bath_fit_out`,
  `bedroom3_bath_fit_out`, `laundry_fit_out`, which also fits out the foyer); `baseboards`;
  `floor_gaps`, `skirting_trim`, `white_windows`. Ten steps of earlier rounds are switched off
  and stay in the file (`SWITCHED_OFF`: `bay_to_floor`, `bedroom2_tall_window`,
  `bedroom3_bath_window`, `bedroom3_bath_door`, `kitchen_skylight`, `foyer_skylights`,
  `primary_bath_skylight`, `entry_vault_closure`, `laundry_closet`, `white_windows_v7`).
- **Zones in plan feet.** Most rooms' fit-out is now written in plan feet: the primary suite,
  the primary bath, the whole Bedroom 3 bathroom, the foyer and the laundry closet are built
  after the warp; the living room, Bedrooms 2, 3 and 4 with their closets and the shared bath's
  basin corner are built with the zones under a root Empty the warp skips (`TG living root`,
  `TG bedroom 2 root`, `TG bedroom 3 root`, `TG bedroom 3 closet root`, `TG bedroom 4 root`,
  `TG shared bath root`); the kitchen's files are written in plan feet and carried back onto
  the concept plan before the warp (`kitchen_dining_geo.plan_to_concept`). Still in concept
  feet: the dining set, the halls, the rest of the shared bath and most of the garage's fit-out
  (its water heater, switch, cable and hose are placed after the warp by `bl/garage.py`). The
  exterior zone is on the site plan as before.
- **Windows.** `revisions.white_windows`, the last step, makes every frame piece in `openings`
  white and builds the house's only grid bars from the rows of `V19_WINDOWS` that have `bars`
  (`W08 window grid bars`, `W09b window grid bars`). It finds a pane by its place, not by its
  name, and removes every other object named `... window grid bars`. The skylights keep their
  black frames.

### Model check

- The build is `tools/render/.cache/house_v19.blend`: 7,580 objects. `house.blend` is a copy of
  it since the final render; `house_v18.blend` is the eighteenth round's. (`house_v19_r0.blend`
  is the build before the repair of two baseboard ends, see "Release".)
- Build log of the whole-house build: all 36 steps on the `revisions:` line, no `FAILED`; the
  `warp:` line has no `overflow` entry any more; the sky check reads +0.1 degrees.
- `check_holes.py` prints `no holes`. It reads `V19_FLOORS` and `V19_CEILINGS`: the garage
  floor and its step, the porch slab, the foyer's 10 ft ceiling, Bedroom 3's vault and the
  bay's ceiling are scanned at their own levels.
- The whole-house verifier compared the build with the specification's numbers (828 and 2,459
  check rows) and found no real fault; it left three staging questions to the lead, which are
  settled above (D02 at 170 degrees; the suite door's leaf before the bath door; the bathroom
  mirror seen through the bay).

### Tour data and the Design sheet

- **Design sheet** (`data/design.json`, hand-edited): all eight views are rewritten for the new
  model. `front`: the open recess, sidelite and transom, the foyer's raised roof, the bay with
  sills, the panelled garage door, shingles. `roof`: the four roofs with their ridge heights,
  the four skylights, the chimney. `B3`: the bay as drawn with its seat, bars in the centre
  unit only, no west window, the vault at 11'-1 1/8". `B4`: an office, desk and chair, no bed,
  the "5060" window. `LC`: 3'-0" x 3'-0", one leaf at 45 degrees. `K0`: the range, the island
  8'-0" x 4'-0" with four stools, the table for eight, the arched window, the 3'-10" skylight.
  `A0`: the suite's sizes, the hinged closet door, the bath on the sheet's arrangement, and
  that five of the eighteenth round's nine refinements remain. `A1`: the hinged door, the basin
  cabinet 1'-10" x 1'-11". The page's list of round ordinals has "Nineteenth"
  (`assets/js/tour/design.js`).
- **Hero cameras** (`data/hero_cameras.json`), each tested on `house_v19.blend` at 960 px in
  the tour's look; eye and aim in plan feet, horizontal field of view. `front` (19.7, 5.0,
  84.0) to (19.7, 6.0, 52.0), 70 degrees, and `back` (37.5, 4.6, -15.0) to (27.0, 4.3, -0.2),
  72 degrees, are the lead's: the whole street face, clear of the street tree, and the whole
  rear face with both landings. `K0` and `primary` keep their cameras. `living` (23.4, 4.8,
  8.0) to (36.8, 3.3, 6.4), 90 degrees: from the television wall, the sofa wall with the high
  slider, the armchair and the rear glass (the old eye stood inside an island stool). `A0`
  (8.3, 5.2, 19.5) to (5.2, 3.5, 25.8), 94 degrees: from just inside the door, the vanity and
  the stone on the left, the towel rail, the shower, the tub and the window; its fixed white
  balance, the old stop's pin, is dropped and its exposure bias is the twelfth round's 0.3.
  `B3` (14.1, 5.2, 44.2) to (3.0, 3.6, 51.6), 92 degrees: the whole bay with its seat, the bed,
  the vault. `B4` (10.9, 5.0, 30.0) to (2.0, 3.4, 34.6), 88 degrees: the desk, the chair and
  the window (the old eye stood inside the new partition). `A1` (13.3, 5.0, 21.9) to (12.0,
  3.6, 27.755), 90 degrees: 0.55 ft west of the old eye, so that the new door's leaf is out of
  the frame; its exposure bias 0.25 keeps the still as bright as the eighteenth round's (from
  the new eye the metering alone came out about a quarter stop darker on the final render). `LC` (19.9, 4.8, 26.6) to (15.3, 3.65, 30.46), 86 degrees: from the hall's south
  run, in line with the half-open leaf, which is seen edge-on; the old camera looked at the
  leaf's face. *(Twentieth round: `A1` is (12.9, 5.2, 21.6) to (11.1, 3.05, 27.3), 96 degrees,
  with an exposure bias of 0.40, for the walk-in shower, `front` has 71.7 degrees, and `B3` is
  (14.3, 5.2, 43.2) to (4.061, 3.6, 52.986), 100 degrees, with an exposure bias of 0.17:
  "Twentieth round", "Where the build departs", "Worth knowing" and "Release".)*

- **Schedule** (`data/measurements.json`, written by `revisions_web_v19.py` from the `V19_*`
  tables): 13 rooms (M01 to M05, M07 to M14; none added), 18 doors (D01 to D10, D12 to D18,
  D20), 15 windows (W01 to W05, W07 to W09, W11 to W15, W17, W24) and 4 skylights (W20 to
  W23); nine `spaces` that are not rooms (Bedroom 2's closet, the linen cabinet, the hall and
  its leg, the garage, its step, the entry recess, the two rear landings) with their floor
  levels; `overall` (outside faces 39'-10 1/2" wide, 52'-9 1/2" deep on the wing side and
  53'-0 7/8" on the garage side, the levels, the four ridges); `retired` (M15, D11, D19, W06,
  W10, W16, W18, W19). "Visit in 3D" of the living room's high window W05 goes to `L1`, of the
  dining area's window W07 to `D1` and of the rear door D14 to `L4`, the stops in front of
  them.
- **Scene** (`data/scene.json`): walls, leaves, the vehicle door and foundations follow the
  built model piece by piece through `data/shell.json` (`dump_shell.py`): 102 objects in place,
  84 marked removed, 71 appended, no index shifted. The two gable triangles of Bedroom 3 and
  the wall over the kitchen window's arch are meshes taken from the built pieces. Five door
  leaves carry the built leaf's name (the concept's stays as `name_was`). The change list
  `owner_changes_19` has 19 entries; 76 entries of rounds 1 to 18 end with a sentence about
  this round. *(Twentieth round: 73 objects appended, three of this round's appended pieces
  marked removed; five of the 19 entries end with a sentence about that round.)*
- **Room regions** (`data/scene_classification.json`): 20, from `V19_ROOMS`. The great room is
  one room in the model; its three regions `living`, `dining` and `kitchen` keep the relaid
  lines z 16.810 and 20.567. The dining table stands at z 12.39 .. 15.89, in `living`, so the
  page's two open spaces are named "Living + dining" (z 0.225 .. 20.567) and "Kitchen"
  (z 20.567 .. 31.058) (`tools/web/build_site_data.py OPEN_ROOMS`).
- **Stops** (`data/sweeps.json`, `place_sweeps.py --keep <the live release's sweeps.json>
  --max-sweeps 50`): 52 (50 indoors, `OP`, `OD`), 66 links, one graph, 16 hops across. Against
  the eighteenth round: `C3`, `L8` and `L9` are gone (the reach-in closet; the dining table;
  the armchair's corner), `K5`, `LA` and `X1` are new, 24 moved in plan and `G1`, `G2`, `G3`
  stand 11 in lower. `OD` is "Rear landing". Seventeen stops are set by hand with their
  reasons (`PLACED`), among them four that stand 2 ft or more square in front of the open leaf
  beside them (`E0`, `B2`, `A3`, `S1`); `C0` (1.36 ft) and `A1` (1.22 ft) have no such place.
  The walk from the porch to the hall is `OP - E0 - GA - H1 - LC - H2`.
- **Levels**: the eye is 5.0853 ft above the level a stop stands on: y 5.0853 on the house
  floor (46 stops), 4.1683 on the garage floor (`G0` to `G3`, level -0.917), 4.6683 on the slab
  of the entry recess (`OP`, -0.417), 4.5023 on the rear landing (`OD`, -0.583). The step at
  the foyer's door (-0.458) is walked over by the link `H1 - G0` and stood on by nobody. The
  page draws each stop's ring on the surface under it (`floor`); `bake_web.py floor_level`
  keeps the garage slab and the step as floors.
- **Opening views** (`apply_sweeps.py OPENING`, 29 entries): the reel's "Living room" card
  `L7` looks north-east at the rear lites, the armchair and the sofa (yaw 50, 24 degrees off
  the middle of the rear glass); the card "Open living area" `D0` looks at the kitchen's tall
  wall with the refrigerator beside the microwave (yaw -172), as the seventh round asked;
  the doorway stops `Y0` and `Z0` are turned off their rooms' open leaves; `OD` looks along
  the rear face into the garden.
- **Drawings**: `assets/plans/dimension-plan.svg` (`tools/web/dimension_plan.py`): walls cut at
  4 ft from the scene, door swings at their staged angles, four skylights as frame and well,
  the floors at other levels, 32 of the sheet's 40 dimension strings, five of them starred
  with the model's size (the lead's five); the recess depth is the ruled 6'-1 3/8", taken to
  the garage wall behind its stucco, and the legend gives 6'-2 1/8" to the stucco's face.
  `assets/design/roof.svg` (`tools/web/roof_drawing.py`): the eleven roof planes, ridges, hips
  and valleys, the skylights, the chimney and the bay's top. *(Twentieth round: six starred
  strings and the shared bathroom's shower on the plan; on the roof drawing ten planes, no
  foyer hips, and the bay under the wing's roof.)*

### Release

- **Release:** `2026-12-11a` (GitHub Pages only). The Netlify mirror is still on the seventh
  round's release (2026-11-21c).
- **Rendered:** everything, on the final build. All 52 panoramas at 8192 px and 192 samples
  (159 min); the ten hero stills at 2400 px and 1024 samples (17 min); the bake at `--detail 2`
  (68 atlases, 59 MP, 315 MB of GPU texture memory, a GLB of 7.0 MB; 14 min) and `adapt.json`.
  The 32 exterior frames (3000 x 2000, 512 samples) were rendered from the same build before
  the run. The eighteenth round's renders are set aside in `.cache/panos_r18/`, `heroes_r18/`
  and `web_r18/`.
- **Pins:** solved again from a fresh probe of all 52 stops. `smooth_exposure.py` ran with
  `--move-ev 0.8`: the default 0.7 left four links over the 0.3 stop limit, and 0.8 is the
  smallest value that closes every link ("links over a limit: 38 -> 0 of 64"). At the move
  limit: `A3`, `B4`, `T2` (exposure), `C0`, `X1` (kelvin). `OD` is set to 6300 K / tint 4.0
  and `OP` to 6500 K / 0.0 by hand, between `smooth` and `panos`.
- **One repair of the model after the picture check.** On the primary bedroom's rear wall two
  boards lie one over the other (the room's own baseboard and the shell's skirting), and both
  ended on the sliding door's jamb lines, x 2.439 and x 8.772. Their end faces lay in one
  plane, and at the west jamb the part where they overlap rendered black: a slot of 4 x 42 px
  at the door's foot from `P2`, 2 x 36 px from `P5`. `bl/revisions.skirting_ends` (the last
  part of `skirting_trim`) now sets the taller board back 0.01 ft where such an end is open to
  the room. It was run on the frozen build (the two skirting pieces moved, nothing added or
  removed; the build before it is `house_v19_r0.blend`), and `P2`, `P3` and `P5`, the three
  stops within 11 ft that face those ends, were rendered again with the same pins. The new
  files equal the first renders to render noise (mean difference 0.06 to 0.07 of a level)
  except at the slot: 260 px of `P2` and 100 px of `P5` differ by more than 64 levels, none of
  `P3`. The east jamb's pair rendered white in every picture, so `S0`, `C0` and `S1`, which see
  it from 16 to 21 ft, keep their files, as do the other 46 panoramas, the stills, the frames
  and the bake: none of them shows either end. A scan of all 141 baseboard objects found no
  other pair of coplanar ends that a stop can see.
- **Picture check** (independent reviewers, read-only): five reviewers, one per part of the
  house, read six views of every stop (north, east, south, west, up, down), the ten stills
  and eight exterior frames; a second agent tried to refute each reported point on full-size
  crops. Entry, hall and garage; kitchen and dining; the stills and the frames: nothing.
  Confirmed and repaired: the baseboard slot above. Seen and left, each of them small: the
  dining lantern's cap shades a soft disc on the ceiling round its plate; a fleck of direct
  sun lies on the living room's west wall at the skirting beside the plant; through the living
  room's east window a strip of the neighbour's lawn shows under the side-yard fence; `B4`
  and `X0` are dim (means 0.37 and 0.36, like `A3` at 0.36), because the smoothing holds each
  stop within 0.3 stop of the brighter stop it is entered from; the open leaf of D09 stands
  across the vestibule as drawn (ruling L2).
- **Site check:** the floor plan shows the names "Living + dining" and "Kitchen" readable on the bake,
  the bay with its seat, and the garage's four dots on the lower slab; the dollhouse shows the
  bay; the Dimensions and Design sheets open with the new plan and roof drawings.
- **Tests:** 173, all passing, on the published working tree (`tools/web/tests`). The six
  that failed between the data stage and this publish pass, among them the two tests of a
  lower floor, which hold the baked garage slab at -0.917 ft.
- **Before the publish** the owner saw a private page with the ten stills, the opening view of
  all 52 stops, the site's plan and roof drawings and its 3D views and eight exterior frames,
  next to the draft's comparisons with the sheets, the list of earlier choices the set undoes
  and five points for the architect. The round went live on the owner's yes (2026-12-11).


## Twentieth round (2026-12-11): the house brought to the architect's set of 09 DEC 2026

On 2026-12-11 the owner pushed a newer edition of the architect's set, `sizes/lastEdition.pdf`
(HW Architecture, "FOR DESIGN DEVELOPMENT", 09 DEC 2026, eight sheets; commit 5d41885), and
wrote: "in that file, we have the last edtion we want to have for the model. I think the main
diff between it and the current one is the window of bedroom 3, and there is a shower in the
shared bath instead of bathtub, update these changes". A comparison of the two sets found the
two differences the owner named and two more, both at the front door: the roof over it and the
transom's height. Asked about the roof, the owner chose **"Yes, match the PDF"**: the model
follows `lastEdition.pdf` everywhere, and the owner sees before / after pictures before
anything goes live. The nineteenth round's rule stays: the set is the authority for what it
draws; what it does not draw (finishes, fixtures, lights, decor, garden) is ours and stays as
it is.

Four things change against the nineteenth round's house, and nothing else is built:

| # | Change | Nineteenth round | Now |
|---|---|---|---|
| 1 | Bedroom 3's bay | a mouth of 10'-0" in the street wall, 2'-0" deep, cants at 45 degrees; "2650 CASE, 6050 FIXED, 2650 CASE" | the room's whole street end, mouth 14'-10 3/8", 1'-6" deep, cants at 18.7 degrees; "3050 CASE, 5050 FIXED, 3050 CASE" |
| 1 | The wing's roof at the street | rake face 1'-0" in front of the gable's stucco (z 53.570) | 2'-0" in front of it (z 54.570), 6 in in front of the bay |
| 2 | Shared bathroom | an alcove tub (5'-0" x 2'-9" on the sheet) | "(N) SHOWER", 5'-0" x 3'-0": a walk-in shower |
| 3 | The foyer's raised roof at the street | a hip, its eave 1'-6" in front of the entry wall | a gable, its rake 2'-0" in front of the entry wall |
| 4 | Transom W17 over the front door | 4'-3 1/2" x 1'-6", from 7'-6" to 9'-0" | 4'-3 1/2" x 2'-0", from 7'-6" to 9'-6" |

The round's binding specification (the lead's rulings B1 to B8, S1 to S8 and E1 to E5) and the
study notes of its three parts were written outside the repository; this section is their
record. The numbers are in `bl/revision_spec.py` and `bl/roof.py`. The tables keep their `V19_`
names, because they describe the house as built: the round changed values in them and says
"twentieth round" in the comments. One table is new, `V20_SHARED_BATH_SHOWER`. All numbers
below are plan feet on the built model.

### The two sets

- **One drawing file.** `lastEdition.pdf` is `latestDesign.pdf` of 08 DEC 2026 with four places
  drawn again. Every sheet has the same size and the same coordinates to 0.02 pt, so the
  nineteenth round's way from a sheet number to a model number holds. Of about 100,000 lines,
  curves and glyphs on the eight common sheets all others are identical: no dimension string,
  tag, height, sill, skylight, chimney or garage line changed outside the four places. The
  perspective is sheet SKA005 now (SKA004 in the old set).
- **A2.0 was only partly updated.** Along the wing's street edge its wall outline and its red
  roof outline still trace the old bay. So plan and windows come from A2.1 and A3.0, and from
  A2.0 only the roof's new black edge.
- **The bay's three strings do not add up.** A2.1 prints 4'-10", 6'-2" and 4'-10" along the
  wing's street end: 15'-10" against the sheet's own 15'-9". The model holds the 15'-9" and
  the front as its lines are drawn (6'-2 1/16"); each side is 4'-9 9/16", 7/16 in short of its
  string. That makes six missed strings where the nineteenth round had five: the bay's outside
  front, a miss until now, holds its string.

### Built

- **Bay** (`bl/rev19/south.py`, `bl/zones/bedrooms.py`, `bl/zones/exterior_*.py`). The inside
  outline is symmetric about x 7.655: (0.225, 52.055) - (4.655, 53.555) - (10.655, 53.555) -
  (15.085, 52.055). The mouth is the room's width, the front 6'-0" inside, and each canted
  wall is 4.677 long inside, 18.7 degrees off the street line (1.500 in 4.430). The three
  walls are 0.45 thick with the 0.065 stucco skin and stand from the floor to 8.000, with a
  flat stucco top; the stucco front is at z 54.070 (54.570 in the nineteenth round). No wall
  is left beside the bay: each canted wall starts on the room's inside corner. The wing's
  gable wall stays where it was, on the old street wall's line, from 8.000 up to the roof.
  - Units, all from a 2.000 sill to a 7.000 head, in white frames with a stone sill: the 5050
    fixed unit in the middle of the front (opening x 5.155 .. 10.155 in the wall on z 53.780),
    with 3 x 3 grid bars on the thirds of its glass; a 3050 casement in the middle of each
    canted wall (openings (1.019, 52.324) - (3.861, 53.286) and (14.291, 52.324) - (11.449,
    53.286), with 0.838 ft of wall each side), hung on the jamb nearest the wing's corner,
    without bars.
  - Inside: the header (7.60 .. 8.00) runs the whole room; the bay's ceiling is flat at 7.60
    with its recessed light in the middle, at (7.655, 53.03); the window seat follows the new
    outline from wall to wall (top at 1'-6", white front, oak top); three roller shades are
    staged rolled up. The bed, the nightstands, the rug, the doors, the vault and the snake
    plant do not move.
  - Outside: the stucco base, the concrete band and the foundation follow the new outline,
    and the planting row stands 1.75 ft off it, nothing nearer the stucco than 6 in.
- **Wing roof** (`bl/roof.py`, `OVH_WING` 2.0). The rake face stands at z 54.570 (53.570).
  Ridge, eaves, pitch and the recess-side edge are unchanged; each is 1'-0" longer. Under the
  overhang the roof's own sloping underside shows, without a level soffit, and the bay's flat
  top lies wholly under the roof.
- **Shower** (`bl/zones/baths_shared.py`, `V20_SHARED_BATH_SHOWER`). It stands on the drawn
  rectangle, x 10.085 .. 15.085, z 25.362 .. 28.362, wall to wall. The back wall's build-out
  with the lit niche stays, so the floor one sees is 2'-8" deep (to the tile at z 28.035).
  - Floor: level with the room, without a curb. A 2 in mosaic in the room's limestone look
    lies 3/16 in on the room's tile, as in the house's other two showers, with the house's
    square point drain (0.42 ft) at the drawn centre (12.585, 26.862).
  - Glass: one fixed frameless panel of clear glass on the drawn line, from the wood wall over
    2'-4 1/2" (x 10.153 .. 12.531), down to the floor, in a floor channel, with two wall clamps
    and a stay rod to the back wall. The walk-in opening (2'-5 7/8") is at the door end and
    has no leaf.
  - Fittings: valve and rain head stay on the wood wall and stand on the drain's line,
    z 26.862. The tub, its drain, the spout and its plate are gone.
  - What gave way: the chase's south end is cut back to z 25.340, with its cove and LED; the
    towel bar with its towel hangs 1.040 ft further north; the paper holder is on the basin
    cabinet's south side panel.
  - Untouched: the toilet, the basin cabinet, the mirror, the door, both niches, the wall
    tile, the lights and the fan (115 objects of the room, identical to the nineteenth
    round's build). The room's collection has 117 objects (108).
- **Foyer roof** (`bl/roof.py`). The two planes keep their equations, eave lines, eave height
  and ridge (x 18.331, y 12.345). The hip plane and its two hips are gone, and the ridge runs
  on to a rake at z 48.672, 2'-0" in front of the entry wall's outer face (`ENTRY_RAKE`). The
  pitch stays the built 4.96 in 12.
  - Eaves and rake are a plain slab edge, plumb cut, 6 1/2 in. The nineteenth round's boxed
    fascia band, roofing edges and level soffits are gone on all sides: the underside follows
    the roof, in warm white, and rake board and edges are charcoal like the other two gables.
  - The entry wall rises as a gable wall to the roof's underside: 10.462 at the box's corners
    and 11.803 under the ridge (the sheet, with its 4.91 in 12, has 10.458 and 11.786).
  - The raised side walls show up to the roof's underside, and the east side has a stub north
    of the 10 ft ceiling's line like the west one, so that no wedge stands open under the
    deck.
- **Transom** (`V19_WINDOWS['W17']`, `bl/rev19/foyer.py`). Opening y 7.500 .. 9.500, glass
  7.750 .. 9.250, width unchanged (x 16.186 .. 20.477); the wall band over it is y 9.500 ..
  10.120. The door, the sidelite, the sconce and both skylights stay.

### The lead's rulings, in short

- **Bay and wing roof.** B1: the gable wall stays; the bay's walls stand in front of it to
  8.000 with a flat top. B2: the inside outline, and how the three strings are met. B3: the
  three units, bars in the centre unit only. B4: header, ceiling and light; the window seat
  stays; the shades; nothing else in the room moves. B5: the bay's top is stucco, not a
  membrane; foundation, screed and planting row follow the outline. B6: the house number
  moves to the garage's west pier. B7: the wing's rake. B8: no tour stop moves, and
  `place_sweeps.py --keep` has to confirm it.
- **Shower.** S1: the drawn rectangle; the build-out with the niche stays. S2: a level floor,
  the mosaic, the point drain at the drawn centre. S3: one fixed panel, no door. S4: valve and
  rain head stay on the wood wall; the tub goes. S5: what gives way. S6: toilet, basin
  cabinet, mirror and door are untouched. S7: the hero camera `A1` is tried again and its
  exposure bias set so that the still is as bright as the live one. S8: two builder's notes
  for the owner.
- **Foyer roof and transom.** E1: the planes run on to a rake; the hip goes. E2: plain slab
  edges, no boxed band, no level soffit. E3: the gable wall and its finish. E4: the raised
  side walls and the east stub. E5: the transom.

### Where the build departs from the rulings and the study notes

- **S7.** The hero camera `A1` is neither of the two the ruling names: eye (12.9, 5.2, 21.6),
  aim (11.1, 3.05, 27.3), 96 degrees, exposure bias 0.40. The camera of the nineteenth round
  loses the floor's front line and the foot of the glass, the study note's loses the rain
  head; this one shows the shower from the rain head to the floor and keeps the open door
  leaf out of the frame. The live still's "0.43" is the mean of its red channel (0.434; all
  channels 0.346); the test still at bias 0.40 has 0.436 and 0.338.
- **S5.** The towel bar's south wall rose reaches z 25.380, 7/32 in south of the drawn front
  line; the bar and the towel are north of it.
- **Shower details.** The drain's frame and grate take the room's nickel (the kit makes them
  in the primary bath's). The mosaic's joints lie on the drain's centre line x 12.585 (equal
  cuts of 1 1/4 in at both side walls) and on the front line. Its stone clouds are at about
  half the room floor's contrast: at full contrast the small tiles read as a mixed mosaic.
- **Wall pieces 4137 and 4138 are kept**, reshaped into the wing's two corner pieces inside
  the side walls' lines, where the study note took them away; both scene indices keep an
  object. Each canted wall's piece ends on its side wall's room face, so there is no wedge
  piece and no overlap. The outside outline is the specified one.
- **The bay's ceiling slab** runs to the walls' centre lines, as in the nineteenth round, not
  to the inside faces; the part inside the walls is hidden.
- **Two small corner pieces of the front bed** (x -0.260 .. 0.190 and 15.120 .. 15.535,
  z 52.397 .. 52.570) are not in the specification: the bay's corners stand 1 1/2 in behind
  the bed's edge at the house, which left two triangles of bare ground.
- **Names.** On the canted walls the kit's part names end in a plain compass point now
  ("west", "east": a wall under 22 degrees off the street line), where they ended in a
  diagonal one ("south-west", "north-east"): 16 window parts and 2 wall pieces are gone and
  new by name alone. `exterior_site.plinth` leaves the two numbers of the old straight
  street-wall pieces unused, so every unchanged site piece keeps its name.
- **Entry.** The gable wall, the raised walls' stucco and the stubs are built in
  `bl/roof.py` `raised_walls()`, where everything above 10.120 already was;
  `bl/rev19/foyer.py` needed texts only. Two pieces the specification does not name close the
  box's two street corners above 10.120, behind the skins (`Foyer front corner stucco above
  the ceiling line (west)` / `(east)`). The gable wall keeps its object name `Entry wall
  stucco above the ceiling line` although its street face is cladding: `bl/skylights.py` and
  `revisions.roof_y` tell a wall from a roof piece by the word "stucco".

### Decided where the set is silent

Our choices; each is told to the owner with the pictures.

- **The window seat stays.** The sheet draws the line across the bay's mouth again, and it is
  read as before: a built-in seat 1'-6" high with a white front and an oak top, 14'-10 3/8"
  long now.
- **Grid bars** of the centre unit stand on the thirds of its glass (the sheet draws them 1 in
  off).
- **The house number.** "1095" stood on the piece of street wall beside the old bay, which is
  gone. It is on the garage's west pier beside the entry now (x 21.218 .. 22.828), under the
  west lantern and on its axis (x 21.925), its middle at y 3.85, in digits of 4 1/2 in nominal
  height (their box on the build is about 4 3/8 in; the study note had 5 in: on that axis
  they left 1.9 in of stucco to the recess's corner). The set draws no number.
- **The shower.** The set draws the rectangle, its diagonals and the drain, and no glass, door
  or curb. Ours: one fixed panel with its channel, clamps and stay rod, and no door; the 2 in
  mosaic; the paper holder on the basin cabinet's side (it hangs beside a seated person, not
  in front: the roll's centre is 9.6 in behind the bowl's front edge); the towel bar's place
  on the east wall, whose north end is 1 11/16 in from the edge of the open door leaf.
- **The entry gable's finish.** The set draws the gable wall plain. The entry's wood cladding
  runs on up to the rake over the recess's width, without a joint at 10.120, and the two
  narrow strips beside it stay stucco. (One reviewer's alternative, for the owner: the
  cladding over the two strips as well.)

### Builder's notes for the owner

- On the sheet the shower's front is 12 in from the toilet's centre line (11 3/4 in as
  built); the tub's was 15 in.
- A level shower floor needs the subfloor lowered there.
- Each side of the bay is 7/16 in short of the printed 4'-10" (above, "The two sets").

### Worth knowing

- From the street the two pockets beside the foyer's gable, under its side eaves, read dark:
  they are the roof's white underside in deep shade, not an opening. From above a thin strip
  of the raised walls' white stucco shows under each side eave, which the boxed soffit hid.
- The wing's rake stands 1 ft nearer the front still's camera, so its field of view is 71.7
  degrees (70): at 70 the frame cut the roof's west corner.
- The shower's glass mirrors the toilet, the cove's light and the niche's light: a pale shape
  low on the wood wall and a second light line beyond the glass are reflections.
- The foyer's pendant hangs in front of the taller transom: from `H1` and `LC` its two lower
  rings stand against the sky in the glass.
- Without the white tub the shared bathroom reflects less: at the live exposure pin stop `A1`
  comes out about 5 % darker, which shows only side by side.

### How it is built

- **Files.** The values in `bl/revision_spec.py` (`V19_ROOMS['bay']`, `V19_WALLS` `bay_front`
  and `bay_cant_*`, `V19_WINDOWS` W09 and W17, `V20_SHARED_BATH_SHOWER`); `bl/rev19/south.py`
  (the bay's walls and units), `bl/rev19/kit.py` and `bl/rev19/foyer.py` (the transom; texts);
  `bl/roof.py` (`OVH_WING`, the foyer's gable, `raised_walls()`, the bay's top);
  `bl/zones/bedrooms.py` (seat, shades, the bay's light); `bl/zones/baths_shared.py` and
  `baths_shared_mats.py` (the shower); `bl/zones/exterior_garage.py` (the house number),
  `exterior_layout.py`, `exterior_site.py`, `exterior_plants.py` (the outline, wall bases,
  plinths, the front bed, the planting row); `check_holes.py` (the bay's scan).
- **Steps.** `bl/revisions.py` did not change: the same 36 steps in the same order.
- **Plan feet.** The shower and the bath towel are written in plan feet under the root
  `TG shared bath root`, beside the basin corner, so the warp leaves them alone (61 objects
  hang under that root, 28 before).
- **One table for the shower.** `V20_SHARED_BATH_SHOWER` holds its set-out numbers (front
  line, drain, the tile's faces, the glass, the chase's end, the towel bar, the floor joint)
  for the build and for the web data (`revisions_web_v19.py` `SHARED_BATH_SHOWER`).
- **The roof's numbers for the data tools.** `roof.OVH` is still 1.0 (the eaves and the
  garage's rake); the wing's rake has `roof.OVH_WING`, the foyer's `roof.ENTRY_RAKE`, and the
  foyer's side eaves keep `roof.ENTRY_OVH` (1.5). `roof.HP` and the plane `EnS` are gone.
  `roof.BAY_OUT` is the bay's stucco outline and starts on the two side walls' faces;
  `exterior_layout.py` imports it.

### Model check

- The build is `tools/render/.cache/house_v20.blend`, a full build from the code: 7,574
  objects (7,581 in `house_v19.blend`, counted again in this round; "Nineteenth round" wrote
  7,580). Its log has all 36 steps on the `revisions:` line and
  no `FAILED`, no `overflow` on the `warp:` line, and the sky check reads +0.1 degrees.
- Object by object against the nineteenth round's build: 45 gone, 38 new, 182 changed, every
  one explained by one of the four changes (the shower 4 / 13 / 28; the bay with the wing roof
  and the site 30 / 21 / 123; the foyer roof and the transom 11 / 4 / 28), but for three
  pieces of the primary bath's skylight that differ by rounding (at most 0.0000047 ft).
- `check_holes.py` prints `no holes`. Its scan of the bay runs on a 0.1 ft grid (0.2) and
  accepts only the bay's tabled ceiling height, 7.600: a surface at 8 ft there would be the
  bay's stucco top seen through a missing ceiling slab.
- Six independent reviewers (the bay, the shower and the entry by measurement; the house from
  inside and from outside by pictures; the code) found no fault in the build. Repaired after
  the review, with no object moved or reshaped (the rebuilt model's object dump is identical
  to the first build's, byte for byte): the gable wall's underside takes the cladding's
  material (it stands 0.0004 ft in front of the piers below and showed as a light hairline at
  10.120 from the porch); the shower's numbers went into the one table; the bay's ceiling scan
  above; comments.

### Tour data and the Design sheet

- **Design sheet** (`data/design.json`, hand-edited): the sentences of four views that the
  changes made wrong. `front`: the foyer's raised roof ends in a gable over the front door,
  the cladding runs on up the gable, the transom is 2'-0" high, the bay takes the whole street
  end of the wing and stands 1'-6" out under the wing's roof, and the set is the one of 9
  December (`lastEdition.pdf`). `roof`: a gable over the front door with its edge 2'-0" in
  front of the door wall; the wing's roof 2'-0" beyond its gable wall, over the bay. `B3`: the
  bay 14'-10 3/8" wide at the room and 1'-6" deep, the centre window 5'-0" x 5'-0", a
  casement 3'-0" x 5'-0" on each cant, the seat from wall to wall. `A1`: a walk-in shower
  across the far end of the room in place of the tub, its level mosaic floor and drain, the
  fixed glass panel, the rain head, the niche; the sentence about the tub is gone. The other
  four views, the titles, labels, `node`, `opening` and `image` are unchanged.
- **The page's own texts**: the set's date and file in `index.html` (the Dimensions sheet's
  heading, the About text, the Design sheet's note) and in the print header of
  `assets/js/tour/dimensions.js`; the list of round ordinals in `assets/js/tour/design.js`
  has "Twentieth".
- **Hero cameras** (`data/hero_cameras.json`): `A1` as above; `front` at 71.7 degrees; `B3`
  from (14.3, 5.2, 43.2) to (4.061, 3.6, 52.986) at 100 degrees with an exposure bias of 0.17
  (set after the picture check, see "Release": the nineteenth round's camera cut the bay's
  east casement at the frame's edge). The other seven are the nineteenth round's.
- **Schedule** (`data/measurements.json`): the same 13 rooms, 18 doors, 15 windows, 4
  skylights and 9 spaces. W09 is "3050 CASE, 5050 FIXED, 3050 CASE" with the centre unit
  x 5.155 .. 10.155 in the wall on z 53.780, panes 4.5 x 4.5 and 2.5 x 4.5, and the two
  casements' openings in `cants`; W17 is 2.0 high, from 7.5 to 9.5, with 1.5 of glass. The
  notes of Bedroom 3 (M08), of the shared bathroom (M04) and of `overall` say what is built.
  New: the row of M04 carries `shower` (`bounds_ft`, `glass`, `opening`, `drain`,
  `drain_side`), which the plan drawing reads; the room table (`audit`) carries it too.
- **Scene** (`data/scene.json`, from `data/shell.json`, the dump of `house_v20.blend`: 156 wall
  pieces, 60 of them copies; 157 and 61 before). The objects the nineteenth round appended
  keep their indices (`revisions_web_v19.ROUND19`). Three of them are pieces the build no
  longer has and are marked removed where they stood (5413, 5421, 5422: the two front ends of
  the old canted walls and the wing's corner piece at the entry recess); the two front ends
  of the new canted walls are appended (5432, 5433). The scene has 5,434 objects: 73 appended
  to the concept's 5,361, 88 marked removed. 4137 and 4138, the wing's two street corners,
  which the canted walls cut, are prisms on their own outline (`mitre_meets_wall()`).
  `apply_revisions_web.py` tests 1,920 points of the schedules on the shell (1,926 before:
  the bay's front is shorter, and points of the old street wall's line that lie in front of
  the canted walls are outside the house).
- **Records** (`design_revision`): `bay` (mouth 14.86, front 6.0, projection 1.5), `roof`
  (`wing_rake_overhang_ft` 2.0, `foyer_street_end` "gable", `foyer_rake_overhang_ft` 2.0),
  `roof_reference` and `layout_revision.architect_plan.source` name `sizes/lastEdition.pdf`.
- **Change lists.** `owner_changes_20` (2026-12-11) has five entries: the bay, the shower, the
  roof over the front door, the transom, and the house number's new place. The nineteenth
  round's list keeps its words and numbers (what it says of its bay, its transom and its
  wing rake is quoted from `revisions_web_v19.NINETEENTH`, since the tables hold the new
  values); five of its entries end with a sentence about this round (`after_20()`: the shared
  bathroom, Bedroom 3, the foyer, the roof, what is left as built). No entry of rounds 1 to
  18 changes.
- **Room regions** (`data/scene_classification.json`): 20, as before; `bed3_bay` is
  x 0.225 .. 15.085, z 52.055 .. 53.555.
- **Stops** (`data/sweeps.json`, `place_sweeps.py --keep <the live release's sweeps.json>
  --max-sweeps 50` on `house_v20.blend`): 52 unchanged, none moved, new or removed; 66 links,
  one graph; every stop's place, view, links, `visible` list and clearance is the nineteenth
  round's. No entry of `apply_sweeps.py` `OPENING` changes: the views that see a change (`A1`,
  `Y0`, `Y1`, `Y2`, `Y3`, `B3`, `GA`, `H1`) were looked at on test panoramas of the build and
  still fit.
- **Drawings.** `assets/plans/dimension-plan.svg`: the bay on its new outline with the strings
  1′6″, 4′9 9/16″*, 6′2″ and 4′9 9/16″*; six starred strings (five), the legend naming the
  bay's two sides once; the shared bathroom's shower (rectangle, glass panel, drain, the label
  SHOWER; the room's label gives up its area line for it); the source line "Architect's plan ·
  sizes/lastEdition.pdf, sheet A2.1 (Dec 9 2026) · clear interior sizes"; 50 targets as
  before. `assets/design/roof.svg`: ten roof planes (eleven: the foyer's street plane is
  gone) and no foyer hips; the foyer's ridge and both planes run to the rake; the wing's rake
  1'-0" further forward; the bay lies under the roof and shows only in the dashed walls, so
  the legend has no line for its flat top.
- **Footprint** (`assets/data/tour.json`, `tools/web/build_site_data.py`): 15 rectangles
  (16). The bay is cut into 7 strips of 0.214 ft, the finest the engine's 16 rectangles
  allow: steps 0.633 ft long, whose corners stand between 0.04 ft inside and 0.16 ft outside
  the canted walls' outer faces (the nineteenth round's steps of 0.286 ft: 0.01 inside, 0.19
  outside). The bay's front edge is z 54.005. The garage's street edge reads 52.785, its wall
  face; the 52.788 before was that face merged with a strip edge of the old bay 0.006 ft
  away.
- **Tests** (`tools/web/tests`): `data.test.js` has 57 tests (49). The tables `R19` hold the
  house as it stands (the rows of W09 and W17; new: `bay`, `shower`); rounds ten to nineteen
  are each one place further from the end; the nineteenth round's test holds the four changed
  views as they read now. The footprint test is restated: it held every step of a canted wall
  to a third of a foot both ways, which measures the cut on walls at 45 degrees only; it now
  holds every corner of the stepped edge within 0.24 ft (0.34 / √2, the same limit seen
  square to the wall) of the canted wall's outer face, taken from the bay's own outline, and
  the footprint's front edge on the front wall's face. Eight tests are the round's own: the
  bay and W09; the transom; the shower in the schedule, on the plan and in the `A1` view (a
  shower, and no tub in the room); gable and not hip in the views and on the roof drawing;
  the bay's strings and the source line on the plan; no stop moved (`R20_STOPS`); the change
  list and the five sentences in the nineteenth round's; and the release label, which has to
  be later than 2026-12-11a and so fails until the round is published. `ui.test.js` expects
  the heading "Twentieth round".
- **Pictures that see a change** (the studies' ray casts from every stop, still and frame):
  28 of the 52 panoramas (`B3 Y0 Y1 Y2 Y3 A3 GA H1 H0 H2 H3 H4 L2 L7 LC LA L4 L0 OP E0 OD A1
  T2 B2 X1 P0 P3 Z0`), the stills `front`, `B3`, `A1` and `LC`, all 32 exterior frames, and
  the baked web model.

### Release

- **Release:** `2026-12-11b` (GitHub Pages only). The Netlify mirror is still on the seventh
  round's release (2026-11-21c).
- **Rendered** on `house_v20.blend`, only what sees a change. 28 of the 52 panoramas at
  8192 px and 192 samples (86 min), with the nineteenth round's pins: a probe of the 28 stops
  moved none of them by more than 0.16 stop (`Y3` -0.161, `Y2` -0.160, `A1` +0.147, `B3`
  -0.102), under the 0.3 stop limit, so `smooth_exposure.py` was not run again. The stills
  `front`, `B3`, `A1` and `LC` at 2400 px and 1024 samples. The bake at `--detail 2` (84
  groups, 68 atlases, 58.9 MP, 314 MB of GPU texture memory, a GLB of 7.0 MB; 14 min) and
  `adapt.json`. All 32 exterior frames (3000 x 2000, 512 samples; 17 min). The other 24
  panoramas and six stills are the nineteenth round's files. That round's renders are set
  aside in `.cache/panos_r19/`, `heroes_r19/`, `exterior_r19/` and `web_r19/`.
- **Picture check** (independent reviewers, read-only): four reviewers, one per part (the
  Bedroom 3 wing; the shared bathroom, the hall and the rooms that see them; entry, foyer and
  living room; the 32 exterior frames), read six views of every re-rendered stop, the four
  stills and every frame, and compared each picture with the live one of the same name by a
  difference map; a second reader per part tried to refute each reported point on crops of
  their own and looked again independently. No fault, and no region that differs from the
  live set without one of the four changes explaining it; the panoramas' means stay within
  4 % of the live ones and the frames' within 0.1 %.
- **One camera after the picture check.** The still `B3` kept the nineteenth round's camera
  and cut the bay's east casement at the frame's left edge (the bay is the room's whole width
  now). Its camera is (14.3, 5.2, 43.2) to (4.061, 3.6, 52.986) at 100 degrees: all three
  windows, the seat from wall to wall, the bed with both nightstands. The exposure bias 0.17
  holds the still at the live one's exposure (+0.04); the metering alone came out 0.17 stop
  darker with more window in the frame.
- **Seen and left**, each a true picture of what is built: from `Y2` the tip of the wing
  roof's south-east eave corner shows as a dark triangle of 27 x 10 px under the east
  shade's hem, and from `Y3` the south-west corner stands in the top of the west casement
  (the roof reaches 1'-0" further; a shade drop of about an inch more would hide the tip);
  in `P3` the moved towel shows edge-on as a dark sliver of 3 x 56 px between the shared
  bath's door leaf and its jamb; the towel bar's north rose stands 1 11/16 in from the open
  leaf's edge; direct sun falls through the taller transom as a wedge on the foyer's west
  wall (`E0`, `GA`, `H1`, `LC`); the lantern's shadow lies across the first two digits of
  the house number in the street still, and from the air the lantern covers the top of the
  "1" in three frames; under the foyer roof's plain eaves the raised walls show as a strip of
  4 to 5 px from the air; the entry slab's street edge passes the bay's corner by 1 1/2 in
  and throws a small shadow into that notch.
- **Site check:** the floor plan and the dollhouse show the bay on its new outline; the
  Dimensions sheet opens with the new plan (the bay's strings, the shower) and the Design
  sheet with the new roof drawing, the four corrected views and the list "Twentieth round".
- **Tests:** 181, all passing, on the published working tree (`tools/web/tests`), the
  release-label test among them.
- **Before the publish** the owner saw a private page: for each of the four changes the
  sheet's excerpt and before / new pairs of the stills, the stops' views, exterior frames and
  the site's two drawings; the list of what was decided where the set is silent (with two
  mock-ups of other finishes for the gable wall); the two builder's notes; what stays. The
  round went live on the owner's yes (2026-12-11).

## How to build and review

```bash
export BLENDER=/path/to/blender           # Blender 5.2 LTS (Cycles, OptiX on RTX)
tools/render/dev_preview.sh <zones> <sweeps> [width] [samples]
#   e.g. tools/render/dev_preview.sh kitchen_dining K0,D0,H2
#   -> tools/render/.cache/dev_kitchen_dining/{K0.png (equirect), K0_sheet.png (4 x 90deg views)}
$BLENDER -b tools/render/.cache/dev_<zone>/scene.blend --python tools/render/top_view.py -- \
    --rect=x0,x1,z0,z1 --out top.png          # orthographic plan check, north up
$BLENDER -b --factory-startup -noaudio --python tools/render/build_scene.py -- --zones all --strict \
    --out tools/render/.cache/house.blend     # the full build; then check_holes.py (README, "Verify")
```

Look at the `_sheet.png` review images after every change; they are the ground truth. Use
`top_view.py` to check layout, clearances and collisions (write `--rect=x0,...` with `=`), and
`whatis.py` to find which object/zone owns a pixel. `review.sh <blend> <sweeps> <out>` renders an
already built scene; every GPU render goes through `gpu.sh` (a lock) so parallel work can't exhaust
GPU memory.

Lighting is balanced at render time (`lighting.apply_balance()`: fixture lamps x0.12, emission x0.4,
sky and sun x2) and every sweep is auto-exposed and auto-white-balanced (then smoothed along the tour
graph in a production run), so a fixture that should read brighter needs a higher built value.
`TG_FLAT_MATERIALS=1` swaps the PBR library for flat colours (fast layout checks);
`ob['tg_grain']=1` turns wood grain 90 degrees on horizontal faces (see `bl/MATERIALS.md`).

## Code contract (`bl/`)

| Module | Owner | Purpose |
|---|---|---|
| `common.py` | core | `Ctx` (scene data, lookups, collections, geometry helpers), `ft2bl`, `place`, `world_bbox_ft` |
| `shell.py` | core | Exact architecture with modern finishes. Builds no furniture or fixtures. |
| `lighting.py` | core (exterior zone may tune the sun/sky constants) | Sky and sun, the sky check (`check_sky()`), window portals, `can()`, `point_light()`, `emitter()` |
| `materials.py` | materials | `get(key)` library. KEYS are a stable contract. |
| `assets.py` | core | CC0 Poly Haven fetch and cache: `model()`, `texture()`, `hdri()`, `write_manifest()` |
| `zones/<zone>.py` | one zone agent each | `build(ctx) -> dict` that adds everything inside its zone (since the nineteenth round most rooms are written in plan feet, several of them after the warp: see "Which plan") |
| `warp.py` | core | Carries the built house from the concept plan onto the architect's plan |
| `revision_spec.py`, `revisions.py`, `laundry.py`, `zones/primary_suite_rooms.py` | core | The owner's changes: numbers (the nineteenth round's in the block `V19_*`, which describes the house as built: the twentieth round changed values in it and added `V20_SHARED_BATH_SHOWER`), geometry after the warp and the order of its steps, the laundry closet's contents, the primary suite's walls and doors |
| `rev19/` (`kit.py`, `north.py`, `great.py`, `south.py`, `foyer.py`) | core | Nineteenth round: the plan work built after the warp, in plan feet. `kit.py` holds the shared helpers (wall copies and reshapes, holes, the door kit, window units, baseboards); each area file has `walls`, `ceilings`, `units`, `baseboards` |
| `roof.py` | core | Nineteenth round: the roof of the architect's set, built after the warp (planes, decks, fascias, soffits, caps, valley flashings, the chimney, the bay's top, the garage gable). Its numbers are plain Python. Twentieth round: the foyer's roof ends in a gable (`ENTRY_RAKE`; the entry's gable wall is `raised_walls()`'s) and the wing's street rake stands `OVH_WING` in front of its gable |
| `garage.py`, `garage_spec.py` | core | Nineteenth round: the garage and the entry recess after the warp (floor 11 in down, step, side door, corners, the recess's cladding); the numbers |
| `skylights.py` | core | The skylights: a well cut through ceiling and roof, lining, curb, frame, glass (four since the nineteenth round) |

Rules:

- **Units.** All `Ctx` helpers take SCENE feet: x runs west→east, y is up, z runs north/garden
  (0) → south/street (~54). `rot` is radians about +Y. The house floor is y=0, flat ceilings
  are at y=8.0 (the foyer's at 10.0), and a camera sits 5.0853 ft above the floor it stands on:
  y 5.0853 in the house, and since the nineteenth round 4.1683 in the garage (floor -0.917),
  4.6683 on the slab of the entry recess (-0.417) and 4.5023 on the rear landing (-0.583).
- **Which plan.** *Since the nineteenth round most of the house is written in plan feet* (the
  list is in "Nineteenth round", "How it is built"): after the warp the primary suite, the
  primary bath, the whole Bedroom 3 bathroom, the foyer, the laundry closet, every wall, door
  and window of `bl/rev19/`, the roof and the garage's floor; with the zones, under a root the
  warp skips, the living room, Bedrooms 2, 3 and 4 with their closets and the shared bath's
  basin corner (since the twentieth round its shower too); and the kitchen, whose files are written in plan feet and carried back onto
  the concept plan before the warp (`kitchen_dining_geo.plan_to_concept`). The paragraphs
  below tell how each of these ways came about; where they name fewer rooms, the list above
  holds. Still on the concept plan: the shell, the dining set, the halls, the rest of the
  shared bath and most of the garage's fit-out.
  Zone modules were all written on the **concept plan** (`data/concept/`); `bl/warp.py`
  carries what is built there onto the architect's plan. Code that runs after the warp (`bl/revisions.py`,
  `bl/laundry.py`, `bedrooms.bed4_closet_faces`) works in new-plan feet. A zone that needs a new-plan
  number converts it back with the inverse of the `relayout` map (see `_rect_centre` in
  `kitchen_dining_dining.py` and `_b4_desk_x` in `bedrooms.py`).
  Since the sixth round two whole rooms are built after the warp, in plan feet: the primary suite
  (`primary_suite.fit_out`, called by `revisions.suite_fit_out`) and the primary bath
  (`baths_primary.build_room`, called by `revisions.primary_bath_fit_out`). Their `build()` /
  `build_primary()` only register the zone before the warp, which is how the revision knows
  that it was asked for; without it the fit-out is skipped. When editing them:
  - a number in the code is a position in the built model: no map, no inverse. Since the ninth
    round it is Option B's sheet number in x, and in z the sheet's number less 0.057 ft (closet,
    nook) or 0.113 ft (bath), because this model's partitions are thinner than the sheet's
    ("Ninth round", "Sheet numbers and build numbers");
  - walls, doors, windows, the linen niche and the skylight come from
    `bl/revision_spec.py` (`SUITE_*`, `BATH_*`, `PRIMARY_BATH_*`; since the nineteenth round
    the names that describe the build are `V19_SUITE_*`, `V19_BATH_*`, `V19_DOORS`,
    `V19_WINDOWS` and `V19_SKYLIGHTS`, and many of the older ones no longer do); read them
    from there and move them there, never as a literal in the zone. `place_sweeps.py` reads the staged leaves
    from the same constants;
  - the warp no longer sees these pieces, so its name rules (fitted or loose) do not apply; the
    bake's name rules do, and the bath marks its wall finishes with `tg_class = 'wall'`;
  - order matters: `suite_rooms` and `primary_bedroom_windows` (the suite's walls, doors and
    bedroom windows), then `bath_window` and `primary_bath_skylight`, which build on those
    walls, then `suite_fit_out` and `primary_bath_fit_out`, all before `floor_gaps` and
    `skirting_trim` (the sixth round's `bath_door` is gone: the bath's door is the suite's;
    since the nineteenth round `primary_bath_skylight` is switched off and the step
    `outside_v19` cuts all four skylights; the whole order is `revisions.steps()`);
  - keep `primary_suite.fit_out`'s audit empty, and check positions on the built model.

  Since the sixteenth round part of a third room is built the same way: the re-arranged pieces
  of the Bedroom 3 bathroom (`baths_suite3.build_room`, called by
  `revisions.bedroom3_bath_fit_out`; numbers `BED3_BATH_*`; its door wall is
  `revisions.bedroom3_bath_door`'s). The room's shower, west wall, window returns and exhaust
  grille are still concept-plan code in `baths.build_suite3` ("Sixteenth round"). *(Since the
  nineteenth round the whole room is built after the warp by `baths_suite3.build_room`, on
  `V19_BED3_BATH_*`; `baths.build_suite3` only makes its collection.)*

  Since the seventh round the living zone is in plan feet too, a third way: `living.build()`
  runs with the other zones before the warp, and every object hangs under the root Empty
  `TG living root` at the SCENE origin. The warp skips objects named `TG ...` and objects with a
  parent, so a new piece must get that parent (the end of `build()` does it for the collection).
  In the kitchen, a zone in concept feet, the refrigerator alone was dimensioned on the plan
  (`kitchen_dining_cabs.PlanFace`; "Seventh round"). Since the nineteenth round the kitchen's
  own files are written in plan feet and `PlanFace` is gone; the bedrooms and the shared
  bath's basin corner hang under roots of their own, like the living room (`TG bedroom 2
  root`, `TG bedroom 3 root`, `TG bedroom 3 closet root`, `TG bedroom 4 root`, `TG shared bath
  root`).
- **Windows.** A window's pane and frame members go into the `openings` collection, the frame in
  `black_aluminum`: `revisions.white_windows` finds them there and makes them white. Since
  the nineteenth round it builds grid bars for two windows only, the rows of
  `revision_spec.V19_WINDOWS` that have `bars` (the kitchen window's two sashes and the
  centre unit of Bedroom 3's bay); until then it gave every window a grid. No zone builds
  window bars of its own (the garage door's lites are the door's), and
  whatever hangs at a window (shade, curtain) stays at least 0.04 ft on the room side of the
  glass: the bars stand 0.03 ft proud of it.
- **Collections.** Put every object in `ctx.coll('zone_<zone>')`, or a child of it.
- **Your files only.** Edit only your own `zones/<zone>.py`, plus any helper files under
  `zones/<zone>_*.py`. If you need a change in a core module, explain it in your final report;
  do not edit core files.
- **Materials.** Use `ctx.mat('<key>')` with keys from `materials.KEYS`. Zone-specific custom
  materials (art canvases, a specific fabric) may be built inside your module; name them
  `Z_<zone>_<name>`. Never use refractive glass (Principled transmission or Glass BSDF) for
  windows or shower screens. Use `materials.thin_glass(...)` (or `ctx.mat('glass_clear')`) so
  sunlight is not lost to caustics.
- **No UVs needed.** Textured library materials use world-space box mapping. Imported Poly Haven
  models keep their own UVs and materials.
- **Models.** Use `assets.model(id, res='2k')` and `ctx.link_asset(path)`, then scale and place.
  Check sizes with `world_bbox_ft()`: real furniture has real dimensions (seat 17–18", table
  29–30", counter 36", bar stool seat 24–26", bed top ≈24"). Hide or remove anything you don't
  use. Run `assets.write_manifest()` at the end. Only Poly Haven (CC0) is allowed as a
  third-party source.
- **Procedural modelling.** Real objects have rounded edges: use `bevel=` on `ctx.box(...)`, and
  subdivision for cushions and soft goods. Nothing floats and nothing intersects: rest on y=0 or
  on the surface below, and sit tight against walls.
- **Lights.** Use `lighting.can(ctx, x, z)` for recessed downlights. Space them about 4–5 ft apart
  in a tidy grid aligned to the room, 2–3 ft from walls. Use `lighting.emitter(...)` for LED
  strips, ring pendants and backlit mirrors, and `lighting.point_light` inside lamp shades.
  Keep interior lights plausible; daylight should still dominate.
- **Performance.** Final renders are 8192×4096 at 192 samples (adaptive), about 3.2 minutes each.
  Prefer instancing (shared mesh data / geometry-nodes instances) for grass, leaves and repeated
  items. Keep each zone under ~2M triangles unless it's a hero element.
- **Camera clearance.** Every sweep needs at least 1.2 ft of clear space around it. The 19 seed
  stops keep the place the data gives them (`NODE_MOVES` in `apply_revisions_web.py`: fourteen
  of them since the nineteenth round, whose walls and furniture stand where some stood), all
  but C0, which the placement puts one step inside the walk-in closet's door; seventeen stops
  are set by hand in `place_sweeps.py` (`PLACED`), with the reason for each place. So no
  furniture may swallow a seed or a placed stop; the other sweeps are placed after the build
  (`place_sweeps.py`), so moving furniture means placing them again (`--keep`) and rendering
  again whatever sees the change. A stop does not stand within 2 ft square in front of the
  face of a leaf that is staged open beside it, where the room leaves such a place.
- **Names matter to the bake.** `bake_web.py` classes objects by collection, `scene_index` and name
  (README, "Web model contract"). A new wall is a copy of an existing wall object.

## Zones

Every zone builds everything inside its regions, using the original scene objects (via
`ctx.find(room=..., role=...)`) as anchors for position and footprint. Original
furniture, decor, fixtures and landscape are **not** imported by the shell; the zone decides
what replaces them.

| Zone module | Regions (`scene_classification` rooms) | Sweeps to review |
|---|---|---|
| `kitchen_dining` | kitchen, dining | K0, K1, K2, K3, K4, K5, D0, D1 (also seen from H2, H4, L2, L3) |
| `living` | living | L0, L1, L2, L3, L4, L6, L7, LA (also seen from D0, D1) |
| `primary_suite` | primary, entry_nook (the vestibule), primary_dressing (the walk-in closet) | P0, P2, P3, P4, P5, S0, C0 (the suite door's leaf on the hall face: T2, H3) |
| `bedrooms` | bed2, bed2_closet, bed3, bed3_bay, bed4, bed4_closet, suite3_wic | B2, X0, X1, B3, Y0, Y1, Y2, Y3, B4, Z0 |
| `baths` | ensuite, shared_bath, suite3_bath | A0, S1 (the primary bath with its linen niche; also seen from S0), A1, A3 |
| `hall_entry_garage` | front_hall, common_hall, garage, porch (inside face of the entry) | E0, H1, GA, LC, H0, H2, H3, H4, T2, G0, G1, G2, G3 |
| `exterior` | everything outside the walls: grounds, garden, the two rear landings (a deck until the nineteenth round), fences, driveway, trees, garage door (both faces), exterior lights, distant context | OP, OD, and every sweep's window views |

The sweep lists are the nineteenth round's 52 stops: `L8`, `L9` and `C3` left the tour, `K5`,
`LA` and `X1` came, `OD` stands on the living room's rear landing and `OP` on the slab of the
entry recess. Bedroom 3's reach-in closet (`suite3_wic`) is reviewed from `B3`, the laundry
closet from `LC`.

Boundaries: living owns the living region north of z=14.5 on the concept plan (z 14.34 as built);
`kitchen_dining` owns the open area from there southward. Halls own circulation only and leave the
room zones alone. Since the nineteenth round the dining set, which is `kitchen_dining`'s,
stands across that line (z 11.6 .. 16.7), between the living room's rug and the island. The
laundry closet
is not a zone's: `bl/revisions.py` and `bl/laundry.py` build it after the warp (collection
`heg_laundry` under `zone_hall_entry_garage`; since the nineteenth round its walls and its one
leaf are `bl/rev19/foyer.py`'s), and `LC` is the sweep to review it from. The primary
suite's walls, doors and bedroom windows, and the primary bath's window, linen niche and
skylight are revisions too (the bath's door is one of the suite's; the skylights, four since
the nineteenth round, are `bl/skylights.py`'s); the
two zones furnish what the revisions leave. Since the nineteenth round the walls, doors and
windows of every other room are built after the warp as well, by `bl/rev19/`, and the roof by
`bl/roof.py`.
