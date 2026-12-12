#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-seven-four.cpp" -o ./seven-four
python3 -B -u "$src/verify-six-two-centres.py" "$inputs" --source "$src" \
  --executable ./seven-four --output result.json --expect-closed
