#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-seven-centres.cpp" -o ./seven-centres
python3 -B -u "$src/verify-six-two-centres.py" "$inputs" --source "$src" \
  --executable ./seven-centres --output result.json --expect-closed
