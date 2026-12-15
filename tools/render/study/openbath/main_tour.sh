#!/usr/bin/env bash
# Update the actual walk-through, starting from the December 9 house. Run from any directory.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
export BLENDER=${BLENDER:-blender}
R=tools/render
K=$R/study/openbath
J=$R/.cache/study/bedroom
PY=${PY:-$R/.cache/venv/bin/python}
release=${1:-2026-12-15d}
mkdir -p "$J"
original=$R/.cache/house_v20.blend
if [[ ! -f "$original" ]]; then
    "$BLENDER" -b --factory-startup --python-exit-code 1 -P "$R/build_scene.py" -- \
        --strict --architect-suite --out "$original"
fi
"$BLENDER" -b "$original" --python-exit-code 1 -P "$K/tour.py" -- "$J/house.blend"
"$BLENDER" -b "$J/house.blend" --python-exit-code 1 -P "$R/check_holes.py" | tee "$J/check.log"
grep -qx 'no holes' "$J/check.log"

# Keep every stop that still fits. Test routes against the new scene before installing them.
"$PY" "$K/web.py"
"$BLENDER" -b "$J/house.blend" --python-exit-code 1 -P "$R/place_sweeps.py" -- \
    --keep "$R/data/sweeps.json" --max-sweeps 50 --out "$J/stops.json" --overlay "$J/collision.png"
"$PY" "$R/apply_sweeps.py" --sweeps "$J/stops.json" --check
cp "$J/stops.json" "$R/data/sweeps.json"
"$PY" "$R/apply_sweeps.py"
"$PY" tools/web/dimension_plan.py

render_suite() {
    "$R/gpu.sh" -b "$J/house.blend" --python-exit-code 1 -P "$1" -- "${@:2}"
}
views=(A0 S1 S0 C0 P0 P4 T2 H3 P2 P3 P5)
distant=(B2 A1 H0 H4 K0 K1 K2 K3 K4 K5 D0 D1 L0 L3 X0 X1)
views+=("${distant[@]}")
render_suite "$K/panoramas.py" "$J/panos" "${views[@]}"
"$PY" "$K/sightlines.py" "$J/panos" "${distant[@]}"
render_suite "$K/shoot.py" "$J/now" 1280 42 landing hall suite
"$PY" "$K/compare.py" "$J"
render_suite "$R/render_heroes.py" --only A0 --out "$J/heroes" --width 2400 --samples 96
render_suite "$R/bake_web.py" --out "$J/bath.glb" --bake-dir "$J/bake" \
    --groups '^(base|furniture|decor_high|ceiling|wall|glass)__0_[012]$' --detail 2 \
    --max-atlas 2048 --tex-budget 113 --samples 128 --wb-int 5705,-11.1 --exposure-int 1.133

# Use the original GLB so repeated runs always retain the same unaffected surfaces.
"$PY" -B - "$J" <<'PY'
import sys
from pathlib import Path
from tools.render.study.primary.publish import combined_model
p = Path(sys.argv[1])
combined_model(p, Path('assets/study/original/house.glb'), p/'house.glb', (0, 1, 2))
PY
cp "$J/house.glb" assets/model/house.glb
"$PY" tools/web/publish_panos.py "$J/panos" --only "$(IFS=,; echo "${views[*]}")"
"$PY" tools/web/publish_design.py "$J/heroes"
"$PY" tools/web/build_site_data.py --version "$release"
"$PY" tools/web/dimension_plan.py --check
"$PY" tools/web/build_site_data.py --check --version "$release"
