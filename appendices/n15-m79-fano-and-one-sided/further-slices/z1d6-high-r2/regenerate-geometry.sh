#!/bin/bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$here"
root=${NAUTY_ROOT:-}
arch=${NAUTY_TRIPLET:-x86_64-linux-gnu}
out=${OUT_DIR:-regenerated-geometry}
[[ ! -e "$out" ]] || { printf 'OUT_DIR already exists: %s\n' "$out" >&2; exit 2; }
mkdir -p "$out"
out=$(cd "$out" && pwd)
inc="$root/usr/include"
lib="$root/usr/lib/$arch/libnauty.a"
cxx=${CXX:-g++}
"$cxx" -O3 -std=c++20 -I "$inc/$arch/nauty" -I "$inc/nauty" pilot_marked.cpp "$lib" -o "$out/pilot"
"$cxx" -O3 -std=c++20 -D_Thread_local=thread_local -I "$inc/$arch" -I "$inc/$arch/nauty" -I "$inc" -I "$inc/nauty" recount_marked.cpp "$lib" -o "$out/recount"
python3 verify_topologies.py
while read -r u t n; do
 f="$out/m79-u$u-$t.tsv"
 "$out/pilot" "$u" "$t" "$f" > "$out/gen-$t.log"
 if [[ ${RECOUNT:-1} == 1 ]]; then "$out/recount" "$t" "$f" > "$out/recount-$t.log"; fi
 [[ $(wc -l < "$f") -eq $n ]]
 printf '%s %s %s\n' "$u" "$t" "$n"
done < counts.tsv
(cd "$out" && sha256sum -c "$here/geometry.SHA256")
