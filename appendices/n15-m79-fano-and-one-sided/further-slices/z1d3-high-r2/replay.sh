#!/bin/bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
sha=296761ecf856df78320fd305d3794edcedcbbe69a6349dc526795246d2bb944a
if [[ $# -gt 1 ]]; then printf 'usage: %s [path/to/z1-d3.tsv.gz]\n' "$0" >&2; exit 2; fi
if [[ $# -eq 1 ]]; then
  cp -- "$1" "$work/domain.tsv.gz"
else
  url=https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/weak-cut-z1-d3/data/z1-d3.tsv.gz
  curl -fSL "$url" -o "$work/domain.tsv.gz"
fi
printf '%s  %s\n' "$sha" "$work/domain.tsv.gz" | sha256sum -c -
(cd "$here" && sha256sum -c SHA256SUMS)
gzip -cd -- "$work/domain.tsv.gz" | cut -f1 > "$work/geometry.txt"
gzip -cd -- "$here/z1d3-r2-masks.txt.gz" > "$work/masks.txt"
printf '%s  %s\n' fc39c934368fef7e8f144a21ff1eb55b6e7e54e1c07e6d9895492c0526962abe "$work/masks.txt" | sha256sum -c -
"${CXX:-g++}" -O3 -std=c++17 "$here/verify.cpp" -o "$work/verify"
paste "$work/geometry.txt" "$work/masks.txt" | "$work/verify"
{ head -n 1 "$work/geometry.txt" | tr -d '\n'; printf '\t0\n'; } > "$work/negative.tsv"
if "$work/verify" < "$work/negative.tsv" > "$work/negative.out" 2>&1; then
  echo 'FAIL: bad mask accepted' >&2; exit 1
fi
grep -Fx 'row 1: invalid shore mask' "$work/negative.out"
if [[ ${REGENERATE:-0} == 1 ]]; then
  "${CXX:-g++}" -O3 -std=c++17 "$here/find-r2-g6.cpp" -o "$work/find"
  "$work/find" 1 find < "$work/geometry.txt" > "$work/regenerated.txt"
  cmp "$work/regenerated.txt" "$work/masks.txt"
  echo 'OK regenerated witness bytes'
fi
