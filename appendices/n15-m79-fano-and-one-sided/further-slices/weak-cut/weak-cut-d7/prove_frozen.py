#!/usr/bin/env python3
from pathlib import Path
import sys
from pysat.formula import CNF
from pysat.solvers import Solver

cnf=Path(sys.argv[1]); proof=cnf.with_suffix('.drat'); solver=sys.argv[2] if len(sys.argv)>2 else 'cadical195'
formula=CNF(from_file=str(cnf))
with Solver(name=solver,bootstrap_with=formula.clauses,with_proof=True) as s:
    assert s.solve() is False
    raw=s.get_proof()
    assert raw and '0' in raw
    with proof.open('w') as f:
        for line in raw:f.write(line+'\n')
    print(solver,'UNSAT',len(raw),s.accum_stats(),proof,flush=True)
