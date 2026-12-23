# Pure m79, z=1: unique six-pencil, unmatched degree two or three

Private proof and replay, 23 December 2026. For a 15-point linear space with 13 triples and no longer line, write z for the number of points on no triple. We cover z=1, a unique point of triple degree six, and triple degree u in {2,3} at the only support point outside its six-pencil. The result is an exact subfamily, not the whole m79 key.

## Normal form and disjoint topology partition

Relabel the six-pencil centre as 14, the point off support as 13, and the unmatched support point as 12. The six pencil triples are `(2i,2i+1,14)` for i=0..5. The seven remaining triples are on `0..12` and transversal to the six scaffold pairs on `0..11`. They have no repeated pair and external triple degree at most four at each vertex `0..11`, and they meet 12 exactly u times. Conversely any such family gives exactly one geometry on these labels by adding the fixed pencil triples and all otherwise unowned pairs. The root, off-support point and unmatched support point are intrinsic, so the rooted equivalence is precisely full geometric isomorphism on this domain.

Strip 12 from its u triples. The resulting u blue pairs on `0..11` form a matching, distinct from the original perfect red matching of six scaffold pairs. Their union has components which are alternating paths, with red edges at both ends, or alternating cycles. Trivial single-red-edge components are implicit. Denote a nontrivial path with i blue edges by Pi and a cycle with i blue edges by Ci; Ci has i≥2. Each component of a specified type is unique up to an isomorphism preserving the edge colours. Thus the full type is determined by the component types. With u=2, the exhaustive list is C2, P1P1, P2. With u=3 it is C2P1, C3, P1P1P1, P1P2, P3. No two of these topology types overlap: the colours are defined intrinsically after fixing the degree-six point and its unmatched support point.

## Exact enumeration

`pilot.cpp` enumerates the u triples through 12 first, from all 60 transversal possible masks containing 12. At step u it retains exactly the specified topology, for which the matching argument shows there is exactly one orbit. The remaining 7-u triples are added from all 160 transversal masks on `0..11`. Every step imposes pair-linearity and the degree cap four on `0..11`. These constraints are invariant and monotone under deletion, and every geometric target can be ordered with the u distinguished triples first. At each step a coloured incidence graph records the matched point nodes, node 12, fixed-pair nodes, and current external triple nodes. The graph equivalence is exactly the scaffold isomorphism. The new triple of a target, transported along an isomorphism from its predecessor to the stored one, is among the tested masks. Thus induction gives one final representative per full isomorphism class within each topology.

`recount.cpp` independently starts directly from a red-blue representative built as explicit alternating paths/cycles, not from the producer's canonical seed. It uses sparse Traces with different colour-node order, and checks pair-linearity using per-vertex partner masks. It tests canonical equality of its exact final set to the supplied rows, rejecting duplicate or omitted classes. Both canonicalizers are from the nauty/Traces package, not independent libraries.

| Unmatched degree | Type | Classes | Fallback colour certificates |
|---:|:---|---:|---:|
| 2 | C2 | 68,841 | 685 |
| 2 | P1P1 | 1,585,326 | 0 |
| 2 | P2 | 1,072,253 | 5,170 |
| 3 | C2P1 | 89,684 | 0 |
| 3 | C3 | 20,721 | 0 |
| 3 | P1P1P1 | 112,306 | 0 |
| 3 | P1P2 | 685,621 | 0 |
| 3 | P3 | 353,433 | 0 |

Degree two totals 2,726,420 classes. Degree three totals 1,261,765. Together: 3,988,185, of which 5,855 use fallback certificates.

## Explicit colouring and checks

Use seven occupied colours. The main certificate uses six distinct pencil colours and assigns all seven extra triples to distinct occupied colours, with no intersection within any colour. The fallback for blanks assigns all thirteen triples from a general six-edge disjointness matching and one singleton; it does not require that the six pencil anchors each receive an extra triple. For each colour the certificate then assigns a matching of genuine pairs avoiding the vertices already in the colour, with no pair reused across colours. `verify.py` reconstructs triple-owned pairs, checks the exact degree caps and unmatched degree, rejects any pair or triple colour conflict, and independently calculates the residual graph degree: Δ=7 in all 3,988,185 rows. Vizing gives eight fresh colours and therefore fifteen total. Generator heuristics have no authority in accepting the witnesses. The replay rejects corrupted records in each record format.

Geometry TSV is a sorted list of sorted tuples of seven base-10 13-bit masks. Binary main certificate records start with their one-byte record size, seven triple colour bytes, and seven length-prefixed matchings of lexicographic vertex-pair indices. Empty main records use the fallback stream in order. Fallback records contain all thirteen triple colours (pencil first, then the sorted triples) followed by the matchings in the same format. Source and logs are supplied; the large raw streams are reproduced rather than included. Nonempty fallback streams are included in `receipts/`. The two geometry traversals and the colouring verifier ran over every row, not sampled rows. No global census, EFL(14), or two-exterior extension is used.

## Replay

```sh
NAUTY_ROOT=/path/to/extracted/package sh build.sh  # omit NAUTY_ROOT if installed in /usr
# For each table row, e.g. degree 2 and P2:
./pilot 2 P2 m79-u2-P2.tsv
./recount P2 m79-u2-P2.tsv
./absorb m79-u2-P2.tsv m79-u2-P2.cert 90 2>m79-u2-P2-open.log
# For types with fallback, the absorb process above returns 1 because of the expected blanks.
./repair m79-u2-P2.tsv m79-u2-P2.cert m79-u2-P2.repair
python3 verify.py m79-u2-P2.tsv m79-u2-P2.cert m79-u2-P2.repair 2 1072253
# After all types:
sha256sum -c GENERATED.SHA256
python3 fixtures.py fixture-control.tsv .
```

Each stage can run separately. `check.sh` combines the four post-generation steps, but may exceed a single 120-second execution window on a busy machine for the biggest type. Local verified build used C++20, Python 3 with `bit_count`, and Ubuntu 22.04 amd64 `libnauty2-dev` 2.7r3+ds-1 (package SHA-256 `02148e8778906391e71c002c06525f6abfb7e96c0e624ee403180ce780dcd453`), source https://packages.ubuntu.com/jammy/libnauty2-dev and https://pallini.di.uniroma1.it/.

The parent-supplied control TSV (SHA-256 `2fb3eb6b93b736c74dbeb23523108465a1737a0be7d0eed46939256021263c8a`) was checked separately. The eight degree-six controls land in the enumerated classes: four degree-two in P1P1; three degree-three in P1P2 and one in C3. The other eleven have maximum degree 4 or 5 and are outside this theorem. These controls were already coloured; the eight lookups test domain classification, not coverage of any class omitted from the exhaustive counts.

Together with the separate degree 1 and degree 4/5 unique-pencil packages, all z=1 unique-six geometries are covered by exact subfamilies. The separate double-six packages handle z=1 with more than one degree-six point. Thus the z=1 residual in the pencil approach is maximum degree at most five; it does not promote a whole arithmetic key. No publication.
