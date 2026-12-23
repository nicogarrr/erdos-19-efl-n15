from itertools import combinations
from collections import Counter
from pathlib import Path
import json,sys
A=set(range(7));W=set(range(7,15));V=A|W

def pairs(t):return set(combinations(sorted(t),2))

def geometry(rec):
    T=[tuple(sorted(t)) for t in rec['triples']];p=[e for t in T for e in pairs(t)];assert len(T)==13 and all(len(t)==len(set(t))==3 and set(t)<=V for t in T);assert len(p)==len(set(p))==39
    h=sorted(t for t in T if len(set(t)&A)==1);r=sorted(t for t in T if len(set(t)&A)==2); assert len(h)==11 and len(r)==2
    rows=Counter(t[0] for t in h);assert len(rows)==7;profile=[rows[x] for x in range(7)];genuine=pairs(V)-set(p);G={e for e in genuine if set(e)&A and set(e)&W};Ia=sorted(genuine&pairs(A));Iw=sorted(genuine&pairs(W));return T,r,h,G,Ia,Iw,profile

def verify(r,cert):
    T,e,h,G,Ia,Iw,p=geometry(r); L=[tuple(sorted(t)) for t in cert['lines']]; C=cert['colours'];assert len(L)==len(C)==len(set(L))==79 and set(L)==set(T+Ia+Iw)|G
    assert all(0<=c<15 for c in C) and all(x!=y or not set(a)&set(b) for (a,x),(b,y) in combinations(zip(L,C),2));d=dict(zip(L,C)); assert set(d[t] for t in e)=={8,9}
    extras=[tuple(sorted(t)) if t is not None else None for t in cert['special_lifts']];assert extras[0] is not None and all(d[t]==8+i for i,t in enumerate(extras) if t)
    assert all(d[t]<8 for t in h if t not in extras)
    M=[{tuple(sorted(t)) for t in cert[f'matching{i}']} for i in (8,9)];assert not M[0]&M[1] and all(d[t]==i for i,m in zip((8,9),M) for t in m)
    assert all(d[t]>=10 for t in G-M[0]-M[1]);assert max(Counter(v for t in G-M[0]-M[1] for v in t).values(),default=0)<=5

if __name__=='__main__':
    J=[json.loads(l) for l in Path(sys.argv[1]).read_text().splitlines()];D=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(J)==len(D)==12
    for a,b in zip(J,D):assert a['id']==b['id'];verify(a,b)
    print('PASS, 12 literal proper 79-line witnesses, all four profiles and three exception intersection types')
