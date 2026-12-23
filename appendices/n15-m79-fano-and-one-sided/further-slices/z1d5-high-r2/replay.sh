#!/bin/bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra -o "$work/sweep" z1d5-core.cpp
if [[ $# == 0 ]]; then set -- $(seq 1 34); fi
for i in "$@"; do
 [[ $i =~ ^[1-9][0-9]?$ && $i -le 34 ]]
 read -r a b c e < <(sed -n "${i}p" z1d5-cases.txt)
 "$work/sweep" "$a" "$b" "$c" "$e" > "$work/$i.out"
 cmp "$work/$i.out" "receipts/$i.out"
 printf '%s %s %s %s %s ' "$i" "$a" "$b" "$c" "$e"
 cat "$work/$i.out"
done
