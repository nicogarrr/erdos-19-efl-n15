from itertools import product
from pathlib import Path
from collections import Counter
from verify import A,W,geometry,verify
from slots import slotcolours
from helpers import mc,deg
import json,sys

def covering(G,Areq,Wreq,allowA):
    opt={a:sorted(w for b,w in G if a==b) for a in allowA}; av=sorted(allowA,key=lambda a:(a not in Areq,len(opt[a]),a))
    def dfs(i,req,seen,path):
        if len(req)>len(av)-i:return None
        if i==len(av):return path if not req else None
        a=av[i]
        if a not in Areq and (r:=dfs(i+1,req,seen,path)) is not None:return r
        for b in opt[a]:
            if b not in seen and (r:=dfs(i+1,req-{b},seen|{b},path+[(a,b)])) is not None:return r
    return dfs(0,set(Wreq),set(),[])

def produce(rec):
    _,exc,H,G,Ia,Iw,p=geometry(rec);assert sorted(p,reverse=True)==[4,3,2,2,0,0,0]
    a=p.index(4);b=p.index(3);u={i for i,x in enumerate(p) if not x};rows=[[t for t in H if t[0]==i] for i in range(7)]
    if b in exc[1] and b not in exc[0]:exc.reverse()
    l=b if b not in exc[1] else next(j for j in A if p[j]==2 and j not in exc[1]);f=next(t for t in rows[l] if exc[1][2] not in t)
    g=next(t for t in rows[a] if not set(t)&set(f+exc[1]));j=next(t for t in rows[a] if t!=g and exc[0][2] not in t);lift=[(j,),(f,g)];sp=[(e,*k) for e,k in zip(exc,lift)]
    blocked=[set().union(*(set(t) for t in h)) for h in sp];Q=W-blocked[1];assert len(Q)==3
    R=covering({t for t in G if t[1] not in Q},u,set(),u);assert R is not None;G0=G-set(R);d=deg(G0)
    prev={v for v in A|W if d[v]>=7 or d[v]==6 and v in blocked[1]};assert not prev&blocked[0]
    M=covering({t for t in G0 if not set(t)&blocked[0]},prev&A,prev&W,A-blocked[0]);assert M is not None;G1=G0-set(M)
    nxt={v for v in A|W if deg(G1)[v]==6};assert not nxt&blocked[1];N=covering({t for t in G1 if not set(t)&blocked[1]},nxt&A,nxt&W,A-blocked[1]);assert N is not None
    C=slotcolours(sorted(set(H)-{j,f,g}),Ia,Iw,u);assert C is not None
    rest=sorted(G1-set(N));assert max(deg(rest).values(),default=0)<=5
    C.update({t:7 for t in R});C.update({t:8 for t in (*sp[0],*M)});C.update({t:9 for t in (*sp[1],*N)});C.update(zip(rest,[10+c for c in mc(rest,5)]))
    w=dict(id=rec['id'],lines=list(C),colours=list(C.values()),reserve=R,special_lifts=lift,matching8=M,matching9=N);verify(rec,w);return w
if __name__=='__main__':
    for s in Path(sys.argv[1]).read_text().splitlines():print(json.dumps(produce(json.loads(s)),separators=(',',':')))
