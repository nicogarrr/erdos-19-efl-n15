# A single AAW triple with both A endpoints in AWW rows

A 15-point finite linear space has 13 triples and no larger line. In a 7|8 cut A|W, suppose exactly one crossing triple is of type AAW (two points in A), both of its A endpoints occur in AWW triples, and there are at least two AWW triples. Remove the single AAW temporarily and replace it with its three pairs. The [bridge](PROOF-ONE-AAW.md) completes a proper 15-colouring whenever an eight-colour first stage in this virtual system colours the two cores, restores the AWW triples, and absorbs one genuine cross pair at every empty A row. This is a theorem for exactly **one** AAW triple, not two. The endpoint condition is not a count of AAW triples.

Here h counts AWW triples and k is the sum of occurrences beyond the first in each occupied A row. Write h_a for the number of AWW triples at a point a of A, t_A(a) for its pure A triple count and q for the pure W triple count. The first-stage sources below apply to the virtual domain (12 triples), with their listed restrictions. In particular, do not use a nine-colour starting construction in this bridge.

| h | k | Additional hypotheses | First-stage evidence |
| --- | --- | --- | --- |
| 6–8 | At most 1 | None beyond the endpoint condition | [One-sided reserves](../../n15-m79-fano-and-one-sided/at-most-one-repeat/ONE_SIDED_PROOF.md), as composed in the bridge proof |
| 6 | 3 | h_a ≤ 2 + t_A(a) | [Three excesses](../../n15-m79-fano-and-one-sided/low-crossing-cuts/h4-h6-three/PROOF-H456-K3.md) |
| 6–7 | 4 | h_a ≤ 2 + t_A(a); at h=6, q≥1 and profile (4,2) or (3,3); at h=7, profile (4,2,1), (3,3,1), or (3,2,2) | [Four excesses, h=6–7](../../n15-m79-fano-and-one-sided/low-crossing-cuts/h6-h7-four/PROOF-H67-K4.md) |
| 8 | 4 | Profile (3,2,2,1) and the triple-row point lies on a pure A triple | [Four excesses, h=8](../../n15-m79-fano-and-one-sided/further-slices/h8-four/PROOF-H8-K4.md) |
| 9 | 4 | h_a ≤ 2 + t_A(a), profile (2,2,2,2,1), (3,2,2,1,1), (3,3,1,1,1), or (4,2,1,1,1) | [Four excesses, h=9](../../n15-m79-fano-and-one-sided/further-slices/h9-four/PROOF-H9-K4.md) |

For h≤5 use the separate [low-crossing theorem](../low-crossings/PROOF.md) under its own load condition; it does not require both endpoints to be touched. The bridge does not claim every 79-line space has a qualifying cut. Its two literal controls, verified by `python3 verify_controls.py`, are not a coverage count or whole-key claims. Verify deposited bridge files with `sha256sum -c SHA256SUMS`; the README itself is an added coverage guide. Original reviewed bridge archive SHA-256: `0c373bf51c0f4b5df97c4f290057fac0dd327d9439de8c263a0d9c6d3400e850`.
