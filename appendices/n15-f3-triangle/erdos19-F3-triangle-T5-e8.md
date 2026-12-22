# F3 triangle: all nine five-private cores with exactly eight exterior long lines

Nicolás Iglesias García, 22 December 2026. This post-v0.11 result concerns 15-point spaces with exactly three quintets, distinct pairwise quintet intersections, no larger line, five private triples, and exactly eight exterior long lines. The nine private-triple orbit representatives have separate favourable independent audits.

The 182 disjoint intervals cover 10,427 first-layer rows and 51,963,150 compatible `(M,P)` states. The exact domain contains 1,676,614,374 marked profiles. The earlier cut with at most one exterior non-J line accounts for 165,960 of them (1,023 with zero and 164,937 with one). Literal pair and colour checks covered **all 1,676,448,414 marked profiles outside that cut**. There were 317 discarded construction attempts before verified success and no missing colour witness. The eight-line band does not add coverage to any lower band. Together with prior work this covers `e <= 8` at `T = 5`, and does not cover `e >= 9`, change the arithmetic register, or settle Problem #19.

## Reproduction

The package contains the mathematical sources, exact production/count/Burnside receipts, per-core verdict totals and selected independent replay evidence. The nine original favourable verdicts were for separate cores. Their final reconciliation compared all nine sets of totals; it was not another colour replay. In that reconciliation, the 34 colour replays on 267424 were compared byte-for-byte against production, and the 31 on 267536 were checked through the independent replay manifest. For the other seven cores, the result records the independently reported totals, not a second copy of each audit archive. The production receipts permit rerunning all 182 intervals; individual colour assignments are regenerated, not stored.

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify.py
c++ -O3 -std=c++17 -march=native -UNDEBUG src/burnside.cpp -o burnside.bin
./burnside.bin 8 | cmp - burnside/e8.txt
c++ -O3 -std=c++17 -march=native -UNDEBUG -DCOUNT_ONLY src/staged.cpp -o count.bin
c++ -O3 -std=c++17 -march=native -UNDEBUG src/staged.cpp -o color.bin
for k in 0 1 2 3 4 5 6 7 8; do
  ./count.bin 8 "$k" | cmp - "count/e8-core-$k.txt" || exit 1
  python3 src/lotes.py replay 8 "$k" --max 10000000 || exit 1
done
```

Use `set -o pipefail` in Bash. COUNT_ONLY matches the colour domain by row without finding witnesses. The separately implemented Burnside count matches all three overlap classes by core. Colour replay verifies all 105 pairs and proper incidence colours, returning an error if no checked witness is found.

[Download the reproduction package](erdos19-F3-triangle-T5-e8-audit.zip) (SHA-256 `eafef3d730116d85af474a19169551a5611fd0e6a4e33b0f06a3085281d59db9`).
