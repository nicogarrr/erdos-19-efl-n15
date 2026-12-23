#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:-positive}
case "$mode:$#" in positive:0|positive:1|positive:3|negative:1) ;; *) echo 'Use positive [START END] or negative' >&2; exit 2;; esac
begin=${2:-0}; end=${3:-4919}
[[ $begin =~ ^(0|[1-9][0-9]{0,3})$ && $end =~ ^(0|[1-9][0-9]{0,3})$ ]] && ((begin < end && end <= 4919)) || exit 2
zip444=b25205e548cfdf9fff7ab8c7a5ee9ddeaeb25501b4ee7513478579cccc31c4f7
zip522=46357c18e56dd1748307f6126a5b3e12ddbaa0a186cd80e15605eb3a01b8e51d
zip5544=b3c057526a3a92af6ef80b64088bcd05d7786de25def83b0c8d603d4b5b1e01d
bank5544=3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6
bank522=53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3
bank444=764c16fd3b254f637e26086ea2e920866a3267e270fd3fc773deec0bd75b272d
bank424=fc9495c6e06b46d33c7dcbedc95a36147a8dcfb28552fc15195dc6ba21574443
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
check() { printf '%s  %s\n' "$1" "$2" | sha256sum -c -; }
sha256sum -c SHA256SUMS
check "$zip444" f1_444_ancestor.zip
unzip -q f1_444_ancestor.zip -d "$w/444"
(cd "$w/444"; sha256sum -c SHA256SUMS; check "$zip522" f1_522_ancestor.zip; unzip -q f1_522_ancestor.zip -d "$w/522")
(cd "$w/522"; sha256sum -c SHA256SUMS; check "$zip5544" f1_5544_apendice_autocontenido.zip; unzip -q f1_5544_apendice_autocontenido.zip -d "$w/5544")
(cd "$w/5544"; sha256sum -c SHA256SUMS; bash rebuild-bank.sh)
check "$bank5544" "$w/5544/bank-5544.txt"
cores="$w/5544/f1_isolated_colours.json.gz"
auto="$w/5544/f1_exterior_automorphisms.txt"
python3 "$w/522/verify_supplement.py" "$cores" "$w/5544/bank-5544.txt" "$bank5544" "$w/522/variants-522.json" > "$w/bank-522.txt"
check "$bank522" "$w/bank-522.txt"
python3 "$w/444/verify_supplement.py" "$cores" "$w/bank-522.txt" "$bank522" "$w/444/variants-444.json" > "$w/bank-444.txt"
check "$bank444" "$w/bank-444.txt"
python3 verify_supplement.py "$cores" "$w/bank-444.txt" "$bank444" variants-424.json > "$w/bank-424.txt"
check "$bank424" "$w/bank-424.txt"
"${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 f1_no_five_permuted.cpp -o "$w/checker"
trace() { awk '$1=="TRACE"{sub(/^TRACE /,"");print}' "$1"; }
if [[ $mode == positive ]]; then
  rc=0
  "$w/checker" 4 4 2 "$end" "$begin" "$auto" 2 0 < "$w/bank-424.txt" > "$w/stdout" 2> "$w/log" || rc=$?
  cat "$w/stdout"
  if [[ $rc != 0 ]]; then cat "$w/log" >&2; exit 1; fi
  trace "$w/log" > "$w/trace"
  awk -v a="$begin" -v b="$end" '$1>=a && $1<b' trace-positive.tsv > "$w/expected"
  cmp "$w/trace" "$w/expected"
  awk -v a="$begin" -v b="$end" 'NF!=7 || $1!=a+NR-1 || $7!=0{bad=1;exit 1} {for(i=2;i<=7;i++) s[i]+=$i} END{if(bad||NR!=b-a)exit 1; printf "TOTAL CORES %d PAIRS %.0f ORBITS %.0f TRIPLES %.0f REQUESTS %.0f EXACT %.0f FAILURES %.0f\n", NR,s[2],s[3],s[4],s[5],s[6],s[7]}' "$w/trace" > "$w/totals"
  cmp "$w/totals" "$w/stdout"
  if ((begin==0 && end==4919)); then cmp receipt-positive.txt "$w/stdout"; fi
else
  "${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 f1_negative_control.cpp -o "$w/control"
  "$w/control" 4 4 2 fixtures.txt 0 < "$w/bank-444.txt" > "$w/controls"
  "$w/control" 4 4 2 fixtures.txt 1 < "$w/bank-424.txt" >> "$w/controls"
  cmp "$w/controls" receipt-fixtures.txt; cat "$w/controls"
  rc=0
  "$w/checker" 4 4 2 4919 4850 "$auto" 2 0 < "$w/bank-444.txt" > "$w/stdout" 2> "$w/log" || rc=$?
  [[ $rc == 1 ]] || { cat "$w/log" >&2; exit 1; }
  cmp "$w/stdout" receipt-negative-tail.txt; cat "$w/stdout"
  trace "$w/log" > "$w/trace"
  cmp "$w/trace" trace-negative-tail.tsv
  awk '$1=="FAIL"' "$w/log" > "$w/gaps"
  cmp "$w/gaps" negative-tail-requests.txt
fi
printf 'PASS %s\n' "$mode"
