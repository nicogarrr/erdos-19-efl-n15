from itertools import combinations
from collections import Counter
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from planning import PROFILES
K=('2222111','3221111','3311111')
AP=list(combinations(range(7),2))
for j,p in enumerate(PROFILES):
 for k,e in enumerate(combinations(AP,2)):
  D=[sum(a in q for q in e) for a in range(7)];opts=[]
  imp=any(p[a]==4 and D[a] for a in range(7))
  if not imp:
   for a,h in enumerate(p):
    if h<2 or a in e[0]:continue
    for b,v in enumerate(p):
     if v<2 or b in e[1]:continue
     d=[(x-(i==a)-(i==b) if x else 1) for i,x in enumerate(p)]
     if any(not 1<=y<=2+D[i] for i,y in enumerate(d)):continue
     q=''.join(map(str,sorted(d,reverse=True)))
     if q in K:opts.append([a,b,q]);
  print(json.dumps(dict(i=210*j+k,p=p,e=e,impossible=imp,plans=opts),separators=(',',':')))
