#!/usr/bin/env python3
"""Independent deterministic geometric controls. W-shape counts exact; full spaces sampled."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random
import csv
import sys

X=8
A=tuple(range(4)); B=tuple(range(4,8)); W=tuple(range(9,15)); V=tuple(range(15))
ANCHORS=(A+(X,), B+(X,))
PAIRS=tuple(combinations(V,2)); PID={e:i for i,e in enumerate(PAIRS)}
WPAIRS=set(combinations(W,2))
COLORS=(1<<15)-1

def pairs(line):
    return set(combinations(sorted(line),2))

def pmask(line):
    return sum(1<<PID[e] for e in pairs(line))

def exterior_shapes(q,s):
    for tr in combinations(combinations(W,3),s):
        used=set().union(*(pairs(t) for t in tr))
        if len(used)!=3*s: continue
        for edges in combinations(sorted(WPAIRS-used),q-s):
            wq=Counter(v for l in tr+edges for v in l)
            if max(wq.values())<=4:
                yield tr, edges

def sample_lift(tr, edges, hosts, rng):
    q4=tuple(tuple(sorted(t+(() if h is None else (h,)))) for t,h in zip(tr,hosts))
    if sum(len(pairs(q)) for q in q4)!=len(set().union(*(pairs(q) for q in q4))): return None
    ma={w:sum(1<<h for t,h in zip(tr,hosts) if w in t and h in A) for w in W}
    mb={w:sum(1<<(h-4) for t,h in zip(tr,hosts) if w in t and h in B) for w in W}
    budget=[7000]
    def rec(todo, taken):
        if not todo: return ()
        budget[0]-=1
        if budget[0]<0: return None
        def opts(e):
            w,z=e
            return [(a,b) for a,b in product(range(4),repeat=2)
                    if not (ma[w]|ma[z])>>a&1 and not (mb[w]|mb[z])>>b&1
                    and not taken>>(4*a+b)&1]
        e,pool=min(((e,opts(e)) for e in todo),key=lambda ep:len(ep[1])); w,z=e
        rng.shuffle(pool)
        for a,b in pool:
            ea,eb=1<<a,1<<b
            ma[w]|=ea; ma[z]|=ea; mb[w]|=eb; mb[z]|=eb
            tail=rec(tuple(t for t in todo if t!=e),taken|(1<<(4*a+b)))
            ma[w]^=ea; ma[z]^=ea; mb[w]^=eb; mb[z]^=eb
            if tail is not None: return ((a,b+4,w,z),)+tail
    result=rec(edges,0)
    return q4+result if result is not None else None

def all_trip_sets(quads):
    m=0
    for l in ANCHORS+quads:
        p=pmask(l); assert not m&p; m|=p
    candidates=[(l,pmask(l)) for l in combinations(V,3) if not m&pmask(l)]
    def rec(start, mask, lines):
        yield lines
        for i in range(start,len(candidates)):
            l,p=candidates[i]
            if not mask&p: yield from rec(i+1,mask|p,lines+(l,))
    yield from rec(0,m,())

def sdr(options):
    def rec(todo, used, out):
        if not todo: return out
        ix=min(todo,key=lambda j:(options[j]&~used).bit_count())
        mask=options[ix]&~used
        while mask:
            bit=mask&-mask; mask^=bit
            r=rec(tuple(j for j in todo if j!=ix),used|bit,out|{ix:bit})
            if r is not None: return r
    return rec(tuple(range(len(options))),0,{})

def cross_check(quads,triples):
    anchors=ANCHORS
    long=anchors+quads+triples
    q=Counter(v for l in quads for v in l); t=Counter(v for l in triples for v in l)
    deferred=tuple(v for v in A+B if q[v]==0 and t[v]==0)
    qn=len(quads)
    assert qn==11 or not deferred
    ac=Counter(v for l in anchors for v in l)
    options=[]
    for l in triples:
        options.append(sum(1<<i for i,Q in enumerate(quads,2) if set(l).isdisjoint(Q)) |
                       (COLORS^((1<<(2+qn))-1)))
    saved=sdr(options); assert saved is not None
    used=[0]*15; color={}; owned=0
    def assign(line,c):
        assert c and c<=COLORS and c.bit_count()==1
        assert all((used[v]&c)==0 for v in line), (line,c)
        for v in line: used[v]|=c
        color[line]=c
    for i,l in enumerate(anchors+quads): assign(l,1<<i)
    for i,l in enumerate(triples): assign(l,saved[i])
    for l in long:
        m=pmask(l); assert not (m&owned); owned|=m
    genuine=tuple(e for i,e in enumerate(PAIRS) if not owned>>i&1)
    residual=tuple(e for e in genuine if set(e).isdisjoint(deferred))
    rd=Counter(v for e in residual for v in e)
    for u,v in residual:
        available=(COLORS&~(used[u]|used[v])).bit_count()
        assert available>=max(rd[u]+rd[v]//2,rd[v]+rd[u]//2), (quads,triples,u,v)
        for i,j in ((u,v),(v,u)):
            assert 3*ac[i]+2*q[i]+t[i]+ac[j]+(q[j]+1)//2>=6
    def colour(todo):
        if not todo: return True
        e=min(todo,key=lambda e:(COLORS&~(used[e[0]]|used[e[1]])).bit_count())
        u,v=e; opt=COLORS&~(used[u]|used[v]); tail=tuple(x for x in todo if x!=e)
        while opt:
            c=opt&-opt; opt^=c; assign(e,c)
            if colour(tail): return True
            used[u]^=c; used[v]^=c; del color[e]
        return False
    assert colour(residual)
    for u in deferred:
        star=[e for e in genuine if u in e and e not in color]
        opt=[COLORS&~(used[e[0]]|used[e[1]]) for e in star]
        choice=sdr(opt); assert choice is not None
        for i,e in enumerate(star): assign(e,choice[i])
    assert len(color)==len(long)+len(genuine)
    seen_p=set(); seen_c=[set() for _ in V]
    for l,c in color.items():
        p=pairs(l); assert seen_p.isdisjoint(p); seen_p|=p
        for v in l:
            assert c not in seen_c[v]; seen_c[v].add(c)
    assert len(seen_p)==105
    return len(residual),len(deferred)

def boundary_lifts(predicate):
    # Two disjoint xWWW traces force all nine K3,3 edges for the ordinary quads.
    # Fixing independent A and B relabellings makes colours 0,1,2 on the first row.
    tr=(W[:3],W[3:]); es=tuple(product(*tr))
    partial=(0,1,2)
    def proper(pre):
        if len(pre)==9:
            yield pre
            return
        i=len(pre); r,c=divmod(i,3)
        ban=set(pre[3*r:i])|set(pre[c:i:3])
        for colour in range(4):
            if colour not in ban: yield from proper(pre+(colour,))
    vals=tuple(proper(partial))
    for a,b in product(vals,repeat=2):
        if len(set(zip(a,b)))!=9: continue
        quads=tuple((a0,b0+4,w,z) for (w,z),a0,b0 in zip(es,a,b)) + tuple((X,)+t for t in tr)
        result=predicate(quads)
        if result is not None:
            return quads,result
    return None


def main():
    rng=Random(19); counts=Counter()
    for q,s in ((11,0),(11,1),(11,2),(12,0)):
        shapes=list(exterior_shapes(q,s)); rng.shuffle(shapes)
        print('labelled W profiles',q,s,len(shapes))
        # Denser s=2 deliberately probes x/x, x/private and both sides private.
        for tr,edges in shapes[:min(len(shapes),60)]:
            combos=tuple(product((0,1,4,5,X),repeat=s))
            for hosts in combos:
                quads=sample_lift(tr,edges,hosts,rng)
                if quads is None: continue
                counts[q,s,'quad controls']+=1
                for triples in all_trip_sets(quads):
                    edge_count,nzero=cross_check(quads,triples)
                    counts[q,s,'spaces']+=1
                    counts[q,s,'inequalities']+=2*edge_count
                    counts[q,s,'deferred stars']+=nzero
                    counts[q,s,f'T={len(triples)}']+=1
    for (q,s,k),count in sorted(counts.items()): print(q,s,k,count)
    z=boundary_lifts(lambda q: () if len({v for l in q for v in l if v in A+B})==6 else None)
    assert z is not None
    assert cross_check(*z)[1]==2
    print('targeted K3,3 witness: two restored stars', z)
    h=boundary_lifts(lambda q: next((t for t in all_trip_sets(q) if len(t)==6),None))
    if h is None:
        print('targeted K3,3 normalized lane: no six-triple realization')
    else:
        edge_count,nzero=cross_check(*h)
        print('targeted K3,3 six-triple witness',h)
        print('targeted K3,3 six-triple residual size and zero stars',edge_count,nzero)
    if len(sys.argv)>1:
        with open(sys.argv[1],newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                if row['family']=='F2' and int(row['key'].split('/')[2].split('.')[1])>=11:
                    print('v31',row['key'])

if __name__=='__main__': main()
