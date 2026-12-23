"""Reconstruct exact orbit domain independently, then check every literal colouring."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path

def combos(n,k):return [sum(1<<i for i in x) for x in combinations(range(n),k)]
E=combos(8,2); W=combos(8,3); A=combos(7,3)
def vertices(x):return tuple(i for i in range(x.bit_length()) if x>>i&1)
def transform(x,g):return sum(1<<g[i] for i in vertices(x))
def ms(xx,g):return tuple(sorted((transform(x,g) for x in xx),key=vertices))
def pairs(x):return {e for e in E if e&x==e}
Q=(3,12,48,192);B0=((9,6,144,96),(129,6,24,96))
@lru_cache(None)
def left(p,can):
    gv=[(0,1,2)+g for g in permutations(range(3,7))]
    D=set()
    for proj in (combinations(can,2) if can else [()]):
        m=sum(1<<i for i in proj)
        for pa in combinations(A,p):
            o=set.union(set(),*(pairs(x) for x in pa));
            if len(o)!=3*p or m in o:continue
            # Simultaneous min; tuple-vertex ordering matches named representatives.
            mm,pp=min(((transform(m,g),ms(pa,g)) for g in gv),key=lambda e:(vertices(e[0]),tuple(map(vertices,e[1]))))
            D.add((mm,pp))
    return D

def expected():
    D=set()
    for B in B0:
        G=[g for g in permutations(range(8)) if set(ms(Q,g))==set(Q) and set(ms(B,g))==set(B)]
        free=[e for e in E if e not in Q+B]
        for F in combinations(free,3):
            if (F[0]|F[1]|F[2]).bit_count()!=6 or F!=min((ms(F,g) for g in G),key=lambda x:tuple(map(vertices,x))):continue
            G2=[g for g in G if ms(F,g)==F]
            partial=[1<<a|(e<<7) for a,Z in enumerate((Q,B,F)) for e in Z];used=set(Q+B+F)
            pot=[w for w in W if not pairs(w)&used]
            for r in (0,1):
                for q in range(3-r):
                    for qw in combinations(pot,q):
                        o=set.union(set(),*(pairs(x) for x in qw))
                        if len(o)!=3*q:continue
                        for c in (range(8) if r else [8]):
                            sig=lambda g:(tuple(map(vertices,ms(qw,g))),g[c] if r else 8)
                            if (tuple(map(vertices,qw)),c)!=min(sig(g) for g in G2):continue
                            can=((2,) if not any(e>>c&1 for e in F) else ())+(3,4,5,6) if r else ()
                            for proj,pa in left(2-q-r,can):
                                t=tuple(sorted(partial+[w<<7 for w in qw]+list(pa)+([proj|(1<<(c+7))] if r else [])))
                                assert t not in D
                                D.add(t)
    return D

def verify():
    D=expected();C=Counter();ep=combos(15,2)
    for line in Path('W443-colours.txt').open():
        *raw,body=line.split();T=tuple(map(int,raw));D.remove(T)
        assert len(T)==13 and all(t.bit_count()==3 for t in T) and tuple(sorted(T))==T
        assert sum(sum(e&t==e for t in T)>0 for e in ep)==39
        L=list(T)+[e for e in ep if not any(t&e==e for t in T)]
        assert len(L)==len(body)==79
        used=[0]*15
        for l,c in zip(L,body):
            v=int(c,16);assert 0<=v<15
            for i in vertices(l):assert not used[i]>>v&1;used[i]|=1<<v
        shapes=Counter((t&127).bit_count() for t in T)
        assert shapes[1]==11
        C[shapes[2],shapes[3],shapes[0]]+=1
    assert not D
    print('Independent literal domain and incidence PASS; counts by (r,p,q):',sum(C.values()),dict(sorted(C.items())))
if __name__=='__main__':verify()
