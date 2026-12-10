#!/usr/bin/env bash
set -euo pipefail

log="no45-eight-ternary-fast-baselines-kanako.log"
test ! -e "$log"
systemctl --user show mathlab-phase-nine.service -p ActiveState -p MainPID
if systemctl --user is-active --quiet mathlab-phase-nine.service; then
    exit 3
fi

set +e
python3 -B run_on_kanako.py --work "$PWD" -- bash -c '
    set -euo pipefail
    sha256sum joint_suffix_moments.txt prepare_no45_eight_ternary_tail.py prepare_no45_eight_243.py verify_no45_eight_ternary_fast.cpp
    g++ -O3 -std=c++20 -Wall -Wextra -Werror verify_no45_eight_ternary_fast.cpp -o verify_no45_eight_ternary_fast
    for mode in no81 81-long; do
        python3 -B prepare_no45_eight_243.py joint_suffix_moments.txt "$mode" > "$mode-original.txt"
        test "$(sed -n "3p" "$mode-original.txt")" = "3 0 5"
        {
            sed -n "1p" "$mode-original.txt"
            echo 1
            sed -n "3,10p" "$mode-original.txt"
        } > "$mode-first-shape.txt"
        sha256sum "$mode-original.txt" "$mode-first-shape.txt"
        ./verify_no45_eight_ternary_fast < "$mode-first-shape.txt"
        echo "$mode first template exit=0"
    done
' 2>&1 | tee "$log"
status="$PIPESTATUS"
printf 'baseline cross-check exit=%s\n' "$status" | tee -a "$log"
exit "$status"
