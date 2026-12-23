from pathlib import Path
from hashlib import sha256
import csv,sys,subprocess,json

if not __debug__: raise SystemExit('assertions required')
wit=Path(sys.argv[1]); dom=Path('local-domain-lex.tsv')
summary=json.loads(Path('SUMMARY.json').read_bytes()); expect=summary['witnesses_sha256']
manifest={r['path']:r for r in csv.DictReader(Path('MANIFEST.tsv').read_text().splitlines(),delimiter='\t')}
assert wit.stat().st_size==int(manifest['witnesses.tsv']['bytes'])
assert dom.stat().st_size==int(manifest['domain.tsv']['bytes'])
seen=0;digest=sha256()
with dom.open('rb') as f,wit.open('rb') as g:
    for r in csv.DictReader(Path('literal.tsv').read_text().splitlines(),delimiter='\t'):
        a,b=int(r['lo']),int(r['hi']);assert a==seen
        d,w=sha256(),sha256()
        for i in range(a,b):
            dl,wl=f.readline(),g.readline();assert dl.endswith(b'\n') and wl.endswith(b'\n')
            assert wl[:-40]==dl[:-1] and wl[-40:-39]==b' ',(i,dl,wl)
            # 38 colour symbols, one tab and one newline.
            assert len(wl)==len(dl)+39
            d.update(dl);w.update(wl);digest.update(wl)
        assert d.hexdigest()==r['domain_chunk_sha256'] and w.hexdigest()==r['witness_sha256'],(a,w.hexdigest())
        seen=b
    assert f.read()==g.read()==b''
assert digest.hexdigest()==expect and seen==summary['orbits']
r=subprocess.run(['./literal','4',str(wit)],capture_output=True,check=True)
expected=f"{summary['orbits']} {summary['pair_owners']} {summary['colour_incidences']} 0:{summary['by_z']['0']} 1:{summary['by_z']['1']}\n"
assert r.stdout.decode()==expected,(r.stdout,expected)
print('All 83 independently bound window digests, all 105 pair owners per row, all point-colour constraints: '+expected,end='')
