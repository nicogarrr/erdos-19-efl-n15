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
  if q<4:
   for j in range(i,len(T)):
    if not TE[j]&o:yield from go(j+1,m|(1<<j),o|TE[j],q+1)
 return go(0,0,init,0)
def bits(q):
 while q:
  b=q&-q;q^=b;yield b.bit_length()-1
def domain():
 for t,b in enumerate(B):
  G=[p for p in P if set(A)=={image(e,p) for e in A} and set(b)=={image(e,p) for e in b}]
  g=[(p,[1<<TI[image(s,p)] for s in T]) for p in G];m0=sum(1<<EI[e] for e in A+b)
  for pk,q in pure(m0):
   orb=[(sum(M[i] for i in bits(pk)),p) for p,M in g];base=min(x for x,p in orb)
   if pk!=base:continue
   if q<=3:yield t,pk,q,8
   if q<=4:
    stab=[p for x,p in orb if x==pk]
    for contact in V:
     if contact==min(p[contact] for p in stab):yield t,pk,q,contact
if __name__=='__main__':
 D=list(domain());open('W440.domain','w').writelines(f'{t} {p} {q} {c}\n' for t,p,q,c in D);print(len(D),Counter((t,q,c<8) for t,p,q,c in D))
