"""Nineteenth round (sizes/latestDesign.pdf): the plan work that is built AFTER the warp, in plan feet.

The architect's set of 08 DEC 2026 is the authority for everything it draws (DESIGN_V19, Part 0). The room lines
that move whole rooms are in relayout.py's maps (the south-west wing's chain, the entry wall). Everything else of
the plan is built here, on the warped shell: walls as copies of walls, holes, ceilings, doors, window units,
baseboards. Numbers: bl/revision_spec.py, the block "nineteenth round" (every name starts with V19_).

Files
  kit.py     the shared helpers: wall copies and reshapes, holes, the door kit, window units, baseboards
  north.py   Bedroom 2 with its closet, the hall and its leg, the shared bath          (items V19-NORTH-..)
  great.py   living room, dining area, kitchen                                        (items V19-GREAT-..)
  south.py   Bedroom 4, the Bedroom 3 bath, both closets, Bedroom 3 with its bay: everything of the wing
             west of its east wall (x < 15.085), without the laundry closet           (items V19-SOUTH-..)
  foyer.py   the foyer, the wing's east wall x 15.085 .. 15.445 with D03, D04, D17 (both faces), the laundry
             closet's walls, the entry wall with D01 / W24 / W17, the foyer / garage wall with D02, the
             foyer's 10 ft ceiling and raised walls                                   (the other V19-SOUTH-..)
The primary suite is built by its own steps of bl/revisions.py (suite_rooms and the others) and the outside by
bl/revisions.outside_v19 (bl/roof.py, bl/skylights.py): neither has a file here.

Each area file has the same four functions. bl/revisions.apply() calls them in this fixed order, each call in its
own try / except with the module imported inside it, so that one area's unfinished code never stops another
area's build:

  walls(ctx)        the area's walls and every hole in them (door cuts, window openings)
  ceilings(ctx)     the area's ceilings that are not the shell's flat 8 ft slab
  units(ctx)        the doors and the window units that stand in the holes
  baseboards(ctx)   baseboards on every wall face the area built, moved or cut

  repairs that still hold > the suite's wall steps > walls (north, great, south, foyer) > ceilings (same order) >
  units (same order) > outside_v19 (roof, four skylights) > the fit-out steps > baseboards (same order) >
  floor_gaps > skirting_trim > white_windows

(The suite's wall steps come first because they read the shell as the warp leaves it; an area's walls() therefore
finds the shell after them: the shared bath's north wall 1845 from x 10.075, the header 1902 from x 11.668.)

A function returns a dict for the build log's `revisions:` line. {'todo': True} says that it builds nothing yet;
a function with nothing to build returns {}. It raises when a piece is not where it expects it: that shows as
FAILED on the line and the build goes on. Raise an ordinary error (RuntimeError, ValueError); never call
sys.exit() or raise SystemExit in an area file.

Rules for everything built here (DESIGN_V19 Part 6, section 8.6):
  * plan feet: x west to east, y up, z north to south; a number in the code is the number in the built model;
  * scene indices are stable: a new wall is a copy of an existing wall (kit / revisions._like), so that it bakes as
    a wall; nothing is inserted into or deleted from the concept scene's object list;
  * a piece put into the `openings` collection stays below 7 ft or carries "ceiling" in its name, and a frame member
    carries the frames' material: bl/revisions.white_windows, which runs last, makes every frame white and builds
    the house's only grid bars (W08's two sashes, the bay's centre pane) from revision_spec.V19_WINDOWS;
  * a pane has its own transform (origin at its centre): lighting.add_window_portals makes its light portal there.
"""

AREAS = ('north', 'great', 'south', 'foyer')                 # the area files, in the order their steps run
PARTS = ('walls', 'ceilings', 'units', 'baseboards')         # the four functions of each area file
