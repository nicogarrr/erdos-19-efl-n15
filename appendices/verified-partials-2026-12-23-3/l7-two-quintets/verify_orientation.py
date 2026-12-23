#!/usr/bin/env python3
from collections import Counter
import sys
cnt=Counter()
for ln in open(sys.argv[1]):
 n,k,*v=map(int,ln.split()); assert n==7; C=v[:k];a=v[k:]
 S=C+sum(([1<<i]*x for i,x in enumerate(a)),[])
 L=[{p for p,s in enumerate(S) if s>>i&1} for i in range(7)]
 A,B=[q for q in L if len(q)==5]
 if A&B:cnt['secant']+=1
 else:
  W=set(range(15))-(A|B)
  extra=[q for q in L if len(q)<5]
  if all(q<=W or (len(q)==3 and len(q&A)==len(q&B)==len(q&W)==1) for q in extra):cnt['disjoint transversal-only + torso (overlap prior)']+=1
  else:cnt['disjoint at least one elevated nontransversal']+=1
assert cnt=={'secant':199599,'disjoint transversal-only + torso (overlap prior)':413,'disjoint at least one elevated nontransversal':40325}
print(cnt,sum(cnt.values()))
