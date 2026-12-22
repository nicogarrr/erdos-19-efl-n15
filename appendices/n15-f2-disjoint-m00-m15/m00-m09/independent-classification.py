from itertools import combinations
from math import comb

rows = []
for m in range(10):
    low = high = 0
    for cells in combinations(range(25), m):
        r = [0] * 5
        c = [0] * 5
        for z in cells:
            r[z // 5] += 1
            c[z % 5] += 1
        if min(r + c) >= 2:
            low += 1
        else:
            high += 1
    assert low == 0, (m, low)
    assert high == comb(25, m), (m, high, comb(25, m))
    rows.append({'m': m, 'low_labelled_supports': low, 'high_labelled_supports': high})

# At m=0, there is exactly one support: the empty subset, with zero centers.
assert rows[0] == {'m': 0, 'low_labelled_supports': 0, 'high_labelled_supports': 1}
print({'bands': rows, 'low_total': sum(x['low_labelled_supports'] for x in rows),
       'high_total': sum(x['high_labelled_supports'] for x in rows)})
