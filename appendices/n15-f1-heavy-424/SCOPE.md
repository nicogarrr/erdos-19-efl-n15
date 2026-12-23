# Erdős #19: one quintet, heavy rows (4,2,4), up to two singleton rows

[Proof](PROOF.md) · [Replay instructions](README.md) · [Positive receipt](receipt-positive.txt) · [Directed negative controls](receipt-fixtures.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(4,4,2,0,0)`, `(4,4,2,1,0)` or `(4,4,2,1,1)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. No other profiles are claimed.

The fixed replay, without adaptive witness generation, covered all 4,919 exterior cores. It recorded 103,842,555 initial pairs of groups, 31,408,699 pair representatives, 3,950,289,083 triples and 813,825,031,542 maximal requests, with zero failures. These are units of the verifier, not counts of complete spaces.

The kit checks 48 directed fixtures: the previous bank covers none and the final bank covers all 48. A separate control using the previous bank on `[4850,4919)` records 1,283 uncovered requests. Those are failures of the previous bank, not counterexamples or a whole-domain negative count.

The enclosed 444 ancestor reproduces the files tracked by the [public 444 appendix](https://github.com/nicogarrr/erdos-19-efl-n15/tree/52e0a39798996a96b090a92101de72601745e681/appendices/n15-f1-heavy-444), byte for byte, except that the public appendix also has a separate scope page. It contains the 522 and 5544 dependencies. Adding 1,489 verified records on 958 cores gives bank SHA-256 `fc9495c6e06b46d33c7dcbedc95a36147a8dcfb28552fc15195dc6ba21574443`.
