#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
C=$(mktemp -d)
trap 'rm -rf "$C"' EXIT
if [[ -n "${NAUTY_ROOT:-}" ]]; then
    lib=${NAUTY_ARCH:-x86_64-linux-gnu}
    "${CXX:-c++}" -std=c++17 -O3 -I"$NAUTY_ROOT/include/$lib" -I"$NAUTY_ROOT/include" matching_traces.cpp "$NAUTY_ROOT/lib/$lib/libnauty.a" -o "$C/traces"
else
    "${CXX:-c++}" -std=c++17 -O3 $(pkg-config --cflags nauty) matching_traces.cpp $(pkg-config --libs nauty) -o "$C/traces"
fi
"$C/traces" >"$C/alt-traces.tsv"
(cd "$C" && sha256sum alt-traces.tsv) | diff -u expected.sha256 -
