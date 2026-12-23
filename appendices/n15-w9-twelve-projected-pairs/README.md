# W9 with twelve projected pairs: two covered slices

Let a 15-point finite linear space have one sextet and no other line of size greater than four. Project each line meeting at least two of the nine points outside the sextet onto those points. Assume the projection contains exactly twelve pairs. Write `s(w)` for the number of projected triples through `w` plus twice its number of projected quadruples.

| Minimum of `s(w)` | Result | Evidence |
| --- | --- | --- |
| 0 | Proper line colouring with at most 15 colours, with no further restrictions on heavy anchors. | [Proof and replay instructions](min-zero/proof.md) |
| At least 3 | Same conclusion, by an analytic proof. The replay is a set of arithmetic and matching checks only. | [Proof and replay instructions](min-high/proof.md) |
| 1 or 2 | Not covered by this appendix. | |

The minimum-zero replay classifies the projected leaves rooted at a point with `s=0`. It is not a census of complete order-15 spaces or lift assignments. The two results do not close `P=12`.
