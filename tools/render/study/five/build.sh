#!/usr/bin/env bash
# Run from a checkout containing the original December 9 model and its textures.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
export BLENDER=${BLENDER:-blender}
r=tools/render
e=$r/study/five
v=$r/.cache/study/five
base=$r/.cache/house_v20.blend
mkdir -p "$v/render" "$v/reference"
"$BLENDER" -b "$base" --python-exit-code 1 -P "$e/design.py" -- "$v/home.blend"
"$BLENDER" -b "$v/home.blend" --python-exit-code 1 -P "$r/check_holes.py" | tee "$v/check.log"
grep -qx 'no holes' "$v/check.log"
"$r/gpu.sh" -b "$base" --python-exit-code 1 -P "$e/shoot.py" -- "$v/reference" 1512 64 property suite
cp "$v/reference/property.png" "$v/render/original.png"
cp "$v/reference/suite.png" "$v/render/architect.png"
"$r/gpu.sh" -b "$v/home.blend" --python-exit-code 1 -P "$e/shoot.py" -- "$v/render" 1440 72 suite path bath basins wc closet reverse turn property terrace out kitchen hub hall dining foyer office bay family front laundry
node "$e/publish.cjs"
"$r/study/openbath/build.sh"
