"""Separate primary bath study. Start with the saved six-room option. All plan units in feet."""
import json
import math
from pathlib import Path
import sys
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from bl.common import Ctx, ft2bl
from bl.rev19.kit import bbox, reshape
from bl.zones import baths_primary_mats as M, baths_primary_kit as Q
from bl.zones import bedrooms_furniture as furniture, bedrooms_kit as decor

objects = bpy.data.objects
ctx = Ctx()
C = 'zone_baths_primary'
GX, GZ = 4.225, 24.362  # glass centerlines, 4' off the west and south walls
SEP = 26.91              # first exposed edge of the short return
FL = .028


def take(*names):
    parts = [ob for ob in objects if ob.name.startswith(names)]
    if not parts:
        raise KeyError(names)
    return parts


def remove(*names):
    for ob in take(*names):
        objects.remove(ob, do_unlink=True)


def box(name, x0, x1, y0, y1, z0, z1, mat, bevel=.004, cls='wall'):
    coll = 'shell' if name.startswith(('D08 sleeve', 'D08 header')) else (
        'openings' if name.startswith('D08 ') else C)
    ob = ctx.box(name, x0, x1, y0, y1, z0, z1, mat, coll, bevel)
    ob['tg_class'] = cls
    return ob


def bounds(name):
    return bbox(objects[name])


def location(parts, dx=0, dz=0):
    for ob in parts:
        ob.location += ft2bl(dx, 0, dz)


def entry():
    # D08 slides west behind the WC, into a different wall from D09. Leave the room's
    # existing head, saddle, east receiving jamb and full width between jambs intact.
    remove('Primary bath door hinge', 'Primary bath door leaf', 'Primary bath door latch',
           'Primary bath door lever', 'Primary bath door stop', 'Primary bath door strike', 'A0 switch ')
    wall, = take('1885 ')
    reshape(wall, x1=4.24)
    west = objects['Primary bath door jamb W']
    reshape(west, z1=18.671)
    trim, plaster = 'paint_trim', 'paint_wall'
    box('D08 split jamb bath side', 6.826, 6.886, 0, 6.59, 18.859, 19.03, trim)
    box('D08 sleeve closet', 4.24, 6.856, 0, 8, 18.585, 18.671, plaster, 0)
    box('D08 sleeve bath', 4.24, 6.856, 0, 8, 18.859, 18.945, plaster, 0)
    box('D08 header', 4.24, 6.856, 6.59, 8, 18.671, 18.859, trim, 0)
    box('D08 rail', 4.292, 9.32, 6.519, 6.59, 18.69, 18.84, 'black_metal')
    box('D08 sliding oak door', 4.36, 6.86, .061, 6.51, 18.706, 18.824, 'white_oak_veneer')
    box('D08 recessed pull plate', 6.86, 6.875, 2.81, 3.19, 18.727, 18.803, M.nickel())
    box('D08 finger recess', 6.875, 6.878, 2.86, 3.14, 18.741, 18.789, 'black_metal', .001)
    # A short, solid return keeps the view from the vestibule off the tank. The toilet
    # stays in its original position. The switches now face the entry on the return.
    oak = 'white_oak_veneer'
    box('A0 privacy fin', 6.30, 6.409, FL, 8, 19.011, 19.945, oak, .01)
    box('A0 privacy fin wall end', 6.30, 6.409, .5, 8, 18.945, 19.025, oak)
    for i in range(13):
        z = 18.99 + .074 * i
        box('A0 privacy rib', 6.408, 6.439, .07, 7.985, z, z+.059, oak, .011)
    box('A0 privacy end cap', 6.296, 6.439, FL, 8, 19.919, 19.96, oak, .012)
    box('A0 privacy switch plate', 6.439, 6.453, 4, 4.38, 19.255, 19.635, M.bronze())
    for z in (19.358, 19.512):
        box('A0 privacy switch rocker', 6.453, 6.471, 4.067, 4.313, z-.052, z+.052, M.nickel())
    # Add a small matching pull on the uninterrupted linen front.
    box('A0 linen cabinet pull', 9.631, 9.725, 2.70, 3.55, 19.126, 19.151, M.bronze())


def wet_area():
    remove('A0 shower glass ', 'A0 shower hinge', 'A0 shower door ', 'A0 shower corner clamp',
           'A0 shower channel ', 'A0 shower threshold ', 'A0 bath mat')
    # The tub, its window, shower valve, overhead head, niche, fan, light and point drain
    # stay put. The new fixed panels meet neither each other nor a swinging leaf.
    ni = M.nickel()
    glass = Q.glass_panel
    glass(ctx, C, 'A0 shower glass tub', (.32, GZ), (GX, GZ), .065, 6.71)
    glass(ctx, C, 'A0 shower glass return', (GX, SEP), (GX, 28.282), .065, 6.71)
    Q.u_channel(ctx, C, 'A0 shower channel tub', (.293, GZ), (GX, GZ), .03, h=.052)
    Q.u_channel(ctx, C, 'A0 shower channel return', (GX, SEP), (GX, 28.285), .03, h=.052)
    box('A0 tub screen wall shoe', .29, .349, FL, 6.713, GZ-.037, GZ+.037, ni)
    box('A0 return wall shoe', GX-.037, GX+.037, FL, 6.713, 28.237, 28.296, ni)
    # Polished top caps and a slim ceiling stay distinguish the two edges from the opening.
    box('A0 tub screen cap', .316, GX, 6.69, 6.728, GZ-.023, GZ+.023, ni, .005, 'decor_high')
    box('A0 return cap', GX-.023, GX+.023, 6.69, 6.728, SEP, 28.268, ni, .005, 'decor_high')
    for y, r, height in ((7.357, .023, 1.286), (7.977, .069, .046), (6.735, .046, .055)):
        ctx.cylinder('A0 shower stay', (GX-.165, y, GZ), r, height, ni, C)
    # Shower floor and 30-inch flush entry. The floor surface is schematic. A real
    # installation needs a recess, falls and continuous waterproofing detailed in section.
    reshape(objects['A0 shower floor'], x1=GX, z0=GZ, y1=.032)
    reshape(objects['A0 shower drain'], y1=.034)
    for ob in take('A0 shower drain '):
        ob.location += ft2bl(0, -.009, 0)
    box('A0 entry linear drain', GX-.12, GX+.006, FL, .033, 24.419, SEP-.01, ni, .001, 'base')
    box('A0 entry drain slot', GX-.08, GX-.037, .033, .034, 24.445, SEP-.038, 'paint_black', .0003, 'base')
    reshape(objects['A0 tile shower south 0'], x1=GX+.12)
    reshape(objects['A0 tile base south 0'], x0=GX+.132)
    location([objects['A0 tile shower edge trim']], dx=1)
    # Ivory, slim vertical porcelain on the wet wall. The existing vanity wall retains
    # its stone, paired oak mirrors and lights. Nickel hardware repeats at the shower.
    glazes = [M.flat('porcelain'+str(i), color, .28) for i, color in enumerate(
              ('#f1ede4', '#eeeae1', '#f6f3e9', '#f4f0e7', '#eee9e0'))]
    for row in range(6):
        for col in range(21):
            left = .29 + col * (GX+.119-.29)/21
            y = .03 + row * 7.97/6
            box('A0 ivory tile', left+.0035, left+(GX+.119-.29)/21-.0035,
                y+.004, y+7.97/6-.004, 28.275, 28.298, glazes[(row*7 + col*3 + col*row*2)%5], .004)
    # A single flat weave mat at the sinks keeps the entry free. Move both towels
    # clear of the screen and retain a robe hook on the dry side.
    location(take('A0 rail towel ', 'A0 towel rail '), dx=.46)
    remove('A0 robe hook 0')
    # Use a lighter warm limestone tone with the original joints and clouding.
    slab, = take('1764 ')
    mat = slab.active_material.copy()
    mat.name = 'A0 warm limestone porcelain'
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    for n in list(nodes):
        if n.type == 'BSDF_PRINCIPLED':
            color = n.inputs['Base Color']
            if color.links:
                source = color.links[0].from_socket
                tint = nodes.new('ShaderNodeVectorMath')
                tint.operation = 'SCALE'
                tint.inputs['Scale'].default_value = 1.86
                links.new(source, tint.inputs[0])
                links.new(tint.outputs[0], color)
    slab.active_material = mat


def accents():
    # The caddy lifts off. It bridges the two lips near the end away from the filler.
    oak = 'white_oak_veneer'
    for i in range(4):
        z = 20.192 + i*.167
        box('A0 bath caddy slat', .421, 3.024, 1.93, 1.999, z, z+.153, oak, .01, 'furniture')
    for x in (.59, 2.86):
        box('A0 bath caddy foot', x-.083, x+.083, 1.913, 1.935, 20.201, 20.83,
            M.flat('caddy pad', '#82705b'), .003, 'furniture')
    Q.bottle(ctx, C, 'A0 bath oil', .914, 2, 20.54, .104, .495, M.flat('amber', '#3a1c08'), stopper=M.nickel())
    Q.bottle(ctx, C, 'A0 bath salts', 1.201, 2, 20.432, .134, .296,
             M.flat('stoneware', '#d9d2c2'), neck=.88, stopper=M.oak())
    for original in take('A0 hand towel '):
        duplicate = original.copy()
        original.users_collection[0].objects.link(duplicate)
        duplicate.name = 'A0 caddy washcloth'
        duplicate.location += ft2bl(2.24-8.703, 2-2.83, 20.519-25.57)
    # A quiet landscape over the dry towel rail. It shares the house's art palette.
    kit = decor.Kit(ctx, root=C)
    furniture.framed_print(kit, decor.Frame(6.04, 28.359, math.pi), 'A0 meadow', 1.76, 1.17,
                           decor.art_fields(900,600,27), .177, 5.33)
    for ob in take('A0 meadow frame'):
        ob.active_material = M.oak()


def check():
    bpy.context.view_layer.update()
    wc = sum(bounds('A0 WC body')[:2])/2
    fin = bounds('A0 privacy end cap')
    top = bounds('A0 vanity top')
    tub = bounds('A0 tub')
    assert not any(ob.name.startswith(('Primary bath door leaf', 'A0 shower glass door')) for ob in objects)
    assert bounds('D08 sleeve closet')[5] < bounds('D08 sliding oak door')[4]
    assert bounds('D08 sleeve bath')[4] > bounds('D08 sliding oak door')[5]
    assert bounds('D08 finger recess')[1] < bounds('Primary bath door jamb W')[1]
    assert bounds('A0 towel rail bar')[0] > GX+.3
    assert bounds('A0 paper rose')[1] < fin[0]
    assert tub[5] < bounds('A0 shower glass tub')[4]
    dims = dict(tub_length=tub[5]-tub[4], tub_width=tub[1]-tub[0], vanity_length=top[5]-top[4],
                sink_centers=bounds('A0 vanity basin 0 drain')[4]-bounds('A0 vanity basin 1 drain')[4],
                across_aisle=top[0]-bounds('A0 shower glass return')[1],
                opening=bounds('A0 shower glass return')[4]-bounds('A0 shower glass tub')[5],
                shower_inside_width=bounds('A0 shower glass return')[0]-.29,
                shower_inside_depth=28.275-bounds('A0 shower glass tub')[5],
                wc_to_tub=wc-tub[1], wc_to_screen=fin[0]-wc,
                screen_to_vanity=math.hypot(top[0]-fin[1],top[4]-fin[5]),
                bath_jambs=bounds('Primary bath door jamb E')[0]-bounds('Primary bath door jamb W')[1])
    dims = {k: round(v*12,2) for k,v in dims.items()}
    assert dims['screen_to_vanity'] > dims['bath_jambs'] and dims['wc_to_screen'] > 17
    assert dims['opening'] > 30 and dims['across_aisle'] > 44
    return dims


if __name__ == "__main__":
    out = Path(sys.argv[sys.argv.index('--')+1]).resolve()
    assert out.suffix == '.blend' and out != Path(bpy.data.filepath).resolve()
    assert 'D09 pocket door' in objects and 'Primary bath door leaf (open)' in objects
    entry()
    wet_area()
    accents()
    inches = check()
    print('Primary bath study, inches', inches)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix('.json').write_text(json.dumps(inches, indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=False)
