#!/bin/sh
set -eu
cd "$(dirname "$0")"
temp_dir="$(mktemp -d)"
trap 'rm -f "$temp_dir/verify_grid_certificate"; rmdir "$temp_dir"' EXIT
shasum -a 256 -c INPUT-SHA256SUMS
"${CXX:-c++}" -O2 -std=c++17 verify_grid_certificate.cpp -o "$temp_dir/verify_grid_certificate"
"$temp_dir/verify_grid_certificate" 3 3 19 5 11 results/grid_m3_k3_start.txt results/grid_m3_k3_end.txt
"$temp_dir/verify_grid_certificate" 5 2 30 10 23 results/grid_m5_k2_start.txt results/grid_m5_k2_end.txt
