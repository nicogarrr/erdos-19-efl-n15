#!/usr/bin/env python3
"""Check F1 with isolated quintet. Standard library; no search or isomorphism package.
Keep the simultaneous files f1_isolated_augmentations.bin.gz and f1_isolated_colours.json.gz in this directory. Run without -O.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from struct import Struct
import gzip
import json

V = tuple(range(10))
P = tuple(combinations(V, 2))
INDEX = {p:i for i,p in enumerate(P)}
CANDIDATES = tuple(l for r in (3,4) for l in combinations(V,r))
SLOT = Struct('<H10B')


def pairmask(l):
    return sum(1 << INDEX[p] for p in combinations(l,2))


def verify(data_dir):
    with gzip.open(data_dir/'f1_isolated_colours.json.gz','rt') as f:
        raw = json.load(f)
    augments = gzip.decompress((data_dir/'f1_isolated_augmentations.bin.gz').read_bytes())
    data = [(tuple(tuple(l) for l in L),C,F) for L,C,F in raw]
    assert len(data)==4919 and any(not L for L,_,_ in data)
    assert Counter(len(L) for L,_,_ in data)==dict(enumerate((1,2,6,21,58,169,439,904,1308,1157,630,180,41,3)))
    images = [set(L) for L,_,_ in data]
    candidates = [(l,pairmask(l)) for l in CANDIDATES]
    offset=0
    for L,colors,available in data:
        assert all(l in CANDIDATES for l in L)
        occupied=0
        for l in L:
            b=pairmask(l)
            assert not occupied&b
            occupied|=b
        for l,b in candidates:
            if occupied&b:
                continue
            target,*permutation=SLOT.unpack_from(augments,offset)
            offset+=SLOT.size
            assert 0<=target<len(data) and sorted(permutation)==list(V)
            child={tuple(sorted(permutation[v] for v in item)) for item in (*L,l)}
            assert images[target]==child, (L,l,target,permutation)
        subspace=[*L,*(pair for i,pair in enumerate(P) if not occupied>>i&1)]
        used=[set() for _ in V]
        assert len(colors)==len(subspace)
        for l,c in zip(subspace,colors):
            assert 0<=c<14
            for v in l:
                assert c not in used[v]
                used[v].add(c)
        assert len(available)==10
        for v,a in zip(V,available):
            assert len(a)==len(set(a))==5
            assert all(0<=c<14 and c not in used[v] for c in a)
        assert max(Counter(c for a in available for c in a).values())<=5
    assert offset==len(augments)==50380*SLOT.size
    print('PASS: 4919 rank<=4 exterior systems; 50380 explicit augmentation maps; 4919 proper 14-colourings and extension matchings.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions must be active; run without -O.')
    verify(Path(__file__).resolve().parent)
