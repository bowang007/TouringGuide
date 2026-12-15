#!/usr/bin/env bash
# Compare the designs without changing the December 9 model or the first two studies.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
r=tools/render
src=$r/study/alternatives
work=$r/.cache/study/alternatives
mkdir -p "$work"
export BLENDER=${BLENDER:-blender}
function render_plan_views() {
    local model=$1 key=$2
    shift 2
    "$r/gpu.sh" -b "$model" --python-exit-code 1 -P "$src/render.py" -- "$work/$key" "$@" > "$work/$key.log" 2>&1
    tail -5 "$work/$key.log"
}
if [[ ${1:-all} != updated ]]; then
    render_plan_views "$r/.cache/house_v18.blend" row plan row row_sinks --size 1660 --samples 112
    render_plan_views "$r/.cache/house_v20.blend" original house garden foyer kitchen laundry --size 1760 --samples 96
fi
if [[ ${1:-all} != prior ]]; then
    "$BLENDER" -b "$r/.cache/study/primary/primary.blend" --python-exit-code 1 -P "$src/design.py" -- "$work/review.blend"
    "$BLENDER" -b "$work/review.blend" --python-exit-code 1 -P "$r/check_holes.py" | tee "$work/check.log"
    grep -qx 'no holes' "$work/check.log"
    render_plan_views "$work/review.blend" updated house plan entry garden foyer kitchen laundry --size 1760 --samples 96
fi
