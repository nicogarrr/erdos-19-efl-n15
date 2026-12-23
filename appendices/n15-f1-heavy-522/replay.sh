#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:-positive}
[[ "$mode" == positive || "$mode" == negative ]] || { printf 'Use positive or negative\n' >&2; exit 2; }
root_hash=b3c057526a3a92af6ef80b64088bcd05d7786de25def83b0c8d603d4b5b1e01d
base_hash=3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6
final_hash=53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3
with_dir=$(mktemp -d)
trap 'rm -rf "$with_dir"' EXIT
sha256sum -c SHA256SUMS
printf '%s  %s\n' "$root_hash" f1_5544_apendice_autocontenido.zip | sha256sum -c -
unzip -q f1_5544_apendice_autocontenido.zip -d "$with_dir"
(cd "$with_dir"; sha256sum -c SHA256SUMS; bash rebuild-bank.sh)
old="$with_dir/bank-5544.txt"
python3 verify_supplement.py "$with_dir/f1_isolated_colours.json.gz" "$old" "$base_hash" variants-522.json > "$with_dir/bank-522.txt"
printf '%s  %s\n' "$final_hash" "$with_dir/bank-522.txt" | sha256sum -c -
bank="$with_dir/bank-522.txt"; if [[ "$mode" == negative ]]; then bank="$old"; fi
"${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 f1_522.cpp -o "$with_dir/replay"
: > "$with_dir/receipt.txt"
: > "$with_dir/trace.tsv"
: > "$with_dir/gaps.txt"
for w in '0 150' '150 431' '431 800' '800 1350' '1350 2500' '2500 4919'; do
   read -r a b <<< "$w"
   rc=0
   "$with_dir/replay" 2 "$b" "$a" "$with_dir/f1_exterior_automorphisms.txt" 2 < "$bank" > "$with_dir/run.out" 2> "$with_dir/run.log" || rc=$?
   if [[ "$mode" == positive && "$rc" != 0 ]] || [[ "$rc" != 0 && "$rc" != 1 ]]; then cat "$with_dir/run.log" >&2; exit 1; fi
   awk -v a="$a" -v b="$b" -v rc="$rc" '{print "["a","b")",$0,"EXIT",rc}' "$with_dir/run.out" | tee -a "$with_dir/receipt.txt"
   awk '$1=="TRACE"{print $2,$3,$4,$5}' "$with_dir/run.log" >> "$with_dir/trace.tsv"
   awk '$1=="FAIL"{print}' "$with_dir/run.log" >> "$with_dir/gaps.txt"
done
awk 'NF!=4 || $1!=NR-1{exit 1} {p+=$2; o+=$3; f+=$4} END{if(NR!=4919)exit 1; print "ALL", NR, p, o, f}' "$with_dir/trace.tsv" | tee -a "$with_dir/receipt.txt"
if [[ "$mode" == positive ]]; then
  cmp receipt-positive.txt "$with_dir/receipt.txt"
  cmp trace-positive.tsv "$with_dir/trace.tsv"
  [[ ! -s "$with_dir/gaps.txt" ]]
else
  LC_ALL=C sort "$with_dir/gaps.txt" > "$with_dir/gaps-sorted.txt"
  cmp gaps-negative.txt "$with_dir/gaps-sorted.txt"
  awk 'END{exit !($1=="ALL" && $2==4919 && $3==54428 && $4==28389 && $5==47)}' "$with_dir/receipt.txt"
fi
printf 'PASS %s\n' "$mode"
