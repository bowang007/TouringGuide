"""Nineteenth round, area NORTH: Bedroom 2 with its closet, the hall and its leg, the shared bathroom.

Built after the warp, in plan feet, on the shell as bl/revisions.apply() finds it when it calls the four functions
below (order and rules: bl/rev19/__init__.py). Numbers: bl/revision_spec.py, V19_ROOMS, V19_WALLS, V19_DOORS,
V19_WINDOWS. Helpers: bl/rev19/kit.py. The items are those of the specification `spec_north.md` (V19-NORTH-nn);
the fit-out of these rooms (furniture, closet rod and shelf, the bath's tile and cabinet, lights, drapes, switch
plates) is the zones' work (bl/zones/bedrooms*.py, baths_shared*.py, hall_entry_garage.py: build_halls), not this
file's.

Each function builds its items in groups that do not depend on one another (the rear wall, Bedroom 2's south wall
with the closet, the shared bath's north wall). A group that finds a piece missing does not stop the other groups:
they are built, and the function then raises with the failed group's message, so the step reads FAILED.

walls(ctx)
    V19-NORTH-01  the rear wall re-cut for W02: hole x 13.866 .. 19.866, y 1.000 .. 7.000. The four shell pieces
                  are put on the new lines (1787 west of the hole, 1788 under it to y 1.0, 1789 over it from 7.0,
                  1796 east of it); the shell's unit (openings 1790 to 1795) goes.
    V19-NORTH-02  Bedroom 2's south wall on the 12'-3" line, z 12.475 .. 12.835, the room's full width: a new
                  piece x 11.668 .. 12.001, shell 1902 (the old header of the entry alcove) over D12, shell 1837
                  as the pier x 14.668 .. 15.751, shell 1838 over D13, shell 1842 from x 21.751. The hall leg
                  x 11.668 .. 14.918, z 12.835 .. 15.110 is open to the hall: nothing stands on the line
                  z 14.750 .. 15.110 west of x 14.918 (shell 1884 starts there).
    V19-NORTH-03  D12's hole in that wall, x 12.001 .. 14.668.
    V19-NORTH-05  D13's hole in that wall, x 15.751 .. 21.751; the old casings 1839 to 1841 and the bedrooms
                  zone's old sliding panels, track and guide (they stood behind the wall) go.
    V19-NORTH-04  the closet's west wall, 5 in, x 14.918 .. 15.335: shell 1843 from z 12.835 to 14.750, where it
                  butts on the hall's north wall 1884, whose west end is the wall's last 0.36 ft.
    V19-NORTH-09  the shared bath's north wall 5 in thick on its hall face, z 20.778 .. 21.195: shell 1845 from
                  where the suite's wall step left its west end (x 10.075) to x 12.418, shell 1846 over D07, shell
                  1850 from x 14.752 to the corner x 15.445 (the notch is closed); the bath's east wall 1852
                  starts on the bath face z 21.195; the old casings 1847 to 1849 go. (West of x 10.075 the stub
                  is the suite's. This step runs AFTER the suite's wall steps.)
    V19-NORTH-14  the hall: its south face is that wall's new face, z 20.778 (5'-8" wide).

ceilings(ctx)
    No item: the flat 8 ft ceilings of these rooms and of the hall leg stay as the shell has them.

units(ctx)
    V19-NORTH-01  W02: two casements over two fixed lites, plain glass, with the house's white stone sill at
                  y 1.0 like every other bedroom window (its nose stands 0.19 ft into the room, z 0.415; the
                  drapes hang in front of it: bl/zones/bedrooms.py, B2_DRAPE).
    V19-NORTH-03  D12: the house's hinged door, 2'-8", hinge west, on the bedroom face, open 90 degrees.
    V19-NORTH-05  D13: two bypass panels 3'-0" inside the wall's thickness, both at the west.
    V19-NORTH-09  D07: the house's hinged door, 2'-4", hinge east, on the bath's tiled face, open 90 degrees, on an
                  oak saddle.

baseboards(ctx)
    V19-NORTH-01  the rear wall's three boards 3936 to 3938 meet on the new jamb lines.
    V19-NORTH-02  runs on the bedroom face of the south wall and on the leg's north side; shell 3947 ends at
                  z 12.475; 3981 starts at z 12.835; 3983 starts at the corner x 14.918; 3982 is the closet's south
                  baseboard from x 15.335.
    V19-NORTH-04  both faces of the closet's west wall, the corner at the leg's mouth; 3954 and 3955 go.
    V19-NORTH-05  the closet side of the south wall; 3952 and 3953 go.
    V19-NORTH-09, V19-NORTH-14  the two hall baseboards 3958 and 3960 on the face z 20.778, ending at D07's
                  liners; the corner x 15.445, where 3965 comes north to meet them; 3959 and 3961 (behind the
                  bath's tile) to the new jambs.
"""
from .. import revision_spec as RS
from . import kit

P = kit.SKIRT_PROUD
CEIL = RS.V19_CEILING

D07, D12, D13 = RS.V19_DOORS['D07'], RS.V19_DOORS['D12'], RS.V19_DOORS['D13']
W02 = RS.V19_WINDOWS['W02']
BED2 = RS.V19_ROOMS['bedroom2']                                 # x 11.668 .. 22.168, z 0.225 .. 12.475
CLOSET_WEST = RS.V19_WALLS['bedroom2_closet_west']['box']       # x 14.918 .. 15.335, z 12.835 .. 15.110
HALL_NORTH = RS.V19_WALLS['hall_north']['box']                  # x 14.918 .. 22.348, z 14.750 .. 15.110
BATH_NORTH = RS.V19_WALLS['shared_bath_north']['box']           # x 10.075 .. 15.445, z 20.778 .. 21.195

WR = kit.Wall('x', *W02['wall'], outside='north')               # the rear wall at Bedroom 2
WS = kit.Wall('x', *D12['wall'])                                # Bedroom 2's south wall (D12, D13)
WH = kit.Wall('x', HALL_NORTH[4], HALL_NORTH[5])                # the hall's north wall = the closet's south wall
WC = kit.Wall('z', CLOSET_WEST[0], CLOSET_WEST[1])              # the closet's west wall, 5 in
WB = kit.Wall('z', BED2['x'][0] - RS.V19_WALL_OLD, BED2['x'][0])    # Bedroom 2's, the leg's and the hall's west wall
W7 = kit.Wall('x', *D07['wall'])                                # the shared bath's north wall, 5 in
WE = kit.Wall('z', RS.V19_ROOMS['shared_bath']['x'][1], BATH_NORTH[1])   # the shared bath's east wall

# The shell's openings this round replaces, as the warp leaves them (the old holes' edges along their walls).
OLD_W02 = (14.399, 19.715)          # the concept's rear window, y 2.5 .. 7.0
OLD_D13 = (17.556, 21.681)          # the closet's old opening, behind whose wall the zone's sliders ran
OLD_D07 = (12.237, 14.588)          # the shared bath's framed opening
BATH_SADDLE = 0.04                  # the oak saddle's top across D07 (the bath's tile lies at 0.028) ...
BATH_LEAF_Y = (0.045, 6.575)        # ... and the leaf over it, as the primary bath's door has them


def _one(pat, coll='shell'):
    obs = kit.find(pat, coll)
    if len(obs) != 1:
        raise RuntimeError(f'{pat!r}: {len(obs)} objects in {coll!r}, expected one')
    return obs[0]


def _box(ob):
    return [round(v, 3) for v in kit.bbox(ob)]


def _groups(*groups):
    """Run each (name, function) group. A group that raises does not stop the others; afterwards the step raises
    with every failed group's message (what the other groups built stands)."""
    out, bad = {}, []
    for name, fn in groups:
        try:
            out[name] = fn()
        except Exception as e:                           # noqa: BLE001 (the message goes on the revisions line)
            bad.append(f'{name}: {type(e).__name__}: {e}')
    if bad:
        raise RuntimeError('; '.join(bad) + f' | built: {sorted(out)}')
    return out


# ------------------------------------------------------------------------------------------------- walls
def _rear_wall(ctx):
    """V19-NORTH-01: the rear wall's four pieces on the lines of W02's hole. The two solids keep their outer ends;
    the piece under the window comes down to the sill, the piece over it starts at the head."""
    (x0, x1), (sill, head) = W02['range'], W02['y']
    out = {'old unit': kit.clear(WR, *OLD_W02, pat=r'^179[0-5] ')}
    kit.reshape(_one(r'^1787 '), x1=x0)
    kit.reshape(_one(r'^1788 '), x0=x0, x1=x1, y0=0.0, y1=sill)
    kit.reshape(_one(r'^1789 '), x0=x0, x1=x1, y0=head, y1=CEIL)
    kit.reshape(_one(r'^1796 '), x0=x1)
    kit.hole(ctx, 'W02', WR)                             # nothing left to cut: it checks the hole and notes it
    out['pieces'] = [(o.name[:4], _box(o)) for o in kit.pieces(WR) if kit.bbox(o)[1] > 11.4 and kit.bbox(o)[0] < 22.4]
    return out


def _south_wall(ctx):
    """V19-NORTH-02 to -05: Bedroom 2's south wall over the room's full width with the holes of D12 and D13, the
    hall leg open to the hall, the closet's west wall on its new line."""
    (a0, a1), (b0, b1), head = D12['cut'], D13['cut'], D12['y'][1]
    z0, z1 = WS.lo, WS.hi
    out = {}
    pier, over13, east = _one(r'^1837 '), _one(r'^1838 '), _one(r'^1842 ')
    kit.reshape(pier, x0=a1, x1=b0, y0=0.0, y1=CEIL, z0=z0, z1=z1)              # the pier between the two doors
    kit.reshape(over13, x0=b0, x1=b1, y0=head, y1=CEIL, z0=z0, z1=z1)
    kit.reshape(east, x0=b1, z0=z0, z1=z1)                                      # its east end stays in the divider
    kit.wall(ctx, 'Bedroom 2 south wall (west of D12)', WS, BED2['x'][0], a0, 0.0, CEIL, like=pier)
    old = kit.find(r'^1902 ', 'shell')                   # the header of the old alcove's mouth, on the hall's line
    if old:                                              # it becomes the wall over D12 and keeps its index
        kit.reshape(old[0], x0=a0, x1=a1, y0=head, y1=CEIL, z0=z0, z1=z1)
        out['over D12'] = old[0].name
    else:
        out['over D12'] = kit.wall(ctx, 'Bedroom 2 south wall (above D12)', WS, a0, a1, head, CEIL, like=pier).name
    kit.reshape(_one(r'^1884 '), x0=WC.lo)               # the hall's north wall starts at the leg's corner
    kit.reshape(_one(r'^1843 '), x0=WC.lo, x1=WC.hi, y0=0.0, y1=CEIL, z0=z1, z1=WH.lo)   # it butts on 1884
    out['old casings'] = kit.clear(WS, *OLD_D13, pat=r'^18(39|40|41) ')
    out['old sliders'] = kit.take_out(kit.find(r'^B2 closet (slider (front|rear|pull)|track|floor guide)$'))
    kit.hole(ctx, 'D12', WS)                             # nothing left to cut: both check their hole and note it
    kit.hole(ctx, 'D13', WS)
    out['pieces'] = [(o.name[:34], _box(o)) for o in kit.pieces(WS)]
    return out


def _bath_wall(ctx):
    """V19-NORTH-09, -14: the shared bath's north wall 5 in thick on its hall face, D07's hole, the corner at
    x 15.445 closed. The wall starts where the suite's wall step left shell 1845's west end."""
    (c0, c1), head = D07['cut'], D07['y'][1]
    n0, n1 = W7.lo, W7.hi
    west, over, east = _one(r'^1845 '), _one(r'^1846 '), _one(r'^1850 ')
    out = {'west end': round(kit.bbox(west)[0], 3)}
    if abs(out['west end'] - BATH_NORTH[0]) > 0.02:
        out['note'] = f'shell 1845 starts at x {out["west end"]}, not {BATH_NORTH[0]}: the suite\'s wall step has not cut it'
    kit.reshape(west, x1=c0, z0=n0, z1=n1)
    kit.reshape(over, x0=c0, x1=c1, y0=head, y1=CEIL, z0=n0, z1=n1)
    kit.reshape(east, x0=c1, x1=BATH_NORTH[1], z0=n0, z1=n1)
    kit.reshape(_one(r'^1852 '), z0=n1)                  # the bath's east wall butts on the north wall's bath face
    out['old casings'] = kit.clear(W7, *OLD_D07, pat=r'^184[789] ')
    kit.hole(ctx, 'D07', W7)                             # nothing left to cut: it checks the hole and notes it
    out['pieces'] = [(o.name[:4], _box(o)) for o in kit.pieces(W7)]
    return out


def walls(ctx):
    """The area's walls and holes (items in the module docstring)."""
    return _groups(('rear wall', lambda: _rear_wall(ctx)), ('south wall', lambda: _south_wall(ctx)),
                   ('bath wall', lambda: _bath_wall(ctx)))


def ceilings(ctx):
    """The area's ceilings: nothing to build. The shell's flat 8 ft slabs run over Bedroom 2, the closet, the hall
    leg, the hall and the shared bath as they did."""
    return {}


# ------------------------------------------------------------------------------------------------- units
def units(ctx):
    """The area's window unit and doors, each in the hole walls() left (the holes are checked, not cut again)."""
    def w02():
        return kit.window(ctx, 'W02', cut=False, wall=WR)       # with the kit's stone sill, as W12 has it

    def d12():
        r = kit.door(ctx, 'D12', name='Bedroom 2 entry', cut=False, wall=WS)
        return {'staged': r['staged']}

    def d13():
        return kit.door(ctx, 'D13', name='Bedroom 2 closet', cut=False, wall=WS)['panels']

    def d07():
        r = kit.door(ctx, 'D07', name='Shared bath', cut=False, wall=W7, saddle=BATH_SADDLE, leaf_y=BATH_LEAF_Y)
        return {'staged': r['staged'], 'leaf': r['leaf']}
    return _groups(('W02', w02), ('D12', d12), ('D13', d13), ('D07', d07))


# -------------------------------------------------------------------------------------------- baseboards
def _names(obs):
    return [(o.name, _box(o)) for o in obs]


def _rear_boards(ctx):
    """V19-NORTH-01: the sill is above the baseboard, so the run goes through under the window; its three boards
    meet on the new jamb lines."""
    x0, x1 = W02['range']
    a, b, c = _one(r'^3936 '), _one(r'^3937 '), _one(r'^3938 ')
    kit.reshape(a, x1=x0)
    kit.reshape(b, x0=x0, x1=x1)
    kit.reshape(c, x0=x1)
    return _names((a, b, c))


def _south_boards(ctx):
    """V19-NORTH-02, -04, -05: Bedroom 2's south wall (both faces), the hall leg's three sides, the closet's west
    and south sides, the corner at the leg's mouth."""
    xw, xe = BED2['x']
    out = {}
    # the bedroom face and the face toward the leg and the closet: the old stubs beside the closet's old opening go
    out['strip'] = [kit.strip_baseboard(WS, f, xw, kit.bbox(_one(r'^1842 '))[1]) for f in ('north', 'south')]
    out['bedroom face'] = _names(kit.baseboard(ctx, 'Bedroom 2 south wall', WS, 'north', xw + P, xe - P))
    out['leg north'] = _names(kit.baseboard(ctx, 'Hall leg north side', WS, 'south', xw + P, WC.lo))
    out['closet north'] = _names(kit.baseboard(ctx, 'Bedroom 2 closet north side', WS, 'south', WC.hi + P, xe - P))
    # the west wall: its board ends at the bedroom's corner and starts again in the leg
    out['west wall'] = kit.strip_baseboard(WB, 'east', WS.lo, WS.hi)
    # the closet's west wall: the boards of the wall's old place go; the leg's east side runs on over the end of
    # the hall's north wall to the leg's mouth, where a block turns the corner to the hall's board
    out['old closet west'] = kit.take_out(kit.find(r'^395[45] ', 'shell'))
    out['leg east'] = _names(kit.baseboard(ctx, 'Hall leg east side', WC, 'west', WS.hi + P, WH.hi, gaps=None))
    out['closet west'] = _names(kit.baseboard(ctx, 'Bedroom 2 closet west side', WC, 'east', WS.hi, WH.lo - P))
    # the hall's north wall: its hall board starts at the leg's corner, its closet board at the closet's corner;
    # each is closed up to the next board of its run (the shell left 0.04 ft between them)
    out['hall face'] = kit.strip_baseboard(WH, 'south', xw + P, WC.lo)
    out['closet face'] = kit.strip_baseboard(WH, 'north', xw + P, WC.hi)
    hall, hall_next = _one(r'^3983 '), _one(r'^3957 ')
    kit.reshape(hall, x1=kit.bbox(hall_next)[0])
    clo, clo_next = _one(r'^3982 '), _one(r'^3956 ')
    kit.reshape(clo, x1=kit.bbox(clo_next)[0])
    hb = kit.bbox(hall)
    out['corner'] = _names([kit.board(ctx, 'Hall leg corner', WC.lo - P, WC.lo, WH.hi, hb[5], block=True)])
    out['3983'], out['3982'] = _box(hall), _box(clo)
    return out


def _bath_boards(ctx):
    """V19-NORTH-09, -14: the hall's two boards on the wall's new face, ending at D07's liners; the corner at
    x 15.445; the two boards behind the bath's tile to the new jambs."""
    (c0, c1), xw = D07['cut'], RS.V19_ROOMS['hall']['x'][0]
    z0, z1 = W7.lo - P, W7.lo + kit.SKIRT_SUNK

    def run(pat, name, x0, x1):                          # the shell's board on its new place (a new one without it)
        old = kit.find(pat, 'shell')
        if old:
            return kit.reshape(old[0], x0=x0, x1=x1, z0=z0, z1=z1)
        return kit.board(ctx, name, x0, x1, z0, z1)
    west = run(r'^3958 ', 'Hall south wall, west of D07', xw + P, c0 - kit.LINER)   # west wall's board to the liner
    east = run(r'^3960 ', 'Hall south wall, east of D07', c1 + kit.LINER, WE.hi)    # the liner to the corner
    side = _one(r'^3965 ')                               # the east wall's board on its hall face: north to the corner,
    kit.reshape(side, z0=z1)                             # where a block joins it to the hall's run
    sb = kit.bbox(side)
    out = {'hall': _names((west, east)), '3965': _box(side),
           'corner': _names([kit.board(ctx, 'Shared bath north-east corner', WE.hi, sb[1], z0, z1, block=True)])}
    bw, be = _one(r'^3959 '), _one(r'^3961 ')            # the bath side, behind the tile: to the new jambs
    kit.reshape(bw, x1=c0 - kit.LINER)
    kit.reshape(be, x0=c1 + kit.LINER)
    inner = _one(r'^3964 ')                              # the east wall's board on its bath face (behind the tile)
    kit.reshape(inner, z0=W7.hi)                         # starts where that wall now starts
    out['bath side'] = _names((bw, be, inner))
    return out


def baseboards(ctx):
    """Baseboards on the faces this area built, moved or cut (items in the module docstring)."""
    return _groups(('rear wall', lambda: _rear_boards(ctx)), ('south wall', lambda: _south_boards(ctx)),
                   ('bath wall', lambda: _bath_boards(ctx)))
