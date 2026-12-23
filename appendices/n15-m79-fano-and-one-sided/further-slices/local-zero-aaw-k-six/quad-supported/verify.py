#!/usr/bin/env python3
"""Literal replay for r0 coverage map and the k2 one-deferral controls."""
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
    require(r['id']==w['id'],'matching literal IDs');H,X,Y,F=analyze(r);L=H|X|Y|F;Z=sorted(A-{t[0] for t in H});D=canon(w['deferred']);C={tuple(t):c for t,c in w['colours']};P=r['profile'];
    require(r['h'] in (9,10,11,12) and r['k']==6 and P[:2]==[4,4] and sum(r['deficit'])<4,'scope');
    require(len(D)==len(set(D))==3 and set(D)<=H and not set(D[1][1:])&set(D[2][1:]) and D[0][0]==D[1][0]!=D[2][0],'three ordered deferred lifts');M=H-set(D);retain=Counter(t[0] for t in M);require(sorted(retain.values())==[1]*(r['h']-8)+[2,3] and any(D[2][0] in t for t in Y),'retained supported 32');
    require(not w['helpers'] and not w['extra8'] and w['mode']=='three','ordinary transfer');helper=parity=False;three=True;E=();ban_extra=set();mode='three'
    ins=[(v,c) for line,c in C.items() for v in line];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L and len(ins)==len(set(ins)) and all(type(c) is int and 0<=c<15 for c in C.values()),'proper 79-line literal');
    B={tuple(t):c for t,c in w['W']};WW=X|({p for p in Pairs if set(p)<=W}-{e for t in X for e in combinations(t,2)});require(len(B)==len(w['W']) and set(B)==WW and all(type(c) is int and 0<=c<8 for c in B.values()),'temporary W lines');bc=[(v,c) for t,c in B.items() for v in t];require(len(bc)==len(set(bc)),'temporary W properness');require(all(C[t]==B[t[1:]] for t in M) and all(C[t]==B[t] for t in L if set(t)<=W) and all(C[t]<8 for t in L if set(t)<=A and t not in E),'ordinary hues');
    R=canon(w['reserves']);Z0={(a,v) for a,v,c in R};G={e for e in F if e[0] in A and e[1] in W};require(sorted(a for a,v,c in R)==Z and len({v for a,v,c in R})==len(R) and Z0<=G and all(C[a,v]==c and (v,c) not in bc and c<8 for a,v,c in R),'legal reserves');
    marks=Counter(C[t] for t in M);rv=Counter(c for a,v,c in R);ml=len(M);hidden=ml-len(marks);joint=len(set(marks)&set(rv));
    require((hidden,joint) in {6:{(0,2)},7:{(1,1),(2,0)},8:{(2,0)},9:{(2,0)}}[ml] and len(rv)==len(R),'local W fusion and reserve pattern');
    G-=Z0;needA=set(Z);needW=set()
    S=[t for t in H if P[t[0]]==1];U1,U2,BanS=map(set,(w['guard'][0],w['guard'][1],canon(w['guard'][2])));exclude={(a,v) for a in Z for v in U2}|BanS
    require(len(U1)<=3 and len(U2)<=2 and len(BanS)<=1 and U2<=U1,'guard sizes')
    if len(Z)>=3:require(all(U1&set(t[1:]) for t in S),'protect singleton against three vacancies')
    if len(S)==2:require(any(set(t[1:])<=U1 for t in S),'five-row guard with three vacancies')
    if len(S)==3:require(any(set(t[1:])<=U2 for t in S),'five-row guard with two vacancies')
    if len(Z)>=2:
        for s,t in combinations(S,2):
            U=set(s[1:])|set(t[1:])
            if len(U)==3:require(U&U2,'protect intersecting singles against two vacancies')
    for T in combinations(S,3):
        U={v for t in T for v in t[1:]}
        if len(U)==3:require(any((t[0],next(iter(U-set(t[1:])))) in BanS for t in T),'protect against singleton triangle')
    require(len(w['matchings'])==len(D),'number of residual matchings');sig=[mode]
    for i,t in enumerate(D):
        M0=canon(w['matchings'][i]);M1=set(M0);dd=Counter(v for e in M1 for v in e);ban=set(t)|(set(E[i]) if helper else set())|(ban_extra if i==0 else set());
        if i==0:ban|=U1;require(len(M1)==len(Z),'first matching only uses vacancies')
        avail=G-exclude if i==1 else G
        require(M1<=avail and len(M1)==len(M0) and max(dd.values(),default=0)<=1 and not set(dd)&ban and needA|needW<=set(dd),'matching endpoints and saturation');hall(avail,needA,0,ban);hall(avail,needW,1,ban);mustHue={t,*M1}|({E[i]} if helper else set());require({e for e,c in C.items() if c==8+i}==mustHue,'special hue');sig.extend((len(needA),len(needW)));G-=M1;deg=Counter(v for e in G for v in e);require(max(deg.values())<=6-i,'residual max degree');
        needA={a for a in A if deg[a]==6-i};needW={v for v in W if deg[v]==6-i}|({v for v in D[2][1:] if deg[v]==5} if three and i==0 else set())
    require(all(C[t]>=8+len(D) for t in G),'fresh residual hues');return tuple(sig)

Pairs=set(combinations(range(15),2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=31);a=p.parse_args();out=[]
    for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
        require(r is not None and w is not None and r['id']==i,'literal window coverage');out.append(witness(r,w))
    require(len(out)==a.stop-a.start,'window count');print('PASS',len(out),'literal 79-line witnesses',dict(Counter(x[0] for x in out)))
