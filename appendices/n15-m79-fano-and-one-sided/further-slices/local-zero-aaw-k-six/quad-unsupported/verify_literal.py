#!/usr/bin/env python3
"""Independent literal replay: k6/44 four-deferral transfer."""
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
    require(r['id']==w['id'],'matching literal IDs');H,X,Y,F=analyze(r);L=H|X|Y|F;P0=r['profile'];Z=sorted(A-{t[0] for t in H});D=canon(w['deferred']);C={tuple(t):c for t,c in w['colours']}
    require(9<=r['h']<=13 and r['k']==6 and P0[:2]==[4,4] and sum(r['deficit'])==4,'two unsupported quads');
    require(len(D)==len(set(D))==4 and set(D)<=H and [t[0] for t in D]==[0,0,1,1],'four deferred lifts, two per quad');M=H-set(D)
    require(len(M)==r['h']-4 and sorted(Counter(t[0] for t in M).values())==[1]*(r['h']-8)+[2,2],'two retained doubles')
    ins=[(v,c) for t,c in C.items() for v in t];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L and len(ins)==len(set(ins)) and all(type(c) is int and 0<=c<15 for c in C.values()),'proper 79-line literal');
    B={tuple(t):c for t,c in w['W']};WW=X|({p for p in P if set(p)<=W}-{e for t in X for e in combinations(t,2)});require(len(B)==len(w['W']) and set(B)==WW and all(type(c) is int and 0<=c<8 for c in B.values()),'temporary W lines');bc=[(v,c) for t,c in B.items() for v in t];require(len(bc)==len(set(bc)),'temporary W properness');
    require(all(C[t]==B[t[1:]] for t in M) and all(C[t]==B[t] for t in L if set(t)<=W) and all(C[t]<8 for t in L if set(t)<=A),'ordinary hues');
    R=canon(w['reserves']);Z0={(a,v) for a,v,c in R};G={e for e in F if e[0] in A and e[1] in W};require(sorted(a for a,v,c in R)==Z and len({v for a,v,c in R})==len(R) and Z0<=G and all(C[a,v]==c and (v,c) not in bc and c<8 for a,v,c in R),'legal reserves');
    require({e for e in G if C[e]<8}==Z0,'all ordinary crossing pairs exactly reserves')
    marks=Counter(C[t] for t in M);rv=Counter(c for a,v,c in R);hidden=len(M)-len(marks);joint=len(set(marks)&set(rv));
    require(len(rv)==len(Z) and all(k<=2 for k in marks.values()) and (hidden,joint)==((0,1) if r['h']==9 else (1,0)),'ordinary mark fusion structure');
    G-=Z0;G0=set(G);require(len(w['matchings'])==4,'one matching per deferred lift');hit=Counter();sizes=[]
    for i,t in enumerate(D):
        N=canon(w['matchings'][i]);U={x for t in N for x in t};Q=set(N);c=8+i
        require(Q<=G and len(U)==2*len(N) and not U&set(t),'disjoint genuine matching');require({t for t,k in C.items() if c==k}==Q|{t},'exact special hue');G-=Q;hit.update(U);sizes.append(len(N))
    d=Counter(v for e in G for v in e);require(all(d[a]==3 for a in A-{0,1}) and all(d[v]<=3 for v in W) and all(C[t]>=12 for t in G),'three-colour bipartite residue');
    return (r['h'],tuple(sizes))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=12);a=p.parse_args();out=[]
    for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
        require(r is not None and w is not None and r['id']==i,'literal window coverage');out.append(witness(r,w))
    require(len(out)==a.stop-a.start,'window count');print('PASS',len(out),'literal 79-line witnesses',dict(Counter(out)))
