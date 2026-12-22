from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import ast,sys,json
base=Path(__file__).parent/'original';sys.path.insert(0,str(base))
file=base/'check_disjoint17_high.py'
counts=Counter();geometries=set()

def audit(n,F):
    if n==13:geometries.add((tuple(sorted(F['T'])),tuple(F['L'])))
    elif n==75:
        if F['split'] is not None:counts['direct 4x4 colorings']+=1
        if F['uses_gamma']:
            counts['gamma reserved']+=1
            if any(F['d'][w]==0 for w in F['L'][F['colors'].index(12)]):counts['gamma long contains a defect-zero W']+=1
    elif n==116:
        if F['d'][F['a']]==5 and F['triangle_opp'] is not None:
            counts['D5 opposite triangle']+=1
            b0,w0,_=F['spec'][1]
            assert b0!=F['triangle_opp']
            if F['d'][w0]>=2:counts['D5 opposite triangle and alpha reserved at a hub']+=1
            if len(set.union(*(F['keep'](e) for e in F['rem'])))==3:counts['D5 opposite triangle common terna']+=1
    elif n==147:counts['directed 4x4-source samples']+=1
    elif n==150:counts['omission samples']+=1
    elif n==153 and F['repl'] is not None:counts['compatible one-triple replacements']+=1

class Hooks(ast.NodeTransformer):
    hooks={13:ast.Assign,75:ast.If,116:ast.For,147:ast.AugAssign,150:ast.Assign,153:ast.If}
    done=set()
    def generic_visit(self,node):
        node=super().generic_visit(node)
        if isinstance(node,ast.stmt):
            n=node.lineno
            if n in self.hooks and n not in self.done and isinstance(node,self.hooks[n]):
                self.done.add(n)
                hook=ast.parse(f'audit({n},locals())').body[0]
                return [ast.copy_location(hook,node),node]
        return node

parsed=ast.fix_missing_locations(Hooks().visit(ast.parse(file.read_text(),filename=str(file))))
with redirect_stdout(StringIO()) as capture:
    exec(compile(parsed,str(file),'exec'),{'__name__':'__main__','audit':audit})
receipt=json.loads(capture.getvalue())
assert sum(counts[k] for k in ('compatible one-triple replacements','omission samples','directed 4x4-source samples'))==receipt['literal_15_point_controls']
assert len(geometries)>0
print(json.dumps({'coverage':dict(sorted(counts.items())),'distinct_labelled_geometry_count':len(geometries),'receipt_status':receipt['status'],'receipt_literal_count':receipt['literal_15_point_controls']},indent=2))
