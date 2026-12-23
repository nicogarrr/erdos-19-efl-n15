from itertools import combinations,permutations
from collections import Counter
P=list(combinations(range(8),2));I={x:i for i,x in enumerate(P)}
X0=(I[0,1],I[2,3]);Y0=(*X0,I[4,5]);A=[];seen=set()
for L in permutations(range(8)):
 if L[0]:continue
 hue={};row=tuple(hue.setdefault(L[u]^L[v],len(hue)) for u,v in P)
 if row in seen:continue
 seen.add(row);A.append(row)
assert len(A)==30

def match(es):return len(set().union(*(set(P[e]) for e in es)))==2*len(es)

def G(es):return sum(1<<i for i,t in enumerate(A) if len({t[e] for e in es})==len(es))
D=[x for x in combinations(range(28),2) if match(x)];T=[x for x in combinations(range(28),3) if match(x)];n=0;neg=[]
for x in T:
 if set(x)&set(Y0):continue
 n+=1
 if G(x)&G(Y0)==0:neg.append(x)
print('331 double triple rows',n,len(neg),[[P[i] for i in x] for x in neg[:4]])
assert n==302 and not neg
J=[x for x in D if not set(x)&set(X0)];J=[X0]+J;N=len(J);F=[G(x) for x in J]; S=[sum(1<<j for j in x) for x in J]; mask=[]
for x in J:mask.append([sum(1<<i for i,t in enumerate(A) if frozenset(t[e] for e in x)==frozenset(t[e] for e in y)) for y in J]);
neg=[];tot=0;sizes=Counter()
for i in range(1,N):
 for j in range(i+1,N):
  if S[i]&S[j]:continue
  good=F[0]&F[i]&F[j]&~(mask[0][i]&mask[0][j]);mb0=mask[0][i];mb1=mask[0][j];mb2=mask[i][j];s=S[i]|S[j]
  for k in range(j+1,N):
   if s&S[k]:continue
   g=good&F[k]&~(mb0&mask[0][k])&~(mb1&mask[0][k])&~(mb2&mask[i][k]);tot+=1;sizes[g.bit_count()]+=1
   if not g and len(neg)<10:neg.append([J[x] for x in (i,j,k)])
print('2222 four doubles',tot,'counts',sorted(sizes.items()),'first misses',[[[P[e] for e in x] for x in y] for y in neg])

assert tot==601114 and not neg and min(sizes)==6
