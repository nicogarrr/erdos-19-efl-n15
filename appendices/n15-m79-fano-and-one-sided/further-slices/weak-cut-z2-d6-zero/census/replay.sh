#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
C=$(mktemp -d)
trap 'rm -rf "$C"' EXIT
if [[ -n "${NAUTY_ROOT:-}" ]]; then
    # Unpacked Debian/Ubuntu package root ending in /usr.
    lib=${NAUTY_ARCH:-x86_64-linux-gnu}
    "${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -I"$NAUTY_ROOT/include/$lib" -I"$NAUTY_ROOT/include" marked.cpp "$NAUTY_ROOT/lib/$lib/libnauty.a" -o "$C/marked"
else
    "${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra $(pkg-config --cflags nauty) marked.cpp $(pkg-config --libs nauty) -o "$C/marked"
fi
"$C/marked" seed-list >"$C/seeds.tsv"
cmp seeds.tsv "$C/seeds.tsv"
if [[ $# == 0 ]]; then
    set -- {0..11}
fi
for i in "$@"; do
    [[ "$i" =~ ^([0-9]|1[01])$ ]]
    nn=$(printf '%02d' "$i")
    "$C/marked" run "$((35*i))" "$((35*(i+1)))" --witnesses >"$C/rows.tsv" 2>"$C/row.log"
    gzip -dc "witness/window-$nn.tsv.gz" | cmp - "$C/rows.tsv"
    diff -u <(head -1 "receipts/window-$nn.log") "$C/row.log"
    printf 'window %s: ' "$nn"; cat "$C/row.log"
done
"$C/marked" selfcheck
python3 independent_check.py
if [[ "${FULL_BFS:-0}" == 1 ]]; then
    "$C/marked" full-bfs >"$C/full-bfs.tsv"
    cmp full-bfs.sha256 <(cd "$C" && sha256sum full-bfs.tsv)
    python3 independent_check.py --bfs "$C/full-bfs.tsv"
fi
