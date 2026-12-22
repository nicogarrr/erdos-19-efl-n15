#!/usr/bin/env python3
"""Literal F3 path τ=1 (0,0,1), genuine f degrees two and three, three ordinary f colors controls. Keep the disjoint control helper next to it."""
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
    if (sizes[B],sizes[C])!=(3,2):return
    if not any(len(Q) in (2,4) and ext<=Q for Q in F):return
    activeB=[v for v in B if (f,v) in H]; activeC=[v for v in C if (f,v) in H]
    if any((j,v) not in H for j in (a,b) for v in activeB):return
    B0,=[v for v in B if v not in activeB]
    if not any(len(Q)>2 for Q in F):return
    delta={0:5,1:6,2:7};P10-=set(delta.values())
    BU=[u for u in B if u not in owner]; CV=[v for v in C if v not in owner.values()]
    full={x for x in (xB,xC) if sum(w==x for w,v in H)==4 and s[x]==2}
    if force:CV=CV[1:]+CV[:1];flip=False
    if flip:CV=CV[::-1]
    order=CV if xC in full else min(permutations(CV),key=lambda V:sum((v,w) not in fp for v,w in zip(BU,V)))
    dummy=set(zip(BU,order));owner.update(dummy)
    genuine=dummy-fp; G=BC-tp-fp-dummy
    d=len(genuine); stats['genuine dummy '+str(d)]+=1
    contacts=set(T)|genuine

    U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    def paint(Q,k):
        assert all(k not in U[v] for v in Q), (Q,k,U)
        for v in Q: U[v].add(k)
    Gparts=[{(u,owner[B[(i+j)%4]]) for i,u in enumerate(B)}&G for j in (1,2,3)]
    for P,k in zip(sorted(Gparts,key=len,reverse=True),(0,3,4)):
        for e in P: paint(e,k)
    def genuine(v,c): return frozenset((v,c)) in F
    assert all(genuine(x,c) for x in full for c in (y,z))
    twoext=next((Q for Q in longs if ext<=Q),None)
    prescribed={}; first,second=a,b
    xi_line=None
    if q<=2:
        for i,v in enumerate((a,b)):
            for c,k in [(y,1+i),(z,2-i)]:
                if genuine(v,c):prescribed[frozenset((v,c))]=k
    elif twoext:
        prescribed[twoext]=2 if twoext&set(B) else 1
        stats['three with a two-exterior zero line']+=1
    else:
        n={v:sum(w==v for w,j in H) for v in (a,b)}
        if q==3:
            first,second=sorted((a,b),key=lambda v:sum(v in Q for Q in longs))
            pair=frozenset((first,next(c for c in (y,z) if genuine(first,c))))
            need_gamma=n[first]==7 and (first,B0) not in H
        else:
            first,second=sorted((a,b),key=lambda v:(-n[v],int((v,B0) in H)))
            def required(A0,A1):return n[A1]==5 and {v for w,v in H if w==A1}==set(activeB+activeC)
            if required(first,second) and (first,B0) in H:
                if n[first]<=5 and not (required(second,first) and (second,B0) in H):first,second=second,first
                else:return
        if n[second]==5 and {v for w,v in H if w==second}==set(activeB+activeC):
            if (first,B0) not in H:xi_line=next(Q for Q in longs if second in Q and B0 in Q)
            else:
                assert q==3
                Q=next(Q for Q in longs if first in Q); c,=Q&ext
                xi_line=next(Q0 for Q0 in longs if second in Q0 and c in Q0)
        if n[second]==6:
            opts=[Q for Q in longs if second in Q]; assert all(len(Q)==3 for Q in opts)
            bline=next((Q for Q in opts if B0 in Q),None)
            if q==3 and need_gamma and bline and bline&pair:
                xi_line=bline; L=next(Q for Q in opts if Q!=bline)
            elif q==4 and bline and (first,B0) not in H:
                xi_line=bline; L=next(Q for Q in opts if Q!=bline)
            else:L=bline if bline else opts[0]
            designated=2 if L&set(B) else 1
            prescribed[L]=designated
            stats['designated single-exterior anchor triple']+=1
        if q==3:
            allow={1,2}-{j for Q,j in prescribed.items() if Q&pair}
            if need_gamma:assert 2 in allow
            prescribed[pair]=2 if need_gamma else min(allow)
        stats['sequential q='+str(q)]+=1
    dd2=next(v for v in activeB if (xC not in full or d!=3 or owner[v] not in activeC))
    dd1=next(v for v in activeB if v!=dd2)
    dc=next((v for v in activeC if any(len(Q)>2 and j==1 and v in Q for Q,j in prescribed.items())),activeC[0])
    delta_leaves={dd1,dd2,dc}
    paint((f,dd1),5);paint((f,dd2),6);paint((f,dc),7)
    paint((f,next(v for v in activeB if v not in delta_leaves)),2)
    paint((f,next(v for v in activeC if v!=dc)),1)
    fixed_dummy=None
    if xC in full:
        prescribed[frozenset((xC,y))]=5;prescribed[frozenset((xC,z))]=6
        if d==3:
            fixed_dummy=(dd2,owner[dd2]);assert fixed_dummy in contacts and owner[dd2] not in activeC
            paint(fixed_dummy,5);stats['fixed δ dummy']+=1
    if xB in full:prescribed[frozenset((xB,z))]=7
    witness_pairs={xB:y} if (xB in full and d==3) else {}
    for c in (y,z):stats['prescriptions per center '+str(sum(c in Q and len(Q)==2 for Q in prescribed))]+=1
    for Q,k in prescribed.items():
        if len(Q)>2:paint(Q,k)
    if d<3:witness_pairs={}
    known={};YZ=next(Q for Q in F if ext<=Q)
    if YZ not in prescribed:paint(YZ,0 if len(YZ)==2 else min(P10))
    xi_color=None
    for Q in sorted((Q for Q in F if len(Q)==4 and Q not in prescribed and Q!=YZ),key=lambda Q:tuple(sorted(Q))):
        k=min(P10-set.union(set(),*(U[v] for v in Q)));paint(Q,k)
        if Q==xi_line:xi_color=k
        if f in Q:
            c,=Q&ext;known[c]=k
    TT=[Q for Q in sorted(F,key=lambda Q:tuple(sorted(Q))) if len(Q)==3 and Q!=YZ and Q not in prescribed]
    nbr={i:{j for j,R in enumerate(TT) if i!=j and Q&R} for i,Q in enumerate(TT)}
    todo=set(nbr)
    def avail(i):return P10-set.union(set(),*(U[v] for v in TT[i]))
    while todo:
        comp=[min(todo)]
        for i in comp:comp.extend(j for j in sorted(nbr[i]) if j not in comp)
        todo-=set(comp)
        assert all(len(avail(i))>=len(nbr[i]) for i in comp)
        root=next((i for i in comp if len(avail(i))>len(nbr[i])),None)
        if root is not None:
            seq=[root]
            for i in seq:seq.extend(j for j in sorted(nbr[i]) if j not in seq)
            for i in reversed(seq):
                k=min(avail(i));paint(TT[i],k)
                if TT[i]==xi_line:xi_color=k
                if f in TT[i]:
                    c,=TT[i]&ext;known[c]=k
            stats['slack triple components']+=1
        else:
            i,j=next((i,j) for i in comp for j in sorted(nbr[i]) if (TT[i]&ext)!=(TT[j]&ext))
            jp=next(k for k in comp if (TT[k]&ext)==(TT[j]&ext) and k!=j and k not in nbr[i])
            ip=next(k for k in sorted(nbr[jp]) if (TT[k]&ext)==(TT[i]&ext))
            core=[i,j,jp,ip];assert len(set(core))==4
            seq=core.copy()
            for k in seq:seq.extend(l for l in sorted(nbr[k]) if l not in seq)
            for k in reversed(seq[4:]):
                col=min(avail(k));paint(TT[k],col)
                if TT[k]==xi_line:xi_color=col
                if f in TT[k]:
                    c,=TT[k]&ext;known[c]=col
            colors=next(ks for ks in product(*(sorted(avail(k)) for k in core)) if all(ks[u]!=ks[v] for u,v in combinations(range(4),2) if core[u] in nbr[core[v]]))
            for k,c0 in zip(core,colors):
                paint(TT[k],c0)
                if TT[k]==xi_line:xi_color=c0
                if f in TT[k]:
                    c,=TT[k]&ext;known[c]=c0
            stats['tight triple components']+=1
    stats['yz size '+str(len(YZ))]+=1
    ext_colors={}
    for Q,k in prescribed.items():
        if len(Q)==2:
            paint(Q,k); v=next(v for v in Q if v not in ext); c=next(v for v in Q if v in ext); ext_colors[v,c]=k
    for c in (y,z):
        V=[v for v in range(13) if genuine(v,c) and (v,c) not in ext_colors]
        K=PAL-{0}-U[c]
        E={(v,k) for v in V for k in K-U[v]}
        E-={(v,k) for v in B+C for k in (3,4)}
        E-={(x,k) for x,c0 in witness_pairs.items() if c0==c for k in delta.values()}
        if c==y and z in known:
            E-={(x,known[z]) for x,c0 in witness_pairs.items() if c0==y}
        if c==z:
            fy=known.get(y,ext_colors.get((f,y)))
            if fy in P10:E-={(x,fy) for x,c0 in witness_pairs.items() if c0==z}
            E-={(f,ext_colors[x,y]) for x,c0 in witness_pairs.items() if c0==y and ext_colors[x,y] in P10}
        if force:E-={(x,k) for x,c0 in witness_pairs.items() if c0==c for k in (1,2,3,4)}
        for n in range(1,len(V)+1):
            for S in combinations(V,n):
                assert len({k for v,k in E if v in S})>=n,(c,S,T,F,prescribed,witness_pairs,force,K)
                stats['exterior Hall subsets']+=1
        P=matching(E)
        assert len(P)==len(V)
        for v,k in P: paint((v,c),k);ext_colors[v,c]=k
    leftover=set(contacts)-({fixed_dummy} if fixed_dummy is not None else set())
    request=sorted({ext_colors[x,c] for x,c in witness_pairs.items() if ext_colors[x,c] in P10})
    stats['excluded exceptional color']+=sum(ext_colors[x,c] not in P10 for x,c in witness_pairs.items())
    choices=[Q for Q in leftover if not request or all(request[0] not in U[v] for v in Q)] if request else [None]
    assert choices
    # Build distinct contact colors from the exact lists, with at most one required ordinary witness.
    chosen=None
    for Q in sorted(choices,key=lambda Q:(-len(Q),Q) if Q is not None else (0,())):
        col0=request[0] if Q is not None else None
        rest=sorted((R for R in leftover if R!=Q),key=lambda R:(-len(R),R))
        for cols in product(*(sorted(P10-{col0}-set.union(set(),*(U[v] for v in R))) for R in rest)):
            if len(cols)==len(set(cols)):
                chosen=([(Q,col0)] if Q is not None else [])+list(zip(rest,cols));break
        if chosen is not None:break
    assert chosen is not None,(T,F,contacts,request)
    for Q,k in chosen:paint(Q,k)
    stats['designated colors']+=len(request)
    if q>=3 and not twoext:
        for row in (first,second):
            V=[v for w,v in H if w==row]
            if row==first and xi_line is not None:
                assert xi_color in P10 and xi_color not in U[first]
                xi_leaf=next(v for v in V if v in activeB and xi_color not in U[v]);paint((row,xi_leaf),xi_color);V.remove(xi_leaf)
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
    T={(2,3,7)}; trunk=[{y,2,8}]
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    mods=[[],[],[{y,0,3},{z,1,3},{y,1,10}],
          [{y,0,3},{z,1,3},{y,1,10},{z,0,7}],
          [{y,0,3,10},{z,0,7},{y,1,9},{z,1,8}],
          [{z,0,3,10},{y,0,7},{y,1,9},{z,1,8}]]
    for ls in mods:yield T,complete(trunk+ls)
    yield T,complete([{y,z,2,8},{y,0,3},{z,1,3},{y,1,10}])
    for i in range(3800):
        BB=rng.sample(B,4);CC=rng.sample(C,4);T={(2,BB[0],CC[0])}
        dirty=[{y,2,CC[1]}] if i%3 else [{y,z,2,CC[1]}]
        for _ in range(i%5):
            used={p for Q in [*anchors,*T,*dirty] for p in combinations(sorted(Q),2)}
            opts=[]
            for zz in (0,1):
                for cc in (y,z):
                    for pack in [(w,) for w in [BB[0],*C]]+list(product([BB[0]],C)):
                        R={zz,cc,*pack}
                        if not set(combinations(sorted(R),2))&used:opts.append(R)
            if opts:dirty.append(rng.choice(opts))
        if i%3==1:
            used={e for Q in [*anchors,*T,*dirty] for e in combinations(sorted(Q),2)}
            W=[v for v in range(13) if v!=2 and all(norm((c,v)) not in used for c in ext)]
            opts=[{y,z,u,v} for u,v in combinations(W,2) if norm((u,v)) not in used and not(set([u,v])&set(BB[1:]) and set([u,v])&{0,1})]
            if opts:dirty.append(rng.choice(opts))
        yield T,make_ext(T,rng,dirty=dirty)


if __name__=='__main__':
    stats=Counter()
    for i,(T,F) in enumerate(fixtures()):run(T,F,stats,bool(i%2),i==1)
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[j] for j in ('genuine dummy 1','genuine dummy 2','genuine dummy 3','fixed δ dummy','designated colors','sequential q=3','sequential q=4','reserved ξ edges','yz size 2','yz size 4'))
    print('PASS: tau=1 (0,0,1), active degrees two and three with three ordinary f colors. Fixtures and seeded examples, not a census.')
