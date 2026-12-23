# Erdős #19: one quintet, three rows of five and one further heavy row

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If three counts are five, a fourth is in `{2,3,4,5}`, and the fifth is zero or one, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This does not cover other four-heavy profiles or five heavy rows.

The [proof](f1_with_three_five_proof.md) uses one witness variant for all four heavy rows, then a strict Hall condition for the last row. The [receipt](f1_with_three_five_receipt.txt) covers 4,919 exterior cores and zero failures for each `Q`. There are 961,314 initial pairs and 86,559 representatives for each of `Q=2,3,4`. For `Q=5` the counts are 961,293 and 86,552. Every legal completion by the other two heavy rows is covered using the reductions in the proof. These are not counts of complete spaces. Singleton requests are handled uniformly, not enumerated.

Generate `tf3.txt` following the [preceding replay](../n15-f1-heavy-55q/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_with_three_five_extra_v1.py < ../n15-f1-heavy-55q/tf3.txt > th1.txt
python3 f1_verify_with_three_five_extra_v2.py < th1.txt > th2.txt
sha256sum th2.txt
g++ -O3 -std=c++17 f1_with_three_five.cpp -o with-three-five
for q in 2 3 4 5; do
  ./with-three-five "$q" < th2.txt
done
```

The two verifiers check 6,426 and 5,863 supplemental variants. `th2.txt` has SHA-256 `6c0e5b7b4d1e5edbb9c78a6aa79060ef3eb7f058fb6bd2fc984269cb18a735f3`. Omitting the second supplement leaves 15,455 and 31,286 uncovered replay cases at `Q=3` and `Q=4` respectively, not counterexamples.
