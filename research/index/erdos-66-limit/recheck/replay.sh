#!/usr/bin/env bash
# Independent checks on the dependency closure of the eighteen declarations checked in Verify.lean.
set -euo pipefail
# Run from the project root.
export LC_ALL=C LEAN_NUM_THREADS=1 LAKE_NO_CACHE=1 NO_COLOR=1
export LEAN_PATH
LEAN_PATH=$(lake env printenv LEAN_PATH)
lean --version
for name in leanexport leanchecker leanchecker-paranoid lean4lean nanoda_bin con-leche con-ron lake; do
  if test -x "$(lean --print-prefix)/bin/$name"; then
    (cd "$(lean --print-prefix)/bin" && if command -v sha256sum >/dev/null; then
      sha256sum "$name"
    else shasum -a 256 "$name"; fi)
  fi
done
mapfile -t roots < <(awk '/^#print axioms / { print $3 }' Verify.lean)
test "${#roots[@]}" -eq 18
if [ "${EXPORT_ONLY:-0}" != 1 ]; then command -v nanoda_bin > /dev/null; fi
date -u
directory="$PWD/.lake/erdos66-replay"
mkdir -p "$directory"
cp nanoda.json "$directory/"
cd "$directory"
printf '$ leanexport Verify -- %s\n' "${roots[*]}"
leanexport Verify -- "${roots[@]}" > proof.ndjson
head -n 1 proof.ndjson
wc -c proof.ndjson
if command -v sha256sum >/dev/null; then sha256sum proof.ndjson; else shasum -a 256 proof.ndjson; fi
if [ "${EXPORT_ONLY:-0}" = 1 ]; then exit 0; fi
echo '$ nanoda_bin nanoda.json'
nanoda_bin nanoda.json 2>&1 | tee nanoda.log
grep -q 'declarations with no errors' nanoda.log
for result in "${roots[@]:0:10}"; do
  grep -Fq "theorem $result " nanoda.log
done
echo '$ leanchecker --from-export proof.ndjson'
leanchecker --from-export proof.ndjson
date -u
cd ../..
echo '$ lake check --paranoid --from-export .lake/erdos66-replay/proof.ndjson'
lake check --paranoid --from-export .lake/erdos66-replay/proof.ndjson 2>&1 | tee "$directory/paranoid.log"
test "$(grep -c 'kernel accepts the solution' "$directory/paranoid.log")" -eq 6
grep -F 'Uses axioms: propext, Quot.sound, Classical.choice' "$directory/paranoid.log" >/dev/null
date -u
