#!/bin/sh
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT HUP INT TERM
sha256sum -c SHA256SUMS
python3 model441.py > "$D/plans441W.jsonl"; cmp plans441W.jsonl "$D/plans441W.jsonl"
python3 verify441.py plans441W.jsonl
python3 fixtures.py > "$D/fixtures.jsonl"; cmp fixtures.jsonl "$D/fixtures.jsonl"
python3 verify.py fixtures.jsonl witnesses.jsonl
if [ "${1-}" = --fresh ]; then
 python3 produce.py fixtures.jsonl > "$D/witnesses.jsonl"
 cmp witnesses.jsonl "$D/witnesses.jsonl"
 python3 verify.py fixtures.jsonl "$D/witnesses.jsonl"
fi
