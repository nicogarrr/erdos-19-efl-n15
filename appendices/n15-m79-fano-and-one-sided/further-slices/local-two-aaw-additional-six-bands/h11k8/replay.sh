#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -r "$T"' EXIT
python a-orbits.py > "$T/a-orbits"
cmp a-orbits.tsv "$T/a-orbits"
g++ -std=c++17 -O3 a-three.cpp -o "$T/a"
"$T/a" < "$T/a-orbits" > "$T/fails" 2> "$T/res"
test ! -s "$T/fails"
cmp a-three-results.txt "$T/res"
python wcheck.py > "$T/w"
cmp w-receipt.txt "$T/w"
python fixtures.py > "$T/inputs"
cmp fixtures.jsonl "$T/inputs"
python literal.py verify "$T/inputs" witnesses.jsonl
if [ "${1-}" = '--fresh' ]; then
 python produce.py "$T/inputs" > "$T/witness"
 cmp witnesses.jsonl "$T/witness"
 python literal.py verify "$T/inputs" "$T/witness"
fi
