# The order-15 weak cut lemma: formalized parts

`EFLF3.WeakCut.WeakUniversalStatement` names the unrestricted proposition; it is not a theorem here. A cut has seven A points and their eight-point complement W. A triple is AAW if it meets A in two points and W in one.

Proved:

- `Pack.cut_le_one_of_three_le_z`: all cases with at least three isolated points, with at most one AAW. The proof uses pair ownership and double counting. It uses the bound 132 for the high-degree sum of squares, enough for the same sparse-triple conclusion as the tighter bound 131 in the written argument.
- `Pack.weak_cut_of_pencil_bands`: at most two AAW for `z=0, d=4,5,6` and `z=1, d=3,4,5,6`. Averages use a subset of the pencil cut orbits: select the centre, no singleton petals, some entire petals, some free supported points, and a fixed set of isolates. Each pencil triple contributes zero. For off-centre triples, the two selections give exact binomial factors. The resulting inequalities are checked by Lean arithmetic.

- `Pack.cut_le_one_of_z_two`: all cases with exactly two isolates, at most one AAW by full-petal averaging. Degree three uses the free and tip incidence totals; degrees four and five use unique ownership of free pairs; degree six has mean 7/5.
- `Pack.weak_cut_of_d_seven`: at most two AAW by averaging over three full petals (mean 72/35).
- `Pack.weak_cut_of_not_z_zero_d_three`: the weak bound at every parameter pair except `z=0,d=3`. `weakUniversal_of_z_zero_d_three` reduces the unrestricted statement to this sole missing Lean slice, passed explicitly as a theorem argument.

The external census for `z=0,d=3` is not encoded or trusted as a Lean proof here. External stronger bounds of one AAW at `z=1,d=6` and `z=0,d=7` are not needed for weak coverage of those bands: the bound of two is already kernel-checked in both. No census or SAT is used by this package. There is no claim about the disjointness of two AAWs, signed profiles, or any colouring theorem.

From the root of the pinned Lean 4.37.1 Lake project:

```sh
lake exe cache get
lake --wfail build +EFLF3.WeakCut.PencilZTwo +EFLF3.WeakCut.Examples
lake env lean checks/WeakCutAxioms.lean
```

Written source controls (SHA-256): analytic `z≥3` Markdown, `c2e7c46986e7263cd2a3a27ccaa8dbfc53f5c1007acc158c0eb648b978dddcc9`; `m79-two-aaw-v1.tar.xz`, `4c01a2f97f553578eead8728ff7a6ba1700580802dbd3b3df60bc752f3c04190`, section 1 of its README. No certificate archives are needed for this build. The additional two-isolate pencil argument and degree-seven observation are in the Markdown with SHA-256 `fd1f7197d03f5ab17de3b5401e4b779bc0b767921ac94c6181d734690069da99`.
