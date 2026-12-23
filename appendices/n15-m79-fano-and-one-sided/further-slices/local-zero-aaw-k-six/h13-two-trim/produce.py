#!/usr/bin/env python3
"""Optional literal producer; the general result uses the proof and pin."""
from collections import Counter
from itertools import combinations, permutations
import json, sys
from colour_util import A,W,V,ALL,crossing_matching,residual


def trim(H):
    deg=Counter(v for t in H for v in t[1:])
    for e,f in permutations(sorted(H),2):
        if set(e[1:])&set(f[1:]) or any(deg[v]<=1 for v in e[1:]):continue
        D=Counter(t[0] for t in H-{e,f})
        if sorted(D.values())==[1,1,1,2,2,2,2]:return e,f
    raise ValueError('no eligible trim')


def stage(M,La,Lw,holes):
    from pysat.solvers import Cadical195
    pairs=[(e,f) for e,f in combinations(sorted(M),2) if e[0]!=f[0] and not set(e[1:])&set(f[1:])]
    for fusion in combinations(pairs,3):
        if len(set(sum(fusion,())))!=6:continue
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
        with Cadical195(bootstrap_with=cnf) as sat:
            if sat.solve():
                true=set(sat.get_model());return {t:c for (t,c),i in keys.items() if i in true}
    raise ValueError('no literal palette')


def plan(r):
    H={tuple(t) for t in r['triples']};F=ALL-{e for t in H for e in combinations(t,2)};G={e for e in F if e[0] in A and e[1] in W};La=sorted(e for e in ALL if set(e)<=A);Lw=sorted(e for e in ALL if set(e)<=W)
    e,f=trim(H);M=H-{e,f};holes=W-set(v for t in H for v in t[1:]);tmp=stage(M,La,Lw,W-set(v for t in M for v in t[1:]));C={t:c for t,c in tmp.items() if t in F};C.update((t,tmp[t[1:]]) for t in M)
    d0=Counter(v for t in H for v in t[1:]);targets=holes|{v for t in (e,f) for v in t[1:] if d0[v]==1};M8=crossing_matching({t for t in G if t[1] in targets},set(),targets,set());assert M8 is not None;C.update((t,8) for t in M8);G-=set(M8);ms=[M8]
    for c,t in [(9,e),(10,f)]:
        dd=Counter(v for edge in G for v in edge);needA={a for a in A if dd[a]==15-c};needW={v for v in W if dd[v]==15-c}
        if c==9:needW|={v for v in f[1:] if dd[v]==5}
        N=crossing_matching(G,needA,needW,set(t));assert N is not None;ms.append(N);G-=set(N);C[t]=c;C.update((edge,c) for edge in N)
    C.update(residual(G,4,11));assert set(C)==F|H
    return dict(id=r['id'],deferred=[e,f],matchings=ms,W=sorted((t,tmp[t]) for t in Lw),colours=sorted(C.items()))


if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(plan(r),sort_keys=True,separators=(',',':')),flush=True)
