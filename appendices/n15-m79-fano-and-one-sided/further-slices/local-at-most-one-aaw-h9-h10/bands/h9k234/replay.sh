#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
c++ -O3 -std=c++17 scan-h8k3.cpp -o "$T/scan"
for r in 0 1; do for tag in 0 1 2 3; do
 "$T/scan" "$r" "$tag" 0 -1 > "$T/fails" 2> "$T/counts"
 test ! -s "$T/fails"
 cmp "k3r.receipt.$r.$tag" "$T/counts"
done; done
printf 'PASS A h9/k2–4 r<=1\n'
