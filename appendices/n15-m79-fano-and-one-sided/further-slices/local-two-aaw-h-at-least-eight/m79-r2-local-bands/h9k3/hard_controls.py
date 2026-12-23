"""Force disjoint pure W triangles and use both off-triangle W as contacts."""
from itertools import combinations
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
import json
from planner import PROFILES
from produce import produce
from verify import witness

def source():
    A=set(range(7));L=list(combinations(range(15),3));vv={t:i for i,t in enumerate(L,1)}
    occupied=[]
    for e in combinations(range(15),2):
        occupied.extend((-x,-y) for x,y in combinations([vv[t] for t in L if set(e)<=set(t)],2))
    ww={(7,8,9),(10,11,12)}
    p0=[(vv[t] if t in ww else -vv[t],) for t in L if t[0]>=7]
    p0+= [(-vv[t],) for t in L if t[2]<7]
    i=2100
    for pr in PROFILES:
        for tag,E in [('D', {(1,2,13),(3,4,14)}),('A-empty', {(1,6,13),(2,6,14)}),('A-other', {(1,2,13),(1,3,14)})]:
            base=occupied+p0+[(vv[t] if t in E else -vv[t],) for t in L if t[1]<7<=t[2]]
            mx=len(L)
            for a in sorted(A):
                C=CardEnc.equals([vv[t] for t in L if t[0]==a and t[1]>=7],pr[a],top_id=mx,encoding=EncType.seqcounter);base.extend(C.clauses);mx=max(mx,C.nv)
            with Cadical195(bootstrap_with=base) as s:
                assert s.solve()
                T=[L[v-1] for v in s.get_model() if 0<v<=len(L)]
            rec=dict(id=i,h=9,k=3,p=0,q=2,profile=pr,z=None,intersection=tag[0],triples=T)
            out=produce(rec)
            r=witness(rec,out);assert r['reserve_non7'];yield rec,out;i+=1

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as fi, open('hard-witnesses.jsonl','w') as wi:
        for r,o in source():
            for x,f in ((r,fi),(o,wi)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=f)
