from collections import Counter
from itertools import combinations
from pathlib import Path
import json

V = set(range(15))
A, B, C = (tuple(range(5)), tuple(range(5, 10)), tuple(range(10, 14)))
p = 14
anchors = [A, B, C]
pairs = set(combinations(sorted(V), 2))
lines = set(anchors) | (pairs - {q for L in anchors for q in combinations(L, 2)})
residual = sorted((x, y) for x in A for y in B)
assert len(lines) == 82 and Counter(q for L in lines for q in combinations(L, 2)) == Counter(pairs)

def proper(table, domain):
    assert set(table) == set(domain)
    for v in V:
        colors = [c for L, c in table.items() if v in L]
        assert all(type(c) is int and 0 <= c < 15 for c in colors)
        assert len(set(colors)) == len(colors)

def decode(rows):
    x = {tuple(L): c for L, c in rows}
    assert len(x) == len(rows)
    return x

def available(L, colored):
    return V - {c for E, c in colored.items() if set(L).intersection(E)}

def hall(rows):
    slack = [len(set().union(*chosen))-k for k in range(1, len(rows)+1) for chosen in combinations(rows, k)]
    return {'subsets':len(slack), 'failures':sum(s < 0 for s in slack), 'min_slack':min(slack)}

def cross_capacity(lists):
    # A color class is a matching, so its size is at most the number of
    # distinct endpoints on either side incident to edges of its color.
    return sum(min(len({x for x,y in lists if c in lists[x,y]}), len({y for x,y in lists if c in lists[x,y]})) for c in V)

doc = json.loads(Path(__file__).with_name('witness.json').read_text())
assert len(doc['phases']) == 4
original = {L:14 for L in anchors}
for i in range(5):
    for s in range(5):
        original[i,10+s] = (i+s)%5
        original[5+i,10+s] = 5+(i+s)%5
for c in C:
    original[c,p] = c
domain = lines - set(residual)
proper(original, domain)
assert len(original) == 57
outside = {L:c for L,c in original.items() if p not in L}
star = sorted(set(original)-set(outside))
star_lists = {L:available(L,outside) for L in star}
assert decode(doc['p_star_lists']) == {L:sorted(s) for L,s in star_lists.items()}
assert hall(list(star_lists.values())) == doc['p_star_hall'] == {'subsets':16383,'failures':0,'min_slack':0}
assert all(star_lists[c,p] == set(C) for c in C)
assert all(star_lists[i,p] == {original[i,p]}|set(B)|set(C) for i in A)
assert all(star_lists[i,p] == {original[i,p]}|set(A)|set(C) for i in B)
for q, phase in enumerate(doc['phases']):
    assert phase['q'] == q
    pc = original.copy()
    for i in range(q):
        pc[i,p], pc[5+i,p] = pc[5+i,p],pc[i,p]
    assert pc == decode(phase['precolor'])
    proper(pc,domain)
    lists = {L:available(L,pc) for L in residual}
    assert decode(phase['residual_lists']) == {L:sorted(s) for L,s in lists.items()}
    statistics = {str(v):hall([lists[L] for L in residual if v in L]) for v in (*A,*B)}
    assert statistics == phase['residual_hall']
    assert all(x['subsets']==31 and x['failures']==(0 if q else 1) for x in statistics.values())
    assert cross_capacity(lists) == (20,22,24,26)[q]
complete = decode(doc['complete'])
proper(complete,lines)
assert all(complete[L]==c for L,c in pc.items())
assert {L for L,c in original.items() if complete[L]!=c} == {(v,p) for v in (0,1,2,5,6,7)}
print('PASS: 82 lines, all 105 pairs, 16,383 full p-star Hall subsets, 310 residual Hall subsets after one swap, capacity at most 22/25, literal six-change completion.')
