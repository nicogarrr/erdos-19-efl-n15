# Pure m=79: nine one-sided crossings with two excess occurrences

Private candidate. This is the h=9 extension of the one-sided two-repeat cut. Assume a 15-point linear space has exactly 13 triples and no larger lines, and a partition A|W of sizes 7|8 such that every crossing triple contains one A point and two W points. Assume there are nine crossing triples and the excess over one per nonempty A row is two. Thus each A point has at least one crossing triple, with either two double rows or one triple row. In the triple-row case require that this A point also belongs to a pure A triple. Then the space is 15-line-colourable. No Fano or matching6 assumption; no whole-key claim.

## The W geometry and the special palette

Write q for the number of pure W triples. Then 0≤q≤4. The nine marks in W are distinct pairs not owned by the q pure triples. Use the temporary W space consisting of those triples and all unowned pairs. A W point is isolated from the marks if it lies in none of the nine pairs. There can be at most three such points, since nine distinct pairs need at least five vertices.

The finite W certificate gives, for each W topology and each valid repeated-row pattern, one of two alternatives. A pattern with a triple row records three mutually W-disjoint pairs; a pattern with two double rows records two disjoint index-pairs, each of which contains two W-disjoint marked pairs. Singleton rows require no extra labels in the certificate.

* **Base.** Nine-colour W with exactly one duplicated mark colour on two marked pairs from different A rows, all other mark colours distinct. The unique ninth colour unused on the marks is absent at every W point isolated from the marks. Call it special.
* **Repair.** Again use nine W colours, with exactly one duplicated mark colour between different A rows. Instead take as special a colour of a single mark belonging to a double row (not one of the merged marks), which is absent at every W point isolated from the marks.

A base witness may apply to multiple patterns. The 21 topologies where base witnesses do not cover every pattern require only patterns with two double rows; every uncovered such pattern has its own literal repair. The certificate does not assume the search's failure of the base proves impossibility.

## Alignment on A and cross absorption

In the base, temporarily colour A in eight colours, excluding special altogether. Use the five rooted A reserve lemmas from the two-repeat packet, bundled here with the independent verifier. The nine absence-slots are one at every row and two additional slots at the repeated row(s). Identify the two slots of the two marks sharing a colour; these correspond to distinct A rows and may be taken as their first slots. The A lemma requires a pure triple at a triple row, in accordance with the hypothesis. Assign the eight W mark hues to these slots; equality and difference conditions agree exactly.

In a repair, reserve special for its one lifted triple and exclude it from the A core's palette. Remove that lift from the slot demands. Its double row now has one ordinary demand and the other double row still has two. Use the A one-repeat merged reserve lemma, with root in or out of the merged pair as appropriate. That gives eight absence-slots with a single equality, matching the seven non-special W mark hues. Extend the bijection on assigned colours to the whole eight-colour palette. The special lift is legal at its A point because that colour was excluded from the A core; no other lift uses special.

Use these colours to restore all W marks as full lifted triples. The two copies of a merged colour meet neither in W (properness there) nor at A (chosen different rows). All other slots are proper by construction. Now absorb a genuine cross-pair at each W point isolated from the marks, using special each time and using different A endpoints. These pairs are genuine because no lift uses their W endpoints. There are at most three required A endpoints, and special is absent at all seven A points in the base, or all but one in a repair. These pairs form a matching and their W endpoints have special absent by certificate.

Every A vertex has at least one lift, which spends two W contacts, so residual pair-degree on that side is at most six. Every W point is either in a lift (one A contact spent) or has one absorbed cross-pair, so residual degree on W is also at most six. König's theorem gives six fresh colours for the bipartite residual. Nine plus six gives fifteen.

## Audit and reproduction

Build `h9_merge_nine.cpp` with `g++ -O3 -std=c++17`; its stdout is `h9_merge_nine_cert.tsv`, stderr is `h9_merge_nine_log.txt`. Then `python3 h9_repair.py > h9_repair_cert.tsv` reconstructs the repairs from those exact two files. The independent verifier never reads or relies on the producer log: it derives every uncovered pattern by checking the merged-colour witnesses, and requires exactly the appropriate repairs. It reconstructs the labelled q≤4 W domains and their orbits, and validates every colour use and the special colour at every isolated point. It validates the five A two-repeat reserve tables and the two A one-repeat merged tables, with rooted orbit coverage. W counts: 58,205 marked orbits, 232,736 base colourings, and 1,638 repairs for distinct row patterns. Twenty-one marked orbits use repairs; each may have more than one uncovered pattern. These are small auxiliary counts only.

Run without `-O`:

```sh
python3 verify_h9.py left_palette_merge2_0,0.tsv left_palette_merge2_2,2.tsv left_palette_merge2_0,1.tsv left_palette_merge2_0,2.tsv left_palette_merge2_2,3.tsv left_palette_merge_0.tsv left_palette_merge_2.tsv h9_merge_nine_cert.tsv h9_repair_cert.tsv
```

This does not cover three or more excess crossing occurrences, crossing triples of the opposite orientation, a triple row without a pure A triple, or spaces without any qualifying split.
