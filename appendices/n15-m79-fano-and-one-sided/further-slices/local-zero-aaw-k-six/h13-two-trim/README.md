# h13/k6, four two-trim profiles (v2)

Given-cut proof for four of the seven h13/k6 profiles. Version 2 absorbs degree-one-mark endpoints of the deferred lifts in hue 8 as well as original holes. See `PROOF.md` for exact scope and the local nine-colour dependency; no assertion for the other three profiles.

```sh
sha256sum -c SHA256SUMS
python -S verify.py
python -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 4
```

The representative window is [0,4); the separate hard window [0,4) contains a two-hole case, a one-hole case the extremal six-low-point graph, and a deferred lift through an original degree-one-mark point. The exact labels are A=0..6 and W=7..14. PySAT is needed only for the optional `python produce.py fixtures.jsonl` regeneration. The literal controls are not a census.
