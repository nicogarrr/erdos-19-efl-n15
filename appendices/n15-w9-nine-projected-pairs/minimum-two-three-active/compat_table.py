from functools import lru_cache
from itertools import combinations

def table(leave):
    edges=tuple(sorted(leave)); N=len(edges); FULL=(1<<N)-1
    base=[sum(1<<j for j,f in enumerate(edges) if not (set(e)&set(f))) for e in edges]
    positions={b:i for i,b in enumerate(edges)}
    tests=[sum(1<<i for i in I) for k in range(4) for I in combinations(range(N),k)]
    guarantee={d:(N-d.bit_count())//2 for d in tests}; num=0
    def visit(groups,i):
        nonlocal num
        if i==N:
            num+=1; adj=base[:]
            for m in groups:
                if m&(m-1):
                    for j in range(N):
                        if (1<<j)&m: adj[j]&=~m
            @lru_cache(None)
            def score(S):
                if not S:return 0
                v=S&(-S); T=S^v; L=T&adj[v.bit_length()-1]; best=0
                while L:
                    w=L&(-L); L^=w
                    best=max(best,1+score(T^w))
                    if best==S.bit_count()//2:return best
                return max(best,score(T))
            for d in tests:
                if guarantee[d]>0: guarantee[d]=min(guarantee[d],score(FULL^d))
            return
        for j,group in enumerate(groups):
            if group & ~base[i]==0: visit(groups[:j]+(group|(1<<i),)+groups[j+1:],i+1)
        visit(groups+(1<<i,),i+1)
    visit((),0)
    def check(blocks,k):
        return k<=0 or guarantee[sum(1<<positions[b] for b in set(blocks) if len(b)==2)]>=k
    return check,num
