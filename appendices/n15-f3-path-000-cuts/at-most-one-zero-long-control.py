#!/usr/bin/env python3
'''Literal checks for F3 path (0,0,0) with at most one long zero line. Keep the disjoint helper adjacent.'''
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import runpy

helper=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,degrees=(helper[k] for k in ('matching','degrees'))
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
xB,xC,y,z=11,12,13,14
anchors=(set(A)|{xB,xC},set(B)|{xB},set(C)|{xC})
BC=set(product(B,C));AX=set(product((xB,),C))|set(product((xC,),B));AV=set(product(A,B+C))
PAL=set(range(15)); ext={y,z}; X={xB,xC}; mandatory={0,1,2}; factors={3,4,5};delta=6;ordinary=set(range(7,15))

def norm(e):return tuple(sorted(e))

def run(groups,stats,flip=False):
    F=list(map(frozenset,groups));ap={e for Q in anchors for e in combinations(sorted(Q),2)}
    fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not ap&fp
    assert all(Q&ext and 2<=len(Q)<=4 for Q in F)
    assert all(norm((c,v)) in fp for c in ext for v in range(15) if c!=v)
    zero_long=[Q for Q in F if len(Q)>2 and Q&set(A)]
    assert len(zero_long)<=1 and all(len(Q&set(A))==1 for Q in zero_long)
    H=BC-fp;U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    def paint(Q,k):
        assert all(k not in U[v] for v in Q),(Q,k,F,U)
        for v in Q:U[v].add(k)
    CC=C[::-1] if flip else C
    Gparts=[{(B[i],CC[(i+j)%4]) for i in range(4)}&H for j in range(4)]
    for E,k in zip(sorted(Gparts,key=len,reverse=True),(0,3,4,5)):
        for e in E:paint(e,k)
    assigned=set();A_pairs={c:{v for v in A if frozenset((v,c)) in F} for c in (y,z)}
    if zero_long:
        Q,=zero_long; (w,)=Q&set(A);paint(Q,delta);assigned.add(Q)
        todo=sorted(ext-Q);other={c:min(A_pairs[c]-{w}) for c in todo}
    else:other={y:A[0],z:A[1]}
    for c,w in other.items():
        paint((c,w),delta);assigned.add(frozenset((c,w)));A_pairs[c].remove(w)
    YY=sorted(A_pairs[y]);ZZ=sorted(A_pairs[z]);assert len(YY)==len(ZZ)==2
    PP=dict(zip(YY,(1,2)));RR=next(P for P in permutations((1,2)) if all(PP.get(w)!=k for w,k in zip(ZZ,P)))
    for c,P in ((y,PP.items()),(z,zip(ZZ,RR))):
        for w,k in P:paint((c,w),k);assigned.add(frozenset((c,w)))
    yz=next(Q for Q in F if ext<=Q);yz_col=None
    if yz in assigned:stats['yz δ']=stats['yz δ']+1
    else:
        yz_col=(0 if len(yz)==2 else 3 if not yz&set(B+C) else min(ordinary))
        paint(yz,yz_col);assigned.add(yz);stats['yz color '+str(yz_col)]+=1
    palette=ordinary-{yz_col};x_seen={11:set(),12:set()}
    for c in (y,z):
        V=sorted((Q for Q in F if len(Q)>2 and c in Q and Q not in assigned),key=lambda Q:tuple(sorted(Q)))
        L={i:palette-set.union(set(),*(U[v] for v in Q))-set.union(set(),*(x_seen[xB+xC-v] for v in Q&X)) for i,Q in enumerate(V)}
        assert all(len(L[i])>=4 for i in L)
        for n in range(1,len(V)+1):
            for S in combinations(range(len(V)),n):
                assert len(set.union(set(),*(L[i] for i in S)))>=n
                stats['long-line Hall subsets']+=1
        M=matching({(i,k) for i in L for k in L[i]});assert len(M)==len(V)
        for i,k in M:
            Q=V[i];paint(Q,k);assigned.add(Q)
            for v in Q&X:x_seen[v].add(k)
    assert not x_seen[xB]&x_seen[xC]
    fac=sorted(factors-{yz_col})
    for c,v in product((y,z),(xB,xC)):
        Q=frozenset((c,v))
        if Q in F:paint(Q,fac[(int(c==z)+int(v==xC))%2]);assigned.add(Q)
    for c in (y,z):
        V=[v for v in B+C if frozenset((v,c)) in F]
        K=ordinary-U[c];L={v:K-U[v] for v in V}
        if len(V)==len(K):stats['tight exterior degree']+=1
        for n in range(1,len(V)+1):
            for S in combinations(V,n):
                assert len(set.union(set(),*(L[i] for i in S)))>=n
                stats['exterior Hall subsets']+=1
        M=matching({(v,k) for v in V for k in L[v]});assert len(M)==len(V)
        for v,k in M:paint((v,c),k);assigned.add(frozenset((v,c)))
    assert assigned==set(F)
    V=sorted(e for e in AX if norm(e) not in fp);L={i:PAL-U[x]-U[v] for i,(x,v) in enumerate(V)}
    for n in range(1,len(V)+1):
        for S in combinations(range(len(V)),n):
            assert len(set.union(set(),*(L[i] for i in S)))>=n
            stats['global intersection Hall subsets']+=1
    M=matching({(i,k) for i in L for k in L[i]});assert len(M)==len(V)
    for i,k in M:paint(V[i],k)
    P=PAL-mandatory-{delta}; L={v:P-U[v] for v in B+C}
    assert all(len(L[v])>=5 for v in L)
    for n in range(1,9):
        for S in combinations(B+C,n):
            cnt=Counter(k for v in S for k in L[v])
            O=sum(min(3,cnt[k]) for k in ordinary)
            assert sum(min(3,q) for q in cnt.values())>=3*n
            if n>=6 and O<3*n:stats['factor rescue at size '+str(n)]+=1
            stats['triple Hall subsets']+=1
    arcs={}; source,sink=99,98
    def arc(u,v,q):arcs[u,v]=q;arcs[v,u]=0
    for v in B+C:
        arc(source,v,3)
        for k in L[v]:arc(v,20+k,1)
    for k in P:arc(20+k,sink,3)
    for _ in range(24):
        pred={source:None}; walk=[source]
        for u in walk:
            for (i,v),cap in arcs.items():
                if i==u and cap and v not in pred:pred[v]=u;walk.append(v)
            if sink in pred:break
        assert sink in pred
        v=sink
        while v!=source:
            u=pred[v];arcs[u,v]-=1;arcs[v,u]+=1;v=u
    E={(v,k) for v in B+C for k in L[v] if arcs[20+k,v]}
    # Complete the 3-regular bipartite incidence graph on equally many vertices.
    NN=len(P);left=list(B+C)+list(range(30,30+NN-len(B+C)));right=sorted(P)
    degL=Counter(v for v,k in E);degR=Counter(k for v,k in E)
    addL=[v for v in left for _ in range(3-degL[v])];addR=[k for k in right for _ in range(3-degR[k])]
    W=Counter(E);W.update(zip(addL,addR))
    for a in A:
        M=matching(set(W));assert len(M)==NN
        for v,k in M:
            W[v,k]-=1
            if not W[v,k]:del W[v,k]
            if (v,k) in E and (a,v) in AV-fp:paint((a,v),k)
    allpairs=set(combinations(range(15),2))-ap-fp
    want=degrees(allpairs)+degrees(F)+degrees(anchors)
    assert all(len(U[v])==want[v] for v in range(15))
    stats['spaces']+=1;stats['zero long '+str(len(zero_long))]+=1;stats['H_e '+str(len(BC&fp))]+=1

def fixtures():
    rng=Random(20261222)
    fixed=[[],[{y,z,0}],[{y,z,11}],[{y,z,4}],[{y,z,4,8}],[{y,z,0,8}],[{y,0,4,8}],
           [{y,3,7},{y,4,8},{y,5,9},{y,6,10},{z,3,8},{z,4,7},{z,5,10},{z,6,9}]]
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    for g in fixed:yield complete(g)
    for i in range(2300):
        groups=[]
        if i%5==1:groups=[{y,z,rng.choice(A)}]
        if i%5==2:groups=[{y,z,rng.choice(tuple(X))}]
        if i%5==3:groups=[{y,z,rng.choice(B),rng.choice(C)}]
        if i%5==4:groups=[{rng.choice((y,z)),rng.choice(A),rng.choice(B),rng.choice(C)}]
        used={e for Q in [*anchors,*groups] for e in combinations(sorted(Q),2)}
        for c in (y,z):
            V={v for v in range(3,13) if norm((v,c)) not in used}
            while True:
                opts=[(v,w) for v,w in combinations(sorted(V),2) if (v,w) not in used]
                if not opts or rng.randrange(5)==0:break
                v,w=rng.choice(opts);Q={c,v,w};groups.append(Q);V-=Q;used|={p for p in combinations(sorted(Q),2)}
        yield complete(groups)

if __name__=='__main__':
    stats=Counter()
    for i,F in enumerate(fixtures()):run(F,stats,bool(i%2))
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[k] for k in ('yz δ','yz color 0','yz color 3','yz color 7','H_e 8','tight exterior degree','zero long 0','zero long 1','triple Hall subsets'))
    print('PASS: tau=0 (0,0,0), at most one long central-private exterior line. Seeded and directed checks, not a census.')
