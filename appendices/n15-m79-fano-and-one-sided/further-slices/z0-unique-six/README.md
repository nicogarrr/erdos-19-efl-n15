# Pure m79, z=0: unique six-pencil and at least five triples touching its two unmatched points

Private proof and certificate replay, 23 December 2026. For 13 pair-linear triples on full 15-point support, with highest triple degree six attained uniquely, select the two points x,y outside that six-pencil. This theorem covers exactly the geometries having at least five of the thirteen triples meeting `{x,y}`. It does not cover the full `079/00/13.0...` key. The proof requires no EFL(14) or earlier global archive.

## Domain and exhaustive decomposition

Label the unique root 14 and its six pairs `(2i,2i+1)` on `0..11`, for i=0..5. Label x,y as 12,13 in nonincreasing degree order; in a tie either order is allowed. The seven extra triples are on `0..13`. Each is transversal to the six fixed pairs, shares at most one vertex with each other, and contributes at most four extra incidences at each matched point. Write `a=d(12)`, `b=d(13)`, and let `e` be 1 if `{12,13}` is on a triple, 0 otherwise. We have `1≤b≤a≤5`. The extra triples are split by containing neither point, only 12, only 13, or both. The counts are `r=7-a-b+e`, `a-e`, `b-e`, `e`. The condition in this note is `0≤r≤2`. Full support, exact counts, and uniqueness of the degree-six root follow from these conditions, so this is both a necessary and a sufficient form of the predicate.

The fourteen ordered signatures `(a,b,e)` in `counts.tsv` exhaust those integer conditions. We enumerate full classes up to fixed labels 12 and 13. If their degrees tie, different markings of one full class can survive and the total is therefore a count of ordered-unmatched-point orbits rather than a count of ordinary isomorphism classes. Different signatures never overlap as unmarked geometries.

For each signature, the producer tries every possible transversal mask by prescribed kind (both, only 12, only 13, neither); the only rejections are degree cap and pair repetition. It canonicalizes the coloured incidence graph whose role cells distinguish the twelve matched points, both unmatched points separately, the six scaffold pair nodes and the current extra-triple nodes. The graph equivalence is exactly rooted geometry equivalence. For a target of this signature, order its extra triples in the same sequence of kinds. Inductively any prefix maps to the stored representative, and the next triple transports to an admissible candidate of the same kind. Thus all final classes appear. The separate sparse Traces replay constructs the domain using a different addition order (only 13, neither, only 12, both), different graph node order/key representation, and a separate per-vertex pair-mask collision implementation. It checks exact equality of the resulting set under its own canonical key. Both implementations are from the nauty/Traces family of libraries.

## Witnesses and independent verification

Take six pairs of disjoint triples and one singleton as the seven occupied colours; each explicit record supplies one colour per triple. In each occupied colour, the solver supplies a matching of genuine pairs disjoint from the same-colour triples, without using a pair twice. The Python checker rebuilds the legitimate geometry and verifies the degree signature, pair ownership, distinct colours within a point, and maximum residual degree. It checked all 4,430,097 ordered-root representatives against their witnesses; every residual Δ is at most 7. Vizing then supplies at most eight new colours. The matches are explicit and the checker does not call the heuristic witness producer. Three corruptions per signature were rejected.

The TSV rows in each signature stream are seven ascending base-10 14-bit masks, sorted by tuple. The binary witness stream uses a record-size byte, thirteen colours (the first six are root triples in scaffold order), and seven lists of lexicographic pair indices, each prefixed by its length. This attachment carries source, proof, exact result hashes and separate receipts. It does not embed the large generated streams. They are reproducible; each stage can run separately. For example:

```sh
NAUTY_ROOT=/path/to/extracted/package sh build.sh  # omit NAUTY_ROOT if package is installed in /usr
./pilot 3 2 0 uq6-320.tsv
./recount 3 2 0 uq6-320.tsv
./colour uq6-320.tsv uq6-320.cert
python3 verify.py uq6-320.tsv uq6-320.cert 3 2 0 1744722
# Repeat for each signature in counts.tsv, then:
sha256sum -c GENERATED.SHA256
```

Build dependencies are C++20, Python 3 with `bit_count`, and nauty/Traces, here `libnauty2-dev` 2.7r3+ds-1 for Ubuntu 22.04 amd64 (package SHA-256 `02148e8778906391e71c002c06525f6abfb7e96c0e624ee403180ce780dcd453`; https://packages.ubuntu.com/jammy/libnauty2-dev; https://pallini.di.uniroma1.it/).

Remaining z=0 branches after separate maximum-seven and double-six results: maximum at most five, or unique-six with at most four triples touching the two unmatched points. This proof does not cover the three lower-degree z=0 controls. No publication.
