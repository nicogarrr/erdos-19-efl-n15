#!/usr/bin/env python3
from itertools import combinations,islice
import argparse,json
from produce import helper,A

def rows():
    S=tuple(combinations(sorted(A),3));i=0
    for P in ([3,2,2,1,1,1,1],[3,3,1,1,1,1,1],[4,2,1,1,1,1,1]):
        for p in range(3):
            for Q in combinations(S,p):
                if len({e for t in Q for e in combinations(t,2)})!=3*p:continue
                u,v,e,f,s=helper(P,Q);yield dict(id=i,profile=P,pureA=Q,lift_rows=(u,v),helpers=(e,f),secondA6=s);i+=1
    assert i==1263
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
    for r in islice(rows(),a.start,a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
