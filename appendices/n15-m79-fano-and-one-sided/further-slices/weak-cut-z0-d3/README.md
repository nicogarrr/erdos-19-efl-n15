# Pure m79: at most one AAW triple for z=0 and maximum triple degree 3

Let a 15-point finite linear space have 13 triples and no larger line. If every point lies on a triple (`z=0`) and the maximum triple degree is 3, there is a 7|8 cut `A|W` such that at most one triple has two points in `A` and one in `W`. This is a cut-existence result only, not a colouring theorem or a signed cut-profile result.

The [proof and replay](census/README.md) enumerate the bicoloured incidence graph classes and check the minimum AAW count. The 64 [shard receipts](census/receipts/) cover 17,512,121 classes: 17,501,373 with minimum zero and 10,748 with minimum one. The audit reran all shards and found no duplicates under fixed-role canonical labelling. Its canonical-set SHA-256 is `ae193816863e0d0deeed819165679f29e034d6e7203b69d5f01051c5a4dcb4a0`.

The audit also reversed the incidence orientation in five of 512 residues (0, 127, 256, 383 and 511). All 135,267 distinct sampled classes occur in the direct census; a separate bitset checker agreed row for row on this sample. That is a cross-check, not a second full census or a different generator library. Exhaustiveness still relies on `genbg`'s canonical generation. This appendix preserves the producer's exact archive contents; the full canonical stream and independent sample are not bundled.

```sh
cd census
sha256sum -c SHA256SUMS
bash replay.sh 23  # One shard; omit the index to replay all 64.
```

Source ZIP SHA-256: `1933f3f8875d11db3f10c90eeb55fe5e27f4028af387e3f13d6859d7f5b1cf61`.
