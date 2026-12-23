#!/usr/bin/env python3
from collections import Counter,defaultdict
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import sys
from verify_one_sided import bits,literal_domain,lines,proper,print_orbit
def proper9(L,C):
    assert len(L)==len(C)
    used=[0]*8
    for l,c in zip(L,C):
        assert 0<=c<9
        for v in bits(l):
            assert not used[v]>>c&1
            used[v]|=1<<c
    return used

KIND=((2,2,2,2,1,1,1),(3,2,2,1,1,1,1))

def A():
    E,T,own,levels=literal_domain(7,list,3);I={t:i for i,t in enumerate(T)}
    def move(g,p):return tuple(sorted(tuple(sorted(p[v] for v in a)) for a in g))
    def reserve(B,r):
        G=[list(x) for x in B];G[r].append(6)
        return tuple(sorted(tuple(x) for x in G if len(x)>1))
    cert=defaultdict(list)
    for l in Path('k4_A.tsv').read_text().splitlines():
        k,g,s,n,C=l.split(); K=tuple(map(int,k));s,n=int(s),int(n); G=tuple(tuple(map(int,v)) for v in g.split('.'))
        assert K in KIND and G==tuple(sorted(G)) and len(G) in (1,2,3)
        assert sum(len(v)-1 for v in G)==3 and all(tuple(sorted(set(v)))==v for v in G)
        count=Counter(v for v0 in G for v in v0);assert all(count[v]<=K[v] for v in range(7))
        avail=[0]*7
        for c,v0 in enumerate(G):
            for v in v0:avail[v]|=1<<c
        c=len(G)
        for v in range(7):
            for _ in range(K[v]-count[v]):avail[v]|=1<<c;c+=1
        assert c==8
        for u,v in zip(proper(lines(s,0,T,E,own),list(map(int,C)),7),avail):assert not u&v
        cert[K,G].append((s,n))
    total=0
    for K in KIND:
        P=[p for p in permutations(range(7)) if tuple(K[v] for v in p)==K and p[6]==6]
        # 4,5,6 are equal-capacity rows in the source templates.  Their
        # full symmetry is used to retrieve A witness records, not to move the original reserve.
        Pfull=[p for p in permutations(range(7)) if tuple(K[v] for v in p)==K]
        def implant(B):
            Gs=[]
            for r in range(8):
                G=reserve(B,r);Gc=min(move(G,p) for p in Pfull)
                pc=next(p for p in Pfull if move(G,p)==Gc)
                Gs.append((Gc,pc))
            return tuple(Gs)
        row=[i for i,n in enumerate(K[:6]) for _ in range(n)]
        # Distinct first and second fused pair; their four marks must all differ.
        db=set()
        for a,b,c,d in permutations(range(10),4):
            if a>b or c>d or (a,b)>(c,d) or row[a]==row[b] or row[c]==row[d]:continue
            g=[tuple(sorted((row[a],row[b]))),tuple(sorted((row[c],row[d])))]+[(row[i],) for i in range(10) if i not in (a,b,c,d)]
            db.add(tuple(sorted(g)))
        Gs={g:implant(g) for g in sorted(db)}
        roots={G for v in Gs.values() for G,_ in v};legal=set()
        for lev in levels:
            for s in lev:
                if all(sum(bool(T[i]>>v&1) for i in bits(s))>=K[v]-2 for v in range(7)):legal.add(s)
        coverage={}
        for G in roots:
            au=[p for p in Pfull if move(G,p)==G];cover=set()
            for s,n in cert[K,G]:
                im,_=print_orbit(s,T,I,au);assert len(im)==n and im<=legal and not im&cover;cover|=im
                total+=1
            coverage[G]=cover
            assert all(K==KIND[0] and s.bit_count()==1 for s in legal-cover)
        stats=Counter()
        if K==KIND[0]:
            for B,gs in Gs.items():
                fused_singles=sum(v in (4,5) for g in B if len(g)==2 for v in g)
                for s in levels[1]:
                    t=T[s.bit_length()-1]
                    good=sum((1<<I[sum(1<<p[v] for v in bits(t))]) in coverage[G] for G,p in gs)
                    if fused_singles<=1:assert good>=7
                    stats[good]+=1
        print('A PASS',K,'mark configurations',len(Gs),'rooted templates',len(roots),'legal A packs',len(legal),'one-triple eligible stats',dict(stats),flush=True)
    print('A verified required rooted witness records',total,flush=True)

def right(q):
    E,T,own,levels=literal_domain(8,sorted,3);EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));TI={t:i for i,t in enumerate(T)}
    pm=list(permutations(range(8)))
    def context(s,m):
        L=lines(s,m,T,E,own); marks=L[:10];act=0
        for e in marks:act|=e
        return L,act^255
    def witness(s,m,C,k):
        L,holes=context(s,m);C=list(map(int,C)); use=proper9(L,C)
        by=defaultdict(list)
        for i,c in enumerate(C[:10]):by[c].append(i)
        assert sorted(map(len,by.values()))==[1]*6+[2]*2
        ra=tuple(tuple(x) for x in by.values() if len(x)==2)
        fuse=sum(1<<i for a in ra for i in a);eq=sum(1<<(i*10+j) for i,j in ra)
        if k is None:sp,=set(range(9))-set(by)
        else:
            sp=C[k];assert len(by[sp])==1
        mask=sum(1<<v for v in range(8) if not use[v]>>sp&1)
        assert mask and mask&holes==holes
        return eq,fuse
    fixes={}
    for l in Path('k4_repair.tsv').read_text().splitlines():
        q0,s,m,F,k,C=l.split();q0,s,m,F,k=map(int,(q0,s,m,F,k))
        if q0!=q:continue
        assert s.bit_count()==q and m.bit_count()==10 and 0<=k<10
        # Convert the producer's compressed pair-number representation to a fixed, independent encoding.
        L,_=context(s,m)
        idx=[1<<(i*10+j) for i,j in combinations(range(10),2) if not L[i]&L[j]]
        pos=sum(idx[i] for i in bits(F)); w=witness(s,m,C,k)
        assert (s,m,pos) not in fixes;fixes[s,m,pos]=w
    table=defaultdict(lambda:defaultdict(list));nwit=0
    for l in Path(f'k4_W{q}.tsv').read_text().splitlines():
        q0,h,s,m,n,C=l.split();q0,h,s,m,n=map(int,(q0,h,s,m,n));assert (q0,h,s.bit_count(),m.bit_count())==(q,10,q,10)
        w=None if C=='-' else witness(s,m,C,None);table[s][m].append((n,w));nwit+=w is not None
    needed=orbits=patterns=0
    for s,d in table.items():
        ss,aut=print_orbit(s,T,TI,pm);assert ss<=levels[q];levels[q]-=ss
        ea=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in aut]
        vis=bytearray(1<<25);nvis=0
        for m,rec in d.items():
            n,items=rec[0][0],[w for nn,w in rec];assert all(nn==n for nn,w in rec)
            if items==[None]:items=[]
            else:assert None not in items and len(items)==len(set(items))
            idx=bits(m);L=[E[i] for i in idx];dd={(i,j):1<<(i*10+j) for i,j in combinations(range(10),2) if not L[i]&L[j]}
            def chk(F,R=None):
                nonlocal patterns,needed
                patterns+=1
                for eq,fu in items:
                    if not eq&F and (R is None or (fu&~R).bit_count()<=1):return
                eq,fu=fixes.pop((s,m,F));needed+=1
                assert not eq&F and (R is None or (fu&~R).bit_count()<=1)
            es=[((1<<i)|(1<<j),f) for (i,j),f in dd.items()]
            for ai,(U,a) in enumerate(es):
                for bi in range(ai+1,len(es)):
                    V,b=es[bi]
                    if U&V:continue
                    J=U|V
                    for ci in range(bi+1,len(es)):
                        W,c=es[ci]
                        if J&W:continue
                        H=J|W
                        for di in range(ci+1,len(es)):
                            X,z=es[di]
                            if not H&X:chk(a|b|c|z,H|X if q==2 else None)
            for i,j,k in combinations(range(10),3):
                aa=dd.get((i,j),0);bb=dd.get((i,k),0);cc=dd.get((j,k),0)
                if not aa or not bb or not cc:continue
                F=aa|bb|cc; H=(1<<i)|(1<<j)|(1<<k)
                for ai,(U,a) in enumerate(es):
                    if U&H:continue
                    for bi in range(ai+1,len(es)):
                        V,b=es[bi]
                        if not V&(H|U):chk(F|a|b)
            images={sum(a[i] for i in idx) for a in ea};assert len(images)==n
            for x in images:
                b=1<<(x&7);assert not vis[x>>3]&b;vis[x>>3]|=b
            nvis+=n;orbits+=1
        assert nvis==comb(28-3*q,10)
    assert not levels[q]
    # The repair file also carries other row profiles; require that all repairs
    # for the two profiles proved here really were queried.
    assert all(F.bit_count() in (6,7) for _,_,F in fixes)
    print('W PASS q=',q,'orbits',orbits,'witnesses',nwit,'row patterns',patterns,'repairs',needed,flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    if sys.argv[1]=='A':A()
    else:right(int(sys.argv[1]))
