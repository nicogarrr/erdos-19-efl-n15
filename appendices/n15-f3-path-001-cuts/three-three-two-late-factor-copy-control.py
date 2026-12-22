#!/usr/bin/env python3
"""Literal F3 path τ=1 (0,0,1), genuine f degrees three and three with two opposite-wing late leaves and a copied factor controls. Keep the disjoint control helper next to it."""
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
    if (sizes[B],sizes[C])!=(3,3) or s[f]!=2:return
    assert all(frozenset((f,c)) in F for c in ext)
    delta={B:5,C:6};P10-=set(delta.values())
    BU=[u for u in B if u not in owner]; CV=[v for v in C if v not in owner.values()]
    h=degrees(BC&fp); u={v:2-s[v]+h[v] for v in B+C}
    possible={v:2-int((a,v) in H)-int((b,v) in H) for v in BU+CV if (f,v) in H}
    choices=[(v,w) for v,w in product(BU,CV) if possible.get(v,0) and possible.get(w,0)]
    if not choices:return
    orders=list(permutations(CV[::-1] if flip else CV))
    if force:orders=orders[3:]+orders[:3]
    found=None
    for order in orders:
        dummy=set(zip(BU,order)); o=owner|dict(dummy); G=BC-tp-fp-dummy
        facts=[{(v,o[B[(i+j)%4]]) for i,v in enumerate(B)}&G for j in (1,2,3)]
        for ai in range(3):
            if len(facts[ai])!=max(map(len,facts)):continue
            for v,w in choices:
                for seq in ((v,w),(w,v)):
                    base=[2-s[f]+u[k]+any(k in e for e in facts[ai])+possible[k]-i for i,k in enumerate(seq,1)]
                    for li in (j for j in range(3) if j!=ai):
                        margin=[v+int(any(k in e for e in facts[li])) for v,k in zip(base,seq)]
                        if min(margin)>=1:
                            mi=3-ai-li
                            found=(dummy,G,[facts[ai],facts[li],facts[mi]],seq,margin,base);break
                    if found:break
                if found:break
            if found:break
        if found:break
    if not found:return
    dummy,G,Gparts,late,margin,base=found
    genuine=dummy-fp;d=len(genuine);stats['genuine dummy '+str(d)]+=1
    contacts=set(T)|genuine
    stats['late missing ordered '+str(tuple(possible[v] for v in late))]+=1
    stats['f exterior lines '+str(s[f])]+=1
    stats['second u+s '+str(u[late[1]]+any(late[1] in e for e in Gparts[0]))]+=1
    if base[1]==0:stats['second late uses extra λ margin']+=1
    if len(choices)==1 and all(possible[v]==1 and h[v]==0 and s[v]==2 for v in late):
        stats['strictly outside old cut, both second choices have u+s always one']+=1

    U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    def paint(Q,k):
        assert all(k not in U[v] for v in Q), (Q,k,U)
        for v in Q: U[v].add(k)
    for P,k in zip(Gparts,(0,3,4)):
        for e in P:paint(e,k)
    def genuine(v,c): return frozenset((v,c)) in F
    full={x for x in (xB,xC) if sum(w==x for w,v in H)==4 and s[x]==2}
    assert all(genuine(x,c) for x in full for c in (y,z))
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
    witness_pairs={}
    chosen_delta=set()
    for W,x,k,c in ((B,xC,2,y),(C,xB,1,z)):
        VV=sorted(v for w,v in H if w==f and v in W and v not in late)
        w=next((v for v in VV if any(len(Q)>2 and j==k and v in Q for Q,j in prescribed.items())),VV[0])
        chosen_delta.add(w); paint((f,w),delta[W]); paint((f,next(v for v in VV if v!=w)),k)
        if x in full:
            prescribed[frozenset((x,c))]=delta[W]
            witness_pairs[x]=y+z-c
            stats['ordinary exterior prescriptions']+=1
    for c in (y,z):stats['prescriptions per center '+str(sum(c in Q and len(Q)==2 for Q in prescribed))]+=1
    for Q,k in prescribed.items():
        if len(Q)>2:paint(Q,k)
    if d<3:witness_pairs={}
    known={};YZ=next(Q for Q in F if ext<=Q)
    if YZ not in prescribed:paint(YZ,0 if len(YZ)==2 else min(P10))
    for Q in sorted((Q for Q in F if len(Q)==4 and Q not in prescribed and Q!=YZ),key=lambda Q:tuple(sorted(Q))):
        k=min(P10-set.union(set(),*(U[v] for v in Q)));paint(Q,k)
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
        assert root is not None,(T,F,comp)
        seq=[root]
        for i in seq:seq.extend(j for j in sorted(nbr[i]) if j not in seq)
        for i in reversed(seq):
            k=min(avail(i));paint(TT[i],k)
            if f in TT[i]:
                c,=TT[i]&ext;known[c]=k
        stats['slack triple components']+=1
    stats['yz size '+str(len(YZ))]+=1
    paint((f,z),3);ext_colors={(f,z):3}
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
    leftover=set(contacts)
    request=sorted({ext_colors[x,c] for x,c in witness_pairs.items() if ext_colors[x,c] in P10})
    stats['excluded exceptional color']+=sum(ext_colors[x,c] not in P10 for x,c in witness_pairs.items())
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
        assert all(len(L)>=5-(v in chosen_delta) for v,L in lists.items())
        for n in range(1,9):
            for S in combinations(B+C,n):
                cnt=Counter(k for v in S for k in lists[v]); assert sum(min(2,q) for q in cnt.values())>=2*n,(S,T,F,lists,palette,d,Gparts,late)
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
    
    for v,m in zip(late,margin):
        assert (1 if v in B else 2) in U[f]&U[v]
        L0=PAL-U[f]-U[v]
        assert len(L0)>=m>=1,(v,m,T,F)
        paint((f,v),min(L0))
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
    T={(2,3,7)}
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    specs=[[{y,0,4},{z,1,8}],[{y,z,0,4},{z,1,8}], [{y,z,6},{y,0,4},{z,1,8}],
           [{y,0,4},{z,1,4},{z,0,8}], [{y,0,4},{z,1,4},{z,0,8},{y,1,9},{y,z,6,10}]]
    for dirty in specs:yield T,complete(dirty)
    for i in range(4500):
        BB=rng.sample(B,4);CC=rng.sample(C,4);T={(2,BB[0],CC[0])}
        if i%4==0:dirty=[{y,0,BB[1]},{z,1,CC[1]}]
        elif i%4==1:dirty=[{y,z,0,BB[1]},{y,1,CC[1]},{z,1,BB[2]}]
        elif i%4==2:dirty=[{y,0,BB[1]},{z,1,BB[1]},{z,0,CC[1]}]
        else:dirty=[{y,0,BB[1],CC[1]},{z,1,CC[1]}]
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
    for i,(T,F) in enumerate(fixtures()):run(T,F,stats,bool(i%2),i in (1,2))
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[j] for j in ('sequential q=3','sequential q=4','yz size 2','yz size 3','yz size 4','second late uses extra λ margin','strictly outside old cut, both second choices have u+s always one'))
    print('PASS: tau=1 (0,0,1), active degrees three and three and a missing zero in both wings, fz colored λ. Directed and seeded checks, not a census.')
