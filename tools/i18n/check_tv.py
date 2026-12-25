#!/usr/bin/env python3
"""필수 회화 번역 검사 — data/i18n/tv/out/<코드>.json(목록) 이 data/i18n/tv/src.json 과 개수·자리표가 맞고 한글이 남지 않았는지.
  python3 tools/i18n/check_tv.py <코드> [묶음 폴더 = tv]"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
code = sys.argv[1]; pack = sys.argv[2] if len(sys.argv) > 2 else 'tv'
src = json.loads((R / f'data/i18n/{pack}/src.json').read_text(encoding='utf-8'))
out = json.loads((R / f'data/i18n/{pack}/out/{code}.json').read_text(encoding='utf-8'))
PH = re.compile(r'\{[^{}]*\}'); HAN = re.compile('[가-힣ㄱ-ㅎㅏ-ㅣ]')
bad = []
if len(out) != len(src): bad.append(f'개수 {len(out)} ≠ {len(src)}')
else:
    for a, b in zip(src, out):
        if not isinstance(b, str) or not b.strip(): bad.append(f'[{a["i"]}] 빈 값·문자열 아님'); continue
        if sorted(PH.findall(a['ko'])) != sorted(PH.findall(b)): bad.append(f'[{a["i"]}] 자리표 다름: {b!r}')
        if HAN.search(b): bad.append(f'[{a["i"]}] 한글 남음: {b!r}')
print('\n'.join(bad[:40])); print('통과' if not bad else f'어긋남 {len(bad)}')
sys.exit(1 if bad else 0)
