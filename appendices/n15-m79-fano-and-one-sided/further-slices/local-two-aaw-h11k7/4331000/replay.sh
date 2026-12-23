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
python deferred_check.py
python residual.py domain > "$T/domain"
cmp residual-inputs.jsonl "$T/domain"
python residual.py verify residual-witnesses.jsonl
if [ "${1-}" = --fresh ];then
 python residual.py solve > "$T/w"
 python residual.py verify "$T/w"
 cmp residual-witnesses.jsonl "$T/w"
fi
