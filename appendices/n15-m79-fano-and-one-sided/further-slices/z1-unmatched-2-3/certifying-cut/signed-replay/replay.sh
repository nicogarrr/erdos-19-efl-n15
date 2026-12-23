#!/bin/sh
set -eu
root=${NAUTY_ROOT:-}
arch=${NAUTY_TRIPLET:-x86_64-linux-gnu}
out=${OUT_DIR:-replay}
mkdir -p "$out"
${CXX:-g++} -O3 -std=c++20 -I "$root/usr/include/$arch/nauty" -I "$root/usr/include/nauty" pilot.cpp "$root/usr/lib/$arch/libnauty.a" -o "$out/pilot"
${CXX:-g++} -O3 -std=c++17 verify_census.cpp -o "$out/verify"
for spec in 2:C2:68841 2:P1P1:1585326 2:P2:1072253 3:C2P1:89684 3:C3:20721 3:P1P1P1:112306 3:P1P2:685621 3:P3:353433; do
 d=${spec%%:*}; rest=${spec#*:}; t=${rest%:*}; n=${spec##*:}
 "$out/pilot" "$d" "$t" "$out/m79-u$d-$t.tsv" > "$out/gen-$t.log"
 "$out/verify" "$out/m79-u$d-$t.tsv" "wit-$t.txt" "$n" "$d" | tee "$out/verify-$t.log"
 cmp "$out/verify-$t.log" "verify-$t.log"
done
here=$PWD
(cd "$out"; sha256sum -c "$here/geometry-source.SHA256")
