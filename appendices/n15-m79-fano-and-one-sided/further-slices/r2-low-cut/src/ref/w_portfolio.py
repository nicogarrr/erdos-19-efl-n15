import sys,json
from itertools import combinations
from pathlib import Path
from w_domain import all_topologies,P

def setup(T):
 owned={e for t in T for e in combinations(t,2)};E=[p for p in P if p not in owned];L=sorted(set(E)|set(T));i={e:j for j,e in enumerate(L)}
 sets=[(a,b) for a,b in combinations(E,2) if not set(a)&set(b)]
 def tests():
  for X in sets: yield ((i[X[0]],i[X[1]]),)
  for X,Y in combinations(sets,2):
   if not set(X)&set(Y):yield ((i[X[0]],i[X[1]]),(i[Y[0]],i[Y[1]]))
  for R in combinations(E,3):
   if len({v for p in R for v in p})==6:yield tuple((i[a],i[b]) for a,b in combinations(R,2))
 return L,tests

def check(L,c):
 assert len(L)==len(c) and all(0<=h<8 for h in c)
 assert all(c[i]!=c[j] or not set(L[i])&set(L[j]) for i,j in combinations(range(len(L)),2))

def solver(L,C):
 from pysat.solvers import Cadical195
 V=[[8*i+h+1 for h in range(8)] for i in range(len(L))];cl=list(V)
 for v in V:cl.extend((-x,-y) for x,y in combinations(v,2))
 for i,j in combinations(range(len(L)),2):
  if set(L[i])&set(L[j]) or (i,j) in C:cl.extend((-x,-y) for x,y in zip(V[i],V[j]))
 cl.extend([V[i][h]] for h,i in enumerate(i for i,t in enumerate(L) if 0 in t))
 with Cadical195(bootstrap_with=cl) as sat:
  assert sat.solve();return [(x-1)%8 for x in sat.get_model() if x>0]

def run(mode):
 if mode=='verify':
  db=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()]
 for k,T in enumerate(all_topologies()):
  L,tests=setup(T);bank=[] if mode=='solve' else db[k]['bank'];n=[0,0,0]
  for c in bank:check(L,c)
  for conf in tests():
   n[len(conf)-1]+=1
   if not any(all(c[a]!=c[b] for a,b in conf) for c in bank):
    assert mode=='solve',(k,conf);c=solver(L,conf);check(L,c);assert all(c[a]!=c[b] for a,b in conf);bank.append(c)
  if mode=='solve':print(json.dumps(dict(k=k,pure=T,bank=bank,n=n),separators=(',',':')))
  else:assert len(db)>k and db[k]['k']==k and [list(t) for t in T]==db[k]['pure'] and n==db[k]['n'];print(k,len(T),n,len(bank))
if __name__=='__main__':run(sys.argv[1])
