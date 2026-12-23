#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
p=r11-t0q10-witnesses.tsv
w=r18-t7q10-witnesses.tsv
for ((lo=0; lo<5000; lo+=500)); do
  hi=$((lo+500)); if ((hi==5000)); then hi=5021; fi
  printf '%d\t%d\n' "$lo" "$hi"
done > "$d/windows"
while read -r lo hi; do
  python3 verify_q10_dense_shards.py 7 "$w" coverage "$p" "$lo" "$hi" "$d/coverage-$lo.seen"
done < "$d/windows"
python3 verify_q10_dense_shards.py 7 "$w" union "$d"/coverage-*.seen | diff -s r18-t7q10-coverage-receipt.txt -
for ((lo=0; lo<548812; lo+=55000)); do
  hi=$((lo+55000)); if ((hi>548812)); then hi=548812; fi
  python3 verify_q10_dense_shards.py 7 "$w" literal "$lo" "$hi" > "$d/literal-$lo.receipt"
done
python3 verify_q10_dense_shards.py 7 "$w" reconcile "$d"/literal-*.receipt | diff -s r18-t7q10-literal-receipt.txt -
