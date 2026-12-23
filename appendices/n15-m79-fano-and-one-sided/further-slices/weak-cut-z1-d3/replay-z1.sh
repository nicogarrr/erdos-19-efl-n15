#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
t=$(mktemp -d)
trap 'rm -rf -- "$t"' EXIT
G=${GENBG:-nauty-genbg}
L=${LABELG:-nauty-labelg}
${CXX:-c++} -O3 -Wall -Wextra -std=c++17 check_g6_weak.cpp -o "$t/check_g6_weak"
if [[ ${1:-} == --fixed ]]; then
  gzip -dc data/z1-d3.tsv.gz | cut -f1 > "$t/point-first.g6"
else
  "$G" -Z1 -d1:3 -D3:3 14 13 39:39 > "$t/point-first.g6"
fi
"$t/check_g6_weak" 1 3 < "$t/point-first.g6" > "$t/witnesses.tsv"
gzip -dc data/z1-d3.tsv.gz | cmp - "$t/witnesses.tsv"
"$L" -q -g -faaaaaaaaaaaaaabbbbbbbbbbbbb "$t/point-first.g6" | LC_ALL=C sort > "$t/forward.g6"
test "$(wc -l < "$t/forward.g6")" -eq 729322
test "$(uniq "$t/forward.g6" | wc -l)" -eq 729322
printf '%s  %s\n' b3b40a56aaacb636f644f9a2958bd8f61de066be2960dc92556b826e64e80972 "$t/forward.g6" | sha256sum -c
if [[ ${1:-} == --fixed ]]; then exit 0; fi
for i in {0..23}; do
  "$G" -Z1 -d3:1 -D3:3 13 14 39:39 "$i/24" | python3 swap-incidence-roles.py
done | "$L" -q -g -faaaaaaaaaaaaaabbbbbbbbbbbbb | LC_ALL=C sort > "$t/reversed.g6"
test "$(wc -l < "$t/reversed.g6")" -eq 729322
test "$(uniq "$t/reversed.g6" | wc -l)" -eq 729322
cmp "$t/forward.g6" "$t/reversed.g6"
