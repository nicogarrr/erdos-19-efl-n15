#!/usr/bin/env python3
from collections import Counter
from itertools import combinations
import csv,json,sys

def main():
    V=set(range(15));E={frozenset(p) for p in combinations(V,2)}
    data={d['id']:d for d in csv.DictReader(open('controls.tsv'),delimiter='\t')}
    count=0
    for line in open(sys.argv[1] if len(sys.argv)>1 else 'witnesses.jsonl'):
        w=json.loads(line); d=data.pop(w['id']); z=int(d['z'])
        T={frozenset(t) for t in json.loads(d['13_literal_triples'])};assert len(T)==13 and all(len(t)==3 and t<=V for t in T)
        deg=Counter(v for t in T for v in t);assert len(deg)==15-z and [deg[i] for i in sorted(V)]==json.loads(d['triple_degrees_v0_to_v14'])
        ownership=Counter(frozenset(e) for t in T for e in combinations(t,2));assert len(ownership)==39 and max(ownership.values())==1
        P=E-set(ownership);assert len(P)==66
        A=frozenset(w['A']);M=frozenset(w['AAW']);assert len(A)==7 and A<=V
        assert min(sum(len(set(a)&t)==2 for t in T) for a in combinations(V,7))==1
        assert [t for t in T if len(A&t)==2]==[M]
        rows=Counter(next(iter(A&t)) for t in T if len(A&t)==1)
        assert sum(rows.values())==7 and len(rows)==6 and max(rows.values())==2 and M&A<=rows.keys()
        assert sum(t<=A for t in T)==3 and sum(not A&t for t in T)==2
        ab=frozenset(w['absorbed']);assert ab in P and len(ab&A)==1 and not (ab&A)&rows.keys()
        G={p for p in P if len(p&A)==1 and p!=ab};degG=Counter(v for p in G for v in p)
        assert max(degG.values())<=7 and all(degG[v]<7 for v in M)
        m=[frozenset(p) for p in w['matching_before_six']];flat=[v for p in m for v in p]
        assert len(set(flat))==len(flat) and set(m)<=G and not M&set(flat)
        assert {v for v,dv in degG.items() if dv==7}<=set(flat)
        assert all(dv<=6 for dv in Counter(v for p in G-set(m) for v in p).values())
        colour={}; seen=set()
        for l,c in w['colouring']:
            l=frozenset(l);assert l in P|T and l not in colour and 0<=c<15
            at={(v,c) for v in l};assert not seen&at;seen|=at;colour[l]=c
        assert set(colour)==P|T and len(colour)==79
        assert {l for l,c in colour.items() if c==8}=={M}|set(m)
        assert {l for l,c in colour.items() if c>=9}==G-set(m)
        assert colour[ab]<8
        print('PASS',w['id'],'z',z,'79 literal lines; exactly one AAW in the minimizing cut; bridge witness with',len(m),'matching edges')
        count+=1
    assert not data and count==2

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    main()
