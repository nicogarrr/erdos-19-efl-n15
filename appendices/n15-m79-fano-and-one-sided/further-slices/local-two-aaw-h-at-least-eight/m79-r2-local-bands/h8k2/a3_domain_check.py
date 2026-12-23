#!/usr/bin/env python3
"""Expand representatives; independently generate all labelled inputs and compare."""
from itertools import combinations, permutations
from pathlib import Path
from collections import Counter
import json
A=range(7)
P0=sorted(combinations(A,2))
T0={
  'path': tuple(sorted(map(frozenset,[(0,1,2),(0,3,4),(1,5,6)]),key=lambda s:sorted(s))),
  'fork': tuple(sorted(map(frozenset,[(0,1,2),(0,3,4),(0,5,6)]),key=lambda s:sorted(s))),
  'cycle':tuple(sorted(map(frozenset,[(0,1,3),(0,2,4),(1,2,5)]),key=lambda s:sorted(s))),
}
Q0={typ:{x for x in P0 if sum(all(v in t for v in x) for t in ts)==0} for typ,ts in T0.items()}
aut={typ:[p for p in permutations(A) if {frozenset(p[v] for v in t) for t in ts}==set(ts)] for typ,ts in T0.items()}
expanded={t:set() for t in T0};data=list(map(json.loads,Path('a3-domain.jsonl').read_text().splitlines()));flat=Path('a3-domain.txt').read_text().splitlines()
assert len(flat)==len(data)==688
for r,txt in zip(data,flat):
    typ=r['shape'];T=set(map(frozenset,r['pure']));Q=tuple(map(tuple,r['projected']));D=tuple(r['heavy']);pr=r['profile']
    assert T==set(T0[typ]) and Q[0]!=Q[1] and set(Q)<=Q0[typ]
    assert len(D)==2 and sorted(pr)==[1]*5+[2,2] or len(D)==1 and sorted(pr)==[1]*6+[3] and all(any(v in t for t in list(T)+list(map(set,Q))) for v in D)
    assert sorted(D)==[a for a in A if pr[a]>1]
    true_lines=sorted(set(map(tuple,map(sorted,T)))|(Q0[typ]-set(Q)))
    assert true_lines==list(map(tuple,r['lines'])) and len(true_lines)==13
    assert [int(i) for i in txt.split()]==pr+[sum(2**v for v in L) for L in true_lines]
    def image(g):return (frozenset(frozenset(g[i] for i in e) for e in Q),frozenset(g[i] for i in D))
    orbit={image(g) for g in aut[typ]}
    assert expanded[typ].isdisjoint(orbit);expanded[typ].update(orbit)
for typ,pure in T0.items():
    domain=set()
    for q in combinations(Q0[typ],2):
        eligible=set().union(*pure,*map(set,q))
        for z in [*(frozenset((v,)) for v in eligible),*(frozenset(e) for e in P0)]:
            domain.add((frozenset(map(frozenset,q)),z))
    assert expanded[typ]==domain
    print(f'{typ}: automorphisms={len(aut[typ])}, labelled={len(domain)}')
