#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
c++ -O3 -std=c++17 scan-h8k3.cpp -o "$T/a"
c++ -O3 -std=c++17 a222-h8.cpp -o "$T/a222"
for r in 0 1; do
 for tag in 0 1 2 3; do
  "$T/a" "$r" "$tag" 0 -1 > "$T/fail" 2> "$T/out"
  test ! -s "$T/fail"; cmp "k3r.receipt.$r.$tag" "$T/out"
 done
 "$T/a222" "$r" 4 0 -1 > "$T/fail" 2> "$T/out"
 test ! -s "$T/fail"; cmp "k5r.receipt.$r" "$T/out"
done
c++ -O3 -std=c++17 scan-A322.cpp -o "$T/a322"
"$T/a322" 1 3 0 -1 > "$T/fail" 2> "$T/out"
test ! -s "$T/fail"; cmp A322.receipt "$T/out"
for name in 44x 433; do
 python3 "w${name}verify.py"
 if [ "${1:-}" = --fresh ]; then
  cp "w${name}domain.py" "$T/"
  c++ -O3 -std=c++17 "w$name.cpp" -o "$T/w"
  (cd "$T"; python3 "w${name}domain.py"; ./w < "W$name.domain" > "W$name.witness")
  cmp "W$name.witness" "$T/W$name.witness"
 fi
done
printf 'PASS A/W h10/k6–7 r<=1\n'
