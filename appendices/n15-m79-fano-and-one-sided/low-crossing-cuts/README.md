# Further 79-line slices: fewer one-sided crossings

There are 15 points, exactly 13 triples and no larger line. In a 7|8 split A|W, every crossing triple contains one A point. Let h be the number of crossings, h_a the number through an A point a, and t_A(a) the number of triples entirely in A through a. Excess means the sum of max(0,h_a−1) over A. Each row separately gives a proper line colouring with at most 15 colours:

| Crossings h | Excess | Exact extra hypotheses | Package |
| --- | --- | --- | --- |
| 3–5 | 2 | Two double rows, or one triple row whose point also lies on a pure A triple. | [Proof and replay](h3-h5-two/PROOF-H345-K2.md) |
| 4–6 | 3 | h_a ≤ 2 + t_A(a) in every row. | [Proof and replay](h4-h6-three/PROOF-H456-K3.md) |
| 6–7 | 4 | h_a ≤ 2 + t_A(a) in every row. For h=6 the positive row profiles are (4,2) and (3,3); for h=7 they are (4,2,1), (3,3,1), and (3,2,2). At h=6 with no pure W triple, the earlier Fano result supplies the conclusion. | [Proof and replay](h6-h7-four/PROOF-H67-K4.md); [earlier Fano proof](../fano/FANO_PROOF.md) |

Each subdirectory contains a manifest and its own reproduction instructions. Local filesystem prefixes in negative-control receipts are normalized to filenames where needed; manifests reflect the deposited receipts. The original reviewed archives (SHA-256) are `662e136d178a119901ba19bea1d302bf2ab82b925957bf21b67faf14059e0b03`, `b57022c91534e02cdaa482863aece9b4c84d32dee7892f76340faa35359518a8` and `2ecdc7e1d18f5fce46ea66444cce4954a4a745ba589eb8cd4b8b5b26a8d64dc5`, respectively. No other profiles, whole m=79 keys, or general one-sided cut theorem are claimed.
