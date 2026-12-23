# Pure m79: a zero-AAW cut with two isolated points and maximum triple degree six

Let a linear 3-uniform hypergraph on 15 points have exactly 13 triples, exactly two isolated points and maximum triple degree six. Then there is a seven-point set `A` whose eight-point complement is `W` such that no triple has exactly two points in `A`. This strengthens the at-most-one bound of the [earlier universal weak-cut supplement](../universal-weak-cut/README.md) for this domain only. It is not a colouring result.

Mark any point of degree six. Its six incident triples partition the other 12 supported points into six pairs. The [census proof and replay](census/README.md) enumerate the possible residual triples and check one zero-AAW witness for each of 359,114 classes. The count is of classes with a marked degree-six centre, not of unmarked geometries. Every geometry in the domain admits such a mark. A separate literal checker validates all 359,114 bundled witnesses.

The [alternative Traces replay](traces/README.md) encodes pencil pairs as edges instead of incidence nodes, builds all levels without canonical-parent pruning, and translates the terminal set back to the original key. It reproduces the sorted terminal TSV byte for byte (`68ce377f800385dc11bb3642d19c6845d77e8ce138d95ab561d3ccee22a830cc`). It is a second enumeration method from the same nauty library family, not a second cut checker.

The [external window comparison](independent/window-comparison.tsv) covers all 420 seeds in 12 windows. The first six windows cover 21,766 marked classes, with regenerated witness TSVs matching the original byte for byte. The other six cover 337,348 marked classes, and their replay counters match every original window receipt. All 359,114 classes have minimum zero. These are independent reruns of the partitioned procedure. Only technical comparison data from the external reruns are reproduced here.

Run `sha256sum -c SHA256SUMS` in `census` or `traces` to check the corresponding bundle. The original census also includes a literal witness checker that does not require nauty: `cd census && python3 independent_check.py`. For exhaustive regeneration use the instructions in each bundle.

| Source | SHA-256 |
| --- | --- |
| Census and witnesses | `4e8fc96e96ac6235828bf48c0d8c5dd3d3aeb24faf8c2db752b84f448816a7fa` |
| Alternative Traces traversal | `5467c6eb1d510bb89894dd6897a334805992b69f5c6fadb52dffe86457b08968` |
| Independent replay archive, windows 00–05 | `31f45d14b9bf51f30c3e806d5e648441d50b9e993d3829ef3452796166de1f30` |
| Independent 12-window comparison | `72dae43e1327fe712b03459536f2f58ce31f0f0e89163d4ba333886c7beabf48` |

## Follow-up: independent global terminal-set comparison

After the initial supplement, an external run repeated the unpruned global breadth-first traversal using the same fixed nauty version. It found 359,114 distinct marked terminal keys. Exact comparison against the union of the 12 witness windows found zero keys missing in either direction; the sorted TSV also matched the original SHA-256, `68ce377f800385dc11bb3642d19c6845d77e8ce138d95ab561d3ccee22a830cc`. The separately executed kit checker returned exit code zero and its [receipt](independent/terminal-check-receipt.txt) matches the producer's receipt byte for byte. See the [technical set-audit record](independent/terminal-set-audit.json).

This checks the coverage of the partitioned traversal without relying on its canonical-parent pruning. It uses the same nauty canonicalizer and does not add a colouring result or a count of unmarked geometries. The private source archive has SHA-256 `e2dcd0e59aaef73188b51bba21b0d7c05199ca1e2d32984aa23e3b1d1598bf1c`; only technical results without host metadata are included here.
