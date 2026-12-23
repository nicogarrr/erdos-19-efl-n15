#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
sha256sum -c SHA256SUMS --quiet
xz -dc schedules.bin.xz > "$tmp/schedules.bin"
xz -dc h13-w.tsv.xz > "$tmp/h13-w.tsv"
c++ -O3 -std=c++17 verify.cpp -o "$tmp/verify-schedules"
c++ -O3 -std=c++17 h13_wverify.cpp -o "$tmp/verify-w"
"$tmp/verify-schedules" "$tmp/schedules.bin"
"$tmp/verify-w" "$tmp/h13-w.tsv"
python3 -S verify_literal.py
