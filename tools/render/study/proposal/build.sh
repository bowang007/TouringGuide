#!/usr/bin/env bash
# Build the proposal from the saved sliding-glass study.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
export BLENDER=${BLENDER:-blender}
r=tools/render
a=$r/study/alternatives
b=$r/study/proposal
p=$r/.cache/study/alternatives/review.blend
n=$r/.cache/study/proposal
mkdir -p "$n"
"$BLENDER" -b "$p" --python-exit-code 1 -P "$b/design.py" -- "$n/proposal.blend"
"$BLENDER" -b "$n/proposal.blend" --python-exit-code 1 -P "$r/check_holes.py" | tee "$n/check.log"
grep -qx 'no holes' "$n/check.log"
"$r/gpu.sh" -b "$p" --python-exit-code 1 -P "$a/render.py" -- "$n/before" turn linen cabinet --size 1536 --samples 80
"$r/gpu.sh" -b "$n/proposal.blend" --python-exit-code 1 -P "$a/render.py" -- "$n/after" plan turn basins linen cabinet entry crossing house --size 1760 --samples 100
node "$b/report.cjs"
