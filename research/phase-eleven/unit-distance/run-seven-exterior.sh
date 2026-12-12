#!/bin/bash
set -euo pipefail
src=$1
inputs=$2
g++ -O3 -march=native -std=c++17 -Wall -Wextra -Werror "$src/planar-exterior/exterior-contact-edge-sieve.cpp" -o ./exterior-sieve
python3 -B -u "$src/planar-exterior/verify-seven-exterior-attachments.py" "$inputs" --source "$src" \
  --executable ./exterior-sieve --output result.json --expect-closed
