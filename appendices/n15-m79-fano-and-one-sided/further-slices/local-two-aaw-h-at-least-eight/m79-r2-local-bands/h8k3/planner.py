#!/usr/bin/env python3
from itertools import product,combinations,permutations
import argparse
import json
A=tuple(range(7))
PROFILES=((2,2,2,1,1,0,0),(3,2,1,1,1,0,0),(4,1,1,1,1,0,0))

def plan(p,E):
    fill=[a or 1 for a in p]
    if p[0]==4:
        require=all(0 not in e for e in E)
        if not require:raise ValueError('quad at projection')
        fill[0]-=2
        return (0,1),((0,),(0,)),fill
    if p[0]==3:
        if any(0 not in e for e in E):a=0
        else:a=1
    else:a=next(a for a in A if p[a]==2 and any(a not in e for e in E))
    i=next(j for j in (0,1) if a not in E[j]);fill[a]-=1
    return (i,1-i),((a,),()),fill

def plans():
    i=0
    for p in PROFILES:
        for E in combinations(combinations(A,2),2):
            if any(p[a]==4 for e in E for a in e):continue
            order,s,r=plan(p,E);yield dict(id=i,profile=p,exceptions=E,order=order,special_rows=s,ordinary=r);i+=1
    assert i==525

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int);a=ap.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop): print(json.dumps(r,sort_keys=True,separators=(',',':')))
