#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/verify-five-components.cpp" -o ./verify-components
python3 -B -u "$src/verify-five-components.py" "$inputs" --source "$src" \
  --executable ./verify-components --mode both --output initial.json
python3 -B -u "$src/verify-five-components.py" "$inputs" --source "$src" \
  --executable ./verify-components --mode both --output final.json \
  --more "$src/triple-prefix-extra.json.gz" --expect-closed
