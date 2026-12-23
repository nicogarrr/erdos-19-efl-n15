#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -r "$T"' EXIT
python orbits.py > "$T/orbits"
cmp a11-3res-orbits.tsv "$T/orbits"
g++ -std=c++17 -O3 a11-3res.cpp -o "$T/audit"
"$T/audit" < "$T/orbits" > "$T/fails" 2> "$T/a"
cmp a11-3res-fails.tsv "$T/fails"
cmp a11-3res-receipt.txt "$T/a"
python wguards.py > "$T/w"
cmp wguards-receipt.txt "$T/w"
python fixtures.py > "$T/inputs"
cmp fixtures.jsonl "$T/inputs"
python verify.py fixtures.jsonl witnesses.jsonl
if [ "${1-}" = '--fresh' ]; then
  python produce.py "$T/inputs" > "$T/out"
  python verify.py "$T/inputs" "$T/out"
  cmp witnesses.jsonl "$T/out"
fi
