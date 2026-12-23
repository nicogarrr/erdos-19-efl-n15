#!/usr/bin/env python3
"""Reconstruct Q3,z1 disjoint bases; first-use labels along exterior traces."""
from itertools import combinations, permutations, product

A=tuple(range(5)); B=tuple(range(5,10)); U=tuple(range(10,14))
W=tuple(combinations(U,2)); group=tuple(dict(zip(U,p)) for p in permutations(U))

def exes():
    for C in combinations(W,3):
        if C==min(tuple(sorted(tuple(sorted(p[w] for w in e)) for e in C)) for p in group):
            yield C,()
    # One nonordinary quad: its trace is the complement of a star. The
    # private vertex may be taken in A by swapping the two quintets.
    tr=U[:3]
    star=tuple(e for e in W if not set(e)<=set(tr))
    yield star[:2],tr

def side(traces):
    for seq in product(range(5),repeat=len(traces)):
        d={}
        if tuple(d.setdefault(v,len(d)) for v in seq)!=seq:
            continue
        if any(seq[i]==seq[j] and set(traces[i])&set(traces[j]) for i,j in combinations(range(len(traces)),2)):
            continue
        yield seq

def run():
    base=[]
    for C,H in exes():
        u=len(C)
        for sa,sb in product(side(C+((H,) if H else ())),side(C)):
            if len(set(zip(sa,sb)))!=u:
                continue
            L=[(a,b+5,*e) for a,b,e in zip(sa,sb,C)]
            if H:L.append((sa[-1],*H))
            assert len(L)==3
            assert len(set(p for l in L for p in combinations(l,2)))==18
            base.append((u,tuple(sorted(L))))
    assert len(base)==len(set(base))
    for i,(u,L) in enumerate(sorted(base)):
        print(i,u,*(sum(1<<x for x in l) for l in L))
if __name__=='__main__':run()
