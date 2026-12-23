# Pure m79: a registered high-r2 cut for z=1 and d=5

**Claim.** Every 15-point linear space with 13 triples, no larger line,
exactly one point on no triple (`z=1`), and maximum triple degree 5
has a seven-point shore with exactly two triples meeting it in two
points (`r=2`) and at least eight meeting it in one point (`h>=8`).
The remaining lines are the 66 pairs not owned by any triple.
The registration implication is `Pack.r2_high_registered` in
[ColourAssembly.lean](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean)
at commit `4d87811f674125a3c71b9b2605783dcb35f50075`.

## Reduction and exhaustive search

Mark any degree-five point and relabel it 0. The lines through it
form five pairs of leaves, (1,2), ..., (9,10); the three other supported
points are 11,12,13, and the isolated point is 14. The eight residual
triples avoid the root and meet each pair of leaves at most once. They
therefore project to an eight-element multiset of triple types on
five labelled blocks of weight 2 and three labelled blocks of weight 1.
No symmetries of the projected block labels are assumed.

Write `(a,b,c,e)` for the counts of residuals meeting 0,1,2,3 of the
three singleton blocks. Necessarily `a+b+c+e=8`, `c+3e<=3` by linearity
on the three singleton pairs, and `3<=b+2c+3e<=15` by their support and
degree bounds. `z1d5-cases.txt` lists the resulting 34 tuples. For each
tuple, `gen` enumerates nondecreasing multisets of the 56 triple types.
A projected block pair has capacity equal to the product of its block
weights: every true triple using that pair covers a different point
pair. A two-point block can occur at most eight times (each leaf
already lies in a pencil triple), and a singleton can occur one to
five times. These are necessary conditions, not a claim that each
projection lifts.

1. Try every seven-set that takes each pencil pair wholly or not at
   all, allowing either choice of including the root and isolated
   point. For such a cut the intersection of a residual with the
   shore is determined entirely by the projected type. A successful
   cut covers all realizable lifts of the projection.
2. If no such cut succeeds, `lift` enumerates all ways of choosing the
   endpoints of the pencil pairs used in the projected triples.
   Within repetitions of a type it takes the distinct literal masks in
   increasing order; this only removes permutations of identical-type
   triple slots. Pair ownership is checked against both the pencil
   and earlier residuals. An endpoint already of degree five cannot
   be used again. The fully supported status of all remaining points
   follows from the pencil and singleton-incidence checks.
3. For each lift, `leaf` tests all seven-sets with at most two pencil
   triples of type r (more cannot reach r=2). The tally for a triple
   is `1` for h, `16` for r, and `0` otherwise. The h count cannot
   carry into the r count because there are only 13 triples. The order
   of cut tests can change; a cut is accepted only by its literal
   tally. If no test succeeds, the program emits the 13 triple masks
   and exits unsuccessfully.

The sweep visited **732,666,005** relaxed labelled projections. For
**62,435** of them it needed the endpoint stage, which found
**242,718,080** legal lifts and a qualifying cut in every lift. These
counts are labelled search counts, not counts of isomorphism classes.
No claim is made about another `z,d` band.

## Replay

```sh
bash replay.sh           # all 34 branches, sequentially
bash replay.sh 1 17 34   # selected branches by line number
```

Requires a C++17 compiler and Bash. Each branch compares its receipt
byte for byte to the included run. Branches are independent and can be
run in parallel. No network or external dataset is required.
