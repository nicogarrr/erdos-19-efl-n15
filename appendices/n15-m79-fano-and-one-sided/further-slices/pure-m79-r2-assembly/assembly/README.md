# The pure 79-line case on fifteen points

**Theorem (computer-assisted).** Every finite linear space on fifteen
points with exactly 79 lines, all of size two or three, admits a proper
line-colouring with at most fifteen colours. A proper line-colouring
assigns different colours to intersecting lines.

**Stronger cut statement.** In a pack of thirteen pair-linear triples
on fifteen points, either some seven-point shore has `r=2` and `h>=8`,
or the pack is isomorphic to one of two systems: an STS(9) plus one
disjoint triple, or an STS(9) plus a triple meeting it in exactly one
point. Here `r` counts triples with two points in the seven-point shore,
and `h` counts those with one point there. The two exceptional systems
have no registered cut at the pinned registry below. The theorem is
therefore **not** a proof of the original `RegisteredCutCoverage`.

## 1. Reduce the spaces to packs

Let `n2,n3` be the counts of lines of size two and three. Counting lines
gives `n2+n3=79`; counting unordered point pairs gives `n2+3n3=105`.
Thus `n3=13` and `n2=66`. Distinct triples cannot own the same pair.
Every pair not owned by a triple must itself be a two-point line.
Conversely any such triple pack yields exactly such a space on adding
all the uncovered pairs. This is `Pack.complete` in the Lean model.

## 2. Exhaust the possible support and degree cases

Let `z` be the number of points not belonging to a triple, let
`n=15-z`, and let `d` be the maximum triple degree. The distinct owned
pairs give `39<=binom(n,2)`, hence `0<=z<=5`. The thirty-nine
point-triple incidences give `ceil(39/n)<=d`. The triples through a
point of degree `d` use `2d` distinct other supported points, giving
`d<=floor((n-1)/2)`. Consequently the following 18 bands exhaust the
problem:

| z | Possible d | Certificate use |
|--:|:--|:--|
| 0 | 3, 4, 5, 6, 7 | d3: 64-shard two-role census; d4: pencil projection; d5–7: six-band pencil package |
| 1 | 3, 4, 5, 6 | d3: pinned complete two-role census; d4 and d5: pencil projection; d6: 28 rooted geometry streams |
| 2 | 3, 4, 5, 6 | d3: low-support pencil sweep; d4–6: six-band pencil package |
| 3 | 4, 5 | Low-support pencil sweep; only d4 has an exception, the disjoint STS(9) case |
| 4 | 4, 5 | Low-support pencil sweep; only d5 has an exception, the pendant STS(9) case |
| 5 | 4 | Low-support pencil sweep, no exception |

`COVERAGE-ROSTER.tsv` assigns each band to one specific archive;
`COVERAGE-SHA256SUMS` fixes the eight archive bytes. These archives are
separate from this guide and contain the certificate replay and proof
of each reduction. The positive witnesses are all the same predicate,
`r=2,h>=8`, not merely `r<=2`. Relabelling preserves these counts.
The low-support archive independently checks all exception rows against
the two canonical representatives and checks their exact weak
signatures against the old registry.

## 3. Colour from a high-r2 cut

At Lean source pin
[`4d87811f674125a3c71b9b2605783dcb35f50075`](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean),
`Pack.r2_high_registered P c hr hh` states directly that a given high-r2
cut satisfies `b.Applies P c` for some `R2Band` `b`. This predicate
includes `P.h c = b.parameters.h`; thus `8<=b.parameters.h`. By the
13-triple tally there is no `h>11` when `r=2`.

The corresponding local colouring theorems are precisely the following
21 bands, with matching pure allocations, row profiles and intersection
cases. Here `k` is `h` minus the number of occupied AWW rows, as in the
same Lean registry.

| h | k | Local evidence grouping |
|--:|:--|:--|
| 8 | 1, 2, 3, 4, 5, 6 | `h8k1` additional package; five exact r=2 local bands |
| 9 | 2, 3, 4, 5, 6 | k2 disjoint plus intersecting certificates; k3–5 local bands; k6 profiles 333, 432 and 441 |
| 10 | 3, 4, 5, 6, 7 | k3 disjoint plus intersecting certificates; k4–5 local bands; k6 and k7 additional package |
| 11 | 4, 5, 6, 7, 8 | k4 and k5 local extensions; k6 full composition; k7 four-profile composition; k8 additional package |

`LOCAL-R2-ROSTER.tsv` points to the exact **two-AAW** immutable proofs
for each band at commit `4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388`.
For h11/k6 use `COMPOSITION.md`, not merely its narrower `PROOF.md`.
For h11 and h8/k6, the distinct packages for *at most one* AAW are not
being used. In particular no h7 local colouring proof, r=0/1 closure,
residual assumption or universal registered-cut premise is needed.

For a high-r2 pack, choose the cut supplied in Step 2, obtain its band
from `Pack.r2_high_registered`, and apply precisely that band's local
colouring theorem to the given cut. This gives the required proper
line-colouring of its completed space.

## 4. Colour the two exceptional systems directly

Let `S` be the nine-point affine plane and write `U` for the other six
points. Their incidence triples in `S` fall into the four parallel
classes in the deposited representative. Use colours 0 through 3 on
these four classes, one colour per class. Use a one-factorization of
`K6` on `U` in colours 0 through 4 for the genuine remaining internal
pairs of `U`. Reusing colours 0 through 3 does not create a conflict
because `S` and `U` are disjoint. Give the extra triple colour 5.
For genuine cross pairs, index the points of `S` by `i=0..8` and of `U`
by `j=0..5`, and give a pair colour `6+((i+j) mod 9)`. At each endpoint
these cross colours are distinct. Pairs absorbed by the extra triple
are omitted; this cannot introduce a colour conflict. The formula
works whether the extra triple meets `S` in zero or one point. The
low-support archive checks literal colourings of all 79 lines and
transports them along explicit isomorphisms covering its exception rows.
This finishes the theorem.

## Proof status and replay boundary

This is a computer-assisted mathematical proof for **pure m79**.
It is not a claim about spaces with longer lines, other line counts,
all of n=15, or the general Erdős–Faber–Lovász problem. The proof uses
exhaustive external certificate programs in addition to mathematical
arguments and local colourability theorems. It does not assert that all
of those external computations have been turned into Lean terms.
The included Lean bridge was built without warnings on Lean 4.37.1
and the pinned project and Mathlib revision. Its final theorem is
`Pack.colour_of_high_r2_or_literal_sts9`. It has **two** inputs: the
coverage dichotomy with a relabelling to a literal exception, and the
high local closures. The exception case itself is kernel checked:
`STS9LiteralColourings.lean` uses explicit colour tables with `decide`
(no `native_decide`), and `PureM79WithLiteralExceptions.lean` proves
that all completed lines and the colouring transfer along an arbitrary
vertex equivalence. `LEAN-CHECK.txt` records the successful build and
shows only `propext`, `Classical.choice` and `Quot.sound` for these
implications and the literal colourings. The two premise families are
still external mathematical proof obligations, not extra Lean axioms
silently assumed here.

To replay the Lean bridge, build a temporary project as described in the
[pinned assembly notes](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/README.md).
Copy the three module files from this archive into `EFLF3/WeakCut/`
and `PureM79WithLiteralExceptionsAxioms.lean` into `checks/` within that
project. Then run:

```sh
lake exe cache get EFLF3.WeakCut.ColourAssembly
lake --wfail build +EFLF3.WeakCut.PureM79WithLiteralExceptions
lake env lean checks/PureM79WithLiteralExceptionsAxioms.lean
```

`verify-roster.py COVERAGE-ROSTER.tsv /path/to/ColourMatrixV3.lean`
checks that the roster has all 18 possible support/degree cases and the
21 high bands in the pinned matrix; it is not a substitute for replay
or for checking the local proofs. For replay instructions, open each
archive’s README. Put the eight archive files alongside
`COVERAGE-SHA256SUMS` and run `sha256sum -c COVERAGE-SHA256SUMS` to check
the assembly inputs.
