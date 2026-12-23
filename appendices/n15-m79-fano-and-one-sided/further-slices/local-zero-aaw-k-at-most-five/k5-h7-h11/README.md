# r0/k5, h7..11

`PROOF.md` covers all profiles for these bands. Together with h12/k5, this completes the given-cut excess-five band. The package includes 213 examples, one per map-gap deficit subcell, and three extra h8 controls where the singleton W pair is excluded from M8. The four branches use the appropriate pinned local palette lemmas, except the six-orbit q=0 W parity correction checked here. All two same-side helpers, when used, are original genuine pairs.

```sh
sha256sum -c SHA256SUMS
python -S k5q0_w.py > /tmp/r0-k5-parity.jsonl && cmp k5q0_w.jsonl /tmp/r0-k5-parity.jsonl
python -S check_parity.py
python -S verify.py
python -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 3
```

None of these commands imports SAT. The optional complete-literal producer `python produce.py fixtures.jsonl` uses PySAT 1.9.dev27. Literal example windows are half-open [0,213); slice both fixture and witness files and pass the corresponding `--start I --stop J`. A=0..6 and W=7..14. The 213 examples are not used as an exhaustion of geometries; the small parity case does have independently checked orbit coverage.
