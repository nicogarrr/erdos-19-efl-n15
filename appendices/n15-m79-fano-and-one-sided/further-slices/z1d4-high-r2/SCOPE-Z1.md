# Erdős #19: high two-AAW cuts with one off-support point

Let a 15-point finite linear space have exactly 13 triples and no larger line. If exactly one point is not on a triple, there is a 7|8 partition `A|W` with exactly two triples having two points in `A` and at least eight triples having one point in `A`.

The 14 points on triples have degree sum 39, so the maximum triple degree is at least three. By linearity, each triple through a point uses two distinct other points on the support, and these pairs are disjoint. There are only 13 other support points, so the maximum triple degree is at most six. The four degrees below therefore exhaust the one-off-support-point case.

| Maximum triple degree | Proof and replay | Verification domain |
|---|---|---|
| 3 | [Pinned proof, masks and replay](https://github.com/nicogarrr/erdos-19-efl-n15/blob/448f18819c0aae6afa9385f625d1f6e7e3b382b2/appendices/n15-m79-fano-and-one-sided/further-slices/z1d3-high-r2/README.md) | 729,322 incidence classes, one checked cut per class. |
| 4 | [Proof and replay here](README.md) | 131 branches and 36,323,295 canonical projections. An independent hard-case checker covers all 19,440 legal labelled lifts of the 27 projections needing endpoint-level checking. |
| 5 | [Pinned proof and replay](https://github.com/nicogarrr/erdos-19-efl-n15/blob/1d603b2106c093c40000760a97a860c8e617055b/appendices/n15-m79-fano-and-one-sided/further-slices/z1d5-high-r2/README.md) | 34 branches covering 732,666,005 labelled projections; 242,718,080 legal lifts checked for the 62,435 projections needing endpoint-level checking. |
| 6 | [Pinned proof, geometries, masks and replay](https://github.com/nicogarrr/erdos-19-efl-n15/blob/0f306b6d086b64a19c70b61ac990a8f89fa32add/appendices/n15-m79-fano-and-one-sided/further-slices/z1d6-high-r2/README.md) | 6,077,829 rooted representatives in 28 streams, with one checked cut per row. A degree-six point is distinguished. |

The rows have different counting units and their totals should not be added. Degree four extends the earlier [three-degree deposit](https://github.com/nicogarrr/erdos-19-efl-n15/blob/1d603b2106c093c40000760a97a860c8e617055b/appendices/n15-m79-fano-and-one-sided/further-slices/z1d5-high-r2/SCOPE-D3-D5-D6.md). In the degree-four replay, `CHECK_SLOW=1` uses a remap-and-sort comparison instead of the packed-vector comparison, but still uses the last-type skip whose validity is justified by the prefix-extension argument. The independent hard-case checker does not use the endpoint-swap reduction.

The same [registration lemma](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean), `Pack.r2_high_registered`, places each such cut in the pinned registered predicate. The statement here concerns existence of a cut and does not cover any other number of off-support points.
