# Isolated quintet and one or two crossings at order 15

All three results give proper line colourings with at most 15 colours. A long line has at least three points.

| Hypothesis | Proof |
|---|---|
| The 15-point space has a quintet meeting no other long line. The quintet need not be unique. | [Isolated quintet](isolated-quintet/isolated-quintet-proof.md) |
| There is one quintet, no larger line, and exactly one other long line meets the quintet. | [One crossing](one-crossing-quintet/one-crossing-quintet-proof.md) |
| There is one quintet, no larger line, and exactly two other long lines meet the quintet, at different points. | [Two distinct crossings](two-distinct-crossings-quintet/two-distinct-crossings-quintet-proof.md) |

The last proof invokes the independent certificate for at most seven long lines in its small branch. The [small-family archive](../n15-f1-one-triple/packages/at-most-six-and-r7-q1.zip) and [seven-long-lines completion](../n15-f1-one-triple/packages/seven-long-lines-completion.zip) supply that dependency; their scope is not limited to one triple. The arithmetic programs in the proof directories check the estimates, not geometries or realizability. The geometric predicates are not claims for whole F1 arithmetic keys, for two crossings at the same point, or for unrestricted F1.

```sh
(cd isolated-quintet && sha256sum -c SHA256SUMS-ISOLATED && python3 -I verify_isolated_quintet.py | diff -u isolated-quintet-receipt.txt -)
(cd one-crossing-quintet && sha256sum -c SHA256SUMS-ONE-CROSSING && python3 -I verify_one_crossing_quintet.py | diff -u one-crossing-quintet-receipt.txt -)
(cd two-distinct-crossings-quintet && sha256sum -c SHA256SUMS-TWO-DISTINCT && python3 -I verify_two_distinct_crossings_quintet.py | diff -u two-distinct-crossings-quintet-receipt.txt -)
```
