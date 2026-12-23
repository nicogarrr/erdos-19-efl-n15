from itertools import combinations,permutations,product
from pathlib import Path
import json
import sys
from core import A,W,V,geo,deg,require
from basis import colour
from w_palette import palette
from w3 import choose

def produce(r):
    X,P,L,G=geo(r);E=X[2];contacts={t[2] for t in E};parts=[[t for t in X[1] if t[0]==a] for a in (0,1)];empty=tuple(range(2,7));V0=sorted(W)
    for order in permutations(parts[1]):
        partners=list(zip(parts[0],order))
        if all(not set(t)&set(u) for t,u in partners):break
    else:raise ValueError('no compatibility perfect matching')
    ds=next((a,b) for a,b in permutations(partners,2) if all(t[2] not in set().union(*map(set,l)) for t,l in zip(E,(a,b))))
    top=[[e,*dd] for e,dd in zip(E,ds)];B=[set().union(*map(set,ls)) for ls in top]
    def full(M,G0):
        AA=sorted(A-M);WW=sorted(W-M)
        return next(list(zip(AA,p)) for p in permutations(WW) if all(z in G0 for z in zip(AA,p)))
    M8=full(B[0],G);M9=full(B[1],G-set(M8))
    deferred={t for l in ds for t in l};marks=set(X[1])-deferred
    guard=[[t[1:] for t in marks if t[0]==a] for a in (0,1)]
    if len(X[0])==3:
        wp,typ,pp,k=choose(W,X[0],guard,json.loads(Path(__file__).with_name('w3-portfolios.json').read_text()));wmeta=dict(portfolio=typ,permutation=pp,index=k)
    else:
        wp,labels=palette(W,X[0],guard);wmeta=dict(labels=[labels[w] for w in V0])
    for t in deferred:del wp[t[1:]]
    cap={c:4-sum(c==wp[t[1:]] for t in marks) for c in range(8)}
    def free(w):return set(range(8))-{c for t,c in wp.items() if w in t}
    chosen=None
    for ends in combinations(sorted(W-contacts),5):
        for cc in product(*[sorted(free(w),key=lambda c:(c!=7,c)) for w in ends]):
            if all(cc.count(c)<=cap[c] for c in cc):chosen=dict(zip(ends,cc));break
        if chosen is not None:break
    require(chosen is not None,'five reserve W endpoints')
    R=next(list(zip(empty,pp)) for pp in permutations(chosen) if all(z in G-set(M8)-set(M9) for z in zip(empty,pp)))
    Rc={z:chosen[z[1]] for z in R}
    BA={a:{wp[t[1:]] for t in marks if t[0]==a}|{c for (b,w),c in Rc.items() if a==b} for a in A}
    Ia=sorted(t for t in L if set(t)<=A);Iw=sorted(t for t in L if set(t)<=W)
    C=colour(Ia,8,lambda t:set().union(*(BA[a] for a in t)))|{t:wp[t] for t in Iw}|{t:wp[t[1:]] for t in marks}|Rc
    C.update({t:j for j,ls in enumerate(top,8) for t in ls});C.update({t:j for j,ls in enumerate((M8,M9),8) for t in ls})
    rest=sorted(G-set(R)-set(M8)-set(M9));require(max(deg(rest).values())<=5,'residual degree')
    C.update({t:10+c for t,c in colour(rest,5,lambda t:()).items()})
    return dict(id=r['id'],partners=partners,lifts=ds,exceptions=E,W=wmeta,reserves=R,reserve_hues=[Rc[z] for z in R],matching8=M8,matching9=M9,colours=sorted(C.items()))

if __name__=='__main__':
    for r in open(sys.argv[1]):print(json.dumps(produce(json.loads(r)),separators=(',',':'),sort_keys=True))
