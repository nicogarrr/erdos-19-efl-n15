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
    require(r['id']==w['id'],'matching literal IDs');H,X,Y,F=analyze(r);L=H|X|Y|F;Z=sorted(A-{t[0] for t in H});D=canon(w['deferred']);E=canon(w['helpers']);P=r['profile'];C={tuple(t):c for t,c in w['colours']}; high=sum(r['deficit'])==3;three=high and r['h']<=8;helper=high and r['h']>=9;parity=r['h']==7 and r['p']==6;
    mode='three' if three else 'helpers' if helper else 'parity' if parity else 'ordinary';require(r['k']==5 and 7<=r['h']<=11 and w['mode']==mode,'scope branch');
    require(len(D)==len(set(D))==(3 if three else 2) and set(D)<=H and all(P[t[0]]>=2 for t in D),'deferred heavy row choices');M=H-set(D);retain=Counter(t[0] for t in M);require({t[0] for t in M}=={t[0] for t in H},'retained occupied rows');
    aaa=Counter(a for t in Y for a in t);ban_extra=set(w['extra8']);
    if helper:
        require(len(E)==2 and len(set(E))==2 and set(E)<=F and all(set(e)<=A and 1 in e and P[next(v for v in e if v!=1)]==1 and not set(e)&set(t) for e,t in zip(E,D)) and all(t[0]==0 for t in D),'genuine A helpers at common triple');require(all(retain[a]<=2+aaa[a]+sum(a in e for e in E) for a in retain),'guarded A321');
    else:require(not E and all(retain[a]<=2+aaa[a] for a in retain),'ordinary A degree guard')
    if three:
        require([t[0] for t in D]==[0,0,1] and not set(D[1])&set(D[2]),'three deferred direction');dw=Counter(v for t in H for v in t[1:]);require(all(dw[v]>=2 for v in D[0][1:]),'first lift avoids potential W6');
        S=[t for t in H if P[t[0]]==1]
        if S:
            s=set(S[0][1:]);touch=any(s&set(t[1:]) for t in H if t[0]==1)
            require((touch and not ban_extra and s&set(D[2][1:])) or (not touch and ban_extra==s),'singleton Hall guard')
        else:require(not ban_extra,'no singleton extra W ban')
    else:require(not ban_extra,'no extra W ban')
    ins=[(v,c) for line,c in C.items() for v in line];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L and len(ins)==len(set(ins)) and all(type(c) is int and 0<=c<15 for c in C.values()),'proper 79-line literal');
    B={tuple(t):c for t,c in w['W']};WW=X|({p for p in Pairs if set(p)<=W}-{e for t in X for e in combinations(t,2)});require(len(B)==len(w['W']) and set(B)==WW and all(type(c) is int and 0<=c<8 for c in B.values()),'temporary W lines');bc=[(v,c) for t,c in B.items() for v in t];require(len(bc)==len(set(bc)),'temporary W properness');require(all(C[t]==B[t[1:]] for t in M) and all(C[t]==B[t] for t in L if set(t)<=W) and all(C[t]<8 for t in L if set(t)<=A and t not in E),'ordinary hues');
    R=canon(w['reserves']);Z0={(a,v) for a,v,c in R};G={e for e in F if e[0] in A and e[1] in W};require(sorted(a for a,v,c in R)==Z and len({v for a,v,c in R})==len(R) and Z0<=G and all(C[a,v]==c and (v,c) not in bc and c<8 for a,v,c in R),'legal reserves');
    marks=Counter(C[t] for t in M);rv=Counter(c for a,v,c in R);ml=len(M);hidden=ml-len(marks);joint=len(set(marks)&set(rv));
    if parity:require(hidden==0 and joint==1 and sorted(rv.values())==[1,1,1,2] and all(c not in marks for c,n in rv.items() if n==2),'five k3 parity reserves')
    elif three:require(hidden==0 and joint==1 and len(rv)==len(R),'k2 low reserve pattern')
    else:
        require(len(rv)==len(R) and hidden+joint==2 and ((ml<=6 and hidden==0) or (ml==7 and hidden in (1,2)) or (ml>=8 and hidden==2)),'k3 W fusion/absence patterns');
    require(all(max(marks.get(c,0)+rv.get(c,0),0)<=3 for c in range(8)),'A slots have allowed merges');
    G-=Z0;deg=Counter(v for e in G for v in e);needA={a for a in A if deg[a]==7}|({a for a in E[1] if P[a]==1} if helper else set());needW={v for v in W if deg[v]==7}|({v for v in W if deg[v]==6} if three else {v for v in D[1][1:] if deg[v]==6});
    require(len(w['matchings'])==len(D),'number of residual matchings');sig=[mode]
    for i,t in enumerate(D):
        M0=canon(w['matchings'][i]);M1=set(M0);dd=Counter(v for e in M1 for v in e);ban=set(t)|(set(E[i]) if helper else set())|(ban_extra if i==0 else set());
        require(M1<=G and len(M1)==len(M0) and max(dd.values(),default=0)<=1 and not set(dd)&ban and needA|needW<=set(dd),'matching endpoints and saturation');hall(G,needA,0,ban);hall(G,needW,1,ban);mustHue={t,*M1}|({E[i]} if helper else set());require({e for e,c in C.items() if c==8+i}==mustHue,'special hue');sig.extend((len(needA),len(needW)));G-=M1;deg=Counter(v for e in G for v in e);require(max(deg.values())<=6-i,'residual max degree');
        needA={a for a in A if deg[a]==6-i};needW={v for v in W if deg[v]==6-i}|({v for v in D[2][1:] if deg[v]==5} if three and i==0 else set())
    require(all(C[t]>=8+len(D) for t in G),'fresh residual hues');return tuple(sig)

Pairs=set(combinations(range(15),2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=213);a=p.parse_args();out=[]
    for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
        require(r is not None and w is not None and r['id']==i,'literal window coverage');out.append(witness(r,w))
    require(len(out)==a.stop-a.start,'window count');print('PASS',len(out),'literal 79-line witnesses',dict(Counter(x[0] for x in out)))
