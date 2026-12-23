#!/usr/bin/env python3
from itertools import permutations,combinations
import json
from collections import Counter
P=tuple(combinations(range(8),2))
def must(ok,s):
    if not ok:raise ValueError(s)
def matching(E):return len(set(sum(E,())))==2*len(E)
U=set()
for L in combinations(P,5):
    if any(d>2 for d in Counter(sum(L,())).values()):continue
    if any(matching(S) and matching(tuple(t for t in L if t not in S)) for S in combinations(L,2)):U.add(L)
assert len(U)==36540
n=0
for z in map(json.loads,open('k5q0_w.jsonl')):
    E=tuple(map(tuple,z['marked'])); orb={tuple(sorted(tuple(sorted((g[a],g[b]))) for a,b in E)) for g in permutations(range(8))};must(orb<=U,'disjoint W orbits');U-=orb;n+=1;
    L=z['labels'];must(sorted(L)==list(range(8)),'factor labels');B={e:next(c for c in range(7) if (7 in (L[e[0]],L[e[1]]) and c==min(L[e[0]],L[e[1]])) or (7 not in (L[e[0]],L[e[1]]) and (L[e[0]]+L[e[1]]-2*c)%7==0)) for e in P};S=tuple(map(tuple,z['swaps']));must(len(S)==3 and matching(S) and set(S)<=set(P)-set(E),'three unmarked edges to swap');
    for t in S:B[t]=7
    W={(v,c) for t,c in B.items() for v in t};must(len(W)==56,'proper recoloured K8');M={B[t] for t in E};must(len(M)==5,'rainbow marks');R=z['reserves'];c=Counter(j for v,j in R);must(len(R)==len({v for v,j in R})==5 and all((v,j) not in W for v,j in R),'distinct W reserve points with absence');must(set(c)|M==set(range(8)) and sorted(c.values())==[1,1,1,2] and len(M&set(c))==1 and all(j not in M for j,n0 in c.items() if n0==2),'one reserve self-fusion and one lift-reserve fusion');
must(not U and n==6,'complete six-orbit parity guard');print('Parity W PASS: 36,540 labelled sets, six disjoint orbits and all literal reserves')
