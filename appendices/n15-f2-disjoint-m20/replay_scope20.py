from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).parent/'original'))
import check_disjoint20 as c
stats=Counter();labelled=set();source=c.proof_run

def audited(t,h):
    labelled.add((tuple(sorted(t)),tuple(h)))
    return source(t,h)

def local(f,event,arg):
    if event!='line':return local
    n=f.f_lineno
    if n in (98,102):stats['omission samples' if n==98 else 'compatible one-triple replacements']+=1
    if n==68:
        v=f.f_locals['hubs'][0]
        stats['(3,2), four shared, forcing outside C, v saw anchor' if f.f_locals['used'][v]&{13,14} else '(3,2), four shared, forcing outside C, v saw no anchor']+=1
        assert len(f.f_locals['C'])==4
    return local

def dispatch(f,event,arg):
    if event=='call' and f.f_code in (source.__code__,c.main.__code__):return local
    return None

c.proof_run=audited
sys.settrace(dispatch)
with redirect_stdout(StringIO()) as captured:c.main()
sys.settrace(None)
print(json.dumps({'coverage':dict(sorted(stats.items())),'distinct_labelled_geometry_count':len(labelled),'receipt_literal_count':json.loads(captured.getvalue())['literal_15_point_controls']},indent=2))
