# r0/k4, h6..10: two deferred lifts

`PROOF.md` supplies the given-cut result. This covers the 136 k=4, h≤10 gap subcells of the baseline map in `m79-r0-map-and-k2-bridge-v1.zip` (SHA-256 `4f4b3ccd8bf548b806c0a7e2e7d5b7d4c941335dd9ad7d1123d0e390c3e4520f`). In the main branch its two deferred hues leave two ordinary double rows. The lower and higher retained-h W lemmas have different fusion rules, both tested literally. The old h6/h7 result supplies the p≥6 corner.

```sh
sha256sum -c SHA256SUMS
python verify.py
```

Replay requires only Python. It checks both sides of Hall in each literal control and all 79 line colours. Optionally reproduce example witnesses with PySAT 1.9.dev27, `python produce.py fixtures.jsonl > part.jsonl`. The full checked window is [0,136), with A=0..6 and W=7..14. Slice both literal streams and pass the corresponding `--start` and `--stop` for smaller windows. No claim for h11/k4 or any larger k is made.
