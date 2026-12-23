from itertools import combinations,combinations_with_replacement
from collections import Counter
import sys

def cycles(v,m=4):
    if v==0:yield ()
    for k in range(m,v+1,2):
        for r in cycles(v-k,k):yield (k,)+r

def templates(f):
    # A path is (order, first edge colour); isolated vertices use colour 0.
    n=13-f
    if not f:
        paths=[((x,0),) for x in range(1,n+1,2)]
    else:
        paths=[((a,0),(b,0)) for a,b in combinations_with_replacement(range(1,n,2),2) if a+b<=n]
        paths += [((a,0),(b,1)) for a in range(2,n,2) for b in range(2,n,2) if a+b<=n]
    for p in paths:
        for c in cycles(n-sum(x[0] for x in p)):yield p,c

def make(f,paths,cycs):
    j=2+f; lines=[(0,1,2)] if f else []
    for size,start in paths:
        for i in range(size-1):lines.append(((i+start)%2,j+i,j+i+1))
        j+=size
    for size in cycs:
        for i in range(size):lines.append((i%2,*sorted((j+i,j+(i+1)%size))))
        j+=size
    assert j==15 and len(lines)==12-f
    return lines

def count_lines(lines):return Counter(u for t in lines for u in t)
def mask(t):return sum(1<<v for v in t)

for f in (0,1):
    hist=Counter()
    for i,(P,C) in enumerate(templates(f)):
        base=make(f,P,C);d=count_lines(base)
        forbidden={e for t in base for e in combinations(t,2)}
        leaves=[(t,set(combinations(t,2))) for t in combinations(range(2,15),3) if not forbidden.intersection(combinations(t,2))]
        for L in combinations(leaves,1+f):
            if f and not L[0][1].isdisjoint(L[1][1]):continue
            x=tuple(a for a,b in L); degree=d+count_lines(x)
            if len(degree)!=15 or max(degree.values())!=6:continue
            hist[i]+=1
            print(f,i,*(mask(t) for t in base+list(x)))
        print(f,i,P,C,hist[i],file=sys.stderr)
    print('SUMMARY',f,len(hist),sum(hist.values()),file=sys.stderr)
