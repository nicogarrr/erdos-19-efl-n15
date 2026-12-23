#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
c++ -O3 -std=c++17 scan-h8k3.cpp -o "$T/a"
c++ -O3 -std=c++17 a222-h8.cpp -o "$T/a222"
for r in 0 1; do
 for tag in 0 1 2 3; do
  "$T/a" "$r" "$tag" 0 -1 > "$T/fail" 2> "$T/out"
  test ! -s "$T/fail"; cmp "k3r.receipt.$r.$tag" "$T/out"
 done
 "$T/a222" "$r" 4 0 -1 > "$T/fail" 2> "$T/out"
 test ! -s "$T/fail"; cmp "k5r.receipt.$r" "$T/out"
done
printf 'PASS A h11/k4–5 r<=1\n'
