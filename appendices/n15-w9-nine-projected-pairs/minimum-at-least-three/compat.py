from functools import lru_cache
from itertools import combinations

def check_compat(leave,q):
    edges=tuple(sorted(leave)); N=len(edges); FULL=(1<<N)-1
    base=[sum(1<<j for j,f in enumerate(edges) if not (set(e)&set(f))) for e in edges]
    deletion=[(FULL,3-q)] + [(FULL^(1<<j),3-q) for j in range(N)]
    if q==0: deletion += [(FULL,4)]
    if q<=1:
        for i,j in combinations(range(N),2):
            if base[i]&(1<<j): deletion.append((FULL^(1<<i)^(1<<j),2-q))
    total=0; fails=0; first=None
    def visit(groups,i):
        nonlocal total,fails,first
        if i==N:
            total+=1
            adj=base[:]
            for m in groups:
                if m&(m-1):
                    for j in range(N):
                        if (1<<j)&m: adj[j]&=~m
            @lru_cache(None)
            def has(S,k):
                if k<1: return True
                if S.bit_count()<2*k: return False
                v=S&(-S); T=S^v; L=T&adj[v.bit_length()-1]
                while L:
                    w=L&(-L); L^=w
                    if has(T^w,k-1):return True
                return has(T,k)
            for S,k in deletion:
                if not has(S,k):
                    fails+=1
                    if first is None: first=edges,groups,S,k
                    break
            return
        for j,group in enumerate(groups):
            if group & ~base[i]==0: visit(groups[:j]+(group|(1<<i),)+groups[j+1:],i+1)
        visit(groups+(1<<i,),i+1)
    visit((),0)
    return total,fails,first
