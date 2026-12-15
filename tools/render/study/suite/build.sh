#!/usr/bin/env bash
# Rebuild the walk-through closet variant from the original December 9 model.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
export BLENDER=${BLENDER:-blender}
r=tools/render
q=$r/study/suite
f=$r/.cache/study/suite
mkdir -p "$f"
"$BLENDER" -b "$r/.cache/house_v20.blend" --python-exit-code 1 -P "$q/design.py" -- "$f/suite.blend"
"$BLENDER" -b "$f/suite.blend" --python-exit-code 1 -P "$r/check_holes.py" | tee "$f/check.log"
grep -qx 'no holes' "$f/check.log"
"$r/gpu.sh" -b "$f/suite.blend" --python-exit-code 1 -P "$q/shoot.py" -- "$f/render" 1560 108 dressing room entry reverse plan bedroom width36 width48
node "$q/publish.cjs"
node "$r/study/floor/report.cjs"
