#!/usr/bin/env bash
# Run from a verified Lean 4.33.1 tree. Replay with the toolchain's own kernel.
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1 LAKE_NO_CACHE=1 NO_COLOR=1
lean --version | grep -F 'version 4.33.1,'
sha256sum "$(lean --print-prefix)/bin/leanchecker" | awk '{print $1, " leanchecker"}'
sha256sum -c --quiet INPUTS.sha256
test -f .lake/build/lib/lean/Verify.olean
date -u
echo '$ lake env leanchecker --fresh -v Verify'
lake env leanchecker --fresh -v Verify
echo 'Replay from a fresh environment finished with exit status 0.'
date -u
