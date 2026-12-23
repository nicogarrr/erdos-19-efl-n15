#!/usr/bin/env python3
"""Reconcile regenerated coverage receipts; literal colour check remains separate."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from verify_augment import rows


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=ArgumentParser(); p.add_argument('t',type=int); p.add_argument('q',type=int)
    p.add_argument('witnesses',type=Path); p.add_argument('parents',type=Path)
    p.add_argument('shards',nargs='+',type=Path); a=p.parse_args()
    W=sha256(a.witnesses.read_bytes()).hexdigest(); P=sha256(a.parents.read_bytes()).hexdigest()
    total=sum(1 for _ in rows(a.witnesses,(a.t,a.q)))
    pt,pq=(a.t-1,a.q) if a.t else (0,a.q-1)
    parents=sum(1 for _ in rows(a.parents,(pt,pq)))
    pieces=[]; seen=set()
    for shard in a.shards:
        with shard.open(encoding='ascii') as f:
            ts,qs,st,sp,pc,w,pp=next(f).split()
            assert (int(ts),int(qs),int(pc),w,pp)==(a.t,a.q,parents,W,P)
            lo,hi=map(int,(st,sp)); assert 0<=lo<hi<=parents
            pieces.append((lo,hi)); seen.update(int(line) for line in f)
    end=0
    for lo,hi in sorted(pieces): assert lo==end; end=hi
    assert end==parents and seen==set(range(total))
    print(f'PASS full coverage t={a.t} q={a.q} parents={parents} shards={len(pieces)} orbits={total}')

if __name__=='__main__': main()
