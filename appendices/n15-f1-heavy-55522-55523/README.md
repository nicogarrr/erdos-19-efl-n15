# Erdős #19: one quintet, three rows of five and two small heavy rows

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,5,2,2)` or `(5,5,5,3,2)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction.

Each profile has its own self-contained proof and replay. Both cover all 4,919 exterior cores with zero failures:

| Profile | Proof and replay | Initial pairs | Representatives | Replay bank SHA-256 |
| --- | --- | ---: | ---: | --- |
| `(5,5,5,2,2)` | [Proof](55522/f1_55522_proof.md), [replay](55522/README.md), [receipt](55522/f1_55522_receipt.txt) | 961,314 | 86,559 | `2caf46962c20c70241d7ba59239e9dbac25eeab0fcb428a8fdf2cf4aa55e877c` |
| `(5,5,5,3,2)` | [Proof](55523/f1_55523_proof.md), [replay](55523/README.md), [receipt](55523/f1_55523_receipt.txt) | 961,293 | 86,552 | `714156ac840110625c0f6f234d137d4eb8139bba2471c5a127b52fbc938ddb4e` |

The earlier audit reconciled and reran its partitioned searches. The additional replays in this appendix reconstruct different witness banks with 312 and 1,560 profile-specific variants, respectively, and reproduce the same aggregate counts. The counts refer to initial pairs or their representatives, not complete spaces.

Together with the earlier [four rows of five](../n15-f1-heavy-5555q/README.md), [three rows of five and two of four](../n15-f1-heavy-55544/README.md), [three rows of five, one of four and one of two or three](../n15-f1-heavy-5554q/README.md), and [three rows of five and two of three](../n15-f1-heavy-55533/README.md) results, this covers the five-heavy profiles with at least three rows of five. It does not cover all five-heavy profiles or all one-quintet cases.
