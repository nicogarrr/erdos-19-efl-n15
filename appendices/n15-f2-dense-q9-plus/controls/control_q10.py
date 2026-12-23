#!/usr/bin/env python3
"""Deterministic sampled geometry and literal proof replay for Q=10, T<=6."""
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
    assert len(genuine)==25-3*n
    fresh=COLORS^((1<<12)-1)
    options=[allowed(l)&~3 for l in triples]
    if s and n<=3:
        ass={i:1<<(12+i) for i in range(n)}
    else:
        ass=sdr(options)
    if ass is None:
        assert n==6 and s
        trans=tuple(i for i,l in enumerate(triples) if sum(v in W for v in l)==1)
        assert len(trans)>=3
        if len(trans)>=4:
            targets=list(combinations(trans,2))
        else:
            targets=list(product(trans,[j for j in range(6) if j not in trans]))
        ass=None
        for i,j in targets:
            if set(triples[i])&set(triples[j]): continue
            rest=tuple(k for k in range(6) if k not in (i,j))
            if len([k for k in rest if k in trans])<2: continue
            c=1<<12
            opts=[options[k]&~c for k in rest]
            a2=sdr(opts)
            if a2 is not None:
                ass={i:c,j:c}|{k:a2[idx] for idx,k in enumerate(rest)};break
        assert ass is not None
        phases.append('shared fresh branch')
    for i,l in enumerate(triples): assign(l,ass[i])

    if s==0:
        lows=tuple(sorted((v for v in W if q[v]<=2),key=lambda v:bool(t[v])))
        for v in lows: star(v)
    elif n<=3:
        cs=tuple(v for v in W if q[v]<=2)+tuple(v for v in A+B if q[v]==0)
        if len(cs)==3: phases.append('three centres')
        for v in cs: star(v)
    elif n in (4,5):
        danger=[v for v in V if d[v]>=8]
        if not danger: danger=[v for v in W if q[v]==1 and d[v]==7]
        if danger:
            v=danger[0]; star(v); phases.append('small residual')
            rank=Counter(u for e in genuine if e not in color for u in e)
            threshold=3 if d[v]>=8 else 4
            if rank and max(rank.values())>threshold:
                v=max(rank,key=rank.get); star(v); phases.append('second star')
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
    for s in range(4):
        if s<3:
            shapes=list(exterior_shapes(10,s))
        else:
            shapes=[((tr,),tuple(sorted(WPAIRS-pairs(tr)))) for tr in combinations(W,4)]
        rng.shuffle(shapes)
        print('labelled W shape count',s,len(shapes),flush=True)
        for tr,es in shapes[:min(len(shapes),50 if s<2 else 30)]:
            h=product((0,1,4,5,X),repeat=s) if s<3 else ((None,),)
            for hosts in h:
                quads=sample_lift(tr,es,hosts,rng)
                if quads is None: continue
                stats[s,'host lifts sampled']+=1
                for trips in all_trip_sets(quads):
                    if len(trips)>6: continue
                    ps,n=verify(quads,trips,s)
                    stats[s,'spaces verified']+=1
                    stats[s,'directed residual checks']+=n
                    stats[s,f'T={len(trips)}']+=1
                    stats.update((s,p) for p in ps)
        print('checked',s,stats[s,'spaces verified'],flush=True)
    for (s,k),val in sorted(stats.items()): print(s,k,val)

if __name__=='__main__':main()
