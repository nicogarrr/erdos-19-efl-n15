#!/usr/bin/env python3
from itertools import combinations, permutations, product
import argparse
import json
A=tuple(range(7));PROFILES=((3,2,2,2,0,0,0),(3,3,2,1,0,0,0),(4,2,2,1,0,0,0),(4,3,1,1,0,0,0))

def plan(P,E):
    xx=tuple(P)
    if xx==PROFILES[2]:return (0,1),((0,),(0,)),(2,2,2,1,1,1,1)
    if xx==PROFILES[3]:
        if all(1 in e for e in E):return (0,1),((0,),(0,)),(2,3,1,1,1,1,1)
        i=next(j for j in (0,1) if 1 not in E[j]);return (i,1-i),((0,1),(0,)),(2,2,1,1,1,1,1)
    if xx==PROFILES[0]:
        if all(0 in e for e in E):
            a,b=next((a,b) for a,b in permutations((1,2,3),2) if a not in E[0] and b not in E[1]);x=[3,2,2,2,1,1,1];x[a]-=1;x[b]-=1
            return (0,1),((a,),(b,)),tuple(x)
        i=next(j for j in (0,1) if 0 not in E[j]);a=next(a for a in (1,2,3) if a not in E[1-i]);x=[3,2,2,2,1,1,1];x[0]-=1;x[a]-=1
        return (i,1-i),((0,),(a,)),tuple(x)
    for a,b in permutations((0,1)):
        if a not in E[0] and b not in E[1]:
            return (0,1),((a,),(b,)),(2,2,2,1,1,1,1)
    for t,d in permutations((0,1)):
        if not (all(t in e for e in E) or (tuple(sorted((t,d))) in E and not set(E[0])&set(E[1]))):continue
        for j in (0,1):
            if d not in E[j] and 2 not in E[1-j]:
                rr=[3,3,2,1,1,1,1];rr[d]-=1;rr[2]-=1
                return (0,1),(((d,),(2,)) if j==0 else ((2,),(d,))),tuple(rr)
    raise ValueError(E)

def plans():
    i=0
    for p in PROFILES:
        for E in combinations(combinations(A,2),2):
            if any(p[a]==4 for e in E for a in e):continue
            order,S,R=plan(p,E);yield dict(id=i,profile=p,exceptions=E,order=order,special_rows=S,ordinary=R);i+=1
    assert i==630

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
