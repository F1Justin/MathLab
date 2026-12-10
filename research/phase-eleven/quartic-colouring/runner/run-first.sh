#!/usr/bin/env bash
set -eu
command_path=publication/main/research/phase-eleven/quartic-colouring/runner/multitrack.py
old=../phase-eleven-01a25b36
date -u
python3 -B "$command_path" "$old/exact-polished-94.json" strict-94.json \
  --speed-cap 360 --include 54 136 --rounds 8
python3 -B "$command_path" "$old/exact-polished-81.json" strict-81.json \
  --speed-cap 360 --include 86 160 --rounds 8
python3 -B "$command_path" "$old/exact-polished-62.json" strict-62.json \
  --speed-cap 300 --include 40 86 --rounds 8
python3 -B "$command_path" "$old/best-84-3709.txt" strict-84.json \
  --speed-cap 360 --limit 160 --rounds 8
python3 -B "$command_path" "$old/best-58-1947.txt" strict-58.json \
  --speed-cap 300 --limit 160 --rounds 8
python3 -B "$command_path" "$old/seed-095.json" strict-94-from-95.json \
  --drop-extra 1 --speed-cap 420 --limit 420 --rounds 8
python3 -B "$command_path" "$old/seed-063-normal.json" strict-62-from-63.json \
  --drop-extra 1 --speed-cap 360 --limit 300 --rounds 8
date -u
