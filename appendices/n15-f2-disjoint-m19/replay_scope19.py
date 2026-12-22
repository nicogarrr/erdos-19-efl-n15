from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).parent/'original'))
import check_disjoint19 as c
stats=Counter();labelled=set();source=c.run

def audited(t,h):
    labelled.add((tuple(sorted(t)),tuple(h)))
    return source(t,h)

def local(f,event,arg):
    if event!='line':return local
    n=f.f_lineno
    if n==133 or (n==136 and f.f_locals['repl'] is not None):stats['omission samples' if n==133 else 'compatible one-triple replacements']+=1
    if n==85:stats['(3,3) restrictions outside C: '+str(len(f.f_locals['ban']))]+=1
    if n==93:
        stats['(3,2,1) danger rule tested']+=1
        if f.f_locals['danger']:stats['nonempty danger set']+=1
        if f.f_locals['danger']&f.f_locals['keep'](f.f_locals['q']):stats['danger actually on first list']+=1
    if n==113:
        ab=f.f_locals['AB']; ds=Counter(x for e in ab for x in e)
        if sorted(ds.values())==[2,2,2,3,3]:stats['AB prism among original controls']+=1
    return local

def dispatch(f,event,arg):
    if event=='call' and f.f_code in (source.__code__,c.main.__code__):return local
    return None

c.run=audited
sys.settrace(dispatch)
with redirect_stdout(StringIO()) as captured:c.main()
sys.settrace(None)
print(json.dumps({'coverage':dict(sorted(stats.items())),'distinct_labelled_geometry_count':len(labelled),'receipt_literal_count':json.loads(captured.getvalue())['literal_15_point_controls']},indent=2))
