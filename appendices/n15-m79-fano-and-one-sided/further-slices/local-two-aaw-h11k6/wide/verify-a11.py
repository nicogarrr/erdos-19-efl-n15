from itertools import combinations,permutations,groupby
from pathlib import Path
from collections import Counter
import gzip
F=['2222111','3221111','3311111']; P=list(combinations(range(7),2)); E=list(combinations(P,2)); files=Path('a11-candidates.tsv').read_text().splitlines(); geom=[]
for p in F:
 group=list(filter(lambda m:set(m[5:])=={5,6} and all(p[i]==p[m[i]] for i in range(7)),permutations(range(7))));remain={e for e in E if all(int(p[i])<=2+sum(i in t for t in e) for i in range(7))};orig=len(remain)
 while remain:
  e=min(remain); images={tuple(sorted(tuple(sorted(m[i] for i in x)) for x in e)) for m in group}; assert images<=remain;remain-=images
  geom.append((p,e,len(group)))
assert len(files)==len(geom)==61
for i,(line,(p,e,g)) in enumerate(zip(files,geom)):
 assert line==f'{i} {p} 0 '+ ' '.join(str(sum(1<<v for v in t)) for t in e)+f' {g}'

def domain(p):
 slots=tuple(a for a,n in enumerate(p) for _ in range(int(n))); out=set();guard=0
 # Enumerate partitions of the first nine slots by joining at their minimum available label; append exclusive reserve block.
 def rec(i,s,ban,col):
  nonlocal guard
  if i==9:
   if p=='2222111' and max(Counter(tuple(sorted(s[j:j+2])) for j in range(0,8,2)).values())>=3:guard+=1;return
   out.add(''.join(map(str,s+[len(col)]*2)));return
  a=slots[i]
  for c in range(min(7,len(col)+1)):
   if c in ban[a] or (c<len(col) and col[c]>=4):continue
   b=[*col] if c<len(col) else [*col,0];b[c]+=1;ban[a].add(c);rec(i+1,s+[c],ban,b);ban[a].remove(c)
 rec(0,[],[set() for _ in range(7)],[]);return slots,out,guard
D={p:domain(p) for p in F}; ng=n=0
with gzip.open('a11-guard-witnesses.tsv.gz','rt') as f:
 rows=groupby(f,key=lambda l:int(l.split(' ',1)[0]))
 for i,xx in rows:
  assert i==ng; p,e,_=geom[i];genuine=[t for t in P if t not in e]; slots,full,guard=D[p];got=set()
  for l in xx:
   index,s,C=l.rstrip('\n').split(' ');assert index==str(i) and len(C)==19 and set(C)<={'0','1','2','3','4','5','6','7'} and s not in got;got.add(s)
   seen=[set() for _ in range(7)]
   for a,h in zip(slots,s):seen[a].add(h)
   for (a,b),h in zip(genuine,C):assert h not in seen[a] and h not in seen[b];seen[a].add(h);seen[b].add(h)
  assert full==got;n+=len(got);ng+=1
assert (ng,n,sum(D[p][2] for p,_,_ in geom))==(61,439246,5880)
print('PASS 61 A orbits, 439246 guarded colour witnesses, 5880 excluded patterns by guard')
