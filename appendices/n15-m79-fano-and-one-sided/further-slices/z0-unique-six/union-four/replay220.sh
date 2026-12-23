#!/bin/bash
set -euo pipefail
split -l 1000000 -d uq6-220.tsv uq6-220.block
for k in 00 01 02 03 04 05 06 07; do
  f=uq6-220.block$k
  offset=$((10#$k*1000000))
  ./colour "$f" "$f.cert" "$offset"
done
cat uq6-220.block{00,01,02,03,04,05,06,07}.cert > uq6-220.cert
