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
    'home':((19.71,24,26.4),None,42.5,1.82,1.34),
    'property':((19.71,24,18.9),None,45.4,1.85,1.60),
    'terrace':((23.82,3.85,-14.36),(32.6,2.2,-3.58),84,.35,.73),
    'yard':((23.07,3.74,-4.34),(33.51,1.66,-10.43),83,.05,.72),
    'out':((26.5,4.73,6.66),(30.35,2.06,-6.97),86,1.17,.72),
    'suite':((5.767,18,20.25),None,12.22,2.30,1.49),
    'path':((6.85,4.65,7.69),(5.43,3.1,15.4),83,1.85,.72),
    'bath':((6.65,4.8,18.85),(4.71,3.00,24.20),91,2.38,.85),
    'wet':((7.77,4.83,22.03),(1.87,3.05,23.45),96,2.10,.76),
    'sinks':((3.74,4.80,22.31),(9.60,3.48,19.69),92,2.35,.82),
    'entry':((6.72,4.72,16.45),(5.65,3.57,22.88),85,2.35,.83),
    'reverse':((5.15,4.60,22.54),(7.18,3.25,17.8),94,2.38,.79),
    'turn':((7.73,4.92,19.67),(3.15,3.16,25.06),95,2.26,.80),
    'basins':((4.27,4.59,22.11),(9.4,3.27,19.25),91,2.35,.77),
    'wc':((7.23,3.05,23.46),(7.79,1.96,28.31),80,3.13,1.09),
    'closet':((3.94,4.72,12.96),(2.46,3.78,18.07),90,2.48,1.09),
    'kitchen':((20.01,5.08,24.82),(30.13,3.43,18.56),93,1.26,.71),
    'hub':((27.30,5,17.7),(31.60,3.36,25.88),91,1.32,.71),
    'garden':((25.06,5,12),(28.96,3.41,1.50),87,1.26,.71),
    'foyer':((20.16,4.25,45.65),(15.7,3.1,39.15),84,1.84,.71),
    'office':((12.75,4.8,33.52),(3.2,2.90,32.48),89,2.16,.71),
    'bay':((11.57,4.65,43.16),(6.73,3.3,52.5),94,.99,.71),
    'hall':((23.65,4.85,21.04),(16.43,3.4,16.25),86,1.8,.71),
    'dining':((24.12,5.1,19.36),(29.3,3.3,9),96,1.38,.71),
    'family':((14.3,5.22,21.14),(10.7,2.42,24.52),106,2.74,.82),
    'laundry':((18.25,15,30.60),None,11.7,2.13,.78),
    'front':((10.58,16,41.02),None,22.5,1.95,1.24)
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
    closed=name in ('path','bath','entry','wet','sinks','reverse','turn','basins')
    for part in bpy.data.objects:
        if part.name.startswith('Suite study slider '):
            part['open_x']=part.get('open_x',part.location.x)
            travel=15.18 if part.name.endswith(' 1') else 30.18
            part.location.x=part['open_x']-travel*FT/12 if closed else part['open_x']
    if name=="laundry":
        hinge=ft2bl(21.171,0,31.753)
        swing=Matrix.Translation(hinge) @ Matrix.Rotation(math.radians(80),4,"Z") @ Matrix.Translation(-hinge)
        for ob in bpy.data.objects:
            key=ob.name.removeprefix("Garage entry door ")
            if key!=ob.name and (key.startswith(("leaf","pull","lever","latch")) or "plate leaf" in key):
                ob.matrix_world=swing @ ob.matrix_world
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
    rp.set_wb(5720,-9)
    bpy.context.scene.view_settings.exposure=exposure
    rp.render_to(str(folder/(name+'.png')),width,round(width*ratio))
