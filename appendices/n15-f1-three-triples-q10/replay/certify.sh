#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C PYTHONUNBUFFERED=1
unset PYTHONOPTIMIZE
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if [[ ${1:-} == --coverage ]]; then
  shift; out=$1; lo=$2; hi=$3; f="$out/checks/coverage-$lo"
  python3 "$root/verify_augment.py" 3 10 "$out/witnesses.tsv" "$out/parent.tsv" --window "$lo" "$hi" --seenfile "$f.seen.tmp" | tee "$f.log.tmp"
  mv -f -- "$f.seen.tmp" "$f.seen"; mv -f -- "$f.log.tmp" "$f.log"; exit 0
elif [[ ${1:-} == --literal ]]; then
  shift; out=$1; lo=$2; hi=$3; f="$out/checks/literal-$lo"
  python3 "$root/verify_augment_literal.py" 3 10 "$out/witnesses.tsv" --window "$lo" "$hi" > "$f.receipt.tmp"
  mv -f -- "$f.receipt.tmp" "$f.receipt"
  printf 'PASS literal [%d,%d)\n' "$lo" "$hi"; exit 0
fi
jobs=$1; out=$2
n=$(wc -l < "$out/domain.tsv")
if ((n==0)); then echo 'El dominio productor fue vacío; requiere replay explícito antes de afirmarlo.' >&2; exit 2; fi
g++ -std=c++17 -O3 "$root/signature_input.cpp" -o "$out/checks/input"
g++ -std=c++17 -O3 "$root/colour.cpp" -o "$out/checks/colour"
{ printf '%s\n' "$n"; cat -- "$out/domain.tsv"; } | "$out/checks/input" | "$out/checks/colour" > "$out/checks/colours.tmp"
test "$(wc -l < "$out/checks/colours.tmp")" -eq "$n"
paste -- "$out/domain.tsv" "$out/checks/colours.tmp" > "$out/witnesses.tsv.tmp"
mv -f -- "$out/witnesses.tsv.tmp" "$out/witnesses.tsv"
rm -f -- "$out/checks/colours.tmp"
# The two worker pools run in succession, so the maximum is jobs concurrent Python workers.
xargs -r -n 2 -P "$jobs" bash "$root/certify.sh" --coverage "$out" < "$out/windows.tsv"
cover=(); while read -r lo hi; do cover+=("$out/checks/coverage-$lo.seen"); done < "$out/windows.tsv"
python3 "$root/verify_augment_shards.py" 3 10 "$out/witnesses.tsv" "$out/parent.tsv" "${cover[@]}" | tee "$out/coverage-receipt.txt"
for ((lo=0;lo<n;lo+=100000)); do hi=$((lo+100000)); if ((hi>n)); then hi=$n; fi; printf '%d\t%d\n' "$lo" "$hi"; done > "$out/literal-windows.tsv"
xargs -r -n 2 -P "$jobs" bash "$root/certify.sh" --literal "$out" < "$out/literal-windows.tsv"
literal=(); while read -r lo hi; do literal+=("$out/checks/literal-$lo.receipt"); done < "$out/literal-windows.tsv"
python3 "$root/verify_augment_literal.py" 3 10 "$out/witnesses.tsv" --receipts "${literal[@]}" | tee "$out/literal-receipt.txt"
sha256sum "$out/witnesses.tsv" "$out/literal-windows.tsv" "$out/coverage-receipt.txt" "$out/literal-receipt.txt" "${cover[@]}" "${literal[@]}" >> "$out/MANIFEST-SHA256.txt"
printf '%s\n' 'PASS candidato: dominio y colores completos. Auditoría independiente adicional pendiente.'
