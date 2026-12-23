#!/usr/bin/env python3
"""Independent literal replay of the h12/k6 two-trim transfer."""
from collections import Counter
from itertools import combinations,zip_longest,islice
import argparse,json
A=set(range(7));W=set(range(7,15));V=A|W;P=set(combinations(range(15),2))
def require(b,s):
    if not b:raise ValueError(s)
def stream(path):
    with open(path) as inp:yield from map(json.loads,inp)
def canon(T):return tuple(map(tuple,T))
def analyze(r):
    T=set(canon(r['triples']));require(len(T)==13 and all(len(t)==3 and tuple(sorted(set(t)))==t and set(t)<=V for t in T),'valid triples');O={e for t in T for e in combinations(t,2)};require(len(O)==39,'pair linearity'); H={t for t in T if t[0] in A and t[1] in W}; X={t for t in T if set(t)<=W};Y={t for t in T if set(t)<=A};require(X|Y|H==T,'r0');D=Counter(t[0] for t in H);p=[D[a] for a in sorted(A)];d=Counter(v for t in Y for v in t);g=[max(0,p[a]-2-d[a]) for a in sorted(A)];require((r['h'],r['k'],r['profile'],r['p'],r['q'],r['deficit'])==(len(H),len(H)-len(D),p,len(Y),len(X),g),'scope');return H,X,Y,P-O

def hall(G,S,shore,ban):
    for n in range(1,len(S)+1):
        for U in combinations(sorted(S),n):
            N={e[1-shore] for e in G if e[shore] in U and not (set(e)&ban)}
            require(len(N)>=n,'literal Hall obstruction')

def witness(r,w):
    require(r['id']==w['id'],'matching IDs');H,X,Y,F=analyze(r);L=H|X|Y|F;E=canon(w['deferred']);C={tuple(t):c for t,c in w['colours']};P0=r['profile']
    require(r['h']==12 and r['k']==6 and len(X)+len(Y)==1,'scope')
    require(len(E)==2 and set(E)<=H and not set(E[0][1:])&set(E[1][1:]),'disjoint W deferred pairs')
    d0=Counter(v for t in H for v in t[1:]);low={v for v in W if d0[v]<=2};require(all(d0[v]>=2 for v in E[0][1:]) and (len(low)<6 or set(E[1][1:])&low),'defer degree conditions')
    M=H-set(E);ds=Counter(t[0] for t in M);a0,=A-set(ds);pa=Counter(v for t in Y for v in t);require(sorted(ds.values()) in ([1,1,2,2,2,2],[1,1,1,2,2,3]) and all(ds[a]<=2+pa[a] for a in A),'retained guard and profile')
    U=[(v,c) for t,c in C.items() for v in t];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L and len(U)==len(set(U)) and all(type(c) is int and 0<=c<15 for c in C.values()),'proper full colours')
    B={tuple(t):c for t,c in w['W']};WW=X|{e for e in P if set(e)<=W and e not in {x for t in X for x in combinations(t,2)}};I=[(v,c) for t,c in B.items() for v in t];require(len(B)==len(w['W']) and B.keys()==WW and len(I)==len(set(I)) and all(0<=c<9 for c in B.values()),'proper temporary W palette')
    Zh=W-set(v for t in M for v in t[1:]);require(not (Zh&{v for v,c in I if c==8}),'ninth hue absent at retained holes')
    require(all(C[t]==B[t] for t in L&WW) and all(C[t]==B[t[1:]] and C[t]<8 for t in M) and all(C[t]<8 for t in F|Y if set(t)<=A),'local transport')
    require(sorted(Counter(C[t] for t in M).values())==[1,1,1,1,1,1,2,2],'two pair fusions')
    if Y and sorted(ds.values())==[1,1,2,2,2,2]:
        mark_colours=Counter(C[t] for t in M)
        require(sum(ds[t[0]]==1 and mark_colours[C[t]]==2 for t in M)<=1,'q0 W singleton fusion guard')
    G={t for t in F if t[0] in A and t[1] in W};M8,M9,M10=map(canon,w['matchings']);R=canon(w['reserves']);require(len(R)==2 and {a for a,v,c in R}=={a0} and len({v for a,v,c in R})==2 and sum(c==8 for a,v,c in R)==1 and all((a,v) in G and C[a,v]==c and (v,c) not in I for a,v,c in R),'two genuine vacancy reserves')
    r8={(a,v) for a,v,c in R if c==8};r7={(a,v) for a,v,c in R if c<8};targets=(W-set(d0))|{v for t in E for v in t[1:] if d0[v]==1}
    require(set(M8)<=G and len(set(sum(M8,())))==2*len(M8) and {v for a,v in M8}|{v for a,v in r7}>=targets and r8<=set(M8) and all(v in targets and (v,8) not in I for a,v in set(M8)-r8),'original hole and last-lift endpoint matching')
    require({t for t in G if C[t]==8}==set(M8),'literal hue 8');G-=set(M8)|r7;sig=[len(M8)]
    singles=[t for t in sorted(H) if P0[t[0]]==1];tri={v for t in singles for v in t[1:]};special=set()
    if len(singles)==3 and len(tri)==3:special={(singles[0][0],next(iter(tri-set(singles[0][1:]))))}
    for c,t,T in [(9,E[0],M9),(10,E[1],M10)]:
        dd=Counter(v for x in G for v in x);require(max(dd.values(),default=0)<=15-c,'prestage degree');NA={a for a in A if dd[a]==15-c};NW={v for v in W if dd[v]==15-c}
        if c==9:NW|={v for v in E[1][1:] if dd[v]==5}
        avail=G-special if c==9 else G
        hall(avail,NA,0,set(t));hall(avail,NW,1,set(t));Q=set(T);U=set(sum(T,()));require(Q<=avail and len(U)==2*len(T) and not U&set(t) and NA|NW<=U,'matching and both shore demands')
        require({x for x,v in C.items() if v==c}==Q|{t},'literal special hue');G-=Q;sig.extend((len(NA),len(NW)))
    require(all(C[t]>=11 for t in G),'separate final hues');return tuple(sig)+(bool(special),len(low))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=23);a=p.parse_args();out=[]
    for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
        require(r is not None and w is not None and r['id']==i,'literal window coverage');out.append(witness(r,w))
    require(len(out)==a.stop-a.start,'window count');print('PASS',len(out),'literal 79-line colourings; hue8/A9/W9/A10/W10/triangle/low',out)
