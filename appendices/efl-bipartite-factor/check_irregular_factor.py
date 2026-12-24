"""Private replay: prescribed bipartite demands and complete literal colorings."""
from collections import Counter
from itertools import combinations

N,t=16,7
FANO=[(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
GRID=[tuple(7+3*i+j for j in range(3)) for i in range(3)]
GRID+=[tuple(7+3*i+j for i in range(3)) for j in range(3)]
CUTS=[(0,1,7,8,9,10,11),(0,2,3,4,8,9,10,12)]
FACTORS=[
 [(0,12,3),(1,13,1),(2,9,1),(3,11,0),(4,11,2),(5,10,4),(6,11,3),(7,12,4),(7,14,5),(7,15,1),(8,12,2),(8,13,5),(8,15,3),(9,13,4),(9,14,3),(10,14,0),(10,15,6)],
 [(1,8,2),(1,9,1),(2,15,3),(3,11,0),(4,7,2),(5,10,4),(6,12,3),(8,13,5),(8,15,1),(9,13,4),(9,14,3),(10,14,0),(10,15,6),(12,13,0),(12,14,6)],
]


def solve(edges, available):
    colors=[None]*len(edges)
    adj=[{j for j,e in enumerate(edges) if i!=j and set(e)&set(f)} for i,f in enumerate(edges)]
    def go(todo):
        if not todo:return True
        def candidates(i):
            return available[edges[i]] - {colors[j] for j in adj[i] if colors[j] is not None}
        i=min(todo,key=lambda j:(len(candidates(j)),j))
        for c in sorted(candidates(i)):
            colors[i]=c
            if go(todo-{i}):return True
        colors[i]=None
        return False
    assert go(set(range(len(edges))))
    return colors


def allocations(i,left,prefix=()):
    if i==0:
        if left==0:yield prefix
        return
    for a in range(min(3,left)+1):yield from allocations(i-1,left-a,prefix+(a,))


def replay(bridge):
    T=FANO+GRID+([(0,7,11)] if bridge else [])
    P=Counter(e for L in T for e in combinations(L,2)); assert set(P.values())=={1}
    if bridge:
        reach={0}
        while True:
            extend=reach|{v for L in T if reach.intersection(L) for v in L}
            if extend==reach:break
            reach=extend
        assert len(reach)==N
    A=[set() for _ in range(N)]
    def add(L,c):
        for v in L:
            assert c not in A[v]; A[v].add(c)
    for L,c in zip(T,[*range(7),0,1,2,3,4,5,6]): add(L,c)
    deg=list(map(len,A))
    D={v:max(0,t-2*d) for v,d in enumerate(deg)}
    h=D.copy()
    if bridge:h[1]+=1;assert h[0]==0
    U=set(CUTS[bridge]); F={(u,v):c for u,v,c in FACTORS[bridge]}
    assert len(F)==len(FACTORS[bridge])
    C=Counter(v for e in F for v in e)
    assert all(C[v]==h[v] for v in range(N)) and all(h[v]>=D[v] for v in C)
    assert all(u!=v and (u in U)!=(v in U) for u,v in F)
    free=set(combinations(range(N),2))-P.keys()
    assert F.keys()<=free
    for (u,v),c in F.items():
        L=set(range(t))-A[u]-A[v]
        # All lists are tested before adding any pairs of the factor.
        assert len(L)>=max(h[u],h[v]) and c in L
    for e,c in F.items():add(e,c)
    E=sorted(free-F.keys())
    assert max(Counter(v for e in E for v in e).values())==8
    final=solve(E,dict.fromkeys(E,set(range(t,N))))
    for e,c in zip(E,final):add(e,c)
    assert len(P)+len(F)+len(E)==N*(N-1)//2
    print('bridge, triples, demand, reserved pairs, final pairs:',bridge,len(T),sum(D.values()),len(F),len(E))
    print('t : upper capacity, demand')
    outside=T[7:]; assert not any(len(set().union(*map(set,S)))==12 for S in combinations(outside,4))
    for q in range(7,N):
        cap=max(sum(max(0,N-q-3*((i<7)+x)) for i,x in enumerate(a)) for a in allocations(q,len(outside)))
        demand=sum(max(0,q-2*d) for d in deg)
        assert cap<demand
        print(q,cap,demand)

if __name__=='__main__':
    for b in (0,1):replay(b)
