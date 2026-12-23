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

def plancheck(rec,start,stop):
    ee=list(combinations(sorted(A),2))
    expected=[]
    for p in ((2,2,1,1,1,1,0),(3,1,1,1,1,1,0)):
        expected.extend((p,(e,f)) for e,f in combinations(ee,2) if 4 not in [p[a] for a in e+f])
    require(len(rec)==len(expected[start:stop]),'plan window length')
    for i,r in enumerate(rec,start):
        p,ex=expected[i];require(r['id']==i and tuple(r['profile'])==p and tuple(map(tuple,r['exceptions']))==ex,'plan target')
        rt=p.index(0);rr=list(p);rr[rt]+=1;order=r['order'];require(sorted(order)==[0,1],'order')
        sp=r['special_rows'];require(len(sp)==2 and sp[1] is None,'plan lift count')
        for idx,a in enumerate(sp):
            if a is None:continue
            require(a in A and rr[a]>=2 and a not in ex[order[idx]],'barred lift row');rr[a]-=1
        
        require(rr==r['ordinary'] and sorted(rr) in ([1]*5+[2,2],[1]*6+[3],[1]*6+[2]),'effective profile')
        require(all(rr[a]<=2+sum(a in e for e in ex) for a in A),'A degree guard')

def witness(r,o):
    X,P,L,G=geo(r)
    z=tuple(o['reserve']); E=list(map(tuple,o['exceptions']));d=[tuple(t) if t is not None else None for t in o['lifts']]
    require(r['id']==o['id'] and sorted(E)==X[2] and len(d)==2 and d[1] is None,'stage meta')
    empty=r['profile'].index(0)
    require(z in G and z[0]==empty and not any(z[1] in t for t in E),'reserve validity')
    marks=set(X[1]); S=[]
    for e,t in zip(E,d):
        if t is None:S.append({e});continue
        require(t in marks and not (set(t)&set(e)) and r['profile'][t[0]]>=2,'special lift')
        marks.remove(t); S.append({e,t})
    U=[set().union(*map(set,g)) for g in S]
    C={tuple(e):c for e,c in o['colours']}
    require(len(o['colours'])==len(C)==79 and set(C)==L and all(type(c) is int and 0<=c<15 for c in C.values()),'complete lines and palette')
    seen=set()
    for line,c in C.items():
        for v in line:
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
    seenW=set()
    for t,c in wp.items():
        for w in t:
            require((w,c) not in seenW,'virtual W incidence clash');seenW.add((w,c))
    require(C[z]==o['reserve_hue'] and C[z]<8 and (z[1],C[z]) not in seenW,'reserved hue free on full W skeleton')
    slots=[(t[0],C[t]) for t in marks]+[(empty,C[z])]
    require(len(slots)==len(set(slots)) and max(Counter(c for _,c in slots).values())<=4,'A slot class bounds')
    require(all(C[t]<8 for t in L if set(t)<=A),'A palette')
    G=G-{z};D=deg(G);W7={w for w in W if D[w]==7};blocked_W6={w for w in W if d[1] is not None and w in d[1] and D[w]==6};YW=W7|blocked_W6
    singleton={a for a in A if r['profile'][a]==1 and all(a not in e for e in E)}
    YA=({empty} if D[empty]==7 or (D[empty]==6 and empty in E[1]) else set())|({min(singleton)} if len(singleton)==4 else set())
    def validate_matching(key,G,X1,X2,U0,S0,c):
        M=set(map(tuple,o[key]));require(len(M)==len(o[key]) and M<=G,'genuine matching')
        div=deg(M);require(set(div.values())<={1} and not (set(div)&U0) and X1|X2<=set(div),'matching saturation')
        all_hall(G,X1,0,U0);all_hall(G,X2,1,U0)
        require({t for t,c0 in C.items() if c0==c}==S0|M,'special hue assignment')
        return G-M
    G1=validate_matching('matching8',G,YA,YW,U[0],S[0],8);D1=deg(G1)
    require(max(D1.values())<=6,'degree after M8');need={v for v in V if D1[v]==6}
    G2=validate_matching('matching9',G1,need&A,need&W,U[1],S[1],9)
    require(max(deg(G2).values())<=5 and all(C[t]>=10 for t in G2),'five fresh hues')
    b0=sum(x>=2 for x in deg([t[1:] for t in X[1]]).values())
    return dict(b=b0,YW=len(YW),YA=len(YA),XW=len(need&W),XA=len(need&A),W7=len(W7),liftW6=len(blocked_W6),
                empty7=D[empty]==7,empty6_second=D[empty]==6 and empty in E[1],
                singles4=len(singleton)==4,reserve_non7=C[z]!=7,pure_W_meeting=len(X[0])==2 and bool(set(X[0][0])&set(X[0][1])))

def fixturecheck(F,O):
    require(len(F)==len(O) and len(set(r['id'] for r in F))==len(F),'fixture count/uniqueness')
    return [witness(r,o) for r,o in zip(F,O)]

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--plans',default='plans.jsonl');ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int);ap.add_argument('--fixtures');ap.add_argument('--witnesses');p=ap.parse_args()
    plans=stream(p.plans);plancheck(plans,p.start,p.stop)
    print(f'PASS {len(plans)} plans ({sum(r["special_rows"][0] is not None for r in plans)} one deferral)')
    if p.fixtures:
        F=stream(p.fixtures);O=stream(p.witnesses);R=fixturecheck(F,O)
        print(f'PASS {len(R)} literal 79-line 15-colourings ({len(R)*105} unique pair owners)')
        for key in R[0]:print(f'{key} {sorted(Counter(r[key] for r in R).items())}')
