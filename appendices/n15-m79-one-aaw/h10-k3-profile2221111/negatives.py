from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path(__file__).resolve().parent
for label,n,mutate,part,why in (
 ('A omission','h10-marked-a.tsv',lambda s:s.split('\n',1)[1],'A','A witness omitted'),
 ('erase ninth-palette repairs','h10-nine3-w.tsv',lambda s:'','W','W rooted row assignment uncovered'),
 ('literal omission','literal-h10.json',lambda s:'[]','literal','literal h10 witness omitted'),
):
    with TemporaryDirectory() as td:
        p=Path(td)
        for x in src.iterdir():
            if x.suffix not in ('.tsv','.json'):continue
            if x.name==n:(p/x.name).write_text(mutate(x.read_text()))
            else:(p/x.name).symlink_to(x)
        r=run([sys.executable,str(src/'verify.py'),str(p),part],capture_output=True,text=True)
        if not r.returncode or why not in r.stderr:raise ValueError((label,r.returncode,r.stderr))
        print(label+': rejected')
