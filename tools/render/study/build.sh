#!/usr/bin/env bash
# From a revision 20 source scene. All GPU scratch data and generated assets are isolated.
set -euo pipefail
cd "$(dirname "$0")/../../.."
render=tools/render
study=$render/study
work=$render/.cache/study
base=${1:-$render/.cache/house_v20.blend}
export BLENDER=${BLENDER:-blender}
mkdir -p "$work"
"$BLENDER" -b "$base" --python-exit-code 1 -P "$study/build.py" -- "$work/option.blend"
"$BLENDER" -b "$work/option.blend" --python-exit-code 1 -P "$render/check_holes.py" | tee "$work/holes.log"
grep -qx 'no holes' "$work/holes.log"
function render_study_scene() {
    "$render/gpu.sh" -b "$1" --python-exit-code 1 -P "$2" -- "${@:3}"
}
render_study_scene "$base" "$study/views.py" --out "$work/original"
render_study_scene "$work/option.blend" "$study/views.py" --out "$work/option"
render_study_scene "$work/option.blend" "$render/render_panos.py" --nodes D0,B4,A1,S0,LA,B3 \
    --width 4096 --samples 96 --adaptive-min 32 --pins "$study/pins.json" --out "$work/panos"
render_study_scene "$work/option.blend" "$render/bake_web.py" --out "$work/option.glb" \
    --bake-dir "$work/bake" --detail 2 --samples 128 --wb-int 5705,-11.1 --exposure-int 1.133
"${PY:-$render/.cache/venv/bin/python}" "$study/publish.py" "$work"
