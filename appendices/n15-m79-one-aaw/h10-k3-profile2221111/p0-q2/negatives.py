from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path(__file__).resolve().parent
for label,n,mutate,part,why in (
 ('A omission','marked-a.tsv',lambda s:s.split('\n',1)[1],'A','A witness omitted'),
 ('erase ninth-palette repairs','h10-q2-nine-w.tsv',lambda s:'','W','W rooted row assignment uncovered'),
 ('W orbit omission','h10-q2-orbits.tsv',lambda s:s.split('\n',1)[1],'W','W orbits missing'),
):
    with TemporaryDirectory() as td:
        p=Path(td)
        for x in src.glob('*.tsv'):
            if x.name==n:(p/x.name).write_text(mutate(x.read_text()))
            else:(p/x.name).symlink_to(x)
        r=run([sys.executable,str(src/'verify.py'),str(p),part],capture_output=True,text=True)
        if not r.returncode or why not in r.stderr:raise ValueError((label,r.returncode,r.stderr))
        print(label+': rejected')
