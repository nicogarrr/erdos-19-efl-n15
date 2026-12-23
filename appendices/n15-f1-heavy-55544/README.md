# Erdős #19: one quintet, three rows of five and two of four

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,5,4,4)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This covers only the stated profile.

The [proof](f1_55544_proof.md) uses one witness variant across all five rows and tests joint assignability of the genuine pairs in the two rows of four. The [receipt](f1_55544_receipt.txt) covers 4,919 exterior cores, 961,148 initial pairs and 86,468 representatives with zero failures. These are not counts of complete spaces. No other replay parameters are claimed.

Generate `fh2.txt` by following the [preceding replay](../n15-f1-heavy-5555q/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_55544_extra_v1.py < ../n15-f1-heavy-5555q/fh2.txt > h44-v1.txt
python3 f1_verify_55544_extra_v2.py < h44-v1.txt > h44-v2.txt
sha256sum h44-v2.txt
g++ -O3 -std=c++17 f1_55544.cpp -o f1_55544
./f1_55544 < h44-v2.txt
```

The two supplemental verifiers check 3,063 and 8,266 variants. `h44-v2.txt` has SHA-256 `cbcb97557859d5e8cc4fdeef7aac12c16d55a74aefa2e44ab892a8e2cb4fea4b`. Omitting the second supplement leaves 99,943 uncovered replay cases, not counterexamples.
