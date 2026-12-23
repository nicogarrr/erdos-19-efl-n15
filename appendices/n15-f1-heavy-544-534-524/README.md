# Erdős #19: one quintet with heavy rows (5,4,4), (5,3,4) or (5,2,4)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. Suppose the five counts, in some order, are `(5,4,4,a,b)`, `(5,3,4,a,b)` or `(5,2,4,a,b)`, where `a` and `b` are independently 0 or 1. Then the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction.

Each profile checks 4,919 exterior cores, 54,428 initial groups of five marks and 28,389 representatives, with zero failures. The `PAIRS` field counts those groups, not pairs or complete spaces. The 524 receipt splits the interval at core 900. Removing each profile's final supplement leaves 1, 4,965 and 13 uncovered cases respectively; those are missing witnesses, not counterexamples.

| Profile | Proof | Receipt | Final bank SHA-256 |
| --- | --- | --- | --- |
| 544 | [Proof](544/f1_544_proof.md) | [Receipt](544/f1_544_receipt.txt) | `2a66b0c9deee97230b6487ad1418080861ec409e93aabe7fd9416e867fb6768d` |
| 534 | [Proof](534/f1_534_proof.md) | [Receipt](534/f1_534_receipt.txt) | `3544fe1b5226b5f0d31c88057239c9e6211320dd747c7ae1b5fb8153e9146af2` |
| 524 | [Proof](524/f1_524_proof.md) | [Receipt](524/f1_524_receipt.txt) | `54c1a3e71bd469746794928eaf8693a26a220ed699a4c0b8f5a98ded38951f90` |

In 534 and 524, the enumerator permits either partial row to satisfy the strong deletion condition in the shortcut. The proof describes using the row of size four. The condition is symmetric: both rows still need individual feasibility, and the uniform cut bounds still apply. The exact matching fallback is kept.

## Replay

Generate `bank-5533.txt` using the [5533 appendix](../n15-f1-heavy-5533/README.md), which links to the earlier 55Q4 and 5544 stages. From this directory, with Python assertions enabled and a C++17 compiler, run:

```sh
sha256sum -c SHA256SUMS
bash replay.sh ../n15-f1-heavy-5533/bank-5533.txt
```

The script verifies the rebuilt banks and compares the C++ outputs byte for byte against the signed receipts. The [5523 and 5522 inputs](dependency/README_dependencias_5523_5522.md) supply literal exterior witnesses only. This supplement does not claim either of those profiles, and the replay does not require either profile's enumerator or proof.
