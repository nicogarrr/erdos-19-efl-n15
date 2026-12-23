#!/usr/bin/env python3
"""SAT witness producer for coarse realizability; never infer colourability."""
import argparse
import itertools as I
import json
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195

A, W = tuple(range(7)), tuple(range(7, 15))
V = A + W
T = tuple(I.combinations(V, 3))
VAR = {t:i for i,t in enumerate(T,1)}
F = {a:[VAR[t] for t in T if a in t] for a in V}
AW = [VAR[t] for t in T if t[1] in A and t[2] in W]
P = [VAR[t] for t in T if t[2] in A]
Q = [VAR[t] for t in T if t[0] in W]
H = {a:[VAR[t] for t in T if t[0]==a and t[1] in W] for a in A}
PAIR = {e:[VAR[t] for t in T if set(e)<=set(t)] for e in I.combinations(V,2)}
BASE = [(-u,-v) for vv in PAIR.values() for u,v in I.combinations(vv,2)]
Z = {a:len(T)+1+a for a in V}
for a in V:
    BASE += [(-Z[a],-t) for t in F[a]] + [[Z[a],*F[a]]]


def profiles():
    for h in (10,9,8):
        for pr in sorted(I.combinations_with_replacement(range(5),7),reverse=True):
            if sum(pr)==h and 7-pr.count(0)<7:
                yield tuple(reversed(pr))


def targets():
    for pr in profiles():
        h=sum(pr)
        for p in range(12-h):
            q=11-h-p
            for typ in ('D','A','W'):
                for z in (None,0,1):
                    yield pr,p,q,typ,z


def solve(pr,p,q,typ,z):
    # The contact labels normalize the W shore, irrespective of pure W triples.
    es=tuple(I.combinations(A,2)); tops=[(e,f) for e,f in I.combinations(es,2)
        if not any(pr[a]==4 for a in (*e,*f)) and len(set(e)&set(f))==(typ=='A')]
    if not tops: return None
    with Cadical195(bootstrap_with=BASE) as s:
        mx=len(T)+len(V)
        for vv,b in [(P,p),(Q,q),*( (H[a],pr[a]) for a in A),*( [(list(Z.values()),z)] if z is not None else [])]:
            C=CardEnc.equals(vv,bound=b,top_id=mx,encoding=EncType.seqcounter)
            s.append_formula(C.clauses);mx=max(mx,C.nv)
        for e,f in tops:
            req={VAR[e+(7,)],VAR[f+((7 if typ=='W' else 8),)]}
            if s.solve(assumptions=[i if i in req else -i for i in AW]):
                return [T[i-1] for i in s.get_model() if 0<i<=len(T)]
    return None

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int)
    ap.add_argument('--only-h',type=int);cfg=ap.parse_args()
    for i,(pr,p,q,t,z) in enumerate(targets()):
        if i<cfg.start or (cfg.stop is not None and i>=cfg.stop) or (cfg.only_h and sum(pr)!=cfg.only_h): continue
        T0=solve(pr,p,q,t,z)
        print(json.dumps(dict(id=i,h=sum(pr),k=sum(pr)-7+pr.count(0),profile=pr,p=p,q=q,intersection=t,z=z,triples=T0),sort_keys=True,separators=(',',':')),flush=True)
