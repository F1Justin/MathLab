#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-six-local.cpp" -o ./six-local
python3 -B -u "$src/verify-six-local.py" "$inputs" --source "$src" --executable ./six-local --output result.json --expect-closed
