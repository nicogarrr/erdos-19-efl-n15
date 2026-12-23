"""Generate literal instances for 443, with the two quad rows fixed by W templates."""
from functools import lru_cache
from itertools import combinations, permutations
A=range(7); W=range(8)
Q=((0,1),(2,3),(4,5),(6,7))
TEMPLATES=(((0,3),(1,2),(4,7),(5,6)),((0,7),(1,2),(3,4),(5,6)))
E=tuple(combinations(W,2)); WT=tuple(combinations(W,3)); AT=tuple(combinations(A,3))

def img(x,p):return tuple(sorted(p[i] for i in x))
def mv(seq,p):return tuple(sorted(img(x,p) for x in seq))
def own(ts):return {e for t in ts for e in combinations(t,2)}
def pack(T,n,blocked):
    for z in combinations(T,n):
        o=own(z)
        if len(o)==3*n and not o&blocked:yield z

def mask(v):return sum(1<<k for k in v)
@lru_cache(None)
def A_cases(proj,p):
    G=[tuple(range(3))+z for z in permutations(range(3,7))]
    if proj:G=[g for g in G if img(proj,g)==proj]
    return tuple(ts for ts in pack(AT,p,{proj} if proj else set()) if ts==min(mv(ts,g) for g in G))

@lru_cache(None)
def projections(ok):
    G=[tuple(range(3))+z for z in permutations(range(3,7))]
    return tuple(e for e in combinations(ok,2) if e==min(img(e,g) for g in G))

def label(parts,PW,PA,proj,c):
    x=[mask((a,u+7,v+7)) for a,M in enumerate(parts) for u,v in M]
    x += [mask(v+7 for v in t) for t in PW]+[mask(t) for t in PA]
    if proj:x.append(mask((*proj,c+7)))
    x.sort();assert len(x)==13 and len(own(tuple(tuple(i for i in range(15) if l>>i&1) for l in x)))==39
    return tuple(x)

def domain():
    for B in TEMPLATES:
        G=[g for g in permutations(W) if mv(Q,g)==Q and mv(B,g)==B]
        for F in combinations([e for e in E if e not in Q+B],3):
            if len({w for e in F for w in e})!=6 or F!=min(mv(F,g) for g in G):continue
            marks=set(Q+B+F);Fblock={w for e in F for w in e}
            H=[g for g in G if mv(F,g)==F]
            for q in range(3):
                for PW in pack(tuple(t for t in WT if not own((t,))&marks),q,marks):
                    if PW!=min(mv(PW,g) for g in H):continue
                    for PA in A_cases((),2-q):yield label((Q,B,F),PW,PA,(),-1)
                    if q>1:continue
                    K=[g for g in H if mv(PW,g)==PW]
                    for c in W:
                        if c!=min(g[c] for g in K):continue
                        ok=tuple((*(() if c in Fblock else (2,)),3,4,5,6))
                        for proj in projections(ok):
                            for PA in A_cases(proj,1-q):yield label((Q,B,F),PW,PA,proj,c)
if __name__=='__main__':
    for z in domain():print(*z)
