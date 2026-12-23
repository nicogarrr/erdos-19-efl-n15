#!/bin/bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra -o "$work/sweep" z1d4-public.cpp
python3 verify-cases.py z1d4-cases.txt
if "$work/sweep" 7 0 0 2 negative > "$work/negative.out" 2>&1; then
  echo 'FAIL: corrupted witness accepted' >&2; exit 1
fi
grep -Fx 'INVALID literal witness' "$work/negative.out"
full=0
if [[ $# == 0 ]]; then full=1; set -- $(seq 1 131); fi
for i in "$@"; do
 [[ $i =~ ^[1-9][0-9]?[0-9]?$ && $i -le 131 ]]
 read -r a b c e < <(sed -n "${i}p" z1d4-cases.txt)
 DUMP_HARD=1 "$work/sweep" "$a" "$b" "$c" "$e" > "$work/$i.out" 2> "$work/$i.hard"
 cmp "$work/$i.out" "receipts/$i.out"
 if [[ ${CHECK_SLOW:-0} == 1 ]]; then
   "$work/sweep" "$a" "$b" "$c" "$e" slow > "$work/$i.slow"
   cmp "$work/$i.out" "$work/$i.slow"
 fi
 printf '%s %s %s %s %s ' "$i" "$a" "$b" "$c" "$e"
 cat "$work/$i.out"
done
if [[ $full == 1 ]]; then
  for i in $(seq 1 131); do cat "$work/$i.hard"; done > "$work/hard.txt"
  cmp "$work/hard.txt" hard-projects.txt
fi
python3 verify-hard.py hard-projects.txt
