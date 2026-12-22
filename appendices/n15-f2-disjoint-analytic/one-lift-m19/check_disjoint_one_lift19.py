#!/usr/bin/env python3
"""One-lift dense literal controls. Sources are sampled supports, not a census."""
from collections import Counter,defaultdict,deque
from itertools import combinations, combinations_with_replacement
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
    need=next((x for x in sorted(opposite) if len(priv)==1 and ((d[x]==4 and tuple(sorted((x,marked))) not in ab) or d[x]==5)),None)
    same_hi=next((x for x in sorted(same-priv) if len(priv)==1 and d[x]==4),None)
    force=None; force_color=None
    if need is not None:
        intersection=set.intersection(*map(set,L)) if len(L)==2 else set()
        force=min((e for e in whole if len(e)==2 and e[0]==need and e[1] in WW-shadow-intersection),key=lambda e:(d[e[1]],e))
        force_color=13 if marked in AA else 14
    elif same_hi is not None:
        intersection=set.intersection(*map(set,L)) if len(L)==2 else set()
        force=min(e for e in whole if len(e)==2 and e[0]==same_hi and e[1] in WW-shadow-intersection)
        assert d[force[1]]==1
        force_color=14 if marked in AA else 13
    elif len(priv)==1 and len(shadow)==2 and d[marked]==5:
        w=min(x for x in WW-shadow if d[x]==1)
        force=next(e for e in whole if len(e)==2 and e[1]==w and e[0] in opposite);force_color=12
    forbidden=None if force is None else force[1]
    pre=[]
    for w in W:
        leaves={next(x for x in e if x!=w) for e in whole if len(e)==2 and w in e and len(set(e)&WW)==1}
        if (d[w],w in shadow,len(priv))==(4,True,1):
            pre=[e for e in T if set(e[:2])<=leaves][:5]
        elif (d[w],w in shadow)==(4,False):
            if leaves & priv:
                marked=min(leaves & priv)
                pre=[e for e in T if set(e[:2])<=leaves-{marked}][:5]
            else:pre=[e for e in T if set(e[:2])<=leaves][:12]
        elif (d[w],w in shadow)==(3,False):
            if force is not None and force[1]==w:
                pre=[e for e in T if set(e[:2])&leaves&same][:5]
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
    from itertools import permutations
    colors=next(C for C in permutations((13,14),len(L)) if all(forbidden not in e or c!=force_color for e,c in zip(L,C)))
    for i,e in enumerate(L):add(e,colors[i])
    if force is not None:used[forbidden].add(force_color)
    co.update(search([e for e in whole if len(e)==2 and set(e)<=WW],used))
    if force is not None:used[forbidden].remove(force_color);add(force,force_color)
    for w in sorted(W,key=lambda w:(-d[w],w in shadow,w!=forbidden,w)):
        E=[e for e in whole if e not in co and len(e)==2 and w in e and len(set(e)&WW)==1]
        if d[w]>=2 and E:
            lists=[keep(e) for e in E]
            assert all(len(set.union(*S))>=k for k in range(1,len(E)+1) for S in combinations(lists,k)),(T,lift,w,E,lists)
        co.update(search(E,used))
    ab=[e for e in whole if len(e)==2 and e[0] in AA and e[1] in BB]
    assert all(len(keep(e))>=3+bool(set(e)&set(lift)) for e in ab)
    if force is not None and force_color==12:
        assert len(keep(tuple(sorted((marked,force[0])))))>=5
    if same_hi is not None:
        assert all(len(keep(e))>=4 for e in ab if same_hi in e)
    if need is not None:
        assert all(len(keep(e))>=4+bool(set(e)&priv) for e in ab if need in e)
    co.update(search(ab,used));literal(whole,co)
    mark=tuple(sorted(d[w] for w in set(lift)&WW)); out=tuple(sorted(d[w] for w in WW-set(lift)))
    return f'm{len(T)}_p{len(set(lift)-WW)}_w{len(mark)}_liftD'+''.join(map(str,mark))+'_outerD'+''.join(map(str,out))+('_pre'+str(len(pre)) if pre else '')+(('_force'+str(force_color)+'d'+str(d[force[1]])) if force is not None else '')+('_same4' if same_hi is not None else '')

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
        for pat in (pat for pat in combinations_with_replacement(range(6),5) if sum(pat)==6):
            for _ in range(1500):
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
        ({(x,b) for x in A[1:]}|{(a,b1),(a,b2)}, {(a,u),(a,v),(a1,z),(a2,z),(a3,z),(a4,q)}, {(b,u),(b,v),(b,z),(b,q),(b1,z),(b2,z)},(a,u,v)),
        ({(x,b) for x in A[1:]}|{(a,b1),(a,b2)}, {(a,u),(a,v),(a1,z),(a2,z),(a3,q),(a4,q)}, {(b,u),(b,v),(b,z),(b,q),(b1,z),(b2,q)},(a,u,v)),
        ({(a,b),(a,b1),(a1,b),(a2,b2),(a3,b3),(a4,b4)}, {(a,u),(a,v)}|{(x,z) for x in A[1:]}, {(b,u),(b,v)}|{(x,z) for x in B[1:]},(a,b,u,v)),
        ({(a,x) for x in B}|{(a1,b)}, {(a,x) for x in W}|{(a1,z)}, {(b,u),(b,z),(b1,v),(b2,z),(b3,q),(b4,r)},(a,u,v)),
    ):
        if not (len(R)==len(RA)==len(RB)==6):continue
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
