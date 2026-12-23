# The order-15 weak cut lemma

`EFLF3.WeakCut.Pack.exists_cut_aawCount_le_two` proves the unrestricted weak cut proposition `EFLF3.WeakCut.WeakUniversalStatement` for a `Pack`. A cut has seven A points and their eight-point complement W. A triple is AAW if it meets A in two points and W in one.

Proved:

- `Pack.cut_le_one_of_three_le_z`: all cases with at least three isolated points, with at most one AAW. The proof uses pair ownership and double counting. It uses the bound 132 for the high-degree sum of squares, enough for the same sparse-triple conclusion as the tighter bound 131 in the written argument.
- `Pack.weak_cut_of_pencil_bands`: at most two AAW for `z=0, d=4,5,6` and `z=1, d=3,4,5,6`. Averages use a subset of the pencil cut orbits: select the centre, no singleton petals, some entire petals, some free supported points, and a fixed set of isolates. Each pencil triple contributes zero. For off-centre triples, the two selections give exact binomial factors. The resulting inequalities are checked by Lean arithmetic.

- `Pack.cut_le_one_of_z_two`: all cases with exactly two isolates, at most one AAW by full-petal averaging. Degree three uses the free and tip incidence totals; degrees four and five use unique ownership of free pairs; degree six has mean 7/5.
- `Pack.weak_cut_of_d_seven`: at most two AAW by averaging over three full petals (mean 72/35).
- `Pack.weak_cut_of_not_z_zero_d_three`: the weak bound at every parameter pair except `z=0,d=3`. `weakUniversal_of_z_zero_d_three` assembles all the bands.
- `Pack.cut_le_two_of_z0_d3_analytic`: closes `z=0,d=3` with at most two AAW. Following Dots, it uses two averaging lemmas for five- and six-point bases, then splits by minimum degree in the intersection graph. The low-degree case counts bridges; the degree-four case uses two neighbors adjacent to all other neighbors of a fixed triple; the higher-degree case gets one degree-six triple from the degree sum and at least ten internal incidences among the neighbors of a degree-five triple.

The external census for `z=0,d=3` is not used. Its stronger bound of one AAW is not claimed here. External stronger bounds of one AAW at `z=1,d=6` and `z=0,d=7` are not needed for weak coverage of those bands: the bound of two is already kernel-checked in both. No census or SAT is used by this package. There is no claim about the disjointness of two AAWs, signed profiles, or any colouring theorem.

From the root of the pinned Lean 4.37.1 Lake project:

```sh
lake exe cache get
lake --wfail build +EFLF3.WeakCut.Z0D3Analytic +EFLF3.WeakCut.Examples
lake env lean checks/WeakCutAxioms.lean
```

Written source controls (SHA-256): analytic `z≥3` Markdown, `c2e7c46986e7263cd2a3a27ccaa8dbfc53f5c1007acc158c0eb648b978dddcc9`; `m79-two-aaw-v1.tar.xz`, `4c01a2f97f553578eead8728ff7a6ba1700580802dbd3b3df60bc752f3c04190`, section 1 of its README. No certificate archives are needed for this build. The additional two-isolate pencil argument and degree-seven observation are in the Markdown with SHA-256 `fd1f7197d03f5ab17de3b5401e4b779bc0b767921ac94c6181d734690069da99`.

The Dots analytic `z=0,d=3` proof used here is the clean Markdown with SHA-256 `10c56b70e9e70317b379dddd9ff63a66bee0a3620cd65a5352ad9def3f36819e`. The source base is the Phase 4 snapshot. The new analytic modules import no `Z0D3Certificate`, `Z0D3Orbit` residual theorem, census, or SAT checker.
