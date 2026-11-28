#!/usr/bin/env bash
set -euo pipefail
node_dir=ComfyUI/Valhalla_Multi_Angle_Camera
python -m unittest discover -s "$node_dir/tests" -p 'test_*.py' -v
for js in "$node_dir"/web/*.js; do node --check "$js"; done
for test in "$node_dir"/tests/*.mjs; do node "$test"; done
