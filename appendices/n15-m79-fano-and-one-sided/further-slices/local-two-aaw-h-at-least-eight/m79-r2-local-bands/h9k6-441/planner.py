#!/usr/bin/env python3
import argparse
from itertools import combinations
import json
p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);a=p.parse_args()
for i,E in enumerate(combinations(combinations(range(2,7),2),2)):
    if i<a.start or a.stop is not None and i>=a.stop:continue
    print(json.dumps(dict(id=i,exceptions=E,profile=[4,4,1,0,0,0,0],slots=[2,2,1,1,1,1,1],singleton_exceptional=sum(2 in e for e in E),A_common=bool(set(E[0])&set(E[1]))),sort_keys=True,separators=(',',':')))
