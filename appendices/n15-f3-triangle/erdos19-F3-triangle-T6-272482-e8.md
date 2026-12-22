# F3 triangle, T=6, core 272482, exactly eight exterior long lines

Nicolás Iglesias García, 22 December 2026. This scope concerns exactly three quintets meeting pairwise in distinct points at order 15 and private core 272482 with six private triples. At e=8, the 22,890 profiles with at most one non-J exterior long line belong to the earlier cut; all 74,943,376 remaining marked profiles in the band have been checked literally. There are 1,348 first-layer rows in 12 consecutive intervals. This is not a result for e≥9, for other cores, or a census of non-isomorphic spaces.


[Audit archive: proofs, 12 verdict references, receipts and source](erdos19-F3-triangle-T6-272482-e8-audit.zip).

## Audit

`independent-verdict-index.tsv` identifies the audited input of each of the twelve favourable interval verdicts by exact range and archive hash. The first ten received separate independent replays; the final two were independently replayed by the successor auditor, who also independently reproduced the full reconciliation and e=8 Burnside count. The audit index cites the distinct source packages, not twelve separate executions of the full computation. The colour and domain receipts in this archive are the unchanged producer bytes; independent Burnside totals and tables were also reproduced byte for byte. Burnside gives 171 with zero non-J lines, 22,719 with one, and 74,943,376 with at least two.

## Reproduction

Check `sha256sum -c SHA256SUMS`. Run `python3 reconcile-e8-12.py` to regenerate the per-interval and per-row reconciliation TSVs. Compile with C++17 and assertions enabled, e.g. `g++ -O3 -std=c++17 -UNDEBUG independent-e8-only.cpp -o independent-e8-only`, then `./independent-e8-only | cmp - independent-e8-only.stdout`. Build the producer and domain counter the same way and follow the commands in `e8-source-provenance.md` and the interval checker scripts. The zero-initialized columns for other e values are not computed band totals.

## Editorial changes

The original integrated producer ZIP is pinned by SHA-256 `98af0d1e7e9351deb53f0371ca3af388c444f4f07d6bca8a1dcbac34d44e0d8e`. This publication package omits the historical cover notes whose review status was superseded. The first comment of `independent-e8-only.cpp` formerly named 43169; the corrected label is 272482. Everything after the first line is unchanged, and both versions compiled and reproduced the same saved stdout. Original source SHA-256 `1bf5fb968e272ca9bfce04d923837710ab3adb19b004f31c66b86e7a7fd950b0`; corrected source SHA-256 `f6b601be2dafdd553a025ac5ac34e420e569801e914f31344fb047f60cc4fc65`. The original integrated ZIP is retained unchanged.
