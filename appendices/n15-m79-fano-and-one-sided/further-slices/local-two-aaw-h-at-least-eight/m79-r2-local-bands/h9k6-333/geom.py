#!/usr/bin/env python3
from itertools import combinations,permutations,product
from collections import Counter
import json
W=range(8);A=range(7); PA=list(combinations(A,2)); FIRST=((0,1),(2,3),(4,5))
ALL=list(sorted({tuple(sorted((tuple(sorted(x[:2])),tuple(sorted(x[2:4])),tuple(sorted(x[4:6]))))) for x in permutations(W,6)}))
PW=tuple(permutations(W));
def perm(M,X):return tuple(sorted(tuple(sorted((X[u],X[v]))) for u,v in M))
def geom():
 S=[s for s in PW if perm(FIRST,s)==FIRST];used=set();seen=set()
 for M in ALL:
  if M in used or set(M)&set(FIRST):continue
  used.update(perm(M,s) for s in S);SS=[s for s in S if perm(M,s)==M];u=set()
  for N in ALL:
   if N in u or set(N)&set(M) or set(N)&set(FIRST):continue
   u.update(perm(N,s) for s in SS)
   yield (FIRST,M,N)

def proj():
 seen=set();SV=[(0,1,2,*s) for s in permutations(range(3,7))];
 for E in combinations(PA,2):
  if E in seen:continue
  seen.update(tuple(sorted(tuple(sorted((s[a],s[b]))) for a,b in E)) for s in SV);yield E

def options(H,E,w):
 L=[(a,i,(1<<x)|(1<<y)) for a in range(3) if a not in E for i,(x,y) in enumerate(H[a]) if w not in (x,y)]
 return [((a,i),) for a,i,_ in L]+[((a,i),(b,j)) for (a,i,m),(b,j,n) in combinations(L,2) if a!=b and not (m&n)]

def course(E,U,V):
 for u,v in product(U,V):
  if len(u)+len(v)!=3 or set(u)&set(v):continue
  R=tuple(3-sum(k==a for k,i in u+v) for a in range(3));P=tuple(sorted(R,reverse=True))
  if P in ((2,2,2),(2,2,1)):yield (u,v);continue
  if 3 not in R:continue
  T=R.index(3);ex=[e for e in E if T in e]
  if not ex:continue
  if P==(3,1,1):yield (u,v);continue
  if P==(3,2,1) and (len(ex)==2 or (not set(E[0])&set(E[1]) and R.index(2) in ex[0])):yield (u,v)

def cases():
 P=list(proj())
 for H in geom():
  vacant=[set(W)-{w for t in m for w in t} for m in H]+[set(W)]*4
  O={e:{w:options(H,e,w) for w in vacant[e[0]]&vacant[e[1]]} for e in PA}
  for e,f in P:
   for w,z in product(O[e],O[f]):
    if w==z and set(e)&set(f):continue
    yield H,(e,f),(w,z),O[e][w],O[f][z]
if __name__=='__main__':
 C=Counter()
 for H,E,w,U,V in cases():
  x=next(course(E,U,V),None);C[bool(x)]+=1
  if x is None:print(json.dumps((H,E,w),separators=(',',':')))
 print(C,file=__import__('sys').stderr)
