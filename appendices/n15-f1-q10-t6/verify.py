#!/usr/bin/env python3
"""Check literal colours and independently enumerate the domain by least-pair branching."""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path


def exact_domain(t,q,remaining):
    # Every unresolved line pair either does not meet, or is resolved by the
    # unique shared point incident with its two lines. A shared point resolves
    # all pairs of its incident lines together.
    n=t+q+1
    sizes=[5]+[4]*q+[3]*t
    cap=sizes.copy()
    all_pairs=list(combinations(range(n),2))
    pairs={p:1<<i for i,p in enumerate(all_pairs)}
    through={e:[] for e in pairs.values()}
    for k in range(2,n+1):
        for S in combinations(range(n),k):
            es=tuple(pairs[p] for p in combinations(S,2))
            mask=sum(es); s=sum(1<<i for i in S)
            for e in es: through[e].append((mask,s,S))
    code=[]
    minloss=sum(sizes)-15
    total=Counter()
    def dfs(left,loss):
        if loss+left.bit_count()<minloss: return
        if not left:
            if loss>=minloss:
                z=loss-minloss
                ms=tuple(sorted(code))
                assert (z,ms) in remaining,(t,q,z,ms)
                remaining.remove((z,ms))
                total[z]+=1
            return
        e=left&-left
        dfs(left^e,loss)
        for mask,s,S in through[e]:
            if left&mask!=mask or not all(cap[i] for i in S): continue
            for i in S: cap[i]-=1
            code.append(s)
            dfs(left^mask,loss+len(S)-1)
            code.pop()
            for i in S: cap[i]+=1
    dfs((1<<len(all_pairs))-1,0)
    assert not remaining,(t,q,next(iter(remaining),None))
    return total


def verify_colouring(t,q,z,ms,w):
    # Array of points' incident-long-line sets in the declared witness order.
    sizes=(5,)+(4,)*q+(3,)*t
    profiles=list(ms)
    for i,k in enumerate(sizes):
        left=k-sum(bool(s&(1<<i)) for s in ms)
        assert left>=0
        profiles.extend([1<<i]*left)
    assert len(profiles)+z==15
    profiles.extend([0]*z)
    longlines=[tuple(j for j,S in enumerate(profiles) if S>>i&1) for i in range(len(sizes))]
    assert tuple(map(len,longlines))==sizes
    lines=longlines+[p for p in combinations(range(15),2) if not profiles[p[0]]&profiles[p[1]]]
    assert len(lines)==len(w)==96-2*t-5*q
    assert all('a'<=c<='o' for c in w)
    owner=set(); seen=[set() for _ in range(15)]
    for S,c in zip(lines,w):
        for i in S:
            assert c not in seen[i],(t,q,z,ms,S,c)
            seen[i].add(c)
        for p in combinations(S,2):
            assert p not in owner,(t,q,z,ms,p)
            owner.add(p)
    assert len(owner)==105
    return sum(map(len,lines))


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=argparse.ArgumentParser(); p.add_argument('witnesses',type=Path)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--limit',type=int); g.add_argument('--profile',nargs=2,type=int,action='append')
    a=p.parse_args()
    targets=set(map(tuple,a.profile)) if a.profile else {
        (t,q) for t in range(a.limit) for q in range(a.limit-t) if 2*t+5*q>=13}
    records={p:[] for p in targets}
    for row in a.witnesses.read_text(encoding='ascii').splitlines():
        ts,qs,zs,codes,w=row.split(); t,q,z=map(int,(ts,qs,zs))
        ms=tuple(map(int,codes.split('.'))) if codes!='-' else ()
        assert (t,q) in targets and 0<=z<=10
        assert all(1<=m<(1<<(t+q+1)) and m.bit_count()>=2 for m in ms)
        assert ms==tuple(sorted(set(ms)))
        records[t,q].append((z,ms,w))
    total=Counter()
    for (t,q),rows in sorted(records.items()):
        n=t+q+1
        maps=[tuple(sum(1<<perm[i] for i in range(n) if m>>i&1) for m in range(1<<n))
              for a,b in product(permutations(range(1,q+1)),permutations(range(q+1,n)))
              for perm in [(0,*a,*b)]]
        remaining=set(); classes=Counter(); incidences=0
        for z,ms,w in rows:
            incidences+=verify_colouring(t,q,z,ms,w)
            orb={tuple(sorted(g[m] for m in ms)) for g in maps}
            assert ms==min(orb)
            orbit_rows={(z,x) for x in orb}
            assert remaining.isdisjoint(orbit_rows),(t,q,z,ms)
            remaining.update(orbit_rows); classes[z]+=1
        used=exact_domain(t,q,remaining)
        assert set(classes)==set(used)
        total.update({'orbits':sum(classes.values()),'labelled':sum(used.values()),
                      'pair_owners':105*sum(classes.values()),'colour_incidences':incidences})
        print(f'PASS t={t} q={q} m={96-2*t-5*q} orbits={dict(sorted(classes.items()))} labelled={dict(sorted(used.items()))}')
    print('PASS all:',dict(total))

if __name__=='__main__': main()
