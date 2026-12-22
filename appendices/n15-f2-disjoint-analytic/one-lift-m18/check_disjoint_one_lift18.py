#!/usr/bin/env python3
"""One-lift dense literal controls. Sources are sampled supports, not a census."""
from collections import Counter,defaultdict,deque
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types
AA,BB,WW=set(A),set(B),set(W)

def run(T,L,lift):
    whole=complete(ALL,[A,B,*T,*L,lift]); d={v:5-sum(v in e for e in T) for v in ALL}
    co={}; used=[set() for _ in ALL]
    def add(e,c):
        assert e not in co and all(c not in used[v] for v in e),(e,c)
        co[e]=c
        for v in e:used[v].add(c)
    def keep(e):return set(ALL).difference(*(used[v] for v in e))
    add(A,13);add(B,14)
    priv=set(lift)-WW; shadow=set(lift)&WW; marked=min(priv)
    ab=[e for e in whole if len(e)==2 and e[0] in AA and e[1] in BB]
    opposite=BB if marked in AA else AA; same=AA if marked in AA else BB
    own=13 if marked in AA else 14; opp=27-own
    degree=Counter(x for e in ab for x in e)
    high=next((x for x in sorted(set(A+B)-priv) if degree[x]>=4 and (degree[x]==5 or not any(x in e and set(e)&priv for e in ab))),None)
    need_double=len(priv)==1 and high is not None and high in same and degree[high]==5
    boost_a=len(priv)==1 and len(shadow)==2 and degree[marked]==5
    assert (high is None) or not boost_a
    PW=[e for e in whole if len(e)==2 and len(set(e)&WW)==1]
    specs=[]
    if high is not None:
        hc=14 if high in AA else 13
        for e in PW:
            if e[0]!=high or (e[1] in shadow and not need_double):continue
            if need_double:
                for f in PW:
                    if f[0] not in opposite or f[1]==e[1]:continue
                    specs.append(((e,hc),(f,own)))
            else:specs.append(((e,hc),))
    elif boost_a:
        specs=[((e,12),) for e in PW if e[0] in opposite and e[1] not in shadow and d[e[1]]==1]
    else:specs=[()]
    opts=[]
    for spec in specs:
        if any(e[1] in shadow and d[e[1]]<2 for e,c in spec):continue
        for C in permutations((13,14),len(L)):
            if any(e[1] in f and c==k for e,c in spec for f,k in zip(L,C)):continue
            opts.append((sum(d[e[1]]>1 for e,c in spec),sum(d[e[1]] for e,c in spec),spec,C))
    assert opts,(T,lift,L,high,specs)
    _,_,spec,colors=min(opts)
    Wfixed={e[1]:(e,c) for e,c in spec}
    hroute=sorted(W,key=lambda w:(-d[w],(w in shadow) if d[w]==2 else (w in shadow),w not in Wfixed,w))
    pre=[]
    for w in W:
        leaves={e[0] for e in PW if e[1]==w}
        fixed=Wfixed.get(w)
        if d[w]==4 and w in shadow and len(priv)==1:
            pre=[e for e in T if set(e[:2])<=leaves][:5]
        elif d[w]==4 and w not in shadow:
            if leaves & priv:
                marked=min(leaves & priv)
                C=[e for e in T if set(e[:2])<=leaves-{marked}-(set(fixed[0]) if fixed else set())]
                pre=C if fixed else C[:5]
            else:
                pre=[e for e in T if set(e[:2])<=leaves-(set(fixed[0]) if fixed else set())][:12]
        elif d[w]==3 and w not in shadow:
            if fixed and fixed[0][0] in opposite:
                pre=[e for e in T if set(e[:2])&leaves&same and marked not in e][:5]
            elif not (leaves & priv):pre=[e for e in T if set(e[:2])<=leaves]
    assert all(marked not in e for e in pre) and len(pre)<=12
    for i,e in enumerate(pre):add(e,i)
    adj={e:{f for f in T if f!=e and set(e)&set(f)} for e in T}; seen=set(pre)
    for e in sorted((e for e in T if len(adj[e])<=11)):
        if e in seen:continue
        q=deque([e]); seen.add(e); order=[]
        while q:
            f=q.popleft();order.append(f)
            for g in sorted(adj[f]-seen):seen.add(g);q.append(g)
        for f in order[::-1]:add(f,min(keep(f)&set(range(12))))
    assert len(seen)==len(T)
    add(lift,12)
    for e,c in zip(L,colors):add(e,c)
    for e,c in spec:used[e[1]].add(c)
    co.update(search([e for e in whole if len(e)==2 and set(e)<=WW],used))
    for e,c in spec:used[e[1]].remove(c);add(e,c)
    for w in hroute:
        E=[e for e in whole if e not in co and len(e)==2 and w in e and len(set(e)&WW)==1]
        if d[w]>=2 and E:
            lists=[keep(e) for e in E]
            assert all(len(set.union(*S))>=k for k in range(1,len(E)+1) for S in combinations(lists,k)),(T,lift,w,E,lists)
        co.update(search(E,used))
    ab=[e for e in whole if len(e)==2 and e[0] in AA and e[1] in BB]
    assert all(len(keep(e))>=3+bool(set(e)&set(lift)) for e in ab)
    if boost_a:assert len(keep(tuple(sorted((marked,spec[0][0][0])))))>=5
    if high is not None:
        assert all(len(keep(e))>=4 for e in ab if high in e)
        if degree[high]==5:assert any(len(keep(e))>=5 for e in ab if high in e)
    co.update(search(ab,used));literal(whole,co)
    mark=tuple(sorted(d[w] for w in set(lift)&WW)); out=tuple(sorted(d[w] for w in WW-set(lift)))
    return f'm{len(T)}_p{len(set(lift)-WW)}_w{len(mark)}_liftD'+''.join(map(str,mark))+'_outerD'+''.join(map(str,out))+('_pre'+str(len(pre)) if pre else '')+(''.join('_force'+str(c)+'d'+str(d[e[1]]) for e,c in spec))+('_same5' if need_double else '')


def lifts(T):
    used={tuple(sorted(P)) for e in T for P in combinations(e,2)}
    for a in A+B:
        Q=[w for w in W if (a,w) not in used]
        for k in (2,3):
            for F in combinations(Q,k):yield (a,*F)
    for a in A:
        for b in B:
            if (a,b) not in used:
                for F in combinations([w for w in W if (a,w) not in used and (b,w) not in used],2):yield (a,b,*F)

def direct(ab,aw,bw):
    allowed={(a,b):[w for w in W if (a,w) not in aw and (b,w) not in bw] for a in A for b in B if (a,b) not in ab}
    remain=set(allowed); used={x:set() for x in A+B}; out=[]
    def rec():
        if not remain:return True
        lists={e:set(allowed[e])-used[e[0]]-used[e[1]] for e in remain}
        e=min(remain,key=lambda e:(len(lists[e]),e));remain.remove(e)
        for w in sorted(lists[e]):
            for x in e:used[x].add(w)
            out.append((*e,w))
            if rec():return True
            out.pop()
            for x in e:used[x].remove(w)
        remain.add(e);return False
    if rec():return tuple(sorted(out))
    return None

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261226); idx=defaultdict(list); result=Counter(); changed=Counter()
    for full in (f0,f1):
        by={w:[e for e in full if e[2]==w] for w in W}
        for pat in (pat for pat in combinations_with_replacement(range(6),5) if sum(pat)==7):
            for _ in range(1900):
                pat1=rng.sample(list(pat),5)
                omitted={e for w,k in zip(W,pat1) for e in rng.sample(by[w],k)}
                T=[e for e in full if e not in omitted]
                def gather(T):
                    d={v:5-sum(v in e for e in T) for v in ALL}
                    for E in lifts(T):
                        mark=tuple(sorted(d[w] for w in set(E)&WW)); outside=tuple(sorted(d[w] for w in WW-set(E)))
                        ptype=(sum(v in AA for v in E),sum(v in BB for v in E),len(mark))
                        shape=(len(T),ptype,mark,outside,tuple(tuple(sorted(d[v] for v in S)) for S in (A,B)))
                        if len(idx[shape])<24:idx[shape].append((tuple(sorted(T)),E))
                gather(T)
                if rng.randrange(4)==0:
                    for j,e in enumerate(T):
                        q=next(((e[0],e[1],w) for w in W if w!=e[2] and all(i==j or len(set(f)&{e[0],e[1],w})<=1 for i,f in enumerate(T))),None)
                        if q is not None:gather(T[:j]+[q]+T[j+1:]);break
    fixtures=set()
    a,a1,a2,a3,a4=A; b,b1,b2,b3,b4=B;u,v,z,q,r=W
    for R,RA,RB,E in (
        ({(a,b1),(a,b2)}|{(a1,x) for x in B}, {(a,u),(a,v)}|{(a1,x) for x in W}, {(b1,u),(b2,u),(b3,v),(b4,v),(b,z),(b1,q),(b2,r)},(a,u,v)),
        ({(a,b1),(a,b2),(a,b3)}|{(x,b) for x in A[1:]}, {(a,u),(a,v),(a,q)}|{(x,z) for x in A[1:]}, {(b,u),(b,v),(b,q),(b,z),(b1,z),(b2,z),(b3,z)},(a,u,v,q)),
        ({(a,b),(a,b1)}|{(a1,x) for x in B}, {(a,u),(a,v)}|{(a1,x) for x in W}, {(b,u),(b1,u),(b2,v),(b,v),(b3,z),(b4,q),(b1,r)},(a,b,u,v)),
        ({(a,b),(a,b1),(a1,b),(a2,b2),(a3,b3),(a4,b4),(a1,b2)}, {(a,u),(a,v),(a1,z),(a1,q),(a2,z),(a3,z),(a4,z)}, {(b,u),(b,v),(b1,z),(b2,z),(b2,q),(b3,z),(b4,z)},(a,b,u,v)),
    ):
        if not (len(R)==len(RA)==len(RB)==7):continue
        T=direct(R,RA,RB)
        if T is not None:fixtures.add((T,E))
    sample={q for entries in idx.values() for q in rng.sample(entries,min(4,len(entries)))}|fixtures
    for z in sorted(w_types()):
        L=[tuple(W[i] for i in e) for e in z]
        for T,E in sorted(sample):
            if any(len(set(E)&set(ell))>=2 for ell in L):continue
            result[run(T,L,E)]+=1
            if (T,E) in fixtures:changed[(len(T),tuple(5-sum(w in e for e in T) for w in W))]+=1
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(result.values()),'sampled_defect_signatures':len(idx),'sampled_and_explicit_lift_instances_before_torso':len(sample),'explicit_fixture_torso_runs':[[m,pat,n] for (m,pat),n in sorted(changed.items())],'branches':dict(sorted(result.items())),'scope':'literal controls, selected deletions and compatible replacements from two Latin sources plus explicit reconstruction; not a census'},indent=2))

if __name__=='__main__':main()
