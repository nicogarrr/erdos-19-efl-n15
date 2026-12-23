# Lean assembly: pure 79-line cuts and exact one-quintet profiles

This review package keeps the existing pure 79-line model, the 23 r=2 bands and the 108 r=2 residual cells. It adds two complete r=1 bands and ten exact F1 profiles. Colouring is conditional on explicit Lean proof inputs. No external replay is imported as an axiom, and there is no claim that either world covers every 15-point space.

## One reverse crossing, at a given cut

`R1Band` is an index separate from the r=2 table and the earlier r=0/1 review candidates. Each constructor carries h, k, p+q, all allowed (p,q), the number of empty AWW rows, and full seven-entry row multisets. `R1Band.Closure` gives one proof slot per full band; adding a band extends its index and data without changing the assembler. `Pack.r1_h7_registered` proves that an actual cut with r=1, h=7 and k≤1 goes to a registered band, not the residual.

| Band | Row multiset | Empty rows | Pure splits |
| --- | --- | ---: | --- |
| h7/k0 | 1111111 | 0 | all six with p+q=5 |
| h7/k1 | 2111110 | 1 | all six with p+q=5 |

The [both-endpoints bridge](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/eed82e896c2c0af818f87dad734a4380bf47cb6c/appendices/n15-m79-one-aaw/two-touched-endpoints/README.md) covers h7/k0 because every A row is hit. For h7/k1, both A endpoints hit is covered by the bridge; the separate kit for exactly one endpoint hit covers the remaining case, because there is only one empty AWW row. The e=1 kit SHA-256 is `7ac8c6d1c8528f3b23ba54060f4937f82a05ff75ec90bf46cb8280b4b494504a`. These component conditions are not premises of the full bands in Lean. No assertion about r=1 outside these two newly registered bands is made here.

## One quintet and exactly two complete rows

`OneQuintet.Anchor` requires a line Q of size five and all other lines to have size at most four. At each point of Q the row counts other lines of size at least three through that point, including both triples and quadruples. Q itself is not counted. The profile is a multiset, so it is independent of labels. There is no extra restriction on long lines disjoint from Q. The two entries equal to five are full rows at the same quintet, not two additional quintets.

The ten keys are `55444`, `55443`, `55442`, `55433`, `55432`, `55422`, `55333`, `55332`, `55322` and `55222`. `twoComplete_classify` proves these are exactly the possibilities accepted by the canonical form `5,5,x,y,z` with `4 ≥ x ≥ y ≥ z ≥ 2`. No other profile, singleton row or third complete row is covered. `F1Profile.Closure` gives one hypothesis per key; `colour_of_twoComplete` applies the selected one to the given linear space. `colour_in_two_worlds` combines this conditional result with the existing weak-cut assembly while leaving their proof inputs independent.

## Two STS(9) obstructions to registered-cut coverage

The old universal premise `RegisteredCutCoverage` is false. The two completions of the displayed STS(9), with one pendant or one disjoint triple, each have 6,435 cuts of size 7, including 405 weak cuts, and no registered cut. This is not a counterexample to weak-cut existence or to 15-colourability. The Python replay rejects every cut even under a conservative necessary condition derived from the Lean registry: for r=0, k is at most 2, or is 3 and capped, or is 4; for r=1, the conditions are capped h≤5, h=7 with k≤1, or h≥8 with k=3; for r=2, h≥7. Greater r is never registered. The exact weak signatures and the two line-colouring certificates are in `corpus/sts9-obstructions.jsonl`.

`STS9Shape.colour_template` proves the colourings directly in Lean from the fifteen displayed disjoint classes, checked against each full 79-line completion. `Pack.colour_of_relabel` transports a colouring through an arbitrary point permutation; `Pack.colour_of_STS9Rescued` applies this to both templates. The rescue requires a relabeling to a template, not a previously registered cut, and does not claim a general theorem about an entire cut signature. `Pack.exists_weak_cut_and_colour_of_route` requires a route for the given pack: a registered cut or a template relabeling. It replaces the old universal-premise wrapper. It does not assert that this two-route union covers all packs. The conditional route through all residual closures remains unchanged.

## Rebuild with Lean 4.37.1

`R2-PUBLIC-SOURCES.json` keeps the byte-checked public pins for the historical r=2 inventory. Its 55 witness labels and 53 labels then without a witness are frozen metadata, not a count of what is known today. A witness proves occurrence, not a closure; a missing witness does not prove impossibility.

From this directory, copy the universal weak-cut sources from the adjacent appendix and build the overlay:

```sh
sha256sum -c SHA256SUMS
python corpus/check-sts9-obstructions.py
project=$(mktemp -d)
cp -R lean/. "$project/"
cp ../universal-weak-cut/lean/EFLF3/WeakCut/*.lean "$project/EFLF3/WeakCut/"
cd "$project"
lake exe cache get EFLF3.RegisteredColourAssembly
lake --wfail build +EFLF3.RegisteredColourAssembly
lake env lean checks/RegisteredAssemblyAxioms.lean
```

The Lean audit covers the conditional assembly, the two STS(9) colourings and their transport under point permutations. Non-coverage of the two templates is checked by the separate Python replay.
