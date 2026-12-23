#!/usr/bin/env python3
from itertools import combinations,islice
import argparse,json
from produce import helper,A,PROFILES

def rows():
    S=tuple(combinations(sorted(A),3));i=0
    for P in PROFILES:
        for p in range(2):
            for Q in combinations(S,p):
                if len({e for t in Q for e in combinations(t,2)})!=3*p:continue
                u,v,e,f,s=helper(P,Q);yield dict(id=i,profile=P,pureA=Q,lift_rows=(u,v),helpers=(e,f),secondA6=s);i+=1
    assert i==180
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
    for r in islice(rows(),a.start,a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
