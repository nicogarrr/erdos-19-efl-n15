#!/usr/bin/env python3
"""Checks an explicit certificate and literal 15-point extensions; no coloring search."""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path

V=tuple(range(7)); PERMS=list(permutations(V)); PAIR=set(combinations(V,2))
OPT=set(combinations(V,3))|set(combinations(V,4))

def move(e,p):return tuple(sorted(p[v] for v in e))

def fam(seq):return frozenset(map(tuple,seq))

def edges(s):return set(combinations(s,2))

def complete(V,L):
    pp=set(combinations(V,2)); out=list(L)
    for s in L:
        E=edges(s); assert E<=pp; pp-=E
    return out+sorted(pp)

def literal(co,n,k):
    seen=set(); pairs=Counter()
    for e,c in co.items():
        assert c in range(k)
        pairs.update(combinations(e,2))
        for a in e:
            assert (a,c) not in seen
            seen.add((a,c))
    assert pairs==Counter(combinations(range(n),2))

def extension(coords,x,w,T,co,alpha,beta,f,mixed):
    # X remains points 0..6. A=7..10 and B=11..14; identify x via input.
    A=range(7,11); B=range(11,15); W=sorted(set(coords)-{x})
    aa=tuple(sorted((x,*A))); bb=tuple(sorted((x,*B)))
    block=(w,A[0],B[0]); assert w!=x
    result=dict(co)
    result[aa]=alpha
    for i,v in enumerate(W):
        for u in [*A,*B]:
            if not (mixed and v==w and u in (A[0],B[0])):
                result[v,u]=7+(u-7+i)%8
    if beta is None:
        v=next(q for q in W if q!=w and co[tuple(sorted((q,x)))]!=f)
        pair=tuple(sorted((v,x))); beta=result[pair]
        result[pair],result[v,A[0]]=result[v,A[0]],beta
    result[bb]=beta
    rest=iter(sorted(set(range(7))-{alpha,beta,f}))
    palette=[f,next(rest),next(rest),next(rest)]
    for u in A:
        for v in B:
            if not (mixed and (u,v)==(A[0],B[0])):
                result[u,v]=palette[(u-A[0]+v-B[0])%4]
    if mixed:result[block]=f
    large=[aa,bb,*T]+([block] if mixed else [])
    assert set(result)==set(complete(range(15),large))
    literal(result,15,15)


def main():
    table=json.loads(Path(__file__).with_name('torso7-certificate.json').read_text())
    types=[fam(e['long']) for e in table]
    assert len(set(types))==len(types) and types[0]==frozenset()
    covered=set(); arcs=0; reached={0}; pair_runs=0; normalized=0; packed=set()
    for i,(row,base) in enumerate(zip(table,types)):
        assert i in reached
        assert base<=OPT
        autom=[p for p in PERMS if frozenset(move(e,p) for e in base)==base]
        iso={frozenset(move(e,p) for e in base) for p in PERMS}
        assert not (packed & iso)
        packed |= iso
        es=complete(V,list(map(tuple,row['long'])))
        assert len(es)==len(set(es))
        candidates={e for e in OPT if all(len(set(e)&set(b))<=1 for b in base)}
        covered.clear()
        for e,j,p in row['children']:
            e=tuple(e); assert e in candidates
            assert sorted(p)==list(V) and j>i
            assert frozenset(move(b,p) for b in base|{e})==types[j]
            orb={move(e,q) for q in autom}; assert not covered&orb
            covered |= orb; arcs+=1; reached.add(j)
        assert covered==candidates
        used=set()
        for x,w,word in row['witnesses']:
            assert x in V and w in V and x!=w
            xd=sum(x in e for e in es)
            z=[(x,7),(w,7)] if xd==6 else [(x,7),(x,8),(w,7,8)]
            assign=list(map(int,word)); assert len(assign)==len(es)+len(z)
            cc=dict(zip(es+z,assign))
            seen=set()
            for e,c in cc.items():
                assert c in range(7)
                for a in e:
                    assert (a,c) not in seen
                    seen.add((a,c))
            basecolors={e:cc[e] for e in es}; literal(basecolors,7,7)
            alpha=assign[len(es)]; f=assign[-1]; beta=None if xd==6 else assign[-2]
            orbit={}
            for p in autom:orbit.setdefault((p[x],p[w]),p)
            assert not used&set(orbit)
            for (u,v),p in sorted(orbit.items()):
                rel={move(e,p):c for e,c in basecolors.items()}
                extension(V,u,v,base,rel,alpha,beta,f,False)
                extension(V,u,v,base,rel,alpha,beta,f,True)
                pair_runs+=1
            used.update(orbit); normalized+=1
        assert used==set(permutations(V,2))
    assert reached==set(range(len(types)))
    print(json.dumps({'status':'PASS','seven_point_types':len(types),'augmentation_orbits':arcs,'marked_pair_orbits':normalized,'marked_pair_controls':pair_runs,'literal_15_point_colorings':2*pair_runs,'scope':'exact torso types; 15-point colorings are controls, not a census'},indent=2))

if __name__=='__main__':main()
