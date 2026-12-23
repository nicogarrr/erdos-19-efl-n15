#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
A=tuple(range(7)); EP=list(combinations(A,2)); shapes={
    '2dis':((0,1,2),(3,4,5)), '2meet':((0,1,2),(0,3,4)),
    '3path':((0,1,2),(0,3,4),(1,5,6)), '3fork':((0,1,2),(0,3,4),(0,5,6)), '3cycle':((0,1,3),(0,2,4),(1,2,5))
}
aut={key:[g for g in permutations(A) if {frozenset(g[v] for v in t) for t in T}==set(map(frozenset,T))] for key,T in shapes.items()}
free={key:{frozenset(e) for e in EP if not any(set(e)<=set(t) for t in T)} for key,T in shapes.items()}
R=list(map(json.loads,Path('a22-domain.jsonl').read_text().splitlines()));F=Path('a22-domain.txt').read_text().splitlines();assert len(R)==len(F)==1237
seen={key:set() for key in shapes}; Reps=Counter()
for r,raw in zip(R,F):
    key=r['type'];T={frozenset(t) for t in r['pure']};Q={frozenset(t) for t in r['excluded']};D=frozenset(r['doubles'])
    assert T==set(map(frozenset,shapes[key])) and Q<=free[key] and len(Q)==2 and D<=set(A) and len(D)==3
    lines=sorted(tuple(sorted(t)) for t in T|(free[key]-Q));profile=[2 if v in D else 1 for v in A]
    assert lines==list(map(tuple,r['lines'])) and profile==r['profile']
    assert list(map(int,raw.split()))==[len(lines),*profile,*[sum(2**a for a in t) for t in lines]]
    orbit={(frozenset(frozenset(g[v] for v in e) for e in Q),frozenset(g[a] for a in D)) for g in aut[key]}
    assert not seen[key]&orbit;seen[key].update(orbit);Reps[key]+=1
for key in shapes:
    domain={(frozenset(Q),frozenset(D)) for Q in combinations(free[key],2) for D in combinations(A,3)}
    assert domain==seen[key];print(f'{key} labelled={len(domain)} orbits={Reps[key]} maps={len(aut[key])}')
