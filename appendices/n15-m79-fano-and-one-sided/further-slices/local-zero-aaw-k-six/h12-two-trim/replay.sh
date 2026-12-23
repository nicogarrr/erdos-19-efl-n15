#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 -S verify.py
python3 -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 2
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd q0-guard
sha256sum -c SUPPLEMENT-SHA256SUMS --quiet
c++ -O3 -std=c++17 audit_guarded_q0.cpp -o "$tmp/replay-w"
"$tmp/replay-w" guarded_q0.tsv
python3 -S audit_A222211_p1.py
