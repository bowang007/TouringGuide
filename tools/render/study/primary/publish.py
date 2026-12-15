"""Publish the primary bath as a separate complete GLB and matched image pairs."""
import json
from pathlib import Path
import struct
import sys
from PIL import Image

DEST = Path(__file__).resolve().parents[4] / 'assets/study/primary'
DRACO = 'KHR_draco_mesh_compression'
WEBP = 'EXT_texture_webp'
CLASSES = ('furniture', 'base', 'wall', 'decor_high', 'glass', 'ceiling')
VIEWS = ('entry', 'soak', 'screen', 'vanity', 'above', 'plan')


def unpack_glb(path):
    # bake_web uses one Draco primitive per named group, a single buffer and WebP lightmaps.
    data = path.read_bytes()
    magic, version, size, jlen, tag = struct.unpack_from('<4sIII4s', data)
    assert (magic, version, size, tag) == (b'glTF', 2, len(data), b'JSON')
    doc = json.loads(data[20:20+jlen])
    length, chunk = struct.unpack_from('<I4s', data, 20+jlen)
    assert chunk == b'BIN\0' and length+28+jlen == size
    payload = data[28+jlen:]
    views = [payload[v.get('byteOffset', 0):v.get('byteOffset', 0)+v['byteLength']] for v in doc['bufferViews']]
    return doc, views


def parts(doc):
    result = {}
    for node in doc['nodes']:
        primitive, = doc['meshes'][node['mesh']]['primitives']
        pbr = doc['materials'][primitive['material']]['pbrMetallicRoughness']
        attrs = {**primitive['attributes'], 'indices': primitive['indices']}
        buffers = [primitive['extensions'][DRACO]['bufferView']]
        if 'baseColorTexture' in pbr:
            texture = doc['textures'][pbr['baseColorTexture']['index']]
            buffers.append(doc['images'][texture['extensions'][WEBP]['source']]['bufferView'])
        result[node['name']] = attrs, buffers
    return result


def combined_model(work, base=DEST.parent/'option.glb', destination=DEST/'primary.glb', regions=(1,2)):
    # Reuse geometry and lighting outside the affected regions without re-baking
    # the rest of the house. Replace both the payload and its bounds / index counts.
    report = json.loads((work/'bath.summary.json').read_text())
    assert report['partial'] and not report['black_atlases'] and report['tris'] > 0
    doc, chunks = unpack_glb(base)
    bath, new = unpack_glb(work/'bath.glb')
    old = parts(doc)
    changes = parts(bath)
    assert changes.keys() == {f'{c}__0_{n}' for c in CLASSES for n in regions}
    for group, (attributes, views) in changes.items():
        refs, original = old[group]
        assert attributes.keys() == refs.keys() and len(views) == len(original)
        for key, index in attributes.items():
            src = bath['accessors'][index]
            assert 'bufferView' not in src
            doc['accessors'][refs[key]] = src
        for i, j in zip(original, views):
            chunks[i] = new[j]
    binary = bytearray()
    for v, block in zip(doc['bufferViews'], chunks):
        v.update(byteOffset=len(binary), byteLength=len(block))
        binary.extend(block)
        binary.extend(b'\0' * (-len(binary) % 4))
    doc['buffers'][0]['byteLength'] = len(binary)
    js = json.dumps(doc, separators=(',', ':')).encode()
    js += b' ' * (-len(js) % 4)
    content = struct.pack('<4sIII4s', b'glTF', 2, 28+len(js)+len(binary), len(js), b'JSON')
    content += js + struct.pack('<I4s', len(binary), b'BIN\0') + binary
    destination.write_bytes(content)
    assert unpack_glb(destination)[1] == chunks
    print('Updated', len(changes), 'of', len(old), 'model groups')


def encode(work, stages=('option', 'original', 'panos')):
    for stage in stages:
        folder = DEST/stage
        folder.mkdir(exist_ok=True, parents=True)
        for name in ('A0', 'S1') if stage == 'panos' else VIEWS:
            with Image.open(work/stage/(name+'.png')) as im:
                if stage == 'panos':
                    assert im.size == (4096,2048)
                else:
                    assert im.size == (2100, 2100 if name in ('above','plan') else 1400)
                im.convert('RGB').save(folder/(name+'.webp'), quality=92, method=6)


if __name__ == '__main__':
    work = Path(sys.argv[1])
    if '--model' not in sys.argv:
        encode(work)
    if '--images' not in sys.argv:
        combined_model(work)
