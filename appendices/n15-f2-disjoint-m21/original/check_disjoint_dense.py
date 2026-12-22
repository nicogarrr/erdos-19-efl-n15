#!/usr/bin/env python3
"""Literal controls for the disjoint dense-transversal proof, not a census."""
from collections import Counter
from itertools import combinations
import json
from check_literal import complete,literal
from verify_disjoint5 import w_types

A=tuple(range(5));B=tuple(range(5,10));W=tuple(range(10,15));ALL=tuple(range(15))

def search(lines,used):
    todo=set(lines); out={}
    def rec():
        if not todo:return True
        def cand(e):return set(ALL).difference(*(used[v] for v in e))
        e=min(todo,key=lambda q:(len(cand(q)),q));todo.remove(e)
        for c in sorted(cand(e)):
            out[e]=c
            for v in e:used[v].add(c)
            if rec():return True
            del out[e]
            for v in e:used[v].remove(c)
        todo.add(e);return False
    assert rec(),lines
    return out

def run(T,L):
    Q=complete(ALL,[A,B,*L,*T]); used=[set() for _ in ALL]; co={}
    def add(e,c):
        assert all(c not in used[v] for v in e)
        co[e]=c
        for v in e:used[v].add(c)
    add(A,13);add(B,14)
    for t in T:
        S=set(range(13)).difference(*(used[v] for v in t)); add(t,min(S))
    for e,c in zip(L,[13,14]):add(e,c)
    we=[e for e in Q if len(e)==2 and e[0] in W and e[1] in W]
    assert all(len(set(ALL).difference(*(used[v] for v in e)))>=5-len(L) for e in we)
    co.update(search(we,used))
    rest=[e for e in Q if e not in co]
    deg=Counter(v for e in rest for v in e)
    m=25-len(T)
    hub=next((v for v in deg if deg[v]==4),None)
    if hub is None:case='cycles' if m else 'complete'
    elif hub in W:case='W_hub'
    else:case='anchor_side_hub'
    co.update(search(rest,used));literal(Q,co)
    return (m,case)

def main():
    T0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    ctr=Counter()
    for E in sorted(w_types()):
        L=[tuple(W[i] for i in e) for e in E]
        for k in range(3):
            for omit in combinations(T0,k):ctr[run([t for t in T0 if t not in omit],L)]+=1
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(ctr.values()),'branches':[[k,case,n] for (k,case),n in sorted(ctr.items())],'scope':'literal controls on one full Latin transversal array with 0/1/2 deletions, not a census'},indent=2))

if __name__=='__main__':main()
