#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
t=$(mktemp -d)
trap 'rm -rf -- "$t"' EXIT
G=${GENBG:-nauty-genbg}
L=${LABELG:-nauty-labelg}
${CXX:-c++} -O3 -Wall -Wextra -std=c++17 check_g6_weak.cpp -o "$t/check_g6_weak"
"$G" -Z1 -d3:3 -D3:3 13 13 39:39 > "$t/point-first.g6"
"$t/check_g6_weak" 2 3 < "$t/point-first.g6" > "$t/witnesses.tsv"
gzip -dc data/z2-d3.tsv.gz | cmp - "$t/witnesses.tsv"
"$G" -Z1 -d3:3 -D3:3 13 13 39:39 | python3 swap-incidence-roles.py > "$t/triple-first-swapped.g6"
for stage in point-first triple-first-swapped; do
  "$L" -q -g -faaaaaaaaaaaaabbbbbbbbbbbbb "$t/$stage.g6" | LC_ALL=C sort > "$t/$stage.canonical.g6"
  test "$(wc -l < "$t/$stage.canonical.g6")" -eq 2036
  test "$(uniq "$t/$stage.canonical.g6" | wc -l)" -eq 2036
done
cmp "$t/point-first.canonical.g6" "$t/triple-first-swapped.canonical.g6"
printf '%s  %s\n' 5de32850fe8dd09be47b7be9cc3aa1e63c869b058f9bc470e9f519a001e19f86 "$t/point-first.canonical.g6" | sha256sum -c
