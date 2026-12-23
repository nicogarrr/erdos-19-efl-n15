#!/usr/bin/env python3
from itertools import combinations, permutations
from pathlib import Path
import json
from collections import Counter
A=tuple(range(7));pairs=list(combinations(A,2))
P={k:{frozenset(x) for x in V} for k,V in {'path':((0,1,2),(0,3,4),(1,5,6)), 'fork':((0,1,2),(0,3,4),(0,5,6)), 'cycle':((0,1,3),(0,2,4),(1,2,5))}.items()}
aut={key:[p for p in permutations(A) if {frozenset(p[v] for v in t) for t in T}==T] for key,T in P.items()}
E={key:{frozenset(e) for e in pairs if all(not set(e)<=t for t in T)} for key,T in P.items()}
seen={key:set() for key in P};R=list(map(json.loads,Path('a3-ten-domain.jsonl').read_text().splitlines()));F=Path('a3-ten-domain.txt').read_text().splitlines();stats=Counter()
assert len(R)==len(F)

def allowed(Q,t,d):
    a,b=Q
    return (a&b=={t}) or (not a&b and {t,d} in Q)

for r,f in zip(R,F):
    key=r['shape'];T={frozenset(t) for t in r['pure']};Q={frozenset(t) for t in r['projected']};t=r['triple'];d=r['double']
    assert T==P[key] and len(Q)==2 and Q<=E[key] and t!=d and allowed(Q,t,d)
    assert r['profile']==[3 if j==t else 2 if j==d else 1 for j in A]
    lines=sorted(tuple(sorted(e)) for e in (T|(E[key]-Q)));assert len(lines)==13 and lines==list(map(tuple,r['lines']))
    assert list(map(int,f.split()))==r['profile']+[sum(2**v for v in e) for e in lines]
    o={(frozenset(frozenset(g[v] for v in e) for e in Q),g[t],g[d]) for g in aut[key]}
    assert not o&seen[key];seen[key]|=o;stats[key]+=1
for key,T in P.items():
    domain={(frozenset(Q),t,d) for Q in combinations(E[key],2) for t,d in permutations(A,2) if allowed(Q,t,d)}
    assert seen[key]==domain
    print(f'{key} labelled={len(domain)} orbits={stats[key]} automorphisms={len(aut[key])}')
