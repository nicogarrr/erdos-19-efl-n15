#!/usr/bin/env python3
'''Directed and seeded checks of the crossed same-wing short block, including both shared-line branches.'''
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
from random import Random
import runpy
L=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,degrees=L['matching'],L['degrees']
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
j,k,l=A; v,w,u,W=B; xB,xC,y,z=11,12,13,14
X={xB,xC};ext={y,z};PAL=set(range(15));O=set(range(6,15));BC=set(product(B,C)); anchors=(set(A)|X,set(B)|{xB},set(C)|{xC})
ap={e for Q in anchors for e in combinations(sorted(Q),2)}
I=lambda *a:frozenset(a)
def block(yy=y,zz=z):return [I(yy,j,v),I(yy,k,w),I(zz,j,w),I(zz,k,v)]

def run(F,stats):
    F=set(map(frozenset,F));fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not fp&ap
    assert all(2<=len(Q)<=4 and Q&ext for Q in F) and set(block())<=F
    assert all(set(A).isdisjoint(Q) or len(Q)<4 or ext<=Q for Q in F)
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
    def finish_flow(LS,dem,cap,extra,nrows,tag):
        for n in range(1,len(LS)+1):
            for S in combinations(LS,n):
                ct=Counter(c for t in S for c in LS[t]);assert sum(min(cap[c],q) for c,q in ct.items())>=sum(dem[t] for t in S),(F,S,ct,LS)
                stats[tag+' flow Hall sets']+=1
        arc={};source,sink=97,98
        def put(i,t,q):arc[i,t]=q;arc[t,i]=0
        for t,LL in LS.items():
            put(source,t,dem[t])
            for c in LL:put(t,20+c,1)
        for c,q in cap.items():put(20+c,sink,q)
        for _ in range(sum(dem.values())):
            back={source:None};todo=[source]
            for i in todo:
                for (s,t),q in arc.items():
                    if s==i and q and t not in back:back[t]=i;todo.append(t)
            assert sink in back;t=sink
            while t!=source:
                i=back[t];arc[i,t]-=1;arc[t,i]+=1;t=i
        E={(t,c) for t,LL in LS.items() for c in LL if arc[20+c,t]}|extra
        size=max(len(LS),len(cap));Left=list(LS)+list(range(40,40+size-len(LS)));Right=list(cap)
        assert size==len(Right)
        degL=Counter(t for t,c in E);degR=Counter(c for t,c in E)
        a=[t for t in Left for _ in range(nrows-degL[t])];b=[c for c in Right for _ in range(nrows-degR[c])];assert len(a)==len(b)
        multi=Counter(E);multi.update(zip(a,b));M0=[]
        for _ in range(nrows):
            M=matching(set(multi));assert len(M)==size;M0.append(M&E)
            for e in M:
                multi[e]-=1
                if not multi[e]:del multi[e]
        return M0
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
    YZ=next(Q for Q in F if ext<=Q);he=len(BC&fp);special=YZ==I(y,z,l,u)
    if not special:
        core=set(range(9,15));eps,delta,eta=6,7,8
        for Q,b0 in zip(block(),(eps,delta,2,eta)):paint(Q,b0)
        if l in YZ:
            paint(YZ,1); stats['case 1 shared A']+=1
        else:
            Q=next(Q for Q in F if {l,y}<=Q);R=next(Q for Q in F if {l,z}<=Q)
            paint(Q,2 if not set(C)&Q else 1);paint(R,delta)
        K=None
        if YZ not in used:
            K=0 if len(YZ)==2 else 3 if not YZ&set(B+C) else min(core);paint(YZ,K)
        for c,s in ((y,eta),(z,eps)):
            star(lists([Q for Q in F-used if len(Q)>2 and c in Q],core|{s},True),'long exterior')
        int_ext(K)
        for c,s in ((y,eta),(z,eps)):
            star(lists([Q for Q in F-used if c in Q],core|{s}),'small exterior')
        order_int()
        P=PAL-{0,1,2,delta};D={t:P-U[t] for t in B+C};assert all(len(S)>=5 for S in D.values())
        m=finish_flow(D,{t:1 if t==v else 3 for t in D},{c:2 if c in {eps,eta} else 3 for c in P},{(v,eps),(v,eta)},3,'case 1')
        mj=next(G for G in m if (v,eps) in G);mk=next(G for G in m if (v,eta) in G);assert mj is not mk
        for a,G in ((j,mj),(k,mk),(l,next(G for G in m if G is not mj and G is not mk))):
            for t,c in G:
                if I(a,t) in genuine:paint(I(a,t),c)
    else:
        assert he<=2
        yy,zz=y,z
        if he==1 and any({y,W}<=Q and Q&set(C) for Q in F): yy,zz=z,y
        paint(YZ,2); Y0={6,7}; Z0={8,9};a,b,om,xi,rh=10,11,12,13,14
        for Q,c in zip(sorted(block(),key=lambda Q:(yy not in Q,min(Q&set(A)))),(6,7,8,9)):paint(Q,c)
        int_ext(None)
        cW=next(Q for Q in F-used if {yy,W}<=Q);dW=next(Q for Q in F-used if {zz,W}<=Q)
        paint(cW,om if he<=1 else min(Z0));paint(dW,min(Y0))
        star(lists([Q for Q in F-used if yy in Q],Z0|{a,b},True),'case 2 y C')
        star(lists([Q for Q in F-used if zz in Q],Y0|{a,b}|({om} if he==0 else set()),True),'case 2 z C')
        assert sum(om in U[t] for t in C)<=1
        order_int()
        c0=min((Y0|Z0)-U[W]);paint(I(l,W),c0)
        P=O|{1}; LS={I(l,t):(P-({xi,rh,om} if t in C else {xi,rh}))-U[l]-U[t] for t in (v,w)+C}
        star(LS,'case 2 first row')
        D={t:({1,2,a,b,om,xi,rh}-U[t]) for t in (u,W)+C}
        m=finish_flow(D,{t:2 for t in D},{c:2 for c in {1,2,a,b,om,xi,rh}},set(),2,'case 2')
        for a0,P0 in zip((j,k),m):
            for t,c in P0:paint(I(a0,t),c)
    assert used==F|genuine
    want=degrees(F)+degrees(genuine)+degrees(anchors);assert all(len(U[t])==want[t] for t in range(15))
    stats[f'case {2 if special else 1} H_e={he}']+=1;stats['spaces']+=1

def fixtures(rng):
    def complete(F):return F+[I(c,t) for c in ext for t in range(15) if t!=c and not any({c,t}<=Q for Q in F) and not(t in ext and t<c)]
    yield complete(block()+[I(y,z,l,u),I(y,W,7),I(z,W,8)])
    yield complete(block()+[I(y,z,l,u),I(y,xC,W),I(z,xB,7)])
    yield complete(block()+[I(y,z,l,u),I(y,xC,W),I(z,W,7)])
    yield complete(block()+[I(y,l,7),I(z,l,8),I(y,u,8),I(y,W,9),I(z,u,9),I(z,W,10)])
    for i in range(3000):
        F=block();mode=i%5
        if mode==0:F.append(I(y,z,l,u))
        elif mode==1:F.append(I(y,z,l,*([rng.choice(C)] if i%2 else [])))
        used=ap|{e for Q in F for e in combinations(sorted(Q),2)}
        if mode>=2:
            for c in (y,z):
                if rng.randrange(3):
                    t=rng.choice([t for t in (u,W)+C if all(e not in used for e in combinations(sorted((c,l,t)),2))]);Q=I(c,l,t);F.append(Q);used|=set(combinations(sorted(Q),2))
            used|={(y,l),(z,l)}
            if rng.randrange(2):
                V=[t for t in (u,W)+C+(xB,xC) if not any((t,c) in used for c in (y,z))]
                if V:
                    PP=[I(y,z,t) for t in V]+[I(y,z,t,s) for t,s in combinations(V,2) if (t,s) not in used]
                    Q=rng.choice(PP);F.append(Q);used|=set(combinations(sorted(Q),2))
        for c in (y,z):
            V=[t for t in (u,W)+C+(xB,xC) if (t,c) not in used]
            while V and rng.randrange(4):
                opts=[(t,s) for t,s in combinations(V,2) if (t,s) not in used]
                if not opts:break
                t,s=rng.choice(opts);Q=I(c,t,s);F.append(Q);used|=set(combinations(sorted(Q),2));V.remove(t);V.remove(s)
        yield complete(F)
if __name__=='__main__':
    stats=Counter()
    for F in fixtures(Random(190022)):run(F,stats)
    for k,v in sorted(stats.items()):print(k+':',v)
    assert all(stats[k] for k in ('case 1 H_e=0','case 1 H_e=4','case 1 shared A','case 2 H_e=0','case 2 H_e=1','case 2 H_e=2'))
    print('PASS: tau=0 with no central one-exterior quad and a crossed same-wing short block, all shared-line cases. Directed and seeded checks, not a census.')
