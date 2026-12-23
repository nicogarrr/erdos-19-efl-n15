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

def literal(r,w):
 H,X,Y,F=analyze(r);L=H|X|Y|F;C={tuple(t):c for t,c in w['colours']}; D=canon(w['deferred']);d=len(D);Z=canon(w['reserves']);R={(a,v):c for a,v,c in Z}; O=w['omits'];
 require(r['id']==w['id'] and r['h']==8 and r['k']==6 and r['profile']==[4,4,0,0,0,0,0],'given cut 44');require(len(D)==len(set(D))==(4 if r['p']<=3 else 3) and set(D)<=H,'deferrals');M=H-set(D);rrow=Counter(t[0] for t in M);require(sorted(rrow.values())==([2,2] if d==4 else [2,3]),'ordinary row counts');require(all(n<=2+sum(a in t for t in Y) for a,n in rrow.items()),'ordinary A guard');
 cp=[(v,c) for t,c in C.items() for v in t];require(len(C)==len(w['colours'])==len(L)==79 and set(C)==L and len(cp)==len(set(cp)) and all(type(c) is int and 0<=c<15 for c in C.values()),'proper literal 15-colouring');
 B={tuple(t):c for t,c in w['W']}; LW=X|({e for e in P if set(e)<=W}-{e for t in X for e in combinations(t,2)});ins=[(v,c) for t,c in B.items() for v in t];require(len(B)==len(w['W']) and set(B)==LW and len(ins)==len(set(ins)) and all(type(c) is int and 0<=c<8 for c in B.values()),'temporary W palette');require(all(C[t]==B[t[1:]] for t in M) and all(C[t]==B[t] for t in L if set(t)<=W) and all(C[t]<8 for t in L if set(t)<=A),'ordinary alignment');
 G={e for e in F if e[0] in A and e[1] in W};require(G=={(a,v) for a in range(2,7) for v in W},'crossing K5,8');ar={v:a for a,v,c in Z};require(set(R)<=G and len(Z)==len(ar)==5 and sorted(a for a,v,c in Z)==list(range(2,7)) and all((v,c) not in ins and C[a,v]==c and c<8 for a,v,c in Z),'genuine reserves');
 cm={C[t] for t in M};cR=Counter(c for a,v,c in Z);require(len(cm)==len(M),'rainbow retained marks');
 if r['p']==5:require(sorted(cR.values())==[1,1,1,2] and len(cm&set(cR))==1 and all(c not in cm for c,n in cR.items() if n==2),'parity palette assignments')
 else:require(len(cR)==5 and len(cm&set(cR))==5-len(set(range(8))-cm),'low pinned reserve assignments')
 require(len(O)==len(set(O))==d and set(O)<=set(ar) and all(o not in t[1:] for o,t in zip(O,D)),'distinct reserved omissions stay allowed');
 aux={tuple(t):c for t,c in w['aux']};wanted={(20,v) for v in ar}|{(21+i,v) for i,t in enumerate(D) for v in W-set(t[1:])-{O[i]}}; pairs=[(v,c) for e,c in aux.items() for v in e];require(len(aux)==len(w['aux']) and set(aux)==wanted and len(pairs)==len(set(pairs)) and all(type(c) is int and 0<=c<5 for c in aux.values()),'proper incidence graph 5-colouring');rename={aux[20,v]:a for v,a in ar.items()};require(len(rename)==5 and len(w['matchings'])==d,'dummy time renaming');G-=set(R)
 for i,(t,mm) in enumerate(zip(D,w['matchings'])):
    m=set(canon(mm));m0={(rename[aux[21+i,v]],v) for v in W-set(t[1:])-{O[i]}};
    require(m==m0 and len(m)==len(mm)==5 and m<=G and {line for line,c in C.items() if c==8+i}==m|{t},'special matching and complete lift');G-=m
 require(max(Counter(v for t in G for v in t).values())<=7-d and all(C[t]>=8+d for t in G),'remaining bipartite and fresh palette');return d

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,default=30);a=p.parse_args();S=Counter()
 for i,(r,w) in enumerate(zip_longest(stream(a.fixtures),stream(a.witnesses)),a.start):
    require(r is not None and w is not None and r['id']==i,'fixture window');S[literal(r,w)]+=1
 require(sum(S.values())==a.stop-a.start,'fixture count');print('PASS',sum(S.values()),'literal 79-line witnesses, number of special matchings',dict(sorted(S.items())))
