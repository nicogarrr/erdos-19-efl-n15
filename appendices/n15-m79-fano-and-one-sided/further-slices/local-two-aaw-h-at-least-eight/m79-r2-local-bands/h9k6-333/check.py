#!/usr/bin/env python3
"""Replay the certificate without PySAT and without importing its generators."""
import argparse,gzip,json
from collections import Counter,defaultdict
from itertools import combinations,permutations,product,islice,zip_longest

A=tuple(range(7));W=tuple(range(7,15));V=A+W
PA=tuple(combinations(A,2));PW=tuple(combinations(W,2));ALL=set(combinations(V,2));H0=((7,8),(9,10),(11,12));
M=tuple(e for e in combinations(PW,3) if len(set(sum(e,())))==6)
VA=tuple((0,1,2,*g) for g in permutations(range(3,7)))
AR=tuple(p+q[3:] for p in permutations(range(3)) for q in VA)

def must(b,s):
    if not b:raise ValueError(s)

def rw(e,p):return tuple(sorted(p[v-7] for v in e))
def rm(m,p):return tuple(sorted(rw(e,p) for e in m))

def all_reference():
    PH=defaultdict(list)
    for g in permutations(W):PH[rm(H0,g)].append(g)
    must(len(PH)==len(M)==420 and all(len(t)==96 for t in PH.values()),'W matching transitivity')
    G=PH[H0];m0=set(H0);proj=[]
    for a,b in combinations(PA,2):
        if min(tuple(sorted((tuple(sorted(p[i] for i in a)),tuple(sorted(p[i] for i in b))))) for p in VA)==(a,b):proj.append((a,b))
    for X in M:
        if m0&set(X):continue
        ox={rm(X,g) for g in G}
        if X!=min(ox):continue
        GX=[g for g in G if rm(X,g)==X];must(len(GX)*len(ox)==96,'W2 orbit')
        for Y in M:
            if (m0|set(X))&set(Y):continue
            oy={rm(Y,g) for g in GX}
            if Y!=min(oy):continue
            H=(H0,X,Y)
            miss={a:set(W)-set(sum(H[a],())) if a<3 else set(W) for a in A}
            for e,f in proj:
                for w,z in product(sorted(miss[e[0]]&miss[e[1]]),sorted(miss[f[0]]&miss[f[1]])):
                    if w!=z or not set(e)&set(f):yield H,((*e,w),(*f,z)),PH

def tri(t):return tuple(tuple(x) for x in t)
def lite(path):
    read=gzip.open if str(path).endswith('.gz') else open
    with read(path,'rt') as f:
        for line in f:yield json.loads(line)

def triple_map(q,p,g):return (*tuple(sorted(p[a] for a in q[:2])),g[q[2]-7])
def orbit(H,E,PH):
    smallest=None; au=[]
    for i in range(3):
        for m in PH[H[i]]:
            g=tuple(7+m.index(x) for x in W)
            K=tuple(rm(x,g) for x in H)
            for p in AR[:]:
                if p[i]!=0:continue
                P=tuple(K[p.index(a)] for a in range(3))
                if smallest is not None and P>smallest[0]:continue
                F=tuple(sorted(triple_map(x,p,g) for x in E)); key=(P,F)
                if smallest is None or key<smallest:smallest=key;au=[]
                if key==smallest:au.append(p+g)
    return smallest,au

def complete(K,PH):
    H,E=K
    T=tuple(sorted((*E,*((a,*x) for a,m in enumerate(H) for x in m))))
    K1,S=orbit(H,E,PH);must(K1==K,'normalized residual core')
    P={q for t in T for q in combinations(t,2)}
    ta=tuple(t for t in combinations(A,3) if all(e not in P for e in combinations(t,2)))
    tw=tuple(t for t in combinations(W,3) if all(e not in P for e in combinations(t,2)))
    for a,b in combinations(ta+tw,2):
        if len(set(a)&set(b))>1:continue
        if any(tuple(sorted(tuple(sorted(p[i] for i in t)) for t in (a,b)))<(a,b) for p in S):continue
        yield tuple(sorted((*T,a,b)))

def check_plan(r,H,E):
    F=tri(r['AAW']); T={tuple(t) for M0 in r['H'] for t in M0};M0={(a,*p) for a,m in enumerate(H) for p in m}
    must(F==E and M0==T and len(T)==9,'plan geometry/index')
    if 'lifts' not in r:
        for e in E:
            L=[t for t in T if not set(t)&set(e)]
            must(not any(not set(a)&set(b) for a,b in combinations(L,2)),'fallback has an available double lift')
        return None
    o=r['order'];d=list(map(tri,r['lifts']));D=set(sum(d,()));must(sorted(o)==[0,1] and tuple(map(len,d))==(2,1) and len(D)==3 and D<=T,'deferred 2+1');
    for i,X in enumerate(d):must(len(set(sum((E[o[i]],*X),())))==3*(1+len(X)),'overlap in a special hue')
    must(any(a>=3 for a in E[o[0]][:2]),'hue 8 does not forbid an empty row')
    s=[sum(t[0]==a for t in T-D) for a in range(3)]+[1]*4;must(s==r['ordinary'],'effective profile');P=tuple(sorted(s[:3]))
    if P==(1,2,3):
        t=s.index(3);d=s.index(2);F=[x[:2] for x in E]
        must(all(t in f for f in F) or ((min(t,d),max(t,d)) in F and not set(F[0])&set(F[1])),'A321 guard')
    else:must(P==(2,2,2),'A profile range')
    return P

def verify_literal(records,witnesses,expected=None):
    K=set(); C=Counter()
    for r,w in zip_longest(records,witnesses):
        must(r is not None and w is not None and r['id']==w['id'] and r['id'] not in K,'matching unique witness ids');K.add(r['id']); T=tri(r['triples']);
        must(len(T)==13 and all(len(t)==3 and tuple(sorted(set(t)))==t and set(t)<=set(V) for t in T),'literal triples')
        P=[x for t in T for x in combinations(t,2)];must(len(set(P))==39,'39 unique triple pairs')
        H=tuple(t for t in T if t[0]<7<=t[1]);E=tuple(t for t in T if t[1]<7<=t[2]);
        must(len(H)==9 and len(E)==2 and Counter(t[0] for t in H)=={0:3,1:3,2:3},'literal r2 333 scope')
        L=tri(w['lines']);c=w['colours'];must(len(L)==len(c)==len(set(L))==79 and set(L)==set(T)|(ALL-set(P)),'literal 79 lines and complement')
        must(all(type(k) is int and 0<=k<15 for k in c),'literal palette range');occ=[(v,k) for t,k in zip(L,c) for v in t]
        must(len(occ)==len(set(occ)),'literal point/hue conflict');
        if expected is not None:must(T in expected,'unrecognized fallback/duplicate triples');expected.remove(T)
        C[sum(t[2]<7 for t in T)]+=1
    must(expected is None or not expected,'missing literal cases');return dict(sorted(C.items()))

def main():
    p=argparse.ArgumentParser();p.add_argument('--plans',default='plans.jsonl.gz');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p.add_argument('--plans-only',action='store_true');p.add_argument('--fallback-witnesses',default='fallback-witnesses.jsonl.gz');a=p.parse_args()
    stats=Counter();cores=set()
    for i,(R,g) in enumerate(zip_longest(lite(a.plans),islice(all_reference(),a.start,a.stop)),a.start):
        must(R is not None and g is not None and int(R['id'])==i,'plan window coverage');H,E,PH=g
        t=check_plan(R,H,E);stats[t]+=1
        if t is None:cores.add(orbit(H,E,PH)[0])
    print('Core plan counts:',stats,'normalized fallbacks in this window:',len(cores))
    if a.plans_only:return
    must(a.start==0 and a.stop is None and stats[None]==295 and len(cores)==63 and sum(stats.values())==173781,'full domain coverage')
    F=set(x for K in cores for x in complete(K,PH));must(len(F)==8292,'fallback completion count');
    print('Fallback verified:',verify_literal(lite('fallback-inputs.jsonl.gz'),lite(a.fallback_witnesses),F))
    S=((0,8,9),(0,10,11),(1,8,10),(1,9,11),(2,8,11),(2,9,10),(0,7,12),(1,7,13),(2,7,14),(3,6,7),(4,5,7)); B={x for t in S for x in combinations(t,2)}
    rows=[t for r in (A,W) for t in combinations(r,3) if not B&set(combinations(t,2))];Star={tuple(sorted((*S,x,y))) for x,y in combinations(rows,2) if len(set(x)&set(y))<=1};must(len(Star)==547,'star normalized fixed-core count');
    print('Star/K4 verified:',verify_literal(lite('star-inputs.jsonl.gz'),lite('star-witnesses.jsonl.gz'),Star))
if __name__=='__main__':main()
