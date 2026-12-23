#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 verify_controls.py
python3 src/ref/w_portfolio.py verify src/ref/w-portfolio.jsonl
python3 src/wq5_full.py verify proof/wtripdbl.jsonl proof/wq5.jsonl
python3 src/wq5_weak.py verify proof/wq5-weak.jsonl
python3 src/whi678.py verify proof/whi678.jsonl
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
${CXX:-c++} -std=c++17 -O3 src/ref/a-colour.cpp -o "$tmp/a-colour"
${CXX:-c++} -std=c++17 -O3 src/a_colour4.cpp -o "$tmp/a-colour4"
export LC_ALL=C
for config in '1111111 0 6 any' '2111111 0 4 any' '2111111 5 6 any' '3111111 0 4 common' '3111111 5 6 common' '3111111 6 6 common' '2211111 0 5 any' '2211111 6 6 any' '3211111 0 5 anyexcept'; do
 set -- $config
 profile=${1}; minp=${2}; maxp=${3}; support=${4}
 if [ "$minp" = 6 ]; then solver=a-colour4; receipt="a$profile-$minp-$maxp.min4.receipt"; else solver=a-colour; receipt="a$profile-$minp-$maxp.receipt"; fi
 python3 src/a_le6.py "$profile" "$minp" "$maxp" "$support" > "$tmp/domain.tsv"
 "$tmp/$solver" < "$tmp/domain.tsv" > "$tmp/negative" 2> "$tmp/receipt"
 cmp "proof/$receipt" "$tmp/receipt"
 if [ "$profile" = 3111111 ] && [ "$minp" = 5 ]; then cmp proof/a3111111-5-6.negative "$tmp/negative"; else test ! -s "$tmp/negative"; fi
 printf '%s: ' "$receipt"
 awk '{n++;t+=$2;f+=$3}END{print n,t,f}' "$tmp/receipt"
done
python3 src/a_le6.py 2211111 6 6 any > "$tmp/domain.tsv"
"$tmp/a-colour" < "$tmp/domain.tsv" > "$tmp/negative" 2> "$tmp/receipt"
cmp proof/a2211111-6-6.negative "$tmp/negative"
printf '%s\n' 'A221 p6 unrestricted negative file verified.'
