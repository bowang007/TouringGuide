"""Re-render just the rooms with changed geometry or a view across the suite door."""
from pathlib import Path
import json
import math
import sys
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import ft2bl,DATA_DIR
from bl import lighting
import render_panos as rp
from study.openbath.positions import STOPS
from study.openbath.sightlines import region, bath_region, W, H

# Exposure and white balance are held between neighboring panoramic views.
pins = {
    'A0':(2.25,5720,-9), 'S1':(2.22,5720,-9),
    'S0':(1.89,6005,-12.4), 'C0':(1.68,5578,-19.3),
    'P0':(1.926,6178,-11.3),'P4':(1.886,5878,-13.3),
    'T2':(1.554,5705,-8.7), 'H3':(1.254,5405,-14.7),
    'P2':(1.856,6778,-8.8), 'P3':(1.791,7078,-9.1), 'P5':(1.912,6478,-8.8),
}
sightlines = {
    'B2': (1.854, 6005, -2.7),
    'A1': (1.854, 5405, -2.7),
    'H0': (1.137, 5105, -18.8),
    'H4': (1.169, 5105, -18.9),
    'K0': (1.097, 4584, -24.8),
    'K1': (0.847, 4898, -20.8),
    'K2': (0.72, 5008, -17.7),
    'K3': (0.966, 4598, -24.4),
    'K4': (1.15, 4884, -22.1),
    'K5': (1.131, 4805, -21.9),
    'D0': (0.977, 4805, -20.9),
    'D1': (0.868, 4817, -18.5),
    'L0': (0.804, 5100, -13.9),
    'L3': (0.696, 5001, -14.3),
    'X0': (2.154, 6219, 2.1),
    'X1': (2.154, 6305, 3.3),
}
pins.update(sightlines)
params=sys.argv[sys.argv.index('--')+1:]
prior = None
if params[0] == '--previous':
    prior = Path(params[1]).resolve()
    params = params[2:]
out=Path(params[0]).resolve()
out.mkdir(parents=True,exist_ok=True)
nodes={n['id']:n for n in json.loads((Path(DATA_DIR)/'scene.json').read_text())['tour']['nodes']}
rp.setup_cycles(48,adaptive_threshold=.035,adaptive_min=8,tile_size=0)
rp.set_look('AgX - Base Contrast')
rp.png_output()
lighting.apply_balance()
cam=rp.make_camera()
rp.as_pano(cam)
scene=bpy.context.scene
for key in params[1:] or pins:
    x,y,z=nodes[key]['p']
    if key in STOPS:
        x,z,_,_=STOPS[key]
    cam.location=ft2bl(x,y,z)
    ev,kelvin,tint=pins[key]
    rp.set_wb(kelvin,tint)
    scene.view_settings.exposure=ev
    scene.cycles.samples=56 if key in ('A0','S1') else 28 if key in ('C0','S0','P0','T2') else 20
    path=out/(key+'.png')
    render = scene.render
    render.use_border = False
    cam.rotation_euler.z = 0
    if key in sightlines or prior:
        spec = None
        original = (prior or Path(DATA_DIR).parent/'.cache'/'panos') / path.name
        if original.exists():
            if prior:
                box, south = bath_region(x, y, z)
                if south:
                    cam.rotation_euler.z = math.pi
            else:
                box, south = region(x, y, z), False
            left, top, right, bottom = box
            render.use_border = render.use_crop_to_border = True
            render.border_min_x, render.border_max_x = left/W, right/W
            render.border_min_y, render.border_max_y = 1-bottom/H, 1-top/H
            scene.cycles.samples = 28 if prior else 48
            spec = dict(source=str(original.resolve()), box=box, south=south)
            path = out / ('_region_' + path.name)
        (out / (key + '.json')).write_text(json.dumps(spec))
    temp=out/('_part_'+path.name)
    rp.render_to(str(temp),W,H)
    temp.replace(path)
