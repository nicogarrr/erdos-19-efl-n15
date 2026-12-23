#!/usr/bin/env python3
from itertools import combinations,permutations,product
from collections import Counter
import json
V=tuple(range(8));E=tuple(combinations(V,2));S=tuple(permutations(V)); Eset=set(E)
def rr(a,b):return b if a==7 else a if b==7 else (4*(a+b))%7
M={n:[q for q in combinations(E,n) if len(set(sum(q,())))==2*n] for n in (2,3)}
def orbit(P):return {tuple(sorted(tuple(sorted((g[a],g[b]))) for a,b in P)) for g in S}
def domain():
    xs={tuple(sorted(a+b)) for a,b in product(M[3],M[2]) if not set(a)&set(b)};N=len(xs); reps=[]
    while xs:
        T=min(xs);Q=orbit(T);assert Q<=xs;xs-=Q;reps.append(T)
    return N,reps

def find(P):
    P=set(P)
    for g in S:
        C={e:rr(*(g[i] for i in e)) for e in E}; c={C[e] for e in P}
        if len(c)!=5:continue
        a,b=sorted(set(range(7))-c); pools={k:[e for e in E if C[e]==k and e not in P] for k in range(7)}
        for l,m in product(pools[a],pools[b]):
            if set(l)&set(m):continue
            for k in sorted(c):
                for n in pools[k]:
                    if set(l+m)&set(n):continue
                    leftover=sorted(set(V)-set(l+m+n));return dict(marked=sorted(P),labels=g,swaps=(l,m,n),reserves=((l[0],a),(m[0],b),(n[0],k),(leftover[0],7),(leftover[1],7)))
    raise ValueError('uncovered marked pattern')

if __name__=='__main__':
    N,R=domain()
    for p in R:print(json.dumps(find(p),sort_keys=True,separators=(',',':')))
    print('raw union',N,'orbits',len(R),file=__import__('sys').stderr)
