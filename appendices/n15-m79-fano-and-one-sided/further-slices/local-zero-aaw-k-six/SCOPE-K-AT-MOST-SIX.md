# Erdős #19: local zero-AAW cuts of row excess at most six

In a 15-point finite linear space with exactly 13 triple lines and all other lines pairs, suppose a 7|8 cut `A|W` is given with no `AAW` triples. Let `h` be the number of `AWW` triples, `s` the number of points of `A` met by those triples, and `k=h-s`. If `k≤6`, the 79 lines admit a proper colouring with at most 15 colours.

- For `k≤5`, use the [previous proof map and offline replay](https://github.com/nicogarrr/erdos-19-efl-n15/blob/f34b6c2870c05e7b949f64eab38564b785ec4ac5/appendices/n15-m79-fano-and-one-sided/further-slices/local-zero-aaw-k-at-most-five/README.md), which covers 840 subcells.
- For `k=6`, use the [proof and replay here](README.md), which cover 278 subcells. The nine components are disjoint by their key sets; the five revised components are identified by their exact source hashes in [COMPONENTS.tsv](COMPONENTS.tsv). Run `bash replay.sh` to replay the nine components and check aggregate coverage.

The two bands together cover 1,118 subcells in the deficit map. These are subdivisions of the proof domain, not counts of non-isomorphic finite linear spaces. The theorem assumes the cut is given. It does not assert existence of such a cut or cover row excess seven or more.
