#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
for t in 8 9 10 11; do
  base="r$((11+t))-t${t}q10"
  python3 verify_q10_dense.py "$t" r11-t0q10-witnesses.tsv "$base-witnesses.tsv" | diff -s "$base-receipt.txt" -
done
