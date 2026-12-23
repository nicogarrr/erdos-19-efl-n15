# One quintet, two triples and ten quadruples

A finite linear space on 15 points with exactly one quintet, exactly two triples, exactly ten quadruples and no larger line has a proper line colouring with at most 15 colours. The exact-domain certificate checks 623,394 canonical geometries: 623,288 with z=0 and 106 with z=1, where z counts points outside the long-line support. Those are the only feasible z values. This covers the two corresponding frozen keys and does not make a claim for any other triple count at q=10.

Download [proof, parent data and replay tools](proof-and-replay.tar.xz) and both literal witness parts ([A](f1-q10-t2-A.tsv.xz), [B](f1-q10-t2-B.tsv.xz)). Check `SHA256SUMS`, unpack the proof archive in a scratch directory and place both witness parts beside its `README-Q10-T2.md`. In that directory:

```sh
xz -dc f1-q10-t2-A.tsv.xz f1-q10-t2-B.tsv.xz > r13-t2q10-witnesses.tsv
sha256sum -c WITNESS-SHA256SUMS
sh replay-q10-t2.sh
```

See `README-Q10-T2.md` for the full replay, including the separately checked parent coverage in the [one-triple appendix](../n15-f1-one-triple/README.md). The child replay adds each admissible triple to the exhaustive q=10, t=1 parent domain, reconciles the exact canonical child set, and checks every literal colouring. The test is not a sample. Keep Python assertions enabled.
