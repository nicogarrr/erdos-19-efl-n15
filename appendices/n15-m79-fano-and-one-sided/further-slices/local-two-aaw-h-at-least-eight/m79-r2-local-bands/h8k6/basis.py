from itertools import combinations, permutations, product
from pysat.solvers import Cadical195
import json
import sys
from w_palette import palette
from w3 import choose
from pathlib import Path
from core import A,W,V,geo,deg,require

def colour(L,n,forbid):
    cs=[[n*i+j+1 for j in range(n)] for i in range(len(L))];cnf=cs+[]
    for t,cc in zip(L,cs):
        cnf.extend((-a,-b) for a,b in combinations(cc,2))
        cnf.extend((-cc[k],) for k in forbid(t))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]): cnf.extend((-x,-y) for x,y in zip(cs[i],cs[j]))
    with Cadical195(bootstrap_with=cnf) as S:
        require(S.solve(),'colour stage UNSAT'); mm=set(S.get_model())
    return {t:next(i for i,c in enumerate(cc) if c in mm) for t,cc in zip(L,cs)}

