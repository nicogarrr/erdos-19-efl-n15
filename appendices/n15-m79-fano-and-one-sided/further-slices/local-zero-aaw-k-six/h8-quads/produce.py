#!/usr/bin/env python3
import json,sys
from itertools import combinations,permutations
from collections import Counter
from colour_util import A,W,V,ALL,residual
from palette_stage import stage
from k5q0_w import find,rr

def produce(r):
 T={tuple(t) for t in r['triples']};P={e for t in T for e in combinations(t,2)};F=ALL-P;L=T|F;H={t for t in T if t[0] in A and t[1] in W};X={t for t in T if set(t)<=W};Y={t for t in T if set(t)<=A};Z=list(range(2,7));G={e for e in F if e[0] in A and e[1] in W};D0=[sorted(t for t in H if t[0]==a) for a in (0,1)]
 if r['p']<=3:D=(*D0[0][:2],*D0[1][:2]);k=2
 else:
    a=next(a for a in (0,1) if any(a in t for t in Y));D=(*D0[1-a][:2],D0[a][0]);k=3
 M=H-set(D);La=sorted(t for t in L if set(t)<=A);Lw=sorted(X|({e for e in ALL if set(e)<=W}-{p for t in X for p in combinations(t,2)})); lock=None
 if r['p']==5:
    o=find(tuple(sorted((a-7,b-7) for _,a,b in M))); labels=o['labels'];sw={tuple(v+7 for v in e) for e in o['swaps']}; lock=({t:(7 if t in sw else rr(*(labels[v-7] for v in t))) for t in Lw},[(v+7,c) for v,c in o['reserves']]);
 B,R=stage(La,Lw,M,Z,lock,k);reserve={(a,v):c for a,v,c in R};ar={v:a for a,v,c in R};O=next(o for o in permutations(sorted(ar),len(D)) if all(v not in t[1:] for v,t in zip(o,D)));dummy=20;AUX={(dummy,v) for v in ar};Q=[[(21+i,v) for v in sorted(W-set(t[1:])-{o})] for i,(t,o) in enumerate(zip(D,O))]
 aux_col=residual(AUX|set(sum(Q,[])),5,0);p={aux_col[dummy,v]:a for v,a in ar.items()};Mats=[tuple((p[aux_col[j,v]],v) for j,v in rr) for rr in Q];rest=G-set(reserve)-set(x for m in Mats for x in m)
 C={t:B[t] for t in La+Lw if t in L};C.update({t:B[t[1:]] for t in M});C.update(reserve)
 for i,(t,m) in enumerate(zip(D,Mats)):C.update({v:8+i for v in (t,*m)})
 C.update(residual(rest,7-len(D),8+len(D)));assert set(C)==L
 return dict(id=r['id'],deferred=D,omits=O,reserves=R,aux=sorted(aux_col.items()),W=sorted((t,B[t]) for t in Lw),matchings=Mats,colours=sorted(C.items()))

if __name__=='__main__':
 for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
