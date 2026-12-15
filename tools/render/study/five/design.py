"""A separate, integrated version of the architect's December 9 model.
Local plan coordinates in the suite are inches from the closet NW corner.
"""
from pathlib import Path
import math
import sys
import json
import bpy
from mathutils import Matrix
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import ft2bl
from bl.rev19.kit import bbox,reshape
from bl.zones import baths_primary_kit as kit
from bl.zones import baths_primary as bath, baths_primary_mats as finish
from bl import lighting
from study import build as house
from study.alternatives import design as additions
from study.proposal.design import joinery
from study.suite.design import (parts, ctx, B, C, wall, oak, trim, metal, X, Z,
                                objects, drop, shift, pocket, wood, block)
from study.primary.fit import wet_area, accents

end=(28.362-13.585)*12
wc=end-60
hall=(20.278-13.585)*12
def b(tag):
    return bbox(parts['Suite study '+tag])

def plan():
    house.check_original()
    house.shared_bath(ctx)
    house.gathering()
    mat=house.furniture.mats()
    house.office(ctx,mat)
    house.bay(ctx,mat)
    additions.foyer()
    additions.laundry()
    additions.landing()
    joinery()
    # All island components, pendants, stools and loose items move together.
    shift(objects('kd island ','kd stool ','kd decor crock vase','lemon'),x=-1)
    shift([parts['kd decor bowl']],x=-1)
    shift(objects('can 28.2,19.6','can trim 28.2,19.6','can lens 28.2,19.6',
                  'can 33.5,19.6','can trim 33.5,19.6','can lens 33.5,19.6'),x=-1)

def patio():
    # A separate ground-level outdoor table off the living-room landing.
    # Keep the western 6 ft of the pavers clear of the dining set.
    stone=[finish.flat('paver '+str(i),col,.74) for i,col in enumerate(
        ('#c2b7a6','#d2c5b4','#c9bdaf','#cbbfb0','#c5baab'))]
    x0,z0=22.46,-15.225
    # Recut the geometry-nodes turf patches around the new terrace.
    reshape(parts['ext lawn rear 3'],x1=x0)
    right=parts['ext lawn rear 5']
    for tag,rect in [('border',(x0+16,46.072,z0,-1.230)),
                     ('house',(32.30,x0+16,z0+12,-1.23))]:
        piece=right.copy()
        piece.data=right.data.copy()
        piece.name='Rear lawn '+tag
        bpy.data.collections['ext_site'].objects.link(piece)
        reshape(piece,x0=rect[0],x1=rect[1],z0=rect[2],z1=rect[3])
    reshape(right,z1=z0)
    reshape(parts['ext lawn rear 4'],x0=x0,z1=z0)
    ctx.box('Terrace setting bed',x0,x0+16,-1.22,-1.135,z0,z0+12,'paint_black','ext_site')
    for i in range(8):
        for j in range(6):
            x=x0+i*2
            z=z0+j*2
            ctx.box('Terrace paver',x+.009,x+1.991,-1.14,-1.074,z+.009,z+1.991,
                    stone[(i*3+j+i*j)%5],'ext_site',.012)
    for ob in objects('kd dining chair ','kd dining table '):
        if ob.type!='MESH':
            continue
        cp=ob.copy()
        cp.name='Terrace '+ob.name
        bpy.data.collections['ext_site'].objects.link(cp)
        cp.location+=ft2bl(32.23-29.695,-1.074,-9.225-14.142)
    for n,(x,z) in enumerate([(37.23,-4.66),(37.23,-13.84)]):
        for ob in objects('living planter body','living planter soil'):
            cp=ob.copy()
            cp.name='Terrace '+ob.name
            cp.parent=None
            bpy.data.collections['ext_site'].objects.link(cp)
            cp.matrix_world=Matrix.Translation(ft2bl(x-37.34,-1.074,z-13.4)) @ ob.matrix_world
        for ob in parts['living tree'].children_recursive:
            if ob.type!='MESH':
                continue
            cp=ob.copy()
            cp.name='Patio tree '+ob.name
            cp.parent=None
            bpy.data.collections['ext_site'].objects.link(cp)
            cp.matrix_world=(Matrix.Translation(ft2bl(x,-1.074,z)) @ Matrix.Rotation(n*2,4,'Z') @
                             Matrix.Translation(-ft2bl(37.34,0,13.4)) @ ob.matrix_world)

def suite(hall=hall, *, original_entry=False):
    drop('Primary bath door ', 'Primary bath north wall ', 'Primary bath linen niche head',
         'Primary closet ', 'Primary south retained ', 'A0 linen cabinet', 'A0 tile base north',
         '1885 ', '1903 ', '1836 ', '3232 ', '3233 ', '3950 ', '3951 ', '3984 ', '3985 ',
         '3992 ', '3993 ', '3994 ', '3995 ', 'Painted skirting — Primary bath north',
         'Painted skirting — Primary closet', 'Painted skirting — Vestibule',
         'Painted skirting — Retained wall over primary closet', 'ps vestibule mirror',
         'Primary ensuite porcelain floor — linen niche')
    if original_entry:
        # Keep the A2.1 bedroom door, header, switch and trim in their original positions.
        reshape(objects('3154 ')[0],z1=Z(64.32))
        reshape(objects('3981 ')[0],z1=15.398)
    else:
        dz=13.055-15.428
        for prefix in ['3153 ','3230 ','3231 ']:
            ob=objects(prefix)[0]
            reshape(ob,z1=bbox(ob)[5]+dz)
        reshape(objects('3154 ')[0],z0=18.095+dz,z1=Z(34.5))
        reshape(objects('3981 ')[0],z1=13.025)
        shift(objects('3155 ','Primary suite entry '),z=dz)
        shift(objects('ps switch '),z=12.78-14.928)
    # Separate bedroom doors. The closet has a solid, uninterrupted south wall.
    pocket('closet',0,64,30.5,58.5,-5,True)
    block('closet east',59.5,64,0,64.32)
    block('closet south',-.2,59.5,60,64.32)
    drop('ps closet SE','ps closet S upright east')
    shift(objects('ps closet flush light'),x=-.32)
    wood('shelf gable',58.6,59.4,43.4,59.7,0,84.3)
    basket_mat=house.furniture.mats()['linen_sage']
    for i in range(8):
        wood('return shelves',45,58.6,43.4,59.7,4+11.32*i,4.7+11.32*i)
        if i%2==0:
            wood('linen basket',45.8,57.9,44,57,4.7+11.32*i,12+11.32*i,basket_mat)
    # The lever of the hinged suite door parks just outside the bath opening.
    pocket('direct bath',60,137.32,64,96,29.5,False)
    start = 64.32 if original_entry else 34.5
    block('vanity backing',114,118.45,start,hall+.12)
    block('linen base',118.45,137,start,hall,0,3.1,trim)
    wood('linen box',118.55,135.8,start+.1,hall-.15,3.1,94.2)
    count, width = (1, hall-start-.2) if original_entry else (3,15.2)
    for j in range(count):
        z=start+.1+j*width
        wood('linen front',135.8,137.1,z+.06,z+width-.10,3.1,94.2)
        wood('linen pull',137.1,137.7,z+width-1.9,z+width-1.4,38,47,metal)
    block('linen cap',118.45,137.32,start,hall,94.2,96,trim,C)
    # A 4 x 5 compartment faces the bedroom, with two equal sliding leaves
    # parked together. No swing competes with someone standing at the vanity.
    block('shower return',62,66,wc-6,end)
    block('private stop wall',66,67.5,wc-6,wc)
    block('private sleeve',97.5,114,wc-6,wc-4.7)
    block('private interior',97.5,114,wc-1.3,wc)
    block('private header',67.5,114,wc-6,wc,80,96)
    wood('private head trim',66.6,98.5,wc-6.3,wc+.24,79.64,81)
    wood('private receiving',66.54,67.5,wc-6.3,wc+.12,.25,79.72)
    wood('private split',97.5,98.45,wc-6.3,wc-4.7,.25,79.72)
    for i in range(2):
        z=wc-4.5+i*1.59
        wood('slider '+str(i),97.68,113.35,z,z+1.38,.65,79.43)
    wood('slider grip',97.60,97.80,wc-4.1,wc-3.45,35,43,metal)
    wood('slider pull',98.93,99.76,wc-4.57,wc-4.49,35.5,42.5,metal)
    wood('slider insert',99.10,99.59,wc-4.6,wc-4.54,35.75,42.25,'black_metal')
    wood('bath threshold',64,96,29.38,34.52,0,.34,finish.marble())
    wood('WC threshold',67.5,97.5,wc-6.15,wc+.16,0,.39,finish.marble())

def fixtures():
    wet_area()
    accents()
    drop('A0 vanity ','A0 lamp ','A0 mirror ','A0 wall beam','A0 rug ',
         'A0 cactus','A0 hand towel ','A0 tap ','A0 soap','A0 outlet ',
         'A0 robe hook','A0 rail towel','A0 towel rail', 'A0 tile base south',
         'A0 shower glass ','A0 shower channel ','A0 shower stay','A0 shower corner',
         'A0 tub screen','A0 return cap','A0 return wall','A0 entry drain','A0 entry linear',
         'A0 tile east stone','A0 stone end stop','A0 switch','A0 meadow')
    tile=objects('1764 ')[0].active_material
    block('vanity floor',64,114,34.5,(18.765-13.585)*12,0,.336,tile,B)
    # The custom, shallow top uses 10-inch-deep bowls to leave space for taps.
    start=Z(38)
    bath.VAN_BASIN=(10/24,19/24,5.5/12,.145)
    bath.VAN_BASIN_FRONT=.208
    bays=tuple(start+i/12 for i in (0,26,38,64))
    bath._vanity(ctx,'east',(X(96),9.725,start,start+5.5),bays,
                 (start+51/12,start+13/12),Z(35),outlet=start+32/12)
    block('vanity tile',113.32,114,34.5,wc-6,.31,96,finish.flat('pearl','#e4dcd0',.46),B)
    wood('vanity end',96.5,113.3,103.95,104.62,3,35.9)
    # A 58 x 29 inch oval tub and the filler nearer its head keep the route
    # into the shower clear. Keep the original window and W20 ceiling opening.
    bpy.context.view_layer.update()
    trans=(Matrix.Translation(ft2bl(X(2.25),0,0)) @
           Matrix.Diagonal((29/30.924,1,1,1)) @ Matrix.Translation(-ft2bl(.434,0,0)))
    for ob in objects('A0 tub','A0 bath caddy','A0 caddy','A0 bath oil','A0 bath salts'):
        if ob.name.startswith('A0 tub filler'):
            ob.location+=ft2bl(-.17,0,-1.31)
        elif not ob.parent:
            ob.matrix_world=trans @ ob.matrix_world
    # North screen stops at the midpoint, opposite the wall-mounted controls.
    ni=finish.nickel()
    kit.glass_panel(ctx,B,'Five wet screen',(.32,Z(end-48)),(X(30),Z(end-48)),.05,6.82,t=.032)
    block('screen cap',.98,30,end-48.32,end-47.68,81.85,82.45,ni,B,.008)
    block('screen foot',.98,30,end-48.32,end-47.68,.32,1.05,ni,B,.008)
    block('screen trim',.92,1.43,end-48.32,end-47.68,.34,82,ni,B,.007)
    block('shower liner',61.75,62.04,end-48,end,.35,96,finish.flat('sand','#dfd8c7',.26),B)
    block('shower end panel',61.75,66,wc-6.15,wc-6,.35,96,finish.marble(),B)
    reshape(parts['A0 shower floor'],x1=X(62))
    reshape(parts['A0 tile shower south 0'],x1=X(62))
    shift([parts['A0 tile shower edge trim']],x=13.92/12)
    for i in range(6):
        for j in range(6):
            x=48.70+2.2*j
            block('ivory infill',x,x+2.15,end-1.04,end-.776,.4+15.93*i,16.19+15.93*i,
                  parts['A0 ivory tile'].active_material,B,.004)
    M=(Matrix.Translation(ft2bl(X(90),0,Z(end))) @ Matrix.Rotation(math.pi,4,'Z') @
       Matrix.Translation(-ft2bl(4.854,0,18.945)))
    for part in objects('A0 WC ','A0 shelf '):
        if part.parent is None:
            part.matrix_world=M @ part.matrix_world
    M=(Matrix.Translation(ft2bl(X(66),0,Z(end-30))) @ Matrix.Rotation(math.pi/2,4,'Z') @
       Matrix.Translation(-ft2bl(5.94,0,18.945)))
    for part in objects('A0 paper '):
        part.matrix_world=M @ part.matrix_world
    soft=finish.flat('olive accent','#acb9ac',.61)
    block('WC panel',66,114,end-.19,end,33,96,soft,B)
    wood('WC ledge',66,114,end-1.05,end,32.27,33)
    for i in range(24):
        x=66+i*2
        block('bead',x,x+.15,end-.27,end-.19,33,96,soft,B,.003)
    for x in [66,113.5]:
        wood('tile base',x,x+.5,wc,end,.337,4.4,trim)
    shift(objects('can lens 9.0,17.2','can trim 9.0,17.2','can 9.0,17.2'),x=-2.24,z=1.16)
    shift(objects('can 7.6,22.2','can lens 7.6,22.2','can trim 7.6,22.2'),x=-1.38,z=-.65)
    lighting.can(ctx,7.1,14.76,watts=9,kelvin=3000)
    for ob in objects('A0 exhaust'):
        clone=ob.copy()
        bpy.data.collections[B].objects.link(clone)
        clone.name='Study exhaust'
        clone.location+=ft2bl(6.8-1.725,0,25.6-26.362)

def measure():
    bpy.context.view_layer.update()
    d=lambda tag:bbox(parts[tag])
    top=d('A0 vanity top')
    seat=d('A0 WC seat+lid')
    north=b('private interior')[5]
    mid=(seat[0]+seat[1])/2
    isle=d('kd island top')
    dims={
        'WC length':Z(end)-north,'WC width':X(114)-b('shower return')[1],
        'west to center':mid-b('shower return')[1],'east to center':X(114)-mid,
        'front of bowl':seat[4]-north,
        'WC opening':b('private sleeve')[0]-b('private stop wall')[1],
        'vanity length':top[5]-top[4],'vanity aisle at entrance':top[0]-b('closet east')[1],
        'bath door':b('direct bath sleeve')[0]-b('direct bath stop wall')[1],
        'closet width':b('closet east')[0]-.225,'closet depth':b('closet south')[4]-Z(0),
        'entry to door':d('Primary suite entry door leaf (open)')[0]-X(96),
        'lever at wall':Z(29.5)-d('Primary suite entry door lever swing side bar')[5],
        'shower opening':b('shower liner')[0]-d('Five wet screen')[1],
        'tub to partition':b('shower end panel')[0]-d('A0 tub')[1],
        'tub width':d('A0 tub')[1]-d('A0 tub')[0],
        'tub length':d('A0 tub')[5]-d('A0 tub')[4],
        'tub to vanity':top[0]-d('A0 tub')[1],
        'island to dishwasher line':37.195-isle[1],
        'island to range line':29.058-isle[5],
        'island to bath wall':isle[0]-15.445,
        'hall storage to bath trim':20.228-d('Hall cabinet counter')[5],
        'WC in shared bath':d('A1 glass panel')[4]-d('A1 vanity top')[5],
        'foyer opening':d('art hall arches frame L')[0]-d('Foyer storage tall pull')[1],
        'desk to daybed':d('Daybed platform')[4]-d('B4 writing desk top')[5],
        'rear opening':d('Garden slider moving west stile')[0]-d('Garden slider west liner')[1]}
    dims={key:round(val*12,2) for key,val in dims.items()}
    print(dims)
    assert 47.95<dims['WC width']<48.05 and dims['WC length']==60 and dims['front of bowl']>32
    assert dims['vanity aisle at entrance']>=31.95 and dims['bath door']==32
    assert dims['entry to door']>4 and dims['lever at wall']>0
    assert dims['WC opening']==30 and dims['tub to partition']>30 and dims['desk to daybed']>=29.95
    assert dims['island to dishwasher line']==54 and dims['hall storage to bath trim']>=45
    return dims

if __name__ == '__main__':
    target=Path(sys.argv[-1]).resolve()
    assert target.suffix=='.blend' and target!=Path(bpy.data.filepath).resolve()
    plan()
    bpy.context.view_layer.update()
    patio()
    suite()
    fixtures()
    dims=measure()
    target.with_suffix('.json').write_text(json.dumps(dims,indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=False)
