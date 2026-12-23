#!/usr/bin/env python3
"""All realizable Q=5 disjoint profiles, z=1, T=0..10.
Includes color witness validation in the loop. Invoked beside build-q6-z1-neighbours.py.
"""
from itertools import combinations,product
from pathlib import Path
from collections import Counter
from runpy import run_path
import sys
b=run_path(str(Path(__file__).with_name('build-q6-z1-neighbours.py')))
solve=b['solve'];mask=b['m']; E=b['E']; bit=b['P']; choose=b['choose']; labs=b['labs'];
A=tuple(range(5));B=tuple(range(5,10));W=tuple(range(10,14));
QW=tuple(combinations(W,2))[:-1];anchors=(A,B)
solve.__globals__['anchors']=anchors
# Independent actual pair/colour validation; distinct CL classes are guaranteed by the checks.
def test(wit):
 L,rows=wit;P=set();seen=[set() for _ in range(15)];actual=[]
 for V,c in rows:
  assert 0<=c<15 and V==tuple(sorted(set(V)))
  assert not seen[c].intersection(V); seen[c].update(V)
  e=set(combinations(V,2));assert not(P&e);P|=e
  if len(V)>2:actual.append(V)
 assert len(P)==105 and sorted(actual)==L

def norm_labels():
 def rec(i,h,sets,seq):
  if i==len(QW):yield seq;return
  pt=set(QW[i])
  for j in range(min(5,h+1)):
   if sets[j]&pt:continue
   sets[j].update(pt)
   yield from rec(i+1,max(h,j+1),sets,seq+(j,))
   sets[j].difference_update(pt)
 yield from rec(0,0,[set() for _ in A],())

if __name__=='__main__':
 ctr=Counter();ql=0
 for ia,ib in product(tuple(norm_labels()),repeat=2):
  if len(set(zip(ia,ib)))!=len(QW):continue
  Q=tuple((a,b+5,*e) for a,b,e in zip(ia,ib,QW));ql+=1
  mu=sum(map(mask,Q));TT=[]
  for a,b,w in product(A,B,W):
   vv=(a,b,w); m=mask(vv)
   if not m&mu:TT.append((vv,m))
  gap=tuple(combinations(W,2))[-1]
  lifts=[()] + [(tuple((p,*gap)),) for p in (*A,*B) if not mask((p,*gap))&mu]
  for nt in lifts:
   used=sum(map(mask,nt)); compatible=[(t,p) for t,p in TT if not p&used]
   for T in range(len(nt),11):
    for tr in choose(compatible,T-len(nt)):
     test(solve(Q,nt,tr)); ctr[T]+=1
 print('FAV disjoint',ql,dict(sorted(ctr.items())))
