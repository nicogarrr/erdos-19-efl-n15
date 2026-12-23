from itertools import combinations,product
from collections import Counter
import json
from model441 import X,Y
W=set(range(8));P=set(combinations(W,2));A0=(2,3,4,5,6);E=list(combinations(A0,2));U={4,5,6}
def controls():
 seen=set()
 for k,M in enumerate(Y):
  H=[[a,x+7,y+7] for a,rows in enumerate((X,M)) for x,y in rows]
  unused=P-set(X)-set(M)
  for j,(a,b) in enumerate(combinations(E,2)):
   for x,y in product(range(8),repeat=2):
    if set(a)&set(b) and x==y:continue
    low=('A-common' if set(a)&set(b) else 'W-common' if x==y else 'disjoint')
    B=[{c for t,c in ((a,x),(b,y)) if i in t} for i in A0]
    D=[p for p in sorted(unused) if not B[0]&set(p)]
    for f,g in combinations(D,2):
     if set(f)&set(g):continue
     R=next((q for q in sorted(unused-{f,g}) if not B[1]&set(q)),None)
     if R is None:continue
     e=tuple(sorted(len(B[A0.index(t)]) for t in U));cnt=tuple(sorted((len(U-set(a)),len(U-set(b)))));tag=(k,low,e,cnt,3 not in a+b)
     if tag in seen:break
     seen.add(tag);p=H+[[2,f[0]+7,f[1]+7],[2,g[0]+7,g[1]+7],[3,R[0]+7,R[1]+7],[*a,x+7],[*b,y+7]];yield {'id':f'442-{k}-{j:02d}-{x}{y}','triples':sorted(p),'mode':low,'empty_incidence':e,'empty_demands':cnt,'singleton_nonexceptional':3 not in a+b};break
if __name__=='__main__':
 for r in controls():print(json.dumps(r,separators=(',',':')))
