#!/usr/bin/env bash
set -euo pipefail
if (( $# < 1 || $# > 2 )); then
  printf 'Usage: bash replay.sh bank-5533.txt [new-bank-524-path]\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
output=
if (( $# == 2 )); then output=$(realpath -m -- "$2"); fi
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
cp -- "$1" "$work/bank-5533.txt"
cp -- "$here"/dependency/f1_* "$here"/{544,534,524}/f1_* "$work/"
cd -- "$work"
check() { printf '%s  %s\n' "$1" "$2" | sha256sum -c; }
check 116ac7530a8cbe0c8f3f49b6c104a8d98dfa21bc5271086a69f03f6b2aaa480f bank-5533.txt
python3 f1_verify_5523_extra_v1.py < bank-5533.txt > bank-5523.txt
check ad08a835dca91161f232adf9f43f30f9a0e90cf3f255f4c9ec61c2bf83c03ec1 bank-5523.txt
python3 f1_verify_5522_extra_v1.py < bank-5523.txt > bank-5522-v1.txt
check 5cb4e2a435adf00321fec79ec38e328d7fa121fa65cc6de1b719f03d384c033d bank-5522-v1.txt
python3 f1_verify_5522_extra_v2.py < bank-5522-v1.txt > bank-5522-v2.txt
check b5caf03f1874dead2ff6505ef9b3db88f3f786d8cbef6dfd89bc8b86a97c5308 bank-5522-v2.txt
python3 f1_verify_544_extra_v1.py < bank-5522-v2.txt > bank-544-v1.txt
python3 f1_verify_544_extra_v2.py < bank-544-v1.txt > bank-544-v2.txt
check 2a66b0c9deee97230b6487ad1418080861ec409e93aabe7fd9416e867fb6768d bank-544-v2.txt
python3 f1_verify_534_extra_v1.py < bank-544-v2.txt > bank-534.txt
check 3544fe1b5226b5f0d31c88057239c9e6211320dd747c7ae1b5fb8153e9146af2 bank-534.txt
python3 f1_verify_524_extra_v1.py < bank-534.txt > bank-524.txt
check 54c1a3e71bd469746794928eaf8693a26a220ed699a4c0b8f5a98ded38951f90 bank-524.txt
if [[ -n $output ]]; then
  (set -o noclobber; cat bank-524.txt > "$output")
  exit 0
fi
for k in 544 534 524; do
  "${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 "f1_$k.cpp" -o "f1-$k"
done
./f1-544 < bank-544-v2.txt > receipt-544.txt
./f1-534 < bank-534.txt > receipt-534.txt
{
  ./f1-524 2 900 0 f1_exterior_automorphisms.txt 4 < bank-524.txt
  ./f1-524 2 4919 900 f1_exterior_automorphisms.txt 4 < bank-524.txt
} | awk '/^TOTAL / { print "interval=" (++i == 1 ? "0:900" : "900:4919"), $0; next } /^interval=/ { print }' > receipt-524.txt
for k in 544 534 524; do
  cmp "receipt-$k.txt" "$here/$k/f1_${k}_receipt.txt"
  cat "receipt-$k.txt"
done
