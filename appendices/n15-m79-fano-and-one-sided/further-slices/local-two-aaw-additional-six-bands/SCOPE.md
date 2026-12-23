# Six additional local 15-colourings with two AAW

Fix a 7|8 cut A|W of a linear space on fifteen points with thirteen triple lines and 66 genuine pair lines. There are exactly two AAW lines. Let h count AWW and k be their excess over one per occupied A row. The following six conditional cells, including all listed profiles, have a proper colouring with at most fifteen hues for each possible AAA/WWW split and each admissible AAW intersection type (disjoint, A-common, W-common).

| Cell | AWW row profiles | Pure count |
| --- | --- | --- |
| [h7/k0](h7k0/README.md) | 1111111 | 4 |
| [h7/k1](h7k1/README.md) | 2111110 | 4 |
| [h8/k1](h8k1/README.md) | 2111111 | 3 |
| [h10/k6](h10k6/README.md) | 4411000, 4321000, 4222000, 3322000, 3331000 | 1 |
| [h10/k7](h10k7/README.md) | 4420000, 4330000 | 1 |
| [h11/k8](h11k8/README.md) | 4430000 | 0 |

Each subdirectory has its own proof, verifier and manifest. From this directory run `sh replay.sh` with Python 3, a C++17 compiler and standard shell tools. `sh replay.sh --fresh` additionally regenerates integrations and stored proof witnesses where applicable and requires `python-sat==1.9.dev27`. Counts of auxiliary palettes, plans and integrated controls are not counts of fifteen-point spaces. Normalized residual families with literal colourings are complete only when the corresponding proof shows that their normalization covers that residual.

## Earlier immutable deposits

- h9/k2 and h10/k3: [disjoint](https://github.com/nicogarrr/erdos-19-efl-n15/blob/6a176b3ab0edd54de5bce722c633a9f02935119f/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-disjoint-aaw-h9h10/README.md) and [intersecting](https://github.com/nicogarrr/erdos-19-efl-n15/blob/9d079f24ac0c95125a421580156dd3fd6919fef4/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-intersecting-aaw-h9h10/README.md).
- h11: [k4](https://github.com/nicogarrr/erdos-19-efl-n15/blob/d4085deb9905cc9c3002bf15737dc7004bb35120/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-aaw-h11k4/SCOPE.md), [k5](https://github.com/nicogarrr/erdos-19-efl-n15/blob/85200dd1cc2d490579102c27c01bf37075b81bac/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-aaw-h11k5/VERIFICATION.md), [k6](https://github.com/nicogarrr/erdos-19-efl-n15/blob/a6412d2ea2fe400eefb1156634d41c7c532b04e0/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-aaw-h11k6/SCOPE.md), [k7](https://github.com/nicogarrr/erdos-19-efl-n15/blob/52e0a39798996a96b090a92101de72601745e681/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-aaw-h11k7/SCOPE.md).

These are local theorems for a given cut. This archive, alone or with the named deposits, does not claim a proof for every cut with two AAW, that every space has a covered cut, or a solution of the fifteen-point problem. The other bands h8/k2 through k6, h9/k3 through k6, and the two bands h10/k4 and k5 are not included here.
