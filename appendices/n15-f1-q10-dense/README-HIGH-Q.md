# Order 15, one quintet: no triples, or at least 12 quadruples

Private producer evidence. Assume a finite linear space on 15 points with exactly one quintet, no longer line, t triples and q quadruples. No claim is made about general F1 or Erdős #19. This archive covers, for every z (points on no long line), the union of two domains:

* `t=0`, all q. The elementary m count is `96−2t−5q`; q=0–2 here follows from Proposition 9 and Theorem 14 of [Kirchweger, Peitl and Szeider](https://drops.dagstuhl.de/storage/00lipics/lipics-vol271-sat2023/LIPIcs.SAT.2023.13/LIPIcs.SAT.2023.13.pdf). For q=3 through q=13 we provide exhaustive literal 15-colourings. The exact `(0,14)` domain is empty. Having 14 or more quadruples is impossible even if there are triples: keep the quintet and 14 quadruples, remove every other long line, and complete the uncovered pairs. This would give the impossible `(0,14)` profile.
* `q>=12`, all t. With q=12, all t=0 through 6 have literal witnesses covering the exact domains and t=7 is empty. With q=13, t=0 through 3 have literal witnesses, and t=4 is empty. In each case any larger t could be reduced to the empty domain by removing excess triples and adding the uncovered genuine pairs, so those larger values are impossible as well. The same reasoning applies regardless of z, which may change under removal.

These scopes cover 32 entries of the supplied frozen-v31 crosswalk before accounting for prior deposits, not 32 new ones. The colouring branches and empty branches are kept distinct. The parity/projection appendix gives a separate elementary exclusion check: two original row-budget exclusions and four parity exclusions. The latter four are all already excluded by the q>=14 exact result; do not count them again.

## Completeness and the two replay stages

Each row uses the shared-point signature from `README.md` of the first small-family package, copied here for its proof and format description. The seed contains the exact q=3–6 domains. The `verify.py` script independently enumerates these domains by a least-unresolved-line-pair branch and checks each literal proper colouring and every point-pair owner. It does not import the producer. The given seed is the q-only selection of the already checked small-family covers, with the original canonicalizations.

For an augmentation with t>0, remove any one triple, keep the same 15 points, and replace its now-unowned pairs by their corresponding pair lines. With t=0, remove one quadruple and replace its six pairs instead. The parent is in the preceding exact band. Restoring the deleted line is exactly choosing 3 or 4 of the 15 points with no point pair already owned by an existing long line. Isomorphisms of parents carry candidate subsets to candidate subsets. Thus it is complete to check every old point subset of the right size in one representative of each preceding orbit, even if deleting a long line lowers its support. Nothing assumes a canonical parent or assumes that z is unchanged.

The producer `augment.py` works at the level of distinct point-incidence types (one representative for a nonzero mask, and as many points of type zero as needed). The verifier `verify_augment.py` independently reconstructs all 15 individual parent points and enumerates all point subsets, then removes duplicates only after constructing the child signatures. It verifies exact equality of the resulting canonical domain with the checked witness rows, no repeated row, all 105 pair owners, and all point-colour incidences. It treats a genuinely empty target as success only on complete checking of a supplied nonempty exact parent file and finding no eligible child.

Canonicalization preserves the three size classes in order. Within each class, refine into ordered cells by the multiset of the sorted rank multisets of its incident shared points. The old cell stays primary, so no refinement merges cells. This construction is equivariant under size-preserving relabellings. At 10 or fewer long labels, examine every order within each final tied cell and take the least resulting signature. At more than 10 labels, recursively select the first smallest nonsingleton cell, try each of its members as the first singleton of a split, refine again, and use the least leaf signature. In both algorithms isomorphic inputs have identical possible signatures, and any equal output exhibits a size-preserving isomorphism. The producer and verifier implement this process separately.

## Replay

Use Python 3.10+ with assertions enabled. No solver or library is used in verification. The separate C++ witness producer is optional.

```sh
sha256sum -c SHA256SUMS-HIGH-Q
python3 verify.py --profile 0 3 --profile 0 4 --profile 0 5 --profile 0 6 q-only-r6-seed-witnesses.tsv
sh replay-high-q.sh
python3 verify_anchor_projection_parity.py
```

`replay-high-q.sh` checks the ladders in dependency order. The first augmentation extracts the q=6 rows from the verified seed while reading the parent; there is no separate noncertified file. The optional `--crosswalk FILE` flag on the parity checker verifies the exact two-plus-four exclusion set against the received 374-row F1 filter from the frozen crosswalk. The parity rule applies to the genuine-pair graph on the active exterior. If its order n is even, outside vertices unincident with an even projected line have odd leave degree; even projected lines are anchored triples and unanchored quadruples. Their total incidence is `2a+4(q−b)` with a,b the anchored triple and quadruple counts. The leave must have at least `n−2a−4(q−b)` endpoints. This holds even when the incidence count double counts vertices, because it is only an upper bound on their union size.
