#!/usr/bin/env python3
"""Literal F3 path τ=1 (0,0,1), genuine f degrees three and three, two genuine exterior f pairs and four ordinary f colors controls. Keep the disjoint control helper next to it."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import runpy

L=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,bkw,reference,seen,degrees=(L[k] for k in ('matching','bkw','reference','seen','degrees'))
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
xB,xC,y,z=11,12,13,14
anchors=(set(A)|{xB,xC},set(B)|{xB},set(C)|{xC})
AB=set(product(A,B)); AC=set(product(A,C)); BC=set(product(B,C))
AX=set(product((xB,),C))|set(product((xC,),B)); PAL=set(range(15))


def norm(e): return tuple(sorted(e))


def run(T,F,stats,flip=False,force=False):
    F=list(map(frozenset,F)); t=degrees(T)
    ext={y,z}; s={v:sum(v in Q for Q in F) for v in range(15)}
    assert len(T)==1 and all(Q&ext and len(Q)<=4 for Q in F)
    ap={p for Q in anchors for p in combinations(sorted(Q),2)}
    tp={p for Q in T for p in combinations(Q,2)}
    fp={p for Q in F for p in combinations(sorted(Q),2)}
    assert len(tp)==3*len(T) and len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F)
    assert not (ap&tp or ap&fp or tp&fp),(T,F,ap&fp,tp&fp)
    assert all(norm((v,c)) in fp for c in ext for v in range(15) if c!=v)
    a,b,f=sorted(A,key=lambda v:t[v]); assert (t[a],t[b],t[f])==(0,0,1)
    longs=[Q for Q in F if len(Q)>2 and Q&{a,b}]; q=len(longs)
    H={e for e in AB|AC|AX if norm(e) not in tp|fp}
    P0=set(range(3,15)); P10=P0-{3,4}; owner={u:v for _,u,v in T}
    sizes={W:sum(w==f and v in W for w,v in H) for W in (B,C)}
    YZ=next(Q for Q in F if ext<=Q)
    if (sizes[B],sizes[C])!=(3,3) or s[f]!=2:return
    activeB=[v for v in B if (f,v) in H];activeC=[v for v in C if (f,v) in H]
    if any((j,v) not in H for j in (a,b) for v in activeB+activeC):return
    B0,=[v for v in B if v not in activeB];C0,=[v for v in C if v not in activeC]
    assert all(frozenset((f,c)) in F for c in ext)
    assert all(len(Q)<=3 for Q in F if Q!=YZ)
    delta={0:5,1:6,2:7,3:8};P10-=set(delta.values());LP=P10
    BU=[u for u in B if u in activeB];CV=[v for v in C if v in activeC]
    full={x for x in (xB,xC) if sum(w==x for w,v in H)==4 and s[x]==2}
    choices=[list(zip(BU,V)) for V in permutations(CV[::-1] if flip else CV)]
    dmin=min(sum(e not in fp for e in D) for D in choices);hc=degrees(BC&fp);he=len(BC&fp)
    if dmin!=3 or full!={xC} or min(hc[B0],hc[C0])>=2:return
    D=choices[0]
    owner.update(D);dummy=set(D);genuine_dummies=dummy-fp;G=BC-tp-fp-dummy
    d=len(genuine_dummies);stats['genuine dummy '+str(d)]+=1
    U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    def paint(Q,k):
        assert all(k not in U[v] for v in Q), (Q,k,U)
        for v in Q: U[v].add(k)
    Gparts=[{(u,owner[B[(i+j)%4]]) for i,u in enumerate(B)}&G for j in (1,2,3)]
    for P,k in zip(sorted(Gparts,key=len,reverse=True),(0,3,4)):
        for e in P: paint(e,k)
    def genuine(v,c): return frozenset((v,c)) in F
    assert all(genuine(x,c) for x in full for c in (y,z))
    twoext=None;prescribed={}; first,second=a,b; xi_line=None; W=B
    if q<=2:
        for i,v in enumerate((a,b)):
            for c,k in [(y,1+i),(z,2-i)]:
                if genuine(v,c):prescribed[frozenset((v,c))]=k
    elif q==3 and YZ&{a,b}:
        twoext=YZ;prescribed[YZ]=2 if YZ&set(B) else 1
        stats['q=3 with shared zero line']+=1
    elif q==3:
        first,second=sorted((a,b),key=lambda v:sum(v in Q for Q in longs))
        L=next(Q for Q in longs if first in Q);w,=L&{B0,C0};Wp=C0 if w==B0 else B0
        W=B if w==B0 else C;anchor=1 if w==B0 else 2
        c=next(c for c in ext if genuine(first,c));prescribed[frozenset((first,c))]=3-anchor
        prescribed[next(Q for Q in longs if second in Q and Wp in Q)]=anchor
        xi_line=next(Q for Q in longs if second in Q and w in Q)
        stats['sequential q=3']+=1
    else:
        prescribed[next(Q for Q in longs if first in Q and B0 in Q)]=2
        prescribed[next(Q for Q in longs if second in Q and C0 in Q)]=1
        xi_line=next(Q for Q in longs if second in Q and B0 in Q)
        stats['sequential q=4']+=1
    bb0,bb1,bb2=BU;cc0,cc1,cc2=CV
    cc2=owner[bb1]; cc0,cc1=sorted(set(CV)-{cc2})
    delta_leaves={bb0,bb1,cc0,cc1}
    for v,k in ((bb0,5),(bb1,6),(cc0,7),(cc1,8),(bb2,2),(cc2,1)):paint((f,v),k)
    fixed_dummies={}
    if xC in full:
        prescribed[frozenset((xC,y))]=5;prescribed[frozenset((xC,z))]=6
    if xB in full:
        prescribed[frozenset((xB,y))]=8;prescribed[frozenset((xB,z))]=7
    fixed_dummies={(bb1,cc2):5};paint((bb1,cc2),5)
    stats['sole fixed dummy']+=1
    for c in (y,z):stats['prescriptions per center '+str(sum(c in Q and len(Q)==2 for Q in prescribed))]+=1
    for Q,k in prescribed.items():
        if len(Q)>2:paint(Q,k)
    paint((f,y),3);paint((f,z),4)
    yz_col=None
    if YZ not in prescribed:
        yz_col=0 if len(YZ)==2 else min(LP);paint(YZ,yz_col)
    LP0=LP-{yz_col};xi_color=None
    for c in (y,z):
        Qs=sorted((Q for Q in F if c in Q and len(Q)>2 and Q!=YZ and Q not in prescribed),key=lambda Q:tuple(sorted(Q)))
        ls={i:LP0-set.union(set(),*(U[v] for v in Q)) for i,Q in enumerate(Qs)}
        for j in range(1,len(Qs)+1):
            for S in combinations(range(len(Qs)),j):
                assert len(set.union(set(),*(ls[i] for i in S)))>=j
                stats['long-line Hall subsets']+=1
        for i,k in matching({(i,k) for i,L in ls.items() for k in L}):
            Q=Qs[i];paint(Q,k)
            if Q==xi_line:xi_color=k
    ext_colors={(f,y):3,(f,z):4}
    for Q,k in prescribed.items():
        if len(Q)==2:
            paint(Q,k); v=next(v for v in Q if v not in ext); c=next(v for v in Q if v in ext); ext_colors[v,c]=k
    for c in (y,z):
        V=[v for v in range(13) if genuine(v,c) and (v,c) not in ext_colors]
        K=PAL-{0}-U[c]
        E={(v,k) for v in V for k in K-U[v]}
        E-={(v,k) for v in B+C for k in (3,4)}
        if c==z and cc2 in V and len(K-{k for v,k in E if v==cc2})==5:stats['exceptional leaf has five exclusions']+=1
        for n in range(1,len(V)+1):
            for S in combinations(V,n):
                assert len({k for v,k in E if v in S})>=n,(c,S,T,F,prescribed,fixed_dummies,force,K)
                stats['exterior Hall subsets']+=1
        P=matching(E)
        assert len(P)==len(V)
        for v,k in P: paint((v,c),k);ext_colors[v,c]=k
    M0=[next(iter(T))]+sorted(genuine_dummies-set(fixed_dummies))
    LL={i:LP-set.union(set(),*(U[v] for v in Q)) for i,Q in enumerate(M0)}
    Q0=matching({(i,k) for i,L in LL.items() for k in L});assert len(Q0)==len(M0)
    for i,k in Q0:paint(M0[i],k)
    if q>=3 and not twoext:
        for row in (first,second):
            V=[v for w,v in H if w==row]
            if row==first and xi_line is not None:
                assert xi_color in P10 and xi_color not in U[first]
                xi_leaf=next(v for v in V if v in (activeB if W==B else activeC) and xi_color not in U[v]);paint((row,xi_leaf),xi_color);V.remove(xi_leaf)
                stats['reserved ξ edges']+=1
                stats[f'ξ at q={q}, second degree {len([w for t,w in H if t==second])}']+=1
            ls={v:PAL-U[row]-U[v] for v in V}
            for n in range(1,len(V)+1):
                for S in combinations(V,n):
                    assert len(set.union(set(),*(ls[v] for v in S)))>=n
                    stats['sequential Hall subsets']+=1
            for v,k in matching({(v,k) for v in V for k in ls[v]}):paint((row,v),k)
    else:
        palette=P0-U[a]-U[b]
        lists={v:palette-U[v] for v in B+C}
        assert all(len(L)>=5-(v in delta_leaves) for v,L in lists.items())
        for n in range(1,9):
            for S in combinations(B+C,n):
                cnt=Counter(k for v in S for k in lists[v]); assert sum(min(2,q) for q in cnt.values())>=2*n,(S,T,F,lists,palette,d,Gparts,delta_leaves)
                stats['double Hall subsets']+=1
        # Find a capacity-two integral bipartite flow with distinct incidences.
        arcs={}; source,sink=99,98
        def arc(u,v,q): arcs[u,v]=q; arcs[v,u]=0
        for v in B+C:
            arc(source,v,2)
            for k in lists[v]: arc(v,20+k,1)
        for k in palette: arc(20+k,sink,2)
        for i in range(16):
            pred={source:None}; walk=[source]
            for u in walk:
                for (j,v),cap in arcs.items():
                    if j==u and cap and v not in pred: pred[v]=u; walk.append(v)
            assert sink in pred
            v=sink
            while v!=source:
                u=pred[v]; arcs[u,v]-=1;arcs[v,u]+=1;v=u
        used={(v,k) for v in B+C for k in lists[v] if arcs[v,20+k]==0}
        todo=set(used); split=[set(),set()]
        while todo:
            e=min(todo,key=lambda e: (sum(k==e[1] for v,k in todo),e))
            side=0; cursor=0
            while e in todo:
                todo.remove(e); split[side].add(e)
                nxt=[g for g in todo if g[cursor]==e[cursor]]
                if not nxt: break
                assert len(nxt)==1
                e=nxt[0]; cursor=1-cursor; side=1-side
        for w,m in zip((a,b),split):
            assert len(m)==8
            for v,k in m:
                if (w,v) in H: paint((w,v),k)
                else: stats['discarded placeholders']+=1
    
    for x in (xB,xC):
        V=[v for w,v in H if w==x]; ls={v:PAL-U[x]-U[v] for v in V}
        for n in range(1,len(V)+1):
            for S in combinations(V,n):
                assert len(set.union(set(),*(ls[v] for v in S)))>=n
                stats['intersection Hall subsets']+=1
        for v,k in matching({(v,k) for v in V for k in ls[v]}):paint((x,v),k)
    allpairs=set(combinations(range(15),2))-ap-tp-fp
    want=degrees(allpairs)+degrees(T)+degrees(F)+degrees(anchors)
    assert all(len(U[v])==want[v] for v in range(15))
    stats['spaces']+=1;stats['yz size '+str(len(YZ))]+=1
    longs=[Q for Q in F if len(Q)>2 and Q&{a,b}]
    stats['long zero lines '+str(len(longs))]+=1
    stats['H_e '+str(len(BC&fp))]+=1


ext={y,z}
def make_ext(T,rng,force=None,dirty=()):
    used={p for Q in [*anchors,*T] for p in combinations(sorted(Q),2)}
    unseen=set(range(15))-ext
    EX=[{y,z}]
    for Q in dirty:
        if ext<=Q: EX[0]=set(Q)
        used|={p for p in combinations(sorted(Q),2)}
    if force is not None: EX[0].add(force)
    if force is None and not dirty and rng.randrange(3)==0:
        for v in rng.sample(sorted(unseen),len(unseen)):
            if v not in (0,1) and len(EX[0])<4 and all(norm((u,v)) not in used for u in EX[0]) and rng.randrange(2): EX[0].add(v)
    for c in sorted(ext):
        rest=unseen-EX[0]
        for Q in dirty:
            if c in Q and not ext<=Q:
                EX.append(Q);rest-=Q
        while rest:
            v=rng.choice(sorted(rest)); Q={c,v}; rest.remove(v)
            if rng.randrange(3):
                for w in rng.sample(sorted(rest),len(rest)):
                    if v not in (0,1) and w not in (0,1) and len(Q)<4 and all(norm((u,w)) not in used for u in Q) and rng.randrange(2):
                        Q.add(w);rest.remove(w)
            EX.append(Q); used|={p for p in combinations(sorted(Q),2)}
    return EX



def fixtures():
    rng=Random(20261222)
    T={(2,3,7)}; trunk=[{y,2,8}]
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    trunks=[[],[{y,z,4,8}],[{y,z,0,3}],[{y,z,7}],[{y,z,12,4}]]
    mods=[[],[{y,0,3},{y,1,7},{z,1,3}],[{y,0,3},{y,1,7},{z,1,3},{z,0,7}], [{y,4,12},{z,8,11}]]
    for trunk in trunks:
        for ls in mods:
            for K0 in ([],[{y,5,9}],[{y,5,9},{z,6,10}]):
                LL=trunk+ls+K0
                pairs={e for Q in [*anchors,*T,*LL] for e in combinations(sorted(Q),2)}
                if len(pairs)==sum(len(Q)*(len(Q)-1)//2 for Q in [*anchors,*T,*LL]):yield T,complete(LL)
    for j in range(420):
        BB=rng.sample(B,4);CC=rng.sample(C,4);T={(2,BB[0],CC[0])}
        LL=[{y,xB,CC[1]}]
        if j%3==1:LL.append({y,z,0})
        if j%3==2:LL.append({y,z,BB[0],CC[3]})
        opts=[{y,1,BB[0]},{z,1,CC[0]},{z,BB[1],CC[0]},{z,BB[0],CC[2]}]
        rng.shuffle(opts)
        for Q in opts:
            used={p for R in [*anchors,*T,*LL] for p in combinations(sorted(R),2)}
            if j%4 and not any(e in used for e in combinations(sorted(Q),2)) and rng.randrange(3):LL.append(Q)
        yield T,complete(LL)
    for i in range(4600):
        BB=rng.sample(B,4);CC=rng.sample(C,4);T={(2,BB[0],CC[0])}
        dirty=[]
        for k,R in enumerate([{y,0,BB[0]},{z,1,BB[0]},{y,1,CC[0]},{z,0,CC[0]}]):
            if rng.randrange(4):dirty.append(R)
        used={p for Q in [*anchors,*T,*dirty] for p in combinations(sorted(Q),2)}
        if i%3:
            V0={v for v in range(13) if v!=2 and all(norm((v,c)) not in used for c in ext)}
            opts=[{y,z,v} for v in V0] if i%3==1 else [{y,z,v,w} for v,w in combinations(sorted(V0),2) if (v,w) not in used and (not ({v,w}&{0,1}) or set([v,w]).isdisjoint(set(BB[1:]+CC[1:])))]
            if opts:
                Q=rng.choice(opts);dirty.append(Q);used|={e for e in combinations(sorted(Q),2)}
        for c in (y,z):
            V={v for v in range(3,13) if norm((v,c)) not in used}
            while True:
                opts=[(v,w) for v,w in combinations(sorted(V),2) if (v,w) not in used and (i%3 or {v,w}.isdisjoint({xB,xC}))]
                if not opts or rng.randrange(4)==0:break
                v,w=rng.choice(opts);Q={c,v,w};dirty.append(Q);V-=Q;used|={p for p in combinations(sorted(Q),2)}
        yield T,complete(dirty)


if __name__=='__main__':
    stats=Counter()
    for i,(T,F) in enumerate(fixtures()):run(T,F,stats,bool(i%2),i==1)
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[j] for j in ('sole fixed dummy','yz size 2','yz size 3','yz size 4','double Hall subsets','exceptional leaf has five exclusions'))
    print('PASS: tau=1 (0,0,1), all six active leaves complete, two genuine f exterior pairs, min d=3, one full intersection and a private leaf not saturated. Directed and seeded checks, not a census.')
