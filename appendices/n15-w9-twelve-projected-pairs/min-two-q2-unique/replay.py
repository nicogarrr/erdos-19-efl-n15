#!/usr/bin/env python3
"""Independent q=2 geometry and Hall-size controls."""
from itertools import combinations, combinations_with_replacement
from collections import Counter

V=set(range(9)); E=frozenset(combinations(range(9),2));
def pairs(b):return frozenset(combinations(b,2))
def inspect(Q):
    fixed=frozenset().union(*(pairs(b) for b in Q)); assert len(fixed)==12
    T=[b for b in combinations(range(9),3) if not pairs(b)&fixed]
    census=Counter(); witness=None
    for ts in combinations(T,4):
        P=E-fixed-frozenset().union(*(pairs(b) for b in ts))
        if len(P)!=12:continue
        s={v:sum(v in b for b in ts)+2*sum(v in b for b in Q) for v in V}
        lows=[v for v in V if s[v]==2]
        census[min(s.values()),len(lows)]+=1
        if min(s.values())==2 and len(lows)==1:
            x=lows[0]; outside=V-set().union(*map(set,Q)); assert len(outside)==2 and x in outside
            v=next(iter(outside-{x})); assert sum(v in b for b in ts)==3 and any({x,v}<=set(b) for b in ts)
            d=Counter(w for b in P for w in b)
            assert d[x]==4 and all(d[w]<=3 for w in V-{x})
            assert all(sum(w in e and x not in e for e in P)>=2 for w in V if s[w]==3)
            witness=(P,ts+Q)
    return census,witness

def verify(P,blocks):
    used=set(P)
    for b in blocks:
        F=pairs(b)
        if F&used:return False
        used.update(F)
    return used==E

A=((0,1,2,3),(4,5,6,7)); B=((0,1,2,3),(0,4,5,6))
a,_=inspect(A); b,witness=inspect(B)
assert a=={(3,0):24}; assert b[(2,1)]>0 and witness is not None
print('disjoint quadruples:',sorted(a.items()))
print('intersecting quadruples:',sorted(b.items()))
P,W=witness
assert verify(P,W) and not verify(P,W[:-1]) and not verify(P,W+(W[0],))
n=0
for d in range(7):
    for ps in combinations_with_replacement(range(5),d):
        if ps.count(4)>2:continue
        assert all(i<=g for i,g in enumerate(sorted(9-p for p in ps),1))
        n+=1
print(f'controls: {n} Hall profiles; witness accepts all pairs and rejects a missing or duplicated block')
