#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -r "$T"' EXIT
python a-domain.py > "$T/ad"
cmp a-domain.tsv "$T/ad"
g++ -std=c++17 -O3 a-colour.cpp -o "$T/audit"
"$T/audit" < "$T/ad" > "$T/failures" 2> "$T/a"
test ! -s "$T/failures"
cmp a-receipt.txt "$T/a"
python w_literal.py domain > "$T/wd"
cmp w-domain.jsonl "$T/wd"
python w_literal.py verify w-witnesses.jsonl
python fixtures.py > "$T/fixtures"
cmp fixtures.jsonl "$T/fixtures"
python literal.py verify "$T/fixtures" witnesses.jsonl
if [ "${1-}" = '--fresh' ];then
 python w_literal.py solve > "$T/w"
 cmp w-witnesses.jsonl "$T/w"
 python produce.py "$T/fixtures" > "$T/literal"
 cmp witnesses.jsonl "$T/literal"
 python literal.py verify "$T/fixtures" "$T/literal"
fi
