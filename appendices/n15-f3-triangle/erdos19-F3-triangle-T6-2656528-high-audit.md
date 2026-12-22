# Independent audit: F3 triangle, T=6, mask 2656528, e≥7

**ACCEPT, this mask and range only.** Assume a 15-point linear space with exactly three quintets, each pair meeting at a distinct point, and no longer line. Fix the six private triples up to the anchor symmetry to mask 2656528. The attached verification covers all exterior long-line families of size at least seven for this core only. It does not replay the e≤6 colourings and makes no assertion about the other six cores, V6, or the whole problem.

The six private triples and the anchors consume 6×3+3×10=48 distinct pairs. This leaves 57 of the 105 pairs; each exterior long line consumes at least three more, so e≤19. The checked bands 7 through 19 exhaust the high range; Burnside independently finds zero admissible profiles in bands 18–19. The M/P/J partition uses at least two exterior points, exactly one exterior point but no anchor intersection, and exactly one exterior point plus an anchor intersection, respectively. A J line must be a triple with a private point of the opposite quintet. Each J wing is a partial matching and different wings can share at most one point. The staged stabilizers preserve the line categories and remove exactly the equivalences fixing earlier layers. Every admissible marked profile is completed uniquely by two-point lines on uncovered pairs.

I compiled the exact producer source at SHA-256 049b0923c844eda850c10ced8b15f903094c2cbe8ea162170a92ddfb4e4782bf with assertions enabled and replayed 39 disjoint half-open intervals. Their 301 M rows match the original receipt including layer sizes, checked witnesses, retries, and all band totals. The replay produced 443,606 states of (M,P), 121,556,579 checked 15-colourings, 19 rejected construction attempts and no profile without a witness. All interval process states were zero and stderr empty. The source does not invoke the colour constructor for e<7. Every success checks the whole 105-pair partition and incident colour distinctness, apart from the heuristic priority buckets.

The original separate count source reproduced its entire domain receipt byte-for-byte, with exactly the same 301 count rows as the colouring source once retries are dropped. The independent Burnside implementation instead constructs exterior candidates from compatible point masks, computes the full 72-element stabilizer, and sums fixed cycle unions, without using the producer's M or P representatives. Non-J marks form whole cycles and must be mutually compatible. For each cycle of wings, one starting matching determines subsequent matchings; it must return to itself and be compatible with the fixed non-J set. The product yields the J-size polynomial. Separate coefficients for 0, 1 or at least 2 non-J lines divide exactly by the stabilizer order. Every checked exterior-size band and every overlap band agree with both original sources. The Burnside table counts low bands but does not colour or replay them.

The earlier cut in the [published appendix](https://github.com/nicogarrr/erdos-19-efl-n15/commit/f4e4ef4340e27bdd6f065b9383cab3ac59ecd069) already covers exterior families with at most one non-J line. In the present range this accounts for 12,818 marked profiles. The complement has 121,543,761 marked profiles, not a global census. In particular the overlap counts for e=7,8,9,10 are 7,955, 3,829, 933, 101, and zero thereafter.

## Reproduce

```
sha256sum -c SHA256SUMS
python3 checks.py check | diff -u audit-totals.tsv -
c++ -std=c++17 -O3 independent.cpp -o independent
./independent | diff -u independent-receipt.txt -
c++ -std=c++17 -O3 original-count.cpp -o original-count
./original-count | diff -u original-domain.txt -
c++ -std=c++17 -O3 original-control.cpp -o original-control
```

For literal replay, use the lines `LO HI` of `plan.txt` as arguments to `./original-control`, and compare stdout to the matching receipt in `replay/`. No monolithic replay was run. No published resource was changed.
