# Independent audit: Erdős Problem #19, F3 triangle, T ≤ 4 and e = 5

Author: **Nicolás Iglesias García** ([contact](mailto:nicoiglesiasgarcia10@gmail.com)).

This verifies the order-15 distinct-intersection triangle with exactly three quintets, no longer line, at most four private triples, exactly five exterior triples or quadruples, and at least two exterior lines outside the J triples. Exactly 89,016,614 marked profiles on 17 private cores passed literal 15-colouring checks. The full independent replay matches 66 colour intervals and 66 count intervals. A total of 1,108 heuristic attempts were discarded before successful witnesses; none of the checked profiles lacked a witness. The independent Burnside comparison covers all 68 cells by private core and non-J count (2, 3, 4 or 5).

The reproduction ZIP preserves the original candidate byte for byte and the independent replay totals and hash manifest. All 268 manifest entries for fresh stdout/stderr match the hashes of the corresponding original files in the candidate; the replay totals match both producer totals tables. To inspect, unpack `candidate.zip`, compare the receipt hashes, then use the commands in its README for a fresh execution with assertions enabled. The candidate's private/pre-audit wording describes the original handoff; the present record supersedes that status without changing its bytes. The candidate's base revision is `baf162c35a49e1f8c1e0c1a01501a078500a5ee2`.

The earlier cut covers the disjoint complement at e = 5: 6,942 profiles with no non-J line and 367,061 with one; those were not coloured again here. With the earlier cuts, the combined result covers e ≤ 5 for T ≤ 4. Neither this band nor the counts say anything about e ≥ 6, other anchor geometries, or the full conjecture.
