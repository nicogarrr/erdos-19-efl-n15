# Erdős #19: independent replay and receipt comparisons

These are repeat executions and receipt comparisons. They do not replace the stated original coverage arguments, add a new algorithm or prove a new colouring result.

| Domain | Independent execution and separate comparison | Evidence in this appendix |
| --- | --- | --- |
| Pure 79-line case, `z=0,d=3` | A third execution using the same fixed `genbg` generator and checker. All 64 shard receipts match the original. Of 17,512,121 checked classes, 17,501,373 had minimum AAW count zero and 10,748 had minimum one. | [64-shard comparison](z0-d3/shard-comparison.tsv), [original certificate](../n15-m79-fano-and-one-sided/further-slices/weak-cut-z0-d3/README.md) |
| Pure 79-line case, `z=2,d=4` | A third execution using the same fixed `genbg` generator and checker. All 64 shard receipts match the original. Of 22,058,130 generated classes, 2,036 were filtered out at `d=3`. Of 22,056,094 checked classes with `d=4`, 22,056,073 had minimum AAW count zero and 21 had minimum one. | [64-shard comparison](z2-d4/shard-comparison.tsv) |
| One quintet, five triples and ten quadruples | A separate execution of the same replay kit. The independent comparison found byte-identical coverage bitmaps, logs and literal receipts in all 13 windows of each replay. The 4,111,034 checked orbits and both aggregate receipts agree. | [Coverage receipt](f1-q10-t5/coverage-receipt.txt), [literal receipt](f1-q10-t5/literal-receipt.txt), [original certificate](../n15-f1-q10-t5/CERTIFICATE.md) |

In the cut cases, `z` counts points on no triple, `d` is the maximum triple degree and `AAW` means two points of a triple on the seven-point side of a 7|8 cut. Both census replays depend on the canonical generation of the same `genbg` version. The separate 64-shard comparisons checked the receipt tuples; they were not additional executions. The t=5 replay covers only the named input slice and is not a new proof for the other triple counts.

## Source checksums

| Source evidence | SHA-256 |
| --- | --- |
| Third execution archive, `z=0,d=3` | `45d56c1c6163edebf39e7f2c3a5cbbd2ccf717dbd4fde9bbb97da3728808e247` |
| Receipt comparison, `z=0,d=3` | `9c0c872575944775aacf8b8d5d553640fbb07a6a4b8c60422e7327a9f931e265` |
| Third execution archive, `z=2,d=4` | `f02ad42a20d323e5f0ce5cbdd4e4f95996c389997f63570e2a7347882ce8302b` |
| Receipt comparison, `z=2,d=4` | `e56d2cf1dddec1cf5d0984f138ef663331fb92ff0ac000b7cf7e7b655f74ded5` |
| t=5/q=10 independent receipts archive | `bf817be1453097c7a9a9a7399aae509a0ffe66ba1b24510bb834383f0faf8275` |
| t=5/q=10 byte comparison report | `6a92b287d7351a573d8762d9d80c1ef8c77354694e24f017128763851c06f9fb` |

The source ZIPs and comparison report are not republished here. The two TSVs and the t=5/q=10 technical receipt files are included. Check the t=5/q=10 receipt files by running `sha256sum -c SHA256SUMS` from the `f1-q10-t5` subdirectory.
