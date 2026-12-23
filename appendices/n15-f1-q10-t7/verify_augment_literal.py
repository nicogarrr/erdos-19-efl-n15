#!/usr/bin/env python3
"""Check literal colours in half-open target windows, and reconcile regenerated receipts."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from verify import verify_colouring
from verify_augment import canonical,rows


def verify(a):
    lo,hi=a.window; count=0; checked=0; incidences=0
    for i,(z,signature,colour) in enumerate(rows(a.witnesses,(a.t,a.q))):
        count+=1
        if not lo<=i<hi: continue
        assert signature==canonical(a.t,a.q,signature),(i,signature)
        incidences+=verify_colouring(a.t,a.q,z,signature,colour)
        checked+=1
    assert 0<=lo<hi<=count and checked==hi-lo
    w=sha256(a.witnesses.read_bytes()).hexdigest()
    print(a.t,a.q,lo,hi,count,w,checked,105*checked,incidences)


def reconcile(a):
    w=sha256(a.witnesses.read_bytes()).hexdigest()
    count=sum(1 for _ in rows(a.witnesses,(a.t,a.q)))
    intervals=[]
    for file in a.receipts:
        ts,qs,los,his,ns,h,checkeds,ps,inc=file.read_text(encoding='ascii').split()
        t,q,lo,hi,n,checked,pairs,inc=map(int,(ts,qs,los,his,ns,checkeds,ps,inc))
        assert (t,q,n,h)==(a.t,a.q,count,w)
        assert 0<=lo<hi<=n and checked==hi-lo and pairs==105*checked and inc>=2*checked
        intervals.append((lo,hi,pairs,inc))
    end=0; pp=ii=0
    for lo,hi,pairs,inc in sorted(intervals):
        assert lo==end
        end=hi; pp+=pairs; ii+=inc
    assert end==count
    print(f'PASS literal t={a.t} q={a.q} shards={len(intervals)} orbits={count} pair_owners={pp} colour_incidences={ii}')


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=ArgumentParser(); p.add_argument('t',type=int); p.add_argument('q',type=int)
    p.add_argument('witnesses',type=Path)
    s=p.add_mutually_exclusive_group(required=True)
    s.add_argument('--window',nargs=2,type=int); s.add_argument('--receipts',nargs='+',type=Path)
    a=p.parse_args()
    if a.window: verify(a)
    else: reconcile(a)

if __name__=='__main__': main()
