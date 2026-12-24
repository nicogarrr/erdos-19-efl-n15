from collections import Counter
from itertools import combinations

F = ((0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5))
n, t = 23, 7
C = [[tuple(v+7*b for v in L) for b in range(3)] for L in F]
C[0].append((5,12,19))
C[1].append((1,21,22))
A = [set().union(*map(set,S)) for S in C]
K = [set(i for i,a in enumerate(A) if v in a) for v in range(n)]
closed = {tuple(sorted(p)) for S in C for L in S for p in combinations(L,2)}
assert len(closed) == 69
assert all(sum(map(len,S))==len(a) for a,S in zip(A,C))
assert Counter(map(len,K))=={4:4,3:17,1:2}
assert all(set(x)&set(y) for x,y in combinations(F,2))
assert all(tuple(sorted((u,v))) in closed or len(K[v])>=3 for u in (21,22) for v in range(n) if u!=v)
d = [max(0,t-2*len(p)) for p in K]
b = [max(0,n-len(a)-t) for a in A]
a = [set() for _ in range(t)]
for u in (21,22):
    for i in (0,2,3,4,5): a[i].add(u)
for u in range(21):
    if not d[u]:continue
    i=min((i for i in range(t) if u not in A[i] and len(a[i])<b[i]),key=lambda i:(len(a[i]),i))
    a[i].add(u)
assert all(len(x)<=j and not x&z for x,j,z in zip(a,b,A))
assert [sum(v in x for x in a) for v in range(n)] == d
print('flow',sum(d), 'capacities',b,'assignments',list(map(sorted,a)))

R=set(combinations(range(n),2))-closed
paired=[0]*n
reserved=[]
for i in range(t):
    target=sorted(v for v in a[i] if paired[v]<d[v]); seen=set(); M=[]
    for v in target:
        if v in seen:continue
        w=next(w for w in range(n) if w not in seen and w not in A[i] and tuple(sorted((v,w))) in R)
        p=tuple(sorted((v,w))); seen.update(p); R.remove(p); M.append(p)
        paired[v]+=1; paired[w]+=1
    assert len(seen)==2*len(M) and not seen&A[i] and set(target)<=seen
    reserved.append(M)
assert all(x>=y for x,y in zip(paired,d))
assert max(sum(v in p for p in R) for v in range(n))<=n-t-1
print('reserve',list(map(len,reserved)),'residual',len(R),'maxdeg',max(sum(v in p for p in R) for v in range(n)))
