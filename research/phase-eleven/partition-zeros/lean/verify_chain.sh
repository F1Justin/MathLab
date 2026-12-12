#!/usr/bin/env bash
set -eu
p=${MATHLAB_LEAN_ROOT:-/home/justin/mathlab-publication-20261126.yWdPBm}
export LEAN_PATH=".${LEAN_PATH:+:$LEAN_PATH}"
for d in "$p"/formal/.lake/packages/*/.lake/build/lib/lean; do
    LEAN_PATH="$LEAN_PATH:$d"
done
exe="${MATHLAB_LEAN:-$p/lean-4.35.0-linux/bin/lean}"
"$exe" --version
sha256sum Graeffe.lean Kurtz.lean Terminal.lean SplitBack.lean
for f in Graeffe Kurtz Terminal SplitBack; do
    "$exe" -o "$f.olean" "$f.lean"
done
