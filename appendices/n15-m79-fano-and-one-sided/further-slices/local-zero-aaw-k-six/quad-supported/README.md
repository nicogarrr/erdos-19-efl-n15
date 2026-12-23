# k6/44, three deferrals and singleton guards

Given-cut proof for the two-quad family with at least one quad supported by a pure A triple. Fifteen colours on all 79 lines; 31 new map deficit subcells in h9..12 (6,18,4,3). Both unsupported quads are outside this packet.

```sh
sha256sum -c SHA256SUMS
python -S verify.py
python -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 4
```

The windows are [0,31) and [0,4), with A=0..6 and W=7..14. The hard controls cover intersecting and disjoint two-singleton marks, and a singleton triangle with two or one vacancy. The examples are not a census. Optional witness regeneration uses `python produce.py fixtures.jsonl` with PySAT. No SAT is used in replay.
