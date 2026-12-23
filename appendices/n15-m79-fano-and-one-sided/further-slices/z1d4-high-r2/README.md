# Pure m79: a registered high-r2 cut for z=1 and d=4

**Claim.** Every 15-point linear space with 13 triples, no larger line,
exactly one point on no triple (`z=1`), and maximum triple degree 4
has a seven-point shore with exactly two triples meeting it in two
points (`r=2`) and at least eight meeting it in one point (`h>=8`).
The remaining lines are the 66 pairs not owned by any triple.
The registration implication is `Pack.r2_high_registered` in
[ColourAssembly.lean](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean)
at commit `4d87811f674125a3c71b9b2605783dcb35f50075`.
This computer-assisted result covers this band only.

## Projection from a marked root

Mark a degree-four point and relabel it 0. Its four pencil triples have
paired leaves (1,2), (3,4), (5,6), (7,8). The other supported points are
9 through 13, and the isolated point is 14. The nine other triples
avoid the root and take at most one point of each pair. Project to nine
blocks: four labelled pairs 0 through 3, and five labelled singletons
4 through 8. There are 84 possible types, ordered lexicographically by
their increasing block labels. A projection is a multiset of nine types.

Let `(a,b,c,e)` count the triples meeting 0,1,2,3 singletons,
respectively. We impose `a+b+c+e=9`, `c+3e<=10` from singleton pairs,
`5<=b+2c+3e<=20` from singleton incidences, `3a+b<=24` from pairs
between different petal blocks, and `2b+2c<=40` from pairs between the
petals and singletons. These necessary conditions give the 131 branches
in `z1d4-cases.txt`. The per-block incidence bounds are 0..6 for a pair
block and 1..4 for a singleton, and the capacity of each block pair is
the product of the sizes of the two blocks. These conditions follow from
pair-linearity and the degree cap. They need not suffice for a lift.

## Symmetry reduction of projected multisets

Within the first nonempty sector of `(a,b,c,e)`, choose some projected
triple and relabel pair and singleton blocks to give it that sector's
first type. This anchor is lexicographically smaller than every type
in the other nonempty sectors: their least triples are, respectively,
`012`, `014`, `045`, and `456`. Therefore the anchored representative
has the anchor first in its sorted triple list. Now take the
lexicographically least sorted nine-type list under the stabilizer of
the anchor in the product of the two label-permutation groups.

Every prefix of such a least list must itself be least under the same
stabilizer. Otherwise a group element gives a smaller sorted prefix;
inserting the images of the remaining types can only reduce (or
preserve) each of the first positions, so the full image is smaller as
well. The program generates sorted lists recursively and discards a
nonminimal prefix. Repetitions are allowed. It compares packed type
multiplicities: for fixed list length, the larger multiplicity at the
first differing type produces the smaller sorted list. A field has
four bits and the whole list has at most nine elements, so fields
never carry. When checking an extension of a canonical prefix by a
last type `t`, a permutation mapping `t` to a strictly later type
cannot improve the list: the old multiplicity vector already compared
at least as large, and the new original vector adds a count at an
earlier coordinate than its image does. The `slow` mode implements
explicit remapping and sorting of each prefix without this shortcut.

## Cut checking and hard projections

For every surviving projection, the primary sweep tries all seven-point
shores taking each paired block whole or not at all, with either choice
for root and isolated point subject to the shore size. For such a cut,
the intersection tally of a residual triple is independent of its
chosen endpoints in each block. The program also recounts each accepted
shore by a direct literal walk through its 13 triple masks. There are
**36,323,295** projections after taking the anchor and its stabilizer,
and only **27** in `hard-projects.txt` had no qualifying whole-block
cut. These are projection counts, not unmarked geometry counts.

For the hard projections, the C++ sweep resolves endpoints, rejecting
repeated pairs and degrees above four. Copies of the same projected
type are resolved in increasing mask order. Its additional endpoint
normalization asks that a petal's first appearance use its lower leaf.
This is necessary for a lexicographically least lift under independent
leaf swaps: correcting a first appearance lowers the first changed
mask, and sorting within repeated types cannot make the resulting
sequence larger. It checked **1,224** normalized lifts. The separate
`verify-hard.py` does **not** use leaf-swap reduction: it checks all
**19,440** legal labelled lifts of the 27 projections using direct
intersection counts, including whole-block failure for the projections.
No lift lacks a qualifying cut. Thus the hard stage does not rely on
the C++ endpoint symmetry argument.

## Replay

```sh
bash replay.sh                        # all 131 branches and the literal checker
bash replay.sh 1 63 110               # selected branches and the literal checker
CHECK_SLOW=1 bash replay.sh 1 63 110  # cross-check the explicit prefix comparison
python3 verify-hard.py hard-projects.txt
```

Requires a C++17 compiler, Bash, common Unix tools and Python 3. Use
GCC with libstdc++ for identical receipt bytes (the cut-attempt count
can depend on the standard-library shuffle); the existence check does
not rely on that ordering. The full replay compares branch receipts and
the exact hard projection stream. The supplied negative control zeros
an accepted witness and requires the literal recount to reject it.
