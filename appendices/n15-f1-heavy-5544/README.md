# Erdős #19: one quintet, two rows of five and two of four

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,4,4,0)` or `(5,5,4,4,1)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This covers only the stated profiles.

The [proof](replay/f1_5544_proof.md) uses one witness variant for all four heavy rows and a strict Hall condition for the fifth row. It does not enumerate singleton requests. The [receipt](replay/f1_5544_receipt.txt) covers 4,919 exterior cores, 961,314 initial pairs and 86,559 representatives with zero failures. These are not counts of complete spaces.

The [self-contained replay](replay/README.md) uses the same checker and reproduces the same receipt as the signed audit, but builds a different witness bank. It reconstructs the earlier banks through `(5,5,5,4,Q)` and then verifies 9,738 plus 967 witnesses for this result. No external witness bank is needed.

```sh
cd replay
sha256sum -c SHA256SUMS
bash rebuild-bank.sh
g++ -O3 -Wall -Wextra -std=c++17 f1_5544.cpp -o f1-5544
./f1-5544 < bank-5544.txt
```

Keep assertions enabled. The appendix bank has SHA-256 `3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6`. The signed audit's separate bank has SHA-256 `1805f78632f5f7fe34b43892ffbd883d2edbdb36114bd2ea542b40603b39d5f2`.
