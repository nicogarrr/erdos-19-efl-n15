#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -r "$T"' EXIT
python a-222-domain.py > "$T/a222domain"
cmp a-222-domain.tsv "$T/a222domain"
g++ -std=c++17 -O3 a-cap3.cpp -o "$T/acap3"
"$T/acap3" < "$T/a222domain" > "$T/a3fails" 2> "$T/a3"
test ! -s "$T/a3fails"
cmp a-222-receipt.txt "$T/a3"
python a-322-domain.py > "$T/a322domain"
cmp a-domain.tsv "$T/a322domain"
g++ -std=c++17 -O3 a11-3res.cpp -o "$T/acap4"
"$T/acap4" < "$T/a322domain" > "$T/a4fails" 2> "$T/a4"
test ! -s "$T/a4fails"
cmp a-receipt.txt "$T/a4"
python w-cap3.py > "$T/w"
cmp w-receipt.txt "$T/w"
python model441.py > "$T/ww"
cmp plans441W.jsonl "$T/ww"
python verify441.py "$T/ww"
python plans.py > "$T/plans"
cmp plans3322.jsonl "$T/plans"
python star.py domain > "$T/star"
cmp star-cases.jsonl "$T/star"
python star.py verify star-witnesses.jsonl
python fixtures.py > "$T/fixtures"
cmp fixtures.jsonl "$T/fixtures"
python literal.py verify "$T/fixtures" witnesses.jsonl
if [ "${1-}" = '--fresh' ]; then
 python star.py solve > "$T/sat"
 cmp star-witnesses.jsonl "$T/sat"
 python integrated.py "$T/fixtures" > "$T/fresh"
 cmp witnesses.jsonl "$T/fresh"
 python literal.py verify "$T/fixtures" "$T/fresh"
fi
