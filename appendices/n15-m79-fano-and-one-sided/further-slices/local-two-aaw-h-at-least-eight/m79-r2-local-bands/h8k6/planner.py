#!/usr/bin/env python3
from itertools import combinations
import json
import argparse

def plans():
    for i,E in enumerate(combinations(combinations(range(2,7),2),2)):
        yield dict(id=i,profile=[4,4,0,0,0,0,0],exceptions=E,special_rows=((0,1),(0,1)),ordinary=[2,2,1,1,1,1,1])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
    for r in plans():
        if r['id']>=a.start and (a.stop is None or r['id']<a.stop):print(json.dumps(r,sort_keys=True,separators=(',',':')))
