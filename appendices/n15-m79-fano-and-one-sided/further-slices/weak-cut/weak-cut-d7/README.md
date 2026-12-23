# m79: certified weak-cut result for maximum degree 7

**Claim.** Every linear hypergraph on 15 vertices with 13 triples and maximum ternary degree 7 has a 7|8 cut with at most one triple of type AAW. This gives the disjoint-AAW weak predicate as well. It does not give the signed colouring predicate, or cover smaller maximum degrees.

## Mathematical reduction

Choose a degree-7 vertex as 0. Its disjoint incident pairs use all 14 other vertices; label them `(1,2), (3,4), ..., (13,14)`. This shows there are no isolates in this case. The CNF selects 13 triples, with at most one owning each pair, and fixes the seven root triples. It sets all other root triples and all other triples reusing an owned pencil pair to false. The degree bound 7 is automatic by linearity on 15 vertices.

Within the stabilizer of the fixed pencil, choose a labelling minimizing the full Boolean incidence vector in ascending triple index with `false < true`. For each indicated involution, the vector is then no greater than its image. In an involution comparing an index with its mate, the comparison at the second occurrence is irrelevant: if control reaches it, the pair agreed at the first occurrence. Each guard variable is forced true as long as the preceding coordinates agree; the first mismatch therefore cannot be `(true,false)`. If there is only a permitted first mismatch, take the subsequent guards false. This proves the auxiliary encoding imposes exactly the needed lex inequalities and does not lose an orbit of global adversaries.

The stored 136 cuts are indexed from zero in the lexicographically sorted seven-subsets of `0..14`. To rule out a weak cut, each CNF cut constraint requires two selected triples in the cut's AAW list. A unique binary index is assigned to every possible triple in the list. The two selected triples differ on a binary bit. A selector for that bit then witnesses a selected triple on each side; conversely, any selector true entails two distinct selected triples. This proves the equivalence of the cut clause to the negated predicate. A global adversary would fail all 6,435 cuts and hence this subset, regardless of its labelling. The same argument holds even though the subset need not be invariant under the stabilizer.

## Verify

`runs/two-z0-d7-transversal-lex.cnf` is the full 23,129-clause formula. The compressed certificate is the trimmed binary DRAT proof. Use a locally trusted build of drat-trim. The version originally used was commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`.

```sh
sha256sum -c SHA256SUMS
xz -dk runs/two-z0-d7-transversal-lex.core.bdrat.xz
drat-trim runs/two-z0-d7-transversal-lex.cnf runs/two-z0-d7-transversal-lex.core.bdrat -i -U
```

Expected output: `s VERIFIED`; RUP-only mode `-U` succeeds. The log included is the second check of this exact trimmed binary proof against the full formula.

To reproduce the DIMACS with Python and python-sat `1.9.dev27`:

```sh
python m79_independent.py --mode two --z 0 --d 7 --policy transversal --lex --export
sha256sum -c SHA256SUMS
```

The JSON is the frozen list of cuts. `prove_frozen.py` can produce a new, untrimmed text DRAT proof using the bundled Python-SAT CaDiCaL 1.9.5 binding. The supplied proof can be verified without installing Python-SAT or running the solver.

A second checker, `lrat-check` from the same upstream checkout, verified the textual LRAT proof obtained from the binary DRAT. The uncompressed LRAT SHA-256 is `6d00ce363803795f0bc39399b9c2cfa0cbaf1cf3043669abf42f7897a2ac8667`.

```sh
# With the optional archived LRAT file present:
sha256sum -c LRAThash.sha256
xz -dk runs/two-z0-d7-transversal-lex.lrat.xz
lrat-check runs/two-z0-d7-transversal-lex.cnf runs/two-z0-d7-transversal-lex.lrat
# To regenerate the same textual LRAT from the supplied binary DRAT:
drat-trim runs/two-z0-d7-transversal-lex.cnf runs/two-z0-d7-transversal-lex.core.bdrat -i -U -L runs/two-z0-d7-transversal-lex.lrat
```

The `verify-d7-lrat.txt` log includes `s VERIFIED` from conversion and `c VERIFIED` from the LRAT checker. The main archive's proof is the trimmed binary DRAT. If the optional LRAT archive is transferred in numbered pieces, concatenate them in numerical order before checking `LRAThash.sha256`.
