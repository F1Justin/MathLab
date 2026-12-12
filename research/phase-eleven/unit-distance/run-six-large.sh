#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-six-large.cpp" -o ./six-large
python3 -B -u "$src/verify-six-local.py" "$inputs" --source "$src" --executable ./six-large --output result.json
