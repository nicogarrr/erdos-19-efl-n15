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
    require(r['id']==w['id'],'matching fixture IDs');H,X,Y,F=analyze(r);L=H|X|Y|F;Z=sorted(A-{t[0] for t in H});d=canon(w['deferred']);require(len(d)==len(set(d))==2 and set(d)<=H and r['k']==3 and d[0][0]==d[1][0] and r['deficit'][d[0][0]]>0,'two lifts at the heavy unsupported row');u=d[0][0];M=H-set(d)
    single=Counter(v for t in H if r['profile'][t[0]]==1 for v in t[1:]);hot={v for v,n in single.items() if n>=4};require(len(hot)<=1 and (r['profile'][u]!=4 or hot<=set(d[1])),'hotspot avoided by second Hall');
    C={tuple(t):c for t,c in w['colours']};ins=[(v,c) for t,c in C.items() for v in t];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L,'all genuine 79 lines');require(all(type(c) is int and 0<=c<15 for c in C.values()) and len(ins)==len(set(ins)),'proper literal 15-colouring');
    B={tuple(t):c for t,c in w['W']};WW=X|({p for p in P if set(p)<=W}-{e for t in X for e in combinations(t,2)});require(len(B)==len(w['W']) and set(B)==WW and all(type(c) is int and 0<=c<8 for c in B.values()),'literal W temporary system');WB={(v,c) for t,c in B.items() for v in t};require(len(WB)==sum(map(len,B)),'ordinary W conflict');require(all(C[t]==B[t[1:]] for t in M) and all(C[t]==B[t] for t in (F|X) if set(t)<=W),'W actual/virtual alignment');
    G={e for e in F if e[0] in A and e[1] in W};R=canon(w['reserves']);res={(a,v) for a,v,c in R};mh=Counter(C[t] for t in M)
    require(sorted(a for a,v,c in R)==Z and len({v for a,v,c in R})==len({c for a,v,c in R})==len(R) and res<=G,'genuine reserves');require(all(C[a,v]==c and 0<=c<8 and (v,c) not in WB and c not in mh for a,v,c in R),'reserve W freedom');require(max(mh.values())<=2 and sum(m-1 for m in mh.values())<=int(len(M)>=7),'pin W mark shape');require(all(C[t]<8 for t in (F|Y) if set(t)<=A),'A ordinary hue');
    G-=res;D=Counter(v for e in G for v in e);Y7={v for v in V if D[v]==7};Y6={v for v in d[1][1:] if D[v]==6};A8=Y7&A;W8=(Y7&W)|Y6
    def check(i,ZG,a,b,bank):
        path=canon(w[f'matching{i+8}']);S=set(path);D0=Counter(v for e in S for v in e); ban=set(bank);require(len(S)==len(path) and S<=ZG and not set(D0)&ban and a|b<=set(D0) and max(D0.values(),default=0)<=1,'matching saturation');
        hall(ZG,a,0,ban);hall(ZG,b,1,ban)
        require({t for t,col in C.items() if col==8+i}==S|{bank},'special line and matching colour');return ZG-S
    F1=check(0,G,A8,W8,d[0]);D1=Counter(v for e in F1 for v in e);require(max(D1.values())<=6,'residual after first');A9={v for v in A if D1[v]==6};W9={v for v in W if D1[v]==6};F2=check(1,F1,A9,W9,d[1]);require(max(Counter(v for e in F2 for v in e).values())<=5 and all(C[e]>=10 for e in F2),'five fresh hues');
    if r.get('test')=='bad-hotspot-alternate':
        require(len(hot)==1 and len(Z)==0,'bad alternative setup');alt=next(t for t in sorted(H) if t[0]==u and not hot&set(t));away=A-{u};neigh={v for a,v in G if a in away and v not in alt[1:]};require(all(D[a]==6 for a in away) and all(D[v]<=5 for v in alt[1:]) and len(neigh)==5,'failure when hotspot is left eligible')
    return len(A8),len(Y7&W),len(Y6),len(A9),len(W9),len(hot)

def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=92);a=p.parse_args();S=[]
    for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
        require(r is not None and w is not None and r['id']==i,'literal window coverage');S.append(witness(r,w))
    require(len(S)==a.stop-a.start,'window count');print('Literal PASS',len(S),'79-line colourings; (A7,W7,W6-second,A6,W6,hot)',dict(Counter(S)))
if __name__=='__main__':main()
