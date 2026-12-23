from itertools import combinations,permutations,product
from collections import Counter
W=range(8);P=list(combinations(W,2));i={e:j for j,e in enumerate(P)};V=[(1<<a)|(1<<b) for a,b in P];D=[sum(1<<j for j,q in enumerate(P) if not V[j]&v) for v in V];F=set()
for L in permutations(W):
 if L[0]:continue
 hue={};F.add(tuple(hue.setdefault(L[a]^L[b],len(hue)) for a,b in P))
assert len(F)==30
F=sorted(F);rain={}
for n in [2,3]:
 for e in combinations(range(28),n):
  if any(V[a]&V[b] for a,b in combinations(e,2)):continue
  rain[e]=sum(1<<j for j,f in enumerate(F) if len({f[i] for i in e})==n)
X=((0,1),(2,3),(4,5),(6,7));Y=(((0,2),(1,3),(4,6),(5,7)),((0,7),(1,2),(3,4),(5,6)))
if __name__=='__main__':
 for YY in Y:
  x=tuple(i[e] for e in X);y=tuple(i[e] for e in YY);opt=[[tuple(p) for p in product(x,y) if not (V[p[0]]&V[p[1]] or (V[p[0]]|V[p[1]])>>c&1)] for c in W];T=[t for t in rain if len(t)==3 and not set(t)&set(x+y)];H=Counter();worst=[]
  for t,c,d in product(T,W,W):
   hits=0
   for (x0,y0),(x1,y1) in product(opt[c],opt[d]):
    if x0==x1 or y0==y1:continue
    xr=tuple(sorted(set(x)-{x0,x1}));yr=tuple(sorted(set(y)-{y0,y1}));good=rain[t]&rain[xr]&rain[yr]&rain[tuple(sorted((x0,y0)))];hits+=good.bit_count()
   H[hits]+=1
   if not hits:worst.append((t,c,d))
  print(len(T),sum(H.values()),len(worst),min(H),max(H));assert not worst
