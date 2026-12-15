"""Build a separate design study from the December 9 house. Coordinates in plan feet."""
import json
import math
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bl.common import Ctx, ft2bl
from bl.rev19.kit import bbox, reshape
from bl.zones import bedrooms_furniture as furniture, bedrooms_kit as bedroom
from bl.zones.bedrooms_kit import Frame

objects = bpy.data.objects


def group(*prefixes):
    result = [ob for ob in objects if ob.name.startswith(prefixes)]
    if not result:
        raise ValueError(f'Missing study components: {prefixes}')
    return result


def piece(index):
    ob, = group(f'{index:04d} ')
    return ob


def move(parts, x=0, y=0, z=0):
    # In this model all selected parts are unparented or directly under a plan-space root.
    for ob in parts:
        ob.location += ft2bl(x, y, z)


def drop(parts):
    for ob in parts:
        objects.remove(ob, do_unlink=True)


def shared_bath(ctx):
    # Shift the partition and the complete D07 assembly. Extend the side walls, base,
    # tile and floor up to their new junctions instead of scaling the entire room.
    dz = -6 / 12
    move([piece(i) for i in (1845, 1846, 1850, 3958, 3959, 3960, 3961)], z=dz)
    move(group('Shared bath door ', 'Plinth block — Shared bath north-east', 'A1 tile north',
               'A1 vanity ', 'A1 mirror ', 'A1 hand towel', 'A1 faucet ', 'A1 soap'), z=dz)
    move(group('Primary bath east wall north extension',
               'Painted skirting — Primary bath east wall north extension'), z=dz)
    for ob in [piece(i) for i in (1765, 1851, 1852, 3962, 3963, 3964, 3965)] + group(
            'A1 tile east ', 'A1 tile west ', 'A0 tile east stone', 'A0 wall beam'):
        reshape(ob, z0=bbox(ob)[4] + dz)
    for ob in [piece(3154), piece(3995)] + group('Primary bath linen niche head',
            'Primary ensuite porcelain floor — linen niche', 'A0 linen cabinet plinth', 'A0 linen cabinet reveal'):
        reshape(ob, z1=bbox(ob)[5] + dz)
    # The linen return shares this wall. Replace its two 11-inch fronts with one 16-inch front.
    move(group('A0 stone end stop'), z=dz)
    front = objects['A0 linen cabinet door N']
    reshape(front, z1=bbox(objects['A0 linen cabinet door S'])[5] + dz)
    front.name = 'A0 linen cabinet door'
    drop([objects['A0 linen cabinet door S']])
    bpy.context.view_layer.update()

    # Center on the two finished edges. Keep the flush controls, niche and light together.
    start = bbox(objects['A1 vanity top'])[5]
    end = bbox(objects['A1 glass panel'])[4]
    center = (start + end) / 2
    move(group('A1 WC ', 'A1 flush plate'), z=center - sum(bbox(objects['A1 WC pan'])[4:]) / 2)
    niche = center - sum(bbox(objects['A1 niche shelf'])[4:]) / 2
    move(group('A1 niche ', 'A1 tile niche ', 'A1 wood tile chase 1', 'A1 wood tile chase 2'), z=niche)
    for n, a, b in [(0, dz, niche), (3, niche, 0)]:
        part = objects[f'A1 wood tile chase {n}']
        reshape(part, z0=bbox(part)[4] + a, z1=bbox(part)[5] + b)
    for part in group('A1 cove '):
        reshape(part, z0=bbox(part)[4] + dz)
    # Mount the paper holder on the carrier instead of projecting
    # the roll from the end of the vanity into the newly freed space.
    drop(group('A1 paper '))
    coll = 'zone_baths_shared'
    nickel = objects['A1 faucet spout'].active_material
    ctx.box('A1 paper recess trim', 10.465, 10.477, 1.60, 2.24, 22.706, 23.316, nickel, coll, 0.01)
    ctx.box('A1 paper recess', 10.477, 10.479, 1.64, 2.2, 22.746, 23.276, 'paint_black', coll)
    ctx.cylinder('A1 paper roll', (10.66, 1.94, 23.011), 0.182, 0.40, 'paint_trim', coll, axis='Z')
    # Second slot at the walk-in opening. This is a visible grate only.
    ctx.box('A1 entrance drain', 12.574, 14.996, .042, .046, 25.38, 25.50, nickel, coll)
    ctx.box('A1 entrance drain slot', 12.595, 14.975, .046, .047, 25.414, 25.466, 'paint_black', coll)


def pocket(ctx):
    # D09 slides north within the existing wall line. Split the wall and liner
    # around the door, keep the head and south jamb, relocate the suite switch.
    drop(group('Primary suite entry door '))
    move(group('ps switch '), z=18.33 - 14.928)
    for ob, x1, name in ((piece(3153), 11.668, 'D09 pocket hall wall'),
                         (objects['Primary suite entry jamb N'], 11.703, 'D09 pocket hall jamb')):
        side = ob.copy()
        ob.users_collection[0].objects.link(side)
        side.name = name
        reshape(ob, x1=11.407)
        reshape(side, x0=11.569, x1=x1)

    def box(name, x0, x1, y0, y1, z0, z1, mat):
        ob = ctx.box('D09 ' + name, x0, x1, y0, y1, z0, z1, mat, 'openings', .003)
        ob['tg_class'] = 'wall'
        return ob

    box('pocket header', 11.407, 11.569, 6.585, 8, 12.655, 15.428, 'paint_trim')
    box('pocket track', 11.413, 11.563, 6.52, 6.59, 12.662, 18.061, 'black_metal')
    box('pocket door', 11.431, 11.545, .034, 6.51, 12.787, 15.454, 'white_oak_veneer')
    box('edge pull plate', 11.448, 11.528, 2.81, 3.19, 15.454, 15.46, 'black_metal')
    box('edge pull', 11.466, 11.51, 2.86, 3.14, 15.46, 15.465, 'stainless')


def gathering():
    ends = [ob for ob in group('kd dining chair ') if ob.name.endswith((' #6', ' #7'))]
    drop(ends)
    move([objects['living tree'], objects['living planter']], x=37.34 - 23.7, z=13.4 - 11.1)
    move([objects['living coffee table']], x=-8 / 12)


def office(ctx, mat):
    # Use a side chair without elevated arms so it can slide under the apron.
    drop([o for o in group('B4 desk ', 'B4 chair ', 'B4 rug')
          if not o.name.startswith(('B4 desk lamp', 'B4 desk books'))])
    kit = bedroom.Kit(ctx).use('bed4')
    x, z = 5.475, 28.722
    furniture.desk(kit, mat, Frame(x, z), 'B4 writing desk', 5, 20/12, 2.48, 'sled')
    furniture.side_chair(kit, mat, Frame(x, z + 1.35, math.pi), 'B4 side chair', mat['linen_sage'])
    move(group('B4 desk lamp'), x=x - 1.91 - 4.557, z=z + .57 - 34.146)
    move(group('B4 desk books'), x=x + 1.77 - 9.177, z=z + .54 - 34.086)
    move(group('Z_bedrooms potted_plant_04'), x=x + 1.20 - 7.357, z=z + 1.33 - 34.166)
    move(group('B4 pendant ', 'B4 globe lamp'), x=x - 6.957, z=32.35 - 33.246)
    # Set the frame tight to the wall above the baseboard. The single mattress lifts
    # off a pair of drawer bases. Use the house's oak, sage linen and warm ivory.
    z_back, depth = 36.222, 40/12
    fr = Frame(x, z_back, math.pi)
    oak = 'white_oak_veneer'
    kit.box('Daybed plinth', fr, (0, .12, depth/2), (6.1, .24, depth-.49), 'paint_black', .018)
    kit.box('Daybed case', fr, (0, .55, depth/2), (6.42, .66, depth-.20), oak, .015)
    for dx in (-1.60, 1.60):
        kit.box('Daybed drawer', fr, (dx, .51, depth-.07), (3.18, .57, .06), oak, .012)
        kit.box('Daybed finger pull', fr, (dx, .74, depth-.034), (.52, .042, .018), 'black_metal', .006)
    kit.box('Daybed platform', fr, (0, .9, depth/2), (6.5, .14, depth), oak, .025)
    kit.soft('Daybed mattress', fr, (0, 1.26, depth/2), (6.25, .62, 38/12),
             mat['linen_ivory'], .105, 4, 1, wrinkle=.005)
    kit.soft('Daybed cover', fr, (0, 1.57, depth/2), (6.29, .085, 3.202),
             mat['linen_oat'], .042, 3, 1, wrinkle=.006)
    kit.box('Daybed head rail', fr, (0, 1.86, .047), (6.5, 1.8, .09), oak, .025)
    support = furniture.PillowStack([(1, 2.76, .092)])
    for offset, w, h, t, key, angle in [
        (-2.05, 2.08, 1.63, .61, 'boucle_oat', 73),
        (0, 2.08, 1.63, .61, 'boucle_oat', 73),
        (2.05, 2.08, 1.63, .61, 'boucle_oat', 73),
        (-2.19, 1.48, 1.37, .58, 'linen_sage', 67),
        (1.92, 1.89, 1.04, .53, 'velvet_ochre', 63),
    ]:
        tilt = math.radians(angle)
        yc, zc, profile = support.place(w, h, t, tilt, .07, 1.61)
        ob = kit.pillow('Daybed cushion', fr, (offset, yc, zc), w, h, t, mat[key], tilt=tilt)
        yc += furniture.settle([ob], 1.61)
        if offset == 2.05:
            support.add(profile, yc, zc)
    furniture.framed_print(kit, fr, 'Daybed landscape', 3.35, 1.6,
                           bedroom.art_fields(1120, 540, 7), .22, 5.30)
    # Compact laptop parked centrally between the lamp and the books.
    kit.box('Laptop base', Frame(x, z), (0, 2.502, .91), (1.02, .044, .70), 'stainless', .014)
    kit.box('Laptop lid', Frame(x, z), (0, 2.534, .91), (1.02, .02, .70), 'stainless', .008)


def bay(ctx, mat):
    # Reverse all three inset shades. The fabric stays on each sash's local plane.
    for panel in 'wce':
        key = f'B3 bay shade {panel} '
        reshape(objects[key + 'cassette'], y0=2.09, y1=2.23)
        reshape(objects[key + 'fabric'], y0=2.23, y1=4.52)
        reshape(objects[key + 'hem bar'], y0=4.52, y1=4.59)

    # Soft pad under the center light, leaving the canted oak ends open.
    kit = bedroom.Kit(ctx).use('bed3_bay')
    fr = Frame(7.655, 53.34, math.pi)
    kit.soft('Bay seat pad', fr, (0, 1.59, .636), (5.96, .18, 1.26),
             mat['linen_sage'], .068, 4, 1, wrinkle=.003)
    for dx, key in ((-2.40, 'boucle'), (2.4, 'knit_oat')):
        ob = kit.pillow('Bay end pillow', fr, (dx, 2.2, .38), 1.18, 1.16, .44,
                        mat[key], tilt=math.radians(68))
        furniture.settle([ob], 1.68)


def checks():
    bpy.context.view_layer.update()
    def box(name):
        return bbox(objects[name])
    def mid(name):
        return sum(box(name)[4:])/2
    wc = mid('A1 WC pan')
    assert abs(mid('A1 flush plate') - wc) < .001
    assert not any(o.name.startswith('Primary suite entry door ') for o in objects)
    assert sum(o.name.startswith('kd dining chair cushion #') for o in objects) == 6
    assert box('Daybed platform')[1] < 9.627   # west edge of D16
    assert box('B4 side chair back rail')[4] > box('B4 writing desk top')[5]
    assert box('ps switch plate')[5] < 18.535
    assert box('D09 pocket door')[5] <= box('Primary suite entry jamb N')[5]
    assert all(box('B3 bay shade ' + key + ' hem bar')[3] < 4.6 for key in 'wce')
    assert box('D09 pocket door')[4] > bbox(piece(1883))[5]
    assert bbox(piece(3153))[1] < box('D09 pocket door')[0] < box('D09 pocket door')[1] < box('D09 pocket hall wall')[0]
    assert box('ps switch plate')[4] > box('Primary suite entry jamb S')[5]
    assert abs(box('A1 tile north 0')[5] - box('A1 vanity top')[4]) < .001
    assert abs(box('A1 vanity top')[5] - box('A1 wood tile chase 0')[4]) < .001
    assert box('A1 wood tile chase 3')[5] < box('A1 glass panel')[4]
    assert box('Shared bath door leaf')[5] < box('A1 towel bar bar')[4]
    assert box('A0 linen cabinet door')[5] < box('A0 stone end stop')[4]
    assert box('A0 linen cabinet reveal')[5] <= bbox(piece(1845))[4] + .001
    assert box('living planter body')[0] > box('kd dining table top')[1] + 3
    assert box('pachira_aquatica_01_leaves_d')[1] < 38.862
    # Measure from mesh faces. Keep the study annotations tied to this version of the model.
    measures = {
        'toilet center to vanity': (wc - box('A1 vanity top')[5], 16.5),
        'toilet center to screen': (box('A1 glass panel')[4] - wc, 16.5),
        'hall at bath': (bbox(piece(1846))[4] - bbox(piece(1884))[5], 62),
        'linen cabinet front': (box('A0 linen cabinet door')[5] - box('A0 linen cabinet door')[4], 16),
        'primary bath between jambs': (box('Primary bath door jamb E')[0] - box('Primary bath door jamb W')[1], 29.3),
        'dining table to wall': (box('kd dining table top')[0] - bbox(piece(1835))[1], 44),
        'sofa to coffee table': (box('sofa seat cushion')[0] - box('coffee table top')[1], 17.1),
        'chair to daybed': (box('Daybed platform')[4] - box('B4 side chair seat')[5], 26.4),
        'desk to daybed': (box('Daybed platform')[4] - box('B4 writing desk top')[5], 30),
    }
    inches = {k: round(length * 12, 2) for k, (length, _) in measures.items()}
    for key, (length, target) in measures.items():
        if abs(length * 12 - target) > .21:
            raise ValueError(f'{key}: expected about {target} in, measured {inches[key]} in')
    return inches


def check_original():
    # A changed baseline invalidates the matched pairs and room measurements.
    def box(name):
        return bbox(objects[name])

    wc = sum(box('A1 WC pan')[4:]) / 2
    spans = [
        (box('A1 glass panel')[4] - wc, 11.77),
        (wc - box('A1 vanity top')[5], 15.26),
        (box('Primary suite entry door leaf (open)')[0] - box('Primary bath door jamb W')[1], 21.40),
        (box('kd dining chair back post #6')[0] - bbox(piece(1835))[1], 34.64),
        (box('sofa seat cushion')[0] - box('coffee table top')[1], 9.11),
        (bbox(piece(1846))[4] - bbox(piece(1884))[5], 68.02),
    ]
    if not all(abs(length * 12 - expected) < .05 for length, expected in spans):
        raise ValueError('The input no longer matches the December 9 study baseline')


def main():
    out = Path(sys.argv[sys.argv.index('--') + 1]).resolve()
    if out == Path(bpy.data.filepath).resolve() or out.suffix != '.blend':
        raise ValueError('Pass a separate .blend output path after --')
    check_original()
    ctx = Ctx()
    shared_bath(ctx)
    pocket(ctx)
    gathering()
    mat = furniture.mats()
    office(ctx, mat)
    bay(ctx, mat)
    inches = checks()
    print('Study dimensions (inches)', inches)
    out.parent.mkdir(exist_ok=True, parents=True)
    out.with_suffix('.json').write_text(json.dumps(inches, indent=2) + '\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=False)


if __name__ == "__main__":
    main()
