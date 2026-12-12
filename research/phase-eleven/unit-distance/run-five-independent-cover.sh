#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
shift 2
g++ -O3 -march=native -std=c++17 -Wall -Wextra "$src/verify-five-independent-cover.cpp" -o ./verify-independent
python3 -B -u "$src/verify-five-independent-cover.py" "$inputs" --source "$src" \
  --executable ./verify-independent --output independent-result.json "$@"
