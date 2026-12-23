#!/usr/bin/env python3
from collections import Counter
import json
import sys
from core import A,W,V,geo,require,deg

def stream(path):return [json.loads(line) for line in open(path)]

def witness(r,o):
    X,P,L,G=geo(r);require(r['id']==o['id'] and r['profile']==[4,4,1,0,0,0,0],'out of scope')
    c={tuple(t):h for t,h in o['colours']};require(len(c)==len(o['colours'])==79 and set(c)==L and all(type(h) is int and 0<=h<15 for h in c.values()),'literal 79 lines')
    seen=set()
    for t,h in c.items():
        for a in t:require((a,h) not in seen,'point hue collision');seen.add((a,h))
    E=list(map(tuple,o['exceptions']));D=[list(map(tuple,rs)) for rs in o['lifts']];require(sorted(E)==X[2] and len(D)==2 and all(len(rs)==2 and {t[0] for t in rs}=={0,1} for rs in D),'special scope')
    dd={t for rs in D for t in rs};require(len(dd)==4 and dd<=set(X[1]),'two distinct lifts per hue')
    R={tuple(t):h for t,h in o['reserves']};require(len(o['reserves'])==len(R)==4 and set(R)<=G and {e[0] for e in R}=={3,4,5,6} and len({e[1] for e in R})==4,'reserve geometry');require(all(c[t]==h<8 and t[1] not in {e[2] for e in E} for t,h in R.items()),'reserve hue/crossing')
    Wp=tuple(o['labels']);require(sorted(Wp)==list(range(8)),'W labels')
    def fac(t):
        a,b=[Wp[v-7] for v in t]
        return min(a,b) if 7 in (a,b) else 4*(a+b)%7
    W0={t:fac(t) for t in __import__('itertools').combinations(sorted(W),2) if not any(set(t)<=set(f) for f in X[0]) and not any(t==u[1:] for u in dd)}
    W0.update({t:c[t] for t in X[0]});wcells=[(v,h) for t,h in W0.items() for v in t];require(len(wcells)==len(set(wcells)),'W palette conflicts')
    marks=set(X[1])-dd;require(all(c[t]==W0[t[1:]] for t in marks) and all(c[t]==W0[t] for t in L if set(t)<=W),'actual W palette')
    require(all((t[1],h) not in wcells for t,h in R.items()),'reserve not free W');require(max(Counter(c[t] for t in marks|set(R)).values())<=4,'A hue capacity')
    H=set(G)
    for i in (0,1):
        M=set(map(tuple,o[f'matching{8+i}']));S={E[i],*D[i]};need={3,4,5,6}-set(E[i]);require(need<={t[0] for t in M} and M<=H and not M&set(R) and set(deg(M).values())<={1},'special crossing matching');require(not (set(deg(M))&set().union(*map(set,S))) and {t for t,h in c.items() if h==8+i}==S|M,'special lines assignment');H-=M
    H-=set(R);require(max(deg(H).values())<=5 and all(c[t]>=10 for t in H),'five fresh residual colours');return o['forced_cross_contact']

if __name__=='__main__':
    F,O=map(stream,sys.argv[1:]);require(len(F)==len(O) and F,'fixture count');X=[witness(r,o) for r,o in zip(F,O)];print(f'PASS {len(X)} literal 79-line 15-colourings, {sum(X)} forced cross-contact deferral controls')
