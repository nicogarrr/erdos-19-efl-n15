# h9/k6 4320000

Given-cut candidate, exact dependencies: h8/k5 v2 [h8k5 proof](../h8k5/PROOF.md) (four reserves, A22 p=2), h9/k4 [h9k4 proof](../h9k4/PROOF.md) (A321 p=2 restricted), plus pinned public p≤1 A inputs linked in those proofs. 105 plans, 10 effective 321 targets, 26 literal controls and three more when the triple row is on both projections. This is not profile 3330000.

```sh
sha256sum -c SHA256SUMS
python planner.py > /tmp/h9k6-432-plans && cmp plans.jsonl /tmp/h9k6-432-plans
python w_palette.py
python w_guard4.py
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-three-fixtures.jsonl --witnesses hard-three-witnesses.jsonl
python negatives.py
```
