# Two disjoint quintets at order 15: analytic bands

**Nicolás Iglesias García, 22 December 2026.** The two cuts below have different hypotheses. All control programs check actual pairs and incident colours on sampled fixtures. The proof of the full stated scope is analytic; the controls do not enumerate all supports.

## No lifted line, exactly 16 exterior transversals, high private defect

- [Proof](m16-high/addendum-disjoint16-high.md), [control program](m16-high/check_disjoint16_high.py) and [122,346 literal controls](m16-high/disjoint-16-high-receipt.json).
- The only long lines outside the anchors and the torso are the 16 transversal triples. Some private point occurs in at most one transversal. Editorial clarification to §2c of the proof: the union of the lists for any three or four of the edges there contains all four colours. The audited original is unchanged.
- The two component lemmas cited in the proof are in the public [m=17 low-defect proof](../n15-f2-disjoint-m17-defect-le3/original/addendum-disjoint17-low.md) and [m=17 high-defect proof](../n15-f2-disjoint-m17-defect-high/original/addendum-disjoint17-high.md). The earlier [m=16 low-defect case](../n15-f2-disjoint-m16-defect-le3/README.md) covers the complement. Together with the other audited no-lift scopes this covers 0 through 21 exterior transversals, not 22–25.

## Exactly one lifted line, 18 through 23 exterior transversals

- [m=18 proof](one-lift-m18/addendum-disjoint-one-lift18.md) and [156,492 controls](one-lift-m18/disjoint-one-lift18.json).
- [m=19 proof](one-lift-m19/addendum-disjoint-one-lift19.md) and [70,612 controls over 69 branches](one-lift-m19/disjoint-one-lift19.json).
- [m=20 to 23 proof](one-lift-m20-m23/addendum-disjoint-one-lift-dense.md) and [29,184 controls](one-lift-m20-m23/disjoint-one-lift-dense.json).

There are exactly two disjoint quintets and an arbitrary compatible torso on the five remaining points. Beside the anchors and torso, the only long lines are the stated number of A–B–W triples and a single lift of type a+2W, a+3W, or a+b+2W, allowing an exchange of A and B. Neither a second lift nor another exterior long line is allowed. This does not promote an entire arithmetic key. The exact-m=18 and m=19 proof notes refer to the dense and m=19 proofs linked above.

## Checks

Run `sha256sum -c SHA256SUMS` from this directory. Run a control by passing the relevant checker path to `PYTHONPATH=control-library python3 CHECKER.py` from this directory, with Python assertions enabled. Each matching JSON is the pinned receipt.
