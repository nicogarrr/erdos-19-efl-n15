# F1 with one quintet, six triples and ten quadruples

The [proof](PROOF-Q10-T6.md) covers 2,120,029 canonical classes. There are 2,120,028 at `z=0`, in the frozen-v31 key `034/00/6.10.1.0.0.0.0.0.0.0.0.0.0`, and one at `z=1`, proved here but outside that crosswalk. The parameter `z` counts points on no line of size at least three. No other triple count is claimed by this certificate.

The [upstream high-q certificate](../n15-f1-one-triple/packages/no-triples-and-high-q.zip) establishes complete coverage of the `(t,q)=(0,10)` parent, including both parent `z` values. Its witness file matches the included parent byte for byte. The 5,021 parents generate 2,359,788 triangle packs before orbit deduplication. Independently of the canonical coverage check, the [literal replay receipt](r17-t6q10-literal-receipt.txt) records 222,603,045 pair-owner checks and 205,642,813 point-colour checks.

Download the four parts and the other files in this directory. With Python assertions enabled, run:

```sh
sha256sum -c PACKED-SHA256SUMS-T6
cat r17-t6q10-witnesses.tsv.xz.part-{01,02,03,04} | xz -dc > r17-t6q10-witnesses.tsv
sha256sum -c SHA256SUMS
bash replay-q10-t6.sh
```

The parts form one xz stream. See the [coverage receipt](r17-t6q10-coverage-receipt.txt) for the exact canonical counts and witness hash.
