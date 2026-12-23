#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
p=r11-t0q10-witnesses.tsv
w=r17-t6q10-witnesses.tsv
for ((lo=0; lo<5000; lo+=500)); do
  hi=$((lo+500)); start=$((lo*420)); stop=$((start+210000))
  if ((hi==5000)); then hi=5021; stop=2120029; fi
  python3 verify_q10_dense_shards.py 6 "$w" coverage "$p" "$lo" "$hi" "$d/coverage-$lo.seen" & pid=$!
  rc=0
  python3 verify_q10_dense_shards.py 6 "$w" literal-owners "$start" "$stop" > "$d/literal-$start.receipt" || rc=1
  wait "$pid" || rc=1
  ((rc==0))
done
python3 verify_q10_dense_shards.py 6 "$w" union "$d"/coverage-*.seen | diff -s r17-t6q10-coverage-receipt.txt -
python3 verify_q10_dense_shards.py 6 "$w" reconcile "$d"/literal-*.receipt | diff -s r17-t6q10-literal-receipt.txt -
