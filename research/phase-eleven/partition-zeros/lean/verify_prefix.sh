#!/usr/bin/env bash
set -eu
p=${MATHLAB_LEAN_ROOT:-/home/justin/mathlab-publication-20261126.yWdPBm}
q=${MATHLAB_PARTITION_SOURCE:-../../../../formal/MathLab/PartitionCounterexample}
export LEAN_PATH=".${LEAN_PATH:+:$LEAN_PATH}"
for d in "$p"/formal/.lake/packages/*/.lake/build/lib/lean; do
    LEAN_PATH="$LEAN_PATH:$d"
done
exe="${MATHLAB_LEAN:-$p/lean-4.35.0-linux/bin/lean}"
"$exe" --version
dep=MathLab/PartitionCounterexample
mkdir -p "$dep"
cp "$q"/{Arithmetic,RealZeroTests,Horner}.lean "$dep/"
sha256sum PrefixData.lean Prefix.lean "$dep"/{Arithmetic,RealZeroTests,Horner}.lean
for f in "$dep"/Arithmetic "$dep"/RealZeroTests "$dep"/Horner PrefixData Prefix; do
    "$exe" -j1 -o "$f.olean" "$f.lean"
done
