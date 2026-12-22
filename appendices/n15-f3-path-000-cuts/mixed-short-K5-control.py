#!/usr/bin/env python3
'''Literal checks for mixed-wing K5 at tau=0.'''
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
from random import Random
import runpy
L=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,degrees=L['matching'],L['degrees']
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
j,k,l=A; v=B[0];w=C[0]; xB,xC,y,z=11,12,13,14
X={xB,xC};ext={y,z};PAL=set(range(15));O=set(range(6,15));BC=set(product(B,C)); anchors=(set(A)|X,set(B)|{xB},set(C)|{xC})
ap={e for Q in anchors for e in combinations(sorted(Q),2)}
I=lambda *a:frozenset(a)
def block(yy=y,zz=z):return [I(yy,j,v),I(yy,k,w),I(zz,j,w),I(zz,k,v)]

def run(F,stats):
    F=set(map(frozenset,F));fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not fp&ap
    assert all(2<=len(Q)<=4 and Q&ext for Q in F) and set(block())<=F
    assert set(block())<=F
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
    YZ=next(Q for Q in F if ext<=Q);assert l in YZ;he=len(BC&fp)
    paint(YZ,6);int_ext(None)
    eps,delta=7,8
    for Q,c in zip(block(),(2,1,eps,delta) if he else (2,delta,1,eps)):paint(Q,c)
    if not he:
        paint(next(I(y,t) for t in C if I(y,t) in F and t!=w),1)
        paint(next(I(z,t) for t in B if I(z,t) in F and t!=v),2)
    else:
        EQ=sorted((Q for Q in F-used if Q&set(B) and Q&set(C)),key=lambda Q:tuple(sorted(Q)))
        C1=[t for t in C if t!=w and not any(t in Q for Q in EQ)]
        yc=[Q for Q in EQ if y in Q];zc=[Q for Q in EQ if z in Q]
        if len(C1)>=2:
            Q=next(Q for Q in F-used if y in Q and any(t in Q for t in C1));paint(Q,eps)
            stats['ordinary copy']+=1
        elif yc:
            X0=[Q for Q in F-used if z in Q and Q&X and len(Q)==3]
            tgt=None
            if len(zc)==2 and len(X0)==2:
                su=set.union(set(),*(Q&set(B+C) for Q in X0));tgt=next((Q for Q in yc if su<=Q),None)
            if tgt is not None:stats['protected exterior two-list']+=1
            paint(tgt or min(yc,key=lambda Q:tuple(sorted(Q))),eps)
        for c,Q in zip(range(9,15),[Q for Q in EQ if Q not in used]):paint(Q,c)
    for c in (y,z):star(lists([Q for Q in F-used if c in Q],O,True),'exterior')
    order_int()
    for a in (l,k,j):star(lists([Q for Q in genuine-used if a in Q],PAL),'A row '+str(a))
    assert used==F|genuine
    want=degrees(F)+degrees(genuine)+degrees(anchors);assert all(len(U[t])==want[t] for t in range(15))
    stats[f'H_e={he}']+=1;stats['shared size '+str(len(YZ))]+=1;stats['spaces']+=1

def fixtures(rng):
    def complete(F):return F+[I(c,t) for c in ext for t in range(15) if t!=c and not any({c,t}<=Q for Q in F) and not(t in ext and t<c)]
    yield complete(block()+[I(y,z,l),I(y,B[1],C[1]),I(y,xB,C[2]),I(y,xC,B[2]),I(z,B[2],C[2]),I(z,B[3],C[3]),I(z,xB,C[1]),I(z,xC,B[1])])
    for i in range(2100):
        F=block()+[I(y,z,l,*([rng.choice(B[1:]+C[1:])] if i%3 else []))]
        used=ap|{e for Q in F for e in combinations(sorted(Q),2)}
        for c in (y,z):
            V=[t for t in B[1:]+C[1:]+(xB,xC) if (t,c) not in used]
            while V and rng.randrange(4):
                opts=[(t,s) for t,s in combinations(V,2) if (t,s) not in used]
                if not opts:break
                t,s=rng.choice(opts);Q=I(c,t,s);F.append(Q);used|=set(combinations(sorted(Q),2));V.remove(t);V.remove(s)
        yield complete(F)
if __name__=='__main__':
    stats=Counter()
    for F in fixtures(Random(190023)):run(F,stats)
    for k,v in sorted(stats.items()):print(k+':',v)
    assert all(stats[k] for k in ('H_e=0','H_e=1','H_e=4','shared size 3','shared size 4','ordinary copy','protected exterior two-list'))
    print('PASS: tau=0 mixed-wing short K5. Directed and seeded checks, not a census.')
