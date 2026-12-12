#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-six-two-centres.cpp" -o ./six-two-centres
python3 -B -u "$src/verify-six-two-centres.py" "$inputs" --source "$src" \
  --executable ./six-two-centres --output result.json --expect-closed
