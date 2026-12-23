# W9 with twelve projected pairs and minimum surplus one: two slices

Let a 15-point finite linear space have a unique sextet and no other line larger than four. Project the lines that meet at least two of the nine points outside the sextet onto those nine points. Suppose this gives twelve pairs. Write `s(w)` for the number of projected triples through `w` plus twice its number of projected quadruples, and let `q` count projected quadruples.

Both slices below admit a proper line colouring with at most 15 colours without further restrictions on heavy anchors.

| Covered slice | Proof and replay |
| --- | --- |
| `q=2` and minimum `s=1` | [Proof](min-one-q2/proof.md) |
| `q=1` and exactly one point `x` with `s(x)=1`, all other points satisfying `s(w)>=3` | [Proof](min-one-q1-others-high/proof.md) |

The two replays enumerate projected pair configurations, not full spaces or lift assignments. They do not cover `q=0`, the other `q=1` cases, or minimum `s=2`. The [minimum-zero and minimum-at-least-three slices](README.md) are separate results.
