#!/usr/bin/env bash
set -eu
date -u
source_root=publication/main/research
g++ -std=c++17 -O3 -Wall -Wextra -pedantic \
  "$source_root/phase-eleven/quartic-colouring/cayley/check_binary_seven.cpp" -o "$TMPDIR/check_binary_seven"
"$TMPDIR/check_binary_seven"
python3 -B -c 'import flint; print("python-flint", flint.__version__)'
for k in $(seq 65 80); do
  python3 -B "$source_root/phase-ten/schubert/check_bounded_convolution.py" \
    --second "$k" --floor "$((2*k))"
done
date -u
