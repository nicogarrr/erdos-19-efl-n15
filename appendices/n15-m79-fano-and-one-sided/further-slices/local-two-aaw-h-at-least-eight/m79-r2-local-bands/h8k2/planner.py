#!/usr/bin/env python3
"""Labelled A-only deferral plans for h8/k2, all pure distributions."""
from itertools import combinations, product
import argparse
import json

A=tuple(range(7))
PROFILES=((2,2,1,1,1,1,0),(3,1,1,1,1,1,0))
TARGETS={(2,2,1,1,1,1,1),(3,1,1,1,1,1,1),(2,1,1,1,1,1,1)}

def plan(profile,exceptions):
    empty=profile.index(0)
    rr=list(profile);rr[empty]+=1
    j=profile.index(3) if 3 in profile else None
    if j is not None and all(j not in e for e in exceptions):
        rr[j]-=1
        return (0,1),(j,None),rr
    return (0,1),(None,None),rr

def plans():
    i=0
    for profile in PROFILES:
        for e,f in combinations(combinations(A,2),2):
            if any(profile[a]==4 for a in (*e,*f)):continue
            order,special,ordinary=plan(profile,(e,f))
            yield dict(id=i,profile=profile,exceptions=(e,f),order=order,special_rows=special,ordinary=ordinary)
            i+=1
    assert i==420

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
