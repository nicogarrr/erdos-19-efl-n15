# Erdős #19: high two-AAW cuts with one off-support point at maximum degree three, five or six

Let a 15-point finite linear space have exactly 13 triples and no larger line. Suppose exactly one point is not on a triple and the largest number of triples through a point is three, five or six. Then there is a 7|8 partition `A|W` with exactly two triples having two points in `A` and at least eight triples having one point in `A`. This is a cut-existence result; maximum triple degree four is not covered here.

| Maximum triple degree | Proof and replay | Verification domain |
|---|---|---|
| 3 | [Pinned proof, masks and replay](https://github.com/nicogarrr/erdos-19-efl-n15/blob/448f18819c0aae6afa9385f625d1f6e7e3b382b2/appendices/n15-m79-fano-and-one-sided/further-slices/z1d3-high-r2/README.md) | 729,322 classes, one checked cut per class. |
| 5 | [Proof and replay here](README.md) | 34 branches covering 732,666,005 labelled projections. Of those, 62,435 go to the endpoint stage, where 242,718,080 legal lifts were checked. These are search counts, not isomorphism counts. |
| 6 | [Pinned proof, geometries, masks and replay](https://github.com/nicogarrr/erdos-19-efl-n15/blob/0f306b6d086b64a19c70b61ac990a8f89fa32add/appendices/n15-m79-fano-and-one-sided/further-slices/z1d6-high-r2/README.md) | 6,077,829 rooted representatives in 28 streams, with one checked cut per row. A degree-six point is distinguished, so the count is not an unmarked census. |

Degrees three and six are the earlier [two-degree deposit](https://github.com/nicogarrr/erdos-19-efl-n15/blob/0f306b6d086b64a19c70b61ac990a8f89fa32add/appendices/n15-m79-fano-and-one-sided/further-slices/z1d6-high-r2/SCOPE-D3-D6.md); degree five is the new case. The same [registration lemma](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean), `Pack.r2_high_registered`, applies to all three.
