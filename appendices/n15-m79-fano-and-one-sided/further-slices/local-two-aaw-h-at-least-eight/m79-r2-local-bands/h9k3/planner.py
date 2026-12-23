#!/usr/bin/env python3
"""Labelled A-only deferral plans for h9/k3, all pure distributions."""
from itertools import combinations, product
import argparse
import json

A=tuple(range(7))
PROFILES=((2,2,2,1,1,1,0),(3,2,1,1,1,1,0),(4,1,1,1,1,1,0))
TARGETS={(2,2,1,1,1,1,1),(3,1,1,1,1,1,1),(2,1,1,1,1,1,1)}

def plan(profile,exceptions):
    empty=profile.index(0)
    for n in ((2,) if max(profile)==4 else (1,)):
        for order in ((0,1),(1,0)):
            for ar in product(A,repeat=n):
                if any(profile[a]<2 or a in exceptions[e] for a,e in zip(ar,order)):continue
                if len(set(ar))!=len(ar) and profile[ar[0]]!=4:continue
                rr=[v-ar.count(i)+(i==empty) for i,v in enumerate(profile)]
                if tuple(sorted(rr,reverse=True)) not in TARGETS:continue
                if not all(x<=2+sum(a in e for e in exceptions) for a,x in enumerate(rr)):continue
                return order,ar+(None,)*(2-n),rr
    raise ValueError((profile,exceptions))

def plans():
    i=0
    for profile in PROFILES:
        for e,f in combinations(combinations(A,2),2):
            if any(profile[a]==4 for a in (*e,*f)):continue
            order,special,ordinary=plan(profile,(e,f))
            yield dict(id=i,profile=profile,exceptions=(e,f),order=order,special_rows=special,ordinary=ordinary)
            i+=1
    assert i==525

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
