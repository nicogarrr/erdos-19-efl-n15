#!/usr/bin/env python3
from itertools import combinations
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
from produce import produce
from verify import witness
import json

def cases():
    T=list(combinations(range(15),3));V={t:i for i,t in enumerate(T,1)};np=len(T);i=2500
    pattern=[(0,7,11),(0,8,12),(0,9,10),(1,9,13),(1,10,14),(1,7,8),(2,7,9),(2,8,10)]
    base=[]
    for e in combinations(range(15),2):base.extend((-a,-b) for a,b in combinations([V[t] for t in T if set(e)<=set(t)],2))
    base.extend([(V[t] if t in pattern else -V[t],) for t in T if t[0]<=6<t[1]])
    for p in range(4):
        for key,E in [('D',{(3,4,7),(5,6,8)}),('A',{(3,4,7),(4,5,8)}),('W',{(3,4,7),(5,6,7)})]:
            q=3-p;CNF=base+[(V[t] if t in E else -V[t],) for t in T if t[1]<=6<t[2]];mx=np
            for ids,b in [([V[t] for t in T if t[-1]<7],p),([V[t] for t in T if t[0]>=7],q)]:
                z=CardEnc.equals(ids,b,top_id=mx,encoding=EncType.seqcounter);CNF.extend(z.clauses);mx=max(mx,z.nv)
            with Cadical195(bootstrap_with=CNF) as sol:
                assert sol.solve();rr=[T[j-1] for j in sol.get_model() if 0<j<=np]
            r=dict(id=i,h=8,k=5,p=p,q=q,triples=rr,z=None,intersection=key,profile=[3,3,2,0,0,0,0]);o=produce(r);stats=witness(r,o)
            assert stats['target_low']==1 and stats['b']==4
            yield r,o;i+=1

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as fi, open('hard-witnesses.jsonl','w') as wi:
        for r,o in cases():
            for x,f in ((r,fi),(o,wi)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=f)
