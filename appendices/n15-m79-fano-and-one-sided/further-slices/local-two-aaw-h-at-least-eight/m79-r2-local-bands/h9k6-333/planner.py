#!/usr/bin/env python3
import argparse,json
from itertools import islice
from geom import cases,course,PA

def rows():
    for i,(H,E,w,U,V) in enumerate(cases()):
        d=next(course(E,U,V),None)
        r=dict(id=i,H=[[(a,x+7,y+7) for x,y in M] for a,M in enumerate(H)],AAW=[(*e,v+7) for e,v in zip(E,w)])
        if d is not None:
            order=[1,0] if len(d[1])==2 else [0,1]
            r.update(order=order,lifts=[[r['H'][a][j] for a,j in d[k]] for k in order], ordinary=[3-sum(x==a for x,j in d[0]+d[1]) for a in range(3)]+[1]*4)
        yield r

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p=p.parse_args()
    for r in islice(rows(),p.start,p.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
