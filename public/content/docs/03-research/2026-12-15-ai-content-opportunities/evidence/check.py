"""Local integrity check for this research package. Does not contact external sites."""
import csv
import json
import re
from collections import Counter
from math import ceil, isclose
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
ev = root / 'evidence'

def rows(path):
    return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]

cards = rows(ev / 'evidence_cards.jsonl')
raw = [c for f in (ev / 'raw_notes').glob('*.jsonl') for c in rows(f)]
by_id = {c['id']: c for c in cards}
assert len(cards) == len(raw) == len(by_id) == 110
assert by_id == {c['id']: c for c in raw}
assert Counter(c['source_tier'] for c in cards) == {'A': 78, 'B': 22, 'C': 10}
assert sum(c['source_url'].startswith('https://') for c in cards) == 103
index = (ev / 'sources.md').read_text()
for c in cards:
    assert all(c[k] for k in ('source_url', 'title', 'quote_or_data', 'bias_risk', 'hypothesis_ids'))
    assert c['date_observed'] == '2026-12-15'
    assert not c['date_published'] or c['date_published'] <= c['date_observed']
    assert all(re.fullmatch('H[1-8]', h) for h in c['hypothesis_ids'])
    assert '[' + c['id'] + ' ' in index and c['source_url'] in index, c['id']

local = external = 0
def check_link(path, rawurl):
    global local, external
    u = urlsplit(rawurl)
    if u.scheme:
        assert u.scheme == 'https' and u.netloc, (path, rawurl)
        external += 1
        return
    target = (path.parent / unquote(u.path)).resolve() if u.path else path
    assert root in target.parents and target.is_file(), (path, rawurl)
    if u.fragment:
        assert ('id="' + unquote(u.fragment) + '"') in target.read_text(), (path, rawurl)
    local += 1

for path in sorted(root.rglob('*.md')):
    body = path.read_text(encoding='utf-8')
    assert body.startswith('# ') and len(body.strip()) > 120
    assert not re.search(r'/Users/|/private/|turn\d+(search|view)|\bTBD\b|未填写', body)
    for url in re.findall(r'\]\(([^)\n]+)\)',body):
        check_link(path,url)
    for key, url in re.findall(r'\[([BPCUNXS]\d\d)(?: [^\]]+)?\]\(([^)]+)\)',body):
        assert key in by_id, (path,key)
        if url.startswith('https://'):
            assert url == by_id[key]['source_url'], (path,key,url)
    cols = 0
    for n, line in enumerate(body.splitlines(),1):
        if line.startswith('|'):
            assert line.rstrip().endswith('|'), (path,n)
            width = len(re.split(r'(?<!\\)\|',line))
            if cols:
                assert cols == width, (path,n,width,cols)
            cols = width
        else:
            cols = 0

page = root / 'index.html'
html = page.read_text()
for url in re.findall(r'(?:src|href)="([^"]+)"',html):
    if "'" not in url:
        check_link(page,url)
for url in re.findall(r"'((?:case|decision|tracks|assets)/[^']+\.(?:jpg|png|md))'",html):
    check_link(page,url)
assert len(re.findall(r'<section id=',html)) == 5
for path in root.rglob('*.csv'):
    with path.open(encoding='utf-8-sig',newline='') as f:
        table = list(csv.reader(f))
    assert len(table[0]) == len(set(table[0])) and all(len(r)==len(table[0]) for r in table)
    if path.name == 'matrix.csv':
        assert len(table) == 32
        for r in table[1:]:
            assert all(key in by_id for key in r[-2].split())
            assert r[-1] == by_id[r[-2].split()[0]]['source_url']
        continue
    assert len(table)==1

comparison=json.loads((root/'case/comparison.json').read_text())
assert all((d['duration'],d['fps'],d['size'])==(15,30,[1080,1920]) for d in comparison['inputs'])
assert comparison['only_expected_range_changed'] and comparison['changed_subtitle_cues']==[3]
assert [s['changed_frames'] for s in comparison['shots']]==[0,0,60,0,0,0]
assert comparison['same_picture_frames']==390 and sum(s['all_frames'] for s in comparison['shots'])==450
handoff=json.loads((root/'case/handoff.json').read_text())
assert handoff['can_publish'] is False and handoff['test']['result'] is None
assert not any(handoff['rights'].values())
cost = 8*150 + 1200 + 90 + 210 + 300
assert cost==3000 and 3980-cost==980 and ceil(cost/.7)==4286
assert 2*980-12*150==160 and 2*980-16*150==-440
assert 3980-cost-4*150-600==-220 and round(100*(3980-2700)/3980,1)==32.2
assert 5*880-20*150-700==700 and 4*880-20*150-700==-180
assert 2400-8*150-400==800 and ceil(1600/.7)==2286
assert 32000-9000-13000-2000-5800-2500==-300
assert 22000-2000-9000-1500-4500-1000==4000
assert 12*(1.5*150+30)+600==3660 and ceil(3660/980)==4
assert 6*(4*150+100)+600+1200==6000
assert isclose(6000/20/.8/.025/.015,1000000)
print('OK', len(cards), 'evidence items,', local, 'local links,', external, 'web references, 31 alternatives, 6 shots, sample costs')
