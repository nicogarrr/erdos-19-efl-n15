"""Deterministic b=4 equality controls: saturate all six high-high pairs."""
from itertools import combinations
from collections import defaultdict
from pathlib import Path
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
import json
from produce import produce
from verify import witness
from planner import PROFILES
from core import A,W


def stream():
    i=2000
    selected={}
    for p in (0,1):
        for pr in PROFILES:
            L=list(combinations(range(15),3));vv={t:i for i,t in enumerate(L,1)}
            hi=(7,8,9,10);lo=(11,12,13,14);must=set(combinations(hi,2))|set(zip(hi,lo))
            triples=[t for t in L if len(set(t)&A)!=1 or t[1:] in must]
            clauses=[]
            for e in combinations(range(15),2):
                clauses.extend((-a,-b) for a,b in combinations([vv[t] for t in triples if set(e)<=set(t)],2))
            clauses.extend([[-vv[t]] for t in L if t not in triples]);mx=len(L)
            limits=[([vv[t] for t in L if t[-1] in A],p),([vv[t] for t in L if t[0] in W],1-p)]
            limits.extend(([vv[t] for t in L if t[0]==a and t[1] in W],pr[a]) for a in sorted(A))
            for ll,b in limits:
                c=CardEnc.equals(ll,b,top_id=mx,encoding=EncType.seqcounter);clauses.extend(c.clauses);mx=max(mx,c.nv)
            aa=[t for t in L if t[1] in A and t[-1] in W]
            with Cadical195(bootstrap_with=clauses) as s:
                eps=[e for e in combinations(sorted(A),2) if all(pr[a]<4 for a in e)]
                for e,f in combinations(eps,2):
                    for roots in ((7,8),(7,7),(8,7)):
                        E={e+(roots[0],), f+(roots[1],)}
                        if len(set(e)&set(f)) and roots[0]==roots[1]:continue
                        typ='A' if set(e)&set(f) else 'W' if roots[0]==roots[1] else 'D'
                        if not s.solve(assumptions=[vv[t] if t in E else -vv[t] for t in aa]):continue
                        T=[L[v-1] for v in s.get_model() if 0<v<=len(L)]
                        r=dict(id=i,h=10,k=4,p=p,q=1-p,profile=pr,z=None,intersection=typ,triples=T)
                        o=produce(r); stats=witness(r,o)
                        assert stats['b']==4
                        key=(p,pr,typ)
                        score=(stats['XW'],stats['liftW6'],stats['empty6_second'],stats['XA'])
                        if key not in selected or score>selected[key][0]: selected[key]=(score,r,o)
    for key,(_,r,o) in sorted(selected.items()):
        r['id']=o['id']=i;i+=1;yield r,o

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as fi, open('hard-witnesses.jsonl','w') as wi:
        for r,o in stream():
            for x,f in ((r,fi),(o,wi)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=f)
