import json,sys
from itertools import combinations
from literal import solve,verify
from pathlib import Path

def domain():
    A=[0,1,2];B=[3,4,5,6];K={7,8,9,10};c=11;leaves=[12,13,14]
    Krows=[[(7,8),(9,10)],[(7,9),(8,10)],[(7,10),(8,9)]]
    T=[(a,*p) for a,row in zip(A,Krows) for p in row]+[(a,c,l) for a,l in zip(A,leaves)]
    pairs=[(i,j) for i,j in combinations(sorted(K|set(leaves)),2) if not(i in K and j in K)]
    for a in B[1:]:
      b,d=sorted(set(B[1:])-{a})
      for p,q in combinations(pairs,2):
        if set(p)&set(q):continue
        yield dict(id=f'k4s-{a}-{p[0]}{p[1]}-{q[0]}{q[1]}',triples=sorted([*T,(B[0],a,c),(b,d,c),(B[0],*p),(B[0],*q)]))
if __name__=='__main__':
 mode=sys.argv[1];rows=list(domain());assert len(rows)==len(set(tuple(r['triples']) for r in rows))==144
 if mode=='verify':
  certs=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(rows)==len(certs)
  for r,c in zip(rows,certs):verify(r,c)
  print('PASS 144 distinct star geometries and literal 79-line witnesses')
 else:
  for r in rows:
   if mode=='solve':
    w=solve(r);verify(r,w);r=w
   print(json.dumps(r,separators=(',',':')))
