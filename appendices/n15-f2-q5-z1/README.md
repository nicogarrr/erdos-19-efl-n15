# Two quintets, five quadruples, one point outside the long-line support

Let a finite linear space on 15 points have exactly two quintets, no larger line, five quadruples and exactly one point on no line of size at least three. Let T be the number of triples.

- For **T = 10**, the space admits a proper colouring with at most 15 colours in both anchor orientations. The [complete key and replay](t10/README.md) identify the exact proof and witness data. The frozen v31 key is `042/01/10.5.2.0.0.0.0.0.0.0.0.0.0`.
- When the two quintets are **disjoint**, the space is 15-colourable for T = 0 through 10 and no such space exists for T ≥ 11. The [disjoint-only appendix](disjoint/README.md) gives the constructor, verifier and pair-budget argument. It refers to the disjoint argument in a T = 11 note; the secant certificate for T = 11 is not deposited or claimed here.

The disjoint-only result does not certify the intersecting orientation for T = 0 through 9 or confer any additional whole v31 keys. The T = 10 secant checker verifies 132,713 signatures in its reduction; these are not full isomorphism class counts. No other number of quadruples or unsupported points is covered.

Use each directory's SHA-256 manifest and replay instructions. The original reviewed deposit archive SHA-256 values were `b67851487809d67b2c4f0d2b0a3a57b9e2d078fbcf0d101ccd325033043e6b5b` (T = 10) and `2adaabd89021d7eee827d7e9654a28cc8c35de46c64ff5be3705d7431256c6a0` (disjoint).
