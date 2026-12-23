#!/usr/bin/env python3
"""Independent literal checking of planning windows and whole 79-line controls."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import argparse
import json
from core import A,W,V,geo,deg,require

def stream(path): return tuple(map(json.loads,Path(path).read_text().splitlines()))

def all_hall(G,S,side,ban):
    for n in range(1,len(S)+1):
        for R in map(set,combinations(sorted(S),n)):
            N={e[1-side] for e in G if e[side] in R and not (set(e)&ban)}
            require(len(N)>=len(R),f'Hall {side}, {sorted(R)}, {sorted(N)}')

def witness(r,o):
    X,P,L,G=geo(r)
    Z=set(map(tuple,o['reserve'])); E=list(map(tuple,o['exceptions']));d=[[tuple(t) for t in l] for l in o['lifts']]
    pr=r['profile'];empty={a for a in A if pr[a]==0}
    require(r['id']==o['id'] and sorted(E)==X[2] and len(d)==2 and len(d[1])==1 and 1<=len(d[0])<=2,'stage meta')
    require(len(Z)==4 and Z<=G and {a for a,w in Z}==empty and len({w for a,w in Z})==4 and all(w not in t for _,w in Z for t in E),'reserve validity')
    marks=set(X[1]); S=[]
    for e,ts in zip(E,d):
        require(all(t in marks and not (set(t)&set(e)) and pr[t[0]]>=2 for t in ts),'special lift')
        require(len(set().union(*map(set,ts)))==3*len(ts),'special lifts overlap')
        marks-=set(ts); S.append({e,*ts})
    require(pr==[3,3,3,0,0,0,0] and len(d[0])==2 and len(d[1])==1,'333 2+1 branch')
    s=[sum(t[0]==a for t in marks) for a in range(3)]
    if sorted(s)==[1,2,3]:
        t=s.index(3);d0=s.index(2);F0=[t0[:2] for t0 in E]
        require(all(t in e for e in F0) or (not set(F0[0])&set(F0[1]) and tuple(sorted((t,d0))) in F0),'A restricted 321 scope')
    else:require(s==[2,2,2],'222 ordinary profile')
    U=[set().union(*map(set,g)) for g in S]
    C={tuple(e):c for e,c in o['colours']}
    require(len(o['colours'])==len(C)==79 and set(C)==L and all(type(c) is int and 0<=c<15 for c in C.values()),'complete lines and palette')
    seen=set()
    for line,c in C.items():
        for v in line:
            require((v,c) not in seen,'point/hue incidence collision');seen.add((v,c))
    metadata=o['W']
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
    seenW=set()
    for t,c in wp.items():
        for w in t:
            require((w,c) not in seenW,'virtual W incidence clash');seenW.add((w,c))
    rr=list(map(tuple,o['reserve']))
    require(all(C[z]==c and C[z]<8 and (z[1],C[z]) not in seenW for z,c in zip(rr,o['reserve_hues'])),'reserved hue free on full W skeleton')
    M0=Counter(t[0] for t in marks);S0=Counter(C[t] for t in marks|Z);require(max(S0.values())<=4,'ordinary hue size')
    HC=Counter(C[t] for t in Z);require(len(HC)>=2 and (r['q']>=2 or HC[7]==3 and S0[7]==3),'reserve hue guard')
    require(all(C[t]<8 for t in L if set(t)<=A),'A palette')
    low={w for w in W if sum(w in t for t in X[1])<2};D0=deg(G)
    target=max(0,sum(D0[w]>=6 for w in W)-3)
    require(sum(w in low and D0[w]==6 and any(w in t for t in X[1]) for _,w in Z)>=target,'reserve did not reduce low W')
    G=G-Z;D=deg(G);require(sum(D[w]>=6 for w in W)<=3,'W cap after reserves')
    W7={w for w in W if D[w]==7};blocked_W6={w for t in d[1] for w in t if w in W and D[w]==6};YW=W7|blocked_W6
    singleton={a for a in A if r['profile'][a]==1 and all(a not in e for e in E)}
    YA={u for u in empty if D[u]==7 or (D[u]==6 and u in E[1])}
    lists={a:{w for b,w in G if b==a and w not in U[0]} for a in YA}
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
                empty7=sum(D[a]==7 for a in empty),empty6_second=sum(D[a]==6 and a in E[1] for a in empty),
                singles3=len(singleton)==3,one_def=not d[1],target_low=target,p3=r["p"]==3,q3=r["q"]==3,three_def=len(d[0])==2,A_one_neighbor=sum(len(v)==1 for v in lists.values()))

def fixturecheck(F,O):
    require(len(F)==len(O) and len(set(r['id'] for r in F))==len(F),'fixture count/uniqueness')
    return [witness(r,o) for r,o in zip(F,O)]

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--fixtures',default='fixtures.jsonl');ap.add_argument('--witnesses',default='witnesses.jsonl');p=ap.parse_args()
    F=stream(p.fixtures);O=stream(p.witnesses);R=fixturecheck(F,O)
    print(f'PASS {len(R)} literal 79-line 15-colourings ({len(R)*105} unique pair owners)')
    for key in R[0]:print(f'{key} {sorted(Counter(r[key] for r in R).items())}')
