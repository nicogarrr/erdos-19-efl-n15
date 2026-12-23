from itertools import combinations
from collections import Counter
from verify import A
from pysat.solvers import Cadical195
def mc(L,width):
    P=[[width*i+c+1 for c in range(width)] for i in range(len(L))];cl=list(P)
    for p in P:cl.extend((-a,-b) for a,b in combinations(p,2))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]):cl.extend((-a,-b) for a,b in zip(P[i],P[j]))
    with Cadical195(bootstrap_with=cl) as S:
        assert S.solve();return [(i-1)%width for i in S.get_model() if 0<i<=width*len(L)]

def deg(e):return Counter(v for t in e for v in t)

def match(e,need,ban):
    opt={a:[b for x,b in sorted(e) if x==a and b not in ban] for a in A-ban};vv=sorted(opt,key=lambda a:(a not in need,len(opt[a]),a));
    def go(at,miss,acc,use):
        if not miss:return acc
        if at==len(vv):return None
        a=vv[at]
        for b in opt[a]:
            if b in use:continue
            M=go(at+1,miss-{a,b},acc+[(a,b)],use|{b})
            if M is not None:return M
        return go(at+1,miss,acc,use) if a not in miss else None
    R=go(0,need,[],set());assert R is not None;return R

