# Q=6, z=1, exactly two quintets

Ten frozen v31 keys, T=0..9, across both anchor orientations, are 15-colourable if realizable. See coverage-v31.tsv. This package does not claim T>=10 or other z.

- T=0..8: f2-q6-z1-t0-8-readme.md, code and exact verifier receipts; T=0 and T=1 witness files are included. Larger witnesses are deterministically reproducible and pinned in q6-z1-t0-8-certs.sha256.
- T=9: f2-secant-q6-z1-t9-readme.md, proof, generator, verifier and witness. Disjoint anchors are impossible for T=9.
- Clarification for the unchanged signed analytical note, u=5 with a privately supported triangle: there are four lines **in total** at each exterior point among quadrilaterals and transversals, since `(r+i)+(4-r-i)=4`. The remaining incidence bounds use this sum.

The receipts reproduce byte for byte the independently reviewed results. SHA256SUMS lists every bundled file other than itself. Use Python 3 without -O and retain exact filenames.
