#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 w440verify.py
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
for r in 0 1; do
 c++ -O3 -std=c++17 "scan440a$r.cpp" -o "$T/a"
 "$T/a" "$r" 4 0 -1 > "$T/fails" 2> "$T/counts"
 test ! -s "$T/fails"; cmp "440a$r.receipt" "$T/counts"
done
if [ "${1:-}" = --fresh ]; then
 cp w440domain.py "$T/"
 c++ -O3 -std=c++17 w440.cpp -o "$T/w"
 (cd "$T"; python3 w440domain.py; ./w < W440.domain > W440.witness)
 cmp W440.witness "$T/W440.witness"
fi
printf 'PASS h8/k6 W and A\n'
