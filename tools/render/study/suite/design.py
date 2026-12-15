"""Alternate suite based directly on the unmodified December 9 scene.

Drawings use inches relative to the inside face of the closet's west and
north walls. The existing bathroom starts at z=64.32 in. The linen niche
ends at 86.316 inches and remains within this suite.
"""
import math
import json
import sys
from pathlib import Path
import bpy
from mathutils import Matrix
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import Ctx, ft2bl
from bl.rev19.kit import bbox, reshape
from bl.zones import baths_primary as bath, baths_primary_mats as finish
from bl import lighting
from study.primary.fit import wet_area, accents
from study.alternatives.design import shower

parts=bpy.data.objects
ctx=Ctx()
B='zone_baths_primary'
C='ps_dressing'
oak='white_oak_veneer'
wall='paint_wall'
trim='paint_trim'
metal=finish.bronze()
X=lambda inch: .225+inch/12
Z=lambda inch: 13.585+inch/12
right=(11.308-.225)*12
back=(20.778-13.585)*12
bath_z=(18.945-13.585)*12
wc_west=right-60
divider=wc_west-5
wc_near=back-5
wc_far=wc_near-48


def block(name,x0,x1,z0,z1,y0=0,y1=96,mat=wall,group='shell',bevel=0):
    return ctx.box('Suite study '+name,X(x0),X(x1),y0/12,y1/12,Z(z0),Z(z1),mat,group,bevel)


def wood(name,x0,x1,z0,z1,y0,y1,mat=oak):
    return block(name,x0,x1,z0,z1,y0,y1,mat,C,.005)


def objects(*prefixes):
    return [o for o in parts if o.name.startswith(prefixes)]


def drop(*prefixes):
    for ob in objects(*prefixes):
        parts.remove(ob,do_unlink=True)


def shift(group,x=0,y=0,z=0):
    for o in group:
        o.location+=ft2bl(x,y,z)


def pocket(name,lo,hi,a,b,z,toward_left,thickness=5):
    # Complete cavity, parked slab, split and receiving jamb. Door sizes on
    # the plan are approximate clear timber-to-timber dimensions.
    # Hold the 1.92 inch cavity and its 1.44 inch sliding leaf centered in the partition.
    skin=(thickness-1.92)/2
    mid=z+thickness/2
    assert skin>=1.19
    leaf=b-a+.57
    near,far=(lo,a) if toward_left else (b,hi)
    assert far-near>leaf+.3
    c,d=(b,hi) if toward_left else (lo,a)
    block(name+' stop wall',c,d,z,z+thickness)
    block(name+' header',near,far,z,z+thickness,80,96)
    block(name+' soffit',a,b,z,z+thickness,79.7,96)
    for p in (z,mid+.96):
        block(name+' sleeve',near,far,p,p+skin,0,80)
    l,r=(a-leaf-.14,a-.14) if toward_left else (b+.14,b+leaf+.14)
    wood(name+' door',l,r,mid-.72,mid+.72,.63,79.4)
    edge=r if toward_left else l
    wood(name+' pull',edge-.07,edge+.07,mid-.37,mid+.37,33.7,40,metal)
    for j,(u,v) in enumerate(((a-.67,a),(b,b+.67))):
        if (j==0)==toward_left:
            for p in (z-.28,mid+.96):
                wood(name+' side trim',u,v,p,p+skin+.28,.35,79.8)
        else:
            wood(name+' receiving',u,v,z-.28,z+thickness+.28,.35,79.8)
    wood(name+' head trim',a-.65,b+.65,z-.3,z+thickness+.3,79.69,81.0)


def change_entry():
    # The A2.1 common bath stays put. No part of the shared bath is borrowed.
    drop('Primary bath door ', 'Primary bath north wall ', 'Primary bath linen niche head',
         'Primary closet ', 'Primary south retained ', 'A0 linen cabinet', 'A0 tile base north',
         '1885 ', '1903 ', '1836 ', '3232 ', '3233 ', '3950 ', '3951 ', '3984 ', '3985 ',
         '3992 ', '3993 ', '3994 ', '3995 ', 'Painted skirting — Primary bath north',
         'Painted skirting — Primary closet', 'Painted skirting — Vestibule',
         'Painted skirting — Retained wall over primary closet', 'ps vestibule mirror')
    # Keep the bedroom hall door hinged and move it approximately 28.5 inches.
    dz=13.055-15.428
    for prefix in ['3153 ','3230 ','3231 ']:
        ob=objects(prefix)[0]
        reshape(ob,z1=bbox(ob)[5]+dz)
    reshape(objects('3154 ')[0],z0=18.095+dz)
    reshape(objects('3981 ')[0],z1=13.025)
    block('hall skirting',right+4.3,right+4.95,26.1,89.1,.3,5.46,trim)
    shift(objects('3155 ','Primary suite entry '),z=dz)
    shift(objects('ps switch '),z=12.78-14.928)
    # Walk-through closet opens only into the primary bedroom and bath.
    block('bedroom return',-1,29.4,-4.32,0)
    block('bedroom end',62.6,73,-4.32,0)
    block('closet lintel',29.4,62.6,-4.32,0,81,96)
    wood('portal west',29.4,30,-4.54,.31,0,81)
    wood('portal east',62,62.6,-4.54,.31,0,81)
    wood('portal head',29.4,62.6,-4.54,.31,80.33,81)
    block('walk-in partition',divider,wc_west,0,back)
    block('WC bedroom wall',wc_west,right,wc_far-5,wc_far)
    pocket('bath',0,divider,34,64,bath_z-5,True)
    pocket('water closet',wc_west,right,75,103.5,wc_near,False)
    wood('bath saddle',34,64,bath_z-5.2,bath_z+.22,-.03,.365,finish.marble())
    wood('WC saddle',75,103.5,wc_near-.12,back+.26,.01,.39,finish.marble())
    # Switch moves to the narrow return on the dry side of the bath.
    shift(objects('A0 switch '),x=X(69.5)-6.476,z=Z(back)-18.945)
    # Carry the WC's floor flush across the old line of the linen recess.
    tile=objects('1764 ')[0].active_material
    block('WC floor',wc_west-.05,right+.03,wc_far-.1,wc_near+.01,.01,.337,tile,B)
    # One full-height locker for long clothes, facing the bedroom. The
    # open entry leaf clears it by more than five inches.
    wood('locker case',73,95.5,4.36,wc_far-5,.3,91)
    wood('locker front',73.04,95.46,3.49,4.37,2.8,90.95)
    wood('locker grip',92.17,92.57,2.68,3.51,34,45,metal)
    for i in range(32):
        x=73.17+i*.693
        wood('locker flute',x,x+.55,3.28,3.5,2.89,90.86)


def dressing():
    # Keep the west double rails, clothes and upper storage from the project.
    # Rehouse the folded items on an opposite shallow shelf clear of both portals.
    folded=objects('ps closet SE folded')
    for index,base in enumerate([7,19,43,55,67]):
        for part in folded:
            copy=part.copy()
            bpy.data.collections[C].objects.link(copy)
            copy.name='Walk-in folded clothes'
            target=ft2bl(X(62.6),base/12,Z(30+(index%2*2-1)*6))
            orig=ft2bl(5.55,1.22,17.806)
            copy.matrix_world=(Matrix.Translation(target) @ Matrix.Diagonal((.67,.94,1,1))
                               @ Matrix.Translation(-orig) @ part.matrix_world)
    drop('ps closet S')
    d=divider-10
    wood('shelf left',d,divider,10,10.7,2.7,86)
    wood('shelf right',d,divider,49.3,50,2.7,86)
    wood('shelf back',divider-.43,divider,10.7,49.3,2.7,86)
    for y in [7,19,31,43,55,67,79,86]:
        wood('shelf',d,divider-.4,10.7,49.3,y-.72,y)
    wood('drawer base',d+.7,divider,10.7,49.3,0,6.3)
    wood('drawer front',d,d+.7,10.8,49.2,2.7,6.22)
    wood('low rail',d+.02,d+.78,10.7,49.3,6.3,7,metal)
    # Open compartments with shallow canvas bins.
    linen=parts['ps closet W top box 0'].active_material
    for z,y in [(12,31),(30,7),(30,43),(12,55),(30,67),(12,79),(30,79)]:
        h=5.1 if y==79 else 7.4
        wood('fabric box',d+.55,divider-.68,z,z+17,y,y+h,linen)
        wood('label pull',d+.39,d+.56,z+7,z+10,y+2.7,y+3.4,metal)
    shift(objects('ps closet flush light'),z=.93)

def bathroom():
    wet_area()
    accents()
    shower()
    drop('A0 vanity ', 'A0 lamp ', 'A0 mirror ', 'A0 wall beam', 'A0 rug ',
         'A0 cactus', 'A0 hand towel ', 'A0 tap ', 'A0 soap', 'A0 outlet upstand')
    start=28.362-6
    bays=tuple(start+v/12 for v in (0,28,42,70))
    bath._vanity(ctx,'east',(7.975,9.725,start,28.362),bays,
                 (start+56/12,start+14/12),20.838,outlet=start+35/12)
    # Preserve the exact bowl and tank mesh. Face west with the centerline
    # midway between the side walls of the new compartment.
    M=(Matrix.Translation(ft2bl(11.308,0,Z(wc_far+24))) @
       Matrix.Rotation(-math.pi/2,4,'Z') @ Matrix.Translation(-ft2bl(4.854,0,18.945)))
    for part in objects('A0 WC ','A0 shelf '):
        if part.parent is None:
            part.matrix_world=M @ part.matrix_world
    shift(objects('A0 paper '),x=X(103)-5.94,z=Z(wc_far)-18.945)
    shift(objects('can lens 9.0,17.2','can trim 9.0,17.2','can 9.0,17.2'),x=-.18,z=1.04)
    can=parts['can 9.0,17.2']
    can.data=can.data.copy()
    can.data.energy=22
    lighting.can(ctx,9.24,14.37,watts=8,kelvin=3000)
    for ob in objects('A0 exhaust'):
        clone=ob.copy()
        bpy.data.collections[B].objects.link(clone)
        clone.name='Study exhaust'
        clone.location+=ft2bl(7.55-1.725,0,17.15-26.362)
    # Calm painted panel and fine oak trim, above the tank only.
    soft=finish.flat('sage accent','#acb9ac',.61)
    block('WC backdrop',right-.19,right,wc_far,wc_near,33,96,soft,B)
    wood('WC ledge',right-1.05,right,wc_far,wc_near,32.27,33)
    for i in range(24):
        z=wc_far+i*2
        block('bead',right-.27,right-.19,z,z+.15,33,96,soft,B,.003)
    # Low trim and a picture centered on the wall opposite the entry.
    for z in [wc_far,wc_near-.5]:
        wood('tile base',wc_west,right,z,z+.5,.337,4.4,trim)
    from bl.zones import bedrooms_furniture as decor, bedrooms_kit as kit
    decor.framed_print(kit.Kit(ctx,root=B),kit.Frame(X(94),Z(wc_far),0),
                        'Quiet garden',1.92,1.38,kit.art_fields(900,600,14),.095,5.15)


def verify():
    bpy.context.view_layer.update()
    def b(name):
        return bbox(parts['Suite study '+name])
    wc=bbox(parts['A0 WC body'])
    seat=bbox(parts['A0 WC seat+lid'])
    north=b('WC bedroom wall')[5]
    south=b('water closet sleeve')[4]
    face=b('walk-in partition')
    center=(wc[4]+wc[5])/2
    a=bbox(parts['A0 vanity top'])
    old_door=bbox(parts['Primary suite entry door leaf (open)'])
    handle=bbox(parts['Primary suite entry door lever swing side bar'])
    spans={
        'WC width':south-north,
        'WC depth':11.308-face[1],
        'front of toilet to wall':seat[0]-face[1],
        'center to left wall':center-north,
        'center to right wall':south-center,
        'WC opening':b('water closet side trim')[0]-b('water closet receiving')[1],
        'closet width':face[0]-.225,
        'closet depth':b('bath sleeve')[4]-13.585,
        'closet passage':b('shelf left')[0]-X(24),
        'tub passage':face[0]-bbox(parts['A0 tub'])[1],
        'bath opening':b('bath receiving')[0]-b('bath side trim')[1],
        'vanity':a[5]-a[4],
        'shower to vanity':a[0]-bbox(parts['B panel 0 glass'])[1],
        'door to locker':old_door[0]-b('locker case')[1],
        'handle to wall':b('WC bedroom wall')[4]-handle[5],
        'entry moved':15.428-13.055}
    result={k:round(v*12,2) for k,v in spans.items()}
    print(result)
    assert result['WC depth']==60 and result['WC width']==48
    assert abs(result['center to left wall']-24)<.02 and result['front of toilet to wall']>31
    assert result['closet passage']>=33.9 and result['tub passage']>34
    assert result['door to locker']>4 and result['handle to wall']>.4
    assert result['WC opening']==28.5 and result['bath opening']==30
    assert 71.9<result['vanity']<72.2
    assert abs(bbox(objects('1845 ')[0])[4]-20.778)<.001
    return result


if __name__ == "__main__":
    output=Path(sys.argv[-1]).resolve()
    assert output.suffix=='.blend' and output!=Path(bpy.data.filepath).resolve()
    assert 'Primary suite entry door leaf (open)' in parts
    change_entry()
    dressing()
    bathroom()
    measured=verify()
    output.parent.mkdir(exist_ok=True,parents=True)
    output.with_suffix('.json').write_text(json.dumps(measured,indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(output),compress=False)
