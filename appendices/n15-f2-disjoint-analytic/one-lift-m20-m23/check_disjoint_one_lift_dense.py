#!/usr/bin/env python3
"""One-lift dense literal controls. Sources are sampled supports, not a census."""
from collections import Counter,defaultdict,deque
from itertools import combinations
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
    pre=[]
    for w in W:
        if (d[w],w in shadow,len(priv))==(4,True,1) or (d[w],w in shadow)==(3,False):
            leaves={next(x for x in e if x!=w) for e in whole if len(e)==2 and w in e and len(set(e)&WW)==1}
            if not (leaves&priv):
                C=[e for e in T if set(e[:2])<=leaves]
                pre=C[:5] if d[w]==4 else C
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
    for i,e in enumerate(L):add(e,(13,14)[i])
    extra=None
    if len(priv)==1 and len(shadow)==2 and d[marked]==5:
        w=min(WW-shadow);assert d[w]==1
        used[w].add(12)
        extra=next(e for e in whole if len(e)==2 and w in e and e[0] in (BB if marked in AA else AA))
    co.update(search([e for e in whole if len(e)==2 and set(e)<=WW],used))
    if extra is not None:
        used[extra[1]].remove(12);add(extra,12)
    for w in sorted(W,key=lambda w:(-d[w],w in shadow,w)):
        E=[e for e in whole if e not in co and len(e)==2 and w in e and len(set(e)&WW)==1]
        if d[w]>=2 and E:
            lists=[keep(e) for e in E]
            assert all(len(set.union(*S))>=k for k in range(1,len(E)+1) for S in combinations(lists,k)),(T,lift,w,E,lists)
        co.update(search(E,used))
    ab=[e for e in whole if len(e)==2 and e[0] in AA and e[1] in BB]
    assert all(len(keep(e))>=3+bool(set(e)&set(lift)) for e in ab)
    if extra is not None:
        assert len(keep(tuple(sorted((marked,extra[0])))))>=5
    co.update(search(ab,used));literal(whole,co)
    mark=tuple(sorted(d[w] for w in set(lift)&WW)); out=tuple(sorted(d[w] for w in WW-set(lift)))
    return f'm{len(T)}_p{len(set(lift)-WW)}_w{len(mark)}_liftD'+''.join(map(str,mark))+'_outerD'+''.join(map(str,out))+('_pre'+str(len(pre)) if pre else '')+('_double_gamma' if extra is not None else '')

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
        for k in (2,3,4,5):
            for omitted in combinations(full,k):
                def gather(T):
                    d=Counter(v for v in ALL for _ in range(5-sum(v in e for e in T)))
                    for E in lifts(T):
                        mark=tuple(sorted(d[w] for w in set(E)&WW)); outside=tuple(sorted(d[w] for w in WW-set(E)))
                        ptype=(sum(v in AA for v in E),sum(v in BB for v in E),len(mark))
                        shape=(len(T),ptype,mark,outside,tuple(tuple(sorted(d[v] for v in S)) for S in (A,B)))
                        if len(idx[shape])<24:idx[shape].append((tuple(sorted(T)),E))
                T=[e for e in full if e not in omitted];gather(T)
                if rng.randrange(7)==0:
                    for j,e in enumerate(T):
                        q=next(((e[0],e[1],w) for w in W if w!=e[2] and all(i==j or len(set(f)&{e[0],e[1],w})<=1 for i,f in enumerate(T))),None)
                        if q is not None:gather(T[:j]+[q]+T[j+1:]);break
    fixtures=set()
    a,a1,a2=A[:3]; b,b1,b2=B[:3];u,v,z,q=W[:4]
    for R,RA,RB in (
        ({(a,b),(a,b1),(a1,b)}, {(a,u),(a,v),(a1,z)}, {(b,u),(b,v),(b1,z)}),
        ({(a,b),(a,b1),(a1,b),(a2,b2)}, {(a,u),(a,v),(a1,u),(a2,u)}, {(b,u),(b,v),(b1,u),(b2,u)}),
        ({(a,b),(a,b1),(a1,b),(a2,b2)}, {(a,u),(a,v),(a1,z),(a2,z)}, {(b,u),(b,v),(b1,z),(b2,z)}),
        ({(a,b),(a,b1),(a1,b),(a2,b2)}, {(a,u),(a,v),(a1,z),(a2,q)}, {(b,u),(b,v),(b1,z),(b2,q)}),
    ):
        T=direct(R,RA,RB)
        if T is not None:fixtures.add((T,(a,b,u,v)))
    sample={q for entries in idx.values() for q in rng.sample(entries,min(4,len(entries)))}|fixtures
    for z in sorted(w_types()):
        L=[tuple(W[i] for i in e) for e in z]
        for T,E in sorted(sample):
            if any(len(set(E)&set(ell))>=2 for ell in L):continue
            result[run(T,L,E)]+=1
            if (T,E) in fixtures:changed[(len(T),tuple(5-sum(w in e for e in T) for w in W))]+=1
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(result.values()),'sampled_defect_signatures':len(idx),'sampled_and_explicit_lift_instances_before_torso':len(sample),'explicit_fixture_torso_runs':[[m,pat,n] for (m,pat),n in sorted(changed.items())],'branches':dict(sorted(result.items())),'scope':'literal controls, selected deletions and compatible replacements from two Latin sources plus explicit reconstruction; not a census'},indent=2))

if __name__=='__main__':main()
