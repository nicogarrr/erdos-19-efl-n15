from itertools import combinations, permutations
from pysat.solvers import Cadical195
import json
import sys
from planner import plan
from w_previous import palette
from w3 import choose
from pathlib import Path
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
    X,P,L,G=geo(r);empty=r['profile'].index(0);marks=set(X[1]);E=X[2]
    order,S,rr=plan(r['profile'],[t[:2] for t in E]);E=[E[i] for i in order];contacts={t[2] for t in E}
    d=[]
    for j,a in enumerate(S):
        if a is None: d.append(None);continue
        choices=[t for t in sorted(marks) if t[0]==a and not (set(t)&(contacts if S[0]==S[1] else {E[j][2]}))]
        require(bool(choices),'no compatible deferral');d.append(choices[0]);marks.remove(d[-1])
    guard=[[t[1:] for t in marks if t[0]==a] for a in sorted(A)]
    if len(X[0])==3:
        palette_W,typ,pp,k=choose(W,X[0],guard,json.loads(Path(__file__).with_name('w3-portfolios.json').read_text()))
        w_meta=dict(portfolio=typ,permutation=pp,index=k)
    else:
        palette_W,label=palette(W,X[0],guard)
        w_meta=dict(labels=[label[w] for w in sorted(W)])
    reserve_options=[]
    for a,w in sorted(G):
        if a!=empty or w in contacts:continue
        used={c for t,c in palette_W.items() if w in t}
        reserve_options.extend((c!=7,c,w) for c in range(8) if c not in used)
    require(bool(reserve_options),'reserve must be genuine and hue-free')
    _,cr,w=min(reserve_options);res=(empty,w);G=G-{res}
    banA={a:{palette_W[t[1:]] for t in marks if t[0]==a}|({cr} if a==empty else set()) for a in A}
    I_A=sorted(t for t in L if set(t)<=A)
    I_W=sorted(t for t in L if set(t)<=W)
    colour_A=colour(I_A,8,lambda t:set().union(*(banA[a] for a in t)))
    final=colour_A|{t:palette_W[t] for t in I_W}|{t:palette_W[t[1:]] for t in marks}|{res:cr}
    sp=[[E[i]]+([d[i]] if d[i] else []) for i in range(2)]
    B=[set().union(*map(set,P0)) for P0 in sp]
    dd=deg(G)
    YW={w for w in W if dd[w]==7}|{w for w in B[1]&W if dd[w]==6 and d[1] and w in d[1]}
    U=[a for a in sorted(A) if r['profile'][a]==1 and a not in E[0] and a not in E[1]]
    YA=({empty} if dd[empty]==7 or (dd[empty]==6 and empty in E[1]) else set())|({U[0]} if len(U)==4 else set())
    M8=matching(G,YA|YW,B[0]);G1=G-set(M8);d1=deg(G1);require(max(d1.values())<=6,'M8 degree');U6={v for v in V if d1[v]==6};M9=matching(G1,U6,B[1]);G2=G1-set(M9)
    require(max(deg(G2).values())<=5,'M9 degree')
    final.update({t:i for i,ls in enumerate(sp,8) for t in ls});final.update({t:i for i,ls in enumerate((M8,M9),8) for t in ls})
    final.update({t:10+i for t,i in colour(sorted(G2),5,lambda t:()).items()})
    return dict(id=r['id'],reserve=res,reserve_hue=cr,lifts=d,exceptions=E,matching8=M8,matching9=M9,W=w_meta,colours=sorted(final.items()))

if __name__=='__main__':
    with open(sys.argv[1]) as f:
        for x in f:print(json.dumps(produce(json.loads(x)),sort_keys=True,separators=(',',':')))
