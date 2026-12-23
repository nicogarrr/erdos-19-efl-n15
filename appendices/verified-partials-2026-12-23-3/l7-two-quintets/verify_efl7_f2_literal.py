#!/usr/bin/env python3
"""Independent verifier for each geometry and literal line colouring emitted by efl7greedy.
No dependency on the solver and no re-use of its data structures.
"""
import sys,itertools,collections,hashlib
expected=240337
PAIR=list(itertools.combinations(range(15),2))
PBIT={p:1<<i for i,p in enumerate(PAIR)}
ALL=(1<<105)-1
cnt=0; strata=collections.Counter(); h=hashlib.sha256()
with open(sys.argv[1]) as f,open(sys.argv[2]) as g:
  for inp,out in itertools.zip_longest(f,g):
    assert inp is not None and out is not None
    h.update(out.encode())
    n,k,*v=map(int,inp.split()); assert n==7 and len(v)==k+n
    C=v[:k]; a=v[k:]; assert all(s.bit_count()>=2 and 0<s<128 for s in C)
    assert all((s&t).bit_count()<=1 for s,t in itertools.combinations(C,2))
    assert len(set(C))==k
    assert min(a)>=0
    S=C[:]
    for i,ai in enumerate(a):S += [1<<i]*ai
    assert 11<=len(S)<=15
    L=[tuple(j for j,s in enumerate(S) if s>>i&1) for i in range(7)]
    sz=tuple(sorted(map(len,L))); assert min(sz)>=3 and max(sz)==5 and sz.count(5)==2
    used=0
    for line in L:
      for p in itertools.combinations(line,2):
        b=PBIT[p]; assert not used&b; used|=b
    L.extend(pair for i,pair in enumerate(PAIR) if not used>>i&1)
    cols=list(map(int,out.split())); assert len(cols)==len(L)
    bits=[0]*15; own=0
    for line,c in zip(L,cols):
      assert 0<=c<15; hue=1<<c
      for p in line:
        assert not bits[p]&hue
        bits[p]|=hue
      for p in itertools.combinations(line,2):
        b=PBIT[p]; assert not own&b; own|=b
    assert own==ALL
    cnt+=1; strata[(sz,len(S))]+=1
assert cnt==expected, cnt
print('PASS',cnt,'all literal colourings of full linear spaces, 105 pairs per witness')
print('pairs checked',cnt*105)
for key,N in sorted(strata.items()):print(key,N)
print('literal witness stream SHA256',h.hexdigest())
