#!/usr/bin/env python3
"""Verify colours and next-layer coverage by direct addition to certified parent spaces."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
from verify import verify_colouring


@lru_cache(None)
def members(m):
    return frozenset(i for i in range(m.bit_length()) if m&(1<<i))


@lru_cache(maxsize=100000)
def canonical(t,q,signature):
    n=t+q+1
    shared=[members(m) for m in signature]
    # Refine an ordered partition of the line labels starting with sizes.
    cells=[range(1),range(1,1+q),range(1+q,n)]
    cells=[tuple(c) for c in cells if c]
    def refine(cells):
        while True:
            rank={i:k for k,c in enumerate(cells) for i in c}
            refined=[]
            for cell in cells:
                buckets={}
                for i in cell:
                    key=tuple(sorted(tuple(sorted(rank[x] for x in s)) for s in shared if i in s))
                    buckets.setdefault(key,[]).append(i)
                refined.extend(tuple(buckets[k]) for k in sorted(buckets))
            if refined==cells: return cells
            cells=refined
    def image(order):
        pos={j:1<<i for i,j in enumerate(order)}
        return tuple(sorted(sum(pos[i] for i in s) for s in shared))
    def visit(cells):
        cells=refine(cells)
        if n<=10:
            return min(image(tuple(x for c in order for x in c))
                       for order in product(*(permutations(c) for c in cells)))
        idx=min((i for i,c in enumerate(cells) if len(c)>1),
                key=lambda i:(len(cells[i]),i),default=None)
        if idx is None: return image(tuple(c[0] for c in cells))
        return min(visit(cells[:idx]+[(v,),tuple(x for x in cells[idx] if x!=v)]+cells[idx+1:])
                   for v in cells[idx])
    return visit(cells)


def rows(path,target):
    with path.open(encoding='ascii') as stream:
        for row in stream:
            ts,qs,z,ms,w=row.split()
            if (int(ts),int(qs))!=target: continue
            yield int(z),tuple(map(int,ms.split('.'))) if ms!='-' else (),w


def compact_key(z,ms):
    return str(z)+' '+'.'.join(map(str,ms))


def verify(t,q,witnesses,parents,start=None,stop=None,seenfile=None,colour_only=False):
    target=(t,q); pt=t-1 if t else 0; pq=q if t else q-1
    sizes=[5]+[4]*pq+[3]*pt
    fresh=1<<len(sizes); k=3 if t else 4
    witness={}; incidence=0
    for z,ms,w in rows(witnesses,target):
        key=(z,ms) if start is None else compact_key(z,ms)
        assert key not in witness
        if start is None:
            assert ms==canonical(t,q,ms),(z,ms)
            incidence+=verify_colouring(t,q,z,ms,w)
        witness[key]=False if start is None else len(witness)
    seen=bytearray(len(witness)) if start is not None else None
    if colour_only:
        print(f'PASS literal t={t} q={q} orbits={len(witness)} pair_owners={105*len(witness)} colour_incidences={incidence}')
        return
    expected=Counter(); raw=0; pc=0; count=0
    for j,(z,ms,_) in enumerate(rows(parents,(pt,pq))):
        count+=1
        if start is not None and not start<=j<stop: continue
        pc+=1
        # Rebuild the incidence list for all 15 *individual* points (not masks
        # selected by type, unlike the producer). Unused points are included.
        geom=list(ms)
        for i,s in enumerate(sizes): geom.extend([1<<i]*(s-sum(bool(m>>i&1) for m in ms)))
        assert len(geom)+z==15
        geom.extend([0]*z)
        # Build the forward adjacency of the graph of pairs not yet owned by
        # long lines. Enumerate its k-cliques in increasing point order.
        forward=[sum(1<<j for j in range(i+1,15) if not geom[i]&geom[j]) for i in range(15)]
        def cliques(candidates,left,chosen=()):
            while candidates:
                bit=candidates&-candidates
                candidates^=bit
                i=bit.bit_length()-1
                if left==1: yield chosen+(i,)
                elif (nearby:=candidates&forward[i]).bit_count()>=left-1:
                    yield from cliques(nearby,left-1,chosen+(i,))
        raw_children=set()
        for line in cliques((1<<15)-1,k):
            child=tuple(geom[i]|fresh if i in line else geom[i] for i in range(15))
            raw_children.add((child.count(0),tuple(sorted(m for m in child if m.bit_count()>=2))))
        for z1,s1 in raw_children:
            canon=canonical(t,q,s1)
            key=(z1,canon) if start is None else compact_key(z1,canon)
            assert key in witness,(pt,pq,z,ms,key)
            raw+=1
            if seen is None:
                if not witness[key]: expected[z1]+=1
                witness[key]=True
            else:
                wi=witness[key]
                if not seen[wi]: expected[z1]+=1
                seen[wi]=1
    if start is not None:
        assert 0<=start<stop<=count and pc==stop-start
        with seenfile.open('w',encoding='ascii') as f:
            print(t,q,start,stop,count,sha256(witnesses.read_bytes()).hexdigest(),sha256(parents.read_bytes()).hexdigest(),file=f)
            for i,present in enumerate(seen):
                if present: print(i,file=f)
        print(f'PASS coverage shard t={t} q={q} [{start},{stop})/{count} witnessed={sum(expected.values())}')
        return
    assert pc and all(witness.values()),(t,q,pc,sum(not v for v in witness.values()))
    print(f'PASS t={t} q={q} m={96-2*t-5*q} parents={pc} candidates={raw} orbits={dict(sorted(expected.items()))} colour_incidences={incidence} pair_owners={105*len(witness)}')


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=ArgumentParser(); p.add_argument('t',type=int); p.add_argument('q',type=int)
    p.add_argument('witnesses',type=Path); p.add_argument('parents',type=Path)
    p.add_argument('--colour-only',action='store_true'); p.add_argument('--window',nargs=2,type=int)
    p.add_argument('--seenfile',type=Path)
    a=p.parse_args(); assert (a.window is None)==(a.seenfile is None)
    assert not (a.colour_only and a.window is not None)
    start,stop=a.window or (None,None)
    verify(a.t,a.q,a.witnesses,a.parents,start,stop,a.seenfile,a.colour_only)

if __name__=='__main__': main()
