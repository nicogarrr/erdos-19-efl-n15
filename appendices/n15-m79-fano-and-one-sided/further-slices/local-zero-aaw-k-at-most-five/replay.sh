#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
for d in map-k2 k3 k4-h6-h10 k4-h11 k5-h7-h11 k5-h12; do
  (
    cd "$d"; printf '\n== %s ==\n' "$d"
    sha256sum -c SHA256SUMS --quiet
    case "$d" in
      map-k2)
        python3 -S map_r0.py > "$tmp/map.jsonl"; cmp map.jsonl "$tmp/map.jsonl"
        python3 -S verify.py
        python3 -S verify.py --no-map --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --start 0 --stop 3;;
      k3|k5-h7-h11)
        if [[ "$d" == k5-h7-h11 ]]; then
          python3 -S k5q0_w.py > "$tmp/orbits.jsonl"; cmp k5q0_w.jsonl "$tmp/orbits.jsonl"
          python3 -S check_parity.py
          limit=3
        else limit=7; fi
        python3 -S verify.py
        python3 -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop "$limit";;
      k4-h6-h10) python3 -S verify.py;;
      k4-h11|k5-h12)
        python3 -S planner.py > "$tmp/plans.jsonl"; cmp plans.jsonl "$tmp/plans.jsonl"
        if [[ "$d" == k4-h11 ]]; then
          python3 -S w_palette.py
          limit=6; lo=421; hi=427
        else
          python3 -S check_guard.py
          limit=2; lo=144; hi=150
        fi
        python3 -S verify.py
        python3 -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --expected "$limit"
        python3 -S planner.py --start "$lo" --stop "$hi" > "$tmp/window.jsonl"
        python3 -S verify.py --plans "$tmp/window.jsonl" --start "$lo" --stop "$hi" --plans-only;;
    esac
  )
done
(
  cd a321-p2
  printf '\n== restricted P=2 A certificate (compiled replay) ==\n'
  sha256sum -c SHA256SUMS --quiet
  sha256sum -c ORIGINAL_COMPONENT_SHA256SUMS --quiet
  python3 -S a2_domain_check.py
  xz -dc a2-witnesses.bin.xz > "$tmp/a321-witnesses.bin"
  c++ -O3 -std=c++17 a2_verify.cpp -o "$tmp/a321-verify"
  "$tmp/a321-verify" a2-domain.txt "$tmp/a321-witnesses.bin"
)
printf '\n== aggregate coverage ==\n'
python3 -S check_coverage.py
