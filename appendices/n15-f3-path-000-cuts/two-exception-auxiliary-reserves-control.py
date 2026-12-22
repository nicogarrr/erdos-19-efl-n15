#!/usr/bin/env python3
'''Literal checks for F3 path (0,0,0) with two exceptional A lines, with auxiliary reserves for genuine pairs and positive exterior B–C contacts. Keep the disjoint helper adjacent.'''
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
PAL=set(range(15)); ext={y,z}; X={xB,xC}; mandatory={0,1,2}; factors={3,4,5};delta,eps=6,7;ordinary=set(range(8,15))

def norm(e):return tuple(sorted(e))

def run(groups,stats,flip=False):
    F=list(map(frozenset,groups));ap={e for Q in anchors for e in combinations(sorted(Q),2)}
    fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not ap&fp
    assert all(Q&ext and 2<=len(Q)<=4 for Q in F)
    assert all(norm((c,v)) in fp for c in ext for v in range(15) if c!=v)
    zero_long=[Q for Q in F if len(Q)>2 and Q&set(A)]
    assert all(len(Q&set(A))==1 for Q in zero_long)
    if not BC&fp:return
    H=BC-fp;U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    def paint(Q,k):
        assert all(k not in U[v] for v in Q),(Q,k,F,U)
        for v in Q:U[v].add(k)
    e0,*rest=sorted(BC&fp)[:2];e1=rest[0] if rest else None
    FF=[set(zip(B,W)) for W in permutations(C)]
    E0=next(E for E in FF if e0 in E and e1 not in E)
    Gparts=[E0&H]; remainder=BC-E0
    while remainder:
        E0=next(E for E in FF if E<=remainder);Gparts.append(E0&H);remainder-=E0
    GS=sorted(Gparts,key=len,reverse=True);assert sum(len(E)<=3 for E in GS[1:])>=(2 if rest else 1)
    for E,k in zip(GS,(0,3,4,5)):
        for e in E:paint(e,k)
    assigned=set();ZA={c:[next(Q for Q in F if {c,v}<=Q) for v in A] for c in (y,z)}
    def precolor(Y,Z,kind=1):
        for P in permutations(Y):
            for R in permutations(Z):
                X0=list(zip(ZA[y]+ZA[z],P+R));M=dict(X0)
                if any(M[Q]!=k for Q,k in X0):continue
                if any((k==1 and Q&set(B)) or (k==2 and Q&set(C)) for Q,k in M.items()):continue
                if any(Q&R and M[Q]==M[R] for Q,R in combinations(M,2)):continue
                if kind:
                    E0=[Q for Q,k in M.items() if k==eps]
                    if len(E0)!=2:continue
                    if kind==2 and any(len(Q)==2 for Q in E0):continue
                return M
    zz=(1,2,delta);found=None;th={}
    for ty,tz in product(zz,repeat=2):
        found=precolor(tuple(k for k in zz if k!=ty)+(eps,),tuple(k for k in zz if k!=tz)+(eps,))
        if found is not None:th={y:ty,z:tz};break
    if not found:stats['no compatible zero precolor; outside theorem']+=1;return
    common=precolor(zz,zz,False)
    single=any(precolor(tuple(k for k in zz if k!=t)+(eps,),zz,False) or precolor(zz,tuple(k for k in zz if k!=t)+(eps,),False) for t in zz)
    old_two=any(precolor(tuple(k for k in zz if k!=ty)+(eps,),tuple(k for k in zz if k!=tz)+(eps,),2) for ty,tz in product(zz,repeat=2))
    new=not common and not single and not old_two
    if new:stats['strictly outside zero, one and two long exceptions']+=1
    forced={}
    for i,Q in enumerate(Q for Q,k in found.items() if k==eps):forced[next(iter(Q&set(A)))]=min(Q&set(B+C)) if len(Q)>2 else 30+i
    DD=set(forced.values());assert len(forced)==len(DD)==2
    real=DD&set(B+C);stats['real dummy count '+str(len(real))]+=1
    if new:stats[f'strict fixture H_e={len(BC&fp)}, real reserves {len(real)}']+=1
    for c in (y,z):stats['omitted color '+str(th[c])]+=1
    for Q,k in found.items():paint(Q,k);assigned.add(Q)
    yz=next(Q for Q in F if ext<=Q);yz_col=None
    if yz in assigned:stats['yz precolored with '+str(found[yz])]+=1
    else:
        yz_col=(0 if len(yz)==2 else 3 if not yz&set(B+C) else min(ordinary))
        paint(yz,yz_col);assigned.add(yz);stats['yz color '+str(yz_col)]+=1
    palette=ordinary-{yz_col};x_seen={11:set(),12:set()}
    for c in (y,z):
        V=sorted((Q for Q in F if len(Q)>2 and c in Q and Q not in assigned),key=lambda Q:tuple(sorted(Q)))
        L={i:palette-set.union(set(),*(U[v] for v in Q))-set.union(set(),*(x_seen[xB+xC-v] for v in Q&X)) for i,Q in enumerate(V)}
        assert all(len(L[i])>=3 for i in L)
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
        theta=th[c]
        K=(ordinary|{theta})-U[c]
        L={v:K-U[v] for v in V}
        if theta in (1,2):
            blocked=B if theta==1 else C
            for v in V:
                if v in blocked:L[v].discard(theta)
            g=len(ordinary-U[c]);d=len(V)
            stats[f'anchor exceptional ordinary slack {g-d}']+=1
        if len(V)==len(K):stats['tight exterior degree']+=1
        for n in range(1,len(V)+1):
            for S in combinations(V,n):
                assert len(set.union(set(),*(L[i] for i in S)))>=n
                stats['exterior Hall subsets']+=1
        M=matching({(v,k) for v in V for k in L[v]});assert len(M)==len(V)
        for v,k in M:paint((v,c),k);assigned.add(frozenset((v,c)))
    assert assigned==set(F)
    V=sorted(e for e in AX if norm(e) not in fp);L={i:PAL-U[x]-U[v] for i,(x,v) in enumerate(V)}
    if not rest:
        kc,=[k for k,E in zip((0,3,4,5),GS) if len(E)==3]
        for i,(x,v) in enumerate(V):
            if v in e0:L[i].discard(kc)
        stats['H_e=1 defect protected']+=1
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
            O=sum(min(3,cnt[k]) for k in ordinary)+min(1,cnt[eps])
            assert sum(min(1 if k==eps else 3,q) for k,q in cnt.items())>=3*n-len(real&set(S))
            if n==8 and O==22 and len(real)<2:stats['size eight uses factor contributions']+=1
            stats['triple Hall subsets']+=1
    arcs={}; source,sink=99,98
    def arc(u,v,q):arcs[u,v]=q;arcs[v,u]=0
    for v in B+C:
        arc(source,v,3-int(v in DD))
        for k in L[v]:arc(v,20+k,1)
    for k in P:arc(20+k,sink,1 if k==eps else 3)
    for _ in range(24-len(real)):
        pred={source:None}; walk=[source]
        for u in walk:
            for (i,v),cap in arcs.items():
                if i==u and cap and v not in pred:pred[v]=u;walk.append(v)
            if sink in pred:break
        assert sink in pred
        v=sink
        while v!=source:
            u=pred[v];arcs[u,v]-=1;arcs[v,u]+=1;v=u
    E={(v,k) for v in B+C for k in L[v] if arcs[20+k,v]}|{(w,eps) for w in DD}
    # Complete the 3-regular bipartite incidence graph on equally many vertices.
    NN=len(P);left=list(B+C)+list(range(30,30+NN-len(B+C)));right=sorted(P)
    degL=Counter(v for v,k in E);degR=Counter(k for v,k in E)
    addL=[v for v in left for _ in range(3-degL[v])];addR=[k for k in right for _ in range(3-degR[k])]
    W=Counter(E);W.update(zip(addL,addR))
    rows=[]
    for _ in A:
        M=matching(set(W));assert len(M)==NN
        rows.append([(v,k) for v,k in M if (v,k) in E])
        for v,k in M:
            W[v,k]-=1
            if not W[v,k]:del W[v,k]
    named={a:next(i for i,R in enumerate(rows) if (w,eps) in R) for a,w in forced.items()}
    assert len(set(named.values()))==2
    (a0,)=set(A)-set(forced);(i0,)=set(range(3))-set(named.values());named[a0]=i0
    for a,i in named.items():
        for v,k in rows[i]:
            if (a,v) in AV-fp:paint((a,v),k)
    allpairs=set(combinations(range(15),2))-ap-fp
    want=degrees(allpairs)+degrees(F)+degrees(anchors)
    assert all(len(U[v])==want[v] for v in range(15))
    stats['spaces']+=1;stats['zero long '+str(len(zero_long))]+=1;stats['H_e '+str(len(BC&fp))]+=1

def fixtures():
    rng=Random(20261222)
    fixed=[[],[{y,z,0}],[{y,z,11}],[{y,z,4}],[{y,z,4,8}],[{y,z,0,8}],[{y,0,4,8}],
           [{y,3,7},{y,4,8},{y,5,9},{y,6,10},{z,3,8},{z,4,7},{z,5,10},{z,6,9}],
           [{y,0,3},{y,1,7},{y,2,4},{z,0,8},{z,1,5},{z,2,9}],
           [{y,0,3,7},{y,1,4,8}], [{y,0,3,7},{z,0,4,8}], [{y,0,3,7},{z,1,4,8}], [{y,z,0,8},{y,1,3},{y,2,7},{z,1,9},{z,2,4}]]
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    for g in fixed:yield complete(g)
    for i in range(4400):
        groups=[]
        if i%5==1:groups=[{y,z,rng.choice(A)}]
        if i%5==2:groups=[{y,z,rng.choice(tuple(X))}]
        if i%5==3:groups=[{y,z,rng.choice(B),rng.choice(C)}]
        if i%5==4:groups=[{rng.choice((y,z)),rng.choice(A),rng.choice(B),rng.choice(C)}]
        used={e for Q in [*anchors,*groups] for e in combinations(sorted(Q),2)}
        for c in (y,z):
            for a in A:
                if norm((c,a)) in used or rng.randrange(5)>i%5:continue
                opts=[]
                for pack in [(v,) for v in B+C]+list(product(B,C)):
                    Q={c,a,*pack}
                    if not any(e in used for e in combinations(sorted(Q),2)):opts.append(Q)
                if opts:
                    Q=rng.choice(opts);groups.append(Q);used|={e for e in combinations(sorted(Q),2)}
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
    assert all(stats[k] for k in ('real dummy count 0','real dummy count 1','real dummy count 2','size eight uses factor contributions','H_e=1 defect protected','strictly outside zero, one and two long exceptions'))
    print('PASS: tau=0 (0,0,0), two exceptional A lines, including genuine pairs, with H_e>=1. Seeded and directed checks, not a census.')
