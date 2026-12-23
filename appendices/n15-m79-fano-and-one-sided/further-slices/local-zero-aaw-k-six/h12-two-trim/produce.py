#!/usr/bin/env python3
"""Optional literal producer; the general result uses the proof and pin."""
from collections import Counter
from itertools import combinations, permutations
import json, sys
from colour_util import A,W,V,ALL,crossing_matching,residual


def trim(H,Y):
    deg=Counter(v for t in H for v in t[1:]);g=Counter(v for t in Y for v in t);l={v for v in W if deg[v]<=2}
    for e,f in permutations(sorted(H),2):
        if set(e[1:])&set(f[1:]) or any(deg[v]<=1 for v in e[1:]):continue
        if len(l)==6 and not set(f[1:])&l:continue
        D=Counter(t[0] for t in H-{e,f})
        if sorted(D.values())==[1,1,2,2,2,2] or sorted(D.values())==[1,1,1,2,2,3] and all(D[v]<=2+g[v] for v in A):return e,f
    raise ValueError('no eligible trim')


def stage(M,La,Lw,holes,empty,guarded_rows):
    from pysat.solvers import Cadical195
    pairs=[(e,f) for e,f in combinations(sorted(M),2) if e[0]!=f[0] and not set(e[1:])&set(f[1:])]
    for fusion in combinations(pairs,2):
        if len(set(sum(fusion,())))!=4:continue
        if sum(t[0] in guarded_rows for t in sum(fusion,()))>1:continue
        keys={};cnf=[]
        def key(t,c):
            if (t,c) not in keys:keys[t,c]=len(keys)+1
            return keys[t,c]
        def avoid_equal(vs):cnf.extend((-x,-y) for x,y in combinations(vs,2))
        for T,n in [(La,8),(Lw,9)]:
            for t in T:
                opts=[key(t,c) for c in range(n) if c<8 or not set(t)&holes];cnf.append(opts);avoid_equal(opts)
            for v in V:
                for c in range(n):avoid_equal([keys[t,c] for t in T if v in t and (t,c) in keys])
        groups=list(fusion)+[(e,) for e in sorted(M-set(sum(fusion,())))];assert len(groups)==8
        for c,group in enumerate(groups):
            for t in group:
                cnf.append((key(t[1:],c),));cnf.extend((-key(line,c),) for line in La if t[0] in line)
        reserve_ids={}
        for v in sorted(W):
            for c in range(9):
                i=len(keys)+len(reserve_ids)+1;reserve_ids[v,c]=i
                cnf.extend((-i, -keys[line,c]) for line in Lw if v in line and (line,c) in keys)
                if c<8:cnf.extend((-i,-key(line,c)) for line in La if empty in line)
        for v in W:avoid_equal([reserve_ids[v,c] for c in range(9)])
        for cols in (range(8),[8]):
            opts=[i for (v,c),i in reserve_ids.items() if c in cols];cnf.append(opts);avoid_equal(opts)
        with Cadical195(bootstrap_with=cnf) as sat:
            if sat.solve():
                true=set(sat.get_model());return {t:c for (t,c),i in keys.items() if i in true}, [(empty,v,c) for (v,c),i in reserve_ids.items() if i in true]
    raise ValueError('no literal palette')


def plan(r):
    T={tuple(t) for t in r['triples']};H={t for t in T if t[0] in A and t[1] in W};X={t for t in T if set(t)<=W};Y={t for t in T if set(t)<=A};F=ALL-{e for t in T for e in combinations(t,2)};G={e for e in F if e[0] in A and e[1] in W};La=sorted(Y|{e for e in F if set(e)<=A});Lw=sorted(X|{e for e in ALL if set(e)<=W and e not in {p for t in X for p in combinations(t,2)}});a=next(iter(A-{t[0] for t in H}));
    e,f=trim(H,Y);M=H-{e,f};holes=W-set(v for t in H for v in t[1:]);mp=Counter(t[0] for t in M);guarded={a for a,d in mp.items() if d==1} if Y and sorted(mp.values())==[1,1,2,2,2,2] else set();tmp,res=stage(M,La,Lw,W-set(v for t in M for v in t[1:]),a,guarded);C={t:c for t,c in tmp.items() if t in F|X|Y};C.update((t,tmp[t[1:]]) for t in M)
    C.update(((a0,v),c) for a0,v,c in res);rr={v for _,v,_ in res};d0=Counter(v for t in H for v in t[1:]);targets=(holes|{v for t in (e,f) for v in t[1:] if d0[v]==1})-rr
    special_rows={t[0] for t in M if tmp[t[1:]]==8};extra=crossing_matching({t for t in G if t[0]!=a and t[1] in targets},set(),targets,special_rows);assert extra is not None
    M8=tuple((a0,v) for a0,v,c in res if c==8)+tuple(extra);C.update((t,8) for t in M8);G-=set(M8)|{(a0,v) for a0,v,c in res};ms=[M8]
    single=[t for t in sorted(H) if r['profile'][t[0]]==1];Wsingle={v for t in single for v in t[1:]};special=set()
    if len(single)==3 and len(Wsingle)==3:special={(single[0][0],next(iter(Wsingle-set(single[0][1:]))))}
    for c,t in [(9,e),(10,f)]:
        dd=Counter(v for edge in G for v in edge);needA={a for a in A if dd[a]==15-c};needW={v for v in W if dd[v]==15-c}
        if c==9:needW|={v for v in f[1:] if dd[v]==5}
        N=crossing_matching(G-special if c==9 else G,needA,needW,set(t));assert N is not None;ms.append(N);G-=set(N);C[t]=c;C.update((edge,c) for edge in N)
    C.update(residual(G,4,11));assert set(C)==F|T
    return dict(id=r['id'],deferred=[e,f],reserves=res,matchings=ms,W=sorted((t,tmp[t]) for t in Lw),colours=sorted(C.items()))


if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(plan(r),sort_keys=True,separators=(',',':')),flush=True)
