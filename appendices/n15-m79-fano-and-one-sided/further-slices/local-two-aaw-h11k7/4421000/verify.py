from itertools import combinations
from collections import Counter
from pathlib import Path
import json,sys
A=set(range(7));W=set(range(7,15));V=A|W

def pairs(t):return set(combinations(sorted(t),2))

def geometry(rec):
    T=[tuple(sorted(t)) for t in rec['triples']];p=[e for t in T for e in pairs(t)];assert len(T)==13 and all(len(t)==len(set(t))==3 and set(t)<=V for t in T);assert len(p)==len(set(p))==39
    h=sorted(t for t in T if len(set(t)&A)==1);r=sorted(t for t in T if len(set(t)&A)==2); assert len(h)==11 and len(r)==2
    rows=Counter(t[0] for t in h);assert len(rows)==4;profile=[rows[x] for x in range(7)];genuine=pairs(V)-set(p);G={e for e in genuine if set(e)&A and set(e)&W};Ia=sorted(genuine&pairs(A));Iw=sorted(genuine&pairs(W));return T,r,h,G,Ia,Iw,profile

def verify(r,cert):
    T,e,h,G,Ia,Iw,p=geometry(r); L=[tuple(sorted(t)) for t in cert['lines']]; C=cert['colours'];assert len(L)==len(C)==len(set(L))==79 and set(L)==set(T+Ia+Iw)|G
    assert all(0<=c<15 for c in C) and all(x!=y or not set(a)&set(b) for (a,x),(b,y) in combinations(zip(L,C),2));d=dict(zip(L,C));assert sorted(d[t] for t in e)==[8,9]
    RV={tuple(t) for t in cert['reserve']};assert len(RV)==3 and {t[0] for t in RV}=={v for v in A if p[v]==0} and len({t[1] for t in RV})==3 and all(t in G and d[t]==7 for t in RV)
    off=[[tuple(sorted(t)) for t in row] for row in cert['special_lifts']];assert all(t in h and d[t]==i for i,row in zip((8,9),off) for t in row)
    M=[{tuple(sorted(t)) for t in cert[f'matching{i}']} for i in (8,9)];assert not M[0]&M[1] and all(d[t]==i for i,m in zip((8,9),M) for t in m)
    assert all(d[t]>=10 for t in G-M[0]-M[1]-RV);assert max(Counter(v for t in G-M[0]-M[1]-RV for v in t).values(),default=0)<=5

if __name__=='__main__':
    J=[json.loads(l) for l in Path(sys.argv[1]).read_text().splitlines()];D=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(J)==len(D)>0
    for a,b in zip(J,D):assert a['id']==b['id'];verify(a,b)
    print('PASS',len(J),'literal proper 79-line witnesses')
