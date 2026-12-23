from itertools import combinations, product
from random import Random
import json
W=set(range(7,15));P=list(combinations(sorted(W),2));r=Random(611432)

def controls():
    seen=set()
    for t0,t1 in combinations(list(combinations(range(1,7),2)),2):
      for c,d in [(7,7),(7,8),(7,9),(7,11),(7,14)]:
        e=[(*t0,c),(*t1,d)];kind='A' if set(t0)&set(t1) else 'W' if c==d else 'D';
        if kind=='A' and c==d:continue
        occ=tuple(sum(a in f for f in e) for a in range(7));tag=(kind,occ,c,d);passed=0
        for _ in range(25):
            used=set();h=[]
            for a,n in enumerate([4,3,2,2]):
                allowed=W-{f[2] for f in e if a in f[:2]}
                for k in range(n):
                    avail=[p for p in P if set(p)<=allowed and p not in used]
                    if not avail:break
                    p=r.choice(avail);h.append((a,*p));allowed-=set(p);used.add(p)
            if len(h)==11:
                ident=(*tag,passed);passed+=1
                if ident not in seen:
                    seen.add(ident);yield dict(id=f'c-{len(seen):04d}',type=kind,triple_exception_degree=occ[1],triples=sorted(e+h))
                if passed==2:break
if __name__=='__main__':
    for f in controls():print(json.dumps(f,separators=(',',':')))
