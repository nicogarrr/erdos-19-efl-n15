from itertools import combinations, product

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

def forms():
    for k in range(4):
      for e in range(3):
        endpoints=tuple(range(2-e,2)); special=tuple(range(2,2+max(0,k+e-2)))
        right=tuple(v for v in range(2,7) if v not in special)
        for a in product(range(4),repeat=e):
         if tuple(sorted(a,reverse=True))!=a:continue
         for b in product(range(4),repeat=len(right)):
          if tuple(sorted(b,reverse=True))!=b or sum(a)+sum(b)!=k:continue
          if e+sum(x>0 for x in b)>5-k:continue
          x=[0]*7
          for v,y in zip(endpoints+right,a+b):x[v]=y
          yield k,e,tuple(x)

def solve(L,key):
    k,e,x=key
    special=set(range(2,2+max(0,k+e-2)));omit=set(range(2-e))|special
    C=[-1]*len(L); use=[0]*7; j=0
    for v in range(7):
        if v not in omit:
            for _ in range(x[v]+1):use[v]|=1<<j;j+=1
    for v in special:use[v]|=128
    assert j==min(7,5+k+e)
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
            if f==255:return False
            x=32*f.bit_count()+len(B[i]);
            if x>hi:hi=x;select=i;F=f
        av=255^F
        while av:
            bit=av&-av; av^=bit; C[select]=bit.bit_length()-1; flip(select,bit)
            if go(left-1):return True
            C[select]=-1;flip(select,bit)
        return False
    assert L[0]==3
    C[0]=7;flip(0,128)
    return ''.join(map(str,C)) if go(len(L)-1) else '-'

if __name__=='__main__':
 import sys
 fail_total=0
 for key in forms():
    k,e,x=key
    for p in range(7):
        n=fail=0
        for P,own in packings(p):
            if any(sum(T[j]>>v&1 for j in P)<a-1 for v,a in enumerate(x) if a>=2):continue
            L=[3]+[T[i] for i in P]+[a for i,a in enumerate(E) if i and not own>>i&1]
            C=solve(L,key); fail+=C=='-'; n+=1
            print(p,k,e,''.join(map(str,x)),sum(1<<i for i in P),C)
        print(p,k,e,''.join(map(str,x)),n,fail,file=sys.stderr);fail_total+=fail
 sys.exit(3 if fail_total else 0)
