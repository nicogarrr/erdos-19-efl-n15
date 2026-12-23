#!/bin/sh
set -eu
root=${NAUTY_ROOT:-}
arch=${NAUTY_TRIPLET:-x86_64-linux-gnu}
out=${OUT_DIR:-replay}
mkdir -p "$out"
inc="$root/usr/include"
lib="$root/usr/lib/$arch/libnauty.a"
cxx=${CXX:-g++}
"$cxx" -O3 -std=c++20 -I "$inc/$arch/nauty" -I "$inc/nauty" pilot_marked.cpp "$lib" -o "$out/pilot"
"$cxx" -O3 -std=c++20 -D_Thread_local=thread_local -I "$inc/$arch" -I "$inc/$arch/nauty" -I "$inc" -I "$inc/nauty" recount_marked.cpp "$lib" -o "$out/recount"
"$cxx" -O3 -std=c++17 verify_marked.cpp -o "$out/verify"
python3 verify_topologies.py
while read -r d t n; do
 f="$out/m79-u$d-$t.tsv"
 "$out/pilot" "$d" "$t" "$f" > "$out/gen-$t.log"
 "$out/recount" "$t" "$f" > "$out/recount-$t.log"
 "$out/verify" "$f" "wit-$t.txt" "$n" "$d" > "$out/verify-$t.log"
 cmp "$out/verify-$t.log" "verify-$t.log"
 printf '%s %s ' "$d" "$t"; cat "$out/verify-$t.log"
done < counts.tsv
here=$PWD
(cd "$out"; sha256sum -c "$here/geometry.SHA256")
