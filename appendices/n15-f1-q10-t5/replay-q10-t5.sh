#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
p=r11-t0q10-witnesses.tsv
w=r16-t5q10-witnesses.tsv
for ((lo=0;lo<5021;lo+=400)); do
  hi=$((lo+400)); start=$((lo*800)); stop=$((start+320000))
  if ((hi>5021)); then hi=5021; stop=4111034; fi
  python3 verify_q10_dense_shards.py 5 "$w" coverage "$p" "$lo" "$hi" "$d/coverage-$lo.seen" & pid=$!
  rc=0
  python3 verify_q10_dense_shards.py 5 "$w" literal-owners "$start" "$stop" > "$d/literal-$start.receipt" || rc=1
  wait "$pid" || rc=1
  ((rc==0))
done
python3 verify_q10_dense_shards.py 5 "$w" union "$d"/coverage-*.seen | diff -s r16-t5q10-coverage-receipt.txt -
python3 verify_q10_dense_shards.py 5 "$w" reconcile "$d"/literal-*.receipt | diff -s r16-t5q10-literal-receipt.txt -
