#!/usr/bin/env python3
"""Joint Burnside count, with a product over cycles of wings for the J matchings."""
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

def counts(p):
    tab=[1<<v for v in p]
    def im(m):return sum(tab[v] for v in indexes(m))
    marks={m:im(m) for m in JSET}
    options={}
    seen=set()
    for i in range(3):
        if i in seen:continue
        cyc=[i];j=p[J[i]]-9
        while j!=i:
            cyc.append(j);j=p[J[j]]-9
        seen.update(cyc)
        opts=[]
        for start in JM[i]:
            cur=start
            for _ in cyc:cur=tuple(sorted(marks[m] for m in cur))
            if cur==start:opts.append(start)
        options[i]=opts
    def matchings(m):
        n=1
        for opts in options.values():
            n*=sum(all((x&m).bit_count()<=1 for x in entry) for entry in opts)
        return n
    fixed=[(i,matchings(OM[i])) for i in indexes(NONJ) if im(OM[i])==OM[i]]
    return matchings(0),fixed

def main():
    total=Counter();group=0
    for a in actions():
        private=fixed_private(a)
        priv_count=Counter()
        for (t,ok),mult in private.items():priv_count[t]+=mult
        for e in P:
            group+=1
            n,fixed=counts(a+tuple(E[i] for i in e))
            for t,mult in priv_count.items():total[t,0]+=mult*n
            for (t,ok),mult in private.items():
                total[t,1]+=mult*sum(k for i,k in fixed if ok&(1<<i))
    assert group==7776 and len(JSET)==27
    print('Private triples | zero exceptional | one exceptional')
    cols=[0,0]
    for t in range(10):
        row=[]
        for k in range(2):
            q,r=divmod(total[t,k],group);assert not r
            row.append(q);cols[k]+=q
        print(t,*row)
    print('Totals:',*cols)

if __name__=='__main__':main()
