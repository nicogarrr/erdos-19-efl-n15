#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
c++ -O3 -std=c++17 independent-domain.cpp -o "$T/d2"
"$T/d2" 3332000 1 exceptional > "$T/ind"
python3 check-colours.py "$T/ind"
c++ -O3 -std=c++17 a222-h8.cpp -o "$T/a"
for r in 0 1; do
 "$T/a" "$r" 4 0 -1 > "$T/fail" 2> "$T/out"
 test ! -s "$T/fail"; cmp "k5r.receipt.$r" "$T/out"
done
if [ "${1:-}" = --fresh ]; then
 c++ -O3 -std=c++17 domain.cpp -o "$T/d"
 c++ -O3 -std=c++17 colour.cpp -o "$T/c"
 "$T/d" 3332000 1 exceptional > "$T/domain"
 LC_ALL=C sort "$T/ind" > "$T/ind-sorted"
 LC_ALL=C sort "$T/domain" > "$T/domain-sorted"
 cmp "$T/ind-sorted" "$T/domain-sorted"
 "$T/c" < "$T/domain" > "$T/rebuilt"
 cmp W3332-exception.txt "$T/rebuilt"
fi
printf 'PASS h11/k7 3332 r<=1\n'
