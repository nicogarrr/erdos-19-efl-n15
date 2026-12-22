from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import ast,sys,json
base=Path(__file__).parent/'original';sys.path.insert(0,str(base))
file=base/'check_disjoint16_low.py'
counts=Counter();geometries=set()

def audit(n,F):
    if n==14:geometries.add((tuple(sorted(F['T'])),tuple(F['L'])))
    elif n==53:counts['fallback to A witness']+=1
    elif n==67:
        if F['fork'].startswith('W_3321'):
            counts['(3,3,2,1) marked edges excluding witness']+=1
            assert 13 not in F['mark'][F['x'],F['u']]
            if F['danger']:counts['(3,3,2,1) nonempty D_x']+=1
            if F['danger']&F['keep']((F['x'],F['u'])):counts['(3,3,2,1) D_x intersects restricted list']+=1
    elif n==126 and F['temporary']:counts['K5 second reserve protected in first hub']+=1
    elif n==159:counts['omission samples']+=1
    elif n==162 and F['repl'] is not None:counts['compatible one-triple replacements']+=1

class Hooks(ast.NodeTransformer):
    hooks={14:ast.Assign,53:ast.Assign,67:ast.Expr,126:ast.If,159:ast.Assign,162:ast.If}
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
assert counts['compatible one-triple replacements']+counts['omission samples']==receipt['literal_15_point_controls']
assert len(geometries)>0
print(json.dumps({'coverage':dict(sorted(counts.items())),'distinct_labelled_geometry_count':len(geometries),'receipt_status':receipt['status'],'receipt_literal_count':receipt['literal_15_point_controls']},indent=2))
