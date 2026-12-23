#!/usr/bin/env python3
from itertools import product,combinations,permutations
import argparse
import json
A=tuple(range(7))
PROFILES=((2,2,2,2,0,0,0),(3,2,2,1,0,0,0),(3,3,1,1,0,0,0),(4,2,1,1,0,0,0))
TARGETS={(2,2,1,1,1,1,1),(3,1,1,1,1,1,1)}

def plan(p,E):
    fill=[a or 1 for a in p]
    for i,j in product(A,repeat=2):
        if any(p[a]<2 or a in e for a,e in zip((i,j),E)) or (i==j and p[i]!=4):continue
        x=fill.copy();x[i]-=1;x[j]-=1
        if tuple(sorted(x,reverse=True)) not in TARGETS or any(x[a]>2+sum(a in e for e in E) for a in A):continue
        return (0,1),((i,),(j,)),x
    if tuple(p)==PROFILES[2]:
        for t,d in permutations((0,1),2):
            if not (all(t in e for e in E) or (tuple(sorted((t,d))) in E and not set(E[0])&set(E[1]))):continue
            for i in (0,1):
                if d not in E[i]:
                    x=fill.copy();x[d]-=1
                    return (i,1-i),((d,),()),x
    raise ValueError((p,E))

def plans():
    i=0
    for p in PROFILES:
        for E in combinations(combinations(A,2),2):
            if any(p[a]==4 for e in E for a in e):continue
            order,s,r=plan(p,E);yield dict(id=i,profile=p,exceptions=E,order=order,special_rows=s,ordinary=r);i+=1
    assert i==735

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int);a=ap.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop): print(json.dumps(r,sort_keys=True,separators=(',',':')))
