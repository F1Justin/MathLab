#!/usr/bin/env bash
# Run inside the project's assigned build environment, from any directory.
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C LEAN_NUM_THREADS=1 LAKE_NO_CACHE=1 NO_COLOR=1
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/{actual,listed,build,verify,expected,received}; rmdir "$tmp"' EXIT
printf 'UTC %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
lean --version
lake --version
if command -v sha256sum >/dev/null; then
  sha256sum --check --quiet INPUTS.sha256
else
  shasum -a 256 -c INPUTS.sha256 >/dev/null
fi
find . -type d \( -name .lake -o -name .git \) -prune -o -name '*.lean' -print |
  sed 's|^\./||' | sort > "$tmp/actual"
awk '$2 ~ /\.lean$/ {print $2}' INPUTS.sha256 | sort > "$tmp/listed"
diff -u "$tmp/listed" "$tmp/actual"
printf 'Verified source hashes and inventory, %s Lean files\n' "$(wc -l < "$tmp/actual")"
if grep -nE '(^|[^[:alnum:]_])(sorry|sorryAx|admit|axiom|implemented_by|unsafe|native_decide|ofReduceBool|ofReduceNat|trustCompiler|run_tac|elab|macro|extern)([^[:alnum:]_]|$)' *.lean Erdos66/*.lean FormalConjectures/ErdosProblems/*.lean FormalConjecturesForMathlib/*/*/*.lean; then
  echo "Disallowed construct found" >&2
  exit 1
fi
test "$(wc -l < "$tmp/actual")" -eq 203
printf 'Source scan clean\n'
if test -e .lake/build; then echo 'Project build directory already present'; else echo 'Project build directory absent'; fi
printf '$ lake build\n'
lake build 2>&1 | tee "$tmp/build"
if grep -iE '(^|[[:space:]])(warning|error):|⚠|✖' "$tmp/build"; then exit 1; fi
mathlib_rev=$(git -C .lake/packages/mathlib rev-parse HEAD)
printf 'Mathlib %s\n' "$mathlib_rev"
test "$mathlib_rev" = 56a005855ea17e0b0958f73ec801ae140b0a1679
git -C .lake/packages/mathlib diff --exit-code HEAD -- Mathlib Mathlib.lean
export LEAN_PATH
LEAN_PATH=$(lake env printenv LEAN_PATH)
printf '$ lean -j1 -DwarningAsError=true StatementCheck.lean\n'
lean -j1 -DwarningAsError=true StatementCheck.lean
printf '$ lean -j1 -DwarningAsError=true Verify.lean\n'
lean -j1 -DwarningAsError=true Verify.lean 2>&1 | tee "$tmp/verify"
awk '/^#print axioms / {printf "\047%s\047 depends on axioms: [propext, Classical.choice, Quot.sound]\n", $3}' Verify.lean > "$tmp/expected"
grep 'depends on axioms:' "$tmp/verify" > "$tmp/received"
test "$(wc -l < "$tmp/expected")" -eq 18
diff -u "$tmp/expected" "$tmp/received"
printf 'Axiom reports match the allowlist exactly\n'
printf 'UTC %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
