import hashlib
import json
import re
import subprocess
from pathlib import Path

base = Path(__file__).resolve().parent
refs = base / 'receipts'
out = base / 'replay'
out.mkdir(exist_ok=True)
census = out / 'census'
count_only = out / 'count-only'

def run(args, destination, reference):
    result = subprocess.run([str(x) for x in args], check=True, stdout=subprocess.PIPE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(result.stdout)
    assert result.stdout == reference.read_bytes(), reference

batch_count = 0
for m in range(10):
    key = f'm{m:02d}'
    d = refs / key
    od = out / key
    run([count_only, m], od / 'count-only.json', d / 'count-only.json')
    for band in ('low', 'high'):
        run([census, m, band, 'count'], od / f'{band}-count.json', d / f'{band}-count.json')
        matches = []
        for f in d.iterdir():
            match = re.fullmatch(r'(low|high)-(\d{3})-(\d{3})\.json', f.name)
            if match and match.group(1) == band:
                matches.append((int(match.group(2)), int(match.group(3)), f))
        matches.sort()
        if band == 'low':
            assert not matches, (m, matches)
        for start, end, f in matches:
            assert 0 <= start < end
            run([census, m, band, 'color', start, end], od / f.name, f)
            batch_count += 1
    audit = subprocess.run(['python3', str(base / 'audit-receipts.py'), str(m)],
                           check=True, stdout=subprocess.PIPE).stdout
    (out / f'{key}-audit.json').write_bytes(audit)
    assert audit == (refs / f'{key}-audit.json').read_bytes(), key
    data = json.loads(audit)
    assert data['low']['support_reps'] == data['low']['literal_colorings'] == 0
    if m == 0:
        assert data['high']['support_reps'] == 1
        assert data['high']['center_reps_by_k'] == [1, 0, 0, 0, 0, 0]
        assert data['high']['transversal_reps_by_k'] == [1, 0, 0, 0, 0, 0]
        assert data['high']['literal_colorings'] == 31
        assert data['high']['pair_owners'] == 3255
        assert data['high']['color_batches'] == 1

aggregate = subprocess.run(['python3', str(base / 'audit-range.py')],
                           check=True, stdout=subprocess.PIPE).stdout
(out / 'm00-m09-audit.json').write_bytes(aggregate)
assert aggregate == (refs / 'm00-m09-audit.json').read_bytes()
assert batch_count == 59, batch_count
files = sorted(out.rglob('*.json'))
assert len(files) == 100, len(files)
manifest = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out).as_posix()}\n' for p in files)
(base / 'REPLAY-SHA256SUMS').write_text(manifest, encoding='utf-8')
print({'status': 'verified', 'reproduced_colored_receipts': batch_count,
       'reproduced_json_outputs': len(files)})
