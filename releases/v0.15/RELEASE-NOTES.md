# Erdős Problem #19: version 0.15

22 December 2026. Nicolás Iglesias García, ORCID [0009-0004-0815-436X](https://orcid.org/0009-0004-0815-436X).

This is a release of partial results on 15-point line colouring. It does not solve Erdős Problem #19 or establish the general order-15 case.

## What this version adds

- A single corollary covers every 15-point space containing both a sextet and a quintet. The intersecting-anchor branch is computer-assisted; the other branches are stated separately.
- The third, triple-concurrent root completes the exact maximum-five, four-quintet theorem. Combined with the previously established branches, every 15-point space with at least four quintets is covered.
- The whole single-intersection root for three quintets is covered by its written proof. The path proof and its constituent rationales are indexed together. The distinct-intersection triangle remains open in general.
- The written disjoint-quintet proof at 22–25 transversal triples completes the no-lift range 0–25. This does not cover intersecting quintets or the open lower ranges with lifted lines.
- The pure-core arguments establish the common pairing for 17–26 triples and a direct proof for 21–26. The temporary research and verification gaps in other slices are itemized below; they are not evidence for a mixed-core result.

## Reading and verification

The PDF, TeX source, evidence ZIP and `MANIFEST.json` use identical bytes across the repository and deposit. The manifest lists each file's SHA-256 and scope. Its claim index distinguishes a full proof, finite coverage, and a bounded replay. The evidence ZIP also has an internal SHA-256 index for its individual files. For each portable source directory, read its README before running scripts and preserve the frozen receipts. The manuscript builds with a TeX Live installation including `pgf`, `xcolor` and `lmodern`: `pdflatex -no-shell-escape -halt-on-error Erdos-Problem-19-v0.15.tex` twice.

The mask-528 triangle evidence covers just the named T=2, e=7 band with at least two non-J exterior lines. It reconciles 42 exact leaves: 267,644,479 gross and 267,628,410 after removing 111 and 15,958 overlapping profiles. All leaves were independently replayed historically, but four independent even-tranche original receipt files were not recovered. The source, sealed exact inputs, all eight producer tranches and the surviving independent receipts are included. The new smoke run rebuilt both source variants, checked admission of all 42 inputs and positively replayed two leaves (6,731 profiles). It did not repeat any full tranche.

The 117 omitted register keys are an exact crosswalk, not new proof credit. The independently checked public base and overlays are preserved. The original workbook is not redistributed, so replay of that bridge requires the separately pinned workbook. The crosswalk makes no claim about an unverified later registry revision.

## Open work and evidence limits

- This version does not supply standalone public proof and replay files for every historical branch of the pure-front or mixed-slice theorems. The manuscript and accompanying evidence inventory identify which exact notes or inputs are missing. Hash-only historical references are identification, not download or reproducibility claims.
- For the 12-triple finite branches, the supplied checks cover the specified nonperfect, isolated, and Fano domains. The perfect-matching construction is not part of this frozen snapshot.
- The exact two-secant-sextet alternative is written out. Some path and disjoint-quintet constituent constructions are in the appendix companion rather than typeset in the main PDF. Most proof controls are checks of fixtures, not censuses.
- The public sextet–quintet recipe regenerates 918 logical members. It is not a claim to have recovered the old stand-alone verify-only certificate ZIP.
