#!/usr/bin/env python3
"""m=16 high-defect literal controls: sample, not census."""
from collections import Counter, defaultdict
from itertools import combinations, product, permutations, combinations_with_replacement
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types
AL,BL=set(A),set(B); NANC=set(range(13))

def run(T,L):
    whole=complete(ALL,[A,B,*T,*L]); d={v:5-sum(v in e for e in T) for v in ALL}
    co={}; used=[set() for _ in ALL]; mark=defaultdict(set)
    def add(e,c):
        assert e not in co and all(c not in used[v] for v in e),(e,c)
        co[e]=c
        for v in e:used[v].add(c)
    def keep(e):return set(ALL).difference(*(used[v] for v in e))
    AB=[e for e in whole if len(e)==2 and e[0] in AL and e[1] in BL]
    WW=[e for e in whole if len(e)==2 and e[0] in W]
    H={w:[e for e in whole if len(e)==2 and e[0] not in W and e[1]==w] for w in W}
    N={w:{e[0] for e in H[w]} for w in W}
    C={w:[e for e in T if e[0] in N[w] and e[1] in N[w]] for w in W}
    a=max(A+B,key=lambda x:d[x]); assert d[a] in (4,5)
    own=13 if a in AL else 14; opp=27-own; names=lambda x: 13 if x in AL else 14
    big=sorted((w for w in W if d[w]>=3),key=lambda w:(-d[w],w)); small=sorted(w for w in W if d[w]==2)
    rem=[e for e in AB if a not in e]; cov=Counter(x for e in rem for x in e)
    b=next((x for x in A+B if cov[x]==4),None)
    if d[a]==4:
        typ='D4_one' if b is None else ('D4_same' if names(a)==names(b) else 'D4_cross')
    else:
        typ='D5_one' if b is None else ('D5_same' if names(a)==names(b) else 'D5_cross')
    triangle_opp=next((x for x in A+B if cov[x]==3 and names(x)!=names(a)),None) if typ=='D5_one' else None
    if typ=='D4_one' and any(d[w]==3 and a not in N[w] for w in big):
        w=next(w for w in big if d[w]==3 and a not in N[w]);big=[w]+[x for x in big if x!=w]
    if typ=='D4_one' and sorted(d[w] for w in big)==[3,4]:big=sorted(big,key=lambda w:d[w])
    if typ=='D4_cross' and any(a not in N[w] for w in big):
        w=next(w for w in big if a not in N[w]);big=[w]+[x for x in big if x!=w]
    opts=[]
    def choices(x,limit=5):return [w for w in W if d[w]<=limit and x in N[w]]
    def triples_intersection():return set.intersection(*map(set,L)) if len(L)==2 else set()
    intersection=triples_intersection()
    def record(spec):
        if len({w for x,w,c in spec})!=len(spec):return
        for lc in permutations((13,14,12),len(L)):
            if typ=='D4_one' and any(d[w]==4 for w in big) and 12 in lc:continue
            if not all(all(w not in e or lc[j]!=c for j,e in enumerate(L)) for x,w,c in spec):continue
            opts.append((sum(d[w]!=1 for x,w,c in spec),sum(d[w] for x,w,c in spec),12 in lc,spec,lc))
    if typ=='D4_one':
        for u in choices(a,2):record(((a,u,opp),))
    elif typ.startswith('D4'):
        for u,v in product(choices(a,2),choices(b,2)):record(((a,u,opp),(b,v,27-names(b))))
    elif typ=='D5_one':
        for u in choices(a,1):
            for v in W:
                for x in sorted(N[v]):
                    if names(x)!=opp or x==triangle_opp:continue
                    if d[v]>=4:continue  # there is a valid singleton or a lower hub
                    record(((a,u,opp),(x,v,own)))
    elif typ=='D5_same':
        for u,v in product(choices(a,1),choices(b,2)):
            for z in small:
                if z in intersection:continue
                for x in sorted(N[z]):
                    if names(x)==opp:record(((a,u,opp),(b,v,opp),(x,z,own)))
    else:
        assert typ=='D5_cross'
        zpool=small or big
        for u,v,z in product(choices(a,2),choices(b,2),zpool):
            if u in intersection:continue
            for x in sorted(N[z]):
                if names(x)==opp and x!=b:record(((a,u,opp),(b,v,own),(x,z,own)))
    assert opts,(typ,d,N,L)
    _,_,uses_gamma,spec,colors=min(opts)
    pre=set()
    if typ.startswith('D5'):
        b0,alpha_w,_=spec[-1]
        for w in big:
            if d[w]==4 and typ=='D5_one':
                pre.update([e for e in C[w] if a not in e][:5])
            if d[w]==5 and w==alpha_w:
                excluded={a,b0} | ({b} if typ=='D5_cross' else set())
                pre.update([e for e in C[w] if not (set(e[:2])&excluded)][:5])
    elif typ=='D4_one' and any(d[w]==4 for w in big):
        pre.update(C[next(w for w in big if d[w]==4)][:13]);assert not uses_gamma
    elif any(d[w]==3 and a not in N[w] for w in big):
        pre.update(C[next(w for w in big if d[w]==3 and a not in N[w])][:6])
    add(A,13);add(B,14)
    split=next((w for w in big if typ=='D4_cross' and d[w]==4 and a not in N[w] and b not in N[w]),None)
    if split is not None:
        zones=[w for w in W if w!=split]
        for i,w in enumerate(zones):
            edges=[e for e in T if e[2]==w]; assert 3<=len(edges)<=4
            pal=set(range(4*(i//2),4*(i//2+1)))
            for e in edges:used[e[0]].update(set(ALL)-pal)
            # All first coordinates in these matchings are distinct. Use a local SDR,
            # then clear the temporary palette exclusions by keeping only true colors.
            out=search(edges,used); co.update(out)
            for e in edges:used[e[0]].intersection_update({k for f,k in co.items() if e[0] in f})
        add(next(e for e in T if e[2]==split),8)
    if uses_gamma:
        affected=set(L[colors.index(12)]); assert len(pre)<=6
        affected_route=sorted([e for e in T if e[2] in affected],key=lambda e:(d[e[2]],e))
    else:affected_route=[]
    for i,e in enumerate(sorted(pre)):add(e,i)
    for e in affected_route:
        if e not in co:add(e,min(keep(e)&set(range(12))))
    for e in T:
        if e not in co:add(e,min(keep(e)&NANC))
    for e,c in zip(L,colors):add(e,c)
    for _,w,c in spec:used[w].add(c)
    co.update(search(WW,used))
    for x,w,c in spec:used[w].remove(c);add((x,w),c)
    locked={w for x,w,c in spec if w in small}
    assert typ.startswith('D5') or all(d[w]<=2 for x,w,c in spec)
    forced=sorted(locked);free=[w for w in small if w not in locked]; order=big+forced+free
    need_witness=typ.startswith('D4') or typ in ('D5_same','D5_cross') or (typ=='D5_one' and len(small)==4)
    if need_witness and free:
        blocked={x for x,w,c in spec}
        pool=[sorted(N[w]-blocked) for w in free]
        other=BL if a in AL else AL
        if typ in ('D4_same','D4_cross','D5_same','D5_cross') or (typ=='D4_one' and big):
            restricted=[sorted(set(P)&other) for P in pool]
            cert=next((P for P in product(*restricted) if len(set(P))==len(P)),None)
            if cert is None:
                assert typ=='D4_cross'
                cert=next(P for P in product(*pool) if len(set(P))==len(P) and sum(x not in other for x in P)<=1)
        else:cert=next(P for P in product(*pool) if len(set(P))==len(P))
        for w,x in zip(free,cert):
            for v in order[:order.index(w)]:
                if x in N[v]:mark[(x,v)].add(27-names(x))
    def hub(w):
        E=[e for e in H[w] if e not in co]; C0={e:sorted(keep(e)-mark[e]) for e in E}
        E.sort(key=lambda e:(len(C0[e]),e))
        def rec(i,S,out):
            if i==len(E):return out
            for c in C0[E[i]]:
                if c not in S:
                    z=rec(i+1,S|{c},out+[c])
                    if z is not None:return z
            return None
        z=rec(0,set(),[]);assert z is not None,(typ,spec,w,E,C0)
        for e,c in zip(E,z):add(e,c)
    for w in order:hub(w)
    for w in W:
        if d[w]==1:hub(w)
    for e in AB:
        assert len(keep(e))>=3+(a in e or (b is not None and b in e)),(typ,e,keep(e))
    if d[a]==5:
        b0,w0,c0=spec[-1];assert len(keep(tuple(sorted((a,b0)))))>=5
    co.update(search(AB,used));literal(whole,co)
    return typ+'_W_'+''.join(map(str,sorted((d[w] for w in W if d[w]),reverse=True)))+('_hub_alpha' if d[a]==5 and d[spec[-1][1]]>1 else '')+('_gamma' if uses_gamma else '')+('_split4' if split is not None else '')

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261225); idx=defaultdict(list); counts=Counter()
    parts=[q for q in combinations_with_replacement(range(6),5) if sum(q)==9]
    for full in (f0,f1):
        by={w:[e for e in full if e[2]==w] for w in W}
        for part in parts:
            for _ in range(2500):
                pat=rng.sample(list(part),len(W))
                omit=tuple(e for w,c in zip(W,pat) for e in rng.sample(by[w],c))
                D=Counter(v for e in omit for v in e)
                a=max(A+B,key=lambda x:D[x]);
                if D[a]<4:continue
                Z=Counter(v for e in omit if a not in e for v in e)
                b=next((x for x in A+B if Z[x]==4),None)
                shape=tuple(tuple(sorted(D[v] for v in g)) for g in (A,B,W)); key=(shape,(a in AL,b is None,b in AL))
                if len(idx[key])<32:idx[key].append((full,omit))
    torsos=sorted(w_types())
    fixture=set()
    base=tuple((a,b,W[(a+b)%4]) for a in A[1:] for b in B[1:])
    for P in permutations(B[1:]):
        for exceptional in (None,(A[0],B[0],W[-1]),(A[1],B[0],W[-1])):
            for removed in (None,) if exceptional is None else rng.sample(list(base),3):
                match=[(a,b) for a,b in zip(A[1:],P) if exceptional is None or a!=exceptional[0]]
                for k in range(len(match)+1):
                    for S in combinations(match,k):
                        T=tuple(sorted((a,b,W[-1] if (a,b) in S else w) for a,b,w in base if (a,b,w)!=removed))
                        fixture.add(T if exceptional is None else tuple(sorted(T+(exceptional,))))
    # Opposite triangle at B[0] with h=5: the singleton containing its transversal gives a valid b0.
    for ap in A[1:]:
        for source in W[:-1]:
            removal=next(e for e in base if e[0]==ap and e[2]==source)
            T=[(x,y,W[-1] if w==source else w) for x,y,w in base if (x,y,w)!=removal]
            fixture.add(tuple(sorted(T+[(ap,B[0],W[-1])])))
    for full in (f0,f1):
        fixture.update(tuple(sorted([e for e in full if e[0] in A[2:]]+[e0])) for e0 in full if e0[0]==A[1])
    for z in torsos:
        L=[tuple(W[i] for i in e) for e in z]
        for fixture_T in sorted(fixture):counts[run(fixture_T,L)]+=1
        for states in idx.values():
            for full,omit in rng.sample(states,min(3,len(states))):
                T=[e for e in full if e not in omit]; counts[run(T,L)]+=1
                for j,e in enumerate(T):
                    repl=next(((e[0],e[1],w) for w in W if w!=e[2] and all(j==i or len(set(q)&{e[0],e[1],w})<=1 for i,q in enumerate(T))),None)
                    if repl is not None:counts[run(T[:j]+[repl]+T[j+1:],L)]+=1;break
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(counts.values()),'sampled_defect_signatures_and_marked_variants':len(idx),'torsos':len(torsos),'explicit_four_by_four_transversal_fixtures':len(fixture),'branches':dict(sorted(counts.items())),'scope':'maximum private defect 4 or 5; sampled literal controls only, two Latin sources, compatible replacements, and explicit 4x4 fixtures, not a census'},indent=2))

if __name__=='__main__':main()
