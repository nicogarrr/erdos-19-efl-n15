#!/usr/bin/env python3
"""Ground and emit C++ audit input, after full isolated and separate-row verification.
Usage: python f1_at_most_one_heavy.py > one-heavy-input.txt
"""
from pathlib import Path
import contextlib
import gzip
import json
import sys
import f1_isolated_verify as base
from f1_separate_rows_verify import MASK, verify_multifile


def verify_and_emit(path):
    # The separate-row replay verifies all variants and all small separations.
    with contextlib.redirect_stdout(sys.stderr):
        verify_multifile(path)
    with gzip.open(path/'f1_isolated_colours.json.gz','rt') as f:
        data=[tuple(tuple(l) for l in x[0]) for x in json.load(f)]
    raw=gzip.decompress((path/'f1_separate_rows_colours.bin.gz').read_bytes())
    at=0
    print(len(data))
    for L in data:
        occupied=0
        for l in L:occupied|=base.pairmask(l)
        full=[*L,*(p for i,p in enumerate(base.P) if not occupied>>i&1)]
        eligible=[i for i,l in enumerate(full) if len(l)<=3]
        size=(len(full)+1)//2
        number=raw[at]; at+=1
        print(len(eligible),number)
        print(*(sum(1<<v for v in full[i]) for i in eligible))
        for _ in range(number):
            C=[c for b in raw[at:at+size] for c in (b&15,b>>4)]; at+=size
            A=MASK.unpack_from(raw,at);at+=MASK.size
            print(*(C[i] for i in eligible),*A)
    assert at==len(raw)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions must be active; run without -O.')
    verify_and_emit(Path(__file__).resolve().parent)
