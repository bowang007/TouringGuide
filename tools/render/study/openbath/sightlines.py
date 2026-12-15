"""Limit distant panorama updates to the hall-facing portion of the 8K render.

The hall side of the suite is visible through several other doorways. Compute a
Cycles render region with padding in all directions. At sites without the original
lossless render, render the complete frame instead.
"""
import math
from pathlib import Path
import sys

W, H = 8192, 4096


def region(x, y, z):
    # Project the full hall elevation of the suite, including both jambs and the linen fronts.
    scale = W / (2 * math.pi)
    angles = [math.atan2(a-x, z-b) for a in (11.25, 11.90) for b in (12.5, 21.1)]
    distance = math.hypot(x-11.9, max(0, 12.5-z, z-21.1))
    left = math.floor(W/2 + min(angles)*scale) - 112
    right = math.ceil(W/2 + max(angles)*scale) + 112
    top = math.floor(H/2 - math.atan2(8-y, distance)*scale) - 112
    bottom = math.ceil(H/2 + math.atan2(y, distance)*scale) + 112
    assert 0 <= left < right <= W and 0 <= top < bottom <= H
    return left, top, right, bottom


def assemble(folder, keys):
    import json
    import numpy as np
    from PIL import Image
    for key in keys:
        frame = folder / (key + '.png')
        spec = json.loads((folder / (key + '.json')).read_text())
        if spec is None:
            assert Image.open(frame).size == (W, H)
            continue
        with Image.open(spec['source']) as raw, Image.open(folder / ('_region_' + key + '.png')) as patch:
            assert raw.size == (W, H)
            x, y, r, b = spec['box']
            assert (r-x, b-y) == patch.size
            # Blend in the overscan only. Everything inside the hall comes from the new scene.
            dy, dx = np.ogrid[:b-y, :r-x]
            edge = np.minimum(np.minimum(dx, r-x-1-dx), np.minimum(dy, b-y-1-dy))
            alpha = Image.fromarray(np.clip((edge-8)*5, 0, 255).astype('uint8'))
            result = raw.convert('RGB')
            result.paste(patch.convert('RGB'), (x, y), alpha)
            result.save(frame, compress_level=1)
            print(key, 'updated', patch.size, flush=True)


if __name__ == '__main__':
    assemble(Path(sys.argv[1]), sys.argv[2:])
