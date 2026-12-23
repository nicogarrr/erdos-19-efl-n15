#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 verify.py
if [ "${1:-}" = --fresh ]; then
 T=$(mktemp -d)
 trap 'rm -rf "$T"' EXIT
 c++ -O3 -std=c++17 colour.cpp -o "$T/c"
 python3 domain.py > "$T/domain"
 "$T/c" < "$T/domain" > "$T/out"
 cmp W443-colours.txt "$T/out"
fi
printf 'PASS h11/k8 443 r<=1 literal certificate\n'
