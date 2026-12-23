from copy import deepcopy
from verify import stream, plancheck, witness
F=stream('fixtures.jsonl');O=stream('witnesses.jsonl');P=stream('plans.jsonl')

def check(label,fn):
    try:fn()
    except ValueError as e:print(f'REJECTED {label}: {e}')
    else:raise RuntimeError(f'accepted {label}')
r=F[0];o=O[0]
x=deepcopy(o);x['lifts'][1]=x['lifts'][0];check('reused compatibility pair',lambda:witness(r,x))
x=deepcopy(o);x['matching8'].pop();check('missing special match edge',lambda:witness(r,x))
x=deepcopy(o);x['reserves'][0][1]=x['exceptions'][0][2];check('reservation at contact',lambda:witness(r,x))
x=deepcopy(o);x['colours'].pop();check('omitted pair',lambda:witness(r,x))
x=deepcopy(P[0]);x['ordinary'][0]=3;check('bad A slot count',lambda:plancheck([x],0,1))
