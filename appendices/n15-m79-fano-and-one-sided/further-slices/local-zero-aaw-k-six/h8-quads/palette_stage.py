from itertools import combinations,product
from colour_util import A,W,V
def merge_modes(M,n):
    ne=[(e,f) for e,f in combinations(M,2) if e[0]!=f[0] and not set(e[1:])&set(f[1:])];S=set(ne)
    if n==0:yield ();return
    if n==1:
        for e in ne:yield (e,)
    if n==2:
        for a,b in combinations(ne,2):
            if not set(a)&set(b):yield (a,b)
        for T in combinations(M,3):
            if all(e in S for e in combinations(T,2)):yield (T,)

def stage(La,Lw,M0,Z,lock=None,lowk=3):
    from pysat.solvers import Cadical195
    from pysat.card import CardEnc,EncType
    marks=sorted(M0);m=len(marks); B=[]
    if lock is not None:B=[(0,0)]
    elif m<=6:B=[(0,lowk-1)]
    elif m==7:B=[(2,0),(1,1)]
    else:B=[(2,0)]
    for n,fused_res in B:
        for merge in merge_modes(marks,n):
            keys={};cnf=[]
            def key(x):
                if x not in keys:keys[x]=len(keys)+1
                return keys[x]
            def atmost(VV):cnf.extend((-a,-b) for a,b in combinations(VV,2))
            def one(VV):cnf.append(VV);atmost(VV)
            for t in La+Lw:one([key(('line',t,c)) for c in range(8)])
            for v in V:
                for c in range(8):atmost([key(('line',t,c)) for t in La+Lw if v in t])
            markh={};c0=0
            for m0 in marks:
                if m0 in markh:continue
                group=next((g for g in merge if m0 in g),(m0,))
                for x in group:markh[x]=c0
                c0+=1
            if lock is not None:
                WL,RS=lock
                for t,c in WL.items():cnf.append((key(('line',t,c)),))
                markh={t:WL[t[1:]] for t in marks}
                for a,(v,c) in zip(Z,RS):cnf.append((key(('reserve',a,v,c)),))
            for t,c in markh.items():
                cnf.append((key(('line',t[1:],c)),));cnf.extend((-key(('line',a,c)),) for a in La if t[0] in a)
            for a in Z:
                one([key(('reserve',a,v,c)) for v in sorted(W) for c in range(8)])
                for v,c in product(sorted(W),range(8)):
                    x=key(('reserve',a,v,c));cnf.extend((-x,-key(('line',t,c))) for t in La if a in t);cnf.extend((-x,-key(('line',t,c))) for t in Lw if v in t)
            for v in W:atmost([key(('reserve',a,v,c)) for a in Z for c in range(8)])
            if lock is None:
                for c in range(8):atmost([key(('reserve',a,v,c)) for a in Z for v in sorted(W)])
                cand=[key(('reserve',a,v,c)) for a in Z for v in sorted(W) for c in set(markh.values())]
                cnf.extend(CardEnc.equals(cand,bound=fused_res,top_id=len(keys),encoding=EncType.seqcounter).clauses)
            with Cadical195(bootstrap_with=cnf) as solver:
                if not solver.solve():continue
                z=set(solver.get_model())
            return {t:c for (ty,t,c),v in ((k,v) for k,v in keys.items() if k[0]=='line') if v in z},sorted(k[1:] for k,v in keys.items() if k[0]=='reserve' and v in z)
    raise ValueError('did not find a literal palette')

