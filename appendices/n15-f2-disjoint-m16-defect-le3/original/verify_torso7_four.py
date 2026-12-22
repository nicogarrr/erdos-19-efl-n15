#!/usr/bin/env python3
"""Exact certificate check for 4 distinct W centers; no torso coloring search."""
from itertools import combinations, permutations
from pathlib import Path
import json
from verify_torso7 import V, PERMS, complete, literal, move

D=Path(__file__).parent
COLS=('0123','0241','0314','0432','0134','0213','0342','0143','0321','0423','0431','0124','0234','0132','0231')
OTHER=('0123','0213','0231','0412','0132','0142','0124')
TABLES=[tuple((int(i)+int(j))%5 for i in a for j in b) for a,B in [('0123',COLS),('0124',OTHER)] for b in B]

def ab(C):
    return next(v for v in TABLES if len({v[j] for j in C})==len(C))

def extension(x,mark,L,co,alpha,beta,color,pattern):
    A=range(7,11); B=range(11,15); W=sorted(set(V)-{x})
    aa=(x,*A); bb=(x,*B)
    tt=[(w,A[s//4],B[s%4]) for w,s in zip(mark,pattern)]
    omit={e for w,a,b in tt for e in ((w,a),(w,b),(a,b))}
    lines=complete(range(15),[aa,bb,*L,*tt])
    cc=dict(co); F=set(color.values())
    for i,w in enumerate(W):
        for a in (*A,*B):
            if (w,a) not in omit:cc[w,a]=7+(a-7+i)%8
    if beta is None:
        w0=next(w for w in W if cc[tuple(sorted((x,w)))] not in F)
        a0=next(a for a in A if (w0,a) not in omit)
        e=tuple(sorted((x,w0))); beta=cc[e]
        cc[e],cc[w0,a0]=cc[w0,a0],beta
    cc[aa],cc[bb]=alpha,beta
    tab=ab(pattern); pal={tab[s]:color[w] for s,w in zip(pattern,mark)}
    pal.update(zip([j for j in range(5) if j not in pal],sorted(set(range(7))-{alpha,beta}-set(pal.values()))))
    for a in A:
        for b in B:
            if (a,b) not in omit:cc[a,b]=pal[tab[(a-7)*4+(b-11)]]
    for e in tt:cc[e]=color[e[0]]
    assert set(cc)==set(lines)
    literal(cc,15,15)


def main():
    opts=list(combinations(range(16),4))
    for S in opts: assert len({ab(S)[i] for i in S})==4
    base=json.loads((D/'torso7-certificate.json').read_text())
    cert=json.loads((D/'torso7-four-certificate.json').read_text())
    assert len(base)==len(cert)==20
    orbit_count=cnt=0
    for row,witnesses in zip(base,cert):
        L=list(map(tuple,row['long'])); LS=set(L); Es=complete(V,L)
        aut=[p for p in PERMS if {move(e,p) for e in L}==LS]
        used=set()
        for x,mark,word in witnesses:
            mark=tuple(map(int,mark)); assert x not in mark and len(mark)==4 and tuple(sorted(set(mark)))==mark
            xd=sum(x in e for e in Es); na=1 if xd==6 else 2
            z=[(q,7,8+j) for j,q in enumerate([x]*na+list(mark))]
            C=list(map(int,word)); assert len(C)==len(Es)+len(z)
            adj=set()
            for e,c in zip(Es+z,C):
                assert 0<=c<7
                for v in e:
                    assert (v,c) not in adj
                    adj.add((v,c))
            cc=dict(zip(Es,C)); literal(cc,7,7)
            alpha=C[len(Es)]; beta=C[len(Es)+1] if na==2 else None
            fc=dict(zip(mark,C[-4:]))
            orbit={}
            for p in aut:orbit.setdefault((p[x],move(mark,p)),p)
            assert not set(orbit)&used
            used.update(orbit); orbit_count+=1
            for (a,W),p in sorted(orbit.items()):
                co={move(e,p):c for e,c in cc.items()}; color={p[q]:c for q,c in fc.items()}
                for pat in [(0,7),(0,1,7),(0,1,2,7),(0,5,9,12)]:
                    S=W[:len(pat)]
                    # Only active f's enter AB, and only they must avoid beta.
                    extension(a,S,L,co,alpha,beta,{q:color[q] for q in S},pat)
                    cnt+=1
        wanted={(x,S) for x in V for S in combinations(sorted(set(V)-{x}),4)}
        assert used==wanted
    print(json.dumps({'status':'PASS','AB_four_cell_sets':len(opts),'AB_templates':len(TABLES),'normalized_marking_orbits':orbit_count,'marked_states':cnt//4,'literal_15_point_controls':cnt},indent=2))

if __name__=='__main__': main()
