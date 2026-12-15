"""从六份去标识记录生成研究索引。离线运行，来源路径以研究根目录为准。"""
from datetime import date
from pathlib import Path
from urllib.parse import unquote
import json, csv

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
# 每组第一个条目为 01。一位数字代表一个假设，同一记录可对应多项。
MAPPING={
    'C': ('78 48 168 268 156 16 126 14 12 23 '
          '26 126 28 46 1 28 28 248 48 12 '
          '138 6 6 56 78 126 1 248 58 23').split(),
    'G': ('1 1 48 348 14 28 27 127 1 26 '
          '48 38 48 48 16 12 24 248 45 24 '
          '48 4 4 15 13 23 248 34 1 12 '
          '24 248 28 48 18 24 6 4').split(),
    'U': ('3 3 2 24 238 8 26 4 16 4 '
          '248 48 248 3 3 17 1 4 46 34 28 24').split()
}
KEYS={'C03','C06','C07','C08','C11','C26','G05','G06','G07','G17','G20',
      'U05','U10','U11','U13','U14','U18','U21'}
METHOD={'dataset':'A','live':'A','official':'A','local':'B','secondary':'B','demo':'C','user':'C'}
# 一手档案可证明给出的陈述和口径，样本故事、转述及演示不能证明普遍结果。
STORIES=set('G08 G13 G14 G18 G23 G28 G34 G35 C03 C05 C29 LH7 LA3 LA5 LA6 LK4 U06 U21 I11 I12 I17 I18 I19 I25 I26'.split())
SUPPORT=set('B01 B02 B03 B04 B05 C01 C02 C25 G07 I16 I32 I39'.split())
def collect():
    sources={}
    for p in sorted((BASE/'raw_notes').glob('*.jsonl')):
        for line in p.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            r=json.loads(line)
            key=r['id']
            assert key not in sources,key
            if not r.get('hypothesis_ids'):
                r['hypothesis_ids']=['H'+n for n in MAPPING[key[0]][int(key[1:])-1]]
            assert r['hypothesis_ids'] and set(r['hypothesis_ids']).issubset({'H'+str(i) for i in range(1,9)})
            r.setdefault('decision_impact','high' if key in KEYS else 'medium')
            if not r['source'].startswith(('https://','http://')):
                assert (ROOT/unquote(r['source'].split('#')[0])).is_file(),(key,r['source'])
            if r.get('published_on'):
                try:
                    date.fromisoformat(r['published_on'])
                except ValueError:
                    r['publication_period']=r.pop('published_on')
            r['notes_file']=str(p.relative_to(ROOT))
            sources[key]=r
    for letter,ids in MAPPING.items():
        assert set(k for k in sources if k.startswith(letter))=={letter+str(i).zfill(2) for i in range(1,len(ids)+1)}
    return [sources[k] for k in sorted(sources)]

def grade(r):
    k=r['id']
    tier=METHOD[r['method']]
    if k.startswith('D') or k in STORIES:
        tier='C'
    elif k in SUPPORT:
        tier='B'
    # 评级限于对原记录的转述。产品页不能证明购买因果。
    return {**r,'source_tier':tier,'source_url':r['source'],'date_observed':r['observed_on'],
            'date_published':r.get('published_on') or None,'quote_or_data':r['observation'],
            'confidence':{'A':'high','B':'medium','C':'low'}[tier],
            'bias_risk':r['limitations'],'confidence_scope':'仅限这条记录明示范围，不推及聚星客户的购买因果'}

def save(path,records):
    path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),encoding='utf-8')

if __name__=='__main__':
    cards=collect()
    save(ROOT/'evidence.jsonl',cards)
    save(BASE/'evidence_cards.jsonl',[grade(r) for r in cards])
    html=ROOT/'comparison.html'
    if html.exists():
        start='<script id="study" type="application/json">'
        before,content=html.read_text(encoding='utf-8').split(start,1)
        _,after=content.split('</script>',1)
        with (ROOT/'competitors/matrix.csv').open(encoding='utf-8-sig') as f:
            paths=list(csv.reader(f))[1:]
        assert len(paths)==24 and all(len(row)==10 for row in paths)
        idx={r['id'] for r in cards}
        assert all(set(row[-1].split()).issubset(idx) for row in paths)
        data=json.dumps({'cards':cards,'paths':paths},ensure_ascii=False).replace('<','\\u003c')
        html.write_text(before+start+data+'</script>'+after,encoding='utf-8')
    print(len(cards),'unique cards from',len(list((BASE/'raw_notes').glob('*.jsonl'))),'sets of notes')
