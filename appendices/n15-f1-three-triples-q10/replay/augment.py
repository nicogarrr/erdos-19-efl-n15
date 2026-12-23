#!/usr/bin/env python3
"""Complete a next F1 layer by adding one long line to each exact parent orbit."""
from itertools import combinations, permutations, product
from functools import lru_cache
from pathlib import Path
from collections import Counter
import argparse, sys
import domain


@lru_cache(maxsize=None)
def positions(m):
    return tuple(i for i in range(m.bit_length()) if m>>i&1)


@lru_cache(maxsize=100000)
def canon(t,q,signature):
    n=t+q+1
    incident=[[] for _ in range(n)]
    for m in signature:
        S=positions(m)
        for i in S: incident[i].append(S)
    def refine(colours):
        while True:
            keys=[(colours[i],tuple(sorted(tuple(sorted(colours[j] for j in S)) for S in x)))
                  for i,x in enumerate(incident)]
            rank={a:i for i,a in enumerate(sorted(set(keys)))}
            new=tuple(rank[a] for a in keys)
            if new==colours: return colours
            colours=new
    def image(order):
        mapi=[0]*n
        for j,i in enumerate(order): mapi[i]=1<<j
        return tuple(sorted(sum(mapi[i] for i in positions(m)) for m in signature))
    def visit(colours):
        colours=refine(colours)
        groups=[tuple(i for i in range(n) if colours[i]==j) for j in range(max(colours)+1)]
        if n<=10:
            return min(image(tuple(x for g in order for x in g))
                       for order in product(*(permutations(g) for g in groups)))
        candidates=[(len(g),i,g) for i,g in enumerate(groups) if len(g)>1]
        if not candidates: return image(tuple(g[0] for g in groups))
        _,c,G=min(candidates)
        return min(visit(tuple(j+(j>c or (j==c and i!=v)) for i,j in enumerate(colours))) for v in G)
    return visit((0,)+(1,)*q+(2,)*t)


def parent_rows(path, t, q):
    for row in path.read_text(encoding='ascii').splitlines():
        st,sq,z,ms,_=row.split()
        if (int(st),int(sq))==(t,q):
            yield int(z),tuple(map(int,ms.split('.'))) if ms!='-' else ()


def children(t,q,rows):
    pt=t-1 if t else 0; pq=q if t else q-1
    k=3 if t else 4
    sizes=(5,)+(4,)*pq+(3,)*pt
    add=1<<len(sizes)
    def selections(s, h, z):
        masks=tuple(s)+tuple(1<<i for i,a in enumerate(sizes)
                             if sum(bool(m>>i&1) for m in s)<a)
        chosen=[]
        def run(j,used):
            e=k-len(chosen)
            if e<=z:
                old=set(chosen)
                out=tuple(v for v in s if v not in old)+tuple(v|add for v in chosen)
                assert h+e<=15
                yield z-e,canon(t,q,tuple(sorted(out)))
            if e==0: return
            for i in range(j,len(masks)):
                m=masks[i]
                if used&m: continue
                chosen.append(m)
                yield from run(i+1,used|m)
                chosen.pop()
        return run(0,0)
    result=set(); n=0
    for z,ps in rows:
        n+=1
        result.update(selections(ps,15-z,z))
    assert n>0
    print(f'parents={n} children={len(result)} by z={dict(sorted(Counter(z for z,_ in result).items()))}',file=sys.stderr)
    return sorted(result)


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=argparse.ArgumentParser(); p.add_argument('t',type=int); p.add_argument('q',type=int)
    p.add_argument('parent',type=Path); p.add_argument('--input',type=Path)
    p.add_argument('--window',nargs=2,type=int)
    a=p.parse_args(); t,q=a.t,a.q
    rows=parent_rows(a.parent,t-1 if t else t,q if t else q-1)
    if a.window is not None:
        from itertools import islice
        lo,hi=a.window; assert 0<=lo<hi
        rows=islice(rows,lo,hi)
    cases=children(t,q,rows)
    if a.input:
        sizes,ps,*_=domain.make_tables(t,q)
        with a.input.open('w',encoding='ascii') as f:
            print(len(cases),file=f)
            for _,ms in cases:
                lines=domain.complete(sizes,ps,ms)
                print(len(lines),file=f)
                for S in lines: print(len(S),*S,file=f)
    for z,ms in cases: print(t,q,z,'.'.join(map(str,ms)) or '-')

if __name__=='__main__': main()
