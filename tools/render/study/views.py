"""Matched Cycles perspectives. Use the same framing, exposure and lighting for both plans."""
import argparse
import math
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import render_panos as rp
from bl import lighting
from bl.common import ft2bl

# Camera and target in plan feet, horizontal view angle, exposure, white balance.
VIEWS = {
    'dining': ((25.1, 5.1, 19.9), (29.0, 3.3, 9), 96, 1.35, (5030, -16)),
    'office': ((12.75, 4.8, 33.52), (3.2, 2.90, 32.48), 89, 2.16, (5550, -15)),
    'bath': ((14.30, 5.22, 21.64), (10.7, 2.42, 24.52), 106, 2.74, (5080, 0)),
    'suite': ((7.35, 4.97, 13.85), (9.0, 3.5, 18.53), 97, 1.74, (5940, -11)),
    'living': ((25.15, 4.78, 10.78), (35.2, 3, 5.65), 83, 1.09, (5420, -12)),
    'bay': ((11.57, 4.65, 43.16), (6.73, 3.3, 52.5), 94, 0.94, (6610, 0)),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--width', type=int, default=1800)
    parser.add_argument('--samples', type=int, default=192)
    parser.add_argument('--only', nargs='+', choices=VIEWS, default=VIEWS)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    args.out.mkdir(parents=True, exist_ok=True)
    rp.setup_cycles(args.samples, adaptive_min=min(args.samples, 32))
    rp.set_look('AgX - Base Contrast')
    rp.png_output()
    lighting.apply_balance()
    cam = rp.make_camera()
    cam.data.type = 'PERSP'
    cam.data.sensor_fit = 'HORIZONTAL'
    for key in args.only:
        eye, aim, fov, exposure, wb = VIEWS[key]
        cam.location = ft2bl(*eye)
        cam.data.angle = math.radians(fov)
        # Keep verticals parallel with a shifted lens.
        direction = ft2bl(*aim) - cam.location
        cam.data.shift_y = direction.z / (2 * direction.xy.length * math.tan(math.radians(fov / 2)))
        direction.z = 0
        cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        rp.set_wb(*wb)
        bpy.context.scene.view_settings.exposure = exposure
        rp.render_to(str(args.out / (key + '.png')), args.width, round(args.width * 2 / 3))


main()
