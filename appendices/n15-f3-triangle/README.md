# Erdős Problem #19: partial F3 triangle results

Author: **Nicolás Iglesias García** ([contact](mailto:nicoiglesiasgarcia10@gmail.com)).

The [proof](at-most-three-proof.md) covers every order-15 linear space with exactly three quintets whose pairwise intersections are three distinct points, no longer line, and at most three further triples or quadruples. It proves a proper line colouring with at most 15 colours. It does not cover four or more additional long lines, any sextet (V6), or Problem #19 as a whole. The [distinct-secant path](../n15-f3-path/README.md) is separate.

The finite check is part of the proof, not a sample. It enumerates all marked incidence profiles of the stated sizes and verifies a colouring for each via nine reflection templates. The counts by number of additional lines are 1, 11, 118 and 1,749, respectively. They count marked profiles, not unmarked spaces up to isomorphism. Run `sha256sum -c SHA256SUMS` and `python3 at-most-three-control.py` and compare with the [receipt](at-most-three-receipt.txt).

An [independent Burnside count](at-most-three-independent-burnside.py) checks the enumeration domain. It averages fixed compatible sets from 373 legal marked lines over the full 7,776-element stabilizer of the three quintets, without using the original canonical fingerprints or reflection templates. Its [receipt](at-most-three-independent-burnside-receipt.txt) agrees with every count and size subdivision. This checks the domain; the original control checks the individual colourings.

## Exactly four additional long lines

A [second proof](erdos19-n15-F3-triangle-four-proof.md) covers the same anchor triangle with exactly four additional triples or quadruples. The [C++17 verifier](erdos19-n15-F3-triangle-four-control.cpp) uses 37 fixed reflection templates and checks a literal colouring on all 105 pairs for every one of 29,156 marked profiles, with zero uncovered. The [independent Burnside count](erdos19-F3-triangle-four-independent-burnside.py) matches its counts by number of quadruples: 5,760 / 12,322 / 8,520 / 2,336 / 218. Both exact run outputs are preserved ([colouring](erdos19-n15-F3-triangle-four-receipt.txt), [orbit counts](erdos19-F3-triangle-four-independent-burnside-receipt.txt)). The two proofs together cover 0 through 4 additional long lines; at least 5 remain outside them, and V6 is unchanged.

## At most two exterior long lines, with any private core

A [third proof](erdos19-n15-F3-triangle-at-most-two-exterior-proof.md) covers every configuration with at most two additional long lines meeting the three points outside the quintets. It allows all private cores, from zero to nine triples disjoint from those points. The [verifier](erdos19-n15-F3-triangle-at-most-two-exterior-control.py) derives representative cores and exterior markings, checks coverage of its [witness table](erdos19-n15-F3-triangle-at-most-two-exterior-witness.tsv), and validates all 105 pairs in each of 30,319 colourings. The [receipt](erdos19-n15-F3-triangle-at-most-two-exterior-receipt.txt) gives 39, 1,090 and 29,190 cases for zero, one and two exterior long lines.

Write `T` for the number of private triples and `e` for the number of exterior long lines. This cut and the preceding two cover the union of `e <= 2` and `T + e <= 4`; their overlap is not counted twice as new coverage. Configurations not covered by these cuts have `e >= 3` and `T + e >= 5`. Nothing here changes V6.

The [independent joint Burnside calculation](erdos19-F3-triangle-two-exterior-independent-burnside.py) averages fixed compatible configurations over the full stabilizer. It does not use the colouring table or canonical representatives. Its [receipt](erdos19-F3-triangle-two-exterior-independent-burnside-receipt.txt) matches all 30 cells indexed by private triples and exterior marks; the literal colouring checker remains separate.

## Exactly three exterior long lines, with any private core

The [proof](erdos19-n15-F3-triangle-three-exterior-proof.md) and [C++17 verifier](erdos19-n15-F3-triangle-three-exterior-control.cpp) extend the exterior bound to three. The verifier checks all 105 pairs and all incident colours in a literal colouring for each of 684,481 representatives. The deterministic construction needed a second attempt for 26 of them and left none without a witness. The [run receipt](erdos19-n15-F3-triangle-three-exterior-receipt.txt) preserves the exact results. The [independent Burnside calculation](erdos19-F3-triangle-three-exterior-independent-burnside.py) matches the domain counts for every private triple count ([receipt](erdos19-F3-triangle-three-exterior-independent-burnside-receipt.txt)); it does not certify the colourings.

The union of these cuts is now `e <= 3` or `T + e <= 4`. The remaining triangle cases have both `e >= 4` and `T + e >= 5`; in particular `e = 4, T = 0` is already covered. V6 is unchanged.

## Eight or nine private triples, with any exterior family

The [proof](erdos19-n15-F3-triangle-eight-nine-private-proof.md) and [C++17 verifier](erdos19-n15-F3-triangle-eight-nine-private-control.cpp) cover both private cores at sizes eight and nine, with no separate cap on exterior long lines. The verifier classifies and checks 1,834,288 and 21,578 profiles respectively. All have literal 15-colour witnesses; just one needed a second construction attempt. The [receipt](erdos19-n15-F3-triangle-eight-nine-private-receipt.txt) gives the subtotals by exterior line count, and the [independent Burnside verifier](erdos19-F3-triangle-dense-independent-burnside.py) reproduces every exterior-count band for both private cores ([receipt](erdos19-F3-triangle-dense-independent-burnside-receipt.txt)) without the original staged canonical minima.

Across the proofs here the remaining triangle cases have `T <= 7`, `e >= 4`, and `T + e >= 5`. V6 is unchanged.

## Exactly four exterior long lines, with any private core

The [proof](erdos19-n15-F3-triangle-four-exterior-proof.md) and [C++17 verifier](erdos19-n15-F3-triangle-four-exterior-control.cpp) cover precisely four exterior marks, with any private core. The audited exact replay checked 11,328,629 full colourings with 124 second attempts and none without a witness. The verifier checks all 105 pairs and colours incident at each point. The [receipt](erdos19-n15-F3-triangle-four-exterior-receipt.txt) reports the interval replay over all 39 private representatives; the [independent Burnside verifier](erdos19-F3-triangle-independent-exterior4-burnside.cpp) reproduces every private-count cell and the full total ([receipt](erdos19-F3-triangle-independent-exterior4-burnside-receipt.txt)) without the original representative and transporter code.

The triangle cases outside the union are now exactly `T <= 7` and `e >= 5` within the stated geometry. V6 and the rest of Problem #19 are unchanged.

## At most one exterior long line other than a J triple

A J triple consists of a quintet intersection, a private point of the opposite quintet, and a point outside all three quintets. The [proof](erdos19-n15-F3-triangle-at-most-one-non-J-proof.md) and [C++17 verifier](erdos19-n15-F3-triangle-at-most-one-non-J-control.cpp) cover at most one exterior long line outside this family, without a cap on private triples or total exterior long lines. They use three compatible partial matchings for the J triples after fixing a private core and the possible exception. The [exact replay](erdos19-n15-F3-triangle-at-most-one-non-J-receipt.txt) validates 64,201 profiles with no exception and 4,123,994 with one, with 54 rejected attempts before verified success. An [independent Burnside calculation](erdos19-F3-triangle-independent-nonJ1-burnside.py) reproduces every one of the 20 cells ([receipt](erdos19-F3-triangle-independent-nonJ1-burnside-receipt.txt)). This checks the domain independently of the colour verifier.

Before the next cut, the triangle cases outside the union have `T <= 7`, `e >= 5`, and at least two exterior long lines outside the J triples.


## Exactly seven private triples, with five, six or at least twelve exterior long lines

The [proof](erdos19-n15-F3-triangle-seven-private-bands-proof.md), [C++17 verifier](erdos19-n15-F3-triangle-seven-private-bands-control.cpp) and [exact receipt](erdos19-n15-F3-triangle-seven-private-bands-receipt.txt) cover `T = 7` with `e = 5`, `e = 6`, or `e >= 12`. The four private core representatives give 9,418,506 checked colourings and 16 rejected attempts before success. Each colouring is checked against all 105 pairs and all incidences. The [independent Burnside counter](erdos19-F3-triangle-T7-independent-burnside.py) and [receipt](erdos19-F3-triangle-T7-independent-burnside-receipt.txt) count all exterior bands at `T = 7`, and agree in every band and private core that has a colour check here. A count by itself is not a colouring result.

## The seven-private core with mask 2656529, all exterior families

The [proof](erdos19-n15-F3-triangle-seven-2656529-proof.md) and [C++17 verifier](erdos19-n15-F3-triangle-seven-2656529-control.cpp) cover every exterior family for this one core. Six disjoint half-open intervals exhaust all 227 first-layer representatives. The independently replayed interval results agree with every band of the [receipt](erdos19-n15-F3-triangle-seven-2656529-receipt.txt), for 14,805,534 checked colourings with six discarded attempts. The final monolithic PASS line was not independently replayed. All counts also agree with the independent Burnside table above. The `e = 7` through `11` bands account for 13,338,787 of these profiles before removing any overlap with the earlier J-triple cut; this is not a net-new total.

## The seven-private core with mask 305418, exterior bands seven to eleven

A [separate verified package](t7-305418/README.md) covers this core in the previously untreated exterior bands.

## Exactly six private triples and five exterior long lines

The [independent audit](erdos19-F3-triangle-T6-e5-audit.md) and [sealed reproduction package](erdos19-F3-triangle-T6-e5-independent-audit.zip) cover this exact slice across seven private cores. All 14 intervals match, with 5,273 first-layer rows, 7,661,542 literal colourings, and 48 discarded attempts before success. Independent Burnside counting agrees for all seven cores. Of these marked profiles, 127,296 have at most one exterior long line outside the J triples and are already covered. The other 7,534,246 belong to this slice and were outside that earlier cut. These are marked orbit counts, not a global census.

## Seven private triples: exterior bands seven through eleven

The [four-core reconciliation](t7-band-union/README.md) covers all four private masks in each band `7 <= e <= 11`. It links the individual audits, compares all 20 cells against Burnside, and accounts for 88,707,560 checked colourings, 73,037 overlaps with the earlier J cut, and 88,634,523 marked profiles outside that cut. Together with the earlier exterior bands this completes `T = 7`; the reconciliation itself adds no claim in the other bands.

## Exactly six private triples and six exterior long lines

The [independent audit](erdos19-F3-triangle-T6-e6-audit.md) and [sealed reproduction package](erdos19-F3-triangle-T6-e6-independent-audit.zip) cover exactly this slice across seven private cores. With assertions enabled, all 20 intervals match all 5,273 first-layer rows, with 39,658,788 literal colourings and 104 discarded attempts before success. Independent Burnside counting agrees for all seven cores. Of these marked profiles, 200,824 belong to the earlier cut allowing at most one exterior non-J line, leaving 39,457,964 with at least two non-J lines. This slice is disjoint from `e = 5`; it does not certify `e >= 7`, `T <= 5`, V6 or the full conjecture.

## Six private triples: the high bands on core 2656416

The [independent audit](erdos19-F3-triangle-T6-2656416-high-audit.md) and [sealed package](erdos19-F3-triangle-T6-2656416-high-independent-audit.zip) check the bands `7 <= e <= 19` for this one core. The 18 replay intervals cover all 130 first-layer rows and 45,586,649 verified colourings, with four discarded attempts. A separate count and an independent Burnside count agree band by band. Of the marked profiles, 4,695 belong to the earlier cut with at most one non-J line, leaving 45,581,954 outside that cut. At most 19 exterior long lines are possible here: anchors and private triples use 48 of the 105 pairs, and each exterior long line uses at least three of the remaining 57. Combined with the previous exterior bands this completes core 2656416, not all of `T = 6`.

## Exactly five private triples and five exterior long lines

The [independent audit](erdos19-F3-triangle-T5-e5-audit.md) and [sealed reproduction package](erdos19-F3-triangle-T5-e5-independent-audit.zip) cover precisely this slice across nine private cores. All 148 colour intervals and 18 count-only intervals matched, covering 10,427 first-layer rows and 25,548,310 literal colourings with 148 discarded attempts. Independent Burnside counts agree on the nine cores. Of these marked profiles, 240,613 are in the earlier cut with at most one exterior non-J line; the other 25,307,697 are outside it. No additional `T=5` exterior band is verified by this audit.

## Six private triples: the high bands on core 43169

The [independent audit](erdos19-F3-triangle-T6-43169-high-audit.md) and [sealed package](erdos19-F3-triangle-T6-43169-high-independent-audit.zip) cover this core for `e >= 7`. The 24 disjoint replay intervals cover all 311 first-layer rows, with 61,615,357 literal colourings and eight discarded attempts. The separate domain count and independent Burnside count with stabilizer order 72 agree in every band; the domains of bands 17 through 19 are empty. The remainder after excluding the 13,582 marked profiles already in the earlier cut with at most one non-J line is 61,601,775. Together with previous exterior bands this completes only core 43169. Core 2656416 has its own separate result above.

## Six private triples: the high bands on core 2656528

The [independent audit](erdos19-F3-triangle-T6-2656528-high-audit.md) and [sealed package](erdos19-F3-triangle-T6-2656528-high-independent-audit.zip) cover `e >= 7` on this core. The 39 disjoint replay intervals cover all 301 first-layer rows, with 121,556,579 checked colourings and 19 discarded attempts. Separate count and independent Burnside replays agree. Of these, 12,818 are in the earlier cut with at most one exterior non-J line, leaving 121,543,761 outside that cut. Together with `e <= 6`, this completes core 2656528 only.

## Exactly five private triples and six exterior long lines

The [independent audit](erdos19-F3-triangle-T5-e6-audit.md) and [sealed reproduction package](erdos19-F3-triangle-T5-e6-independent-audit.zip) cover all nine private cores in this band. All 381 replay intervals match, with 10,427 first-layer rows, 155,844,504 checked colourings, and 327 discarded attempts before success. Independent Burnside counting agrees on all nine cores. Of these marked profiles, 382,631 are already in the earlier cut with at most one exterior non-J line, leaving 155,461,873 outside that cut. This covers `e = 6`; it does not cover `e >= 7` at `T = 5`.

## At most four private triples and five exterior long lines

The [independent audit](erdos19-F3-triangle-Tle4-e5-audit.md) and [reproduction package](erdos19-F3-triangle-Tle4-e5-independent-audit.zip) check 89,016,614 literal colourings on the 17 private cores with `T <= 4`, `e = 5` and at least two non-J exterior lines. All 66 colour intervals and 66 count intervals match, and independent Burnside agrees in all 68 target cells. The omitted zero and one non-J classes were already covered. Combined with the earlier bands this covers `e <= 5` at `T <= 4`, not the higher bands.

## Six private triples: exterior band seven on core 272650

The [independent audit](erdos19-F3-triangle-T6-272650-e7-audit.md) and [sealed package](erdos19-F3-triangle-T6-272650-e7-independent-audit.zip) cover exactly `e = 7` on this core. Five windows and 22 disjoint replay intervals cover all 1,319 first-layer rows and check 37,550,129 literal colourings. Burnside agrees on every row. Of these marked profiles, 48,882 lie in the earlier cut with at most one non-J line, so 37,501,247 are outside that cut. This does not check `e >= 8` on 272650.

At the earlier e=7 cut, the remaining distinct-intersection triangle cases have at least two exterior long lines outside the J triples, and one of the following:

- `T = 6`, `e >= 7`, on the three remaining cores 267348, 272482 and 305312, or `e >= 8` on core 272650;
- `T = 5`, `e >= 7`;
- `T <= 4`, `e >= 6`.

V6 is unchanged, and this does not settle Problem #19.

## Further independently checked bands

- [F3 triangle, T=6, core 272482, exactly seven exterior long lines](erdos19-F3-triangle-T6-272482-e7.md).
- [F3 triangle, T=6, core 267348, all exterior bands from seven](erdos19-F3-triangle-T6-267348-high.md).
- [F3 triangle, T=6, core 305312, exactly seven exterior long lines](erdos19-F3-triangle-T6-305312-e7.md).
- [F3 triangle, T=5, exactly seven exterior long lines](erdos19-F3-triangle-T5-e7.md).
- [F3 triangle, at most four private triples, exactly six exterior long lines](erdos19-F3-triangle-Tle4-e6.md).
- [F3 triangle, T=6, core 272650, exactly eight exterior long lines](erdos19-F3-triangle-T6-272650-e8.md).

- [T=6, core 272482, exactly eight exterior long lines](erdos19-F3-triangle-T6-272482-e8.md).
- [T=6, core 305312, exactly eight exterior long lines](erdos19-F3-triangle-T6-305312-e8.md).
- [T=6, core 272650, exactly nine exterior long lines](erdos19-F3-triangle-T6-272650-e9.md), with 121,911,480 marked profiles outside the earlier non-J cut. This post-v0.11 delta leaves `e >= 10` open for this core.
- [T=5, all nine private cores, exactly eight exterior long lines](erdos19-F3-triangle-T5-e8.md), with 1,676,448,414 marked profiles outside the earlier non-J cut. The `T=5` frontier starts at `e >= 9`.
- [T=5, core 344336, exactly nine exterior long lines](erdos19-F3-triangle-T5-344336-e9.md): this core only, 36,388,805 marked profiles outside the prior non-J cut.
- [T=4 exactly, all eight private cores, exactly seven exterior long lines](erdos19-F3-triangle-T4-e7.md): 1,325,117,194 marked profiles outside the prior non-J cut. This delta does not cover T<4.
