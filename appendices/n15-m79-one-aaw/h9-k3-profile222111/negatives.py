from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path(__file__).resolve().parent
for label,n,mutate,why in (
 ('A omission','marked-a.tsv',lambda s:s.split('\n',1)[1],'A witness omitted'),
 ('third-fusion erasure','h9-root-w.tsv',lambda s:'\n'.join(l for l in s.splitlines() if l.split()[2]!='3')+'\n','W rooted row assignment uncovered'),
 ('literal omission','literal-h9.json',lambda s:'[]','literal h9 witness omitted'),
):
    with TemporaryDirectory() as td:
        p=Path(td)
        for x in src.iterdir():
            if x.suffix not in ('.tsv','.json'):continue
            if x.name==n:(p/x.name).write_text(mutate(x.read_text()))
            else:(p/x.name).symlink_to(x)
        r=run([sys.executable,str(src/'verify.py'),str(p)],capture_output=True,text=True)
        if not r.returncode or why not in r.stderr:raise ValueError((label,r.returncode,r.stderr))
        print(label+': rejected')
