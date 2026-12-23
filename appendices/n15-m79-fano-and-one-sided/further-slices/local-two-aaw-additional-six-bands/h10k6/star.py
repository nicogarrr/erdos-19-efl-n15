import json,sys
from itertools import combinations
from literal import solve,verify
from pathlib import Path

def domain():
    A=[0,1,2];B=[3,4,5,6];K={7,8,9,10};c=11;leaves=[12,13,14];W=range(7,15)
    Krows=[[(7,8),(9,10)],[(7,9),(8,10)],[(7,10),(8,9)]]
    T=[(a,*p) for a,row in zip(A,Krows) for p in row]+[(a,c,l) for a,l in zip(A,leaves)]
    pairs=[(i,j) for i,j in combinations(sorted(K|set(leaves)),2) if not(i in K and j in K)]
    for a in B[1:]:
      b,d=sorted(set(B[1:])-{a})
      for p in pairs:
        E=[*T,(B[0],a,c),(b,d,c),(B[0],*p)];used={q for e in E for q in combinations(e,2)}
        for v in [range(7),W]:
          for t in combinations(v,3):
            if not any(q in used for q in combinations(t,2)):
              yield dict(id=f'k4s-{a}-{p[0]}{p[1]}-'+'.'.join(map(str,t)),triples=sorted([*E,t]))
if __name__=='__main__':
 mode=sys.argv[1];rows=list(domain());assert len(rows)==len(set(tuple(r['triples']) for r in rows))
 if mode=='verify':
  certs=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(rows)==len(certs)
  for r,c in zip(rows,certs):verify(r,c)
  A=sum(1 for r in rows for t in r['triples'] if all(v<7 for v in t));print(f'PASS {len(rows)} distinct star geometries and literal 79-line witnesses; AAA={A}, WWW={len(rows)-A}')
 else:
  for r in rows:
   if mode=='solve':
    w=solve(r);verify(r,w);r=w
   print(json.dumps(r,separators=(',',':')))
