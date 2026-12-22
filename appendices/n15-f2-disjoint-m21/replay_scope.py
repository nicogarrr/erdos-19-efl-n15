from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).parent/'original'))
import check_disjoint21 as c
stats=Counter();labelled=set();source=c.run

def audited(t,h):
    labelled.add((tuple(sorted(t)),tuple(h)))
    return source(t,h)

def local(f,event,arg):
    if event!='line':return local
    n=f.f_lineno
    if n==57:
        k=len(f.f_locals['shared']);stats[f'hubs shared {k} avoidance checked']+=1
        if f.f_locals['bad']:
            stats[f'hubs shared {k} nonempty bad']+=1
            if f.f_locals['bad'] & f.f_locals['keep'](f.f_locals['O1'][f.f_locals['x']]):stats[f'hubs shared {k} bad in first list']+=1
    if n in {37,64,70,72}:
        stats[{37:'opposite anchor reserved',64:'initial four-shared SDR needed change',70:'four-shared SDR swap',72:'initial four-shared SDR worked'}[n]]+=1
    if n==68 and f.f_locals['e'] is not None:stats['four-shared SDR replacement']+=1
    if n in {100,104}:
        stats[{100:'alternative Latin orders',104:'cyclic omission samples'}[n]]+=1
    if n==108 and f.f_locals.get('mod') is not None:stats['one-triple replacements']+=1
    return local

def dispatch(f,event,arg):
    if event=='call' and f.f_code in (source.__code__,c.main.__code__):return local
    return None

c.run=audited
sys.settrace(dispatch)
with redirect_stdout(StringIO()) as captured:c.main()
sys.settrace(None)
print(json.dumps({'coverage':dict(sorted(stats.items())),'distinct_labelled_geometry_count':len(labelled),'receipt_literal_count':json.loads(captured.getvalue())['literal_15_point_controls']},indent=2))
