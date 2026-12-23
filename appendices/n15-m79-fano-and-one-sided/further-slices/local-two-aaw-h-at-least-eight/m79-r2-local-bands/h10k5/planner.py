#!/usr/bin/env python3
"""Projection-only deferral windows for h10/k5, exactly two empty rows."""
from itertools import combinations, product
import argparse
import json

A=tuple(range(7))
PROFILES=((2,2,2,2,2,0,0),(3,2,2,2,1,0,0),(3,3,2,1,1,0,0),(4,2,2,1,1,0,0),(4,3,1,1,1,0,0))
TARGETS={(2,2,2,1,1,1,1),(3,2,1,1,1,1,1)}

def plan(profile,exceptions):
    if profile[:2]==(4,3) and all(1 not in e for e in exceptions):
        return ((0,1),(0,)),(2,2,1,1,1,1,1)
    for a,b in product(A,repeat=2):
        if profile[a]<2 or profile[b]<2 or a in exceptions[0] or b in exceptions[1]:continue
        if a==b and profile[a]!=4:continue
        rr=tuple((s or 1)-(i==a)-(i==b) for i,s in enumerate(profile))
        if tuple(sorted(rr,reverse=True)) not in TARGETS:continue
        if all(rr[i]<=2+sum(i in e for e in exceptions) for i in A):return ((a,),(b,)),rr
    raise ValueError((profile,exceptions))

def plans():
    i=0
    for p in PROFILES:
        for E in combinations(combinations(A,2),2):
            if any(p[a]==4 for e in E for a in e):continue
            s,r=plan(p,E);yield dict(id=i,profile=p,exceptions=E,special_rows=s,ordinary=r);i+=1
    assert i==840

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int);a=ap.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
