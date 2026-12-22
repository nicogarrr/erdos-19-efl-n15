# F3 triangle: exactly four private triples and exactly seven exterior long lines

Nicolás Iglesias García, 22 December 2026. The scope is a linear space on 15 points having exactly three quintets and no larger line, with distinct pairwise quintet intersections. There are exactly four private triples (`T=4`) and seven exterior long lines (`e=7`). The eight canonical private cores are 596, 5137, 5140, 5188, 5216, 263264, 267520 and 270594.

The eight separately audited core domains contain 1,325,448,480 marked profiles. The earlier cut with at most one exterior non-J line accounts for 331,286 (2,820 with zero and 328,466 with one). The literal pair and colour checks cover **1,325,117,194 marked profiles** with at least two exterior non-J lines. Across all eight cores there were 3,548 discarded construction attempts before successful checking and no missing witness. Independent Burnside counting agrees in each class on each core. These are marked orbit profiles, not distinct unmarked spaces. It does not cover `e=7` at `T<4`, higher bands, other geometries, the arithmetic register as a whole, or Problem #19.

## Reproduction

This package contains the mathematical sources, the scoped production receipts for the eight accepted cores, the per-core reconciliation and a verifier. It deliberately excludes counts of other private cores even when those were present in the broader pilot archive. Each of the 277 jobs checks a block of first-mark rows or a disjoint interval of second marks within one row. Each core received a favourable verdict after independent replay. The editor matched all 2,511 scoped receipt files against the independent captures byte for byte (including stdout, stderr and digest sidecars). Each matching file is stored once in the ZIP. The `independent/` directory contains the eight independent replay totals and scoped digest lists that point to the receipt bytes included here.

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify.py
c++ -O3 -std=c++17 -UNDEBUG producer.cpp -o producer
c++ -O3 -std=c++17 -UNDEBUG burnside.cpp -o burnside
for mask in 596 5137 5140 5188 5216 263264 267520 270594; do
  python3 -I -B verify.py --burnside "$mask" --replay "$mask" || exit 1
done
```

This regenerates domain and colour receipts with assertions enabled. The producer groups by canonical first non-J mark, splits large rows by second non-J mark, completes each compatible non-J set with J matchings modulo its stabilizer, and fills the unused pairs. Its literal checks then verify colour range, distinct colours at each point, and exact ownership of all 105 pairs. The independent domain program instead counts invariant exterior sets as compatible unions of permutation cycles, split by the number of non-J lines. The package's verifier checks the partitions, per-row count and colour agreement, and all eight Burnside classes. Colour witnesses are generated and checked when the code runs, not stored individually.

[Download the reproduction package](erdos19-F3-triangle-T4-e7-audit.zip) (SHA-256 `90609a8bf7ba860175753332ee0bb135b6cb5f39f72dace9e815fd7cf86b15f3`).
