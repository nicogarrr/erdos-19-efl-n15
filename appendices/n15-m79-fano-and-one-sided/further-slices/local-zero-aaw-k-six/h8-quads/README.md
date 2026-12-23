# r0/h8/k6, profile 4400000

`PROOF.md` gives the given-cut argument. The auxiliary incidence graph with a dummy reserve row replaces the special-stage sequential matchings; its literal colourings are checked alongside the 79 original lines.

```sh
sha256sum -c SHA256SUMS
python -S k5q0_w.py > /tmp/r0-h8k6-parity.jsonl && cmp k5q0_w.jsonl /tmp/r0-h8k6-parity.jsonl
python -S check_parity.py
python -S verify.py
```

No solver is needed for replay. Regenerate the literal examples with `python produce.py fixtures.jsonl` and optional PySAT 1.9.dev27. The full example window is [0,30), with A=0..6 and W=7..14. Smaller windows use corresponding slices of both input streams and `--start I --stop J`.
