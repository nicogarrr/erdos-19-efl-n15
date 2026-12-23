#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -r "$T"' EXIT
python a-orbits.py > "$T/orbits"
cmp a-orbits.tsv "$T/orbits"
g++ -std=c++17 -O3 a-cap3.cpp -o "$T/audit"
"$T/audit" < "$T/orbits" > "$T/fails" 2> "$T/a"
test ! -s "$T/fails"
cmp a-receipt.txt "$T/a"
python w-cap3.py > "$T/w"
cmp w-receipt.txt "$T/w"
python star.py domain > "$T/domain"
cmp star-cases.jsonl "$T/domain"
python star.py verify star-witnesses.jsonl
if [ "${1-}" = '--fresh' ]; then
 python star.py solve > "$T/sat"
 cmp star-witnesses.jsonl "$T/sat"
 python star.py verify "$T/sat"
fi
