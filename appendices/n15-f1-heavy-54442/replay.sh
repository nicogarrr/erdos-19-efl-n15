#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
gzip -cd bank-54442.txt.gz >"$work/bank.txt"
printf '%s  %s\n' d4eea28b7b0ab0e8bf70cd5b911c83afef5fea18476e5482783a927c02883134 "$work/bank.txt" | sha256sum -c -
python3 f1_isolated_verify.py
python3 verify_bank.py "$work/bank.txt"
g++ -std=c++17 -O3 -Wall -Wextra f1_54442.cpp -o "$work/f1"
[ "${1:-}" = --verify-only ] && exit 0
export F1_CORE_RECEIPT=1
run(){ "$work/f1" "$2" "$1" 1 f1_exterior_automorphisms.txt 4 4 4 2 "${3:-0}" "${4:-65536}" <"$work/bank.txt" | tee -a "$work/r.txt"; }
for b in "0 5" "5 11" "11 12" "12 13" "13 33" "33 41" "41 42" "42 51" "52 63" "63 100" "100 300" "300 700" "700 1500" "1500 4919"; do read -r a z <<<"$b"; run $a $z; done
for t in "0 10" "10 24" "24 80" "80 65536"; do read -r lo hi <<<"$t"; run 51 52 $lo $hi; done
python3 - "$work/r.txt" <<'PY'
import sys
rows={}
for l in open(sys.argv[1]):
    if l.startswith('DONE '):
        i,*x=map(int,l.split()[1:]); assert x[-1]==0
        rows[i]=[rows[i][0]]+[a+b for a,b in zip(rows[i][1:],x[1:])] if i in rows else x
assert set(rows)==set(range(4919))
t=[sum(r[k] for r in rows.values()) for k in range(6)]
assert t==[54373,28354,163562167,4550526673,2224,0],t
print('PASS',t)
PY
