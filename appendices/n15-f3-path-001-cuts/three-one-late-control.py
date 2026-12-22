#!/usr/bin/env python3
"""Literal F3 path τ=1 (0,0,1), genuine active degrees one and three with a late leaf controls. Keep the disjoint control helper next to it."""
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
    assert not (ap&tp or ap&fp or tp&fp)
    assert all(norm((v,c)) in fp for c in ext for v in range(15) if c!=v)
    a,b,f=sorted(A,key=lambda v:t[v]); assert (t[a],t[b],t[f])==(0,0,1)
    longs=[Q for Q in F if len(Q)>2 and Q&{a,b}]; q=len(longs)
    H={e for e in AB|AC|AX if norm(e) not in tp|fp}
    P0=set(range(3,15)); P10=P0-{3,4}; owner={u:v for _,u,v in T}
    sizes={W:sum(w==f and v in W for w,v in H) for W in (B,C)}
    if sorted(sizes.values())!=[1,3]:return
    wing=next(W for W in sizes if sizes[W]==3)
    leaves=sorted(v for w,v in H if w==f and v in wing)
    candidates=[v for v in leaves if (a,v) not in H or (b,v) not in H]
    if not candidates:return
    reserved=(f,candidates[0]);leaves.remove(candidates[0])
    exception=leaves[0]; delta=5; P10.remove(delta)
    stats['genuine f pairs '+str(sum(sizes.values()))]+=1
    if not any(set(e)&set(leaves) for e in BC&fp):stats['no exterior BC at either active leaf']+=1
    BU=[u for u in B if u not in owner]; CV=[v for v in C if v not in owner.values()]
    if force: CV=CV[1:]+CV[:1]; flip=False
    dummy=set(zip(BU,CV[::-1] if flip else CV));owner.update(dummy)
    genuine=dummy-fp; G=BC-tp-fp-dummy
    d=len(genuine); stats['genuine dummy '+str(d)]+=1
    contacts=set(T)|genuine
    early={(f,v):2 if v in B else 1 for w,v in H if w==f and v!=exception and (w,v)!=reserved}; late=[reserved]
    U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    def paint(Q,k):
        assert all(k not in U[v] for v in Q), (Q,k,U)
        for v in Q: U[v].add(k)
    Gparts=[{(u,owner[B[(i+j)%4]]) for i,u in enumerate(B)}&G for j in (1,2,3)]
    for P,k in zip(sorted(Gparts,key=len,reverse=True),(0,3,4)):
        for e in P: paint(e,k)
    def genuine(v,c): return frozenset((v,c)) in F
    full={x for x in (xB,xC) if sum(w==x for w,v in H)==4 and s[x]==2}
    assert all(genuine(x,c) for x in full for c in (y,z))
    x_sep=xC if exception in B else xB
    twoext=next((Q for Q in longs if ext<=Q),None)
    prescribed={}; first,second=a,b
    if q<=2:
        for i,v in enumerate((a,b)):
            for c,k in [(y,1+i),(z,2-i)]:
                if genuine(v,c):prescribed[frozenset((v,c))]=k
    elif twoext:
        prescribed[twoext]=2 if twoext&set(B) else 1
        stats['three with a two-exterior zero line']+=1
    else:
        n={v:sum(w==v for w,j in H) for v in (a,b)}
        if q==3: first,second=sorted((a,b),key=lambda v:sum(v in Q for Q in longs))
        else: first,second=sorted((a,b),key=lambda v:-n[v])
        if n[second]==6:
            L=next(Q for Q in longs if second in Q)
            assert len(L)==3
            designated=2 if L&set(B) else 1
            prescribed[L]=designated
            stats['designated single-exterior anchor triple']+=1
        if q==3:
            pair=frozenset((first,next(c for c in (y,z) if genuine(first,c))))
            k=min({1,2}-{j for Q,j in prescribed.items() if Q&pair})
            prescribed[pair]=k
        stats['sequential q='+str(q)]+=1
    if x_sep in full:
        prescribed[frozenset((x_sep,z))]=delta
        stats['ordinary exterior prescriptions']+=1
    paint((f,exception),delta)
    for Q,k in prescribed.items():
        if len(Q)<=2:continue
        conflict=[e for e,j in early.items() if j==k and e[1] in Q]
        if conflict:
            add,=conflict;late.append(add);early.pop(add);stats['postponed f pair']+=1
        paint(Q,k)
    for e,k in early.items():paint(e,k)
    if d<3:full=set()
    z_long_f=None
    Q=sorted((Q for Q in F if len(Q)>2 and Q not in prescribed),key=lambda Q:(-len(Q),-len(Q&ext),tuple(sorted(Q))))
    for Q0 in Q:
        k=min(P10-set.union(set(),*(U[v] for v in Q0)));paint(Q0,k)
        if f in Q0 and z in Q0:z_long_f=k
    if frozenset(ext) in F: paint(ext,0)
    ext_colors={}
    for Q,k in prescribed.items():
        if len(Q)==2:
            paint(Q,k); v=next(v for v in Q if v not in ext); c=next(v for v in Q if v in ext); ext_colors[v,c]=k
    for c in (y,z):
        V=[v for v in range(13) if genuine(v,c) and (v,c) not in ext_colors]
        K=PAL-{0}-U[c]
        E={(v,k) for v in V for k in K-U[v]}
        E-={(v,k) for v in B+C for k in (3,4)}
        if c==y: E-={(x,delta) for x in full}
        if c==y and z_long_f is not None:
            E-={(x,z_long_f) for x in full}
        if c==y and force: E-={(x,k) for x in full for k in (1,2,3,4)}
        if c==z:
            E-={(f,ext_colors[x,y]) for x in full if ext_colors[x,y] in P10}
        for n in range(1,len(V)+1):
            for S in combinations(V,n):
                assert len({k for v,k in E if v in S})>=n
                stats['exterior Hall subsets']+=1
        P=matching(E)
        assert len(P)==len(V)
        for v,k in P: paint((v,c),k);ext_colors[v,c]=k
    leftover=set(contacts)
    request=[ext_colors[x,y] for x in sorted(full) if ext_colors[x,y] in P10]
    stats['excluded exceptional color']+=len(full)-len(request)
    opts=[[Q for Q in contacts if all(k not in U[v] for v in Q)] for k in request]
    assert all(len(V)>=2 for V in opts)
    chosen=max((V for V in product(*opts) if len(V)==len(set(V))),key=lambda V:sum(len(Q)==3 for Q in V))
    for Q,k in zip(chosen,request):
        paint(Q,k);leftover.remove(Q);stats['designated colors']+=1
    used_colors=set(request)
    for e in sorted(leftover,key=lambda Q:(-len(Q),Q)):
        k=min(P10-used_colors-set.union(set(),*(U[v] for v in e)));paint(e,k);used_colors.add(k)
    if q>=3 and not twoext:
        for row in (first,second):
            V=[v for w,v in H if w==row]; ls={v:PAL-U[row]-U[v] for v in V}
            for n in range(1,len(V)+1):
                for S in combinations(V,n):
                    assert len(set.union(set(),*(ls[v] for v in S)))>=n
                    stats['sequential Hall subsets']+=1
            for v,k in matching({(v,k) for v in V for k in ls[v]}):paint((row,v),k)
    else:
        palette=P0-U[a]-U[b]
        lists={v:palette-U[v] for v in B+C}
        assert all(len(L)>=5-(v==exception) for v,L in lists.items())
        for n in range(1,9):
            for S in combinations(B+C,n):
                cnt=Counter(k for v in S for k in lists[v]); assert sum(min(2,q) for q in cnt.values())>=2*n,(S,T,F,lists,palette,d,Gparts,exception)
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
    for Q in late:paint(Q,min(PAL-set.union(set(),*(U[v] for v in Q))))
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
    stats['spaces']+=1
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
    T={(2,3,7)}; trunk=[{y,2,8},{z,2,9},{z,0,4}]
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    mods=[[],[],[{y,5,10},{z,6,8}],[{y,0,3},{y,1,9},{z,1,7}],[{y,1,9},{z,1,7}]]
    for ls in mods:yield T,complete(trunk+ls)
    yield T,complete([{y,2,8},{z,2,9},{y,z,0,4},{y,1,9},{z,1,7}])
    for i in range(2500):
        BB=rng.sample(B,4);CC=rng.sample(C,4);T={(2,BB[0],CC[0])}
        dirty=[{y,2,CC[1]},{z,2,CC[2]},{z,0,BB[1]}]
        for _ in range(i%5):
            used={p for Q in [*anchors,*T,*dirty] for p in combinations(sorted(Q),2)}
            opts=[]
            for zz in (0,1):
                for cc in (y,z):
                    for pack in [(w,) for w in B+C]+list(product(B,C)):
                        R={zz,cc,*pack}
                        if not set(combinations(sorted(R),2))&used:opts.append(R)
            if opts:dirty.append(rng.choice(opts))
        yield T,make_ext(T,rng,dirty=dirty)


if __name__=='__main__':
    stats=Counter()
    for i,(T,F) in enumerate(fixtures()):run(T,F,stats,bool(i%2),i==1)
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[j] for j in ('genuine dummy 1','genuine dummy 2','genuine dummy 3','genuine f pairs 4','ordinary exterior prescriptions','designated colors','three with a two-exterior zero line','sequential q=3','sequential q=4','postponed f pair'))
    print('PASS: tau=1 (0,0,1), genuine active degrees one and three with a late leaf. Fixtures and seeded examples, not a census.')
