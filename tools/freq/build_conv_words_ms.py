#!/usr/bin/env python3
"""회화 낱말 — 회화 낱말 칩(lemmas) 가운데 절벽 단어표(lang_ms_cliff2000.csv) 밖이면서 어근 사전에 있는 것.
  python3 tools/freq/build_conv_words_ms.py → assets/data/freq/conv_words_ms.json"""
import collections, csv, glob, json
from pathlib import Path
A = Path(__file__).resolve().parents[2] / 'assets/data'
roots = {}
for f in ('kata_dasar_core', 'kata_conv'):
    for x in json.load(open(A / f'roots/{f}.json', encoding='utf-8'))['roots']:
        roots.setdefault(x['root'], x.get('ko') or '')
top = {r['word'] for r in csv.DictReader(open(A / 'freq/lang_ms_cliff2000.csv', encoding='utf-8'))}
lem = collections.Counter()
for p in glob.glob(str(A / 'dialogues/R*/**/*.json'), recursive=True):
    d = json.load(open(p, encoding='utf-8'))
    if d.get('lang') != 'ms': continue
    for t in d.get('turns', []):
        for l in t.get('lemmas', []):
            if len(l) >= 2 and l[1] not in top and roots.get(l[1]): lem[l[1]] += 1
out = [{'word': w, 'ko': roots[w], 'n': c} for w, c in lem.most_common()]
json.dump({'_meta': '회화 레마 중 절벽 단어표(2,000위) 밖이면서 어근 사전에 있는 것 · tools/freq/build_conv_words_ms.py', 'words': out},
          open(A / 'freq/conv_words_ms.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('회화 단어', len(out))
