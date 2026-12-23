#!/usr/bin/env python3
"""Independent accepted-family/colouring verifier, secant support 14, Q=4 or 5.
Usage: python3 verify-q45-z1.py Q witness.jsonl.gz
Each JSONL row is [sorted long lines, [[line, colour], ...]].
Uses only Python standard library; the witness constructor is not imported.
"""
from collections import Counter
from itertools import combinations, permutations, product
import gzip
import json
import sys

A,B,U = tuple(range(4)), tuple(range(4,8)), tuple(range(8,13))
x,y=13,14
anchors=(A+(x,),B+(x,))
P5=tuple(dict(zip(U,p)) for p in permutations(U))
E=tuple(combinations(range(15),2))
ebit={e:1<<i for i,e in enumerate(E)}


def mask(L):
    return sum(ebit[e] for e in combinations(L,2))


def key(longlines):
    return bytes(w for L in sorted(longlines) for w in (*L, 15))


def cert(path):
    result=set()
    with gzip.open(path,'rt') as f:
        for row in f:
            L, colouring=json.loads(row)
            k=key(L)
            assert k not in result
            result.add(k)
            union=0
            lengths=[0]*15
            called=[]
            for points, colour in colouring:
                assert points==sorted(set(points)) and len(points)>=2
                assert 0<=colour<15 and all(0<=v<15 for v in points)
                b=sum(1<<v for v in points)
                assert lengths[colour]&b==0
                lengths[colour]|=b
                p=mask(points)
                assert p&union==0
                union|=p
                if len(points)>=3:
                    called.append(points)
            assert union==(1<<105)-1 and sorted(called)==L
    return result


def normalize(seq):
    seen={}
    return tuple(seen.setdefault(v,len(seen)) for v in seq)


def move(L,p):
    return tuple(sorted(p[w] for w in L))


def layouts(Q):
    edges=tuple(combinations(U,2))
    exceptional=tuple(combinations(U,3))+tuple(combinations(U,4))
    for u in range(Q+1):
        if u+3*(Q-u)>10:
            continue
        for C in combinations(edges,u):
            for selected in combinations(exceptional,Q-u):
                faces=tuple(mask(L) for L in C+selected)
                if any(a&b for a,b in combinations(faces,2)):
                    continue
                for roles in product(*[(0,1,2) if len(q)==3 else (3,) for q in selected]):
                    if (C,selected,roles)!=min(
                        (tuple(sorted(move(e,p) for e in C)),tuple(e for e,_ in D),tuple(r for _,r in D))
                        for p in P5
                        for D in [tuple(sorted((move(L,p),r) for L,r in zip(selected,roles)))]
                    ):
                        continue
                    yield C,selected,roles


def lifts(C,L,R):
    domains=tuple(C+tuple(v for v,r in zip(L,R) if r==i) for i in (0,1))
    sides=[]
    for d in domains:
        incompatible=[(i,j) for i,j in combinations(range(len(d)),2) if set(d[i])&set(d[j])]
        sides.append([z for z in product(range(4),repeat=len(d))
                      if normalize(z)==z and all(z[i]!=z[j] for i,j in incompatible)])
    u=len(C)
    for aa,bb in product(*sides):
        if len(set(zip(aa[:u],bb[:u])))!=u:
            continue
        QL=[(a,b+4,*e) for a,b,e in zip(aa,bb,C)]
        aa=iter(aa[u:]);bb=iter(bb[u:])
        supports=(lambda:(next(aa),),lambda:(next(bb)+4,),lambda:(x,),lambda:())
        for e,r in zip(L,R):
            QL.append(tuple(sorted(e+supports[r]())))
        used=mask(anchors[0])|mask(anchors[1]); good=True
        for q in QL:
            p=mask(q)
            if used&p:
                good=False
                break
            used|=p
        if good:
            yield tuple(QL),used


def compatible(arr,n,start=0,used=0,prefix=()):
    if n==0:
        yield prefix,used
        return
    left=len(arr)-n+1
    for i in range(start,left):
        L,p=arr[i]
        if not p&used:
            yield from compatible(arr,n-1,i+1,used|p,prefix+(L,))


def verify(Q,T,witness):
    remain=cert(witness)
    shapes=Counter(); base=Counter(); counter=Counter()
    allternas=[(L,mask(L), L[0] in A and L[1] in B and L[2] in U) for L in combinations(range(14),3)]
    for C,L,R in layouts(Q):
        u=len(C);shapes[u]+=1
        bnd=10-u-sum(len(e)*(len(e)-1)//2 for e in L)
        for QL,used in lifts(C,L,R):
            base[u]+=1
            trans=[(e,p) for e,p,is_trans in allternas if is_trans and not used&p]
            other=[(e,p) for e,p,is_trans in allternas if not is_trans and not used&p]
            for n in range(min(T,bnd)+1):
                for N,un in compatible(other,n):
                    candidates=[(e,p) for e,p in trans if not un&p]
                    for TT,_ in compatible(candidates,T-n):
                        idx=key(anchors+QL+N+TT)
                        assert idx in remain,(u,QL,N,TT)
                        remain.remove(idx)
                        counter[u,n]+=1
    assert not remain,len(remain)
    print('FAV',Q,T,sum(counter.values()),dict(sorted(shapes.items())),dict(sorted(base.items())),dict(sorted(counter.items())))

if __name__=='__main__':
    Q=int(sys.argv[1]);assert Q in (4,5,6)
    verify(Q,int(sys.argv[3]) if len(sys.argv)>3 else 21-2*Q,sys.argv[2])
