# h9/k6 3330000, exact local candidate

Read `PROOF.md`. Scope: m79, given 7|8 cut, r=2, h=9, k=6, exclusively profile 3330000, all p+q=2 and all AAW intersection types. Combined with the separate 4410000 and 4320000 certificates, this completes producer-candidate coverage of h9/k6. No claim of independent audit, global cut existence or whole-key closure is made.

Dependencies for the constructive branch:

- h8/k5 v2 [h8k5 proof](../h8k5/PROOF.md), W-reserve transfer and p=2 A22 exclusive-block supplement.
- h9/k4 [h9k4 proof](../h9k4/PROOF.md), p=2 A321 restricted supplement.
- Pinned h10 A p≤1: [intersecting AAW](https://github.com/nicogarrr/erdos-19-efl-n15/blob/9d079f24ac0c95125a421580156dd3fd6919fef4/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-intersecting-aaw-h9h10/README.md) and [disjoint AAW](https://github.com/nicogarrr/erdos-19-efl-n15/blob/9d079f24ac0c95125a421580156dd3fd6919fef4/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-disjoint-aaw-h9h10/README.md).

Python-only replay, without a SAT solver:

```sh
sha256sum -c SHA256SUMS
python check.py
python w_palette.py
python w_guard4.py
python verify_ordinary.py
python verify_ordinary.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

The independent checker does not import the producer's geometry enumerator: it generates three-mark matchings by W-edge subsets, forms the two stabilizer stages, independently inspects all 173,781 literal plan records, normalizes the 295 fallback records, enumerates all 8,292 remaining pure completions and verifies their colourings. It also independently enumerates and verifies the 547 separate star/K4 cases. The 35 constructive colourings are examples of both A guards, both W demand mechanisms and empty-A degree six on both second AAW endpoints; they are not used for coverage.

Half-open JSONL proof windows use `python planner.py --start I --stop J > window.jsonl` and `python check.py --plans window.jsonl --start I --stop J --plans-only`. Window 0 to 173781 covers the full list, but run `python check.py` without `--plans-only` to verify fallback coverage. Index scope A=0..6 and W=7..14. To regenerate only the fallback input in scratch space, `python fallback.py > fallback-inputs.jsonl`. Optional witness production uses `python full_literal.py --inputs fallback-inputs.jsonl --start LO --stop HI --output OUTPUT` (half-open indexes) and PySAT 1.9.dev27; the proof does not rely on the producer. For the separate star/K4 certificate, use `python full_literal.py --write-star-inputs star-inputs.jsonl` and `python full_literal.py --inputs star-inputs.jsonl --output star-witnesses.jsonl`.
