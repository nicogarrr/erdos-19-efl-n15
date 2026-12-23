#!/usr/bin/env python3
"""Independent literal checking of planning windows and whole 79-line controls."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import argparse
import json
from core import A,W,V,geo,deg,require
from w3 import TYPES

def stream(path): return tuple(map(json.loads,Path(path).read_text().splitlines()))

def all_hall(G,S,side,ban):
    for n in range(1,len(S)+1):
        for R in map(set,combinations(sorted(S),n)):
            N={e[1-side] for e in G if e[side] in R and not (set(e)&ban)}
            require(len(N)>=len(R),f'Hall {side}, {sorted(R)}, {sorted(N)}')

def plancheck(data,start,stop):
    E=list(combinations(combinations(range(2,7),2),2))
    require(len(data)==len(E[start:stop]),'plan count')
    for i,r in enumerate(data,start):
        require(r['id']==i and tuple(map(tuple,r['exceptions']))==E[i],'plan target')
        require(r['profile']==[4,4,0,0,0,0,0] and r['special_rows']==[[0,1],[0,1]] and r['ordinary']==[2,2,1,1,1,1,1],'plan slots')

def witness(r,o):
    X,P,L,G=geo(r);E=list(map(tuple,o['exceptions']));d=[list(map(tuple,ts)) for ts in o['lifts']]
    P0=[tuple(map(tuple,ls)) for ls in o['partners']];actual=set(X[1]);empty=set(range(2,7))
    require(r['id']==o['id'] and E==X[2] and len(d)==2 and all(len(l)==2 for l in d),'stage meta')
    require(len(P0)==4 and {t for l in P0 for t in l}==actual and all(len(s)==2 and s[0][0]==0 and s[1][0]==1 and not set(s[0])&set(s[1]) for s in P0),'disjoint compatibility perfect matching')
    require(all(tuple(t) in P0 for t in d) and d[0]!=d[1],'deferrals not two disjoint compatibility pairs')
    S=[{e,*ts} for e,ts in zip(E,d)];U=[set().union(*map(set,ls)) for ls in S]
    require(all(len(b)==9 for b in U),'special hues not vertex-disjoint within hue')
    marks=actual-{t for ts in d for t in ts};Z=list(map(tuple,o['reserves']));ZH=o['reserve_hues'];contacts={t[2] for t in E}
    require(len(Z)==5 and len(ZH)==5 and set(Z)<=G and {z[0] for z in Z}==empty and len({z[1] for z in Z})==5 and not ({z[1] for z in Z}&contacts),'reserve geometry')
    C={tuple(e):c for e,c in o['colours']}
    require(len(o['colours'])==len(C)==79 and set(C)==L and all(type(c) is int and 0<=c<15 for c in C.values()),'complete lines and palette')
    seen=set()
    for t,c in C.items():
        for v in t:
            require((v,c) not in seen,'point/hue incidence collision');seen.add((v,c))
    metadata=o['W']
    if len(X[0])==3:
        P=metadata['permutation'];typ=metadata['portfolio'];k=metadata['index']
        require(sorted(P)==sorted(W),'three-pure W permutation')
        def image(t):return tuple(sorted(P[v] for v in t))
        require({image(t) for t in TYPES[typ]}==set(X[0]),'pure W shape')
        cert=json.loads(Path(__file__).with_name('w3-portfolios.json').read_text())[typ]
        wp={image(e):c for e,c in zip(cert['lines'],cert['colours'][k])}
        require(all(C[t]==wp[t] for t in L if set(t)<=W) and all(C[t]==wp[t[1:]] for t in marks),'three-pure portfolio hues')
    else:
        R=list(metadata['labels']);require(sorted(R)==list(range(8)),'cyclic permutation')
        def fac(e):
            a,b=[R[v-7] for v in e]
            return next(j for j in range(7) if (7 in (a,b) and j==min(a,b)) or (7 not in (a,b) and (a+b-2*j)%7==0))
        pure_pairs={e for t in X[0] for e in combinations(t,2)}
        wp={e:fac(e) for e in combinations(sorted(W),2) if e not in pure_pairs}
        require(all(C[t]==fac(t[1:]) for t in marks) and all(C[t]==wp[t] for t in L if len(t)==2 and set(t)<=W),'factor hue')
        for i,t in enumerate(X[0]):
            if i==1 and (set(t)&set(X[0][0])):
                a=next(iter(set(t)&set(X[0][0])));e=tuple(v for v in t if v!=a)
                require(C[t]==fac(e) and C[t] in {fac((a,v)) for v in X[0][0] if v!=a},'intersecting W factor guard')
            else:require(C[t]==7,'pure W hue')
            wp[t]=C[t]
    for ts in d:
        for t in ts:del wp[t[1:]]
    ws=set()
    for t,c in wp.items():
        for w in t:
            require((w,c) not in ws,'virtual W incidence clash');ws.add((w,c))
    require(all(C[z]==c and c<8 and (z[1],c) not in ws for z,c in zip(Z,ZH)),'reserve hue not free in W')
    slots=Counter(C[t] for t in marks|set(Z));require(max(slots.values())<=4,'A slot size')
    D=deg(G);require(all(D[w]<=5 for w in W),'W degree before reserves')
    GG=set(G)
    for i in (0,1):
        AA=A-U[i];WW=W-U[i];M=list(map(tuple,o[f'matching{8+i}']));require(len(M)==3 and {x for x,y in M}==AA and {y for x,y in M}==WW,'required A/W matchings');require(set(M)<=GG and not set(Z)&set(M),'genuine and edge-disjoint')
        all_hall(GG,AA,0,U[i]);GG-=set(M)
        require({t for t,c in C.items() if c==8+i}==S[i]|set(M),'special assignments')
    GG-=set(Z);require(max(deg(GG).values())<=5 and all(C[t]>=10 for t in GG),'residual degree and hues')
    return dict(legalpure=sum(any(w in t for t in X[0]) for w in W-contacts),palette=len(set(ZH)),Aoverlap=len((A-U[0])&(A-U[1])),both_contacts_pure=all(any(w in t for t in X[0]) for w in contacts))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--plans',default='plans.jsonl');ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int);ap.add_argument('--fixtures');ap.add_argument('--witnesses');d=ap.parse_args()
    P=stream(d.plans);plancheck(P,d.start,d.stop);print(f'PASS {len(P)} plans')
    if d.fixtures:
        F=stream(d.fixtures);O=stream(d.witnesses);require(len(F)==len(O) and len(set(r['id'] for r in F))==len(F) and F,'fixture counts')
        s=[witness(r,o) for r,o in zip(F,O)];print(f'PASS {len(s)} literal 79-line 15-colourings ({len(s)*105} unique pair owners)')
        for key in s[0]:print(f'{key} {sorted(Counter(r[key] for r in s).items())}')
