from itertools import combinations
from math import comb

# Exhaust all labelled 13-cell subsets of a 5x5 grid directly.
low = high = 0
for cells in combinations(range(25), 13):
    rows = [0] * 5
    cols = [0] * 5
    for cell in cells:
        rows[cell // 5] += 1
        cols[cell % 5] += 1
    if min(rows + cols) >= 2:
        low += 1
    else:
        high += 1
assert low + high == comb(25, 13) == 5200300
assert (low, high) == (702800, 4497500)

# Enumerate compatible W-line sets on five points, with pair intersections <= 1.
lines = [frozenset(x) for x in combinations(range(5), 3)] + [frozenset(x) for x in combinations(range(5), 4)]
compatible_pairs = [(a, b) for a, b in combinations(lines, 2) if len(a & b) <= 1]
compatible_triples = [(a, b, c) for a, b, c in combinations(lines, 3)
                      if len(a & b) <= 1 and len(a & c) <= 1 and len(b & c) <= 1]
assert len(lines) == 15 and len(compatible_pairs) == 15 and not compatible_triples
assert 1 + len(lines) + len(compatible_pairs) == 31
print({'labelled_supports_total': low + high, 'low_degree_ge_2': low,
       'high_some_degree_le_1': high, 'torso_lines': len(lines),
       'compatible_two_line_torsos': len(compatible_pairs),
       'compatible_three_line_torsos': len(compatible_triples),
       'total_torsos': 1 + len(lines) + len(compatible_pairs)})
