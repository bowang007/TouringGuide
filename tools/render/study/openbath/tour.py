"""Apply just the accepted suite changes to the revision 20 house."""
from pathlib import Path
import json
import sys
import bpy

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from study.five import design as base
from study.openbath.design import update
from study.suite.design import parts, block, wood, drop, pocket, Z
from bl.rev19.kit import reshape
from bl.zones import baths_primary_mats as finish

def align_entry():
    # Align the opening with the closet back. The leaf parks west inside its
    # rear partition, clear of the vanity plumbing and the hall linen cabinet.
    drop('Suite study direct bath ', 'Suite study bath threshold',
         'Suite study vanity floor', 'Suite study closet south')
    reshape(parts['Suite study closet east'], z1=Z(60))
    block('closet south',-.2,29,60,64.32)
    pocket('direct bath',29,114,64,96,60,True,thickness=4.32)
    wood('bath threshold',64,96,59.98,64.34,0,.35,finish.marble())
    # The oak floor already runs continuously under the former tile extension.
    block('linen return',114,137.32,29.5,34.5)
    reshape(parts['Suite study vanity tile'],z0=Z(64.32))
    # Keep the downlight comfortably in front of the new header.
    base.shift(base.objects('can lens 9.0,17.2','can trim 9.0,17.2','can 9.0,17.2'),z=-.81)


def apply():
    # The shared bath stays at its original line in the main walkthrough.
    base.suite(hall=(20.778-13.585)*12)
    base.fixtures()
    bpy.context.view_layer.update()
    align_entry()
    bpy.context.view_layer.update()
    return update(move=30)

if __name__ == '__main__':
    out=Path(sys.argv[-1]).resolve()
    assert out.suffix=='.blend' and out!=Path(bpy.data.filepath).resolve()
    out.with_suffix('.json').write_text(json.dumps(apply(),indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=False)
