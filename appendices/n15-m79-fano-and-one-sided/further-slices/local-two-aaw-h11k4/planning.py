#!/usr/bin/env python3
"""Independent finite mask replay of the projection-only planning argument."""
import json,itertools
A=range(7);PROFILES=((2,2,2,2,1,1,1),(3,2,2,1,1,1,1),(3,3,1,1,1,1,1),(4,2,1,1,1,1,1))
TARGETS={(2,2,1,1,1,1,1),(3,1,1,1,1,1,1),(3,2,1,1,1,1,1)}

def plan(profile,ex):
    for u,v in itertools.product(A,repeat=2):
        if u in ex[0] or v in ex[1] or (u==v and profile[u]!=4):continue
        ys=list(profile);ys[u]-=1;ys[v]-=1
        if tuple(sorted(ys,reverse=True)) in TARGETS and all(0<ys[i]<=2+sum(i in Q for Q in ex) for i in A):return (0,1),(u,v),ys
    for j in range(2):
        for u in A:
            if u in ex[j]:continue
            ys=list(profile);ys[u]-=1
            if tuple(sorted(ys,reverse=True)) in TARGETS and all(0<ys[i]<=2+sum(i in Q for Q in ex) for i in A):return (j,1-j),(u,None),ys
    raise AssertionError((profile,ex))

if __name__=='__main__':
    n=0
    for r in PROFILES:
        for e,f in itertools.combinations(itertools.combinations(A,2),2):
            if r[0]==4 and (0 in e or 0 in f):continue
            order,s,rr=plan(r,(e,f));print(json.dumps(dict(id=n,profile=r,excluded=(e,f),order=order,special_rows=s,ordinary_rows=rr),sort_keys=True));n+=1
    assert n==735
