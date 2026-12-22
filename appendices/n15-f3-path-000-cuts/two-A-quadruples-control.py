#!/usr/bin/env python3
'''Literal checks of tau=0 with exactly two one-exterior A quadruples. Keep disjoint helper adjacent.'''
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import runpy

L=runpy.run_path(str(Path(__file__).with_name('erdos19-n15-F3-disjoint-control.py')))
matching,degrees=(L[k] for k in ('matching','degrees'))
A,B,C=tuple(range(3)),tuple(range(3,7)),tuple(range(7,11))
xB,xC,y,z=11,12,13,14
X={xB,xC}; ext={y,z}; PAL=set(range(15)); O=set(range(6,15)); BC=set(product(B,C))
anchors=(set(A)|X,set(B)|{xB},set(C)|{xC})
ap={e for Q in anchors for e in combinations(sorted(Q),2)}

def norm(e):return tuple(sorted(e))

def run(F,stats,seed):
    F=set(map(frozenset,F));fp={e for Q in F for e in combinations(sorted(Q),2)}
    assert len(fp)==sum(len(Q)*(len(Q)-1)//2 for Q in F) and not fp&ap
    assert all(2<=len(Q)<=4 and Q&ext for Q in F)
    assert all(norm((c,v)) in fp for c in ext for v in range(15) if c!=v)
    Qs={v:sorted((Q for Q in F if v in Q),key=lambda Q:min(Q&ext)) for v in A}
    quad=sum(len(Q)==4 and len(Q&ext)==1 for Q in F if Q&set(A))
    if quad!=2:return
    Aq={Q for Q in F if Q&set(A) and len(Q)==4 and len(Q&ext)==1}
    short=sorted({Q for Q in F if Q&set(A)}-Aq,key=lambda Q:tuple(sorted(Q)))
    DD={v:sum(Q in Aq for Q in Qs[v]) for v in A}; one=max(DD.values())==1
    r=next(a for a in A if DD[a] and any(len(Q)==3 and Q in short for Q in Qs[a])) if one and any(DD[a] and any(len(Q)==3 and Q in short for Q in Qs[a]) for a in A) else next(v for v in A if DD[v]==max(DD.values()))
    rQ=sorted((Q for Q in Qs[r] if Q in Aq),key=lambda Q:min(Q&ext));cstar,=rQ[0]&ext
    YZ=next(Q for Q in F if ext<=Q)
    H=BC-fp;he=len(BC&fp);use_factor=not one or he<=6
    stats['distribution '+str(tuple(sorted(DD.values())))]+=1
    if not use_factor:stats['no factor at high contacts']+=1
    stats['A shared '+str(bool(YZ&set(A)))]+=1
    AB={c:[next(Q for Q in F if {c,v}<=Q) for v in A] for c in (y,z)}
    allowed={k:(set(B) if k==1 else set(C) if k==2 else set()) for k in (1,2,6,7)}
    PPT={c:[P for P in permutations(allowed,3) if not any(Q&allowed[k] for Q,k in zip(AB[c],P))] for c in ext}
    found=False
    for P,R in product(PPT[y],PPT[z]):
        ZZ=list(zip(AB[y]+AB[z],P+R)); M=dict(ZZ)
        if all(M[Q]==k for Q,k in ZZ) and not any(Q&S and M[Q]==M[S] for Q,S in combinations(M,2)):
            found=True;break
    if not found:stats['no four-color anchor precolor']+=1
    U={v:{i for i,Q in enumerate(anchors) if v in Q} for v in range(15)}
    assigned=set()
    def paint(Q,k):
        assert Q not in assigned and all(k not in U[v] for v in Q),(Q,k,F,U)
        assigned.add(Q)
        for v in Q:U[v].add(k)
    def star(D,kind):
        for n in range(1,len(D)+1):
            for S in combinations(D,n):
                assert len(set.union(set(),*(D[Q] for Q in S)))>=n,(S,F,U,D)
                stats[kind+' Hall subsets']+=1
        M=matching({(Q,k) for Q,L in D.items() for k in L});assert len(M)==len(D)
        for Q,k in M:paint(Q,k)
    C2=tuple(Random(seed).sample(C,4)); EE=[set(zip(B,W)) for W in permutations(C2)]
    forced={next(e for e in BC if set(e)<=Q) for Q in rQ}
    if use_factor:
        FC=max((E for E in EE if forced<=E),key=lambda E:len(E&H));left=BC-FC
        if one:assert len(FC&H)>=2
    else:FC=set();left=BC.copy()
    Gs=[]
    while left:
        Q=next(E for E in EE if E<=left);Gs.append(Q&H);left-=Q
    Gs.sort(key=len,reverse=True);assert len(Gs[0])>=len(FC&H)
    if use_factor:Gs.insert(1,FC&H)
    for k,P in zip((0,3,4,5),Gs):
        for e in P:paint(frozenset(e),k)
    s=degrees(Gs[0]); h=degrees(BC&fp); k=degrees(F)
    bonus={v for v in B+C if 2-k[v]+h[v]+s[v]>=2}
    if use_factor:paint(rQ[0],3)
    free=iter(sorted(O))
    for Q in sorted(F,key=lambda Q:tuple(sorted(Q))):
        if Q&set(B) and Q&set(C) and Q not in assigned:paint(Q,next(free))
    must=next(Q for Q in Qs[r] if Q in short) if one else None
    options={Q:({1,2}-set.union(set(),*(U[v] for v in Q))) for Q in short}
    fixed=min(options[must]) if must is not None else None
    shared=YZ in short and not YZ&set(B+C)
    pp=[]
    for P in product(*(sorted(options[Q]|{99}) for Q in short)):
        if must is not None and P[short.index(must)]!=fixed:continue
        if shared and P[short.index(YZ)] not in {1,2}-{fixed}:continue
        si=[(Q,k) for Q,k in zip(short,P) if Q&set(B+C) and k!=99]
        if len(si)>2 or (must is not None and len(must)==2 and any(k!=fixed for Q,k in si)):continue
        if any(short[i]&short[j] and P[i]==P[j]!=99 for i,j in combinations(range(len(short)),2)):continue
        oq={c:[Q for Q,k in zip(short,P) if c in Q and k==99] for c in ext}
        penalty=sum(len(L)==2 and any(len(Q)==2 for Q in L) for L in oq.values())
        pp.append((P.count(99),penalty,P))
    _,_,P=min(pp);assert he<7 or sum(k!=99 for k in P)>=(3 if he==8 and len(short)==4 else 2)
    r_anchor=fixed
    for Q,k in zip(short,P):
        if k==99:stats['ordinary short needed']+=1
        paint(Q,k if k!=99 else next(free))
    for c in ext:
        EE0=[Q for Q,k in zip(short,P) if c in Q and k==99]
        assert len(EE0)<=2
        if len(EE0)==2:
            assert sum(bool(Q&set(B+C)) for Q in EE0)>=(1 if YZ&set(A) else 2)
            stats['two ordinary shorts at one center']+=1
    K=None
    if YZ not in assigned:
        K=0 if len(YZ)==2 else 4 if not YZ&set(B+C) else next(free)
        paint(YZ,K)
    stats['yz branch '+('factor at intersection' if K==4 else 'genuine' if K==0 else 'ordinary non-BC' if K in O else 'already prescribed')]+=1
    for i,c in enumerate((y,z)):
        for j,x in enumerate((xB,xC)):
            Q=frozenset((c,x))
            if Q in F:paint(Q,(5 if c==cstar else 3) if K==4 else (4,5)[(i+j)%2])
    for c in (y,z):
        V=sorted((Q for Q in F-assigned if c in Q),key=lambda Q:tuple(sorted(Q)))
        assert all(len(Q&set(B+C))==1 and len(Q)<=3 for Q in V)
        D={Q:O-set.union(set(),*(U[v] for v in Q))-set.union(set(),*(U[xB+xC-x]&O for x in Q&X)) for Q in V}
        star(D,'ordinary exterior')
    assert not (U[xB]&U[xC]&O)
    assert F<=assigned
    pairs={frozenset(e) for e in set(combinations(range(15),2))-ap-fp}
    D={Q:PAL-set.union(set(),*(U[v] for v in Q)) for x,S in ((xB,C),(xC,B)) for v in S if (Q:=frozenset((x,v))) in pairs}
    assert all(len(L)>=5 for L in D.values());star(D,'global intersection')
    V={a:{v for v in B+C if frozenset((a,v)) in pairs} for a in A}
    prior={a:{v:PAL-U[a]-U[v] for v in W} for a,W in V.items()}
    assert all(len(S)>=5+(v in bonus) for D in prior.values() for v,S in D.items())
    first,second=sorted(set(A)-{r},key=lambda a:(DD[a],a)); order=[first,second,r]
    assert len(V[r]) in (4,5,6)
    if use_factor and not FC&H:stats['chosen factor has no genuine edge']+=1;assert all(h[v]==2 for v in V[r])
    if one:
        assert r_anchor in (1,2) and sum(len(prior[r][v])>=7 for v in V[r] if v in (B if r_anchor==1 else C))>=2
        if len(V[r])==6:assert all(len(Q)==2 for a in A if DD[a] for Q in Qs[a] if Q in short)
    stats['first degree '+str(len(V[first]))]+=1;stats['second degree '+str(len(V[second]))]+=1;stats['last degree '+str(len(V[r]))]+=1
    for a in order:
        D={frozenset((a,v)):PAL-U[a]-U[v] for v in sorted(V[a])};star(D,'A row')
    assert assigned==F|pairs
    want=degrees(F)+degrees(pairs)+degrees(anchors)
    assert all(len(U[v])==want[v] for v in range(15))
    stats['spaces']+=1;stats['H_e '+str(he)]+=1

def fixtures(rng):
    def complete(groups):
        return groups+[{c,v} for c in ext for v in range(15) if v!=c and not any({c,v}<=Q for Q in groups) and not(v in ext and v<c)]
    core=[{y,0,3,7},{y,4,8},{y,5,9},{y,6,10},{z,1,3,8},{z,4,9},{z,5,10},{z,6,7}]
    yield complete(core);yield complete(core+[{y,z,2}])
    for j in range(8500):
        F=[];used=ap.copy(); order=list(product((y,z),A));rng.shuffle(order)
        shared=(j%7==0)
        if shared:
            a=rng.choice(A);Q={y,z,a}
            if j%2:Q.add(rng.choice(B+C))
            F.append(Q);used.update(combinations(sorted(Q),2));order=[(c,b) for c,b in order if b!=a];short=set(rng.sample(order,2))
        else:short=set(rng.sample(order,4))
        for c,a in order:
            packs=[()] if (c,a) in short and (j+c+a)%2 else [(v,) for v in B+C] if (c,a) in short else list(product(B,C))
            opts=[{c,a,*pack} for pack in packs if not any(e in used for e in combinations(sorted((c,a,*pack)),2))]
            if not opts:break
            Q=rng.choice(opts);F.append(Q);used.update(combinations(sorted(Q),2))
        else:
            V=[v for v in B+C+(xB,xC) if all(norm((c,v)) not in used for c in (y,z))]
            if j%3 and V and not shared:
                opts=[{y,z,v} for v in V]+[{y,z,*e} for e in combinations(V,2) if e not in used]
                Q=rng.choice(opts);F.append(Q);used.update(combinations(sorted(Q),2))
            if not any(ext<=Q for Q in F):used.add((y,z))
            for c in (y,z):
                V=[v for v in B+C+(xB,xC) if norm((c,v)) not in used]
                opts=[{c,v,w} for v,w in combinations(V,2) if (v,w) not in used]
                while opts and rng.randrange(3):
                    Q=rng.choice(opts);F.append(Q);used.update(combinations(sorted(Q),2));opts=[R for R in opts if not (Q&R)-{c}]
            yield complete(F)

if __name__=='__main__':
    stats=Counter()
    for i,F in enumerate(fixtures(Random(19065000))):run(F,stats,i)
    for k,n in sorted(stats.items()):print(k+':',n)
    assert all(stats[k] for k in ('A shared True','A shared False','distribution (0, 0, 2)','distribution (0, 1, 1)','last degree 4','last degree 5','last degree 6','no factor at high contacts','ordinary short needed','second degree 8','no four-color anchor precolor'))
    print('PASS: tau=0 (0,0,0), exactly two one-exterior quadruples through A. Directed and seeded controls, not a census.')
