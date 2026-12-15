"""Render layout comparisons directly from Blender. Coordinates in plan feet."""
import argparse
from pathlib import Path
import sys
import math
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import render_panos as rp
from bl import lighting
from bl.common import ft2bl, FT
from bl.rev19.kit import bbox
from mathutils import Matrix

# An orthographic square uses the exact same center as primary/plan.js.
SHOTS = {
    'plan': ((4.975, 16, 23.6535), None, 9.52, 2.25),
    'entry': ((7.53, 5.05, 20.19), (4.67, 3.19, 26.5), 96, 2.38),
    'row': ((6.92, 4.95, 19.47), (4.97, 3.05, 26.90), 88, 2.20),
    'row_sinks': ((4.48, 4.66, 27.81), (4.62, 3.30, 19.00), 89, 2.32),
    'house': ((19.71, 24, 26.0), None, 43.2, 1.69),
    'garden': ((25.06, 5.00, 12.0), (28.96, 3.41, 1.50), 87, 1.24),
    'foyer': ((20.16, 4.25, 45.65), (15.7, 3.1, 39.15), 84, 1.73),
    'kitchen': ((20.01, 5.08, 24.82), (30.13, 3.43, 18.56), 93, 1.23),
    'route': ((29.75, 15, 8.8), None, 22.0, 1.51),
    'junction': ((18.25, 15, 30.38),None,10.4,2.1),
    'laundry': ((18.25, 15, 30.38),None,10.4,2.1),
    'turn': ((8.93, 4.95, 19.65), (4.35, 3.10, 23.58), 91, 2.12),
    'basins': ((1.63, 4.99, 22.02), (9.35, 3.36, 25.20), 84, 2.36),
    'linen': ((20.33, 4.60, 24.55), (18.96, 3.70, 15.86), 71, 1.72),
    'cabinet': ((24.19, 4.91, 21.16), (18.77, 3.57, 16.10), 83, 1.70),
    'crossing': ((19.86, 15, 18.21),None,15.85,1.9),
}


def door_test():
    # Hold the garage door halfway through its swing. Compare D17 at 90 degrees
    # (current) or fully parked against the north wall (alternative).
    poses = {}
    for prefix,pivot,degrees in [('Garage entry door ',(21.171,31.753),80),
                                 ('Laundry closet door ',(15.492,31.354),-45)]:
        if prefix.startswith('Laundry') and 'Garden slider west liner' in bpy.data.objects:
            continue
        origin=ft2bl(pivot[0],0,pivot[1])
        rot=Matrix.Translation(origin) @ Matrix.Rotation(math.radians(degrees),4,'Z') @ Matrix.Translation(-origin)
        for ob in bpy.data.objects:
            if not ob.name.startswith(prefix):
                continue
            part=ob.name[len(prefix):]
            if part.startswith(('leaf','pull','lever','latch')) or 'plate leaf' in part:
                poses[ob] = ob.matrix_world.copy()
                ob.matrix_world=rot @ poses[ob]
    bpy.context.view_layer.update()
    for name in ('Garage entry door leaf','Laundry closet door leaf'):
        print('Door test',name, [round(float(v),3) for v in bbox(bpy.data.objects[name])])
    return poses
p=argparse.ArgumentParser()
p.add_argument('dest', type=Path)
p.add_argument('views', nargs='+',choices=SHOTS)
p.add_argument('--size', type=int,default=1800)
p.add_argument('--samples',type=int,default=112)
args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
args.dest.mkdir(parents=True,exist_ok=True)
rp.setup_cycles(args.samples,adaptive_min=min(24,args.samples))
rp.set_look('AgX - Base Contrast')
rp.png_output()
lighting.apply_balance()
cam=rp.make_camera()
for name in args.views:
    reset = door_test() if name=='laundry' else {}
    # The plan shows the shower stacked for entry. Show its closed position at eye level.
    for ob in bpy.data.objects:
        if ob.name.startswith(('B panel 1 ', 'B panel 2 ')):
            resting = ob.get('resting_y',ob.location.y)
            ob['resting_y'] = resting
            shift = 1.165 if ob.name.startswith('B panel 1 ') else 2.364
            ob.location.y = resting + (shift * FT if name == 'entry' else 0)
    eye, aim, field, exp=SHOTS[name]
    cam.location=ft2bl(*eye)
    if aim:
        cam.data.type='PERSP'
        cam.data.sensor_fit='HORIZONTAL'
        cam.data.angle=math.radians(field)
        cam.data.clip_start=.02
        direction=ft2bl(*aim)-cam.location
        cam.data.shift_y=direction.z/(2*direction.xy.length*math.tan(math.radians(field/2)))
        direction.z=0
        cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
        h=round(args.size*2/3)
    else:
        cam.data.type='ORTHO'
        cam.rotation_euler=(0,0,0)
        cam.data.shift_y=0
        cam.data.sensor_fit='HORIZONTAL'
        cam.data.ortho_scale=field*FT
        cam.data.clip_start=(eye[1]-3.85)*FT
        h=round(args.size*1.38) if name=='house' else args.size
    rp.set_wb(6020,-8) if name in ('entry','row','row_sinks','plan','turn','basins') else rp.set_wb(5450,-9)
    bpy.context.scene.view_settings.exposure=exp
    rp.render_to(str(args.dest/(name+'.png')),args.size,h)
    for ob, original in reset.items():
        ob.matrix_world=original
    bpy.context.view_layer.update()
