#!/usr/bin/env bash
# Start from the enclosed suite in the whole-house design.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
export BLENDER=${BLENDER:-blender}
R=tools/render
K=$R/study/openbath
E=$R/study/five
V=$R/.cache/study/five
I=$R/.cache/study/openbath
Z=assets/study/openbath
mkdir -p "$I/render" "$Z"
"$BLENDER" -b "$V/home.blend" --python-exit-code 1 -P "$K/design.py" -- "$I/open.blend"
"$BLENDER" -b "$I/open.blend" --python-exit-code 1 -P "$R/check_holes.py" | tee "$I/check.log"
grep -qx 'no holes' "$I/check.log"
"$R/gpu.sh" -b "$I/open.blend" --python-exit-code 1 -P "$K/shoot.py" -- "$I/render" 1536 82 suite open across bath angle shower seated basins reverse path property
"$R/gpu.sh" -b "$I/open.blend" --python-exit-code 1 -P "$K/shoot.py" -- "$I/render" 3680 54 door360 center360 shower360
node "$K/publish.cjs"
"$R/gpu.sh" -b "$I/open.blend" --python-exit-code 1 -P "$K/bake.py" -- --out "$I/suite.glb" --bake-dir "$I/bake" --only base,furniture,glass,wall --detail 1.5 --texel 82 --max-atlas 2048 --tex-budget 62 --samples 64 --webp-quality 91 --wb-int 5720,-9 --exposure-int 2.04
node "$K/unlit.cjs" "$I/suite.glb" "$Z/suite.glb"
node "$E/report.cjs"
