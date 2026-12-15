"""Matched suite renders from actual model geometry."""
import sys
import math
from pathlib import Path
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import ft2bl, FT
from bl import lighting
import render_panos as rp

args=sys.argv[sys.argv.index('--')+1:]
folder=Path(args[0])
folder.mkdir(parents=True,exist_ok=True)
width,samples=map(int,args[1:3])
center=20.778-29/12
front=((6.39,2.8,center),(11.308,1.95,center),78,3.15,1.14)
shots={
    'width36':front,'width48':front,
    'plan':((5.767,18,20.85),None,12.16,2.05,1.35),
    'dressing':((4.00,4.76,12.55),(3.53,3.62,17.98),84,2.07,1.06),
    'toilet':((6.43,3.72,18.38),(10.55,3.14,18.36),73,2.82,1.17),
    'room':((6.47,3.47,19.57),(10.52,2.52,17.97),83,2.95,1.16),
    'entry':((4.1,4.96,19.51),(5.12,3.07,27.15),90,2.23,.76),
    'reverse':((5.85,4.62,27.47),(5.81,3.14,19.34),86,2.25,.76),
    'storage':((5.03,4.28,14.05),(2.12,3.68,16.85),93,1.85,.90),
    'portal':((7.29,4.35,22.02),(9.00,3.04,18.34),88,2.2,.96),
    'bedroom':((7.76,4.41,6.76),(5.54,3.32,15.54),81,1.89,.71)
}

rp.setup_cycles(samples,adaptive_min=min(samples,24))
rp.set_look('AgX - Base Contrast')
rp.png_output()
lighting.apply_balance()
cam=rp.make_camera()
cam.data.sensor_fit='HORIZONTAL'
rp.set_wb(5780,-7)
for name in args[3:] or shots:
    eye,aim,field,exposure,ratio=shots[name]
    for part in bpy.data.objects:
        # Isolate the effect of width for the matched front views. Both shots
        # close the pocket door and use the same lens and centered fixture.
        # Change only the two side walls with their attached accessories.
        if part.name.startswith(('Suite study WC bedroom wall','Suite study water closet ',
                                 'A0 paper ','Suite study tile base','Quiet garden ')):
            part['full_width_y']=part.get('full_width_y',part.location.y)
            is_left=part.name.startswith(('Suite study WC bedroom wall','A0 paper ','Quiet garden ')) or part.name=='Suite study tile base'
            part.location.y=part['full_width_y']+((-1 if is_left else 1)*.5*FT if name=='width36' else 0)
        if part.name.startswith(('Suite study water closet door','Suite study water closet pull')):
            part['open_x']=part.get('open_x',part.location.x)
            part.location.x=part['open_x']-(28.64/12*FT if name.startswith('width') else 0)
        if part.name.startswith(('B panel 1 ','B panel 2 ')):
            offset=1.165 if part.name.startswith('B panel 1 ') else 2.364
            part['parked']=part.get('parked',part.location.y)
            part.location.y=part['parked']+(offset*FT if name=='entry' else 0)
    cam.location=ft2bl(*eye)
    if aim:
        cam.data.type='PERSP'
        cam.data.angle=math.radians(field)
        cam.data.clip_start=.018
        direction=ft2bl(*aim)-cam.location
        cam.data.shift_y=direction.z/(2*direction.xy.length*math.tan(math.radians(field/2)))
        direction.z=0
        cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
    else:
        cam.data.type='ORTHO'
        cam.rotation_euler=(0,0,0)
        cam.data.shift_y=0
        cam.data.ortho_scale=field*FT
        cam.data.clip_start=(eye[1]-3.87)*FT
    bpy.context.scene.view_settings.exposure=exposure
    rp.render_to(str(folder/(name+'.png')),width,round(width*ratio))
