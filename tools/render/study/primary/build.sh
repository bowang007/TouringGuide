#!/usr/bin/env bash
# Run after the parent study. Keep the original tour and the six-room comparison intact.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
render=tools/render
work=$render/.cache/study
out=$work/primary
source_dir=$render/study/primary
export BLENDER=${BLENDER:-blender}
mkdir -p "$out"
function bath_gpu_render() {
    "$render/gpu.sh" -b "$1" --python-exit-code 1 -P "$2" -- "${@:3}"
}
if [[ ${1:-} != --render-existing ]]; then
    "$BLENDER" -b "$work/option.blend" --python-exit-code 1 -P "$source_dir/fit.py" -- "$out/primary.blend"
fi
"$BLENDER" -b "$out/primary.blend" --python-exit-code 1 -P "$render/check_holes.py" | tee "$out/holes.log"
grep -qx 'no holes' "$out/holes.log"
bath_gpu_render "$out/primary.blend" "$source_dir/shoot.py" "$out/option"
bath_gpu_render "$render/.cache/house_v20.blend" "$source_dir/shoot.py" "$out/original"
bath_gpu_render "$out/primary.blend" "$render/render_panos.py" --nodes A0,S1 --width 4096 --samples 112 \
    --adaptive-min 32 --pins "$source_dir/pins.json" --out "$out/panos"
# These two model regions include all the primary bath objects, including south wall trims.
bath_gpu_render "$out/primary.blend" "$render/bake_web.py" --out "$out/bath.glb" --bake-dir "$out/bake" \
    --groups '^(base|furniture|decor_high|ceiling|wall|glass)__0_[12]$' --detail 2 --max-atlas 2048 \
    --tex-budget 86 --samples 128 --wb-int 5705,-11.1 --exposure-int 1.133
"${PY:-$render/.cache/venv/bin/python}" "$source_dir/publish.py" "$out"
