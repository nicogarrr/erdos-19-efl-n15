#!/bin/bash
set -euo pipefail
u=$1
shape=$2
file=$3
prefix=d$u-$shape
count=$(wc -l < "$file.tsv")
./recount "$shape" "$file.tsv" | tee "$prefix-recount.log"
./absorb "$file.tsv" "$file.cert" 90 > "$prefix-absorb.log" 2> "$file-open.log" || test "$?" = 1
cat "$prefix-absorb.log"
./repair "$file.tsv" "$file.cert" "$file.repair" | tee "$prefix-repair.log"
python3 verify.py "$file.tsv" "$file.cert" "$file.repair" "$u" "$count" | tee "$prefix-verify.log"
