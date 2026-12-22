#!/usr/bin/env python3
"""Literal controls for the defect-five proof, not an enumeration of all spaces."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types

def proof_run(T,L):
    whole=complete(ALL,[A,B,*T,*L]); D={v:5-sum(v in e for e in T) for v in ALL}
    co={}; used=[set() for _ in ALL]
    def add(e,c):
        assert all(c not in used[v] for v in e), (e,c)
        co[e]=c
        for v in e:used[v].add(c)
    def keep(e):return set(ALL).difference(*(used[v] for v in e))
    AB=[e for e in whole if len(e)==2 and any(v in A for v in e) and any(v in B for v in e)]
    WW=[e for e in whole if len(e)==2 and all(v in W for v in e)]
    WP=[e for e in whole if len(e)==2 and sum(v in W for v in e)==1]
    add(A,13);add(B,14)
    private=next((v for v in A+B if D[v]>=4),None)
    wide=next((w for w in W if D[w] in (3,4)),None)
    C=set()
    if private is None and wide is not None:
        N={v for e in WP if wide in e for v in e if v!=wide}
        core=[e for e in T if e[0] in N and e[1] in N]
        assert len(core)<=13
        C=set(range(len(core)))
        for i,e in enumerate(core):add(e,i)
    for e in T:
        if e not in co:add(e,min(keep(e)&set(range(13))))
    if private is not None:
        own=13 if private in A else 14;opp=27-own
        local=[v for e in WP if private in e for v in e if v in W and D[v]==1]
        if len(L)==2 and all(w in L[1] for w in local):L=L[::-1]
        for e,c in zip(L,[own,opp]):add(e,c)
        wa=next((w for w in local if own not in used[w]),None) if D[private]==5 else None
        wo=next(w for w in local if w!=wa and opp not in used[w]); tags={wo:opp}
        if D[private]==5:
            assert wa is not None
            tags[wa]=own
        for w,c in tags.items():used[w].add(c)
        co.update(search(WW,used))
        for w,c in tags.items():used[w].remove(c)
        e=tuple(sorted((private,wo)));assert e in WP;add(e,opp)
        if D[private]==4:
            co.update(search([e for e in WP if wo in e and e not in co],used))
            big=next((w for w in W if D[w]==2),None)
            if big is not None:
                co.update(search([e for e in WP if big in e],used))
            for w in W:co.update(search([e for e in WP if w in e and e not in co],used))
        else:
            co.update(search([e for e in WP if private in e and e not in co],used))
            e=next(e for e in WP if wa in e and private not in e);add(e,own)
            for w in W:co.update(search([e for e in WP if w in e and e not in co],used))
        aa=[e for e in AB if private in e]; co.update(search(aa,used))
        co.update(search([e for e in AB if e not in co],used));literal(whole,co)
        return 'private_'+str(D[private])
    for e,c in zip(L,(13,14)):add(e,c)
    co.update(search(WW,used)); hubs=sorted([w for w in W if D[w]>=2],key=lambda w:(D[w],w))
    fork='W_'+''.join(map(str,sorted((D[w] for w in W if D[w]),reverse=True)))
    if len(hubs)==2 and D[hubs[0]]==2 and D[hubs[1]]==3:
        Q0=[e for e in WP if hubs[0] in e]; shared={v for e in Q0 for v in e if v not in W}&{v for e in WP if hubs[1] in e for v in e if v not in W}
        fork+='_shared_'+str(len(shared))
        if len(shared)==4:
            e=next(e for e in Q0 if keep(e)-C);add(e,min(keep(e)-C))
        co.update(search([e for e in Q0 if e not in co],used))
        co.update(search([e for e in WP if hubs[1] in e],used))
    else:
        co.update(search([e for e in WP if any(w in e for w in hubs)],used))
    for w in W:co.update(search([e for e in WP if w in e and e not in co],used))
    assert all(len(keep(e))>=3 for e in AB)
    co.update(search(AB,used));literal(whole,co)
    return fork


def main():
    full0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));full1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20251221); idx=defaultdict(list); counts=Counter()
    for full in (full0,full1):
        for omit in combinations(full,5):
            Z=Counter(v for e in omit for v in e)
            shape=tuple(tuple(sorted(Z[v] for v in g)) for g in (A,B,W))
            shared=0
            if tuple(sorted(Z[v] for v in W))==(0,0,0,2,3):
                Y=[w for w in W if Z[w]]
                sets=[{v for e in omit if w in e for v in e if v not in W} for w in Y]
                shared=len(set.intersection(*sets))
            idx[(shape,shared)].append((full,omit))
    for z in sorted(w_types()):
        L=[tuple(W[i] for i in e) for e in z]
        for states in idx.values():
            for full,omit in rng.sample(states,min(3,len(states))):
                T=[e for e in full if e not in omit]
                counts[proof_run(T,L)]+=1
                for j,e in enumerate(T):
                    repl=next(((e[0],e[1],w) for w in W if w!=e[2] and all(j==i or len(set(q)&{e[0],e[1],w})<=1 for i,q in enumerate(T))),None)
                    if repl is not None:
                        counts[proof_run(T[:j]+[repl]+T[j+1:],L)]+=1;break
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(counts.values()),'sampled_defect_signatures_and_marked_variants':len(idx),'branches':dict(sorted(counts.items())),'scope':'literal controls only, with two Latin arrays and compatible single-triple replacements'},indent=2))

if __name__=='__main__':main()
