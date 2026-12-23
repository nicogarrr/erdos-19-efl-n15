#!/usr/bin/env python3
"""Independent checks for P=12 q=3, and absence of 4 K4 on nine points."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
V=tuple(range(9)); E=frozenset(combinations(V,2))
def pairs(b): return frozenset(combinations(b,2))
Q=((0,1,3,4),(0,2,5,6),(1,2,7,8)); fixed=frozenset().union(*(pairs(b) for b in Q))
assert len(fixed)==18
T=[b for b in combinations(V,3) if not fixed&pairs(b)]
assert len(T)==8 and all(len(set(b)&set(g))==1 for b in T for g in ((3,4),(5,6),(7,8)))
counts=Counter()
for B,C in combinations(T,2):
    if pairs(B)&pairs(C):continue
    P=E-fixed-pairs(B)-pairs(C); assert len(P)==12
    s={v:sum(len(b)-2 for b in Q+(B,C) if v in b) for v in V}
    low=[v for v in V if s[v]==2]
    counts[len(low)]+=1
    if low:
        assert len(low)==1
        x=low[0]; deg=Counter(v for e in P for v in e)
        assert deg[x]==5 and all(deg[v]<=3 for v in V if v!=x)
        assert all(len([e for e in P if v in e and x not in e])>=2 for v in V if s[v]==3)
assert counts=={0:4,1:12}
assert any(pairs(B)&pairs(C) for B,C in combinations(T,2))
print(f'{len(T)} allowed triples; compatible two-triple cases by number of low vertices: {sorted(counts.items())}')

quad_edges=[pairs(b) for b in combinations(V,4)]
counts=Counter()
def pack(i,k,S):
    counts[k]+=1
    for j in range(i,len(quad_edges)):
        if not S&quad_edges[j]:pack(j+1,k+1,S|quad_edges[j])
pack(0,0,frozenset())
assert counts[3]>0 and counts[4]==0
print(f'quadruple pair-disjoint packings by size: {sorted(counts.items())}; no size four')

n=0
for d in range(7):
    for ps in combinations_with_replacement(range(5),d):
        if ps.count(4)>1: continue
        assert all(i<=g for i,g in enumerate(sorted(9-p for p in ps),1))
        n+=1
assert any(i>v for i,v in enumerate((5,)*6,1))
print(f'Hall controls: {n} profiles; negative six lists of size five rejected')
