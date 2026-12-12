#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-six-small.cpp" -o ./six-small
python3 -B -u "$src/verify-six-small.py" "$inputs" --source "$src" --executable ./six-small --output result.json
