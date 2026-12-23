#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -r "$T"' EXIT
python a-domain.py > "$T/a-domain"
cmp a-domain.tsv "$T/a-domain"
g++ -std=c++17 -O3 a11-3res.cpp -o "$T/a"
"$T/a" < "$T/a-domain" > "$T/fail" 2> "$T/result"
test ! -s "$T/fail"
cmp a-receipt.txt "$T/result"
python model441.py > "$T/quad"
cmp plans441W.jsonl "$T/quad"
python verify441.py "$T/quad"
python deferred_check.py
python residual.py domain > "$T/residual"
cmp residual-cases.jsonl "$T/residual"
python residual.py verify residual-witnesses.jsonl
python fixtures.py > "$T/fixtures"
cmp fixtures.jsonl "$T/fixtures"
python literal.py verify "$T/fixtures" witnesses.jsonl
if [ "${1-}" = '--fresh' ]; then
 python residual.py solve > "$T/sat"
 cmp residual-witnesses.jsonl "$T/sat"
 python integrated.py "$T/fixtures" > "$T/fresh"
 cmp witnesses.jsonl "$T/fresh"
 python literal.py verify "$T/fixtures" "$T/fresh"
fi
