from itertools import combinations
from math import comb

# Exhaust all labelled 15-cell subsets of a 5x5 grid, directly by chosen cells.
low = high = 0
for cells in combinations(range(25), 15):
    rows = [0] * 5
    cols = [0] * 5
    for cell in cells:
        rows[cell // 5] += 1
        cols[cell % 5] += 1
    if min(rows + cols) >= 2:
        low += 1
    else:
        high += 1
assert low + high == comb(25, 15) == 3268760
assert (low, high) == (1477840, 1790920)

# Independently enumerate compatible torso line sets on W={0,...,4}.
lines = [frozenset(x) for x in combinations(range(5), 3)] + [frozenset(x) for x in combinations(range(5), 4)]
compatible_pairs = [(a, b) for a, b in combinations(lines, 2) if len(a & b) <= 1]
compatible_triples = [(a, b, c) for a, b, c in combinations(lines, 3)
                      if len(a & b) <= 1 and len(a & c) <= 1 and len(b & c) <= 1]
assert len(lines) == 15
assert len(compatible_pairs) == 15
assert len(compatible_triples) == 0
assert 1 + len(lines) + len(compatible_pairs) == 31
print({'labelled_supports_total': low + high, 'low_degree_ge_2': low,
       'high_some_degree_le_1': high, 'torso_lines': len(lines),
       'compatible_two_line_torsos': len(compatible_pairs),
       'compatible_three_line_torsos': len(compatible_triples),
       'total_torsos': 1 + len(lines) + len(compatible_pairs)})
