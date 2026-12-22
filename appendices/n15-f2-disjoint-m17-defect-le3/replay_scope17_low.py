from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import ast,sys,json
base=Path(__file__).parent/'original';sys.path.insert(0,str(base))
file=base/'check_disjoint17_low.py'
counts=Counter();geometries=set()

def audit(n,F):
    if n==14:geometries.add((tuple(sorted(F['T'])),tuple(F['L'])))
    elif n==61:
        state=F['mark'][F['x'],F['u']]
        if F['danger']:counts['nonempty D_x']+=1
        if state&{13,14}:counts['reservation and D_x selection on same edge']+=1
        if F['danger'] and state&{13,14}:counts['reservation and nonempty D_x on same edge']+=1
        if F['danger']&F['keep']((F['x'],F['u'])):counts['D_x intersects list being restricted']+=1
    elif n==74:
        if F['mode']==(3,5):
            assert len(F['spared'])==2
            counts['(5,3) two protected leaves']+=1
        counts['witnesses chosen']+=len(F['small'])
    elif n==101:counts['omission samples']+=1
    elif n==104 and F['repl'] is not None:counts['compatible one-triple replacements']+=1

class Hooks(ast.NodeTransformer):
    hooks={14:ast.Assign,61:ast.Expr,74:ast.For,101:ast.Assign,104:ast.If}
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
