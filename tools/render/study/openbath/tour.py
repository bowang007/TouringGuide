"""Apply just the accepted suite changes to the revision 20 house."""
from pathlib import Path
import json
import sys
import bpy

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from study.five import design as base
from study.openbath.design import update

def apply():
    # The shared bath stays at its original line in the main walkthrough.
    base.suite(hall=(20.778-13.585)*12)
    base.fixtures()
    bpy.context.view_layer.update()
    return update()

if __name__ == '__main__':
    out=Path(sys.argv[-1]).resolve()
    assert out.suffix=='.blend' and out!=Path(bpy.data.filepath).resolve()
    out.with_suffix('.json').write_text(json.dumps(apply(),indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=False)
