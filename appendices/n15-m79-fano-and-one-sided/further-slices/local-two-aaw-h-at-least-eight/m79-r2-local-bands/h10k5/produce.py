from itertools import combinations, permutations
from pysat.solvers import Cadical195
import json
import sys
from planner import plan
from core import A,W,V,geo,deg,require

def colour(L,n,forbid):
    cs=[[n*i+j+1 for j in range(n)] for i in range(len(L))];cnf=cs+[]
    for t,cc in zip(L,cs):
        cnf.extend((-a,-b) for a,b in combinations(cc,2))
        cnf.extend((-cc[k],) for k in forbid(t))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]): cnf.extend((-x,-y) for x,y in zip(cs[i],cs[j]))
    with Cadical195(bootstrap_with=cnf) as S:
        require(S.solve(),'colour stage UNSAT'); mm=set(S.get_model())
    return {t:next(i for i,c in enumerate(cc) if c in mm) for t,cc in zip(L,cs)}

def matching(G,need,ban):
    candidates={a:sorted(w for b,w in G if a==b and w not in ban) for a in A-ban}
    aa=sorted(candidates,key=lambda a:(a not in need,len(candidates[a]),a))
    def find(i,missing,used,chosen):
        if not missing:return chosen
        if i==len(aa):return None
        a=aa[i]
        for w in candidates[a]:
            if w in used:continue
            res=find(i+1,missing-{a,w},used|{w},chosen+[(a,w)])
            if res is not None:return res
        if a not in missing:return find(i+1,missing,used,chosen)
    m=find(0,need,set(),[]);require(m is not None,'no matching');return m

def produce(r):
    X,P,L,G=geo(r);empty=[a for a in sorted(A) if r['profile'][a]==0];marks=set(X[1]);E=X[2]
    S,rr=plan(r['profile'],[t[:2] for t in E]);contacts={t[2] for t in E}
    forbidden=contacts|set().union(*map(set,X[0]));res=list(zip(empty,sorted(W-forbidden)[:2]));require(set(res)<=G,'reservations must be genuine')
    G=G-set(res)
    d=None
    def sets_for(rows,T,ext):
        for chosen in __import__('itertools').product(*[[t for t in sorted(T) if t[0]==a and ext[2] not in t] for a in rows]):
            if len(set().union(*map(set,chosen)))==3*len(chosen):yield chosen
    for first in sets_for(S[0],marks,E[0]):
        for second in sets_for(S[1],marks-set(first),E[1]):
            d=[first,second];break
        if d is not None:break
    if 'force_lifts' in r:
        d=[tuple(map(tuple,rs)) for rs in r['force_lifts']]
        require([tuple(t[0] for t in rs) for rs in d]==[tuple(rr) for rr in S],'forced rows')
        require(all(set(rs)<=marks and not (set(E[j])&set().union(*map(set,rs))) and len(set().union(*map(set,rs)))==3*len(rs) for j,rs in enumerate(d)),'forced lift geometry')
    require(d is not None,'no compatible deferred lifts');marks-=set().union(*map(set,d))
    for perm in permutations(range(1,8)):
        label=dict(zip(sorted(W),(0,*perm)))
        def cx(t): return (label[t[-2]]^label[t[-1]])-1
        if all(len({cx(t) for t in marks if t[0]==a})==sum(t[0]==a for t in marks) for a in A):break
    else:raise ValueError('W relabeling')
    banA={a:{cx(t) for t in marks if t[0]==a}|({7} if a in empty else set()) for a in A}
    I_A=sorted(t for t in L if set(t)<=A)
    I_W=sorted(t for t in L if set(t)<=W)
    colour_A=colour(I_A,8,lambda t:set().union(*(banA[a] for a in t)))
    final=colour_A|{t:(cx(t) if len(t)==2 else 7) for t in I_W}|{t:cx(t) for t in marks}|{z:7 for z in res}
    sp=[[E[i],*d[i]] for i in range(2)]
    B=[set().union(*map(set,P0)) for P0 in sp]
    dd=deg(G)
    YW={w for w in W if dd[w]==7}|{w for t in d[1] for w in t if w in W and dd[w]==6}
    U=[a for a in sorted(A) if r['profile'][a]==1 and a not in E[0] and a not in E[1]]
    YA={u for u in empty if dd[u]==7 or (dd[u]==6 and u in E[1])}|({U[0]} if len(U)==3 else set())
    M8=matching(G,YA|YW,B[0]);G1=G-set(M8);d1=deg(G1);require(max(d1.values())<=6,'M8 degree');U6={v for v in V if d1[v]==6};M9=matching(G1,U6,B[1]);G2=G1-set(M9)
    require(max(deg(G2).values())<=5,'M9 degree')
    final.update({t:i for i,ls in enumerate(sp,8) for t in ls});final.update({t:i for i,ls in enumerate((M8,M9),8) for t in ls})
    final.update({t:10+i for t,i in colour(sorted(G2),5,lambda t:()).items()})
    return dict(id=r['id'],reserve=res,lifts=d,exceptions=E,matching8=M8,matching9=M9,W_labels=[label[w] for w in sorted(W)],colours=sorted(final.items()))

if __name__=='__main__':
    with open(sys.argv[1]) as f:
        for x in f:print(json.dumps(produce(json.loads(x)),sort_keys=True,separators=(',',':')))
