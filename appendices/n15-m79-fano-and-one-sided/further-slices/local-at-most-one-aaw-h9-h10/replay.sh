#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1:-}" in ''|--local) ;; *) printf 'Usage: sh replay.sh [--local]\n' >&2; exit 2;; esac
sha256sum -c SHA256SUMS
for proof in h9k234 h9k56 h10k345 h10k67; do
 printf '\nBand %s\n' "$proof"
 sh "bands/$proof/replay.sh" --fresh
done
if [ "${1:-}" != --local ]; then
 (cd prerequisites/at-most-one-repeat; sha256sum -c ONE_SIDED_SHA256SUMS; python3 verify_one_sided.py left_palette_cert.tsv left_palette_merge_0.tsv left_palette_merge_2.tsv one_sided_final_cert.tsv)
 (cd prerequisites/two-repeat-h6-h8; sha256sum -c TWO_REPEAT_SHA256SUMS; python3 verify_two_repeat.py 'left_palette_merge2_0,0.tsv' 'left_palette_merge2_2,2.tsv' 'left_palette_merge2_0,1.tsv' 'left_palette_merge2_0,2.tsv' 'left_palette_merge2_2,3.tsv' two_repeat_6_8_cert.tsv)
 (cd prerequisites/three-repeat-h8-h9; sha256sum -c THREE_REPEAT_SHA256SUMS; python3 verify_three_repeat.py left_k3_cert.tsv three_repeat_8_9_cert.tsv)
else
 printf 'Previously deposited prerequisite tables checked by hash only (--local).\n'
fi
printf 'PASS h9 and h10, r=0 or r=1, given cut\n'
