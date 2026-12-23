#!/usr/bin/env python3
from itertools import combinations
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
from produce import produce
from verify import witness
import json

def fixtures():
    T=list(combinations(range(15),3));vv={t:i for i,t in enumerate(T,1)}
    pure_W={(7,8,9),(7,10,11)};base=[]
    for e in combinations(range(15),2):base.extend((-a,-b) for a,b in combinations([vv[t] for t in T if set(e)<=set(t)],2))
    base.extend((vv[t] if t in pure_W else -vv[t],) for t in T if t[0]>=7)
    ids=[[vv[t] for t in T if t[2]<7],*[ [vv[t] for t in T if t[0]==a and t[1]>=7] for a in range(7)]]
    mx=len(T)
    for ll,b in zip(ids,[1,4,4,0,0,0,0,0]):
        C=CardEnc.equals(ll,b,top_id=mx,encoding=EncType.seqcounter);base.extend(C.clauses);mx=max(mx,C.nv)
    for i,(typ,E) in enumerate((('D',{(2,3,7),(4,5,8)}),('A',{(2,3,7),(2,4,8)}),('W',{(2,3,7),(4,5,7)})),2670):
        cnf=base+[(vv[t] if t in E else -vv[t],) for t in T if t[1]<7<=t[2]]
        with Cadical195(bootstrap_with=cnf) as sol:
            assert sol.solve();t=[T[k-1] for k in sol.get_model() if 0<k<=len(T)]
        r=dict(id=i,h=8,k=6,p=1,q=2,profile=[4,4,0,0,0,0,0],intersection=typ,z=None,triples=t)
        o=produce(r);s=witness(r,o);assert s['both_contacts_pure'] and s['legalpure']==(4 if typ=='W' else 3)
        yield r,o

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as f,open('hard-witnesses.jsonl','w') as g:
        for r,o in fixtures():
            for x,y in ((r,f),(o,g)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=y)
