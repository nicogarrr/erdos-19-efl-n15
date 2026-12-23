#!/bin/bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$here"
sha256sum -c SHA256SUMS
mkdir "$work/geom" "$work/wit"
tar -xJf geometry.tar.xz -C "$work/geom"
unzip -q z1d6-r2-witnesses.zip -d "$work/wit"
(cd "$work/geom" && sha256sum -c "$here/geometry.SHA256")
(cd "$work/wit" && sha256sum -c "$here/witnesses.SHA256")
"${CXX:-g++}" -O3 -std=c++17 verify.cpp -o "$work/verify"
if [[ ${REGENERATE_WITNESSES:-0} == 1 ]]; then
  "${CXX:-g++}" -O3 -std=c++17 find-r2-z1d6.cpp -o "$work/find"
fi
python3 verify_topologies.py
total=0; nt=0
while read -r u t n; do
  printf '%s %s ' "$u" "$t"
  geom="$work/geom/m79-u$u-$t.tsv"
  mask="$work/wit/wit-$t.txt"
  "$work/verify" "$geom" "$mask" "$n" "$u"
  if [[ ${REGENERATE_WITNESSES:-0} == 1 ]]; then
    "$work/find" "$geom" "$work/regenerated.txt" "$n" "$u"
    cmp "$work/regenerated.txt" "$mask"
  fi
  total=$((total+n)); nt=$((nt+1))
done < counts.tsv
[[ $nt -eq 28 && $total -eq 6077829 ]]
printf '0\n' > "$work/negative.txt"
if "$work/verify" "$work/geom/m79-u6-C3C3.tsv" "$work/negative.txt" 3 6 > "$work/negative.out" 2>&1; then
  echo 'FAIL: zero mask accepted' >&2; exit 1
fi
grep -Fx 'row 1: invalid shore mask' "$work/negative.out"
printf 'OK %s rooted rows in %s domains\n' "$total" "$nt"
