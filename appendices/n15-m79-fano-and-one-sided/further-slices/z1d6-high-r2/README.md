# Pure m79: a registered high-r2 cut for z=1 and d=6

**Claim.** Every 15-point linear space with 13 triples, no larger line,
exactly one point on no triple (`z=1`), and maximum triple degree 6
has a seven-point shore `A` with exactly two triples meeting `A` in
two points (`r=2`) and at least eight meeting `A` in one point (`h>=8`).
The other lines are the 66 pairs not owned by any triple.
By `Pack.r2_high_registered` in [ColourAssembly.lean](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/4d87811f674125a3c71b9b2605783dcb35f50075/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/EFLF3/WeakCut/ColourAssembly.lean),
these are registered cuts at commit `4d87811f674125a3c71b9b2605783dcb35f50075`.
No other support or degree band is asserted.

## Geometry and coverage

Mark a degree-six point. In cut coordinates the root is 0, its six
pencil pairs are (1,2), (3,4), ..., (11,12), the remaining supported
point is 13, and the isolated point is 14. Seven triples avoid the
root. The geometry streams encode these triples by seven decimal masks
per row using coordinates one lower than the cut coordinates. To
recover the geometry, shift the masks left once and add the six pencil
triples. The masks in the separate witness streams are already in cut
coordinates.

If the unmatched point has degree `u`, its residual triples induce a
blue matching on the paired leaves. Blue and pencil red edges decompose
into alternating paths and cycles; the allowed multisets use at most
six red edges. The 28 topologies are checked by `verify_topologies.py`.
The exhaustive construction adds the `u` singleton triples first and
then the other triples, keeping one representative under fixed-role
coloured incidence isomorphism at each depth. All target orders satisfy
these hereditary constraints. A second traversal begins from explicit
red/blue scaffolds and compares the final key sets. The original domain
certificate and further details are in `domain-provenance.md`; its
older cut predicates are separate from this overlay.

There are **6,077,829 rooted** rows in the 28 streams. A space with
several degree-six points may occur under different markings; all that
is needed is that every target space can be marked and its witness
transported through the relabeling.

## Replay

```sh
bash replay.sh
REGENERATE_WITNESSES=1 bash replay.sh  # also reproduce the witness bytes
```

Requires Bash, Python 3, tar with xz support, unzip, common Unix text
tools and a C++17 compiler. Allow roughly 300 MB temporary space. It
checks hashes for both archives and for every stream, validates geometry
and cut parameters independently of the finder, and tests a deliberately
invalid mask. The optional byte comparison uses the producer's C++
standard-library shuffle implementation (GCC with libstdc++).

For a full domain regeneration, use C++20 and nauty/Traces from Ubuntu
Jammy `libnauty2-dev` amd64 version `2.7r3+ds-1`, whose package SHA-256
is `02148e8778906391e71c002c06525f6abfb7e96c0e624ee403180ce780dcd453`.
Extract the package and run
`NAUTY_ROOT=/path/to/extracted/package bash regenerate-geometry.sh`.
For a system installation, omit `NAUTY_ROOT`. Both traversals use the
nauty/Traces library; they are not independent libraries. Set `RECOUNT=0`
only to run the primary traversal without checking the second traversal.
The canonical generation can take substantially longer than witness replay.
