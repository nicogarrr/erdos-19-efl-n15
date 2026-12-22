#!/usr/bin/env python3
'''Literal checks for the shared one-diagonal diamond at tau=0.'''
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
from random import Random
import runpy
L=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,degrees=L['matching'],L['degrees']
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
j,k,l=A; u,v,p,W=B; xB,xC,y,z=11,12,13,14
X={xB,xC};ext={y,z};PAL=set(range(15));O=set(range(6,15));BC=set(product(B,C)); anchors=(set(A)|X,set(B)|{xB},set(C)|{xC})
ap={e for Q in anchors for e in combinations(sorted(Q),2)}
I=lambda *a:frozenset(a)
def block(q=None):
    return [I(y,z,l,u),I(y,j,p),I(y,k,v),I(z,j,v),I(z,k,*(() if q is None else (q,)))]

def q_type(q):return 'pair' if q is None else 'B' if q in B else 'C'

def run(F,q,stats):
    F=set(map(frozenset,F));fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not fp&ap
    assert all(2<=len(Q)<=4 and Q&ext for Q in F) and set(block(q))<=F
    assert all(tuple(sorted((c,t))) in fp for c in ext for t in range(15) if c!=t)
    U={t:{i for i,Q in enumerate(anchors) if t in Q} for t in range(15)};used=set()
    def paint(Q,c):
        assert Q not in used and all(c not in U[t] for t in Q),(Q,c,F,U)
        used.add(Q)
        for t in Q:U[t].add(c)
    def star(L,tag):
        for n in range(1,len(L)+1):
            for S in combinations(L,n):
                assert len(set.union(set(),*(L[Q] for Q in S)))>=n,(S,L,F,U)
                stats[tag+' Hall sets']+=1
        M=matching({(Q,c) for Q,K in L.items() for c in K});assert len(M)==len(L)
        for Q,c in M:paint(Q,c)
    def lists(V,P,art=False):
        return {Q:P-set.union(set(),*(U[t] for t in Q))- (set.union(set(),*(U[xB+xC-x]&O for x in Q&X)) if art else set()) for Q in V}
    def int_ext(K):
        PP=sorted({3,4,5}-{K})
        for a,c in enumerate((y,z)):
            for b,x in enumerate((xB,xC)):
                Q=I(c,x)
                if Q in F:paint(Q,PP[(a+b)%2])
    def order_int():
        assert not U[xB]&U[xC]&O
        star(lists([I(x,t) for x,wing in ((xB,C),(xC,B)) for t in wing if tuple(sorted((x,t))) not in fp],PAL),'intersection')
    left=BC.copy();H=BC-fp;EE=[set(zip(B,Q)) for Q in permutations(C)];alpha=next(E for E in EE if E<=H)
    for col in (0,3,4,5):
        E=alpha if col==0 else next(E for E in EE if E<=left);left-=E
        for a in E&H:paint(frozenset(a),col)
    genuine={frozenset(e) for e in set(combinations(range(15),2))-ap-fp}
    he=len(BC&fp); assert he<=3
    YZ,P0,P1,P2,P3=block(q)
    delt,eta,eps,th=6,7,8,9
    for Q,c0 in zip(block(q),(delt,eta,eps,2,th)):paint(Q,c0)
    int_ext(None)
    if he:
        EQ=sorted((Q for Q in F-used if Q&set(B) and Q&set(C)),key=lambda Q:tuple(sorted(Q)))
        positive=set.union(set(),*(Q&set(C) for Q in EQ))
        if len(positive)==1:
            Q=next(Q for Q in sorted(F-used,key=lambda q:tuple(sorted(q))) if z in Q and Q&set(C) and not Q&positive)
            paint(Q,eta);stats['optional copy']+=1
        for c0,Q in zip(range(10,15),[Q for Q in EQ if Q not in used]):paint(Q,c0)
        for c0 in (y,z):star(lists([Q for Q in F-used if c0 in Q],O,True),'exterior positive')
    else:
        star(lists([Q for Q in F-used if y in Q],{9,10,11,12,13},True),'exterior zero y')
        V=[Q for Q in F-used if z in Q]
        if len(V)==6:
            Q=next(I(z,t) for t in C if I(z,t) in V);paint(Q,1);V.remove(Q);stats['extra beta pair']+=1
        star(lists(V,{8,10,11,12,14},True),'exterior zero z')
    order_int()
    for a0 in (l,k,j):star(lists([Q for Q in genuine-used if a0 in Q],PAL),'A row '+str(a0))
    assert used==F|genuine
    want=degrees(F)+degrees(genuine)+degrees(anchors);assert all(len(U[t])==want[t] for t in range(15))
    stats[f'q={q_type(q)} H_e={he}']+=1;stats['spaces']+=1

def fixtures(rng):
    def complete(F):return F+[I(c0,t) for c0 in ext for t in range(15) if t!=c0 and not any({c0,t}<=Q for Q in F) and not(t in ext and t<c0)]
    for q in (None,W,C[0]):
        yield complete(block(q)),q
        yield complete(block(q)+[I(y,W,C[1])]),q
    for q in (None,C[3]):
        yield complete(block(q)+[I(y,W,C[0]),I(z,p,C[1]),I(z,W,C[2])]),q
        yield complete(block(q)+[I(y,W,C[0]),I(z,p,C[0]),I(z,W,xC)]),q
    for i in range(5400):
        q=(None,W,rng.choice(C))[i%3];F=block(q)
        fp=ap|{e for Q in F for e in combinations(sorted(Q),2)}
        cc=(y,z) if i%2 else (z,y)
        for c0 in cc:
            V=[t for t in B+C+(xB,xC) if (t,c0) not in fp]
            while V and rng.randrange(5):
                opts=[(t,s) for t,s in combinations(V,2) if (t,s) not in fp]
                if not opts:break
                t,s=rng.choice(opts);Q=I(c0,t,s);F.append(Q);fp|=set(combinations(sorted(Q),2));V.remove(t);V.remove(s)
        yield complete(F),q
def audit_normalization():
    # Recheck the local one-diagonal portion of the independent short-line atlas.
    # Positions: yj, yk, zj, zk, yz-l; types 0,1,2 = none,B,C.
    P=[(a,b,c,d,e) for a,b,e in permutations(range(1,5),3)
       for c,d in permutations(set(range(1,5))-{e},2) if a!=c and b!=d]
    count=Counter()
    for T in product(range(3),repeat=5):
        for i,j0 in ((0,3),(1,2)):
            wing=T[i]
            if not wing or T[j0]!=wing:continue
            if any(T.count(k)-(k==wing)>4 for k in (1,2)):continue
            if any(Q[i]!=Q[j0] and all(q!=t for q,t in zip(Q,T)) for Q in P):continue
            p0,q0=[T[k] for k in range(4) if k not in {i,j0}]
            assert T[4]==wing and (p0==wing or q0==wing)
            other=q0 if p0==wing else p0
            count['pair' if other==0 else 'B' if other==wing else 'C']+=1
    assert count=={'pair':8,'B':4,'C':8},count
    return count

if __name__=='__main__':
    stats=Counter({f'normalized atlas q={k}': v for k,v in audit_normalization().items()})
    for F,q in fixtures(Random(190024)):run(F,q,stats)
    for k0,v0 in sorted(stats.items()):print(k0+':',v0)
    assert all(stats[k0] for k0 in ('q=pair H_e=0','q=pair H_e=3','q=C H_e=3','q=B H_e=2','optional copy','extra beta pair'))
    print('PASS: tau=0 shared one-diagonal diamond, three normalized possibilities for zk. Directed and seeded checks, not a census.')
