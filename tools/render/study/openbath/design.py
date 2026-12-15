"""Open primary bathroom. Work from the integrated design, keeping the prior model."""
from pathlib import Path
import sys
import math
import json
import bpy
from mathutils import Matrix
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import ft2bl
from bl.rev19.kit import bbox,reshape
from bl.zones import baths_primary_mats as finish
from study.suite.design import (parts,X,Z,block,wood,objects,drop,shift,B,trim)

end=(28.362-13.585)*12
rear=Z(end)
wc_z=end-21
def seen(key):
    return bbox(parts[key])

def suite(key):
    return seen('Suite study '+key)

def update(move=18):
    # Preserve the 62 x 48 shower and its short panel on the TUB side only.
    assert 'Suite study private sleeve' in parts and 'Five wet screen' in parts
    drop('Suite study shower return','Suite study shower liner','Suite study shower end panel',
         'Suite study private ','Suite study slider ','Suite study WC threshold',
         'Suite study WC panel','Suite study WC ledge','Suite study bead','Suite study tile base')
    bpy.context.view_layer.update()
    start=seen('A0 vanity top')[4]
    old=[seen('A0 vanity basin '+str(i)+' drain')[4] for i in range(2)]
    shift([o for o in objects('A0 vanity ','A0 lamp ','A0 mirror ','A0 wall beam','A0 rug ',
          'A0 cactus','A0 hand towel ','A0 tap ','A0 soap','A0 outlet upstand',
          'Suite study vanity end') if not o.parent],z=move/12)
    stop=end-42
    reshape(parts['Suite study vanity tile'],z1=Z(stop))
    # Turn the original full-size bowl, cistern and shelf together to face west.
    m=(Matrix.Translation(ft2bl(X(114),0,Z(wc_z))) @ Matrix.Rotation(math.pi/2,4,'Z') @
       Matrix.Translation(-ft2bl(X(90),0,rear)))
    for o in objects('A0 WC ','A0 shelf '):
        if o.parent is None:
            o.matrix_world=m @ o.matrix_world
    # Leave the entire gap from the finished cabinet end to the toilet open.
    # Mount the roll on the far wall, just ahead of the seated person.
    soft=finish.flat('celadon wainscot','#b6bdad',.55)
    paper=(Matrix.Translation(ft2bl(X(82),0,rear)) @ Matrix.Rotation(math.pi/2,4,'Z') @
           Matrix.Translation(-ft2bl(X(66),0,Z(end-30))))
    for ob in objects('A0 paper '):
        ob.matrix_world=paper @ ob.matrix_world
    # Reuse the prior WC finish on its new wall. A straight slot at the open
    # tile edge indicates a proposed secondary drain, pending section design.
    block('east panel',113.82,114,stop,end,33,96,soft,B)
    wood('east ledge',112.96,114,stop,end,32.25,33)
    for i in range(21):
        z=stop+2*i
        block('east bead',113.73,113.85,z,z+.14,33,96,soft,B,.003)
    block('east skirting',113.38,114,104.65+move,end,.34,4,trim,B,.005)
    block('back skirting',62,114,end-.52,end,.34,4,trim,B,.005)
    block('slot rim',60.86,61.96,end-47.2,end-1.02,.33,.41,finish.nickel(),B,.0015)
    block('slot channel',61.10,61.70,end-46.92,end-1.35,.406,.42,'black_metal',B,.001)
    bpy.context.view_layer.update()
    seat=seen('A0 WC seat+lid')
    tank=seen('A0 WC tank')
    counter=seen('A0 vanity top')
    center=(seat[4]+seat[5])/2
    floor=seen('A0 shower floor')
    left,right=sorted([suite('direct bath sleeve'),suite('direct bath stop wall')])
    opening=right[0]-left[1]
    dims={
       'vanity move':counter[4]-start,
       'first basin move':seen('A0 vanity basin 1 drain')[4]-old[1],
       'second basin move':seen('A0 vanity basin 0 drain')[4]-old[0],
       'vanity length':counter[5]-counter[4],
       'entry to vanity':counter[4]-max(bbox(p)[5] for p in objects('Suite study direct bath sleeve')),
       'toilet center to vanity':center-suite('vanity end')[5],
       'toilet center to rear wall':rear-center,
       'seat front to shower tile':seat[0]-floor[1],
       'vanity end to rear wall':rear-suite('vanity end')[5],
       'shower width':floor[1]-floor[0],
       'shower length':floor[5]-floor[4],
       'tub to vanity':counter[0]-seen('A0 tub')[1],
       'bath entrance':opening,
       'closet width':suite('closet east')[0]-.225,
       'closet depth':suite('closet south')[4]-Z(0)}
    dims={k:round(v*12,2) for k,v in dims.items()}
    assert seat[0]<tank[0] and abs((tank[4]+tank[5])/2-center)<.02
    assert abs(center-Z(wc_z))<.015
    assert all(abs(dims[k]-move)<.02 for k in ('vanity move','first basin move','second basin move'))
    assert dims['bath entrance']==32 and dims['toilet center to rear wall']==21
    assert abs(dims['toilet center to vanity']-(51.7-move))<.03
    assert dims['toilet center to vanity']>=21
    if move==30:
        assert abs(dims['entry to vanity']-3.68)<.01
        assert abs(dims['vanity end to rear wall']-42.7)<.03
        assert suite('direct bath door')[1]<suite('direct bath soffit')[0]
        assert seen('A0 wall beam')[4]>Z(64.32)
    assert abs(seen('A0 paper rose')[5]-rear)<.01
    assert not objects('Suite study vanity wing','Suite study wing ','Suite study towel ')
    assert not objects('Suite study private ','Suite study shower return','Suite study slider ')
    print(dims)
    return dims

if __name__ == '__main__':
    target=Path(sys.argv[-1]).resolve()
    assert target.suffix=='.blend' and target!=Path(bpy.data.filepath).resolve()
    dims=update()
    target.with_suffix('.json').write_text(json.dumps(dims,indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=False)
