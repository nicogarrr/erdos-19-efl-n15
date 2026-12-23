#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
c++ -O3 -std=c++17 a222-h8.cpp -o "$T/a222"
for r in 0 1; do
 "$T/a222" "$r" 4 0 -1 > "$T/fails" 2> "$T/counts"
 test ! -s "$T/fails"; cmp "k5r.receipt.$r" "$T/counts"
done
c++ -O3 -std=c++17 scan-h8k3.cpp -o "$T/aold"
for pair in 0:0 1:0 1:3; do
 r=${pair%:*}; tag=${pair#*:}
 "$T/aold" "$r" "$tag" 0 -1 > "$T/fails" 2> "$T/counts"
 test ! -s "$T/fails"; cmp "k3r.receipt.$r.$tag" "$T/counts"
done
python3 w441verify.py
if [ "${1:-}" = --fresh ]; then
 cp w441domain.py "$T/"
 c++ -O3 -std=c++17 w441.cpp -o "$T/w"
 (cd "$T"; python3 w441domain.py; ./w < W441.domain > W441.witness)
 cmp W441.witness "$T/W441.witness"
fi
printf 'PASS A/W h9/k5-6 r<=1\n' 
