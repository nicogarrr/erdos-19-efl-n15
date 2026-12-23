import itertools,json,pathlib,collections
P=pathlib.Path('.worktmp/erdos19-intersecting-a/h10')
V=range(7)
bits=lambda seq: sum(1<<v for v in seq)
E=[bits(x) for x in itertools.combinations(V,2)]
T=[bits(x) for x in itertools.combinations(V,3)]
Q=[(a,b) for a,b in itertools.combinations(E,2) if (a&b).bit_count()==1]
rows=list(map(json.loads,(P/'orbits.jsonl').read_text().splitlines())); assert len(rows)==120
tsv=[list(map(int,l.split())) for l in (P/'orbits.tsv').read_text().splitlines()]
domain=collections.Counter(); covered=set()
def admissible(B,q,profile):
 owned={e for b in B for e in E if e&b==e}
 if len(owned)!=3*len(B) or any(x in owned for x in q):return False
 exc=q
 return all(profile[v]<=2+sum(b>>v&1 for b in B)+sum(x>>v&1 for x in exc) for v in V)
for i,r in enumerate(rows):
 p=tuple(r['profile']);assert [(2,2,2,1,1,1,1),(3,2,1,1,1,1,1),(4,1,1,1,1,1,1)][r['profile_id']]==p;B=tuple(map(bits,r['B']));q=tuple(map(bits,r['Q']))
 assert r['p']==len(B) and tsv[i]==[i,r['profile_id'],len(B),int(r['kind']=='T'),r['orbit_size'],*B,*q]
 assert admissible(B,q,p)
 assert (r['kind']=='T')==all(p[v]<=2+sum(b>>v&1 for b in B) for v in V)
 images=set()
 for perm in itertools.permutations(V):
  if any(p[v]!=p[perm[v]] for v in V):continue
  act=lambda x:sum(1<<perm[v] for v in V if x>>v&1)
  images.add((p,tuple(sorted(map(act,B))),tuple(sorted(map(act,q)))))
 assert len(images)==r['orbit_size'] and covered.isdisjoint(images)
 covered.update(images)
for pr in [(2,2,2,1,1,1,1),(3,2,1,1,1,1,1),(4,1,1,1,1,1,1)]:
 for n in range(2):
  for B in itertools.combinations(T,n):
   for q in Q:
    if admissible(B,q,pr):
     key=(pr,tuple(sorted(B)),tuple(sorted(q)))
     assert key in covered
     covered.remove(key)
     domain[pr,n]+=1
assert not covered
print('PASS independent bitmask orbit check 120 representatives; TSV=JSON; exact labeled',sum(domain.values()),dict(domain))
