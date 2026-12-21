# Erdős #19: six profiles on 13 points with 53 lines

This appendix gives an independent computational replication of six line-size profiles within the case of 53 lines on 13 points. It verifies a proper line colouring with 13 colours for every isomorphism class in these profiles. It does not certify the other three profiles, all 13-point spaces, or the full Erdős–Faber–Lovász conjecture.

| Sizes of lines of size at least three | Classes | Checked colourings |
| --- | ---: | ---: |
| 5, 4, 4, 3, 3, 3 | 2,726 | 2,726 |
| 6, 4, 3, 3, 3 | 215 | 215 |
| 5, 5, 4, 3 | 24 | 24 |
| 4, 4, 4, 4, 4 | 18 | 18 |
| 6, 5, 3 | 8 | 8 |
| 7, 4 | 2 | 2 |
| **Total** | **2,993** | **2,993** |

Each line of size `s` replaces `C(s,2)` pairs by one line. The listed profiles save 25 lines from the 78 point pairs and give 53 lines after completing the uncovered pairs. The two other complement profiles (193,998 and 188,444 classes) and the majority profile (16,546,837 classes) are outside this appendix.

## Coverage and checks

Three separate implementations agree on the exact canonical key sets at all 25 profile-prefix stages: C++ growth by admissible point subsets, Python growth by incidence-cell capacities, and an independent Python enumeration of occupied multi-line incidence cells without prefix growth. The key records the full membership histogram of all 13 points, including points on no long line, and minimizes over size-preserving permutations of the long lines. See the [coverage and key argument](incidence-key-proof.md).

Every final key has one full 53-line witness. The checks confirm that all 78 distinct pairs occur exactly once, each colour is in the range 0–12, and lines of the same colour are disjoint. No class was dropped by the 12-core check or a search cap. The separate verifier rejects a deliberate colour conflict. The optional Lean file checks the equivalence between equal aligned-incidence histograms and a membership-preserving point bijection, with forced short pairs. It does not formalize the orbit minimum, the census, or the colourings.

## Reproduce

From this directory with a C++17 compiler, Python 3 and GNU coreutils:

```sh
sha256sum -c SHA256SUMS
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra -Werror -pedantic efl13_m53_six_profiles.cpp -o "$scratch/six"
"$scratch/six" > "$scratch/literal.txt"
cmp "$scratch/literal.txt" efl13_m53_six_profiles_literal.txt
python3 efl13_m53_six_profiles_check.py "$scratch/literal.txt" > "$scratch/producer.txt"
cmp "$scratch/producer.txt" efl13_m53_six_profiles_verified.txt
python3 independent_audit.py "$scratch/literal.txt" > "$scratch/independent.txt"
cmp "$scratch/independent.txt" independent_receipt.txt
```

For the optional standalone formal check, `lean EFLIncidenceKey.lean` needs no Mathlib.

## Sources and credit

This is a narrow replication within the earlier 13-point claim in [Sarvesh Kapre's pinned archive](https://github.com/sarveshkapre/discoveries/tree/ab734e69f86c7f07f2a6d3963dc36871cec6a238/solves/efl-thirteen-points). We did not rerun that full census or colouring suite. The [pinned Veselovac/A001200 profile table](https://github.com/vepirson/A001200/blob/044ff72eb39bdb019c0e588d989d2f96706a05f0/results/line_size_types_n13.tsv) supplies the comparison counts, not the proof of coverage. No priority claim is made. AI tools assisted research, implementation and checking.
