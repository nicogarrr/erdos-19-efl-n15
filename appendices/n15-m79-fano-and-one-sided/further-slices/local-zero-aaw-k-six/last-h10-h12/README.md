# k6: last h10 and h12 non-44 profiles

Version 2 explicitly saturates every initial W6 endpoint of the second or third deferred lift in hue 8. This ensures the third lift avoids all final degree-five demands after hue 9. The counted scope and any finite palette domains are unchanged.

The partial given-cut theorem covers 11 remaining deficit subcells: seven h10 (3322/4222) and four h12 (333111/432111). See `PROOF.md` for the exact palette domains and the high-third-mark Hall argument.

```sh
sha256sum -c SHA256SUMS
python -S verify.py
python -S verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --stop 1
```

Half-open windows [0,11) and [0,1), A=0..6 and W=7..14. The focused control has a singleton-mark triangle. Witness regeneration `python produce.py fixtures.jsonl` optionally uses PySAT; replay has no solver requirement. The literal controls are not an exhaustion of full geometries.
