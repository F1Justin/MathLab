#!/usr/bin/env bash
# Run from the already built lean/ directory. This adds no project declarations.
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1 LAKE_NO_CACHE=1 NO_COLOR=1
export LEAN_PATH
LEAN_PATH=$(lake env printenv LEAN_PATH)
work=$(mktemp -d)
trap 'rm -f "$work"/{types,Base.lean,Project.lean,base,project}; rmdir "$work"' EXIT
date -u
lean --version
sha256sum "$0" Verify.lean
awk '
  /^example : / { active=1; sub(/^example : /, "#check (") }
  active && / := Erdos66\.[[:alnum:]_]+$/ {
    sub(/ := Erdos66\.[[:alnum:]_]+$/, ")"); active=0; n++; print; next
  }
  active { print }
  END { if (n != 9 || active) exit 1 }
' Verify.lean > "$work/types"
{
  echo 'module'
  echo 'import Mathlib.Analysis.SpecialFunctions.Log.Basic'
  echo 'import Mathlib.Data.Finset.NatAntidiagonal'
  echo 'import Mathlib.Data.Set.Card'
  echo 'import FormalConjecturesForMathlib.Combinatorics.Additive.Convolution'
  echo 'open Filter Finset AdditiveCombinatorics'
  echo 'open scoped Topology Classical'
  echo 'set_option pp.all true'
  cat "$work/types"
  echo '#print AdditiveCombinatorics.sumConv'
  echo '#print AdditiveCombinatorics.sumRep'
  echo '#print Set.indicatorOne'
  echo '#check (∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧'
  echo '    Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c))'
} > "$work/Base.lean"
sed '/^module$/a import FormalConjectures.ErdosProblems.«66»' "$work/Base.lean" > "$work/Project.lean"
cat "$work/Base.lean"
echo '$ lean -j1 -DwarningAsError=true Base.lean'
lean -j1 -DwarningAsError=true "$work/Base.lean" | tee "$work/base"
echo '$ lean -j1 -DwarningAsError=true Project.lean'
lean -j1 -DwarningAsError=true "$work/Project.lean" > "$work/project" || { cat "$work/project"; exit 1; }
test -s "$work/base"
sha256sum "$work/base" "$work/project"
diff -u "$work/base" "$work/project"
echo 'Identical pp.all output for all nine assigned types, three definitions and the upstream target with and without the project import.'
date -u
