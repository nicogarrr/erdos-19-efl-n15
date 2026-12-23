#!/usr/bin/env python3
"""Explicit secant q=12 realizability and colour checks; no space census."""
from itertools import combinations
import json

x=0; A=(1,2,3,4); B=(5,6,7,8); W=tuple(range(9,15)); anchors=[(x,*A),(x,*B)]
rows=({(0,2),(3,5),(1,4)}, {(2,4),(0,3),(1,5)}, {(1,3),(2,5),(0,4)}, {(1,2),(3,4),(0,5)})
cols=({(0,2),(3,4),(1,5)}, {(0,3),(2,5),(1,4)}, {(1,2),(0,4),(3,5)}, {(2,4),(1,3),(0,5)})
M={(0,1),(2,3),(4,5)}; Q=[]
for a,r in zip(A,rows):
 for b,c in zip(B,cols):
  common=r&c;assert len(common)<=1
  if common:
   p,q=next(iter(common));Q.append((a,b,W[p],W[q]))
assert len(Q)==12
hit=lambda a,b:bool(set(a)&set(b))
C={};rest=set(Q)
while rest:
 a=min(rest); dis=[b for b in Q if not hit(a,b)];assert len(dis)==1
 b,=dis;assert b in rest;C[a]=C[b]=len(C)//2;rest-={a,b}
C[anchors[0]]=6;C[anchors[1]]=7
pairs=lambda L:[p for a in L for p in combinations(a,2)]
U=set(combinations(range(15),2)); out=[]
for k in range(4):
 for T in combinations(sorted(M),k):
  c=C.copy(); v={w for e in T for w in e}; X=[(x,W[a],W[b]) for a,b in T]+[(x,W[a]) for a in range(6) if a not in v]
  for l,f in zip(X,range(8,15)):c[l]=f
  for l in sorted(U-set(pairs(c))):
   avail=set(range(15))-{f for a,f in c.items() if hit(a,l)};assert avail;c[l]=min(avail)
  p=pairs(c);assert len(p)==len(set(p))==105 and set(p)==U
  assert all(a!=b or not hit(l,q) for (l,a),(q,b) in combinations(c.items(),2))
  out.append(dict(triples=k,selected=T,lines=list(c.items())))
print(json.dumps(out,indent=2))
