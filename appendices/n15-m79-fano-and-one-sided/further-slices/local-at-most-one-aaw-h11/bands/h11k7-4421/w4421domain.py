from itertools import combinations,permutations
from collections import Counter
V=range(8)
A=((0,1),(2,3),(4,5),(6,7))
B=(((0,3),(1,2),(4,7),(5,6)),((0,7),(1,2),(3,4),(5,6)))
P=list(permutations(V));E=list(combinations(V,2));T=list(combinations(V,3));TI={t:j for j,t in enumerate(T)};EI={t:j for j,t in enumerate(E)}
TE=[sum(1<<EI[e] for e in combinations(t,2)) for t in T]
def image(t,p):return tuple(sorted(p[x] for x in t))
def pure(init):
 def go(i,m,o,q):
  yield m,q
  if q<2:
   for j in range(i,len(T)):
    if not TE[j]&o:yield from go(j+1,m|(1<<j),o|TE[j],q+1)
 return go(0,0,init,0)
def bits(q):
 while q:
  b=q&-q;q^=b;yield b.bit_length()-1
def domain():
 for t,b in enumerate(B):
  G=[p for p in P if set(A)=={image(e,p) for e in A} and set(b)=={image(e,p) for e in b}]
  free=sorted(set(E)-set(A+b))
  for e0,f0 in combinations(free,2):
   if set(e0)&set(f0):continue
   for z0 in free:
    if z0 in (e0,f0):continue
    xx=(e0,f0,z0)
    def sig(g):return (*sorted(image(x,g) for x in xx[:2]),image(xx[2],g))
    if xx!=min(sig(g) for g in G):continue
    H=[g for g in G if sig(g)==xx];h=[(p,[1<<TI[image(s,p)] for s in T]) for p in H]
    m0=sum(1<<EI[e] for e in A+b+xx);e,f,z=[sum(1<<i for i in u) for u in xx]
    for pk,q in pure(m0):
     if q>2:continue
     orb=[(sum(M[i] for i in bits(pk)),p) for p,M in h];base=min(x for x,p in orb)
     if pk!=base:continue
     yield t,pk,q,8,e,f,z
     if q<=1:
      stab=[p for x,p in orb if x==pk]
      for contact in V:
       if contact==min(p[contact] for p in stab):
        yield t,pk,q,contact,e,f,z
if __name__=='__main__':
 D=list(domain());open('W4421.domain','w').writelines(f'{t} {p} {q} {c} {e} {f} {z}\n' for t,p,q,c,e,f,z in D);print(len(D),Counter((c<8,q) for t,p,q,c,e,f,z in D))
