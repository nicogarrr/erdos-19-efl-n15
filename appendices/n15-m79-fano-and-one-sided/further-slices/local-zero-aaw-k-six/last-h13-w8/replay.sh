#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
sha256sum -c SHA256SUMS --quiet
c++ -O3 -std=c++17 verify-w.cpp -o "$tmp/verify-w"
for x in 333 432; do
  if [[ "$x" == 333 ]]; then b=0; else b=1; fi
  xz -dc "w$x.bin.xz" > "$tmp/witnesses.bin"
  "$tmp/verify-w" "$b" "$tmp/witnesses.bin" > "$tmp/w$x.receipt"
  cmp "w$x.replay.txt" "$tmp/w$x.receipt"
  tail -1 "$tmp/w$x.receipt"
done
python3 -S verify.py
python3 -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 1
