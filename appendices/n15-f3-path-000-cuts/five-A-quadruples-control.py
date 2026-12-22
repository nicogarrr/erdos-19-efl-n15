#!/usr/bin/env python3
'''Literal checks of tau=0 with at least five one-exterior A quadruples. Keep disjoint helper adjacent.'''
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import runpy

L=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,degrees=(L[k] for k in ('matching','degrees'))
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
xB,xC,y,z=11,12,13,14
X={xB,xC}; ext={y,z}; PAL=set(range(15)); O=set(range(6,15)); BC=set(product(B,C))
anchors=(set(A)|X,set(B)|{xB},set(C)|{xC})
ap={e for Q in anchors for e in combinations(sorted(Q),2)}

def norm(e):return tuple(sorted(e))

def run(F,stats,seed):
    F=set(map(frozenset,F));fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not fp&ap
    assert all(2<=len(Q)<=4 and Q&ext for Q in F)
    assert all(norm((c,v)) in fp for c in ext for v in range(15) if c!=v)
    Qs={v:sorted((Q for Q in F if v in Q),key=lambda Q:min(Q&ext)) for v in A}
    quad=sum(len(Q)==4 and len(Q&ext)==1 for Q in F if Q&set(A))
    if quad<5:return
    if seed==0:
        a_lines=[Q for Q in F if Q&set(A)]
        assert len(a_lines)==6 and all(Q&R for Q,R in combinations(a_lines,2))
        stats["six A lines form K6"]+=1
    assert max(sum(c in Q and len(Q)==4 for Q in F if Q&set(A)) for c in ext)==3
    stats['A quadruples '+str(quad)]+=1
    assert all(len(Qs[v])==2 for v in A)
    U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    assigned=set()
    def paint(Q,k):
        assert Q not in assigned and all(k not in U[v] for v in Q),(Q,k,F,U)
        assigned.add(Q)
        for v in Q:U[v].add(k)
    def star(D,kind):
        for n in range(1,len(D)+1):
            for S in combinations(D,n):
                assert len(set.union(set(),*(D[Q] for Q in S)))>=n,(S,F,U,D)
                stats[kind+' Hall subsets']+=1
        M=matching({(Q,k) for Q,L in D.items() for k in L});assert len(M)==len(D)
        for Q,k in M:paint(Q,k)
    H=BC-fp; C2=tuple(Random(seed).sample(C,4))
    Gs=sorted([{(v,C2[(i+j)%4]) for i,v in enumerate(B)}&H for j in range(4)],key=len,reverse=True)
    for k,P in zip((0,3,4,5),Gs):
        for e in P:paint(frozenset(e),k)
    s=degrees(Gs[0]); h=degrees(BC&fp); he=len(BC&fp); k=degrees(F)
    bonus={v for v in B+C if 2-k[v]+h[v]+s[v]>=2}
    for k,Q in enumerate([Q for v in A for Q in Qs[v]],6):paint(Q,k)
    YZ=next(Q for Q in F if ext<=Q)
    K=0 if len(YZ)==2 else 3 if not YZ&set(B+C) else 12
    stats['yz color '+str(K)]+=1;paint(YZ,K)
    fac=sorted({3,4,5}-{K})
    for i,c in enumerate((y,z)):
        for j,x in enumerate((xB,xC)):
            Q=frozenset((c,x))
            if Q in F:paint(Q,fac[(i+j)%2])
    for c in (y,z):
        V=sorted((Q for Q in F-assigned if c in Q),key=lambda Q:tuple(sorted(Q)))
        assert all(Q&set(B+C) and len(Q)<=3 for Q in V)
        assert len(V)<=(3 if K in O else 4)
        D={Q:O-set.union(set(),*(U[v] for v in Q)) for Q in V}
        assert all(len(S)>=(3 if K in O else 4) for S in D.values())
        star(D,'ordinary exterior')
    assert F<=assigned
    pairs={frozenset(e) for e in set(combinations(range(15),2))-ap-fp}
    for x,S in ((xB,C),(xC,B)):
        D={Q:PAL-set.union(set(),*(U[v] for v in Q)) for v in S if (Q:=frozenset((x,v))) in pairs}
        assert all(len(L)>=5 for L in D.values());star(D,'intersection')
    V={a:{v for v in B+C if frozenset((a,v)) in pairs} for a in A}
    prior={a:{v:PAL-U[a]-U[v] for v in W} for a,W in V.items()}
    assert all(len(S)>=5+(v in bonus) for D in prior.values() for v,S in D.items())
    first=None
    if quad==5:
        first,=[a for a in A if any(len(Q)<4 for Q in Qs[a])]
        stats['special row degree '+str(len(V[first]))]+=1
        if len(V[first])==6:assert V[first]&bonus
    last=next(a for a in A if a!=first and V[a]&bonus)
    if quad==5 and sum(bool(V[a]&bonus) for a in A if a!=first)==1:stats['only one regular row has bonus']+=1
    if not any(h[v]==2 for v in V[last]):stats['last bonus only via alpha or exterior compression']+=1
    order=[a for a in A if a not in {first,last}]+[last]
    if first is not None:order.insert(0,first)
    for a in order:
        D={frozenset((a,v)):PAL-U[a]-U[v] for v in sorted(V[a])};star(D,'A row')
    assert assigned==F|pairs
    want=degrees(F)+degrees(pairs)+degrees(anchors)
    assert all(len(U[v])==want[v] for v in range(15))
    stats['spaces']+=1;stats['H_e '+str(he)]+=1

def fixtures(rng):
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    left=[{y,a,B[a],C[a]} for a in A]
    right=[{z,a,B[(a+1)%3],C[(a+2)%3]} for a in A]
    yield complete(left+right) # the six A lines form K6, so require six ordinary colors
    for j in range(6500):
        F=[];used=ap.copy();n=rng.choice((5,6));short=(rng.choice((y,z)),rng.choice(A)) if n==5 else None
        order=list(product((y,z),A));rng.shuffle(order)
        for c,a in order:
            packs=[()] if short==(c,a) and j%2 else [(v,) for v in B+C] if short==(c,a) else list(product(B,C))
            opts=[{c,a,*pack} for pack in packs if not any(e in used for e in combinations(sorted((c,a,*pack)),2))]
            if not opts:break
            Q=rng.choice(opts);F.append(Q);used.update(combinations(sorted(Q),2))
        else:
            V=[v for v in B+C+(xB,xC) if all(norm((c,v)) not in used for c in (y,z))]
            if j%3 and V:
                opts=[{y,z,v} for v in V]+[{y,z,*e} for e in combinations(V,2) if e not in used]
                Q=rng.choice(opts);F.append(Q);used.update(combinations(sorted(Q),2))
            if not any(ext<=Q for Q in F):used.add((y,z))
            for c in (y,z):
                V=[v for v in B+C+(xB,xC) if norm((c,v)) not in used]
                opts=[{c,v,w} for v,w in combinations(V,2) if (v,w) not in used]
                while opts and rng.randrange(3):
                    Q=rng.choice(opts);F.append(Q);used.update(combinations(sorted(Q),2));opts=[R for R in opts if not (Q&R)-{c}]
            yield complete(F)

if __name__=='__main__':
    stats=Counter()
    for i,F in enumerate(fixtures(Random(19065000))):run(F,stats,i)
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[k] for k in ('A quadruples 5','A quadruples 6','special row degree 5','special row degree 6','six A lines form K6','last bonus only via alpha or exterior compression','yz color 0','yz color 3','yz color 12'))
    print('PASS: tau=0 (0,0,0), at least five one-exterior quadruples meeting A. Directed and seeded controls, not a census.')
