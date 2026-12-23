#!/usr/bin/env python3
"""Independently verify full cap-4 witnesses, then append to a hash-anchored bank.
Runs with the Python standard library. No search generator is trusted.
"""
import argparse, gzip, hashlib, json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as src:
        for block in iter(lambda:src.read(1<<20), b''): h.update(block)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('core_data',type=Path)
    p.add_argument('input_bank',type=Path)
    p.add_argument('expected_input_sha256')
    p.add_argument('witnesses',type=Path)
    a=p.parse_args()
    require(digest(a.input_bank)==a.expected_input_sha256,'wrong input bank hash')
    with gzip.open(a.core_data,'rt') as f:
        cores=json.load(f)
    require(len(cores)==4919,'wrong exterior core count')
    all_pairs=list(combinations(range(10),2))
    complete=[]
    for key,*unused in cores:
        occupied=set()
        for l in key:
            require(l==sorted(set(l)) and len(l) in (3,4) and all(type(x)==int and 0<=x<=9 for x in l),'bad core geometry')
            ps=set(combinations(l,2)); require(not (occupied & ps),'reused pair in core'); occupied|=ps
        complete.append(list(key)+[list(pair) for pair in all_pairs if pair not in occupied])
    raw=json.loads(a.witnesses.read_text())
    extra=defaultdict(list)
    seen=set()
    for i, record in enumerate(raw):
        require(isinstance(record,list) and len(record)==3, f'record {i}: structure')
        idx, col, avail=record
        require(type(idx)==int and 0<=idx<len(complete),f'record {i}: core index')
        full=complete[idx]
        require(len(col)==len(full),f'record {i}: exterior colour count')
        used=[set() for _ in range(10)]
        for line,c in zip(full,col):
            require(type(c)==int and 0<=c<14 and all(c not in used[x] for x in line),f'record {i}: exterior conflict')
            for x in line: used[x].add(c)
        require(len(avail)==10,f'record {i}: private count')
        tally=Counter()
        for x, row in enumerate(avail):
            require(len(row)==len(set(row))==5 and all(type(c)==int and 0<=c<14 and c not in used[x] for c in row),f'record {i}: invalid free selections')
            tally.update(row)
        require(max(tally.values())<=4,f'record {i}: colour degree exceeds four')
        result=tuple(c for l,c in zip(full,col) if len(l)<=3)+tuple(sum(1<<c for c in row) for row in avail)
        require((idx,result) not in seen,f'record {i}: duplicate supplement'); seen.add((idx,result))
        extra[idx].append(result)
    with a.input_bank.open() as f:
        require(int(f.readline())==len(complete),'wrong bank core count');print(len(complete))
        for idx, full in enumerate(complete):
            n,b=map(int,f.readline().split())
            row=f.readline().strip()
            literal=[sum(1<<x for x in l) for l in full if len(l)<=3]
            require(len(literal)==n and literal==list(map(int,row.split())) and b>0,f'bank mismatch at core {idx}')
            print(n,b+len(extra.get(idx,())));print(row)
            for _ in range(b):
                old=f.readline().strip()
                require(len(old.split())==n+10,f'bad bank witness at core {idx}')
                print(old)
            for x in extra.get(idx,()): print(*x)
        require(not f.read(),'trailing bank input')
    print(f'PASS: {len(raw)} supplemental witnesses on {len(extra)} cores.',file=sys.stderr)

if __name__=='__main__':main()
