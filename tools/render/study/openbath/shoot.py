"""Interior and exterior renders from the complete revised building model."""
import sys
import math
from pathlib import Path
import bpy
from mathutils import Matrix
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import ft2bl, FT
from bl import lighting
import render_panos as rp

args=sys.argv[sys.argv.index('--')+1:]
folder=Path(args[0])
folder.mkdir(parents=True,exist_ok=True)
width,samples=map(int,args[1:3])
shots={
    'property':((19.71,24,18.9),None,45.4,1.85,1.60),
    'suite':((5.767,18,20.25),None,12.22,2.30,1.49),
    'landing':((9.06,18,16.54),None,11.25,2.30,.86),
    'hall':((17.93,4.65,16.92),(11.50,3.55,16.92),82,1.49,.77),
    'path':((6.85,4.65,7.69),(5.43,3.1,15.4),83,1.85,.72),
    'bath':((6.65,4.8,18.85),(4.71,3.00,24.20),91,2.38,.85),
    'entry':((6.72,4.72,16.45),(5.65,3.57,22.88),85,2.35,.83),
    'reverse':((5.15,4.60,22.54),(7.18,3.25,17.8),94,2.38,.79),
    'turn':((7.73,4.92,19.67),(3.15,3.16,25.06),95,2.26,.80),
    'basins':((4.27,4.59,22.11),(9.4,3.27,19.25),91,2.35,.77),
    'across':((1.08,4.3,26.16),(8.8,3.31,24.44),86,2.47,.76),
    'view':((4.04,5.03,22.32),(6.56,2.90,26.94),94,2.28,.78),
    'seated':((8.22,3.83,26.60),(1.8,3.14,25.42),89,2.27,.75),
    'shower':((3.04,4.72,27.77),(7.06,3.03,20.75),91,2.24,.76),
    'angle':((3.29,4.7,21.61),(6.56,2.93,26.27),98,2.32,.81),
    'north':((5.22,4.9,25.09),(7.60,3.15,18.03),87,2.18,.76),
    'open':((5.02,18,22.45),None,10.65,2.35,1.23),
    'door360':((6.42,5.12,19.79),None,0,2.22,.5),
    'center360':((4.42,5.05,23.26),None,0,2.30,.5),
    'shower360':((3.13,5.15,26.24),None,0,2.25,.5)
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
    cam.location=ft2bl(*eye)
    if name.endswith('360'):
        cam.data.shift_y=0
        cam.data.clip_start=.018
        rp.as_pano(cam)
    elif aim:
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
    rp.set_wb(5720,-9)
    bpy.context.scene.view_settings.exposure=exposure
    rp.render_to(str(folder/(name+'.png')),width,round(width*ratio))
