from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import ast,sys,json
base=Path(__file__).parent/'original';sys.path.insert(0,str(base))
file=base/'check_disjoint18.py'
stats=Counter();geometries=set()

def audit(n,d):
    if n==14:
        geometries.add((tuple(sorted(d['T'])),tuple(d['L'])))
    elif n==148:stats['omission samples']+=1
    elif n==151:
        if d['repl'] is not None:stats['compatible one-triple replacements']+=1
    elif n==79:
        if len(set.union(*d['R']))<3:stats['same-side SDR attempt rejected']+=1
    elif n==83:
        if len(d['X'])==3 and d['pq'] in d['star']:stats['opposite-side triangle needed restriction']+=1
    elif n==86:
        if d['ds']==(2,2,2) and d['d'][d['p']]==4:
            stats['private 4 / (2,2,2,1): original marked '+('hub' if d['d'][d['wo']]>1 else 'singleton')]+=1
    elif n==99:
        B=d['ban'];N=list(B.values())
        stats['(3,3,1) marked edges '+str(len(B))]+=1
        if N:
            assert len(set.union(*N))==sum(map(len,N))
            stats['(3,3,1) total nonempty D_x']+=sum(bool(s) for s in N)
            stats['(3,3,1) D_x intersects its marked list']+=sum(bool(s&d['keep'](e)) for e,s in B.items())
    elif n==124:
        if d['ds']==(3,4):stats['W (4,3) order 3 then 4']+=1

class Hooks(ast.NodeTransformer):
    def generic_visit(self,node):
        node=super().generic_visit(node)
        if isinstance(node,ast.stmt) and node.lineno in {14,79,83,86,99,124,148,151}:
            if node.lineno in {79,151} and not isinstance(node,ast.If):return node
            if node.lineno==83 and not isinstance(node,ast.Expr):return node
            if node.lineno==99 and not isinstance(node,ast.Expr):return node
            if hasattr(self,'complete') and node.lineno in self.complete:return node
            if not hasattr(self,'complete'):self.complete=set()
            self.complete.add(node.lineno)
            hook=ast.parse(f'audit({node.lineno},locals())').body[0]
            return [ast.copy_location(hook,node),node]
        return node

parsed=ast.fix_missing_locations(Hooks().visit(ast.parse(file.read_text(),filename=str(file))))
with redirect_stdout(StringIO()) as capture:
    exec(compile(parsed,str(file),'exec'),{'__name__':'__main__','audit':audit})
receipt=json.loads(capture.getvalue())
assert stats['compatible one-triple replacements']+stats['omission samples']==receipt['literal_15_point_controls']
assert len(geometries)>0
print(json.dumps({'coverage':dict(sorted(stats.items())),'distinct_labelled_geometry_count':len(geometries),'receipt_status':receipt['status'],'receipt_literal_count':receipt['literal_15_point_controls']},indent=2))
