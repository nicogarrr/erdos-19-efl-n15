# h9/k5 r=2 local audit kit

Given-cut proof and exact dependencies in `PROOF.md`; no cut existence claimed. 630 projection plans across [0,210), [210,420), [420,525), [525,630). 108 base colourings, 6 directed-reserve controls, and 3 three-deferral controls where two A6 demands each have a single distinct neighbour in M8. Reuses named A22 and A321 supplements, no new A palette count.

```sh
sha256sum -c SHA256SUMS
python w_palette.py
python w_guard4.py
python planner.py > /tmp/h9k5-plans && cmp plans.jsonl /tmp/h9k5-plans
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python verify.py --fixtures hard-three-fixtures.jsonl --witnesses hard-three-witnesses.jsonl
python negatives.py
```

A and W use A=0..6, W=7..14. Half-open window replay uses `--start I --stop J` in planner and checker with `--plans WINDOW`. Optional fixture and control builders use PySAT 1.9.dev27. The literal controls are not a census or the proof by themselves.
