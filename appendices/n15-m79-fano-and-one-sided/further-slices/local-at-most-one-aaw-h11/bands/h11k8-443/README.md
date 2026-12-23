# Pure m79: h11/k8, profile 4430000, at most one AAW

In a 15-point linear space with thirteen triple lines and every other line a pair, suppose a **given** 7|8 cut has eleven AWW triples with row profile (4,4,3,0,0,0,0) and r=0 or 1 AAW. All compatible pure splits p+q=2−r and placements of the AAW are allowed. Then the lines have a proper 15-colouring. This is a direct literal finite certificate. It asserts neither existence of a cut nor any other row profile.

## Complete domain

Name A vertices 0–6 and W vertices 7–14. Locally use W labels 0–7 in the normalizations. A mark is the W pair of an AWW triple. Marks in a row are disjoint, all eleven marks distinct. The first two rows are edge-disjoint W perfect matchings, whose union has alternating cycles and therefore is either C8 or C4+C4. Relabel W to the corresponding fixed ordered template pair, preserving their row identities. The third row is any matching of three previously unused W edges. Quotient by the W subgroup fixing the two ordered quad rows and then by the successive stabilizers of the third row and any pure W pack. A pure W pack uses distinct pair projections, none a mark. At r=1 also range over the contact's orbits under the remaining stabilizer. All these relabellings preserve the ordered A rows and preserve any A labels.

The possible A endpoints of an AAW are exactly the rows not having a mark through its contact: no quad can appear, the triple row can appear only if the contact is outside its support, and the vacant rows are always eligible. For each W case choose an unordered pair of such rows when r=1, quotienting only by permutations of the four vacant A vertices. Choose the pure-A packs under the stabilizer of this pair (all vacant permutations if r=0). Pure-A triples own distinct pairs; no pure-A triple can own the AAW's projection. These together with the W-side restrictions characterize pair linearity: the only possible mixed intersections of size two have already been excluded by the row disjointness, mark distinctness and the AAW restrictions. Include every split p+q=2−r. In particular, relabelling moves triples and all genuinely unowned pairs together, and finding one colouring per case is sufficient.

`domain.py` uses sequential stabilizers. `verify.py` rebuilds the exact normalized domain independently: it represents edges and triples as masks, minimizes each W pure pack/contact pair jointly under the mark stabilizer, and minimizes each A projected-pair/pure pack jointly under all vacant permutations. It checks that every normalized case is present exactly once. Counts by `(r,p,q)`:

| r | p | q | Cases |
|---|---|---|---:|
| 0 | 0 | 2 | 639 |
| 0 | 1 | 1 | 1,816 |
| 0 | 2 | 0 | 1,406 |
| 1 | 0 | 1 | 2,267 |
| 1 | 1 | 0 | 3,522 |
| | | **Total** | **9,650** |

## Literal colourings

Each line in `W443-colours.txt` gives 13 ascending decimal triple masks followed by a 79-character colour string. Its order is the 13 stated triples, followed by all pairs not owned by a triple, in lexicographic endpoint order. Characters `0`–`e` represent fifteen colours. The verifier reconstructs the complete line list, checks 39 owned pairs (there are 13 triples), and checks every colour incidence at all fifteen vertices. No result depends on properties of the search algorithm: `colour.cpp` is a deterministic seeded producer, and only the independent verification of its literal output establishes the conclusion. Unlike the preceding bands' 8+2+5 decomposition, this profile uses full 15-colour witnesses, so it does not require any claimed reserve or Hall matching for a 2+3 deferral.

`sh replay.sh --fresh` checks the file manifest, verifies the literal domain and every colouring with Python assertions active, and rebuilds the ordered witness bytes with a C++17 compiler. No external package is required.
