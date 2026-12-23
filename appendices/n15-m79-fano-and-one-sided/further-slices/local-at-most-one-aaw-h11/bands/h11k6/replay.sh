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
python3 w44sverify.py
if [ "${1:-}" = --fresh ]; then
 cp w44sdomain.py "$T/"
 c++ -O3 -std=c++17 w44s.cpp -o "$T/w"
 (cd "$T"; python3 w44sdomain.py; ./w < W44s.domain > W44s.witness)
 cmp W44s.witness "$T/W44s.witness"
fi
printf 'PASS A/W h11/k6 r<=1\n'
