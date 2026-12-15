"""Focused refinement to the sliding-shower layout. Positions are in plan feet."""
import json
import math
from pathlib import Path
import sys
import bpy
from mathutils import Matrix
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from bl.common import Ctx, ft2bl
from bl.rev19.kit import bbox
from bl.zones import baths_primary as bath, baths_primary_mats as finish

obj = bpy.data.objects
ctx = Ctx()
oak = 'white_oak_veneer'
brass = finish.bronze()
black = 'black_metal'
B = 'zone_baths_primary'
H = 'heg_hall'


def chosen(*prefixes):
    group = [part for part in obj if part.name.startswith(prefixes)]
    if not group:
        raise KeyError(prefixes)
    return group


def remove(*prefixes):
    for part in chosen(*prefixes):
        obj.remove(part, do_unlink=True)


def box(name, x, y, z, mat=oak, coll=B, bevel=.005):
    return ctx.box(name,*x,*y,*z,mat,coll,bevel)


def vanity():
    # Rebuild the cabinet and cut both basins at their original size. The carcass
    # has two 26" bays, a recessed 12" drawer bank and a 2" filler at the far wall.
    remove('A0 vanity ', 'A0 lamp ', 'A0 mirror ', 'A0 wall beam', 'A0 rug ',
           'A0 cactus', 'A0 hand towel ', 'A0 tap ', 'A0 soap', 'A0 outlet upstand')
    end = 28.362
    start = end-66/12
    bays = tuple(start+inch/12 for inch in [0,26,38,64])
    centers = [start+51/12,start+13/12]
    bath._vanity(ctx,'east',(7.975,9.725,start,end),bays,centers,20.338,outlet=start+32/12)
    # Center the pair between the smaller sinks, clear of the basin cutouts.
    for part in chosen('A0 hand towel '):
        part.location += ft2bl(0,0,-.25)
    for part in chosen("A0 cactus"):
        part.location += ft2bl(-.20,0,.207)
    # Transfer a copy of the towel rail to the newly available stone wall.
    pose = (Matrix.Translation(ft2bl(9.574,4.42,21.74)) @
            Matrix.Rotation(-math.pi/2,4,'Z') @ Matrix.Diagonal((1.45,1,1.3,1)) @
            Matrix.Translation(-ft2bl(11.03,4.40,20.754)))
    for part in chosen('A1 hand towel'):
        clone = part.copy()
        clone.parent = None
        clone.name = 'New rail ' + part.name
        bpy.data.collections[B].objects.link(clone)
        clone.matrix_world = pose @ part.matrix_world


def screen():
    remove('A0 privacy fin', 'A0 privacy rib', 'A0 privacy end cap')
    front, tip = 18.945,20.945
    box('Privacy panel', (6.24,6.329),(.028,4.343),(19.003,tip-.04))
    box('Wall end', (6.24,6.329),(.495,4.343),(front,19.004))
    for i in range(25):
        z=19.018+i*.075
        box('Oak flute', (6.329,6.36),(.061,4.343),(z,z+.060),bevel=.012)
    box('End stile', (6.24,6.36),(.028,8),(tip-.06,tip),bevel=.009)
    box('Wall stile', (6.24,6.36),(4.343,8),(front,front+.073))
    box('Lower rail', (6.24,6.36),(4.343,4.425),(front+.073,tip-.06))
    box('Upper rail', (6.24,6.36),(7.928,8),(front+.073,tip-.06))
    box('Obscure glass', (6.272,6.309),(4.425,7.928),(front+.073,tip-.06),'glass_frosted')
    for part in chosen('A0 privacy switch'):
        part.location += ft2bl(-.079,0,0)


def joinery():
    # Retain the art and objects. The left tower is just outside the path to
    # bedroom 2 and the existing switch remains accessible at the side.
    remove('ledge walnut')
    mid = 19.75
    old = ft2bl(18.608,4.95,15.11)
    new = ft2bl(mid,5.25,15.11)
    transform = Matrix.Translation(new) @ Matrix.Diagonal((.86,1,.86,1)) @ Matrix.Translation(-old)
    for part in chosen('art junction horizon'):
        part.matrix_world = transform @ part.matrix_world
    for part in (chosen('grass stem ', 'grass plume core', 'vase bottle black','bowl cream')+
                 [obj[k] for k in ('book 0','book 0 pages','book 1','book 1 pages.001')]):
        part.location += ft2bl(1.142,.17,.15)

    def build(name,x,y,z,mat=oak,bevel=.005):
        return box('Hall cabinet '+name,x,y,z,mat,H,bevel)

    left, split, right = 16.0,17.50,22.0
    back, face = 15.11,16.36
    build('recessed base',(left+.082,right-.082),(.01,.31),(back+.06,face-.174),black)
    build('linen case',(left,split),(.30,7.454),(back+.02,face-.09))
    build('linen shadow',(left+.006,split-.006),(.31,7.44),(face-.09,face-.078),black)
    build('linen door',(left+.018,split-.016),(.334,7.426),(face-.078,face-.028))
    for i in range(22):
        x=left+.02+i*.0666
        build('vertical reed',(x,x+.057),(.34,7.424),(face-.028,face),bevel=.011)
    build('linen pull',(split-.157,split-.121),(2.68,3.88),(face,face+.068),brass,.008)
    build('base case',(split,right),(.31,2.865),(back+.02,face-.11))
    build('reveal',(split+.02,right-.02),(.34,2.857),(face-.11,face-.09),black)
    build('counter',(split,right),(2.865,3.0),(back,face+.06),finish.marble(),.012)
    # Two banks, each with a shallow cutlery drawer above two deeper drawers.
    for ix in range(2):
        x=split+ix*2.25
        for lo,hi in [(.326,1.268),(1.289,2.183),(2.204,2.838)]:
            build('drawer',(x+.012,x+2.238),(lo,hi),(face-.09,face-.018))
            build('drawer tab',(x+.896,x+1.354),(hi-.054,hi-.006),(face-.018,face+.039),brass,.006)
    build('outer side',(right-.025,right),(.31,2.864),(back+.01,face-.01))


def checks():
    bpy.context.view_layer.update()
    def b(name):
        return bbox(obj[name])
    stile,top=b('End stile'),b('A0 vanity top')
    tower=b('Hall cabinet linen pull')
    basin0,basin1=b('A0 vanity basin 0'),b('A0 vanity basin 1')
    wc=b('A0 WC body')
    assert b('A0 hand towel 1')[5]<basin0[4]
    assert b('A0 cactus pot')[4]>basin1[5]
    assert b('A0 paper rose')[1]<stile[0]
    assert b('Hall cabinet linen case')[0]>b('switch plate junction')[1]
    assert b('New rail A1 hand towel')[5]<top[4]
    # The view in "turn" must meet the opaque screen before reaching the seat.
    # Check every corner of the seat's bounding box in plan and elevation.
    eye = (8.93,4.95,19.65)
    seat = b('A0 WC seat+lid')
    for x in seat[:2]:
        t = (eye[0]-stile[0])/(eye[0]-x)
        for z in seat[4:]:
            assert 18.945 < eye[2]+t*(z-eye[2]) < stile[5]
        assert eye[1]+t*(seat[3]-eye[1]) < b('Privacy panel')[3]
    dims=dict(vanity=top[5]-top[4],sinks=basin0[4]-basin1[4],
              aisle=top[0]-b('B panel 0 glass')[1],
              corner_gap=math.hypot(top[0]-stile[1],top[4]-stile[5]),
              doorway=b('Primary bath door jamb E')[0]-b('Primary bath door jamb W')[1],
              center_to_panel=stile[0]-(wc[0]+wc[1])/2,screen=stile[5]-18.945,
              opening=b('B panel 2 grip')[4]-b('B north jamb')[5],
              cabinet_to_bath=20.278-tower[5],
              cabinet_to_trim=20.228-tower[5],run=b('Hall cabinet counter')[1]-b('Hall cabinet linen case')[0])
    dims={key:round(value*12,2) for key,value in dims.items()}
    assert dims['corner_gap']>=dims['doorway'] and dims['center_to_panel']>16.5
    assert dims['sinks']==38 and dims['cabinet_to_trim']>45
    return dims


if __name__ == "__main__":
    target=Path(sys.argv[-1]).resolve()
    assert target.suffix=='.blend' and target!=Path(bpy.data.filepath).resolve()
    assert 'Garden slider head' in obj and 'A0 privacy fin' in obj
    vanity()
    screen()
    joinery()
    dims=checks()
    target.with_suffix('.json').write_text(json.dumps(dims,indent=2)+'\n')
    print(dims)
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=False)
