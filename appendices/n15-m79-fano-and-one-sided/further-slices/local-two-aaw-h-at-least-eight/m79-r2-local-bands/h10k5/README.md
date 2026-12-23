# Audit kit: h10/k5, r=2, both pure distributions

`PROOF.md` gives the candidate local theorem, immutable A dependency, two reserve slots, and the three-deferral Hall proof. The planning stream is A-only, with half-open profile windows [0,210), [210,420), [420,630), [630,735), [735,840). Exactly 45 rows use the three-deferral branch. The 90 base colourings and six controls are literal checks, not a census. All six hard controls use the three-deferral branch; two have two distinct A demands each with exactly one available neighbour in M8. A=0..6, W=7..14.

```sh
sha256sum -c SHA256SUMS
python planner.py > /tmp/plans-replay.jsonl && cmp plans.jsonl /tmp/plans-replay.jsonl
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

Window replay: `python planner.py --start I --stop J > WINDOW` then `python verify.py --plans WINDOW --start I --stop J`. Optional full generation of controls uses PySAT 1.9.dev27 with CaDiCaL195 for the A and final residual palettes; run `python produce.py fixtures.jsonl` or `python hard_controls.py` in a scratch copy. Standard library suffices for the checks above.
