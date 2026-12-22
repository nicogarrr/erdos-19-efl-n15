#!/usr/bin/env python3
"""Joint Burnside count for private transversal families and <=3 exterior marks.

No certificate table, canonical forms, stabilizer representatives or transporters.
For each permutation of the full anchor stabilizer, take all cliques of its
compatible private cycles, then count the allowed fixed exterior marks/pairs/triples.
"""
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

def exterior_action(point_map):
    b=[1<<v for v in point_map]
    act=[OI[sum(b[v] for v in f)] for f in O]
    single=bits(i for i,j in enumerate(act) if i==j)
    pairs=[(1<<i)|(1<<j) for i,j in enumerate(act) if i<j and act[j]==i and (OA[i]>>j)&1]
    threes=[(1<<i)|(1<<j)|(1<<act[j]) for i,j in enumerate(act) if i<j and i<act[j] and act[act[j]]==i and ((OA[i]&OA[j])>>act[j])&1 and (OA[i]>>j)&1]
    pairlink=[(p,OA[(p&-p).bit_length()-1]&OA[p.bit_length()-1]) for p in pairs]
    right=[((1<<len(O))-1)^((1<<(i+1))-1) for i in range(len(O))]
    return single,pairlink,threes,[a&r for a,r in zip(OA,right)]

def main():
    total=Counter();group=0
    for a in actions():
        private=fixed_private(a)
        for e in P:
            group+=1
            single,pairs,threes,larger=exterior_action(a+tuple(E[i] for i in e))
            for (t,ok),mult in private.items():
                good=single&ok
                two=three=0
                for i in indexes(good):
                    second=good&larger[i]
                    two+=second.bit_count()
                    three+=sum((second&larger[j]).bit_count() for j in indexes(second))
                for mask,adj in pairs:
                    if ok&mask==mask:
                        two+=1
                        three+=(good&adj).bit_count()
                three+=sum(ok&m==m for m in threes)
                total[t,0]+=mult;total[t,1]+=mult*good.bit_count();total[t,2]+=mult*two;total[t,3]+=mult*three
    assert group==7776 and len(O)==346
    print('Exterior marks:',len(O),'full stabilizer order:',group)
    print('Private triples | zero exterior | one exterior | two exterior | three exterior')
    cols=[0]*4
    for t in range(10):
        row=[]
        for e in range(4):
            q,r=divmod(total[t,e],group)
            assert not r
            row.append(q);cols[e]+=q
        print(t,*row)
    print('Totals:',*cols)

if __name__=='__main__':
    main()
