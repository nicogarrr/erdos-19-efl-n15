# Erdős #19: one quintet, two rows of five and two of three

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,3,3,0)` or `(5,5,3,3,1)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This covers only these profiles.

The [proof](f1_5533_proof.md) and [receipt](f1_5533_receipt.txt) cover all 4,919 exterior cores, 961,314 initial pairs and 86,559 representatives with zero failures. These are not counts of complete spaces. The independent replay reproduced the receipt; without the supplement 2,337 cases remain uncovered, not counterexamples.

Generate `bank-55Q4-v2.txt` using the [preceding replay](../n15-f1-heavy-554q/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_5533_extra_v1.py < ../n15-f1-heavy-554q/bank-55Q4-v2.txt > bank-5533.txt
sha256sum bank-5533.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_5533.cpp -o f1-5533
./f1-5533 < bank-5533.txt
```

The supplemental verifier checks 3,992 variants. The final witness bank has SHA-256 `116ac7530a8cbe0c8f3f49b6c104a8d98dfa21bc5271086a69f03f6b2aaa480f`.
