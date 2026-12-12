#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-six-low-list.cpp" -o ./six-low-list
./six-low-list | tee low-list.txt
python3 -B -u "$src/verify-six-low-pairs.py" "$inputs" --source "$src" --output result.json --expect-closed
