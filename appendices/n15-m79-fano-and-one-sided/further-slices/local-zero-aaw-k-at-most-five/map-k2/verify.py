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

def check_literal(r,w):
    require(r['id']==w['id'],'matching fixture IDs');H,X,Y,F=analyze(r);L=H|X|Y|F;Z=sorted(A-{t[0] for t in H});d=tuple(w['deferred']);require(d in H and r['k']==2 and r['deficit'][d[0]]==1,'deferred unsupported triple row');M=H-{d};
    C={tuple(t):c for t,c in w['colours']};ins=[(v,c) for t,c in C.items() for v in t];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L,'all genuine 79 lines');require(all(type(c) is int and 0<=c<15 for c in C.values()) and len(ins)==len(set(ins)),'proper literal 15-colouring');
    B={tuple(t):c for t,c in w['W']};WW=X|({p for p in P if set(p)<=W}-{e for t in X for e in combinations(t,2)});require(len(B)==len(w['W']) and set(B)==WW and all(type(c) is int and 0<=c<8 for c in B.values()),'literal W temporary system');WB={(v,c) for t,c in B.items() for v in t};require(len(WB)==sum(map(len,B)),'ordinary W conflict');require(all(C[t]==B[t[1:]] for t in M) and all(C[t]==B[t] for t in (F|X) if set(t)<=W),'W actual/virtual alignment');
    G={e for e in F if e[0] in A and e[1] in W};R=canon(w['reserves']);res={(a,u) for a,u,c in R};mh=Counter(C[t] for t in M)
    require(sorted(a for a,u,c in R)==Z and len({u for a,u,c in R})==len({c for a,u,c in R})==len(R) and res<=G,'genuine reserves');require(all(C[a,u]==c and 0<=c<8 and (u,c) not in WB and c not in mh for a,u,c in R),'reserve W freedom');require(max(mh.values())<=2 and sum(m-1 for m in mh.values())<=int(len(M)>=7),'pin W mark shape');require(all(C[t]<8 for t in (F|Y) if set(t)<=A),'A ordinary hue');
    G-=res;D=Counter(v for e in G for v in e);Ma={tuple(e) for e in w['matching']};X7={v for v in V if D[v]==7};S=Counter(v for e in Ma for v in e);require(Ma<=G and len(Ma)==len(w['matching']) and max(S.values(),default=0)<=1 and X7<=set(S) and not set(S)&set(d),'M8 degree and disjointness');
    require({t for t,c in C.items() if c==8}==Ma|{d} and all(C[t]>=9 for t in G-Ma),'residual palette');return (len(X7&A),len(X7&W),sum(i-1 for i in mh.values()))

def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--map',default='map.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p.add_argument('--no-map',action='store_true');a=p.parse_args()
    if not a.no_map:
        seen=set();n=Counter();expected=set();q7=set()
        def key(r):return (r['h'],r['k'],tuple(r['profile']),r['p'],r['q'],tuple(r.get('deficit',())))
        for r in stream(a.map):
            k=key(r);require(k not in seen,'unique map key');seen.add(k);n[r['status']]+=1
            if r['status']=='unrealizable-W':require(r['h']+3*r['q']>28 or (r['h'],r['p'],r['q'],r['k'])==(6,0,7,4),'exact W impossibility class');continue
            analyze(r)
            if r['status']=='gap-after-pin' and r['k']==2:expected.add(k)
        require(dict(n)=={'pin-covered':332,'gap-after-pin':1018,'unrealizable-W':8} and expected=={key(r) for r in stream('fixtures.jsonl')},'map totals/fixture completeness');print('Map PASS',dict(n),'k2 gap controls',len(expected))
    S=[]
    for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
        require(r is not None and w is not None and r['id']==i,'literal window coverage');S.append(check_literal(r,w))
    require(len(S)==(31-a.start if a.stop is None else a.stop-a.start),'literal window length');print('Literal PASS',len(S),'79-line colourings; demand/merger signatures',dict(Counter(S)))
if __name__=='__main__':main()
