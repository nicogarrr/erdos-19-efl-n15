from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path(__file__).resolve().parent
for label,n,mutate,why in (
 ('A omission','h8-marked-a.tsv',lambda s:s.split('\n',1)[1],'A coverage incomplete'),
 ('double-fusion erasure','h8-double-w.tsv',lambda s:'','exceptional root and row partition uncovered'),
 ('literal omission','h8-literal.json',lambda s:'[]','literal h8 witness omitted'),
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
