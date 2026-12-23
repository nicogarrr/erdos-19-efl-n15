# Further pure 79-line slices: cuts and six-pencils

The 15-point space has 13 triples and no larger lines. Every row below gives a proper line colouring with at most 15 colours under the row's own conditions. This extends the [earlier Fano and one-sided cut appendix](../README.md); it does not close either whole m=79 key.

## More one-sided 7|8 cuts

Let every crossing triple use one point of the 7-point side A and two of the 8-point side. Let h be the number of crossings and h_a the count at a point a of A. A pure A triple is entirely in A; let t_A(a) count those through a. Require h_a ≤ 2 + t_A(a) at every A point. Row profiles list only positive multiplicities.

| h | Excess | Additional restriction | Proof and replay |
| --- | --- | --- | --- |
| 7 | 3 | Four occupied rows | [h=7](h7-three/PROOF-H7-K3.md) |
| 8 | 4 | Profile (3,2,2,1) only | [h=8](h8-four/PROOF-H8-K4.md) |
| 10 | 4 | Profiles (2,2,2,2,1,1) or (3,2,2,1,1,1) only | [h=10, r1](h10-four/PROOF-K4-H10.md) |
| 11 | 4 | Profiles (2,2,2,2,1,1,1) or (3,2,2,1,1,1,1) only | [h=11](h11-four/PROOF-H11-K4.md) |

In particular this appendix does not claim h=9 with four excesses or the unlisted row profiles. The cut tables check auxiliary local inputs, not full 15-point spaces.

## Six-pencil slices

A six-pencil consists of the six triples through a point of triple degree six. The support is the union of all triples, and z is the number of points outside it.

| Hypothesis | Certified domain | Proof and replay |
| --- | --- | --- |
| z=1, unique six-pencil, the remaining support point outside the pencil has triple degree 2 or 3 | 3,988,185 classes in the stated domain | [z=1 degree 2 or 3](z1-unmatched-2-3/README.md) |
| z=0, maximum triple degree six attained at two or more points | 285,915 literal forms with marked roots | [z=0 double six](z0-double-six/README.md) |
| z=0, maximum triple degree six attained uniquely, at least five triples meet the two points outside the pencil | 4,430,097 ordered-unmatched-point orbits | [z=0 unique six](z0-unique-six/README.md) |

The pencil counts use different normal forms and must not be added or treated as counts of ordinary isomorphism classes. The pencil packages include the proofs, generators, independent checkers, exact hashes and receipts; the large generated streams are reproduced as described in each package. Each directory's manifest covers its deposited inputs.

The h=7, h=8 and h=11 negative-control receipts normalize local filesystem prefixes to filenames. Their deposited manifests reflect this presentation-only change; proof, checker and data bytes are unchanged. Original reviewed archive digests (SHA-256):

- h=7: `015d7ef05ee21f6594259296ce7e4394f2fec3793aec58adeca85dceff45c4c8`
- h=8: `9ff37802518140886d10104ce137d285929315be6e83f6ca7bc5deca35108e7d`
- h=11: `96204960db013ecbc23fbecd708f858027c08ca86dc9248e56d27b182baadc26`
