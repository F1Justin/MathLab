#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/augment-six-kempe.cpp" -o ./kempe
python3 -B -u "$src/augment-six-kempe.py" "$inputs" --source "$src" --executable ./kempe --output result.json --bank kempe.json.gz
