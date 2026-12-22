#!/usr/bin/env python3
"""Independent orbit counts for 0..4 marked lines on a fixed F3 triangle.

Burnside averages fixed compatible unordered subsets over the full anchor
stabilizer. No point masks of incidences, canonical profiles or templates.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial

WINGS = [tuple(range(3*i, 3*i+3)) for i in range(3)]
OUTSIDE = tuple(range(9,12))
J = (12,13,14)
Q = [set(WINGS[i]) | (set(J)-{J[i]}) for i in range(3)]
MARKS = [s for k in (3,4) for s in combinations(range(15), k)
         if all(len(set(s)&a)<=1 for a in Q)]
MASKS = [sum(1<<i for i in s) for s in MARKS]
INDEX = {m:i for i,m in enumerate(MASKS)}
N = len(MARKS)
ADJ = [sum(1<<j for j,m in enumerate(MASKS) if (m&n).bit_count()<=1) for n in MASKS]
SIZE = list(map(len,MARKS))
SIZE3 = sum(1<<i for i in range(N) if SIZE[i]==3)
SIZE4 = ((1<<N)-1)^SIZE3
AFTER = [((1<<N)-1)^((1<<(i+1))-1) for i in range(N)]
SMALL_PERMS = tuple(permutations(range(3)))

def indexes(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit

def group():
    for p in SMALL_PERMS:
        for a,b,c,d in product(SMALL_PERMS,repeat=4):
            yield tuple(WINGS[p[i]][j] for i,order in enumerate((a,b,c)) for j in order) + tuple(OUTSIDE[j] for j in d) + tuple(J[j] for j in p)

def fixed_marks(point_map):
    bit=[1<<i for i in point_map]
    sigma=[INDEX[sum(bit[i] for i in s)] for s in MARKS]
    fixed=sum(1<<i for i,j in enumerate(sigma) if i==j)
    f=Counter({():1, (3,):(fixed&SIZE3).bit_count(), (4,):(fixed&SIZE4).bit_count()})
    for i in indexes(fixed):
        rest=fixed&ADJ[i]&AFTER[i]
        for a,mask in ((3,SIZE3),(4,SIZE4)):
            f[tuple(sorted((SIZE[i],a)))]+=(rest&mask).bit_count()
        for j in indexes(rest):
            last=rest&ADJ[j]&AFTER[j]
            for a,mask in ((3,SIZE3),(4,SIZE4)):
                f[tuple(sorted((SIZE[i],SIZE[j],a)))]+=(last&mask).bit_count()
            for k in indexes(last):
                fourth=last&ADJ[k]&AFTER[k]
                base=(SIZE[i],SIZE[j],SIZE[k])
                f[tuple(sorted(base+(3,)))]+=(fourth&SIZE3).bit_count()
                f[tuple(sorted(base+(4,)))]+=(fourth&SIZE4).bit_count()
    pairs=[]
    for i,j in enumerate(sigma):
        if i>=j or not (ADJ[i]>>j)&1:
            continue
        k=sigma[j]
        a=SIZE[i]
        if k==i:
            f[(a,a)]+=1
            pairs.append((i,j,a))
            rest=fixed&ADJ[i]&ADJ[j]
            for b,mask in ((3,SIZE3),(4,SIZE4)):
                f[tuple(sorted((a,a,b)))]+=(rest&mask).bit_count()
            for b in indexes(rest):
                last=rest&ADJ[b]&AFTER[b]
                base=(a,a,SIZE[b])
                f[tuple(sorted(base+(3,)))]+=(last&SIZE3).bit_count()
                f[tuple(sorted(base+(4,)))]+=(last&SIZE4).bit_count()
        elif k>i and ((ADJ[i]&ADJ[j])>>k)&1:
            l=sigma[k]
            if l==i:
                f[(a,a,a)]+=1
                rest=fixed&ADJ[i]&ADJ[j]&ADJ[k]
                for b,mask in ((3,SIZE3),(4,SIZE4)):
                    f[tuple(sorted((a,a,a,b)))]+=(rest&mask).bit_count()
            elif l>i and sigma[l]==i and ((ADJ[i]&ADJ[j]&ADJ[k])>>l)&1:
                f[(a,a,a,a)]+=1
    for (i,j,a),(k,l,b) in combinations(pairs,2):
        if (((ADJ[i]&ADJ[j])>>k)&1) and (((ADJ[i]&ADJ[j])>>l)&1):
            f[tuple(sorted((a,a,b,b)))]+=1
    return f

def main():
    total=Counter()
    seen=set()
    for g in group():
        assert g not in seen
        seen.add(g)
        total.update(fixed_marks(g))
    order=len(seen)
    assert order==factorial(3)**5
    print('legal marks:',N,'full stabilizer order:',order)
    for d in range(5):
        v=[]
        for key,count in sorted(total.items()):
            if len(key)==d:
                q,r=divmod(count,order)
                assert not r
                v.append((key,q))
        print(d,'marks:',sum(q for _,q in v),'orbits;',v)

if __name__=='__main__':
    main()
