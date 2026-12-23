from itertools import combinations, permutations, product
from pysat.solvers import Cadical195
import json
import sys
from geom import options, course
from w_palette import palette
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
    X,P,L,G=geo(r);empty=[a for a in sorted(A) if r['profile'][a]==0];marks=set(X[1]);E=X[2]
    H=tuple(tuple(tuple(w-7 for w in t[1:]) for t in X[1] if t[0]==a) for a in range(3))
    P=tuple(t[:2] for t in E);w,z=(t[2]-7 for t in E)
    D=next(course(P,options(H,P[0],w),options(H,P[1],z)),None)
    require(D is not None,'ordinary branch not applicable');order=[1,0] if len(D[1])==2 else [0,1]
    d=[tuple((a,*(x+7 for x in H[a][k])) for a,k in D[i]) for i in order];E=[E[i] for i in order];contacts={t[2] for t in E}
    marks-=set().union(*map(set,d))
    row_marks=[[t[1:] for t in marks if t[0]==a] for a in sorted(A)]
    palette_W,label=palette(W,X[0],row_marks)
    w_meta=dict(labels=[label[w] for w in sorted(W)])
    palette_W={t:c for t,c in palette_W.items() if t not in {t0[1:] for rs in d for t0 in rs}}
    low={w for w in W if sum(w in t for t in X[1])<2};dd0=deg(G)
    eligible_low={w for w in low if dd0[w]==6 and any(w in t for t in X[1])}
    target=max(0,sum(dd0[w]>=6 for w in W)-3)
    legal=sorted(W-contacts)
    capacity={c:4-sum(c==palette_W[t[1:]] for t in marks) for c in range(8)}
    def free(w):return set(range(8))-{c for t,c in palette_W.items() if w in t}
    Z=None
    choices=[tuple(r['force_reserves'])] if 'force_reserves' in r else combinations(legal,4)
    for chosen in choices:
        require(len(set(chosen))==4 and set(chosen)<=set(legal),'bad forced reserves')
        if len(set(chosen)&eligible_low)<target:continue
        for hh in product(*[sorted(free(w),key=lambda h:(h!=7,h)) for w in chosen]):
            if len(set(hh))>=2 and (len(X[0])>=2 or hh.count(7)==3) and all(hh.count(c)<=capacity[c] for c in hh):
                res=list(zip(empty,chosen));Z=dict(zip(res,hh));break
        if Z is not None:break
    require(Z is not None and set(res)<=G,'four genuine reservations with capacity');G-=set(res)
    banA={a:{palette_W[t[1:]] for t in marks if t[0]==a}|{c for (b,w),c in Z.items() if a==b} for a in A}
    I_A=sorted(t for t in L if set(t)<=A);I_W=sorted(t for t in L if set(t)<=W)
    colour_A=colour(I_A,8,lambda t:set().union(*(banA[a] for a in t)))
    final=colour_A|{t:palette_W[t] for t in I_W}|{t:palette_W[t[1:]] for t in marks}|Z
    sp=[[E[i],*d[i]] for i in range(2)]
    B=[set().union(*map(set,P0)) for P0 in sp]
    dd=deg(G)
    YW={w for w in W if dd[w]==7}|{w for t in d[1] for w in t if w in W and dd[w]==6}
    U=[a for a in sorted(A) if r['profile'][a]==1 and a not in E[0] and a not in E[1]]
    YA={u for u in empty if dd[u]==7 or (dd[u]==6 and u in E[1])}
    M8=matching(G,YA|YW,B[0]);G1=G-set(M8);d1=deg(G1);require(max(d1.values())<=6,'M8 degree');U6={v for v in V if d1[v]==6};M9=matching(G1,U6,B[1]);G2=G1-set(M9)
    require(max(deg(G2).values())<=5,'M9 degree')
    final.update({t:i for i,ls in enumerate(sp,8) for t in ls});final.update({t:i for i,ls in enumerate((M8,M9),8) for t in ls})
    final.update({t:10+i for t,i in colour(sorted(G2),5,lambda t:()).items()})
    return dict(id=r['id'],reserve=res,reserve_hues=hh,lifts=d,exceptions=E,matching8=M8,matching9=M9,W=w_meta,colours=sorted(final.items()))

if __name__=='__main__':
    with open(sys.argv[1]) as f:
        for x in f:print(json.dumps(produce(json.loads(x)),sort_keys=True,separators=(',',':')))
