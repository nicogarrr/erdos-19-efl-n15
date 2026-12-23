#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:-positive}
if [[ "$mode" != positive && "$mode" != negative ]]; then echo 'Use positive [START END] or negative' >&2; exit 2; fi
if [[ "$mode" == positive && $# != 0 && $# != 1 && $# != 3 ]] || [[ "$mode" == negative && $# != 1 ]]; then exit 2; fi
begin=${2:-0}; end=${3:-4919}
root_hash=b3c057526a3a92af6ef80b64088bcd05d7786de25def83b0c8d603d4b5b1e01d
root_bank_hash=3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6
zip522=46357c18e56dd1748307f6126a5b3e12ddbaa0a186cd80e15605eb3a01b8e51d
zip444=b25205e548cfdf9fff7ab8c7a5ee9ddeaeb25501b4ee7513478579cccc31c4f7
bank522=53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3
bank444=764c16fd3b254f637e26086ea2e920866a3267e270fd3fc773deec0bd75b272d
final_hash=9aa121d0dfed3644d13bb7352e43b08bea08e224049933d6c33f5ffb95c01b88
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c SHA256SUMS
printf '%s  %s\n' "$zip444" f1_444_ancestor.zip | sha256sum -c -
unzip -q f1_444_ancestor.zip -d "$w/444"
(cd "$w/444"; sha256sum -c SHA256SUMS; printf '%s  %s\n' "$zip522" f1_522_ancestor.zip | sha256sum -c -; unzip -q f1_522_ancestor.zip -d "$w/522")
(cd "$w/522"; sha256sum -c SHA256SUMS; printf '%s  %s\n' "$root_hash" f1_5544_apendice_autocontenido.zip | sha256sum -c -; unzip -q f1_5544_apendice_autocontenido.zip -d "$w/5544")
(cd "$w/5544"; sha256sum -c SHA256SUMS; bash rebuild-bank.sh)
printf '%s  %s\n' "$root_bank_hash" "$w/5544/bank-5544.txt" | sha256sum -c -
cores="$w/5544/f1_isolated_colours.json.gz"
auto="$w/5544/f1_exterior_automorphisms.txt"
python3 "$w/522/verify_supplement.py" "$cores" "$w/5544/bank-5544.txt" "$root_bank_hash" "$w/522/variants-522.json" > "$w/bank-522.txt"
printf '%s  %s\n' "$bank522" "$w/bank-522.txt" | sha256sum -c -
python3 "$w/444/verify_supplement.py" "$cores" "$w/bank-522.txt" "$bank522" "$w/444/variants-444.json" > "$w/bank-444.txt"
printf '%s  %s\n' "$bank444" "$w/bank-444.txt" | sha256sum -c -
python3 verify_supplement.py "$cores" "$w/bank-444.txt" "$bank444" variants-344.json > "$w/bank-344.txt"
printf '%s  %s\n' "$final_hash" "$w/bank-344.txt" | sha256sum -c -
"${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 f1_no_five_permuted.cpp -o "$w/checker"
if [[ "$mode" == positive ]]; then
 rc=0
 "$w/checker" 4 4 3 "$end" "$begin" "$auto" 2 0 < "$w/bank-344.txt" > "$w/stdout" 2> "$w/log" || rc=$?
 cat "$w/stdout"
 if [[ "$rc" != 0 ]]; then cat "$w/log" >&2; exit 1; fi
 awk '$1=="TRACE"{for(i=2;i<=NF;i++)printf "%s%s",$i,(i==NF?"\n":" ")}' "$w/log" > "$w/trace"
 awk -v a="$begin" -v b="$end" '$1>=a && $1<b' trace-positive.tsv > "$w/expected"
 cmp "$w/trace" "$w/expected"
 [[ $(wc -l < "$w/trace") == "$((end-begin))" ]]
else
 "${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 f1_negative_control.cpp -o "$w/control"
 "$w/control" 4 4 3 fixtures.txt 0 < "$w/bank-444.txt" > "$w/controls"
 "$w/control" 4 4 3 fixtures.txt 1 < "$w/bank-344.txt" >> "$w/controls"
 cmp "$w/controls" receipt-fixtures.txt; cat "$w/controls"
 rc=0
 "$w/checker" 4 4 3 4705 4700 "$auto" 2 0 < "$w/bank-444.txt" > "$w/negative" 2> "$w/negative-log" || rc=$?
 [[ "$rc" == 1 ]]
 cmp "$w/negative" receipt-negative-window.txt; cat "$w/negative"
 awk '$1=="FAIL"' "$w/negative-log" > "$w/failures"
 cmp "$w/failures" negative-window-requests.txt
fi
printf 'PASS %s\n' "$mode"
