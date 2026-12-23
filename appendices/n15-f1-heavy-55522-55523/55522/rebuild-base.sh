#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 f1_at_most_one_heavy.py >"$tmp/cur"
python3 f1_verify_automorphisms.py
for k in two_by_four_five_extra two_large_extra_v1 two_large_extra_v2 with_five_extra two_34_44_extra_v1 two_34_44_extra_v2 three_22R_extra_v1 three_22R_extra_v2 with_two_five_extra_v1 with_two_five_extra_v2_4 with_two_five_extra_v3 with_three_five_extra_v1 with_three_five_extra_v2 with_four_five_extra_v1 with_four_five_extra_v2 55544_extra_v1 55544_extra_v2 555Q4_extra_v1 555Q4_extra_v2 5544_extra_v1 5544_apendice_extra_v2; do
 python3 "f1_verify_$k.py" <"$tmp/cur" >"$tmp/next"
 mv "$tmp/next" "$tmp/cur"
done
mv "$tmp/cur" bank-5544.txt
printf '%s\n' '3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6  bank-5544.txt' | sha256sum -c -
