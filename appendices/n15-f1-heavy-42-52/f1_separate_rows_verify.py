#!/usr/bin/env python3
"""Verify F1 with at most one lifted line through each anchor point.
Run without -O with the isolated verifier and its two data files, plus
f1_separate_rows_colours.bin.gz in the same directory. Standard library only.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from struct import Struct
import gzip, json
import f1_isolated_verify as base

MASK = Struct('<10H')


def no_bad_set(colourings, eligible):
    """Find a five-or-fewer set every witness fails to separate, or certify none."""
    m, n = len(eligible), len(colourings)
    pairs = tuple(combinations(range(m),2))
    conflict = [[0]*m for _ in range(m)]
    coll = []
    for k,C in enumerate(colourings):
        pairs_here=[]
        for i,j in pairs:
            if C[eligible[i]]==C[eligible[j]]:
                conflict[i][j]|=1<<k
                pairs_here.append((1<<i)|(1<<j))
        if not pairs_here:
            return True
        coll.append((k,pairs_here))
    coll.sort(key=lambda kc:len(kc[1]))
    all_witnesses = (1<<n)-1

    @lru_cache(None)
    def exists(selected):
        v=[]; mask=selected; cov=0
        while mask:
            bit=mask&-mask; mask^=bit; v.append(bit.bit_length()-1)
        for i,j in combinations(v,2):
            cov|=conflict[i][j]
        if cov==all_witnesses:
            return True
        if len(v)>=5:
            return False
        best=None
        for k,ps in coll:
            if cov>>k&1:
                continue
            if best is not None and len(best)==1:
                break
            candidates=[selected|p for p in ps if (selected|p).bit_count()<=5]
            if best is None or len(candidates)<len(best):
                best=candidates
            if not best:
                return False
            if len(v)<=2:
                break
        assert best is not None
        return any(exists(u) for u in best)
    return not exists(0)


def verify_multifile(path):
    base.verify(path)
    with gzip.open(path/'f1_isolated_colours.json.gz','rt') as f:
        data = [tuple(tuple(l) for l in raw[0]) for raw in json.load(f)]
    raw = gzip.decompress((path/'f1_separate_rows_colours.bin.gz').read_bytes())
    offset = total=0
    for idx,L in enumerate(data):
        occupied=0
        for l in L:occupied|=base.pairmask(l)
        full=[*L,*(p for i,p in enumerate(base.P) if not occupied>>i&1)]
        size=(len(full)+1)//2
        number=raw[offset]; offset+=1
        assert 15<=number<=30
        variants=[]
        for _ in range(number):
            C = [c for b in raw[offset:offset+size] for c in (b&15,b>>4)]
            assert len(C)==2*size
            if len(full)%2: assert C.pop()==15
            offset+=size
            A=MASK.unpack_from(raw,offset); offset+=MASK.size
            used=[0]*10
            for l,c in zip(full,C):
                assert 0<=c<14
                for v in l:
                    assert not (used[v]>>c)&1
                    used[v]|=1<<c
            assert all(0<=a<1<<14 and a.bit_count()==5 and not a&u for a,u in zip(A,used))
            assert all(sum((a>>c)&1 for a in A)<=4 for c in range(14))
            variants.append(C)
        total+=number
        assert no_bad_set(variants,[i for i,l in enumerate(full) if len(l)<=3]),idx
    assert offset==len(raw)==2618797 and total==78628
    print('PASS: 4919 exterior systems; 78628 cap-4 witnesses; every set of <=5 eligible lines separated.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions must be active; run without -O.')
    verify_multifile(Path(__file__).resolve().parent)
