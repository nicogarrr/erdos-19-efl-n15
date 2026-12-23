#!/usr/bin/env python3
from collections import Counter,defaultdict
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import sys

def bits(a): return [i for i in range(a.bit_length()) if a>>i&1]

def literal_domain(n, ordering, cap):
    E=ordering(sum(1<<i for i in x) for x in combinations(range(n),2))
    T=ordering(sum(1<<i for i in x) for x in combinations(range(n),3))
    own=[sum(1<<i for i,e in enumerate(E) if t&e==e) for t in T]
    levels=[set() for _ in range(cap+1)]
    def rec(i,ps,covered,q):
        levels[q].add(ps)
        if q<cap:
            for j in range(i,len(T)):
                if not covered&own[j]:rec(j+1,ps+(1<<j),covered|own[j],q+1)
    rec(0,0,0,0)
    return E,T,own,levels

def print_orbit(rep,T,I,perm):
    ts=[bits(T[i]) for i in bits(rep)]
    images=set(); autos=[]
    for p in perm:
        img=sum(1<<I[sum(1<<p[v] for v in t)] for t in ts)
        images.add(img)
        if img==rep:autos.append(p)
    assert len(images)*len(autos)==len(perm)
    return images,autos

def lines(pack,marks,T,E,own):
    Q=bits(pack);M=bits(marks); W=0
    for i in Q:
        assert not W&own[i];W|=own[i]
    assert not marks&W
    return [E[i] for i in M]+[T[i] for i in Q]+[e for i,e in enumerate(E) if not (W|marks)>>i&1]

def proper(L,C,n):
    assert len(L)==len(C)
    use=[0]*n
    for l,c in zip(L,C):
        assert 0<=c<8
        for v in bits(l):
            assert not use[v]>>c&1
            use[v]|=1<<c
    return use

def left(path,root=None):
    E,T,own,levels=literal_domain(7,list,7)
    I={t:i for i,t in enumerate(T)}
    fixed=1 if root is None else 3
    pm=[tuple(range(fixed))+p for p in permutations(range(fixed,7))]
    cnt=Counter()
    for rep,n,C in map(str.split,Path(path).read_text().splitlines()):
        rep,n=int(rep),int(n);q=rep.bit_count()
        images,_=print_orbit(rep,T,I,pm);assert len(images)==n and images<=levels[q]
        levels[q]-=images
        use=proper(lines(rep,0,T,E,own),list(map(int,C)),7)
        for v,cs in enumerate(use):
            col=0 if v==1 and root is not None else v
            assert not (cs>>col&1)
        assert not (use[0 if root is None else root]>>7&1)
        cnt[q]+=1
    assert all(not lv for lv in levels)
    return dict(sorted(cnt.items()))

def wstar(use,forbid,h):
    need=8-h
    owner={}
    def aug(c,seen):
        for v,s in enumerate(use):
            if v in seen or s>>c&1:continue
            seen.add(v)
            if v not in owner or aug(owner[v],seen):owner[v]=c;return True
        return False
    assert sum(aug(c,set()) for c in range(8) if c not in forbid)>=need

def right(path):
    E,T,own,levels=literal_domain(8,sorted,8)
    I={t:i for i,t in enumerate(T)}; IE={e:i for i,e in enumerate(E)}
    by=defaultdict(lambda:defaultdict(list))
    for q,h,pack,m,n,C in map(str.split,Path(path).read_text().splitlines()):
        q,h,pack,m,n=map(int,(q,h,pack,m,n));c=list(map(int,C))
        assert 0<=q<=8 and max(0,6-q)<=h<=8 and pack.bit_count()==q and m.bit_count()==h
        L=lines(pack,m,T,E,own); use=proper(L,c,8); marks=c[:h]
        if len(set(marks))==h: repeated=None
        else:
            assert h>=7 and len(set(marks))==h-1
            repeated=tuple(i for i in range(h) if marks.count(marks[i])==2);assert len(repeated)==2
        wstar(use,set(marks),h)
        by[pack][h].append((m,n,repeated))
    pm=list(permutations(range(8))); EE=list(map(bits,E)); stat=Counter(); pure=Counter(); repair=Counter()
    for pack,ds in sorted(by.items()):
        q=pack.bit_count();images,autos=print_orbit(pack,T,I,pm)
        assert images<=levels[q];levels[q]-=images;pure[q]+=1
        edge_aut=[tuple(1<<IE[(1<<p[u])+(1<<p[v])] for u,v in EE) for p in autos]
        for h in range(max(0,6-q),9):
            grouped=defaultdict(list)
            for m,n,r in ds.get(h,[]):grouped[m].append((n,r))
            seen=set()
            for m,items in grouped.items():
                n=items[0][0]; assert all(c==n for c,r in items)
                rs=[r for c,r in items]
                if rs==[None]:pass
                else:
                    assert len(rs)==2 and None not in rs and rs[0]!=rs[1]
                    repair[q,h]+=1
                ii=bits(m); img={sum(a[i] for i in ii) for a in edge_aut}
                assert len(img)==n and not seen&img
                seen.update(img);stat[q,h]+=1
            assert len(seen)==comb(28-3*q,h)
    assert all(not lv for lv in levels)
    print('q  pure orbits  marked orbits  repaired orbits')
    for q in range(9):print(q,pure[q],sum(v for (qq,h),v in stat.items() if qq==q),sum(v for (qq,h),v in repair.items() if qq==q))
    print('W PASS',sum(stat.values()),'orbits',sum(stat.values())+sum(repair.values()),'witnesses')

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    assert len(sys.argv)==5
    print('A unmerged PASS',left(sys.argv[1]))
    print('A merged root inside PASS',left(sys.argv[2],0))
    print('A merged root outside PASS',left(sys.argv[3],2))
    right(sys.argv[4])
