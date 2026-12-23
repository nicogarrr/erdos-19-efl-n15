#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
c++ -O3 -std=c++17 a222-h8.cpp -o "$T/a"
for r in 0 1; do
 "$T/a" "$r" 4 0 -1 > "$T/fail" 2> "$T/out"
 test ! -s "$T/fail"; cmp "k5r.receipt.$r" "$T/out"
done
python3 w4421verify.py
if [ "${1:-}" = --fresh ]; then
 cp w4421domain.py "$T/"
 c++ -O3 -std=c++17 w4421.cpp -o "$T/w"
 (cd "$T"; python3 w4421domain.py; ./w < W4421.domain > W4421.witness)
 cmp W4421.witness "$T/W4421.witness"
fi
printf 'PASS A/W h11/k7 4421 r<=1\n'
