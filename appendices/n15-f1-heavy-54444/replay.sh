#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
gzip -cd bank-54444.txt.gz >"$work/bank-54444.txt"
printf '%s  %s\n' 2b15ebd365ae4347e72fed0138611883191a37ce42559d440da70cc247be30e8 "$work/bank-54444.txt" | sha256sum -c -
python3 f1_isolated_verify.py
python3 verify_bank.py "$work/bank-54444.txt"
g++ -std=c++17 -O3 -Wall -Wextra f1_54444.cpp -o "$work/f1-54444"
case "${1:-}" in
    --verify-only) exit 0 ;;
    '') ;;
    *) exit 3 ;;
esac
export F1_CORE_RECEIPT=1
for bounds in '0 4' '4 11' '11 12' '12 13' '13 17' '17 32' '32 37' '37 41' '41 45' '45 50' '50 51' '51 55' '55 80' '80 110' '110 122' '122 152' '152 163' '163 174' '174 202' '202 225' '225 350' '350 425' '425 470' '470 520' '520 650' '650 860' '860 1200' '1200 2000' '2000 3000' '3000 4919'; do
    read -r first after <<<"$bounds"
    "$work/f1-54444" "$after" "$first" 1 f1_exterior_automorphisms.txt <"$work/bank-54444.txt" | tee -a "$work/receipt.txt"
done
python3 - "$work/receipt.txt" <<'PY'
from pathlib import Path
import sys
rows={}
for line in Path(sys.argv[1]).read_text().splitlines():
    if line.startswith('DONE '):
        i,*x=map(int,line.split()[1:]);assert i not in rows;rows[i]=x
assert set(rows)==set(range(4919))
assert all(x[-1]==0 for x in rows.values())
totals=tuple(map(sum,zip(*rows.values())))
assert totals==(54175,28201,163229916,4542080343,856,0), totals
print('PASS:',len(rows),'cores; totals:',*totals)
PY
