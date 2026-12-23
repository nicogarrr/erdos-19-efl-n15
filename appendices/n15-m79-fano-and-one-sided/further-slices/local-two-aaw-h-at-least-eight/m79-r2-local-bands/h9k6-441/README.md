# h9/k6 4410000 audit kit

Given-cut result for profile 4410000 only. The 3330000 and 4320000 profiles are not claimed. `PROOF.md` proves both special matchings before reserves, including the distinct-contact case where the singleton W mark contains both contacts and the first deferral bundle must deliberately consume the other exceptional contact. There are 45 labelled projection inputs, 26 base literal colourings and 3 targeted controls (one per p+q=2 distribution). Fixture production uses PySAT 1.9.dev27; the checker is standard-library only.

```sh
sha256sum -c SHA256SUMS
python planner.py > /tmp/h9k6-plans && cmp plans.jsonl /tmp/h9k6-plans
python w_palette.py
python verify.py fixtures.jsonl witnesses.jsonl
python verify.py hard-fixtures.jsonl hard-witnesses.jsonl
```
