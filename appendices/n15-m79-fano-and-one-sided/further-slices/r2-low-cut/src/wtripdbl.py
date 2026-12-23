from pathlib import Path
import json,sys
from itertools import combinations
from wstress import search_colors

P=tuple(combinations(range(8),2))

def get(pure):
 owned={e for s in pure for e in combinations(s,2)};free=tuple(x for x in P if x not in owned);L=sorted(set(free)|set(pure));J={t:i for i,t in enumerate(L)};WB=[set(x) for x in free]
 d=[tuple(J[u] for u in r) for r in combinations(free,2) if set(r[0]).isdisjoint(r[1])]
 t=[tuple(J[u] for u in r) for r in combinations(free,3) if len(set(sum(r,())))==6]
 return L,d,t

def witness(L,f):
 assert len(L)==len(f) and all(0<=c<8 for c in f); S=set()
 for t,k in zip(L,f):
  for v in t:assert (v,k) not in S;S.add((v,k))

def run(src, mode):
 z=[json.loads(l) for l in Path(src).read_text().splitlines()];assert len(z)==14
 for row in z:
  oy=tuple(map(tuple,row['pure']));L,d,t=get(oy);B=list(row['bank']);start=len(B)
  for f in B:witness(L,f)
  # Compute witness coverage as bit masks on every slot-pair.
  C={(i,j):sum(1<<k for k,f in enumerate(B) if f[i]!=f[j]) for i,j in combinations(range(len(L)),2)};n=0;neg=0
  for a,b,c in t:
   tmask=(1<<a)|(1<<b)|(1<<c);marks=C[a,b]&C[a,c]&C[b,c]
   for u,v in d:
    if tmask&((1<<u)|(1<<v)):continue
    n+=1
    if marks&C[u,v]:continue
    if mode=='verify':raise ValueError(('missing',oy,[L[i] for i in (a,b,c,u,v)]))
    f=search_colors(L,[(a,b),(a,c),(b,c),(u,v)])
    if f is None:
     neg+=1;print(('unsat',oy,[L[i] for i in (a,b,c,u,v)]),file=sys.stderr);continue
    witness(L,f);assert len({f[a],f[b],f[c]})==3 and f[u]!=f[v]
    bit=1<<len(B);B.append(f)
    for i,j in C:
     if f[i]!=f[j]:C[i,j]|=bit
    marks=C[a,b]&C[a,c]&C[b,c]
  if mode=='verify':assert n==row['checked'] and not row['unsat'];print(len(oy),n,len(B));continue
  print(json.dumps(dict(pure=oy,bank=B,checked=n,added=len(B)-start,unsat=neg),separators=(',',':')))
if __name__=='__main__':run(sys.argv[2],sys.argv[1])
