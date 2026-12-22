#!/usr/bin/env python3
"""Certificate and literal controls for disjoint anchors and distinct W centers."""
from pathlib import Path
from itertools import combinations, permutations
import json
from check_literal import assign, complete, literal
from verify_torso7_four import ab

D=Path(__file__).parent
P5=list(permutations(range(5)))
G=[tuple(5*a[i//5]+b[i%5] for i in range(25)) for a in P5 for b in P5]
G += [tuple(5*(v%5)+v//5 for v in m) for m in G]

def move(e,p):return tuple(sorted(p[i] for i in e))

def w_types():
    L=sorted([e for k in (3,4) for e in combinations(range(5),k)])
    return {(),*((e,) for e in L),*((e,f) for e,f in combinations(L,2) if len(set(e)&set(f))<=1)}

def small_scope():
    # Non-concentrated current transversals; deterministic literal fixtures.
    n=0; A=range(5); B=range(5,10); W=range(10,15)
    diagrams=([0],[0,6],[0,1,7],[0,1,2,7],[0,5,9,12],[0,5,10,15])
    for wlong in sorted(w_types()):
        L=[tuple(10+i for i in e) for e in wlong]; EX=complete(W,L)
        for j,S in enumerate(diagrams):
            rows=sorted({i//4 for i in S}); cols=sorted({i%4 for i in S})
            assert max(rows+cols)<4
            tab=ab(S); s=len(S)
            for Q in combinations(W,s):
                if (sum(Q)+j)%3:continue
                ff=[(w,15) for w in Q]; cw=assign(EX+ff,5)
                F={w:cw[w,15] for w in Q}
                mapc={tab[i]:F[w] for w,i in zip(Q,S)}
                mapc.update(zip([i for i in range(5) if i not in mapc],sorted(set(range(5))-set(mapc.values()))))
                # Recover row/column labels for the fixed 4x4 template.
                # A 5-color sum template lives in the earlier table list.
                from verify_torso7_four import COLS,OTHER
                lab=next((tuple(map(int,a)),tuple(map(int,b))) for a,BB in [('0123',COLS),('0124',OTHER)] for b in BB if tuple((int(i)+int(k))%5 for i in a for k in b)==tab)
                idxA=(*lab[0],*sorted(set(range(5))-set(lab[0])))
                idxB=(*lab[1],*sorted(set(range(5))-set(lab[1])))
                T=[(i//4,5+i%4,w) for i,w in zip(S,Q)]
                E=complete(range(15),[tuple(A),tuple(B),*L,*T]);co={tuple(A):10,tuple(B):5}
                for e in E:
                    if e in co:continue
                    if e in EX:co[e]=cw[e];continue
                    a=next((x for x in e if x in A),None);b=next((x for x in e if x in B),None);w=next((x for x in e if x in W),None)
                    if a is not None and b is not None:co[e]=mapc[(idxA[a]+idxB[b-5])%5]
                    elif a is not None:co[e]=5+(a+w-10)%5
                    else:co[e]=10+(b-5+w-10)%5
                literal(E,co);n+=1
    return n

def main():
    tab=json.loads((D/'disjoint5-mod15-candidate.json').read_text()); done=set(); total=0
    Wt=w_types()
    for S,reps,remainder in tab:
        assert not remainder
        S=tuple(S); orb={move(S,p) for p in G}; assert not (orb&done); done|=orb
        auto=[tuple(S.index(p[i]) for i in S) for p in G if move(S,p)==S]; mark=set()
        for T,A,B,c,d,trans,C in reps:
            T=tuple(map(tuple,T)); assert T in Wt
            J={tuple(sorted(move(e,p) for e in T)) for p in auto};assert not mark&J;mark|=J
            assert len(A)==len(B)==5 and len(set(A+B))==10
            assert tuple(i for i,w,f in trans)==S and len({w for i,w,f in trans}|set(A+B))==15
            ww=[w for i,w,f in trans]
            L=[tuple(sorted(A)),tuple(sorted(B)),*[tuple(sorted((A[i//5],B[i%5],w))) for i,w,f in trans],*[tuple(sorted(ww[j] for j in e)) for e in T]]
            colors=[c,d,*[f for i,w,f in trans],*C];assert len(colors)==len(L)
            for e,k in zip(L,colors):assert {(k-v)%15 for v in e}==set(e)
            E=complete(range(15),L); co=dict(zip(L,colors));co.update({e:sum(e)%15 for e in E[len(L):]})
            literal(E,co); total+=1
        assert mark==Wt
    assert done==set(combinations(range(25),5))
    print(json.dumps({'status':'PASS','five_AB_types':len(tab),'five_AB_labelled_patterns':len(done),'five_joint_marked_types':total,'up_to_four_literal_controls':small_scope(),'scope':'exact orbit certificates at five and independent fixtures up to four, not a census of planes'},indent=2))

if __name__=='__main__':main()
