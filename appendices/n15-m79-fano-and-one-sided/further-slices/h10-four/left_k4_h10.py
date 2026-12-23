from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter
from verify_one_sided import literal_domain,bits,proper,lines,print_orbit
import sys,json
V=range(7); POS=[(2,2,2,2,1,1,1),(3,2,2,1,1,1,1),(3,3,1,1,1,1,1),(4,2,1,1,1,1,1)]
E,T,OWN,LEVEL=literal_domain(7,list,3);TI={t:i for i,t in enumerate(T)}

def norm(G,p):return tuple(sorted(tuple(sorted(p[v] for v in g)) for g in G))

def templates(k):
  ps=[p for p in permutations(V) if tuple(k[v] for v in p)==k]
  gs=[(g,) for g in combinations(V,4)]
  gs += [tuple(sorted((a,b))) for a in combinations(V,3) for b in combinations(V,2)]
  gs += list(combinations_with_replacement(combinations(V,2),3))
  gs=[g for g in gs if all(Counter(v for a in g for v in a)[v]<=k[v] for v in V)]
  return {min(norm(G,p) for p in ps) for G in gs},ps

def masks(k,G):
  a=[0]*7; f=len(G)
  for i,g in enumerate(G):
    for v in g:a[v]|=1<<i
  for v in V:
    for _ in range(k[v]-a[v].bit_count()):a[v]|=1<<f;f+=1
  assert f==8
  return a

def search(L,a):
    vert=list(map(bits,L));deg=[sum(bool(x&y) for y in L) for x in L];C=[-1]*len(L)
    def go(todo):
      if not todo:return True
      sel=-1;best=1000;allow=0
      for i in todo:
        f=0
        for v in vert[i]:f|=a[v]
        s=(8-f.bit_count())*32-deg[i]
        if s<best:sel=i;best=s;allow=255^f
      rest=todo-{sel}
      while allow:
        b=allow&-allow;allow^=b;C[sel]=b.bit_length()-1
        for v in vert[sel]:a[v]^=b
        if go(rest):return True
        for v in vert[sel]:a[v]^=b
      C[sel]=-1;return False
    return C if go(set(range(len(L)))) else None

def main():
 for k in POS:
  Gs,perm=templates(k);print(k,'TEMPLATES',len(Gs),file=sys.stderr)
  for G in sorted(Gs):
   P=[p for p in perm if norm(G,p)==G]; a=masks(k,G);U=set()
   for l in LEVEL:
    for m in l:
     if all(k[v]<=2+sum(T[j]>>v&1 for j in bits(m)) for v in V if k[v]>2):U.add(m)
   O=0; fail=0
   while U:
    y=min(U);imgs,_=print_orbit(y,T,TI,P);U-=imgs; O+=1
    L=lines(y,0,T,E,OWN); C=search(L,a.copy())
    if C is None: fail+=1;print('FAIL',k,G,y,file=sys.stderr);continue
    for used,ban in zip(proper(L,C,7),a):assert not used&ban
    print(''.join(map(str,k)),'.'.join(''.join(map(str,g)) for g in G),y,len(imgs),''.join(map(str,C)))
   if fail:print('SUMMARY',k,G,O,fail,file=sys.stderr)
if __name__=='__main__':main()
