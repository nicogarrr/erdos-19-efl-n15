#!/usr/bin/env python3
"""m=17 high-defect literal controls: sample, not census."""
from collections import Counter, defaultdict
from itertools import combinations, product, permutations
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
    b=next((x for x in A+B if cov[x]==4),None) if d[a]==4 else None
    typ='D5' if d[a]==5 else ('D4_one' if b is None else ('D4_same' if names(a)==names(b) else 'D4_cross'))
    triangle_opp=next((x for x in A+B if cov[x]==3 and names(x)!=names(a)),None) if d[a]==5 else None
    specs=[]
    for u in W:
        if a not in N[u]:continue
        if d[a]==5 and d[u]!=1:continue
        if b is None and d[a]==4:specs.append(((a,u,opp),));continue
        for v in W:
            if v==u or (b is not None and b not in N[v]):continue
            if d[a]==5:
                Bpref=[x for x in sorted(N[v]) if names(x)==opp and x!=triangle_opp]
                if not Bpref:continue
                B0=Bpref[0]
                specs.append(((a,u,opp),(B0,v,own)))
            else:specs.append(((a,u,opp),(b,v,27-names(b))))
    opts=[]
    for s in specs:
        for lc in permutations((13,14,12),len(L)):
            if not all(all(w not in e or lc[j]!=c for j,e in enumerate(L)) for x,w,c in s):continue
            opts.append((sum(d[w]!=1 for x,w,c in s),max(d[w] for x,w,c in s),12 in lc,s,lc))
    _,_,uses_gamma,spec,colors=min(opts)
    pre=set()
    for w in big:
        if d[a]==5 and d[w]==4:
            second_x,second_w,_=spec[1]
            pre.update([e for e in C[w] if a not in e and (second_w!=w or second_x not in e)][:6 if second_w==w else 5])
        if typ=='D4_one' and d[w]==4:
            pre.update(C[w][:13]); assert not uses_gamma
        if typ=='D4_cross' and d[w]==5:
            pre.update([e for e in C[w] if a not in e and b not in e][:5]);assert len(pre)==5
        if d[w]==3 and not (set([a]+([b] if b is not None else []))&N[w]):
            pre.update(C[w][:6])
    add(A,13);add(B,14)
    split=next((w for w in big if typ=='D4_cross' and d[w]==4 and a not in N[w] and b not in N[w]),None)
    if split is not None:
        zones=[w for w in W if w!=split]
        for i,w in enumerate(zones):
            edges=[e for e in T if e[2]==w]; assert len(edges)==4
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
    locked={w for x,w,c in spec if d[w]>=2 and w in small}
    assert d[a]==5 or all(d[w]<=2 for x,w,c in spec)
    forced=sorted(locked);free=[w for w in small if w not in locked]; order=big+forced+free
    if d[a]==4 and free:
        blocked={x for x,w,c in spec}
        pool=[sorted(N[w]-blocked) for w in free]
        if big or typ in ('D4_same','D4_cross'):
            other=BL if a in AL else AL
            pool=[sorted(set(P)&other) for P in pool]
        cert=next(P for P in product(*pool) if len(set(P))==len(P))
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
        b0,w0,c0=spec[1];assert len(keep(tuple(sorted((a,b0)))))>=5
    co.update(search(AB,used));literal(whole,co)
    return typ+'_W_'+''.join(map(str,sorted((d[w] for w in W if d[w]),reverse=True)))+('_hub_alpha' if d[a]==5 and d[spec[1][1]]>1 else '')+('_gamma' if uses_gamma else '')

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261225); idx=defaultdict(list); counts=Counter()
    for full in (f0,f1):
        for omit in combinations(full,8):
            D=Counter(v for e in omit for v in e)
            a=max(A+B,key=lambda x:D[x]);
            if D[a]<4:continue
            Z=Counter(v for e in omit if a not in e for v in e)
            b=next((x for x in A+B if Z[x]==4),None) if D[a]==4 else None
            shape=tuple(tuple(sorted(D[v] for v in g)) for g in (A,B,W)); key=(shape,(a in AL,b is None,b in AL))
            if len(idx[key])<64:idx[key].append((full,omit))
    torsos=sorted(w_types())
    fixture=set()
    base=tuple((a,b,W[(a+b)%4]) for a in A[1:] for b in B[1:])
    for exceptional in ((A[0],B[0],W[-1]),(A[1],B[0],W[-1])):
        for P in permutations(B[1:]):
            match=[(a,b) for a,b in zip(A[1:],P) if a!=exceptional[0]]
            for k in range(len(match)+1):
                for S in combinations(match,k):
                    fixture.add(tuple(sorted((a,b,W[-1] if (a,b) in S else w) for a,b,w in base))+(exceptional,))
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
