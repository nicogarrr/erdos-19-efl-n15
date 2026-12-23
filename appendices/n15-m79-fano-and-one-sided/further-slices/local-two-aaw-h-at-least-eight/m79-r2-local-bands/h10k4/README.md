# m79 r=2 h10/k4 audit kit

The candidate local theorem and proof are in `PROOF.md`. Both admissible pure distributions and all three AAW intersection types are in scope. This is not a cut existence theorem or a whole key closure. The only imported finite result is the pinned, previously audited A-side palette extension, not a set of literal 79-line examples.

Python 3, no packages required for these checks:

```sh
sha256sum -c SHA256SUMS
python planner.py > /tmp/h10-k4-plans.jsonl
cmp plans.jsonl /tmp/h10-k4-plans.jsonl
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

Planning windows are zero-based and half-open. Example: `python planner.py --start 420 --stop 630 > /tmp/window.jsonl; python verify.py --plans /tmp/window.jsonl --start 420 --stop 630`.

To reproduce witnesses, use PySAT 1.9.dev27 with CaDiCaL195: `python produce.py fixtures.jsonl > /tmp/replay.jsonl && cmp witnesses.jsonl /tmp/replay.jsonl`. For the b=4 control search, run `python hard_controls.py` in a scratch copy and compare the two outputs. SAT constructs A-side and residual palettes for literal examples only; W labels, deferrals, and constrained matchings are built directly. The independent checker confirms all line/point incidences and explicitly enumerates the two sides of each Hall check on every control.
