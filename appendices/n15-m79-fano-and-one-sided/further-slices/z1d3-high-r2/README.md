# Pure m79: a registered high-r2 cut for z=1 and d=3

**Claim.** Every 15-point linear space with 13 triples, no larger line,
exactly one point on no triple (`z=1`), and maximum triple degree 3 (`d=3`)
has a 7|8 cut with exactly two triples meeting the seven-point shore in
two points (`r=2`) and at least eight meeting it in one point (`h>=8`).
The other lines are the 66 pairs not owned by any triple. At the pinned
Lean commit, `Pack.r2_high_registered` implies that each of these cuts is
registered. This is a computer-assisted result for this band only.

## Exhaustive domain

Delete the unique off-support point. The remaining geometry is encoded by
a bicolored incidence graph on 14 supported points and 13 triple vertices,
with 39 edges. Point degrees lie in 1..3 and triple degrees are exactly 3.
Forbidding two triple vertices from sharing two neighbors is equivalent to
pair-linearity. Conversely these incidence data, with the unique isolated
point restored and the uncovered pairs added, give precisely the target
spaces. Bicolored isomorphisms correspond to relabelings and transport the
witness cuts. No connectedness restriction is imposed.

The exhaustive census and its complete reverse-role replay are deposited
in [weak-cut-z1-d3](https://github.com/nicogarrr/erdos-19-efl-n15/tree/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/weak-cut-z1-d3).
This overlay uses its exact ordered dataset of **729,322 classes**, not
its previously selected minimum-r cuts. The input gzip SHA-256 is
`296761ecf856df78320fd305d3794edcedcbbe69a6349dc526795246d2bb944a`.
For the registration lemma see [ColourAssembly.lean](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean).

## Certificates and replay

`z1d3-r2-masks.txt.gz` contains one decimal mask per input row in its
original order. Bits 0..13 refer to the graph6 point vertices; bit 14
is the restored isolated point. The independent literal checker
`verify.cpp` checks the incidence format, degrees and pair-linearity,
and counts both cut parameters from the literal triple vertices. It
requires one valid seven-point mask per geometry and exactly 729,322
rows. It does not use the search program or any reported cut statistics.

```sh
bash replay.sh                      # fetch the pinned dataset by SHA
bash replay.sh /path/to/z1-d3.tsv.gz # use an existing local copy
REGENERATE=1 bash replay.sh          # also regenerate and compare witness bytes
```

Requires Bash, common Unix text tools, gzip and a C++17 compiler; the
fetch mode also uses curl. Byte-for-byte witness regeneration uses the
same C++ standard-library shuffle implementation as the producer (GCC
with libstdc++). Literal verification does not depend on it. The replay
rejects a zeroed first witness as a negative control. The separate
upstream census replay establishes domain coverage; this overlay's
replay establishes the registered-cut predicate for every census row.
