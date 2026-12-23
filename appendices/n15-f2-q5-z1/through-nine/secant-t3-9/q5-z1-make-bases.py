#!/usr/bin/env python3
"""Reconstruct the Q5/z1 secant bases by the two previously audited methods.
Dependencies in this directory: build-q6-z1-neighbours.py, verify-q6-z1-neighbours.py.
Output on stdout: one line per normalized quad base, tagged by u.
"""
from pathlib import Path
from runpy import run_path
from collections import Counter

root=Path(__file__).parent
old=run_path(str(root/'build-q6-z1-neighbours.py'))
base=old['bases'];base.__globals__.update(QCOUNT=5, UMIN=0, UMAX=5)
left=[]
for u,quad,*other in base():
    left.append((u,tuple(sorted(tuple(line) for line in quad))))

v=run_path(str(root/'verify-q6-z1-neighbours.py'))
right=[]
for C,L,R in v['layouts'](5):
    for QL,_ in v['lifts'](C,L,R):
        right.append((len(C),tuple(sorted(QL))))
assert sorted(left)==sorted(right)
assert len(left)==len(set(left))==248
assert Counter(u for u,_ in left)=={3:11,4:119,5:118}
for j,(u,quad) in enumerate(sorted(left)):
    print(j,u,*[sum(1<<p for p in L) for L in quad])
