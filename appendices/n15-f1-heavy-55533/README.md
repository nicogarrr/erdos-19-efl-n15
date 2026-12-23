# Erdős #19: one quintet, three rows of five and two of three

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,5,3,3)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This does not cover `(5,5,5,3,2)` or `(5,5,5,2,2)`.

The [proof](f1_55533_proof.md) uses one witness variant across all five rows. It applies a resistance test to the two smaller rows, with an exact joint matching check as a fallback. The [receipt](f1_55533_receipt.txt) covers 4,919 exterior cores, 961,293 initial pairs and 86,552 representatives with zero failures. These counts are not counts of complete spaces.

Generate `hQ4-v2.txt` by following the [preceding replay](../n15-f1-heavy-5554q/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_555low_extra_v1.py < ../n15-f1-heavy-5554q/hQ4-v2.txt > h33.txt
sha256sum h33.txt
g++ -O3 -std=c++17 f1_55533.cpp -o f1_55533
./f1_55533 < h33.txt
```

The supplemental verifier checks 1,154 variants. `h33.txt` has SHA-256 `13701fbcc26055b324f366dcf4484770c28548dd69dc02964892cae8122e43de`. Omitting the supplement leaves 5,262 uncovered replay cases, not counterexamples.
