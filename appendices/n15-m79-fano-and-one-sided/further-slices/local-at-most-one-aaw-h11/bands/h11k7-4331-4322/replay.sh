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
c++ -O3 -std=c++17 scan-A322.cpp -o "$T/a322"
"$T/a322" 1 3 0 -1 > "$T/fail" 2> "$T/out"
test ! -s "$T/fail"; cmp A322.receipt "$T/out"
python3 w4331verify.py
if [ "${1:-}" = --fresh ]; then
 cp w4331domain.py "$T/"
 c++ -O3 -std=c++17 w4331.cpp -o "$T/w"
 (cd "$T"; python3 w4331domain.py; ./w < W4331.domain > W4331.witness)
 cmp W4331.witness "$T/W4331.witness"
fi
printf 'PASS A/W h11/k7 4331 and 4322 r<=1\n'
