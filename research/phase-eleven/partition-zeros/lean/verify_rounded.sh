#!/usr/bin/env bash
set -eu
p=${MATHLAB_LEAN_ROOT:-/home/justin/mathlab-publication-20261126.yWdPBm}
export LEAN_PATH=".${LEAN_PATH:+:$LEAN_PATH}"
for d in "$p"/formal/.lake/packages/*/.lake/build/lib/lean; do
    LEAN_PATH="$LEAN_PATH:$d"
done
exe="${MATHLAB_LEAN:-$p/lean-4.35.0-linux/bin/lean}"
"$exe" --version
if [ -f RoundedBoxes.lean ]; then
    box=RoundedBoxes.lean
else
    box=${MATHLAB_BOX_SOURCE:-../../../phase-nine/lean/RoundedBoxes.lean}
    cp "$box" RoundedBoxes.lean
fi
sha256sum RoundedBoxes.lean
"$exe" -j1 -o RoundedBoxes.olean RoundedBoxes.lean
if [ "${1:-}" = boxes ]; then exit 0; fi
sha256sum Rounded.lean
"$exe" -j1 -o Rounded.olean Rounded.lean
