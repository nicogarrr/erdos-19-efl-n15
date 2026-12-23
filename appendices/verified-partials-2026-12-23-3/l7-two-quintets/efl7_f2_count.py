#!/usr/bin/env python3
"""Seven long lines, exactly two quintets, five smaller triples/quads."""
from efl7count import get,iterpatterns
from collections import Counter
import sys
C=get(7); tally=Counter();total=0
with open(sys.argv[1],'w') as f:
 for c,a,sz,support in iterpatterns(C,7,maxline=5):
  if sz.count(5)!=2: continue
  tally[(tuple(sorted(sz)),support)]+=1; total+=1
  f.write('7 %d %s %s\n'%(len(c),' '.join(map(str,c)),' '.join(map(str,a))))
assert total==240337,total
for k,v in sorted(tally.items()):print(k,v)
print('TOTAL exact L7 F2',total)
