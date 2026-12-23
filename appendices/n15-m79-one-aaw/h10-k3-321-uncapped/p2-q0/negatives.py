from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path(__file__).resolve().parent
for label,n,part,why in (
 ('omit A witness','h10-bound-a-p2.tsv','A','A witness omitted'),
 ('erase a W root','h10-bound-w-q0.tsv','W','W rooted row assignment uncovered'),
):
    with TemporaryDirectory() as td:
        p=Path(td)
        for x in src.glob('*.tsv'):
            if x.name!=n:(p/x.name).symlink_to(x);continue
            cut=x.read_text().splitlines()
            if part=='A':keep=cut[1:]
            else:
                key=cut[0].split()[:3];keep=[l for l in cut if l.split()[:3]!=key]
            (p/x.name).write_text('\n'.join(keep)+'\n')
        r=run([sys.executable,str(src/'verify.py'),str(p),part],capture_output=True,text=True)
        if not r.returncode or why not in r.stderr:raise ValueError((label,r.returncode,r.stderr))
        print(label+': rejected')
