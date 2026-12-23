#!/usr/bin/env python3
import csv,json
from collections import Counter
from itertools import combinations

V=set(range(15)); A={0,1,4,6,8,9,14}; W=V-A

def colour_local(L,pre,banned):
    used=banned.copy(); answer=[-1]*len(L)
    def put(i,c):
        answer[i]=c
        for v in L[i]:used[v]^=1<<c
    for i,c in pre.items():
        assert all(not used[v]>>c&1 for v in L[i]);put(i,c)
    def solve(todo):
        if not todo:return True
        best=-1;sel=-1;ban=0
        for i in todo:
            b=0
            for v in L[i]:b|=used[v]
            score=b.bit_count()*4+len(L[i])
            if score>best:best=score;sel=i;ban=b
        remain=todo-{sel}
        for c in range(8):
            if ban>>c&1:continue
            put(sel,c)
            if solve(remain):return True
            put(sel,c);answer[sel]=-1
        return False
    assert solve(set(range(len(L)))-set(pre))
    return answer,used

def stage(T):
    PA=[t for t in T if set(t)<=A];PW=[t for t in T if set(t)<=W]
    marks=sorted((tuple(v for v in t if v in W), next(v for v in t if v in A),t) for t in T if len(A&set(t))==1)
    special,=(t for t in T if len(A&set(t))==2)
    def pure(P,X):
        owned={e for t in P for e in combinations(t,2)}
        return P+[e for e in combinations(sorted(X),2) if e not in owned]
    LA=pure(PA,A);aux=tuple(v for v in special if v in A)
    LW=[r for r,_,_ in marks]+[x for x in pure(PW,W) if x not in {r for r,_,_ in marks}]
    assert len(marks)==7
    cw,U=colour_local(LW,dict(enumerate(range(7))),[0]*15)
    r,=A-{a for _,a,_ in marks}
    s=next(v for v in sorted(W) if not (U[v]>>7&1))
    ban=[0]*15;ban[r]|=128
    for i,(_,v,_) in enumerate(marks):ban[v]|=1<<i
    ca,_=colour_local(LA,{},ban)
    out=[(l,c) for l,c in zip(LA,ca) if l!=aux]+[(l,c) for l,c in zip(LW[7:],cw[7:])]+[(t,i) for i,(_,_,t) in enumerate(marks)]
    ab=tuple(sorted((r,s)));out.append((ab,7))
    genuine={e for e in combinations(sorted(V),2) if not any(set(e)<=set(t) for t in T)}
    uv=lambda x,y:tuple(sorted((x,y)))
    G={e for e in genuine if len(set(e)&A)==1 and e!=ab}
    H=[0]*15
    for a,b in G:H[a]+=1;H[b]+=1
    high={v for v,d in enumerate(H) if d==7}
    f=list(sorted(A-set(special)))
    def saturate(i=0,wa=frozenset(),es=()):
        if i==len(f):return es if high<={v for e in es for v in e} else None
        u=f[i]
        for v in sorted(W-set(special)-wa):
            if uv(u,v) in G:
                M=saturate(i+1,wa|{v},es+(uv(u,v),))
                if M is not None:return M
        return saturate(i+1,wa,es) if u not in high else None
    M=saturate();assert M is not None
    out.append((special,8));out.extend((e,8) for e in M);G-=set(M)
    # Complete the residual to a 6-regular bipartite multigraph on 8+8 points.
    av=sorted(A)+[15];wv=sorted(W); rem=6; edges=Counter()
    for a in av:
        for b in wv:
            if uv(a,b) in G:edges[a,b]+=1
    actual=edges.copy();da=Counter();db=Counter()
    for (a,b),n in edges.items():da[a]+=n;db[b]+=n
    for a in av:
        for b in wv:
            n=min(rem-da[a],rem-db[b]);assert n>=0;edges[a,b]+=n;da[a]+=n;db[b]+=n
    assert all(da[a]==rem for a in av) and all(db[b]==rem for b in wv)
    for c in range(9,15):
        owner={}
        def aug(a,seen):
            for b in wv:
                if edges[a,b]<=0 or b in seen:continue
                seen.add(b)
                if b not in owner or aug(owner[b],seen):owner[b]=a;return True
            return False
        assert all(aug(a,set()) for a in av)
        for b,a in owner.items():
            edges[a,b]-=1
            if actual[a,b]:actual[a,b]-=1;out.append((uv(a,b),c))
    assert set(T)|genuine=={l for l,c in out} and len(out)==79
    return {'A':sorted(A),'AAW':special,'absorbed':ab,'matching_before_six':M,'colouring':sorted(out)}

if __name__=='__main__':
 for r in csv.DictReader(open('controls.tsv'),delimiter='\t'):
    T=[tuple(sorted(t)) for t in json.loads(r['13_literal_triples'])]
    print(json.dumps({'id':r['id'],**stage(T)},separators=(',',':')))
