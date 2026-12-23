#!/usr/bin/env python3
"""P=9 min s=2: torso orbit replay and compatible matching certification."""
from compat import check_compat
from itertools import combinations, permutations
from collections import Counter

V=set(range(9)); E=frozenset(combinations(sorted(V),2))
B={k:[(T,frozenset(combinations(T,2))) for T in combinations(range(1,9),k)] for k in (3,4)}
def pairs(T): return frozenset(combinations(T,2))
def check_cover(leave,blocks):
    covered=set()
    for T in blocks:
        if len(T) not in (3,4) or tuple(sorted(set(T)))!=T or not set(T)<=V: return False
        F=pairs(T)
        if F&covered or F&leave: return False
        covered.update(F)
    return covered==E-leave

def search(fix,leave,stats):
    rem=E-leave-frozenset().union(*(pairs(T) for T in fix));
    tri=[z for z in B[3] if z[1]<=rem]; qua=[z for z in B[4] if z[1]<=rem]
    by={e:[(T,F) for T,F in tri if e in F] for e in rem}
    pdeg=Counter(v for e in leave for v in e)
    def tr(rem,T,Q):
        if not rem:
            t=Counter(v for block in T for v in block); q=Counter(v for block in Q for v in block)
            assert check_cover(leave,T+Q)
            if any(t[v]+2*q[v]<2 for v in V): return
            low=tuple(v for v in V if t[v]+2*q[v]==2)
            mat4=[es for es in combinations(sorted(leave),4) if len(set(sum((list(e) for e in es),[])))==8]
            multi4=any(set(a).isdisjoint(b) for a,b in combinations(mat4,2))
            omitslow=any(set(low)-set(sum((list(e) for e in es),[])) for es in mat4)
            assert 1<=len(low)<=3 and 0 in low
            assert not multi4 and (not omitslow or len(low)==1)
            assert len(low)<3 or not mat4
            ilow=tuple(sorted(pdeg[v] for v in low))
            stats[len(Q),ilow,len(mat4)>0,omitslow]+=1
            return
        for b,F in min(([(b,F) for b,F in by[e] if F<=rem] for e in sorted(rem)),key=len): tr(rem-F,T+(b,),Q)
    def qu(rem,Q,i):
        tr(rem,tuple(b for b in fix if len(b)==3),tuple(b for b in fix if len(b)==4)+Q)
        for j in range(i,len(qua)):
            b,F=qua[j]
            if F<=rem: qu(rem-F,Q+(b,),j+1)
    qu(rem,(),0)

def main():
 for fix,a,b in ((((0,6,7,8),),range(1,6),range(6,9)),(((0,5,6),(0,7,8)),range(1,5),range(5,9))):
    A=frozenset((0,i) for i in a); U=frozenset().union(*(pairs(T) for T in fix))
    groups=[]
    for x in permutations(a):
        for y in permutations(b):
            mp=dict(zip((0,*a,*b),(0,*x,*y)))
            if {tuple(sorted(mp[v] for v in T)) for T in fix}==set(fix): groups.append(mp)
    X=set(combinations(sorted(E-A-U),9-len(A))); n=len(X); types=0; overall=Counter(); yes=0; used=0; roots=0; nreal=0
    for i in range(n):
        if not X: break
        S=min(X); orb={tuple(sorted(tuple(sorted((mp[u],mp[v]))) for u,v in S)) for mp in groups}; assert orb<=X; X-=orb; used+=len(orb)
        stats=Counter(); search(fix,A|frozenset(S),stats); types+=1
        if stats:
            yes+=1; nreal+=len(orb)
            checked,failed,why=check_compat(A|frozenset(S),min(k[0] for k in stats))
            assert checked>0 and failed==0,why
            roots+=checked
            print(f"orbit fix={fix} extra={S} labels={len(orb)} types={sorted(stats.items())} root partitions={checked}")
        for k,v in stats.items():overall[k]+=v*len(orb)
    assert not X and used==n
    totals=Counter()
    for (q,*_),number in overall.items(): totals[q]+=number
    expected=((12650,70,4,600,1742,{1:120,2:720}) if len(fix)==1 else (65780,625,21,1976,16071,{0:1152,1:1536,2:240}))
    assert (n,types,yes,nreal,roots)==expected[:5] and totals==expected[-1]
    print(f'TOTAL fix={fix} labeled={n} orbits={types} realized_orbits={yes} realized_labeled={nreal} root_partitions={roots} decompositions_by_q={sorted(totals.items())}')
 print("checked: at most three low points, no two edge-disjoint four-matchings, a four-matching omits a low point only when unique, and no four-matching with three low points")
 controls()

def controls():
    fix=((0,6,7,8),); L=frozenset((0,i) for i in range(1,6))
    good=Counter(); search(fix,L|{(1,2),(3,6),(4,7),(5,8)},good)
    assert sum(good.values())==2
    bad=Counter(); search(fix,L|{(1,2),(1,3),(1,4),(1,5)},bad)
    assert not bad
    E0=frozenset((0,i) for i in range(1,9))|{(1,2)}
    tested,rejected,_=check_compat(E0,0)
    assert tested>0 and tested==rejected
    example=tuple(sorted({tuple(sorted({3*((r+k*dr)%3)+(c+k*dc)%3 for k in range(3)})) for r in range(3) for c in range(3) for dr,dc in ((0,1),(1,0),(1,1),(1,2))}))
    assert check_cover(frozenset(),example)
    assert not check_cover(frozenset(),example[:-1])
    assert not check_cover(frozenset(),example+(example[0],))
    print(f'controls: realizable fixed leave, absent fixed leave, false compatible matchings rejected ({rejected}/{tested}), missing/duplicated blocks rejected')
if __name__=='__main__': main()
