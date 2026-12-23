from itertools import combinations, permutations,product
import json
import sys
from core import A,W,V,geo,deg,require
from basis import colour
from w_palette import palette

def produce(r):
    X,P,L,G=geo(r);E=list(X[2]);contacts={e[2] for e in E};parts=[[t for t in X[1] if t[0]==a] for a in (0,1)];s=2;empty=tuple(range(3,7));mark=next(t for t in X[1] if t[0]==s)
    if s in E[1] and s not in E[0]:E.reverse()
    if s not in E[0] and s not in E[1] and not set(E[0][:2])&set(E[1][:2]) and E[1][2] in mark and E[0][2] not in mark:
        E.reverse()
    special=s not in E[0] and s not in E[1] and not set(E[0])&set(E[1]) and set(mark[1:])==contacts
    def bundles(e):return [(x,y) for x,y in product(*parts) if not (set(x)&set(y)) and e[2] not in x and e[2] not in y]
    dd0,dd1=next((x,y) for x,y in product(bundles(E[0]),bundles(E[1])) if not set(x)&set(y) and (not special or E[1][2] in set().union(*map(set,x))))
    dd=[dd0,dd1];free=set(X[1])-{t for pair in dd for t in pair};S=[{e,*ds} for e,ds in zip(E,dd)];B=[set().union(*map(set,ls)) for ls in S]
    def exact(i,GG,need):
        aa=[a for a in sorted(need) if a not in B[i]];ww=sorted(W-B[i]);return next(list(zip(aa,w)) for w in permutations(ww,len(aa)) if set(zip(aa,w))<=GG)
    M8=exact(0,G,set(empty)|({s} if all(s not in e for e in E) else set()));M9=exact(1,G-set(M8),set(empty));g=G-set(M8)-set(M9)
    WP,labels=palette(W,X[0],[[t[1:] for t in free if t[0]==a] for a in (0,1,2)])
    for t in {t for pair in dd for t in pair}:del WP[t[1:]]
    def free_h(w):return sorted(set(range(8))-{c for t,c in WP.items() if w in t},key=lambda c:c!=7)
    cap={c:4-sum(WP[t[1:]]==c for t in free) for c in range(8)}
    chosen=next(dict(zip(ww,cc)) for ww in combinations(sorted(W-contacts),4) for cc in product(*[free_h(w) for w in ww]) if all(cc.count(c)<=cap[c] for c in cc))
    Z=next(dict((z,chosen[z[1]]) for z in zip(empty,pp)) for pp in permutations(chosen) if set(zip(empty,pp))<=g)
    BA={a:{WP[t[1:]] for t in free if t[0]==a}|{v for e,v in Z.items() if e[0]==a} for a in A}
    C=colour(sorted(t for t in L if set(t)<=A),8,lambda t:set().union(*(BA[a] for a in t)))|{t:WP[t] for t in L if set(t)<=W}|{t:WP[t[1:]] for t in free}|Z
    C.update({t:i for i,ls in enumerate(S,8) for t in ls});C.update({t:i for i,ls in enumerate((M8,M9),8) for t in ls});g-=set(Z)
    require(max(deg(g).values())<=5,'degree');C.update({t:10+c for t,c in colour(sorted(g),5,lambda t:()).items()})
    return dict(id=r['id'],exceptions=E,lifts=dd,matching8=M8,matching9=M9,reserves=list(Z.items()),labels=[labels[w] for w in sorted(W)],colours=sorted(C.items()),forced_cross_contact=special)

if __name__=='__main__':
    for r in open(sys.argv[1]):print(json.dumps(produce(json.loads(r)),sort_keys=True,separators=(',',':')))
