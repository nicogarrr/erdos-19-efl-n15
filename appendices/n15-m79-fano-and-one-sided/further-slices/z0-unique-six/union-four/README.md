# Pure m79, z=0: unique six-pencil with exactly four ternas touching the two unmatched points

Private proof and certificate replay, 23 December 2026. Consider thirteen pair-linear triples on full 15-point support. They define a linear space by adding every unowned pair as a genuine 2-line. Suppose the largest triple degree is six, attained at only one point, and exactly four triples meet the two points outside its six-pencil. Then this space admits a fifteen-colouring of all its lines. This is a proper subfamily of `079/00/13.0...`.

## Normal form and exact domain

Label the root 14, its six pairs `(2i,2i+1)` for i=0..5, and the two points outside the pencil 12,13 in nonincreasing order of degree. In a tie either order is allowed. The seven remaining triples are on `0..13`, transversal to the six scaffold pairs, pair-linear, and add at most four incidences at any matched vertex. Label the degree signature `(a,b,e)`, with `a=d(12)`, `b=d(13)` and `e=1` if some triple contains their pair, 0 otherwise. Full support and uniqueness imply `1≤b≤a≤5`. Exactly four triples meet their union iff `a+b−e=4`. The four signatures are `(2,2,0),(3,1,0),(3,2,1),(4,1,1)`. None overlaps another, but where the two degrees are equal the two ordered marks can define distinct orbits of the same underlying nonmarked class.

For a signature the seven extras have counts `e, a−e, b−e, 3` respectively for those containing both, only 12, only 13, or neither. These exact conditions suffice for the full target geometry. The dense nauty traversal tries every possible transversal mask in this order of types, rejecting only pair repetitions and matched-point degree-cap violations. A role-coloured incidence graph has separate cells for the twelve matched points, the singled-out points 12 and 13 individually, the six scaffold pair nodes, and the current extra triples. Preserving those roles is exactly ordered-root equivalence. For any target family, order the extras by the traversal order of types. Inductively its predecessor appears up to equivalence, and the remaining allowed mask transports along that equivalence into the generated candidate list. This proves that every final class appears. Sparse Traces uses a second graph encoding, a different addition order (only 13, neither, only 12, both), and an independent pair-linearity check, then proves exact equality of the final class sets in its own canonical keys. Both canonicalizers belong to the nauty/Traces distribution.

| Signature | Ordered-mark orbits | Δ=5 | Δ=6 | Δ=7 |
|:---|---:|---:|---:|---:|
| (2,2,0) | 7,226,393 | 1,144 | 7,213,193 | 12,056 |
| (3,1,0) | 3,011,016 | 0 | 3,008,033 | 2,983 |
| (3,2,1) | 2,963,393 | 165 | 2,957,611 | 5,617 |
| (4,1,1) | 382,124 | 0 | 382,033 | 91 |
| Total | 13,582,926 | 1,309 | 13,560,870 | 20,747 |

## Explicit colouring and independent checking

Each witness specifies seven colours for the thirteen triples, with six disjoint pairs and one singleton, and places genuine pairs in those colours as matchings. The independent C++ validator reads all geometry and certificate records, computes occupied pairs by explicit incidence, checks signatures and pair-linearity, verifies every assignment (including same-colour triple and pair intersections), and counts the degrees of the uncoloured graph from its actual edges. It rejects any Δ>7. All counts in the table are from this verifier; corrupt colour, truncation, and extra data controls are rejected in every signature. Vizing gives eight new colours, for fifteen total. The Python validator is supplied as an optional second implementation; the verified all-row result in this package comes from `validate.cpp`.

The geometry stream gives sorted rows, each with seven increasing unsigned base-10 masks. The binary certificate uses one byte per record length, thirteen occupied-colour indices (six root triples in scaffold order, then the seven extra triples in mask order), then seven length-prefixed lists of lexicographic pair indices. The attachment carries source, proof, all receipts and the hash manifest, and does not embed the large streams. Replay in stages (the largest producer can take multiple minutes; `replay220.sh` gives eight chunk steps with independent replay seeds defined by the global row offset):

```sh
NAUTY_ROOT=/path/to/extracted/package sh build.sh  # omit NAUTY_ROOT if installed in /usr
./pilot 2 2 0 uq6-220.tsv
./recount 2 2 0 uq6-220.tsv
bash replay220.sh
./validate uq6-220.tsv uq6-220.cert 2 2 0 7226393
# For each other signature, use the corresponding numbers above, and colour directly:
./pilot 3 1 0 uq6-310.tsv
./recount 3 1 0 uq6-310.tsv
./colour uq6-310.tsv uq6-310.cert
./validate uq6-310.tsv uq6-310.cert 3 1 0 3011016
# After all four signatures:
sha256sum -c GENERATED.SHA256
```

C++20 and nauty/Traces are needed; local builds used `libnauty2-dev` 2.7r3+ds-1 on Ubuntu 22.04 amd64 (package SHA-256 `02148e8778906391e71c002c06525f6abfb7e96c0e624ee403180ce780dcd453`; https://packages.ubuntu.com/jammy/libnauty2-dev and https://pallini.di.uniroma1.it/). The different streams and both domain replays are local to these fixed signatures, not a re-run of the old global archive.

With the separate package for at least five touching triples, this reduces the unique-six z=0 residual to precisely the cases with at most three touching triples. Other z=0 branches of maximum degree at most five remain outside these pencil results. No whole key is closed or published.
