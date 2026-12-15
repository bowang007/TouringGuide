"""Encode the study's Blender outputs separately from the December 9 tour."""
import argparse
import json
from pathlib import Path
import shutil

from PIL import Image

HERE = Path(__file__).resolve().parent
DEST = HERE.parents[2] / 'assets/study'
ROOMS = ('dining', 'office', 'bath', 'suite', 'living', 'bay')


def publish(work, stage):
    if stage == 'model':
        summary = json.loads((work / 'option.summary.json').read_text())
        if summary['black_atlases'] or summary['partial'] or not summary['tris']:
            raise ValueError('The model did not finish baking cleanly')
        shutil.copyfile(work / 'option.glb', DEST / 'option.glb')
        return
    target = DEST / stage
    target.mkdir(exist_ok=True)
    pano = stage == 'panos'
    for name in json.loads((HERE / 'pins.json').read_text()) if pano else ROOMS:
        with Image.open(work / stage / (name + '.png')) as image:
            if image.size != ((4096, 2048) if pano else (1800, 1200)):
                raise ValueError(f'Unexpected resolution for {name}: {image.size}')
            image.convert('RGB').save(target / (name + '.webp'), quality=88 if pano else 91, method=6)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('work', type=Path)
    parser.add_argument('stages', nargs='*', default=['option', 'original', 'panos', 'model'])
    args = parser.parse_args()
    for stage in args.stages:
        publish(args.work, stage)
