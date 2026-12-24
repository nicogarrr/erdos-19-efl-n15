from collections import deque
from itertools import combinations
from random import Random


def add(G,x,y,c):
    G[x][y]=c; G[y].setdefault(x,0)


def maxflow(G,source,sink):
    total=0
    while True:
        pred={source:None}; Q=deque([source])
        while Q and sink not in pred:
            u=Q.popleft()
            for v,k in G[u].items():
                if k and v not in pred: pred[v]=u; Q.append(v)
        if sink not in pred: return total
        u=sink; path=[]
        while u!=source: path.append((pred[u],u)); u=pred[u]
        f=min(G[u][v] for u,v in path); total+=f
        for u,v in path: G[u][v]-=f; G[v][u]+=f


def check(n,classes):
    t=len(classes); V=set(range(n)); A=[]; longpairs=set(); lng=[0]*n; B=[0]*n
    for C in classes:
        a=set()
        for L in C:
            assert len(L)>=3 and not a&L and L<=V
            for u in L: B[u]+=len(L)-1; lng[u]+=1
            lp=set(combinations(sorted(L),2)); assert not lp&longpairs
            a|=L; longpairs|=lp
        A.append(a)
    k=[max(0,t-b) for b in B]
    s=n+t; z=s+1; G=[{} for _ in range(z+1)]
    possible=set(combinations(range(n),2))-longpairs; used=set(); paired=[0]*n
    for v in V:
        if k[v]:
            add(G,s,v,k[v])
            for i,a in enumerate(A):
                if v not in a: add(G,v,n+i,1)
    for i,a in enumerate(A): add(G,n+i,z,max(0,n-len(a)-t))
    if maxflow(G,s,z)!=sum(k): return False
    allocated=[[v for v in V if G[n+i].get(v,0)] for i in range(t)]
    for i,a in enumerate(A):
        X={v for v in allocated[i] if paired[v]<k[v]}; W=V-a
        remaining=possible-used
        N={v:{w for w in W-{v} if (min(v,w),max(v,w)) in remaining} for v in X}
        assert all(len(N[v])>=len(X) for v in X)
        M={}
        for v in sorted(X):
            if v in M: continue
            for w in sorted(N[v]):
                if w not in M: break
                if M[w] not in X: del M[M[w]]; break
            else: raise AssertionError('saturation impossible')
            M[v]=w; M[w]=v
        assert len(M)%2==0 and X<=M.keys()
        pp={(u,v) for u,v in M.items() if u<v}; assert not pp&used
        for u,v in pp: paired[u]+=1; paired[v]+=1
        used|=pp
    assert all(paired[v]>=k[v] for v in V)
    d=[0]*n
    for a,b in possible-used: d[a]+=1; d[b]+=1
    assert all(d[v]==n-1-B[v]-paired[v] and d[v]<=n-t-1 for v in V)
    return True


def cyclic(n):
    C=[[] for _ in range(8)]
    for x in range(n): C[7 if x==n-1 else x%7].append({x,(x+1)%n,(x+3)%n})
    return C


def randomized():
    rand=Random(829292); passed=0; failed=0
    for rep in range(240):
        n=rand.randrange(14,95); t=rand.randrange(2,24); E=set(); C=[]
        for i in range(t):
            A=set(); C.append([])
            for j in range(rand.randrange(1,9)):
                if n-len(A)<8: break
                L=set(rand.sample(sorted(set(range(n))-A),rand.randrange(3,9)))
                P=set(combinations(sorted(L),2))
                if E&P:continue
                E|=P; A|=L; C[-1].append(L)
        C=[x for x in C if x]
        if not C: continue
        if check(n,C): passed+=1
        else: failed+=1
    assert passed and failed
    return passed,failed

assert check(43,cyclic(43))
print('43-point connected cyclic packing with all 43 points demanding pairs: PASS')
print('Synthetic flow outcomes (feasible-and-passed, infeasible):',randomized())

fano=[[{x,(x+1)%7,(x+3)%7}] for x in range(7)]
for t in range(7,15):
    assert not check(14, fano+[[] for _ in range(t-7)])
print('Fano plus 7 exterior points, t=7..14: flow criterion rejected all palettes')
