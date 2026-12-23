#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
gzip -cd bank-54443.txt.gz >"$work/bank.txt"
printf '%s  %s\n' fcb49bfadacae9374d703bc9a3e7e4c2302cd23281524aa2bec67db28721a3a9 "$work/bank.txt" | sha256sum -c -
python3 f1_isolated_verify.py
python3 verify_bank.py "$work/bank.txt"
g++ -std=c++17 -O3 -Wall -Wextra f1_54443.cpp -o "$work/f1"
[ "${1:-}" = --verify-only ] && exit 0
export F1_CORE_RECEIPT=1
run(){ "$work/f1" "$2" "$1" 1 f1_exterior_automorphisms.txt 4 4 4 3 "${3:-0}" "${4:-65536}" <"$work/bank.txt" | tee -a "$work/r.txt"; }
for b in "0 3" "3 4" "4 5" "5 10" "10 11" "13 20" "20 32" "33 41" "42 50" "50 51" "52 56" "56 58" "58 60" "60 100" "100 162" "163 300" "300 700" "700 1500" "1500 4919"; do read -r a z <<<"$b"; run $a $z; done
# dense cores split by index of the full-row representative (disjoint, exhaustive)
for t in "11 0 7" "11 7 32" "11 32 100" "11 100 65536" "12 0 100" "12 100 65536" "32 0 45" "32 45 65536" "41 0 60" "41 60 65536" "51 0 10" "51 10 24" "51 24 35" "51 35 80" "51 80 130" "51 130 65536" "162 0 40" "162 40 78" "162 78 65536"; do read -r c lo hi <<<"$t"; run $c $((c+1)) $lo $hi; done
python3 - "$work/r.txt" <<'PY'
import sys
rows={}
for l in open(sys.argv[1]):
    if l.startswith('DONE '):
        i,*x=map(int,l.split()[1:]); assert x[-1]==0
        if i in rows: rows[i]=[rows[i][0]]+[a+b for a,b in zip(rows[i][1:],x[1:])]
        else: rows[i]=x
assert set(rows)==set(range(4919))
t=[sum(r[k] for r in rows.values()) for k in range(6)]
assert t==[54175,28201,163561385,4550526669,5003,0],t
print('PASS',t)
PY
