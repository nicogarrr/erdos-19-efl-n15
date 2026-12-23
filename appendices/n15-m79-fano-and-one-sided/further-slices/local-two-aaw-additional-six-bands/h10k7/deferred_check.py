from itertools import combinations
Q=[(0,1),(2,3),(4,5),(6,7)];P=[e for e in combinations(range(8),2) if e not in Q];M=[]
for t in combinations(range(len(P)),3):
    E=[P[i] for i in t]
    if len({v for e in E for v in e})!=6:continue
    poss=[sum(1<<i for i,q in enumerate(Q) if c not in q and any(c not in e and not set(e)&set(q) for e in E)) for c in range(8)]
    M.append((sum(1<<i for i in t),E,poss))
d=0;fails=0
for (a,Ta,pa),(b,Tb,pb) in combinations(M,2):
    if a&b:continue
    d+=1
    for c in range(8):
      hits=lambda x:x.bit_count()==1
      if not(hits(pa[c]) and hits(pb[c])):continue
      for z in range(8):
        if pa[c]!=pb[z] or pa[z]!=pb[c]:continue
        fails+=1;assert c==z and pa[c]==pb[c];i=(pa[c]&-pa[c]).bit_length()-1
        cq=next(q for q in Q if c in q);assert Q[i]!=cq;core=set(range(8))-set(cq)-set(Q[i]);u,v=[next(w for w in e if w!=c) for tt in [Ta,Tb] for e in tt if c in e];assert set([u,v])==set(Q[i]);assert all(set(e)<=core for e in [*Ta,*Tb] if c not in e)
print(f'PASS {len(M)} triples of marks; {d} edge-disjoint unordered row pairs; {fails} normalized-contact failures, all in the one residual orbit')
