#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C PYTHONUNBUFFERED=1
unset PYTHONOPTIMIZE
ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
PARENT_SHA=8d9eae0051cfcffe56625c071acc7500ce17122e680994c9e27ad6cfc8193077
N=623394
step=20000
jobs=${F1_JOBS:-4}
OUT=${F1_OUT:-"$ROOT/out"}
if [[ $jobs != [1-4] ]]; then echo 'F1_JOBS debe ser 1, 2, 3 o 4' >&2; exit 2; fi
mode=${1:-}
if [[ $mode == --worker ]]; then
  shift; lo=$1; hi=$2
  prefix="$OUT/windows/$(printf '%06d-%06d' "$lo" "$hi")"
  tsv="$prefix.tsv"; log="$prefix.log"; receipt="$prefix.receipt"
  if [[ -s $receipt && -f $tsv ]] && (cd -- "$OUT/windows" && sha256sum --quiet -c "${receipt##*/}"); then
    printf '[%d,%d) reutilizado: %s firmas\n' "$lo" "$hi" "$(wc -l < "$tsv")"; exit 0
  fi
  printf '[%d,%d) empieza\n' "$lo" "$hi"
  if ! python3 "$ROOT/augment.py" 3 10 "$OUT/parent.tsv" --window "$lo" "$hi" > "$tsv.tmp" 2> "$log.tmp"; then
    mv -f -- "$log.tmp" "$log"; echo "Ventana falló: $log" >&2; exit 3
  fi
  grep -Fq "parents=$((hi-lo)) " "$log.tmp"
  mv -f -- "$tsv.tmp" "$tsv"
  mv -f -- "$log.tmp" "$log"
  (cd -- "$OUT/windows" && sha256sum "${tsv##*/}" "${log##*/}") > "$receipt.tmp"
  mv -f -- "$receipt.tmp" "$receipt"
  printf '[%d,%d) termina: %s firmas\n' "$lo" "$hi" "$(wc -l < "$tsv")"
  exit 0
fi
case "$mode" in ''|--domain-only|--smoke|--plan) ;; *) echo 'Uso: bash run.sh [--plan|--smoke|--domain-only]' >&2; exit 2;; esac
if [[ $mode == --plan ]]; then
  for ((lo=0;lo<N;lo+=step)); do hi=$((lo+step)); if ((hi>N)); then hi=$N; fi; printf '[%d,%d) padres=%d\n' "$lo" "$hi" "$((hi-lo))"; done
  exit
fi
for cmd in python3 xz sha256sum awk xargs sort paste flock; do command -v "$cmd"; done
python3 -c 'import sys; assert sys.version_info >= (3,10) and __debug__, "Python >=3.10 con aserciones activas"'
if [[ -z $mode ]]; then command -v g++; fi
mkdir -p -- "$OUT"
OUT=$(cd -- "$OUT" && pwd)
if [[ $mode == --smoke ]]; then mkdir -p -- "$OUT/smoke"; OUT="$OUT/smoke"; fi
export OUT F1_OUT="$OUT" F1_JOBS="$jobs"
exec 9> "$OUT/run.lock"
if ! flock -n 9; then echo "Ya hay una ejecución usando $OUT" >&2; exit 4; fi
cd -- "$ROOT"
sha256sum -c INPUT-SHA256SUMS
mkdir -p -- "$OUT/windows" "$OUT/checks" "$OUT/sort"
if [[ ! -e $OUT/parent.tsv ]] || ! printf '%s  %s\n' "$PARENT_SHA" "$OUT/parent.tsv" | sha256sum --quiet -c -; then
  xz -dc f1-q10-t2-A.tsv.xz f1-q10-t2-B.tsv.xz > "$OUT/parent.tsv.tmp"
  printf '%s  %s\n' "$PARENT_SHA" "$OUT/parent.tsv.tmp" | sha256sum -c -
  mv -f -- "$OUT/parent.tsv.tmp" "$OUT/parent.tsv"
fi
test "$(wc -l < "$OUT/parent.tsv")" -eq "$N"
if [[ $mode == --smoke ]]; then
  bash "$ROOT/run.sh" --worker 0 50
  echo 'PASS humo: sólo 50 padres; no es la banda completa.'
  exit 0
fi
for ((lo=0;lo<N;lo+=step)); do hi=$((lo+step)); if ((hi>N)); then hi=$N; fi; printf '%d\t%d\n' "$lo" "$hi"; done > "$OUT/windows.tsv"
xargs -r -n 2 -P "$jobs" bash "$ROOT/run.sh" --worker < "$OUT/windows.tsv"
windows=(); receipts=(); logs=()
while read -r lo hi; do
  stem=$(printf '%06d-%06d' "$lo" "$hi")
  windows+=("$OUT/windows/$stem.tsv"); receipts+=("$OUT/windows/$stem.receipt"); logs+=("$OUT/windows/$stem.log")
done < "$OUT/windows.tsv"
LC_ALL=C sort --parallel="$jobs" --temporary-directory="$OUT/sort" -u "${windows[@]}" > "$OUT/domain.tsv.tmp"
mv -f -- "$OUT/domain.tsv.tmp" "$OUT/domain.tsv"
{
  printf '%s\n' 'FASE: dominio productor'
  printf 'padres=%d ventanas=%d hijos_distintos=%d\n' "$N" "${#windows[@]}" "$(wc -l < "$OUT/domain.tsv")"
  awk '{c[$3]++} END{for(z in c)print "z=" z, "hijos=" c[z]}' "$OUT/domain.tsv" | sort
} | tee "$OUT/summary.txt"
sha256sum "$OUT/parent.tsv" "$OUT/windows.tsv" "$OUT/domain.tsv" "$OUT/summary.txt" "${receipts[@]}" "${windows[@]}" "${logs[@]}" > "$OUT/MANIFEST-SHA256.txt.tmp"
mv -f -- "$OUT/MANIFEST-SHA256.txt.tmp" "$OUT/MANIFEST-SHA256.txt"
if [[ $mode == --domain-only ]]; then exit 0; fi
printf '%s\n' 'Dominio producido. Pasando a coloración literal y verificación independiente.'
bash "$ROOT/certify.sh" "$jobs" "$OUT"
