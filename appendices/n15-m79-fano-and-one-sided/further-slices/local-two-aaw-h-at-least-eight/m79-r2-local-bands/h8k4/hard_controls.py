"""Force b=3 equality: 3 high-high marks and exactly one mark per low W."""
from itertools import combinations
import json
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
from planner import PROFILES
from produce import produce
from verify import witness


def source():
    U=tuple(combinations(range(15),3));var={t:i for i,t in enumerate(U,1)};aa,hi,lo=set(range(7)),set(range(7,10)),set(range(10,15));i=2200
    hard=(((4,5,7),(5,6,8)),((4,5,7),(4,6,8)),((4,5,7),(3,6,8)),((4,5,7),(3,6,7)))
    base=[]
    for e in combinations(range(15),2):base.extend((-x,-y) for x,y in combinations([var[t] for t in U if set(e)<=set(t)],2))
    m=[t for t in U if t[0]<7<=t[1]]
    for pr in PROFILES:
        for p in (1,2,3,0):
            for exc in hard:
                E=set(exc);typ='A' if set(exc[0])&set(exc[1]) else 'D'
                clauses=base+[(var[t] if t in E else -var[t],) for t in U if t[1]<7<=t[2]];mx=len(U)
                specs=[([var[t] for t in U if t[2]<7],p),([var[t] for t in U if t[0]>=7],3-p)]
                specs+= [([var[t] for t in m if t[0]==a],pr[a]) for a in sorted(aa)]
                specs+= [([var[t] for t in m if w in t],1) for w in sorted(lo)]
                specs+= [([var[t] for t in m if t[1:]==e],1) for e in combinations(sorted(hi),2)]
                for z,b in specs:
                    C=CardEnc.equals(z,b,top_id=mx,encoding=EncType.seqcounter);clauses.extend(C.clauses);mx=max(mx,C.nv)
                with Cadical195(bootstrap_with=clauses) as s:
                    if not s.solve():continue
                    T=[U[v-1] for v in s.get_model() if 0<v<=len(U)]
                rec=dict(id=i,h=8,k=4,p=p,q=3-p,profile=pr,z=None,intersection=typ,triples=T)
                out=produce(rec);r=witness(rec,out)
                if r['b']==3 and r['target_low']==2 and r['XW']<=3:
                    yield rec,out;i+=1;break

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as fi, open('hard-witnesses.jsonl','w') as wi:
        for r,o in source():
            for x,f in ((r,fi),(o,wi)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=f)
