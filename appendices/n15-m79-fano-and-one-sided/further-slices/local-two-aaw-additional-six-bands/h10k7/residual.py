from itertools import combinations
from literal import solve,verify
from pathlib import Path
import json,sys

def domain():
 Q=[(0,1),(2,3),(4,5),(6,7)];T=[[(2,4),(3,5),(0,6)],[(2,5),(3,4),(0,7)]];M=[(a,*[w+7 for w in sorted(e)]) for a,row in enumerate((Q,*T)) for e in row];Z=[*M,(3,4,7),(5,6,7)];owned={p for e in Z for p in combinations(e,2)}
 for v in (range(7),range(7,15)):
  for t in combinations(v,3):
   if any(p in owned for p in combinations(t,2)):continue
   yield dict(id='443r-'+'-'.join(map(str,t)),triples=sorted([*Z,t]))
if __name__=='__main__':
 mode=sys.argv[1];D=list(domain());assert len(D)==len({tuple(r['triples']) for r in D})
 if mode=='verify':
  J=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(J)==len(D)
  for g,w in zip(D,J):verify(g,w)
  print('PASS',len(J),'literal residual witnesses, pure A/W',sum(all(v<7 for v in t) for r in D for t in r['triples']),sum(all(v>=7 for v in t) for r in D for t in r['triples']))
 else:
  for g in D:
   if mode=='solve':w=solve(g);verify(g,w);g=w
   print(json.dumps(g,separators=(',',':')))
