#!/bin/sh
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT HUP INT TERM
python3 projection11.py > "$D/proj.jsonl"
cmp projection11.jsonl "$D/proj.jsonl"
python3 wguards.py > "$D/wguards-receipt.txt"
cmp wguards-receipt.txt "$D/wguards-receipt.txt"
python3 verify-a11.py
if [ "${1-}" = --fresh ]; then
 g++ -O3 -std=c++17 produce-a11.cpp -o "$D/produce"
 "$D/produce" < a11-candidates.tsv > "$D/a11-guard-witnesses.tsv" 2> "$D/a11-guard-receipt.txt"
 gzip -n -9 "$D/a11-guard-witnesses.tsv"
 cmp a11-guard-witnesses.tsv.gz "$D/a11-guard-witnesses.tsv.gz"
 cmp a11-guard-receipt.txt "$D/a11-guard-receipt.txt"
fi
