# Two quintets, five quadruples and one point outside the long-line support

Let a finite linear space on 15 points have exactly two quintets, no larger line, five quadruples and exactly one point on no line of size at least three. Let T be the number of triples. For every T from 0 through 11 the space is properly line-colourable with at most 15 colours, covering the complete 12-key band of the frozen v31 register. The disjoint orientation is impossible at T=11.

| T | Intersecting quintets | Disjoint quintets |
| --- | --- | --- |
| 0–2 | [Exact domains and literal witnesses](through-nine/secant-t0-2/README.md) | [Disjoint certificate](disjoint/README.md) |
| 3–9 | [Exact traversal and checked in-memory witnesses](through-nine/secant-t3-9/README.md) | [Disjoint certificate](disjoint/README.md) |
| 10 | [Existing complete T=10 key and replay](t10/README.md) | [Disjoint certificate](disjoint/README.md) |
| 11 | [Existing secant evidence for T=11](t11/README.md) | [Contact-budget impossibility](t11/f2-secant-q5-z1-t11-readme.md) |

The new secant deposits close ten full keys, T=0 through 9, because their disjoint orientation was already covered. T=10 and T=11 are supporting antecedents, not claimed as new. For T=3 through 9 the replay constructs and verifies 25,754,131 colourings on reduced signatures across 248 bases. The counts are not full isomorphism class counts; witness streams for those seven T values are regenerated in memory. Use each directory's SHA-256 manifest and replay instructions. This appendix makes no claim at T≥12, for other values of z or for a different number of quadruples.

Original reviewed deposit archive SHA-256 values:

- [Secants T=0–2](through-nine/secant-t0-2/README.md): `953aa0d96fc3934e6a7380a5b6602121dec222534dbfb24e44824c9eaf30df84`
- [Secants T=3–9](through-nine/secant-t3-9/README.md): `51944624bd87433a040c73e6627e6663ca69b25578bede22bd2674477bd48fac`
- [Disjoint band](disjoint/README.md): `2adaabd89021d7eee827d7e9654a28cc8c35de46c64ff5be3705d7431256c6a0`
- [T=10](t10/README.md): `b67851487809d67b2c4f0d2b0a3a57b9e2d078fbcf0d101ccd325033043e6b5b`
- [T=11](t11/README.md): `6989e913ec2692cf2d5a290b72b299e8aaffb4e803a81050974772574de38c05`
