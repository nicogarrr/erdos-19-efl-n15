#!/usr/bin/env python3
"""Generate every ordered long-line signature, then quotient by equal-size relabelling."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
import argparse
import sys


def list_profiles(limit):
    return [(t,q) for r in range(1,limit+1) for t in range(r)
            for q in [r-1-t] if 2*t+5*q>=13]


def make_tables(t,q):
    sizes=(5,)+(4,)*q+(3,)*t
    n=len(sizes)
    pointsets=tuple(tuple(i for i in range(n) if mask>>i&1) for mask in range(1<<n))
    pairs={p:1<<i for i,p in enumerate(combinations(range(n),2))}
    owned=tuple(sum(pairs[p] for p in combinations(S,2)) for S in pointsets)
    loss=tuple(max(0,len(S)-1) for S in pointsets)
    return sizes, pointsets, owned, loss


def labelled(t,q):
    sizes, ps, owned, loss = make_tables(t,q)
    minloss=max(0,sum(sizes)-15)
    small=[s for s in range(len(ps)) if len(ps[s])==2]
    large=[s for s in range(len(ps)) if len(ps[s])>=3]
    capacity=list(sizes)
    code=[]
    def admissible(s): return all(capacity[i]>0 for i in ps[s])
    def push(s):
        code.append(s)
        for i in ps[s]: capacity[i]-=1
    def pop(s):
        for i in ps[s]: capacity[i]+=1
        assert code[-1]==s
        code.pop()
    def choose_small(j, dup, room):
        if dup>=minloss: yield tuple(sorted(code))
        for k in range(j,len(room)):
            s=room[k]
            if admissible(s):
                push(s)
                yield from choose_small(k+1,dup+1,room)
                pop(s)
    def choose_large(j, used, dup):
        room=[s for s in small if not used&owned[s] and admissible(s)]
        if dup+len(room)<minloss: return
        yield from choose_small(0,dup,room)
        for k in range(j,len(large)):
            s=large[k]
            if not used&owned[s] and admissible(s):
                push(s)
                yield from choose_large(k+1,used|owned[s],dup+loss[s])
                pop(s)
    yield from choose_large(0,0,0)


def representative_codes(t,q):
    sizes, ps, _, loss=make_tables(t,q)
    group=[tuple(sum(1<<p[i] for i in S) for S in ps)
           for a,b in product(permutations(range(1,q+1)),permutations(range(q+1,q+t+1)))
           for p in [(0,*a,*b)]]
    covered=set(); hits=Counter()
    for ms in labelled(t,q):
        z=15-sum(sizes)+sum(loss[s] for s in ms)
        hits[z]+=1
        if ms not in covered:
            orbit={tuple(sorted(g[s] for s in ms)) for g in group}
            assert covered.isdisjoint(orbit)
            covered.update(orbit)
            yield z,min(orbit)
    assert len(covered)==sum(hits.values())
    print(f'labelled (t,q)={(t,q)} by z: {dict(sorted(hits.items()))}', file=sys.stderr)


def literal(t,q,code):
    sizes,ps,_,_=make_tables(t,q)
    # This is only for isolated conversion, not for tight inner loops.
    return complete(sizes,ps,code)


def complete(sizes,ps,code):
    output=[[] for _ in sizes]; pt=0
    for s in code:
        for i in ps[s]: output[i].append(pt)
        pt+=1
    for line,k in zip(output,sizes):
        assert len(line)<=k
        end=pt+k-len(line)
        line.extend(range(pt,end)); pt=end
    assert pt<=15
    owned=set()
    for line in output:
        for p in combinations(line,2):
            assert p not in owned
            owned.add(p)
    output.extend(p for p in combinations(range(15),2) if p not in owned)
    return output


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=argparse.ArgumentParser(); p.add_argument('--limit',type=int,default=6)
    p.add_argument('--profile',nargs=2,type=int,action='append')
    p.add_argument('--input',help='separate producer stdin file')
    args=p.parse_args()
    cases=[]
    for t,q in args.profile or list_profiles(args.limit):
        for z,ms in sorted(representative_codes(t,q)):
            cases.append((t,q,z,ms))
    if not args.input:
        for t,q,z,ms in cases: print(t,q,z,'.'.join(map(str,ms)) or '-')
        return
    from functools import lru_cache
    tables=lru_cache(None)(make_tables)
    with open(args.input,'w',encoding='ascii') as f:
        print(len(cases), file=f)
        for t,q,z,ms in cases:
            sizes,ps,_,_=tables(t,q)
            lines=complete(sizes,ps,ms)
            print(len(lines),file=f)
            for S in lines: print(len(S),*S,file=f)
    for t,q,z,ms in cases: print(t,q,z,'.'.join(map(str,ms)) or '-')

if __name__=='__main__': main()
