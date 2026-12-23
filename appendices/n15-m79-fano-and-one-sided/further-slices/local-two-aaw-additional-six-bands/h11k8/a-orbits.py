from itertools import combinations,permutations
for s in ('3221111','3222111'):
 sy=[p for p in permutations(range(7)) if p[0]==0 and all(s[i]==s[x] for i,x in enumerate(p)) and p[3]==3];seen=set();E=range(3,7) if s=='3222111' else [0,3,4,5,6];i=0
 for e in combinations(list(combinations(E,2)),2):
    if e in seen or (s=='3221111' and not any(0 in x for x in e)) or (s=='3222111' and sum(3 in x for x in e)>1):continue
    seen|={tuple(sorted(tuple(sorted(p[j] for j in x)) for x in e)) for p in sy};print(i,s,0,*[sum(1<<v for v in x) for x in e],9 if s=='3222111' else 0,len(sy));i+=1
