"""Target 3-deferral controls, including both A demands with one neighbour."""
from itertools import combinations
import json
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
from produce import produce
from verify import witness

def source():
    U=list(combinations(range(15),3));v={t:i for i,t in enumerate(U,1)};i=2300
    base=[]
    for e in combinations(range(15),2):base.extend((-x,-y) for x,y in combinations([v[t] for t in U if set(e)<=set(t)],2))
    pr=(4,3,1,1,1,0,0)
    required=[(0,7,9),(0,8,10),(0,11,12),(0,13,14),(1,9,10)]
    for q in (0,1):
        for typ,E in [('D', {(2,3,14),(5,6,13)}),('A',{(2,5,14),(5,6,13)}),('W',{(2,3,14),(5,6,14)})]:
            Wp={(9,11,13)} if q else set();p=1-q
            C=base+[(v[t],) for t in required]+[(v[t] if t in Wp else -v[t],) for t in U if t[0]>=7]+[(v[t] if t in E else -v[t],) for t in U if t[1]<7<=t[2]]
            specs=[([v[t] for t in U if t[2]<7],p)]+[([v[t] for t in U if t[0]==a and t[1]>=7],pr[a]) for a in range(7)];mx=len(U)
            for vv,n in specs:
                c=CardEnc.equals(vv,n,top_id=mx,encoding=EncType.seqcounter);C.extend(c.clauses);mx=max(mx,c.nv)
            with Cadical195(bootstrap_with=C) as s:
                assert s.solve();T=[U[j-1] for j in s.get_model() if 0<j<=len(U)]
            rec=dict(id=i,h=10,k=5,profile=pr,p=p,q=q,intersection=typ,z=None,triples=T,force_lifts=[[(0,11,12),(1,9,10)],[(0,7,9)]])
            out=produce(rec);r=witness(rec,out);assert r['three_def'];assert typ!='D' or r['A_one_neighbor']==2
            yield rec,out;i+=1

if __name__=='__main__':
    with open('hard-fixtures.jsonl','w') as fi, open('hard-witnesses.jsonl','w') as wi:
        for r,o in source():
            for x,f in ((r,fi),(o,wi)):print(json.dumps(x,sort_keys=True,separators=(',',':')),file=f)
