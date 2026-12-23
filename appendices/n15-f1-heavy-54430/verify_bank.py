#!/usr/bin/env python3
"""Verify every compact bank witness without using its provenance or a prior bank."""
from collections import Counter
from pathlib import Path
import gzip, json, sys
root=Path(__file__).resolve().parent / "chain"
sys.path.insert(0, str(root))
from f1_isolated_verify import P, pairmask
assert __debug__
with gzip.open(root/'f1_isolated_colours.json.gz','rt') as f:
    data=json.load(f)
ALL=(1<<14)-1

def extend(todo, occ):
    if not todo:
        return True
    best,bmask=None,0
    for line in todo:
        a,b,c,d=line
        options=ALL&~(occ[a]|occ[b]|occ[c]|occ[d])
        if not options:
            return False
        if best is None or options.bit_count()<bmask.bit_count():
            best,bmask=line,options
    nxt=[line for line in todo if line!=best]
    while bmask:
        bit=bmask&-bmask;bmask^=bit
        for v in best:occ[v]|=bit
        found=extend(nxt,occ)
        for v in best:occ[v]^=bit
        if found:
            return True
    return False

variants=reconstructed=generators=0
with open(sys.argv[1]) as bank, open(root/'f1_exterior_automorphisms.txt') as auto:
    assert int(bank.readline())==int(auto.readline())==len(data)==4919
    for core,(long,_,_) in enumerate(data):
        long=[tuple(line) for line in long];pairs=0
        for line in long:
            mask=pairmask(line);assert not pairs&mask;pairs|=mask
        full=long+[p for j,p in enumerate(P) if not pairs>>j&1]
        el=[line for line in full if len(line)<4];quads=[line for line in long if len(line)==4]
        ns=int(auto.readline());assert 0<=ns<=10
        generators+=ns
        for _ in range(ns):
            perm=list(map(int,auto.readline().split()));assert sorted(perm)==list(range(10))
            assert {tuple(sorted(perm[x] for x in line)) for line in full}==set(full),(core,perm)
        n,k=map(int,bank.readline().split());assert n==len(el) and k>0
        assert list(map(int,bank.readline().split()))==[sum(1<<x for x in line) for line in el]
        variants+=k;reconstructed+=k*bool(quads)
        for j in range(k):
            row=list(map(int,bank.readline().split()));assert len(row)==n+10
            occ=row[n:];assert all(0<=s<=ALL and s.bit_count()==5 for s in occ)
            for s in range(14):assert sum(m>>s&1 for m in occ)<=4
            for l,c in zip(el,row):
                assert 0<=c<14
                bit=1<<c
                for v in l:
                    assert not occ[v]&bit,(core,j,l,c)
                    occ[v]|=bit
            assert extend(quads,occ),(core,j,'rank-four extension')
    assert not bank.read() and not auto.read()
print(f'PASS: {variants} compact witnesses, {reconstructed} with rank-four lines reconstructed, {generators} exterior generators.')
