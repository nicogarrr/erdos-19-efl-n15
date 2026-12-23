from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path(__file__).resolve().parent
for label,n,part,why in (
 ('erase A ninth-colour repairs','h10-other-a9.tsv','A','missing A ninth-colour repair'),
 ('erase 411 W ninth-colour witnesses','h10-quad-nine-w.tsv','W411','W rooted row assignment uncovered'),
 ('literal omission','literal-h10-other.json','literal','literal h10 witness omitted'),
):
    with TemporaryDirectory() as td:
        p=Path(td)
        for x in src.iterdir():
            if x.suffix not in ('.tsv','.json'):continue
            if x.name==n:(p/x.name).write_text('[]' if x.suffix=='.json' else '')
            else:(p/x.name).symlink_to(x)
        r=run([sys.executable,str(src/'verify.py'),str(p),part],capture_output=True,text=True)
        if not r.returncode or why not in r.stderr:raise ValueError((label,r.returncode,r.stderr))
        print(label+': rejected')
