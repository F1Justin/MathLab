#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
shift 2
g++ -O3 -march=native -std=c++17 -Wall -Wextra "$src/verify-five-components.cpp" -o ./verify-components
python3 -B -u "$src/verify-five-components.py" "$inputs" --source "$src" \
  --executable ./verify-components --output component-result.json "$@"
