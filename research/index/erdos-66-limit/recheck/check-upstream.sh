#!/usr/bin/env bash
# Usage: bash check-upstream.sh BUILT_4_33_1_PORT CLEAN_FORMAL_CONJECTURES
# Reference checkout: google-deepmind/formal-conjectures at 79ee62f15b78fb47d33c4193315bdec9fa708bf0.
# Prerequisites: Git, Python 3, Lean 4.33.1 and the upstream Lake dependencies.
set -euo pipefail
die() { printf '%s\n' "$*" >&2; exit 1; }
[[ $# == 2 ]] || die "Usage: $0 BUILT_4_33_1_PORT CLEAN_FORMAL_CONJECTURES"
port=$(cd -P -- "$1" && pwd)
cd -P -- "$2"
unset LEAN_PATH LEAN_SRC_PATH
export NO_COLOR=1 GIT_OPTIONAL_LOCKS=0
[[ $(git rev-parse --show-toplevel) == "$PWD" ]] || die "Expected the upstream repository root"
dirty=$(git status --porcelain)
[[ -z $dirty ]] || die "Expected a clean upstream checkout"
printf 'Formal Conjectures %s\n' "$(git rev-parse HEAD)"
lean --version | grep -F 'version 4.33.1,'

tmp=$(mktemp -d "${TMPDIR:-/tmp}/erdos66.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
lib="$port/.lake/build/lib/lean"
[[ -d $lib/Erdos66 && -f $lib/Erdos66.olean ]] || die "Build the 4.33.1 port first"
# Never add the port's library root to LEAN_PATH. It contains names also used upstream.
mkdir "$tmp/overlay"
ln -s "$lib/Erdos66" "$tmp/overlay/Erdos66"
for file in "$lib"/Erdos66.{olean,olean.private,olean.server,ilean,ir}; do
  if [[ -f $file ]]; then ln -s "$file" "$tmp/overlay/"; fi
done

python3 -IB - "$port" "$tmp" <<'PY'
import json, re, subprocess, sys
from pathlib import Path

port, tmp = map(Path, sys.argv[1:])
for root in (Path.cwd(), port):
    if (root / 'lean-toolchain').read_text().strip() != 'leanprover/lean4:v4.33.1':
        sys.exit('Expected Lean 4.33.1 in both projects')
    packages = json.loads((root / 'lake-manifest.json').read_bytes())['packages']
    if [p['rev'] for p in packages if p['name'] == 'mathlib'] != ['0df444a360eaa60ab8c11dca51a86af692955474']:
        sys.exit('Unexpected Mathlib revision')

problem = Path('FormalConjectures/ErdosProblems/66.lean')
defs = Path('FormalConjecturesForMathlib')
for path, blob in [
    (problem, '43a23e3e77b0427450514b3954c1bc2c7a5329b9'),
    (defs / 'Algebra/Group/Indicator.lean', '9da52a928d03864f4b012662c0941b40e4888946'),
    (defs / 'Combinatorics/Additive/Convolution.lean', 'cb534ea66bd32dca892aa972e72b1bea83e58554'),
]:
    if subprocess.check_output(['git', 'hash-object', '--no-filters', path], text=True).strip() != blob:
        sys.exit(f'Upstream source changed: {path}')
    if path != problem and path.read_bytes() != (port / path).read_bytes():
        sys.exit(f'Definition file differs: {path}')
    print(blob, path)

# Keep the upstream imports, namespace, question text and declaration. Omit the
# catalogue's open-status annotation and replace only the missing proof.
original = problem.read_text(encoding='utf-8')
bridge = (port / problem).read_text(encoding='utf-8')
context = 'namespace Erdos66\n\nopen Filter AdditiveCombinatorics\nopen scoped Topology\n'
head, question = original.split(context)
_, implementation = bridge.split(context)
doc, target = question.split('@[category research open, question, AMS 11]\n')
statement, _ = target.split(' := by\n', 1)
helpers, answer = implementation.split('\ntheorem erdos_66 :')
helpers = helpers.rsplit('/--', 1)[0].rstrip() + '\n'
signature, body = ('theorem erdos_66 :' + answer).split(' := by\n', 1)
if statement != signature or not statement.startswith('theorem erdos_66 :'):
    sys.exit('The port changed the upstream declaration')
head = head.replace('public import FormalConjecturesUtil\n',
                    'public import FormalConjecturesUtil\npublic import Erdos66\n')
proof, _ = body.split('\nend Erdos66')
source = head + context + helpers + doc + statement + ' := by\n' + proof
source += '''
/-- Every positive constant can be prescribed before choosing the set. -/
theorem erdos_66.variants.prescribed_limit (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, A.Infinite ∧ (∀ a ∈ A, 0 < a) ∧
      Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) :=
  prescribed_sumRep c hc

end Erdos66
'''
if re.search(r'\b(sorry|sorryAx|admit|axiom|implemented_by|unsafe|native_decide)\b', source):
    sys.exit('Forbidden construct in the assembled file')
names = ['Erdos66.' + n for n in ('sumRep_eq_ncard', 'prescribed_sumRep',
                                  'erdos_66', 'erdos_66.variants.prescribed_limit')]
source += ''.join(f'\n#check {name}\n#print axioms {name}\n' for name in names)
(tmp / 'CheckUpstream.lean').write_text(source, encoding='utf-8')
(tmp / 'expected').write_text(''.join(
    f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]\n" for n in names))
print('Upstream statement matched verbatim in namespace Erdos66')
PY

lake --wfail build +FormalConjecturesUtil
[[ $(git -C .lake/packages/mathlib rev-parse HEAD) == 0df444a360eaa60ab8c11dca51a86af692955474 ]] ||
  die "Unexpected upstream Mathlib checkout"
upstream_path=$(lake env printenv LEAN_PATH)
[[ ":$upstream_path:" != *":$lib:"* ]] || die "The upstream search path contains the port"
export LEAN_PATH="$tmp/overlay:$upstream_path"
lean -j1 -DwarningAsError=true -R "$tmp" "$tmp/CheckUpstream.lean" 2>&1 | tee "$tmp/output"
grep -F 'depends on axioms:' "$tmp/output" > "$tmp/actual"
diff -u "$tmp/expected" "$tmp/actual"
git diff --exit-code HEAD -- .
printf 'All four declarations passed the exact three-axiom check.\n'
