# Erdős #19: one quintet, four rows of five and a fifth heavy row

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If four counts are five and the fifth is in `{2,3,4,5}`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This does not cover other profiles with five heavy rows.

The [proof](f1_with_four_five_proof.md) uses one witness variant for all five heavy rows. Only the fifth row can have genuine exterior pairs. The [receipt](f1_with_four_five_receipt.txt) covers 4,919 exterior cores and zero failures for each `Q`. There are 961,147 initial pairs and 86,467 representatives for each of `Q=2,3`; there are 960,258 and 85,877 for each of `Q=4,5`. These are counts of initial pairs and their representatives, not of complete spaces.

Generate `th2.txt` by following the [preceding replay](../n15-f1-heavy-555q/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_with_four_five_extra_v1.py < ../n15-f1-heavy-555q/th2.txt > fh1.txt
python3 f1_verify_with_four_five_extra_v2.py < fh1.txt > fh2.txt
sha256sum fh2.txt
g++ -O3 -std=c++17 f1_with_four_five.cpp -o with-four-five
for q in 2 3 4 5; do
  ./with-four-five "$q" < fh2.txt
done
```

The two verifiers check 3,863 and 2,994 supplemental variants. `fh2.txt` has SHA-256 `99ca9793fdc2afb8b073348cf20f0d9ac380b89a8f0147e3e465d40d0c5a1ac2`. Omitting the second supplement leaves 5,771 and 13,400 uncovered replay cases at `Q=3` and `Q=4`, respectively, not counterexamples.
