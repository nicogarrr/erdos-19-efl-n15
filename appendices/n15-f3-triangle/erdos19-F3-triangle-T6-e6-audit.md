# Independent audit: F3 anchor triangle, T=6/e=6

**ACCEPT for this precise marked slice.** With 15 points, exactly three quintets, no larger line, and three distinct pairwise quintet intersections, all configurations with six private triples and exactly six non-anchor exterior triples or quadruples admit a proper 15-colouring. This does not close any other slice, V6, or Erdős #19.

## Scope and source review

The quintet union has 12 points, with three private points per quintet and one intersection opposite each quintet. A non-anchor line meets any quintet at most once. A non-anchor long line disjoint from the three exterior points cannot contain a quintet intersection: an intersection is in two quintets, which exclude all other points they contain, and at most one point from the opposite quintet may be used. Thus a private long line consists of one private point per quintet. Compatibility of the six private triples is exactly the requirement that no two share a pair. Every anchor-preserving symmetry is a permutation of the three quintets, independent reindexing of their private points, and a permutation of the three exterior points. This is the only equivalence used for the marked counts.

The producer divides exterior lines into M (at least two exterior points), P (exactly one exterior point, no intersection), and J (exactly one exterior point and one intersection). An M line uses a unique exterior pair, so there are at most three. A J line can only be a triple containing the intersection, one opposite private point, and the exterior point. Within a wing, the J triples form a partial matching, and different wings cannot share more than one point. The source enumerates compatible choices for M and P, then the J matchings compatible with both, keeping minima under each successive setwise stabilizer. The sum of J bucket sizes is exactly six minus the number of M and P lines. The stage partition is invariant, and the staged minima give one representative per orbit. The remaining pairs have a unique completion as two-point lines.

Each successful output from the constructor was checked with assertions enabled: valid colour range, no repeated colour at a point, no repeated pair, and exactly 105 pairs accounted for. In this version the point-incidence masks produce the line graph and the saturation bucket invariant tracks the uncoloured lines by the number of distinct forbidden colours. Its tie order is the descending static key (degree bucket, generator rank, then earlier line index), as in the proof. Buckets 0 through 15 cover all attainable saturations. A bucket is always populated when a line remains uncoloured, and the saturation-15 case is rejected as a construction attempt. These optimizations do not modify the literal certificate checks. Attempts discarded before success are not independent profiles. The seeded construction supplies witnesses; the checker does not treat a probability as a certificate.

## Literal replay and independent domain count

I freshly compiled `original-control.cpp` with `c++ -O3 -std=c++17 -march=native` and no `-DNDEBUG`. The seven private cores were replayed using 20 load-balanced, disjoint half-open M intervals. All 20 intervals exited 0 with empty stderr. All 5,273 raw M rows matched the original receipt, including representatives of (M,P), profiles and rejected attempts. Their footers and total are consistent: 2,482,815 (M,P) states, 39,658,788 checked colourings, 104 rejected attempts, no uncoloured case. No monolithic process was rerun. `replay/` contains the emitted outputs and statuses; `replay_check.py` checks each interval and exact coverage.

The independent `independent.cpp` count starts from compatible size-six sets of private triples. It enumerates 2,412 labelled private settings and gets seven orbits. It obtains legal triples and quadruples directly from point masks and compatibility with the quintets and fixed private core. For each stabilizer action it enumerates the induced permutation cycles on those legal exterior marks, discards internally incompatible cycles, and counts compatible unions of entire cycles of total size six. Burnside averages fixed sets, without using M/P/J normalization, producer row data, or any colouring construction. The separate orbit counts by number of non-J marks use the invariance of J under the same group. Each average is integral. All seven orbit counts match the independently replayed literal source, as do stabilizer sizes and candidate totals (after adding 27 J candidates to each original header's M+P total).

The [published F3 triangle appendix](https://github.com/nicogarrr/erdos-19-efl-n15/commit/f4e4ef4340e27bdd6f065b9383cab3ac59ecd069) already covers exterior families with at most one non-J line. Of this slice's profiles, 3,813 have zero and 197,011 have one: exclude these 200,824 when counting progress over that cut. The other 39,457,964 marked profiles have at least two non-J marks. These are counts for this slice, not a percentage or global census.

## Reproduce

```
sha256sum -c SHA256SUMS
python3 replay_check.py check | diff -u replay-totals.tsv -
c++ -Wall -Wextra -O3 -std=c++17 independent.cpp -o independent
./independent | diff -u independent-receipt.txt -
python3 domain_check.py | diff -u audit-totals.tsv -
```

For a fresh literal replay compile the original as above, then use the triples `CORE LO HI` in `plan.txt` as `./original-control CORE LO HI`. Save the results outside `replay/` and compare each stdout byte-for-byte with the corresponding receipt; stderr should be empty and independent exit status zero. No published resources were modified during this audit.
