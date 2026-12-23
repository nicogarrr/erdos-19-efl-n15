#!/usr/bin/env python3
"""Separately replay exact coverage and the literal colours in disjoint windows."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from verify_q10_dense import all_packs, canonical, PAIRS, PBIT, PARENT_SHA, points, Q, SIZES, TRIPLES
from verify_augment import rows
from verify_augment_literal import verify, reconcile
from verify import verify_colouring

def digest(p):
    with p.open('rb') as f:
        h=sha256()
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
        return h.hexdigest()

def load_witness(p,t):
    zhist=Counter(); idx={}
    with p.open('rb') as f:
        for i,row in enumerate(f):
            tt,qq,zz,sig,_=row.split()
            assert tt==str(t).encode() and qq==b'10'
            z=int(zz); key=zz+b' '+sig
            assert key not in idx
            idx[key]=i; zhist[z]+=1
    assert idx
    return idx,zhist

def coverage(a):
    assert digest(a.parent)==PARENT_SHA
    idx,_=load_witness(a.witnesses,a.t)
    W=digest(a.witnesses)
    picks=bytearray(len(idx)); raw=0; total=0
    for i,(z,sig,_) in enumerate(rows(a.parent,(0,Q))):
        total+=1
        if not a.lo<=i<a.hi: continue
        geom=points(z,sig)
        avail=sum(PBIT[x,y] for x,y in PAIRS if not geom[x]&geom[y])
        assert avail.bit_count()==35
        T=tuple(x for x in TRIPLES if x[1]&avail==x[1])
        for pack in all_packs(T,a.t):
            assert len(pack)==a.t
            raw+=1; h=geom.copy()
            for j,abc in enumerate(pack,len(SIZES)):
                for v in abc: h[v]|=1<<j
            sig=canonical(a.t,Q,tuple(sorted(x for x in h if x.bit_count()>=2)))
            key=(str(h.count(0))+' '+'.'.join(map(str,sig))).encode('ascii')
            assert key in idx, key
            picks[idx[key]]=1
    assert total==5021 and 0<=a.lo<a.hi<=total
    tmp=a.output.with_suffix('.tmp')
    with tmp.open('wb') as f:
        f.write(f'{a.t} {W} {PARENT_SHA} {a.lo} {a.hi} {total} {raw}\n'.encode('ascii'))
        f.write(picks)
    tmp.replace(a.output)
    print(f'PASS coverage t={a.t} q=10 window=[{a.lo},{a.hi}) packs={raw} found={picks.count(1)}')

def union(a):
    idx,byz=load_witness(a.witnesses,a.t)
    W=digest(a.witnesses); count=len(idx); seen=0; pieces=[]
    for path in a.shards:
        with path.open('rb') as f:
            t,w,p,lo,hi,total,raw=f.readline().decode('ascii').split()
            assert (int(t),w,p,int(total))==(a.t,W,PARENT_SHA,5021)
            data=f.read(); assert len(data)==count and data.count(0)+data.count(1)==count
            lo,hi,raw=map(int,(lo,hi,raw)); assert 0<=lo<hi<=5021 and raw>=data.count(1)
            seen |= int.from_bytes(data,'little'); pieces.append((lo,hi,raw))
    end=0; raw=0
    for lo,hi,extra in sorted(pieces):
        assert lo==end
        end=hi; raw+=extra
    assert end==5021 and seen.bit_count()==count
    print(f'PASS full coverage t={a.t} q=10 windows={len(pieces)} parents={end} packs={raw} orbits={dict(sorted(byz.items()))} witness_sha={W}')

def literal_owners(a):
    # Canonicality is proved by exact coverage equality, not by this phase.
    lo,hi=a.window; count=checked=incidences=0
    with a.witnesses.open() as f:
        for i,line in enumerate(f):
            count+=1
            if lo<=i<hi:
                ts,qs,z,sig,colour=line.split()
                assert (int(ts),int(qs))==(a.t,Q)
                ms=tuple(map(int,sig.split('.')))
                assert ms==tuple(sorted(set(ms)))
                assert all(m.bit_count()>=2 and m < (1<<(1+a.t+Q)) for m in ms)
                incidences+=verify_colouring(a.t,Q,int(z),ms,colour)
                checked+=1
    assert 0<=lo<hi<=count and checked==hi-lo
    print(a.t,Q,lo,hi,count,digest(a.witnesses),checked,105*checked,incidences)

def main():
    if not __debug__: raise SystemExit('do not run with -O')
    p=argparse.ArgumentParser(); p.add_argument('t',type=int,choices=(5,6,7)); p.add_argument('witnesses',type=Path)
    s=p.add_subparsers(dest='action',required=True)
    w=s.add_parser('coverage'); w.add_argument('parent',type=Path); w.add_argument('lo',type=int); w.add_argument('hi',type=int); w.add_argument('output',type=Path)
    u=s.add_parser('union'); u.add_argument('shards',nargs='+',type=Path)
    l=s.add_parser('literal'); l.add_argument('window',nargs=2,type=int)
    f=s.add_parser('literal-owners'); f.add_argument('window',nargs=2,type=int)
    r=s.add_parser('reconcile'); r.add_argument('receipts',nargs='+',type=Path)
    a=p.parse_args(); a.q=Q
    {'coverage':coverage,'union':union,'literal':verify,'literal-owners':literal_owners,'reconcile':reconcile}[a.action](a)

if __name__=='__main__': main()
