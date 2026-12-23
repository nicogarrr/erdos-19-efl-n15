# m79 weak cuts: support 15 and maximum ternary degree 3

**Claim.** Every linear 3-uniform hypergraph with 15 supported points, 13 triples and maximum ternary degree 3 has a 7|8 cut with at most one AAW triple. Of the 17,512,121 bicolored incidence graph classes generated, the exact minimum #AAW is 0 in 17,501,373 classes and 1 in 10,748. All 64 shards exhausted, with no counterexample. This also proves the disjoint-AAW weak predicate in this domain. It does not establish a signed colouring predicate.

## Enumeration and checking

The two parts of the incidence graph have 15 points and 13 triples. The first part has degrees 1 through 3 (all points are supported, and the maximum degree is 3), and the second part has degree 3. Edge count is 39. `-Z1` requires that any two second-part vertices have at most one common neighbor, equivalent to the original linearity condition. It also precludes repeated triples. The incidence graph model is equivalent up to isomorphisms preserving the two parts. `genbg` enumerates bicolored graph classes, and `res/64` is its generator partition; all 64 residues were run. Neither connectedness nor further restrictions are imposed.

The checker reads each graph6 row, verifies the incidences, then tries seven-subsets of the points, computes #AAW and selects a minimum. It stops at zero if reached, as no smaller value is possible, and separately rechecks the chosen witness by a vertex loop. Any minimum >= 2 is a counterexample and makes replay fail. No SAT encoding, pencil normalization or signed colouring conditions are used in this proof.

## Replay

Use nauty-genbg 2.7r3+ds-1, a C++17 compiler and Bash. The output totals for all shards are in `counts.tsv`; raw generator/checker receipts for each shard are in `receipts/`. For an executable named genbg instead of nauty-genbg, set `GENBG=genbg`.

```sh
bash replay.sh       # All 64 shards; allow several minutes
bash replay.sh 0 23 63  # Example replay of selected shards
```

For an explicit per-class witness stream for any shard, omit `--quiet` on the checker. Example:

```sh
c++ -std=c++17 -O3 check_g6_weak.cpp -o check_g6_weak
nauty-genbg -Z1 -d1:3 -D3:3 15 13 39:39 0/64 | ./check_g6_weak 0 3
```

The stream is TSV: graph6 geometry, decimal 15-bit A mask and exact minimum #AAW. The archive carries the full receipts, not the multi-million-row witness streams. This package records the completed census and its deterministic replay; independent verification is separate.
