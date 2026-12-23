# F1 with one quintet, seven triples and ten quadruples

[Read the proof and exact scope](PROOF-Q10-T7.md). This covers 548,812 canonical classes, all with `z=0`, and one frozen-v31 key: `032/00/7.10.1.0.0.0.0.0.0.0.0.0.0`. The [upstream parent certificate](../n15-f1-one-triple/packages/no-triples-and-high-q.zip) supplies the certified complete `(t,q)=(0,10)` parent; the included parent file matches it byte for byte.

Download the files in this directory. The child witnesses are compressed. From the directory containing the scripts:

```sh
xz -dc r18-t7q10-witnesses.tsv.xz > r18-t7q10-witnesses.tsv
sha256sum -c SHA256SUMS
bash replay-q10-t7.sh
```

The separate `t>=8` result is not claimed by this certificate.
