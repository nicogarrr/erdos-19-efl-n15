# m79: one-sided given cuts of excess six

**Claim.** In a 15-point linear space with 13 triples and every other line a genuine pair, fix a 7|8 cut with no AAW triples and with precisely six repeated AWW marks beyond the first mark of each occupied A row. Then the 79 lines admit a proper 15-colouring. This is a given-cut theorem. It does not establish that every m79 space has such a cut, or cover k≥7.

Here h is the AWW count, r the AAW count (zero), p and q the numbers of pure A and W triples, and k the excess of h over the number of occupied A rows. In particular p+q=13−h. The baseline class key uses h, k, p, q, the ordered A row multiplicities, and the row vector `max(0,h_a−2−t_A(a))` for pure A incidence `t_A(a)`. Equal-multiplicity rows are not quotiented in the deficit vector. The baseline is not an isomorphism census of 15-point spaces.

| h | Deficit subcells |
| --: | --: |
| 8 | 30 |
| 9 | 71 |
| 10 | 78 |
| 11 | 60 |
| 12 | 32 |
| 13 | 7 |
| **Total** | **278** |

## Proofs and executable checks

The `baseline/` files are the same map and deterministic map generator as in the companion k≤5 package. No feasible k6 subcell was settled by the old pin `eed82e896c2c0af818f87dad734a4380bf47cb6c` as a whole-cut result, though the branches use local palette statements at that pin. Each component contains the given-cut bridge and its replay. The aggregate check proves exact equality and disjointness of the supplied subcell keys; example line-colourings are not a proof of uniform coverage by themselves.

| Directory | Given-cut component |
| --- | --- |
| [h8-quads](h8-quads/README.md) | h8, two quads, auxiliary crossing incidence palette |
| [mid-two-trim](mid-two-trim/README.md) | h9..11 with a two-trim reduction to the pinned guarded k4 domains |
| [mid-three-defer](mid-three-defer/README.md) | h9..11, 333 or 432 plus singletons, three deferrals and low-degree W precoverage |
| [h12-two-trim](h12-two-trim/README.md) | h12 guarded two-trim; v3 includes the q=0 singleton fusion guard and hue-8 endpoint absorption |
| [h13-two-trim](h13-two-trim/README.md) | Four guarded h13 two-trim profiles, with hue-8 endpoint absorption |
| [quad-supported](quad-supported/README.md) | Two quads with a supported row, three deferrals |
| [quad-unsupported](quad-unsupported/README.md) | Two unsupported quads; checked crossing schedules and the h13 W supplement |
| [last-h10-h12](last-h10-h12/README.md) | The remaining h10 and h12 non-quad subcells |
| [last-h13-w8](last-h13-w8/README.md) | The remaining h13 profiles 3331111 and 4321111, with new W8 tables |

`COMPONENTS.tsv` records exact source ZIPs, SHA-256 sums, and per-component counts. The extracted components retain their own manifests. This bundle uses only the corrected component versions: in the three-deferral W8 branches, M8 saturates W6 endpoints of both later deferrals; in the two-deferral W9 branches, hue 8 also addresses degree-one-mark endpoints that would otherwise be too large in the final matching.

```sh
sha256sum -c SHA256SUMS
bash replay.sh
```

Replay requires Python 3 without site-packages, xz and a C++17 compiler. No SAT solver is needed. It rebuilds the baseline map, checks the literal examples and finite domains, and compares the exact k6 key sets. `REPLAY.txt` records one run. Component READMEs give half-open replay windows and declarations of internal W coordinates where those differ from the full-line labels A=0..6, W=7..14.
