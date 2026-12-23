"""Cyclic K8 factor plus possible pure triple insertion, and guard census."""
from itertools import combinations, permutations
from collections import Counter
import json

def rr(a,b):
    return b if a==7 else a if b==7 else (4*(a+b))%7

def palette(vertices, pure, marks):
    """Return certified palette on W skeleton (including all mark pairs) and its labels."""
    universe=set(combinations(sorted(vertices),2));pure_pairs={e for t in pure for e in combinations(t,2)}
    intersect=(len(pure)==2 and bool(set(pure[0])&set(pure[1])))
    for p in permutations(range(8)):
        lbl=dict(zip(sorted(vertices),p))
        def cx(e):return rr(*[lbl[v] for v in e])
        if intersect:
            a=next(iter(set(pure[0])&set(pure[1])));b,c=tuple(x for x in pure[0] if x!=a);e,f=tuple(x for x in pure[1] if x!=a)
            c2=cx((e,f))
            if c2 not in (cx((a,b)),cx((a,c))):continue
        if any(len({cx(e) for e in row})!=len(row) for row in marks):continue
        out={e:cx(e) for e in universe-pure_pairs};out.update({t:(c2 if intersect and i==1 else 7) for i,t in enumerate(pure)})
        return out,lbl
    raise ValueError('no W relabeling')


def census():
    P=((0,1,2),(0,3,4));E=sorted(set(combinations(range(8),2))-{e for t in P for e in combinations(t,2)})
    pairs=[(i,j) for i,j in combinations(range(len(E)),2) if not set(E[i])&set(E[j])]
    n=0;R=Counter()
    for L in permutations(range(8)):
        if rr(L[3],L[4]) not in (rr(L[0],L[1]),rr(L[0],L[2])):continue
        n+=1;q=[rr(L[a],L[b]) for a,b in E]
        for i,j in pairs:
            if q[i]==q[j]:R[i,j]+=1
    out=dict(eligible=n,comparisons=len(pairs),histogram=dict(Counter(R.get(i,0) for i in pairs)),max_conflicts=max(R.values()))
    assert out==dict(eligible=16128,comparisons=125,histogram={2688:45,3360:48,4032:32},max_conflicts=4032)
    return out

if __name__=='__main__': print(json.dumps(census(),sort_keys=True))
