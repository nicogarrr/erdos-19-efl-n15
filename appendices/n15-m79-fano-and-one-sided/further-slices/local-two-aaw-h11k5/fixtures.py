#!/usr/bin/env python3
import itertools as I,random,json
from planning import PROFILES
A=set(range(7));W=set(range(7,15));E=list(I.combinations(sorted(A),2));P=list(I.combinations(sorted(W),2));R=random.Random(979442)
for r in PROFILES:
 for typ in ('A-common','W-common','disjoint'):
  for _ in range(30000):
   seg=R.sample(P,11);rows={};L=[];idx=0
   for i,n in enumerate(r):
    Q=seg[idx:idx+n];idx+=n;v={u for q in Q for u in q};
    if len(v)!=2*n:break
    rows[i]=v;L.extend((i,*x) for x in Q)
   else:
    aux=[(x,y) for x,y in I.combinations(E,2) if (bool(set(x)&set(y)))==(typ=='A-common')];R.shuffle(aux)
    for p,q in aux:
     wx=W-set().union(*(rows[i] for i in p));wy=W-set().union(*(rows[i] for i in q));choice=[(x,y) for x in sorted(wx) for y in sorted(wy) if (x==y)==(typ=='W-common')];
     if not choice:continue
     x,y=R.choice(choice);T=L+[(*p,x),(*q,y)];print(json.dumps(dict(id=''.join(map(str,r))+'-'+typ,triples=T),sort_keys=True));break
    else:continue
    break
  else:raise AssertionError((r,typ))
