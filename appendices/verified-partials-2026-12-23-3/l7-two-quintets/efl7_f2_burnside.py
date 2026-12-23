#!/usr/bin/env python3
"""Independent private-vector orbit count using Burnside's lemma.
Shared-point collection representatives from exact canonical augmentation.
"""
from efl7count import get,stabilizer
from collections import Counter
import itertools
C=get(7); tally=Counter()
for c in C:
 d=[sum((s>>i)&1 for s in c) for i in range(7)]
 if max(d)>5: continue
 stable=list(stabilizer(c,7)); assert stable
 fixed=Counter()
 for pi in stable:
   cycles=[]; seen=set()
   for i in range(7):
    if i in seen:continue
    q=[];j=i
    while j not in seen:
      seen.add(j);q.append(j);j=pi[j]
    assert j==i and len({d[j] for j in q})==1
    cycles.append(q)
   for choices in itertools.product(*(tuple(s for s in (3,4,5) if s>=d[q[0]]) for q in cycles)):
    support=len(c)+sum(len(q)*(s-d[q[0]]) for q,s in zip(cycles,choices))
    Q=sum(len(q) for q,s in zip(cycles,choices) if s==5)
    if 11<=support<=15 and Q==2:fixed[(Q,support)]+=1
 for k,x in fixed.items():
  assert x%len(stable)==0
  tally[k]+=x//len(stable)
assert sum(tally.values())==240337
print('PASS Burnside private-vector orbit count:',sum(tally.values()))
for k,x in sorted(tally.items()):print(k,x)
