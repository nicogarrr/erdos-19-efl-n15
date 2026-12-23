from itertools import combinations
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
from produce import produce
from verify import witness
import json
T=list(combinations(range(15),3));V={t:i for i,t in enumerate(T,1)};B=[]
for e in combinations(range(15),2):B.extend((-a,-b) for a,b in combinations([V[t] for t in T if set(e)<=set(t)],2))
E={(3,4,7),(5,6,8)}
B.extend((V[t] if t in E else -V[t],) for t in T if t[1]<7<=t[2]);B.append((V[(2,7,8)],))
with open('hard-fixtures.jsonl','w') as f,open('hard-witnesses.jsonl','w') as g:
 for p in range(3):
    C=B.copy();mx=len(T)
    for vv,b in [([V[t] for t in T if t[-1]<7],p),([V[t] for t in T if t[0]>=7],2-p)]+[([V[t] for t in T if t[0]==a and t[1]>=7],n) for a,n in enumerate((4,4,1,0,0,0,0))]:
        z=CardEnc.equals(vv,b,top_id=mx,encoding=EncType.seqcounter);C.extend(z.clauses);mx=max(mx,z.nv)
    with Cadical195(bootstrap_with=C) as S:
        assert S.solve();raw=[T[i-1] for i in S.get_model() if 0<i<=len(T)]
    r=dict(id=2800+p,h=9,k=6,p=p,q=2-p,intersection='D',z=None,profile=[4,4,1,0,0,0,0],triples=raw);o=produce(r);assert witness(r,o)
    for x,y in ((r,f),(o,g)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=y)
