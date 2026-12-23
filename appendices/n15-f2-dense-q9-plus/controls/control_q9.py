#!/usr/bin/env python3
"""Deterministic sampled geometry and literal proof replay for Q=9, T<=8."""
from collections import Counter
from itertools import combinations, product
from random import Random
from geom_base import (A,B,W,X,V,ANCHORS,PAIRS,PID,WPAIRS,COLORS,exterior_shapes,
                       sample_lift,all_trip_sets,sdr,pmask,pairs)


def verify(quads,triples,s):
    n=len(triples)
    used=[0]*15; color={}; own=0
    a=Counter(v for l in ANCHORS for v in l)
    q=Counter(v for l in quads for v in l)
    t=Counter(v for l in triples for v in l)
    phases=[]
    def assign(line,c):
        assert c and c<=COLORS and c.bit_count()==1
        assert all((used[v]&c)==0 for v in line),(line,c)
        for v in line: used[v]|=c
        color[line]=c
    def remove(line,c):
        for v in line: used[v]^=c
        del color[line]
    def allowed(line):
        mask=COLORS
        for v in line: mask &= ~used[v]
        return mask
    def star(c):
        L=tuple(e for e in genuine if c in e and e not in color)
        if not L: return
        opts=[allowed(e) for e in L]; ass=sdr(opts); assert ass is not None
        for i,e in enumerate(L): assign(e,ass[i])
        phases.append('star')
    def solve(todo):
        if not todo: return True
        e=min(todo,key=lambda e:allowed(e).bit_count())
        opts=allowed(e); tail=tuple(x for x in todo if x!=e)
        while opts:
            c=opts&-opts; opts^=c; assign(e,c)
            if solve(tail): return True
            remove(e,c)
        return False
    for i,l in enumerate(ANCHORS+quads): assign(l,1<<i)
    for l in ANCHORS+quads+triples:
        m=pmask(l); assert not m&own; own|=m
    genuine=tuple(l for i,l in enumerate(PAIRS) if not own>>i&1)
    d=Counter(v for l in genuine for v in l)
    assert len(genuine)==31-3*n
    if n<=4:
        for i,l in enumerate(triples,11): assign(l,1<<i)
    else:
        def quad_match(i, mask):
            if i==n: return ()
            best=quad_match(i+1,mask)
            for j,Q in enumerate(quads):
                if mask>>j&1 or set(Q)&set(triples[i]): continue
                alt=((i,j),)+quad_match(i+1,mask|(1<<j))
                if len(alt)>len(best): best=alt
            return best
        from functools import lru_cache
        quad_match=lru_cache(None)(quad_match)
        matched=quad_match(0,0)
        U=tuple(i for i in range(n) if all(i!=j for j,k in matched))
        need=n-4
        ass={}
        for i,j in matched[:need]: ass[i]=1<<(2+j)
        def pair_match(ids):
            if not ids: return ()
            i,*tail=ids
            best=pair_match(tail)
            for j in tail:
                if set(triples[i])&set(triples[j]): continue
                alt=((i,j),)+pair_match(tuple(k for k in tail if k!=j))
                if len(alt)>len(best): best=alt
            return best
        if len(ass)<need:
            pairs=pair_match(U)
            assert len(pairs)>=need-len(ass),(quads,triples,matched,pairs)
        else: pairs=()
        fresh=11
        for i,j in pairs[:need-len(ass)]:
            ass[i]=ass[j]=1<<fresh; fresh+=1
        for i,l in enumerate(triples):
            if i not in ass: ass[i]=1<<fresh; fresh+=1
            assign(l,ass[i])
        assert fresh==15
        phases.append(f'quad matching {len(matched)}')
    if n<=4:
        cs=tuple(sorted((v for v in W if q[v]<=2),key=q.__getitem__)) + tuple(v for v in A+B if q[v]==0)
        assert len(cs)<=3
        if len(cs)==3:
            phases.append('three centres')
            assert all(q[v]>=2 for v in A+B if v not in cs)
        for v in cs: star(v)
    elif n<8:
        danger=[v for v in V if d[v]>=8]
        if not danger: danger=[v for v in W if q[v]==1 and d[v]==7]
        if danger:
            v=danger[0]; star(v); phases.append('small residual')
            rank=Counter(u for e in genuine if e not in color for u in e)
            threshold=(4 if n==5 else (3 if d[v]>=8 else 4))
            if rank and max(rank.values())>threshold:
                v=max(rank,key=rank.get); star(v); phases.append('second star')
                rem=tuple(e for e in genuine if e not in color)
                assert len(rem)<=(4 if n==5 else 1)
                assert solve(rem)
    rem=tuple(e for e in genuine if e not in color)
    rd=Counter(v for e in rem for v in e)
    for u,v in rem:
        assert allowed((u,v)).bit_count()>=max(rd[u]+rd[v]//2,rd[v]+rd[u]//2),(s,n,quads,triples,u,v,d[u],d[v],phases)
    assert solve(rem)
    own=0; seen=[0]*15
    for l,c in color.items():
        m=pmask(l); assert not m&own; own|=m
        for v in l: assert not seen[v]&c; seen[v]|=c
    assert own.bit_count()==105
    return tuple(phases),2*len(rem)


def main():
    rng=Random(1910); stats=Counter()
    for s in range(5):
        if s<4:
            shapes=list(exterior_shapes(9,s))
        else:
            shapes=[((tr,),edges) for tr in combinations(W,4) for edges in combinations(sorted(WPAIRS-pairs(tr)),8)]
        rng.shuffle(shapes)
        print('labelled W shape count',s,len(shapes),flush=True)
        for tr,es in shapes[:min(len(shapes),15 if s<2 else 8)]:
            h=product((0,1,4,5,X),repeat=s) if s<4 else ((None,),)
            for hosts in h:
                quads=sample_lift(tr,es,hosts,rng)
                if quads is None: continue
                stats[s,'host lifts sampled']+=1
                per_t=Counter()
                for trips in all_trip_sets(quads):
                    tt=len(trips)
                    if tt>8 or per_t[tt]>=10: continue
                    per_t[tt]+=1
                    ps,n=verify(quads,trips,s)
                    stats[s,'spaces verified']+=1
                    stats[s,'directed residual checks']+=n
                    stats[s,f'T={len(trips)}']+=1
                    stats.update((s,p) for p in ps)
        print('checked',s,stats[s,'spaces verified'],flush=True)
    for (s,k),val in sorted(stats.items()): print(s,k,val)

if __name__=='__main__':main()
