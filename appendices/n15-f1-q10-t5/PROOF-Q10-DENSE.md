# F1 with ten quadruples and at least eight triples

A finite linear space on 15 points with exactly one quintet, ten quadruples, no larger line and at least eight triples admits a proper 15-line-colouring. At eleven or more triples the profile is impossible. The only cases with 8, 9 or 10 triples have z=0, where z is the number of points on no long line. This does not assert anything about 5, 6 or 7 triples, other quadruple counts or the full F1 family.

| Triples | Pair lines | Total lines | Exact orbits |
|---:|---:|---:|---:|
| 8 | 11 | 30 | 69,147 |
| 9 | 8 | 28 | 3,879 |
| 10 | 5 | 26 | 86 |
| 11 | 2 | 24 | 0 |

The two positive frozen-v31 keys present in the supplied crosswalk are `030/00/8.10.1.0.0.0.0.0.0.0.0.0.0` and `028/00/9.10.1.0.0.0.0.0.0.0.0.0.0`. The t=10 result and the t>=11 impossibility are whole profiles but do not provide extra keys in that crosswalk.

## Exact reduction

Delete every triple, leaving the same 15 points and replacing every deleted triple by its three pair lines. The result is a member of the independently certified (0,10) parent census. There are 105 point pairs, 10 pairs on the quintet, and 6 on each quadruple. The remaining 35 pairs form the parent's graph of genuine pair lines. The triples of the original geometry give edge-disjoint triangles in that graph. Conversely a set of k edge-disjoint triangles in the graph gives exactly one k-triple extension on those points. Different triangles may share a point; only sharing a pair is forbidden. At least twelve triangles would take at least 36 pairs, so twelve and higher are impossible without enumeration. The certified parent covers both z=0 and z=1; deleting triples is not assumed to preserve z.

The independent verifier chooses a point, enumerates every possible subset of triangles through that point whose other two endpoints are all distinct, and then continues with triangles off that point that share no used pair. This partitions all extensions by the triangles through the chosen point. Practical cutoffs: at least k candidate triangles and 3k pairs in their union are necessary. Since removing triangles does not change the parity of any vertex's degree, the leftover pairs must meet every odd vertex of the union; twice the number of leftover pairs is thus an upper bound for the odd count. Each cutoff only discards impossible branches. The producer instead used edge pivots and alternative canonicalisation. It need not be run to check the proof.

The verification takes the exact witness set and checks the canonical form and uniqueness of each row, every point-pair owner, and proper colour incidence. When enumerating packs it checks that each child is in that witness set, and then requires equality between the set reached and the witness set. Distinct sets of triangles within a parent may produce the same unlabelled child, which is why the proof uses canonical signatures and a set equality. Restoring the shared-point signature and canonicalising by long-line sizes are described in the enclosed README files. The empty t=11 witness file is intentional: its replay enumerates all parents and verifies that no extension exists.

## Upstream dependency and replay

The included `r11-t0q10-witnesses.tsv` is byte-identical to the parent in the complete no-triples/high-q certificate, archive SHA-256 `1e1eff869515715d223f20a0ba0c8d7420e1b3ee5315015daadafa388346552a` and local proof commit `195f44d8464d2bc7184ce23ade8e14b033c52988`. Verify that parent census through its exact q ladder (see `README-HIGH-Q.md`); a file hash alone is not proof of parent completeness. All 5,021 parent orbits (5,012 z=0 and 9 z=1) are read by each replay here.

With standard Python 3.10 or later (assertions on and no third-party packages):

```bash
sha256sum -c SHA256SUMS
bash replay-q10-dense.sh
```

The verification scripts do not use the C++ colourer or depend on its success as a search heuristic. The receipt files record expected totals, not substitutes for replay.
