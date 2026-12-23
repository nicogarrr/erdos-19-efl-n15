from itertools import combinations,permutations
from collections import Counter

rows=(0,0,1,1,2,2,3,3,4,5)
S=range(10)
pairs=[(i,j) for i,j in combinations(S,2) if rows[i]!=rows[j]]
parts=set()
for x,y in combinations(pairs,2):
 if set(x)&set(y):continue
 used=set(x+y); blocks=[sum(1<<rows[i] for i in g) for g in (x,y)];blocks.extend(1<<rows[i] for i in S if i not in used);parts.add(tuple(sorted(blocks)))

def solve(lines,forbidden):
 avail=[127|128]*len(lines);adj=[];sol=[0]*len(lines)
 for i,l in enumerate(lines):
  for a in l:avail[i]&=~forbidden[a]
  adj.append(sum(1<<j for j,k in enumerate(lines) if i!=j and set(l).intersection(k)))
 def f(todo):
  if not todo:return True
  w=todo;i=-1;n=9
  while w:
   t=w&-w;w^=t;j=t.bit_length()-1;b=avail[j].bit_count()
   if not b:return False
   if b<n:i,n=j,b
   if b==1:break
  todo^=1<<i;c=avail[i]
  while c:
   b=c&-c;c^=b;w=adj[i]&todo;undo=[]
   while w:
    t=w&-w;w^=t;j=t.bit_length()-1
    if avail[j]&b:avail[j]^=b;undo.append(j)
   sol[i]=b
   if f(todo):return True
   for j in undo:avail[j]^=b
  return False
 if not f((1<<len(lines))-1):return False
 inc=[(a,c) for l,c in zip(lines,sol) for a in l]
 assert len(inc)==len(set(inc)) and all(c and not (c&forbidden[a]) for a,c in inc)
 return True

A=range(7); pure=set(combinations(A,3)); group=[(*x,*y,6) for x in permutations(range(4)) for y in permutations(range(4,6))]
packreps=[t for t in sorted(pure) if t==min(tuple(sorted(g[a] for a in t)) for g in group)]
for t in packreps:
 aut=[g for g in group if tuple(sorted(g[a] for a in t))==t]; tbl=[{m:sum(1<<g[a] for a in A if m>>a&1) for m in range(1,64)} for g in aut]
 reps=[b for b in sorted(parts) if b==min(tuple(sorted(m[x] for x in b)) for m in tbl)]
 lines=(t,)+tuple(e for e in combinations(A,2) if not set(e)<=set(t)); counts=Counter(); guarded=Counter()
 for b in reps:
  forbidden=[sum(1<<i for i,m in enumerate(b) if m>>a&1) for a in A]; assert len(b)==8
  eligible=0
  for i in range(8):
   forbidden[6]=1<<i
   eligible+=solve(lines,forbidden)
  counts[eligible]+=1
  if sum((m&48).bit_count() for m in b if m.bit_count()==2)<=1: guarded[eligible]+=1
 print(t,'templates',len(reps),'eligible colors',sorted(counts.items()),'guarded',sorted(guarded.items()),flush=True)
 assert min(guarded)>=7
print('A222211 / p=1: each template under the singleton fusion guard has at least 7 eligible reserve hues')
