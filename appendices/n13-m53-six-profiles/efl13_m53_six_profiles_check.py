#!/usr/bin/env python3
"""Second exact generation by cell capacities, separate literal m53 checker.

No per-vertex mask iteration, no coloring search, no external input beyond receipt.
"""
from collections import Counter,defaultdict
from itertools import combinations,groupby,permutations,product
from pathlib import Path
import sys

N=13; M=53; ALL=(1<<N)-1
EXPECT={(5,4,4,3,3,3):2726,(6,4,3,3,3):215,(5,5,4,3):24,(4,4,4,4,4):18,(6,5,3):8,(7,4):2}

def decoder(key): return tuple(ord(x)-48 for x in key)
def encoder(sig): return ''.join(chr(48+x) for x in sig)

def maps(profile):
    cells=[tuple(a for a,_ in G) for _,G in groupby(enumerate(profile),key=lambda kv:kv[1])]
    result=[]
    for groups in product(*(list(permutations(c)) for c in cells)):
        p=sum(groups,()); f=[]
        for m in range(1<<len(profile)):
            f.append(sum(1<<p[j] for j in range(len(p)) if m&(1<<j)))
        result.append(tuple(f))
    return result

def cell_add(sig,size,len_old):
    # Cell 0 contributes any number of otherwise unused points. A nonzero
    # cell can contribute one point, and chosen cell masks must be disjoint
    # so an old line cannot meet the new line in two points.
    cap=Counter(sig); cells=sorted(set(cap)-{0}); used=[]; new=1<<len_old
    def visit(i,left,seen):
        if left<0:return
        if i==len(cells):
            if left>cap[0]:return
            out=Counter(cap); out[0]-=left; out[new]+=left
            for S in used:out[S]-=1;out[S|new]+=1
            z=tuple(sorted(out.elements())); assert len(z)==N
            yield z
            return
        yield from visit(i+1,left,seen)
        if left and not seen&cells[i]:
            used.append(cells[i]);yield from visit(i+1,left-1,seen|cells[i]);used.pop()
    yield from visit(0,size,0)

def regen(profile,prefix_sets):
    prev={(0,)*N}
    for k,size in enumerate(profile,1):
        F=maps(profile[:k]); next_set=set()
        for sig in prev:
            for z in cell_add(sig,size,k-1):
                next_set.add(min(tuple(sorted(f[s] for s in z)) for f in F))
        assert {encoder(x) for x in next_set}==prefix_sets[k],(profile,k,len(next_set),len(prefix_sets[k]))
        prev=next_set
    return {encoder(a) for a in prev}

def points(m):
    while m:
        b=m&-m; yield b.bit_length()-1; m^=b

def literal(profile,key,L,C):
    assert len(L)==len(C)==M and len(set(L))==M
    assert all(0<a<=ALL and a.bit_count()>=2 for a in L)
    assert all(0<=c<N for c in C)
    p=decoder(key); k=len(profile)
    assert len(p)==N and all(0<=x<1<<k for x in p)
    expected=[sum(1<<i for i,q in enumerate(p) if q>>t&1) for t in range(k)]
    assert L[:k]==expected and tuple(a.bit_count() for a in expected)==profile
    expected_pairs=[]
    for u,v in combinations(range(N),2):
        if not any(E&(1<<u) and E&(1<<v) for E in expected): expected_pairs.append((1<<u)|(1<<v))
    assert L[k:]==expected_pairs
    allocation=[set() for _ in range(N)]; paircover=Counter()
    for E,c in zip(L,C):
        v=list(points(E))
        for j in v:
            assert c not in allocation[j]
            allocation[j].add(c)
        paircover.update(combinations(v,2))
    assert paircover==Counter(combinations(range(N),2))
    # Compute KPS 12-core for information only; no record can be omitted.
    deg=[len(s) for s in allocation]; live=list(L)
    while True:
        drop={E for E in live if sum(deg[i]-1 for i in points(E))<12}
        if not drop:return True
        if any(E.bit_count()>2 for E in drop):return False
        live=[E for E in live if E not in drop]
        for E in drop:
            for i in points(E):deg[i]-=1

pfx=defaultdict(lambda:defaultdict(set)); ws=defaultdict(set); recap={}; good=Counter(); totals={}; neg=None
with Path(sys.argv[1]).open() as f:
    for line in f:
        event,pr,*state=line.split(); profile=tuple(map(int,pr.split(',')))
        assert profile in EXPECT
        if event=='K':
            k,code=state; k=int(k); assert 0<k<=len(profile) and code not in pfx[profile][k];pfx[profile][k].add(code)
        elif event=='P':
            k,p,nt,nc,z=map(int,state); assert 0<k<=len(profile) and (profile,k) not in recap and nt>=nc>=z
            recap[profile,k]=p,z
        elif event=='W':
            code,*values=state; a=list(map(int,values)); assert code not in ws[profile]
            ws[profile].add(code); L,C=a[::2],a[1::2]
            good[profile]+=literal(profile,code,L,C)
            if neg is None:neg=(profile,code,L,C)
        elif event=='T':
            total,fail,maxnodes=map(int,state);assert profile not in totals and fail==0 and 0<maxnodes<=100000
            totals[profile]=total,maxnodes
        else: raise ValueError('unresolved or malformed record: '+event)
assert set(EXPECT)==set(ws)==set(totals)==set(pfx)
for pr,n in EXPECT.items():
    assert set(pfx[pr])==set(range(1,len(pr)+1))
    for k in range(1,len(pr)+1):
        assert recap[pr,k]==(len(pfx[pr][k-1]) if k>1 else 1,len(pfx[pr][k]))
    exact=regen(pr,pfx[pr]); assert exact==ws[pr] and len(exact)==totals[pr][0]==n
    print('profile',','.join(map(str,pr)),'depth_counts',','.join(str(len(pfx[pr][i])) for i in range(1,len(pr)+1)),
          'literal',n,'reduced',good[pr],'max_DSAT',totals[pr][1])
assert neg is not None
pr,code,L,C=neg
for i,j in combinations(range(M),2):
    if L[i]&L[j]:
        bad=C[:]; bad[j]=bad[i]
        try: literal(pr,code,L,bad)
        except AssertionError: break
        raise RuntimeError('negative mutation accepted')
else: raise RuntimeError('fixture lacks an intersecting pair')
print('PASS exact per-layer canonical set equality in both generators; colors',sum(EXPECT.values()),'reduced',sum(good.values()),'zero omissions; mutation rejected')
