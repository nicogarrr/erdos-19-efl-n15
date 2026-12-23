import sys,json
from pathlib import Path
from itertools import combinations
from collections import Counter
from w_domain import domain

def proper(r,b):
 assert r['id']==b['id'];L=r['lines'];C=b['colours'];pairs={i for i,e in enumerate(L) if e in r['marked']};assert len(pairs)==len(r['marked']) and len(L)==len(C) and all(0<=x<8 for x in C)
 for i,j in combinations(range(len(L)),2):
  if set(L[i])&set(L[j]) or {i,j}==pairs:assert C[i]!=C[j]

def solve(r):
 from pysat.solvers import Cadical195
 L=r['lines'];d={tuple(e):i for i,e in enumerate(L)};m=set(d[tuple(p)] for p in r['marked']);card=[[8*i+h+1 for h in range(8)] for i in range(len(L))];cl=list(card)
 for row in card:cl.extend((-u,-v) for u,v in combinations(row,2))
 for i,j in combinations(range(len(L)),2):
  if set(L[i])&set(L[j]) or m=={i,j}:cl.extend((-x,-y) for x,y in zip(card[i],card[j]))
 cl.extend([card[i][h]] for h,i in enumerate(i for i,t in enumerate(L) if 0 in t))
 with Cadical195(bootstrap_with=cl) as sat:
  assert sat.solve();return dict(id=r['id'],colours=[(x-1)%8 for x in sat.get_model() if x>0])
if __name__=='__main__':
 mode=sys.argv[1];R=list(domain())
 if mode=='verify':
  D=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(D)==len(R)
  for r,w in zip(R,D):proper(r,w)
  print('PASS W skeletons',len(R),'by q',sorted(Counter(len(r['pure']) for r in R).items()))
 else:
  for r in R:
   if mode=='solve':
    b=solve(r);proper(r,b);r=b
   print(json.dumps(r,separators=(',',':')))
