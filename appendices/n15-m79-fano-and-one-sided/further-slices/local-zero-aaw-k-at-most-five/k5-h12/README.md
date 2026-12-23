# r0/h12/k5

Given-cut 15-colouring for all five profiles, p+q=1. Read `PROOF.md`. The two auxiliary A pairs are genuine and are coloured in the special hues, not modified into crossing triples.

```sh
sha256sum -c SHA256SUMS
python -S planner.py > /tmp/r0-h12k5-plans && cmp plans.jsonl /tmp/r0-h12k5-plans
python -S check_guard.py
python -S verify.py
python -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --expected 2
```

Auxiliary A-plan windows are zero-based and half-open across [0,180). Use `python -S planner.py --start I --stop J > window.jsonl`, then `python -S verify.py --plans window.jsonl --start I --stop J --plans-only`. The last receipt line is the test of [144,150). Verify/replan needs no SAT solver; PySAT 1.9.dev27 is optional for regenerating literal examples with `produce.py`. A=0..6 and W=7..14.
