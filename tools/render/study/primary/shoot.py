"""Matched architectural views of the existing and proposed primary bath, in plan feet."""
import argparse
from pathlib import Path
import sys
import math
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import render_panos as rp
from bl import lighting
from bl.common import ft2bl, FT

CAMERAS = {
    'entry': ((7.53, 5.05, 20.19), (4.67, 3.19, 26.5), 96, 2.38),
    'soak': ((7.65, 4.98, 27.84), (2.74, 3.25, 21.37), 86, 2.15),
    'vanity': ((1.45, 4.88, 20.91), (9.48, 3.36, 24.35), 82, 2.43),
    'screen': ((8.80, 4.95, 19.63), (3.06, 3.04, 21.91), 93, 2.06),
    'plan': ((4.975, 16, 23.6535), None, 9.52, 2.25),
    'above': ((4.975, 10.87, 23.6535), None, 64, 2.21),
}
p = argparse.ArgumentParser()
p.add_argument('dest',type=Path)
p.add_argument('--pixels', type=int, default=2100)
p.add_argument('--samples', type=int, default=176)
p.add_argument('--views', nargs='+', choices=CAMERAS, default=CAMERAS)
args = p.parse_args(sys.argv[sys.argv.index('--')+1:])
args.dest.mkdir(parents=True, exist_ok=True)
rp.setup_cycles(args.samples, adaptive_min=min(args.samples,32))
rp.set_look('AgX - Base Contrast')
rp.png_output()
lighting.apply_balance()
cam = rp.make_camera()
cam.data.sensor_fit = 'HORIZONTAL'
for key in args.views:
    eye, target, field, exposure = CAMERAS[key]
    cam.location = ft2bl(*eye)
    if target:
        cam.data.type = 'PERSP'
        cam.data.clip_start = .02
        cam.data.angle = math.radians(field)
        direction = ft2bl(*target) - cam.location
        cam.data.shift_y = direction.z/(2*direction.xy.length*math.tan(math.radians(field/2)))
        direction.z = 0
        cam.rotation_euler = direction.to_track_quat('-Z','Y').to_euler()
    elif key == 'above':
        cam.data.type = 'PERSP'
        cam.data.angle = math.radians(field)
        cam.rotation_euler = (0,0,0)
        cam.data.shift_y = 0
        cam.data.clip_start = (eye[1]-7.34)*FT
    else:
        cam.data.type = 'ORTHO'
        cam.rotation_euler = (0,0,0)
        cam.data.shift_y = 0
        cam.data.ortho_scale = field * FT
        cam.data.clip_start = (eye[1]-3.85)*FT
    rp.set_wb(6020, -8)
    bpy.context.scene.view_settings.exposure = exposure
    rp.render_to(str(args.dest/(key+'.png')),args.pixels,round(args.pixels*2/3) if target else args.pixels)
