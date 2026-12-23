# r0/k3: two-defer bridge for the failed row guard

The given-cut proof is `PROOF.md`. This fills all 92 guard-failing k=3 subcells of the companion pre-candidate map from `m79-r0-map-and-k2-bridge-v1.zip` (SHA-256 `4f4b3ccd8bf548b806c0a7e2e7d5b7d4c941335dd9ad7d1123d0e390c3e4520f`). It uses the pinned k≤1 local palettes, two special crossing matchings and five new residual hues. The 92 examples and seven focused controls are not a census.

```sh
sha256sum -c SHA256SUMS
python verify.py
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 7
```

The verifier checks both shores' Hall conditions literally, every full line and colour, and the reason an alternative second lift can fail on three hotspot controls. The four remaining hard controls exercise six A7, both W6 endpoints of the second lift and six A6. It has no solver dependency. To regenerate the witnesses, use `python produce.py fixtures.jsonl > part.jsonl` with PySAT 1.9.dev27. A=0..6 and W=7..14. Literal windows are half-open: the full example stream is [0,92); slice both files before passing `--start` and `--stop` with the indicated indices.
