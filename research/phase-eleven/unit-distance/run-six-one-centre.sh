#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-six-one-centre.cpp" -o ./six-one-centre
python3 -B -u "$src/verify-six-two-centres.py" "$inputs" --source "$src" \
  --executable ./six-one-centre --output result.json --expect-closed
