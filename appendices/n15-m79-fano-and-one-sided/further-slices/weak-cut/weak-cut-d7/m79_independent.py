#!/usr/bin/env python3
"""Independent countermodel SAT encoding for the weak m79 cut predicates.

Vertices are 0..14, A is the seven side. Fixed isolated labels and pencil
are pure relabellings. A cut constraint is added only to search for a model
with no weak cut; any subset of cut constraints suffices for UNSAT.
"""
from argparse import ArgumentParser
from collections import defaultdict, Counter
from itertools import combinations
import json
import math
from pathlib import Path
import random
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

V = tuple(range(15))
T = tuple(combinations(V, 3))
X = {t: i for i,t in enumerate(T, 1)}
C = tuple(combinations(V, 7))
MASKS = tuple(sum(1 << v for v in a) for a in C)
T_MASKS = tuple(sum(1 << v for v in t) for t in T)
C_ALL = (1 << len(C)) - 1
INC = {v:[X[t] for t in T if v in t] for v in V}
BY_PAIR = {e:[X[t] for t in T if e[0] in t and e[1] in t] for e in combinations(V,2)}


def bit_masks():
    out = []
    for tm in T_MASKS:
        raw = bytearray((len(C)+7)//8)
        for k, am in enumerate(MASKS):
            if (am & tm).bit_count() == 2:
                raw[k//8] |= 1 << (k%8)
        out.append(int.from_bytes(raw, 'little'))
    return out


def bits(x):
    while x:
        a = x & -x
        yield a.bit_length()-1
        x -= a


def validate_geometry(ts,z,d):
    assert len(ts) == 13 and len(set(ts))==13
    deg=Counter(v for t in ts for v in t)
    assert sum(deg[v]==0 for v in V)==z and max(deg[v] for v in V)==d
    assert len({e for t in ts for e in combinations(t,2)}) == 39
    assert all(deg[v]==0 for v in range(15-z,15))
    assert {t for t in ts if 0 in t} == {(0,j,j+1) for j in range(1,2*d+1,2)}


def literal_good(ts,mode):
    """Independent scalar checker, run before emitting any counterexample."""
    ans=[]
    for i,a in enumerate(C):
        aset=set(a); exc=[t for t in ts if len(set(t)&aset)==2]
        if (len(exc)<=1 if mode=='two' else sum(map(len,exc))==len({v for t in exc for v in t})):
            ans.append(i)
    return ans


def fast_good(model, tri_cuts,mode):
    bad=0
    if mode=='two':
        seen=0
        for i in model:
            mk=tri_cuts[i-1]
            bad |= seen & mk
            seen |= mk
    else:
        seen=[0]*15
        for i in model:
            mk=tri_cuts[i-1]
            for v in T[i-1]:
                bad |= seen[v] & mk
                seen[v] |= mk
    return C_ALL ^ bad


class Countermodels:
    def __init__(self,z,d,mode,lex=False):
        if not 0<=z<=5 or not math.ceil(39/(15-z))<=d<=(14-z)//2:
            raise ValueError('empty or invalid z,d range; requires 3*13 degree sum on support')
        self.z=z;self.d=d;self.mode=mode
        self.pool=IDPool(start_from=1+len(T)); self.base=[]; self.active=set()
        owned = {(j,j+1) for j in range(1,2*d+1,2)}
        central = {(0,*e) for e in owned}
        self.allowed_ok={i for i,t in enumerate(T,1) if max(t)<15-z and
                         (t in central or (0 not in t and not any(e in owned for e in combinations(t,2))))}
        self.base += [[-i] for i in range(1,len(T)+1) if i not in self.allowed_ok]
        self.base += [[X[0,j,j+1]] for j in range(1,2*d+1,2)]
        self.base += CardEnc.equals(sorted(self.allowed_ok),13,vpool=self.pool,encoding=EncType.seqcounter).clauses
        for ee in BY_PAIR.values():
            e=[i for i in ee if i in self.allowed_ok]
            self.base.extend([-i,-j] for i,j in combinations(e,2))
        for v in range(1,15-z):
            e=[i for i in INC[v] if i in self.allowed_ok]
            self.base.append(e)
            if d<(14-z)//2:
                self.base += CardEnc.atmost(e,d,vpool=self.pool,encoding=EncType.seqcounter).clauses

        if lex:
            self.add_lex()

    def add_lex(self):
        # The lexicographically least labelling in the stabilizer satisfies
        # every inequality, so no global adversary orbit is lost.
        d=self.d; z=self.z
        permutations=[]
        for j in range(1,2*d+1,2): permutations.append(((j,j+1),))
        for j in range(1,2*d-1,2): permutations.append(((j,j+2),(j+1,j+3)))
        for j in range(2*d+1,14-z): permutations.append(((j,j+1),))
        alive=sorted(self.allowed_ok)
        for swaps in permutations:
            ren=list(V)
            for i,j in swaps:ren[i],ren[j]=ren[j],ren[i]
            mapping={i:X[tuple(sorted(ren[v] for v in T[i-1]))] for i in alive}
            assert set(mapping.values())==set(alive)
            # Permutations are involutions. A pair is irrelevant on its
            # second visit under the equal prefix, and on the strict branch.
            elems=[(i,j) for i,j in mapping.items() if i<j]
            pre=None
            for k,(i,j) in enumerate(elems):
                guard=[] if pre is None else [-pre]
                self.base.append([*guard,-i,j])
                if k<len(elems)-1:
                    v=self.pool.id()
                    self.base += [[*guard,-i,-j,v],[*guard,i,j,v]]
                    pre=v

    def cut_cnf(self,k):
        """Negation of weak-cut property. Constructive binary split witness.

        Any two distinct entries in a finite list separate at a bit of their
        binary indices. Conversely, occupied halves require distinct entries.
        In overlap mode, restrict to AAW triples through some witness point v.
        Pair ownership makes the distinguished A label unique among selected
        triples through v, so using its rank instead of triple IDs is exact.
        """
        am=MASKS[k]; crossing=[i for i in sorted(self.allowed_ok) if (am&T_MASKS[i-1]).bit_count()==2]
        clauses=[]; which=[]

        def split(entries):
            if not entries: return
            n=max(j for _,j in entries).bit_length()
            for b in range(n):
                l=[i for i,j in entries if j&(1<<b)==0]
                r=[i for i,j in entries if j&(1<<b)]
                if l and r:
                    s=self.pool.id(); which.append(s)
                    clauses.append([-s,*l]); clauses.append([-s,*r])
        if self.mode=='two':
            split([(i,j) for j,i in enumerate(crossing)])
        else:
            ranks={a:j for j,a in enumerate(C[k])}; stars=defaultdict(list)
            for i in crossing:
                t=T[i-1]; a0,a1=tuple(v for v in t if v in ranks)
                for v in t:
                    label=a1 if v==a0 else a0
                    stars[v].append((i,ranks[label]))
            for v in sorted(stars): split(stars[v])
        clauses.append(which)
        return clauses

    def orbit_signature(self,k):
        am=MASKS[k]; a=am.bit_count(); d=self.d
        root=am&1
        pencil=Counter(((am>>j)&1)+((am>>(j+1))&1) for j in range(1,2*d+1,2))
        zs=sum((am>>v)&1 for v in range(15-self.z,15))
        other=a-root-pencil[1]-2*pencil[2]-zs
        return root,pencil[0],pencil[1],pencil[2],other,zs


def selfcheck():
    """Exhaustive test of each encoding on 4-variable synthetic stars."""
    for mode in ('two','overlap'):
        for k in (0,321,1457,6434):
            cf=Countermodels(0,3,mode)
            rng=random.Random(82731+k)
            crossing=[i for i in sorted(cf.allowed_ok) if (MASKS[k]&T_MASKS[i-1]).bit_count()==2]
            for rr in range(6):
                sample=rng.sample(crossing,4); cf.allowed_ok=set(sample)
                clauses=cf.cut_cnf(k)
                with Solver(name='cadical195',bootstrap_with=clauses) as slv:
                    for mask in range(16):
                        present=[T[i-1] for j,i in enumerate(sample) if mask&(1<<j)]
                        valid=len({e for t in present for e in combinations(t,2)})==3*len(present)
                        if not valid: continue
                        truth=len(present)>1 if mode=='two' else any(set(t)&set(s) for t,s in combinations(present,2))
                        got=slv.solve(assumptions=[i if mask&(1<<j) else -i for j,i in enumerate(sample)])
                        assert got==truth,(mode,k,sample,mask)
    tri_cuts=bit_masks();rng=random.Random(9987)
    for mode in ('two','overlap'):
        for _ in range(25):
            ix=rng.sample(range(1,len(T)+1),13)
            assert list(bits(fast_good(ix,tri_cuts,mode)))==literal_good([T[i-1] for i in ix],mode)
    print('selfcheck passed',flush=True)


def main():
    p=ArgumentParser();p.add_argument('--z',type=int,default=0);p.add_argument('--d',type=int,default=3)
    p.add_argument('--mode',choices=['two','overlap'],default='two');p.add_argument('--policy',choices=['orbit','batch','transversal'],default='orbit')
    p.add_argument('--seconds',type=int,default=85);p.add_argument('--seed',type=int,default=8801)
    p.add_argument('--out',type=Path,default=Path('runs'));p.add_argument('--selfcheck',action='store_true');p.add_argument('--solver',default='cadical195')
    p.add_argument('--export',action='store_true');p.add_argument('--lex',action='store_true');p.add_argument('--budget',type=int,default=25000)
    a=p.parse_args();
    if a.selfcheck: return selfcheck()
    obj=Countermodels(a.z,a.d,a.mode,a.lex);precomputed=bit_masks();rng=random.Random(a.seed)
    orbits=defaultdict(list)
    for k in range(len(C)): orbits[obj.orbit_signature(k)].append(k)
    a.out.mkdir(parents=True,exist_ok=True)
    state=a.out/f"{a.mode}-z{a.z}-d{a.d}-{a.policy}{'-lex' if a.lex else ''}.json"
    seed_cuts=[]
    if a.policy=='transversal':
        assert a.z==0 and a.d==7
        seed_cuts=[k for k,m in enumerate(MASKS) if not m&1 and all(((m>>j)&3) in (1,2) for j in range(1,14,2))]
        assert len(seed_cuts)==128
    prev=json.loads(state.read_text()) if state.exists() else dict(cuts=seed_cuts,rounds=0,status='running')
    if prev['status'] in ['counterexample','unsat'] and not a.export:
        print(json.dumps(prev)[:400],flush=True);return
    clauses=list(obj.base); ids=[]; n_model=prev['rounds']; saved={}
    def save(status):
        data=dict(z=a.z,d=a.d,mode=a.mode,policy=a.policy,cuts=ids,rounds=n_model,status=status,**saved)
        tmp=state.with_suffix('.tmp');tmp.write_text(json.dumps(data,sort_keys=True));tmp.replace(state)
    def add(slv,k):
        cc=obj.cut_cnf(k);slv.append_formula(cc)
        if a.export: clauses.extend(cc)
        ids.append(k);obj.active.add(k)
    begin=time.monotonic()
    with Solver(name=a.solver,bootstrap_with=obj.base) as s:
        for k in prev['cuts']: add(s,k)
        if a.export:
            dest=state.with_suffix('.cnf')
            with dest.open('w') as f:
                f.write(f'p cnf {obj.pool.top} {len(clauses)}\n')
                for l in clauses: f.write(' '.join(map(str,l))+' 0\n')
            print(dest,flush=True);return
        print('begin',dict(base=len(obj.base),vars=obj.pool.top,orbits=len(orbits),resumed=len(ids)),flush=True)
        best_good=6436; n_unknown=0
        while time.monotonic()-begin<a.seconds:
            s.conf_budget(a.budget); r=s.solve_limited()
            if r is None:
                n_unknown+=1
                if n_unknown%4==1: print('searching',dict(rounds=n_model,cuts=len(ids),conflicts=s.accum_stats().get('conflicts')),flush=True)
                continue
            if not r:
                save('unsat');print('UNSAT',dict(rounds=n_model,cuts=len(ids),stats=s.accum_stats()),flush=True);return
            ix=[i for i in s.get_model() if 0<i<=len(T)]; ts=[T[i-1] for i in ix]
            validate_geometry(ts,a.z,a.d); n_model+=1
            bm=fast_good(ix,precomputed,a.mode); n_good=bm.bit_count()
            if n_good<best_good:
                print('model',n_model,'cuts already',len(ids),'good remaining',n_good,'triples',ts,flush=True)
                best_good=n_good
            if not bm:
                assert not literal_good(ts,a.mode)
                saved['triples']=ts;save('counterexample');print('COUNTEREXAMPLE',ts,flush=True);return
            good=list(bits(bm))
            assert not set(good)&obj.active
            if a.policy=='orbit':
                freq=Counter(obj.orbit_signature(k) for k in good)
                # Pick an orbit efficiently rejected by the current model,
                # favoring a large count of good cuts per newly added clause set.
                k=max(freq,key=lambda j:(freq[j]/math.sqrt(len(orbits[j])),freq[j],j))
                to_add=[i for i in orbits[k] if i not in obj.active]
            else:
                rng.shuffle(good)
                to_add=good[:8]
            for k in to_add: add(s,k)
            save('running')
            if n_model%16==0: print('progress',dict(rounds=n_model,cuts=len(ids),stats=s.accum_stats()),flush=True)
        save('running'); print('checkpoint',dict(rounds=n_model,cuts=len(ids),elapsed=time.monotonic()-begin,stats=s.accum_stats()),flush=True)

if __name__=='__main__':main()
