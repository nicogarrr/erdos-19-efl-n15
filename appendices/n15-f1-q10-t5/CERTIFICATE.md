# F1 with one quintet, five triples and ten quadruples

Every 15-point finite linear space with one quintet, five triples, ten quadruples and all other lines of size two admits a proper line colouring with at most 15 colours. The exact census checks **4,111,034** classes, of which 4,111,032 have `z=0` and two have `z=1`. Here `z` counts points on no line of size at least three. The class set at `z=0` covers the single frozen-v31 key `036/00/5.10.1.0.0.0.0.0.0.0.0.0.0`; the two `z=1` classes are proved outside that crosswalk.

The [proof](PROOF-Q10-T5.md) and [coverage](r16-t5q10-coverage-receipt.txt) and [literal](r16-t5q10-literal-receipt.txt) receipts describe the complete 13 coverage windows and 13 literal windows. The source and all eight parts of the fixed witness stream are included. From this directory, with Python assertions enabled:

```sh
sha256sum -c PACKED-SHA256SUMS-T5
cat r16-t5q10-witnesses.tsv.xz.part-{01,02,03,04,05,06,07,08} | xz -dc > r16-t5q10-witnesses.tsv
sha256sum -c SHA256SUMS
bash replay-q10-t5.sh
```

## Consequence: exactly ten quadruples

Together these certificates cover all 15-point spaces with one quintet, exactly ten quadruples and no larger line. Write `t` for the number of triples.

| Triple count | Certificate |
| --- | --- |
| 0 | [No-triples and high-q archive](../n15-f1-one-triple/packages/no-triples-and-high-q.zip) |
| 1 | [One-triple theorem](../n15-f1-one-triple/README.md) |
| 2 | [Two-triple certificate](../n15-f1-two-triples-q10/README.md) |
| 3 | [Three-triple certificate](../n15-f1-three-triples-q10/README.md) |
| 4 | [Four-triple certificate](../n15-f1-four-triples-q10/CERTIFICATE.md) |
| 5 | This certificate |
| 6 | [Six-triple certificate](../n15-f1-q10-t6/CERTIFICATE.md) |
| 7 | [Seven-triple certificate](../n15-f1-q10-t7/CERTIFICATE.md) |
| 8, 9, 10 | [Dense certificate](../n15-f1-q10-dense/CERTIFICATE.md) |
| 11 or more | [Dense certificate](../n15-f1-q10-dense/CERTIFICATE.md): exact emptiness at 11 and pair-count exclusion at 12 or more |

The corollary does not cover a different number of quadruples.
