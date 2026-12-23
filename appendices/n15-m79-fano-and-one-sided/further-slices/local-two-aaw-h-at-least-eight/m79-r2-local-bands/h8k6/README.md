# h8/k6 r=2, five vacants, audit kit

The candidate given-cut theorem covers all p+q=3, all AAW intersection types, and the unique 4400000 profile. `PROOF.md` gives the deferral matching, choice of the two special crossing matchings before reservations, 5×5 reserve assignment, and exact A dependencies. The 45 projection inputs in the [0,45) plan window are not a geometry census. 32 base geometries and 3 focused q=2 intersecting pure W controls have literal 79-line 15-colourings. Two focused controls have only three legal pure W endpoints, invoking the five-point capacity branch. A=0..6 and W=7..14.

```sh
sha256sum -c SHA256SUMS
python planner.py > /tmp/h8k6-plans && cmp plans.jsonl /tmp/h8k6-plans
python w_palette.py
python w3.py
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

The ordinary A and final residual colouring example producers use PySAT 1.9.dev27. All above checks are standard-library only. Optional `python produce.py fixtures.jsonl` regenerates the literal witnesses. `python hard_controls.py` regenerates the targeted cases in a scratch copy.
