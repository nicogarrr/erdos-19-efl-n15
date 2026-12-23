#!/bin/sh
set -eu
root=${NAUTY_ROOT:-}
triple=${NAUTY_TRIPLET:-x86_64-linux-gnu}
inc="$root/usr/include"
lib="$root/usr/lib/$triple/libnauty.a"
cxx=${CXX:-g++}
"$cxx" -O3 -std=c++20 -I "$inc/$triple/nauty" -I "$inc/nauty" pilot.cpp "$lib" -o pilot
"$cxx" -O3 -std=c++20 -D_Thread_local=thread_local -I "$inc/$triple" -I "$inc/$triple/nauty" -I "$inc" -I "$inc/nauty" recount.cpp "$lib" -o recount
"$cxx" -O3 -std=c++20 absorb.cpp -o absorb
"$cxx" -O3 -std=c++20 repair.cpp -o repair
"$cxx" -O3 -std=c++20 -I "$inc/$triple/nauty" -I "$inc/nauty" locate.cpp "$lib" -o locate
