"""Matched camera views for the in-tour comparison with the previous open bathroom."""
from pathlib import Path
from math import radians
import sys

from PIL import Image

sys.dont_write_bytecode = True
render = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(render))
from pano_views import view

out = render.parents[1] / 'assets/design/primary'
out.mkdir(exist_ok=True)
job = Path(sys.argv[1])
for source, label in [('prior', 'before'), ('now', 'after')]:
    frame = job / source / 'suite.png'
    if frame.exists():
        with Image.open(frame) as plan:
            plan.convert('RGB').save(out/f'plan-{label}.webp', quality=92, method=5)
    # The previous frames stay archived if only the new house is available.
    pano = (Path(sys.argv[2]) if len(sys.argv)>2 else None) if source=='prior' else job
    if pano is None:
        continue
    with Image.open(pano/'panos'/'A0.png') as raw:
        sphere = raw.convert('RGB')
        for name, yaw, pitch, fov in [('vanity',73,-18,92), ('door',42,-16,94)]:
            image = view(sphere, radians(yaw), radians(pitch), fov, 2560, 1680)
            image.resize((1280,840), Image.LANCZOS).save(out/f'{name}-{label}.webp',quality=92,method=5)
