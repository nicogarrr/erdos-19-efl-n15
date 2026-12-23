#!/usr/bin/env python3
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

# A conservative necessary condition, not a second exact registry.
def eligible(r, h, k, capped):
    return (
        (r == 0 and (k in (0, 1, 2, 4) or k == 3 and capped))
        or (r == 1 and ((h <= 5 and capped) or (h == 7 and k <= 1) or (h >= 8 and k == 3)))
        or (r == 2 and h >= 7)
    )

records = [json.loads(line) for line in Path(__file__).with_name('sts9-obstructions.jsonl').read_text().splitlines()]
assert [record['id'] for record in records] == ['pendant', 'disjoint']
V = set(range(15))
S = {0, 3, 4, 5, 6, 7, 8, 9, 10}
for record, extra in zip(records, ({0, 1, 2}, {1, 2, 11}), strict=True):
    triples = list(map(frozenset, record['triples']))
    assert len(triples) == len(set(triples)) == 13 and all(len(T) == 3 and T <= V for T in triples)
    assert all(len(L & M) <= 1 for L, M in combinations(triples, 2))
    core = [T for T in triples if T <= S]
    assert len(core) == 12 and set(triples) - set(core) == {frozenset(extra)}
    assert Counter(p for T in core for p in combinations(sorted(T), 2)) == Counter(combinations(sorted(S), 2))
    pairs = {frozenset(p) for p in combinations(V, 2) if not any(set(p) <= T for T in triples)}
    lines = list(map(frozenset, record['lines']))
    assert len(lines) == len(set(lines)) == 79 and set(lines) == set(triples) | pairs
    colours = record['colours']
    assert all(type(hue) is int and 0 <= hue < 15 for hue in colours)
    usages = Counter((x, hue) for T, hue in zip(lines, colours, strict=True) for x in T)
    assert all(n == 1 for n in usages.values())
    signatures = Counter()
    total = 0
    for side in combinations(V, 7):
        total += 1
        A = set(side)
        by = [[T for T in triples if len(A & T) == j] for j in range(4)]
        q, h, r, p = map(len, by)
        if r > 2:
            continue
        rows = {a: sum(a in T for T in by[1]) for a in A}
        k = sum(max(0, count - 1) for count in rows.values())
        cap = all(rows[a] <= 2 + sum(a in T for T in by[3]) for a in A)
        touched = sum(rows[a] > 0 and any(a in T for T in by[2]) for a in A)
        assert not eligible(r, h, k, cap), (record['id'], side, r, h, k, cap)
        signatures[r, h, k, p, q, ''.join(map(str, sorted(rows.values(), reverse=True))), cap, touched] += 1
    assert signatures == Counter({tuple(sig): count for *sig, count in record['weak_signatures']})
    assert total == 6435 and sum(signatures.values()) == 405
    print(f"{record['id']}: {total} cuts, 405 weak, zero candidates, proper 15-colouring of 79 lines")
