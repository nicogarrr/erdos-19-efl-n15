from itertools import combinations,permutations,combinations_with_replacement

E=[sum(1<<i for i in s) for s in combinations(range(7),2)]
T=[sum(1<<i for i in s) for s in combinations(range(7),3) if not {0,1}<=set(s)]
OWN=[sum(1<<i for i,e in enumerate(E) if t&e==e) for t in T]

def packings(k,j=0,owned=0,state=()):
    if not k:
        yield state,owned
        return
    for i in range(j,len(T)-k+1):
        if not (OWN[i]&owned):
            yield from packings(k-1,i+1,owned|OWN[i],state+(i,))

def solve(L,loads,merges,pair):
    C=[-1]*len(L);use=[0]*7;j=len(merges)
    for v in range(7):
        times=loads[v]
        for k,M in enumerate(merges):
            if v in M:use[v]|=1<<k;times-=1
        assert times>=0
        for _ in range(times):use[v]|=1<<j;j+=1
    assert j==7
    V=[tuple(i for i in range(7) if b>>i&1) for b in L]
    B=[tuple(j for j,e in enumerate(L) if j!=i and b&e) for i,b in enumerate(L)]
    def flip(i,bit):
        for v in V[i]:use[v]^=bit
    def go(left):
        if not left:return True
        select=-1; hi=-1; F=0
        for i,c in enumerate(C):
            if c>=0:continue
            f=0
            for v in V[i]:f|=use[v]
            if (f&255)==255:return False
            x=32*f.bit_count()+len(B[i]);
            if x>hi:hi=x;select=i;F=f
        av=255&~F
        while av:
            bit=av&-av; av^=bit; C[select]=bit.bit_length()-1; flip(select,bit)
            if go(left-1):return True
            C[select]=-1;flip(select,bit)
        return False
    assert L[0]==3
    C[0]=8;flip(0,256)
    if pair:
        i=L.index(pair);C[i]=8;flip(i,256)
    return ''.join(map(str,C)) if go(len(L)-1-bool(pair)) else '-'

if __name__=='__main__':
 import sys
 ends=(0,1);rest=(2,3,4,5,6);seed=(3,2,1,1,1,1,1)
 for loads in sorted({tuple(sorted(v[:2],reverse=True)+sorted(v[2:],reverse=True)) for v in permutations(seed)}):
  root=loads.index(3)
  props=[a+b for a in permutations(ends) for b in permutations(rest) if all(loads[v]==loads[(a+b)[v]] for v in range(7))]
  pairs=list(combinations(range(7),2));groups=set()
  for G in combinations_with_replacement(pairs,3):
    if any(sum(v in P for P in G)>loads[v] for v in range(7)):continue
    groups.add(min(tuple(sorted(tuple(sorted((p[x],p[y]))) for x,y in G)) for p in props))
  for G in sorted(groups):
   n=f=0
   for P,own in packings(2):
    if any(T[j]>>root&1 for j in P):continue
    L=[3]+[T[i] for i in P]+[a for i,a in enumerate(E) if i and not own>>i&1]
    opts=[0] if root in (0,1) else [(1<<root)|(1<<v) for v in range(2,7) if v!=root]
    C='-'
    for pair in opts:
      C=solve(L,loads,G,pair)
      if C!='-':break
    f+=C=='-';n+=1
    print(''.join(map(str,loads)),*sum(G,()),sum(1<<i for i in P),pair,C)
   print(''.join(map(str,loads)),*sum(G,()),n,f,file=sys.stderr)
