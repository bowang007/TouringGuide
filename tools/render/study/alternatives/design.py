"""Review alternative, from primary/primary.blend. All dimensions in plan feet."""
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from bl.common import Ctx, ft2bl
from bl.rev19.kit import bbox, reshape
from bl.zones import baths_primary_kit as fittings, baths_primary_mats as finish
from bl.zones import bedrooms_kit as cloth

objects = bpy.data.objects
ctx = Ctx()
oak = 'white_oak_veneer'
black = 'black_metal'
bath = 'zone_baths_primary'
entry = 'heg_entry'


def group(*prefix):
    result = [ob for ob in objects if ob.name.startswith(prefix)]
    if not result:
        raise KeyError(prefix)
    return result


def drop(*prefix):
    for ob in group(*prefix):
        objects.remove(ob, do_unlink=True)


def move(parts, dx=0, dy=0, dz=0):
    for ob in parts:
        ob.location += ft2bl(dx,dy,dz)


def box(name, x, y, z, mat, coll, bevel=.005):
    return ctx.box(name,*x,*y,*z,mat,coll,bevel)


def shower():
    # Keep the tub, niche, drain, fittings, vanity, privacy return and door. Pull the
    # glass back six inches. A supported head track carries two telescoping panels.
    x = 3.725
    metal = finish.nickel()
    for name in ('A0 shower floor','A0 shower glass tub','A0 tub screen cap','A0 shower channel tub'):
        reshape(objects[name], x1=x)
    move(group('A0 shower stay'),dx=-.5)
    drop('A0 shower channel return','A0 shower glass return','A0 return cap',
         'A0 entry linear drain','A0 entry drain slot','A0 return wall shoe')
    # The model is staged open. In render.py the two moving leaves slide forward
    # into their closed position to show the enclosure from the doorway.
    box('B track head',(x-.154,x+.047),(6.50,6.728),(24.345,28.277),metal,bath,.013)
    box('B track sill',(x-.154,x+.047),(.028,.079),(24.373,28.277),metal,bath,.008)
    box('B south jamb',(x-.154,x+.047),(.079,6.51),(28.217,28.28),metal,bath)
    box('B north jamb',(x-.154,x+.047),(.079,6.51),(24.378,24.437),metal,bath)
    for i,(sx,z) in enumerate([(x,26.885),(x-.059,26.846),(x-.118,26.807)]):
        name=f'B panel {i}'
        fittings.glass_panel(ctx,bath,name+' glass',(sx,z),(sx,z+1.365),.087,6.505,t=.026)
        box(name+' edge',(sx-.019,sx+.019),(.079,6.51),(z-.003,z+.017),metal,bath,.003)
        box(name+' seal',(sx-.017,sx+.017),(.079,6.51),(z+1.35,z+1.366),metal,bath,.002)
    # A shallow finger pull in the lead rail leaves room to stack all three panes.
    box('B panel 2 grip',(x-.149,x-.087),(2.86,3.97),(26.802,26.883),metal,bath,.009)
    box('B panel 2 inset',(x-.087,x-.085),(2.98,3.85),(26.824,26.865),black,bath,.001)


def landing():
    # Join D14 + W03. Leave W04, the outer jamb lines and the sofa wall where they are.
    # New header and landing are design volumes. Structure and levels need detailing.
    drop('Living rear door ', 'W03 ', '1807 ', '1809 ', 'Painted skirting — Living rear wall 2')
    reshape(group('1798 ')[0],x1=31.945)
    white = 'paint_trim'
    def frame(name, x, y, z, mat=white, bevel=.005):
        return box('Garden slider '+name,x,y,z,mat,'openings',bevel)
    frame('west liner',(23.695,23.852),(0,6.833),(-.225,.225))
    frame('east liner',(31.788,31.945),(0,6.833),(-.225,.225))
    frame('head',(23.852,31.788),(6.669,6.833),(-.225,.225))
    frame('sill',(23.852,31.788),(.002,.057),(-.258,.224),'stainless')
    frame('threshold',(23.852,31.788),(-.034,.002),(-.255,.23),'white_oak_veneer')
    # West leaf parks on the east fixed glass. An offset allows access to the handle.
    for label,l,r,z in (('fixed',27.740,31.788,-.086),('moving',27.548,31.596,.086)):
        frame(label+' guide',(23.852,31.788),(.057,.082),(z-.021,z+.021),'stainless')
        frame(label+' west stile',(l,l+.154),(.082,6.662),(z-.064,z+.064))
        frame(label+' east stile',(r-.154,r),(.082,6.662),(z-.064,z+.064))
        frame(label+' bottom',(l+.154,r-.154),(.082,.365),(z-.064,z+.064))
        frame(label+' top',(l+.154,r-.154),(6.505,6.662),(z-.064,z+.064))
        frame(label+' glass',(l+.154,r-.154),(.365,6.505),(z-.014,z+.014),'glass_clear',.001)
    for y in (2.79,3.63):
        frame('pull foot',(27.599,27.659),(y-.026,y+.026),(.15,.307),black,.008)
    frame('pull',(27.599,27.659),(2.737,3.684),(.271,.335),black,.013)
    # Repeat the existing deck border on a wider footprint.
    delta=4.45
    for ob in group('ext deck board ', 'ext deck frame N','ext deck fascia','ext deck substructure','ext pebbles deck N'):
        reshape(ob,x1=bbox(ob)[1]+delta)
    move(group('ext deck frame E','ext pebbles deck E'),dx=delta)


def foyer():
    # Replace only the objects on the former console. Keep the mirror and both artworks.
    drop('console ', 'bowl black', 'ceramic_vase_01 ceramic_vase_01',
         'ceramic_vase_02 ceramic_vase_02.002','book 0 pages.001','book 0.001',
         'book 1 pages.002','book 1.001')
    for ob in group('blossom','branch '):
        if any(c.name=='heg_decor' for c in ob.users_collection):
            objects.remove(ob,do_unlink=True)
    move(group('mirror round'),dx=.109,dz=1.137,dy=-.19)
    dark=finish.bronze()
    def build(name,x,y,z,mat=oak,bevel=.008):
        return box('Foyer storage '+name,x,y,z,mat,entry,bevel)
    # 64 in run, 20 in tower, 44 in seat. A recessed toe space clears the existing base.
    north,split,south = 36.493,38.160,41.826
    build('kick',(15.507,16.649),(.002,.263),(north+.072,south-.072),dark)
    build('base',(15.504,16.699),(.256,1.258),(split,south))
    build('seat',(15.493,16.812),(1.258,1.37),(split,south))
    for z in [split,split+1.833]:
        build('shoe drawer',(16.7,16.767),(.274,1.19),(z+.012,z+1.821))
        build('finger pull',(16.766,16.792),(1.137,1.18),(z+.436,z+1.397),dark)
    build('back',(15.445,15.553),(1.369,6.54),(split,south))
    for i in range(40):
        z=split+.01+.091*i
        build('panel',(15.553,15.564),(1.38,6.51),(z,z+.082),oak,.004)
    move(group('mirror round'),dx=.012)
    build('tower',(15.501,16.705),(.254,6.535),(north,split))
    build('tower door',(16.705,16.774),(.271,6.516),(north+.011,split-.011))
    for i in range(24):
        z=north+.031+i*.0676
        build('tower flute',(16.774,16.806),(.296,6.5),(z,z+.055),oak,.012)
    build('tall pull',(16.801,16.866),(2.49,3.68),(37.935,37.982),dark)
    build('cap',(15.45,16.814),(6.534,6.64),(north,south))
    build('cubby shelf',(15.554,16.211),(6.032,6.102),(split,south))
    build('cap return',(15.492,16.208),(6.092,6.534),(41.774,41.826))
    for z in (38.426,38.841):
        for y in (3.39,4.86):
            ctx.cylinder('Foyer bag peg',(15.66,y,z),.037,.203,dark,entry,axis='X')
            ctx.cylinder('Foyer bag button',(15.767,y,z),.071,.028,dark,entry,axis='X')
    kit=cloth.Kit(ctx,root=entry)
    kit.soft('Foyer seat pad',cloth.Frame(16.19,39.994),(0,1.464,0),(1.177,.188,3.576),
             objects['Bay seat pad'].active_material,.08,4,1,wrinkle=.003)
    # A pair of low woven storage boxes above the mirror.
    for z in (38.38,40.127):
        build('linen box',(15.607,16.181),(6.105,6.474),(z,z+1.44),
              objects['Bay seat pad'].active_material,.034)
        build('linen tab',(16.178,16.194),(6.25,6.337),(z+.59,z+.85),dark)


def laundry():
    # Rehand D17 alone. Reflect the leaf and hinge edge about the opening's center.
    # Turn the mirrored leaf from its original 45° pose to 170° against the north wall.
    plane=ft2bl(0,0,30.222)
    mirror=Matrix.Translation(plane) @ Matrix.Diagonal((1,-1,1,1)) @ Matrix.Translation(-plane)
    pivot=ft2bl(15.492,0,29.09)
    swing=Matrix.Translation(pivot) @ Matrix.Rotation(math.radians(125),4,'Z') @ Matrix.Translation(-pivot)
    for ob in group('Laundry closet door hinge','Laundry closet door leaf','Laundry closet door pull',
                    'Laundry closet door stop latch'):
        moving=ob.name.startswith(('Laundry closet door leaf','Laundry closet door pull')) or 'plate leaf' in ob.name
        transform=swing @ mirror if moving else mirror
        if ob.data.users>1:
            ob.data=ob.data.copy()
        ob.data.transform(ob.matrix_world.inverted() @ transform @ ob.matrix_world)
        ob.data.flip_normals()
        ob.data.update()


def checks():
    bpy.context.view_layer.update()
    def b(name):
        return bbox(objects[name])
    result={
        'aisle':b('A0 vanity top')[0]-b('B panel 0 glass')[1],
        'stacked entry':b('B panel 2 grip')[4]-b('B north jamb')[5],
        'slider open':b('Garden slider moving west stile')[0]-b('Garden slider west liner')[1],
        'foyer to art':b('art hall arches frame L')[0]-b('Foyer storage tall pull')[1],
        'foyer to wall':21.218-b('Foyer storage tall pull')[1],
        'laundry leaf projection':b('Laundry closet door leaf')[1]-15.445,
        'shelf to Bedroom 4':b('Foyer storage cap')[4]-35.93,
        'shelf to Bedroom 3':42.389-b('Foyer storage cap')[5],
    }
    result={k:round(v*12,2) for k,v in result.items()}
    assert 50<result['aisle']<52 and 28<result['stacked entry']<30
    assert 44<result['slider open']<45 and result['foyer to art']>=50
    assert result['laundry leaf projection']<8 and b('Laundry closet door pull')[0]>15.498
    assert b('Foyer storage cap')[5]<42.1 and b('Foyer storage cap')[4]>36.2
    assert b('ext deck frame E')[0]>31.7
    return result


if __name__ == "__main__":
    out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    assert out.suffix=='.blend' and out!=Path(bpy.data.filepath).resolve()
    assert 'D08 sliding oak door' in objects and 'A0 shower glass return' in objects
    shower()
    landing()
    foyer()
    laundry()
    dims=checks()
    print(dims)
    out.with_suffix('.json').write_text(json.dumps(dims,indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=False)
