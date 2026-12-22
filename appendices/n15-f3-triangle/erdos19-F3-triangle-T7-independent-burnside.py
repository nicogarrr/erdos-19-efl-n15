#!/usr/bin/env python3
"""Burnside exterior polynomial over the two dense private cores."""
from collections import Counter
from itertools import combinations, permutations, product

W=[(0,1,2),(3,4,5),(6,7,8)]
J=(9,10,11)
E=(12,13,14)
Q=[set(W[i])|(set(J)-{J[i]}) for i in range(3)]
I=list(product(*W))
O=[f for k in (3,4) for f in combinations(range(15),k) if set(f)&set(E)
   and all(len(set(f)&a)<=1 for a in Q)]

def bits(f):
    return sum(1<<v for v in f)

IM=list(map(bits,I)); OM=list(map(bits,O))
II={m:i for i,m in enumerate(IM)}; OI={m:i for i,m in enumerate(OM)}
ALL=(1<<len(O))-1

def neighbors(m,sets):
    return sum(1<<i for i,n in enumerate(sets) if (m&n).bit_count()<=1)

IA=[neighbors(m,IM) for m in IM]
IO=[neighbors(m,OM) for m in IM]
OA=[neighbors(m,OM) for m in OM]
P=list(permutations(range(3)))

def indexes(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit

def actions():
    for p in P:
        for a,b,c in product(P,repeat=3):
            yield tuple(W[p[i]][j] for i,order in enumerate((a,b,c)) for j in order)+tuple(J[j] for j in p)

def fixed_private(point_map):
    b=[1<<v for v in point_map]
    act=[II[sum(b[v] for v in f)] for f in I]
    cycles=[]
    seen=set()
    for i in range(len(I)):
        if i in seen:continue
        cyc=[i];j=act[i]
        while j!=i:
            cyc.append(j);j=act[j]
        seen.update(cyc)
        if not all((IA[i]>>j)&1 for i,j in combinations(cyc,2)):
            continue
        ic=bits(cyc);ca=(1<<len(I))-1;co=ALL
        for i in cyc:
            ca&=IA[i];co&=IO[i]
        cycles.append((len(cyc),ic,ca,co))
    out=Counter()
    def visit(start,count,allowed,outside):
        out[count,outside]+=1
        for j in range(start,len(cycles)):
            n,m,a,o=cycles[j]
            if allowed&m==m:
                visit(j+1,count+n,allowed&a,outside&o)
    visit(0,0,(1<<len(I))-1,ALL)
    return out


JM=[set() for _ in W]
for i in range(3):
    for k in range(4):
        for left in combinations(W[i],k):
            for right in permutations(E,k):
                JM[i].add(tuple(sorted(bits((J[i],b,y)) for b,y in zip(left,right))))
    assert len(JM[i])==34
JSET={m for layer in JM for match in layer for m in match}
NONJ=ALL^bits(i for i,m in enumerate(OM) if m in JSET)


from functools import cache

def multiply(p,q):
    ans=Counter()
    for i,a in p.items():
        for j,b in q.items():ans[i+j]+=a*b
    return ans

def cycles(seq):
    seen=set()
    for i in range(len(seq)):
        if i in seen:continue
        cyc=[i];j=seq[i]
        while i!=j:cyc.append(j);j=seq[j]
        seen.update(cyc)
        yield cyc

def exterior_poly(p,allowed):
    tab=[1<<v for v in p]
    def im(m):return sum(tab[v] for v in indexes(m))
    move=[OI[im(m)] for m in OM]
    choices=[]
    jmask=ALL^NONJ
    for c in cycles([p[j]-9 for j in J]):
        opt=[]
        for start in JM[c[0]]:
            cur=start
            for _ in c:cur=tuple(sorted(im(m) for m in cur))
            if cur==start:opt.append((len(c)*len(start),bits(OI[m] for m in start)))
        choices.append(opt)
    @cache
    def jpoly(mask):
        # Only the first wing in each cycle must be tested. The rest are its
        # images; the non-J set inducing mask was fixed by the permutation.
        out={0:1}
        for opt in choices:
            r=Counter(k for k,b in opt if mask&b==b)
            out=multiply(out,r)
        return out
    ext=[]
    for c in cycles(move):
        own=bits(c)
        if own&(NONJ&allowed)!=own:continue
        if not all((OA[i]>>j)&1 for i,j in combinations(c,2)):continue
        adj=ALL
        for i in c:adj&=OA[i]
        ext.append((len(c),own,adj))
    z=Counter()
    def visit(lo,mask,k):
        for r,n in jpoly(mask&jmask).items():z[k+r]+=n
        for i in range(lo,len(ext)):
            w,own,adj=ext[i]
            if mask&own==own:visit(i+1,mask&adj,k+w)
    visit(0,allowed,0)
    return z

def main():
    for mask in (305418,2656417,2656529,2664705):
        allowed=ALL
        for i in indexes(mask):allowed&=IO[i]
        hairs=Counter();group=0
        for a in actions():
            if sum(1<<II[sum(1<<a[v] for v in I[i])] for i in indexes(mask))!=mask:continue
            for e in P:
                group+=1;hairs.update(exterior_poly(a+tuple(E[i] for i in e),allowed))
        print('T',mask.bit_count(),mask,'private stabilizer',group)
        total=0
        for i,n in sorted(hairs.items()):
            q,r=divmod(n,group);assert not r
            print(i,q);total+=q
        print('Total:',total)

if __name__=='__main__':main()
