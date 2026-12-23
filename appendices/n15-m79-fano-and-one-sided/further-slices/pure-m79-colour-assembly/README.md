# Conditional Lean assembly for the pure 79-line case

A pack on 15 points has 13 pair-linear triples. `Pack.complete` adds every unowned pair as a two-point line. `Pack.exists_weak_cut_and_colour` combines the existing universal numerical weak-cut theorem with **explicit hypotheses** for local 15-colourability. Its conclusion is `∃ c, P.r c ≤ 2 ∧ EFLF3.Colourable15 P.complete`. This does not prove unconditional colourability of the 79-line spaces or settle Erdős #19.

`Pack.r2_classify` proves that any given cut with exactly two AAW triples falls in one of 23 recorded local bands or one of 108 explicit residual cells. It proves that each A row contains at most four AWW triples, checks the arithmetic partition in the kernel, and uses pair-linearity for the three possible AAW intersection types. All cases with at least eight AWW triples are routed to recorded bands; so are h7/k0 and h7/k1. The residual table distinguishes 55 indices for which examples were checked and 53 arithmetic indices with no checked example in that matrix. An example does not prove colourability of its cell, and the absence of an example does not prove impossibility. The table lists predicates, not colouring witnesses.

The hypotheses for a recorded band specify the given cut, row profile, pure split, and admissible intersection types. A replay outside Lean is not a Lean proof of a local hypothesis. The alternative `Pack.exists_weak_cut_and_colour_of_coverage` avoids residual obligations if one supplies both the registered local proofs and an independent proof that every pack has a registered cut. Neither numerical cut existence nor sample data proves that cover.

`R2-PUBLIC-SOURCES.json` lists byte-checked public pins where available. No link is recorded for an empty entry. The inventory and corpus are not required for the Lean build; the exact arithmetic table used by the proof is `ColourMatrixV3.lean`.

## Rebuild with Lean 4.37.1

From this directory, assemble a temporary project by copying the pinned universal weak-cut sources from the adjacent appendix and overlaying these modules:

```sh
project=$(mktemp -d)
cp -R lean/. "$project/"
cp ../universal-weak-cut/lean/EFLF3/WeakCut/*.lean "$project/EFLF3/WeakCut/"
cd "$project"
lake exe cache get EFLF3.WeakCut.ColourAssembly
lake --wfail build +EFLF3.WeakCut.ColourAssembly
lake env lean checks/ColourAssemblyAxioms.lean
```

The theorem audit reports only `propext`, `Classical.choice` and `Quot.sound`; the count of residual indices has no axioms. Neither assembly module uses `sorry` or `native_decide`.
