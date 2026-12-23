# m79: one-sided given cuts of excess at most five

**Claim.** Consider a 15-point linear space with 13 triples and every other line a genuine pair. Fix a 7|8 cut, with A the seven-point side, with no AAW triples, and with at most five repeated AWW marks beyond the first mark of each occupied A row. Then the 79 lines admit a proper 15-colouring. This is a given-cut result. It does not establish that an arbitrary m79 space has such a cut, or cover k≥6.

Here h is the AWW count, r the AAW count (zero), p and q the numbers of pure A and W triples, and k the excess of the AWW count over the number of occupied A rows. In particular p+q=13−h. The class key uses h, k, p, q, sorted A-row marks, and the labelled row vector `max(0,h_a−2−t_A(a))` where `t_A(a)` is the number of pure A triples at row a. The map does not quotient rows of equal multiplicity and is not an isomorphism census of 15-point spaces.

| Excess k | Pinned subcells | New subcells | Total |
| --- | ---: | ---: | ---: |
| 0 | 47 | 0 | 47 |
| 1 | 46 | 0 | 46 |
| 2 | 82 | 31 | 113 |
| 3 | 94 | 92 | 186 |
| 4 | 63 | 154 | 217 |
| 5 | 0 | 231 | 231 |
| **All** | **332** | **508** | **840** |

## Proof and replay

The pinned baseline is commit `eed82e896c2c0af818f87dad734a4380bf47cb6c`; dependencies on the deleted-pair A projection lemmas are pinned separately in the proofs. The map records 1,350 feasible deficit subcells across all k, and eight infeasible coarse keys. The six proof directories fill every one of the 508 feasible baseline gaps at k≤5. `check_coverage.py` compares the exact sets of keys; it checks accounting, not the proofs of the local bridges. The proof files, with the pinned lemmas and finite palette certificates they cite, establish the given-cut claim. The independent literal 79-line checks are examples, not a substitute for the proofs or a census of geometries.

| Directory | Scope |
| --- | --- |
| [map-k2](map-k2/README.md) | Baseline map and the 31 remaining k2 subcells |
| [k3](k3/README.md) | The 92 remaining k3 subcells |
| [k4-h6-h10](k4-h6-h10/README.md) | The 136 k4 subcells at h6..10 |
| [k4-h11](k4-h11/README.md) | The 18 k4 subcells at h11; corrected replay package v2 |
| [k5-h7-h11](k5-h7-h11/README.md) | The 213 k5 subcells at h7..11 |
| [k5-h12](k5-h12/README.md) | The remaining 18 k5 subcells, all at h12 |
| [a321-p2](a321-p2/README.md) | The exact restricted p=2 A certificate used by the k5 proof; this is a dependency, not another band |

```sh
sha256sum -c SHA256SUMS
bash replay.sh
```

This uses Python 3 without site packages, xz and a C++17 compiler for the restricted A certificate. No SAT solver is needed for verification. The optional generators of literal examples are documented in each band. `REPLAY.txt` records one run. Each component retains its original contents and manifest. Files use A=0..6 and W=7..14, and window indices are zero-based and half-open.
