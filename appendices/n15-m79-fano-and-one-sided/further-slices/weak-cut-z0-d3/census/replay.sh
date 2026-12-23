#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
G=${GENBG:-nauty-genbg}
sha256sum -c SHA256SUMS
C=$(mktemp -d)
trap 'rm -rf "$C"' EXIT
${CXX:-c++} -std=c++17 -O3 -Wall -Wextra check_g6_weak.cpp -o "$C/check_g6_weak"
if [ "$#" = 0 ]; then set -- {0..63}; fi
for i in "$@"; do
    [[ "$i" =~ ^([0-9]|[1-5][0-9]|6[0-3])$ ]]
    path=$(printf 'receipts/shard-%02d.txt' "$i")
    { "$G" -Z1 -d1:3 -D3:3 15 13 39:39 "$i/64" | "$C/check_g6_weak" 0 3 --quiet; } >"$C/log" 2>&1
    diff -u <(grep '^seen=' "$path") <(grep '^seen=' "$C/log")
    printf 'shard %s/64: ' "$i"; grep '^seen=' "$C/log"
done
