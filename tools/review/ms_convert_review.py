#!/usr/bin/env python3
"""말레이어 바꾸기 리뷰 페이지 데이터 — data/review/ms_convert/log/*.json → <출력 폴더>/data.json (+ 같은 폴더의 index.html 은 손으로 쓴 틀).
  python3 tools/review/ms_convert_review.py <출력 폴더>
"""
import glob, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = sys.argv[1]
eps = {}
for p in glob.glob(f'{R}/assets/data/dialogues/R*/*/*.json'):
    d = json.load(open(p, encoding='utf-8'))
    eps[d['id']] = (p, d)
LV = {'R0': 'L0 왕초보', 'R1': 'L1 초보', 'R2': 'L2 중급', 'R3': 'L3 고급', 'R4': 'L4 최상급'}
items = []
for lp in sorted(glob.glob(f'{R}/data/review/ms_convert/log/*.json')):
    L = json.load(open(lp, encoding='utf-8'))
    key = os.path.basename(lp)[:-5]
    if key in eps:
        p, d = eps[key]
        rg = p.split('/dialogues/')[1].split('/')[0]
        items.append({'k': key, 'g': LV.get(rg, rg), 'topic': d.get('island', ''), 't': d.get('title', ''),
                      'n': L.get('turns') or len(d['turns']), 'same': L.get('same', 0),
                      'ch': [[c.get('where', ''), c.get('before', ''), c.get('after', ''), c.get('why', '')] for c in L.get('changes', [])],
                      'dz': [str(x) for x in L.get('doubt', [])]})
    else:
        items.append({'k': key, 'g': '그 밖의 자료', 'topic': '', 't': {'_l0_sentences': 'L0 문장 200', '_sense_course': '언어감각 익히기', '_legacy_L1': '옛 이야기 L1',
                      '_roots_core': '어근 사전(핵심)', '_roots_conv': '어근 사전(회화)', '_affixes': '접사', '_loanwords': '외래어 규칙'}.get(key, key),
                      'n': L.get('items', 0), 'same': L.get('same', 0),
                      'ch': [[str(c.get('where', '')), str(c.get('before', '')), str(c.get('after', '')), str(c.get('why', ''))] for c in L.get('changes', [])],
                      'dz': [str(x) for x in L.get('doubt', [])]})
os.makedirs(out, exist_ok=True)
json.dump(items, open(f'{out}/data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(items), '항목', sum(len(i['ch']) for i in items), '고침', sum(len(i['dz']) for i in items), '확인할 것', os.path.getsize(f'{out}/data.json') // 1024, 'KB')
