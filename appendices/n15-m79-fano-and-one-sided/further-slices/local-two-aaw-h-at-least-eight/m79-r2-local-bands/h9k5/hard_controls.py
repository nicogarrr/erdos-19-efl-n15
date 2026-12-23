"""Target b=4 and four possible W6 before reservation."""
from itertools import combinations
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
import json
from produce import produce
from verify import witness

def cases():
    T=list(combinations(range(15),3));V={t:i for i,t in enumerate(T,1)};i=2400
    P=(3,3,2,1,0,0,0);hi=range(7,11);outer=((0,7,11),(0,8,12),(1,9,13),(1,10,14),(0,9,10),(1,7,8));M=[t for t in T if t[0]<7<=t[1]]
    C=[]
    for e in combinations(range(15),2):C.extend((-a,-b) for a,b in combinations([V[t] for t in T if set(e)<=set(t)],2))
    for p in (0,1,2):
        for E in ({(3,4,7),(5,6,8)},{(4,5,7),(4,6,8)}):
            q=2-p;CNF=C+[(V[t] if t in E else -V[t],) for t in T if t[1]<7<=t[2]]+[(V[t],) for t in outer];mx=len(T)
            spec=[([V[t] for t in M if t[0]==a],P[a]) for a in range(7)]
            spec+= [([V[t] for t in M if t[1] in hi and t[2] in hi],5)];spec+= [([V[t] for t in T if t[-1]<7],p),([V[t] for t in T if t[0]>=7],q)]
            for ids,n in spec:
                z=CardEnc.equals(ids,n,top_id=mx,encoding=EncType.seqcounter);CNF.extend(z.clauses);mx=max(mx,z.nv)
            with Cadical195(bootstrap_with=CNF) as sol:
                if not sol.solve():continue
                rr=[T[j-1] for j in sol.get_model() if 0<j<=len(T)]
            e,f=sorted(E);typ='A' if set(e)&set(f) else 'D'
            rec=dict(id=i,h=9,k=5,p=p,q=q,profile=P,z=None,intersection=typ,triples=rr);out=produce(rec);stats=witness(rec,out)
            assert stats['target_low'] and stats['b']==4 and stats['XW']<=3
            yield rec,out;i+=1

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as fi, open('hard-witnesses.jsonl','w') as wi:
        for r,o in cases():
            for x,f in ((r,fi),(o,wi)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=f)
