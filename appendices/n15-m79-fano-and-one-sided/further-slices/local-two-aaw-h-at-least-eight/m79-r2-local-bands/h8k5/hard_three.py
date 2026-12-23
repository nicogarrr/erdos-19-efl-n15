#!/usr/bin/env python3
from itertools import combinations
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
from produce import produce
from verify import witness
import json

def cases():
    V=list(combinations(range(15),3));v={t:i for i,t in enumerate(V,1)}
    P=(4,3,1,0,0,0,0);E={(2,3,14),(4,5,13)};fixed=[(0,7,9),(0,8,10),(0,11,12),(0,13,14),(1,9,10)]
    base=[]
    for e in combinations(range(15),2):base.extend((-x,-y) for x,y in combinations([v[t] for t in V if set(e)<=set(t)],2))
    base+=[(v[t],) for t in fixed]+[(v[t] if t in E else -v[t],) for t in V if t[1]<7<=t[2]]
    for p in range(4):
        q=3-p;clauses=base.copy();mx=len(V)
        if q:clauses.append((v[(9,11,13)],))
        for ll,n in [([v[t] for t in V if t[2]<7],p),([v[t] for t in V if t[0]>=7],q)]+[([v[t] for t in V if t[0]==a and t[1]>=7],P[a]) for a in range(7)]:
            C=CardEnc.equals(ll,n,top_id=mx,encoding=EncType.seqcounter);clauses.extend(C.clauses);mx=max(mx,C.nv)
        with Cadical195(bootstrap_with=clauses) as sol:
            assert sol.solve();T=[V[j-1] for j in sol.get_model() if 0<j<=len(V)]
        r=dict(id=2590+p,h=8,k=5,p=p,q=q,triples=T,z=None,intersection='D',profile=P,force_lifts=[[(0,11,12),(1,9,10)],[(0,7,9)]],force_reserves=(11,7,8,12));o=produce(r);s=witness(r,o);assert s['three_def'] and s['YA']==3 and s['A_one_neighbor']==2
        yield r,o

if __name__=='__main__':
    with open('hard-three-fixtures.jsonl','w') as f,open('hard-three-witnesses.jsonl','w') as g:
        for r,o in cases():
            for x,h in ((r,f),(o,g)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=h)
