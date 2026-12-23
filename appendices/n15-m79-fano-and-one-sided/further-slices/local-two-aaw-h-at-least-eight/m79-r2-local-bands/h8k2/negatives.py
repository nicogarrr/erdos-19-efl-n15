from copy import deepcopy
from verify import stream, plancheck, witness

P=stream('plans.jsonl');F=stream('fixtures.jsonl');O=stream('witnesses.jsonl')
rec=F[0];fixed=O[0]

def check(label,fn):
    try:fn()
    except ValueError as e:print(f'REJECTED {label}: {str(e)}')
    else:raise RuntimeError(f'accepted {label}')

x=deepcopy(fixed);x['reserve'][1]=x['exceptions'][1][2];check('reservation at declared contact',lambda:witness(rec,x))
x=deepcopy(fixed);x['colours'].pop();check('missing genuine line',lambda:witness(rec,x))
x=deepcopy(fixed);x['colours'][0][1]=x['colours'][1][1];check('same hue at point',lambda:witness(rec,x))
idx=next(i for i,o in enumerate(O) if o['matching8']); x=deepcopy(O[idx]);x['matching8']=[];check('missing M8 saturation',lambda:witness(F[idx],x))
idx=next(i for i,r in enumerate(P) if r['special_rows'][0] is not None);x=deepcopy(P[idx]);x['special_rows'][0]=x['exceptions'][x['order'][0]][0];check('barred deferral',lambda:plancheck([x],idx,idx+1))
