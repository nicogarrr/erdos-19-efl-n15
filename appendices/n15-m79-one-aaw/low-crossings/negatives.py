from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import permutations
from verify import bits, line_data, transport
from subprocess import run
import sys
src=Path(__file__).resolve().parent
modes=[('A omission','marked-a.tsv',lambda s:'\n'.join(s.splitlines()[1:])+'\n','A coverage incomplete'),('W root omission','root-w-repairs.tsv',lambda s:'\n'.join(s.splitlines()[1:])+'\n','missing rooted W repair'),('literal witness omission','literal-h5-witnesses.json',lambda s:'[]\n','literal h5 witness omitted')]
def kill_A_repair(s):
    rows=[line.split() for line in s.splitlines()]
    target=next(r for r in rows if r[3]=='0000300' and r[-1]=='-')
    _,T,_=line_data(7,False,3); I={t:i for i,t in enumerate(T)}
    var=(2,3,5,6); orbit=set()
    for z in permutations(var):
        p=dict(zip(var,z,strict=True)); act=[I[sum(1<<p.get(i,i) for i in bits(t))] for t in T]
        orbit.add(transport(int(target[4]),act))
    return '\n'.join(' '.join(r[:-1]+['-'] if r[:4]==target[:4] and int(r[4]) in orbit else r) for r in rows)+'\n'
modes.append(('A alternate-slot erasure','marked-a.tsv',kill_A_repair,'A special-reserve choice not repaired'))
for label,file,mutate,expect in modes:
    with TemporaryDirectory() as td:
        path=Path(td)
        for n in ('marked-a.tsv','root-w-repairs.tsv','base-w.tsv','literal-input.tsv','literal-h5-witnesses.json'):
            if n==file:(path/n).write_text(mutate((src/n).read_text()))
            else:(path/n).symlink_to(src/n)
        p=run([sys.executable,str(src/'verify.py'),str(path)],capture_output=True,text=True)
        if p.returncode==0 or expect not in p.stderr:raise RuntimeError((label,p.returncode,p.stderr))
        print(label,': rejected')
