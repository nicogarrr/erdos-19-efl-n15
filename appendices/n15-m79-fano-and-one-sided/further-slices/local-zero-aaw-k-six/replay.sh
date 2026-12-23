#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -S baseline/map_r0.py > "$tmp/map.jsonl"
cmp baseline/map.jsonl "$tmp/map.jsonl"
for d in h8-quads mid-two-trim mid-three-defer h12-two-trim h13-two-trim quad-supported quad-unsupported last-h10-h12 last-h13-w8; do
  (
    cd "$d"; printf '\n== %s ==\n' "$d"; sha256sum -c SHA256SUMS --quiet
    case "$d" in
      h8-quads)
        python3 -S k5q0_w.py > "$tmp/parity.jsonl"
        cmp k5q0_w.jsonl "$tmp/parity.jsonl"
        python3 -S check_parity.py
        python3 -S verify.py;;
      h12-two-trim|quad-unsupported|last-h13-w8) bash replay.sh;;
      *)
        python3 -S verify.py
        if [[ -f hard-fixtures.jsonl ]]; then
          n=$(wc -l < hard-fixtures.jsonl)
          python3 -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop "$n"
        fi;;
    esac
  )
done
printf '\n== aggregate coverage ==\n'
python3 -S check_coverage.py
