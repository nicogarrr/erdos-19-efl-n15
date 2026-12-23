from itertools import combinations,permutations
P=list(combinations(range(7),2));i=0
for s in ('2222111','3221111','3311111'):
 sy=[pi for pi in permutations(range(7)) if set(pi[4:])=={4,5,6} and all(s[a]==s[b] for a,b in enumerate(pi))];done=set()
 for e in combinations(P,2):
  if e in done or any(int(s[a])>2+sum(a in x for x in e) for a in range(7)):continue
  done|={tuple(sorted(tuple(sorted(pi[v] for v in x)) for x in e)) for pi in sy};print(i,s,0,*[sum(1<<v for v in x) for x in e],len(sy));i+=1
