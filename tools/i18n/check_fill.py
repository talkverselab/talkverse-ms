#!/usr/bin/env python3
"""번역 담당 스스로 검사 — data/i18n/fill/<코드>/ 가 todo 와 개수·자리표가 맞고 한글이 남지 않았는지.  python3 tools/i18n/check_fill.py <코드>"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'data/i18n'
c = sys.argv[1]
HAN = re.compile('[가-힣ㄱ-ㅎㅏ-ㅣ]'); PH = re.compile(r'\{[^{}]*\}')
K = lambda x: '|' + x.rsplit('|', 1)[1] if '|' in x else x  # {낱말|번호} 는 번호만 맞춘다
bad, done, left = [], 0, []
for t in sorted((R / 'todo' / c).glob('*.json')):
    f = R / 'fill' / c / t.name
    if not f.exists(): left.append(t.stem); continue
    src, out = json.loads(t.read_text()), json.loads(f.read_text())
    if t.name == '_ui.json':
        miss = [k for k in src if k not in out]
        if miss: bad.append(f'_ui: 빠진 문구 {len(miss)}')
        bad += [f'_ui: 한글 남음 {k}' for k, v in out.items() if HAN.search(v or '')][:5]
        done += 1; continue
    if len(out) != len(src): bad.append(f'{t.stem}: 개수 {len(out)} ≠ {len(src)}'); continue
    for a, b in zip(src, out):
        if not isinstance(b, str): bad.append(f'{t.stem}[{a["i"]}] 문자열 아님')
        elif HAN.search(b): bad.append(f'{t.stem}[{a["i"]}] 한글 남음: {b[:40]}')
        elif b and sorted(map(K, PH.findall(a['ko']))) != sorted(map(K, PH.findall(b))): bad.append(f'{t.stem}[{a["i"]}] 자리표 다름')
    done += 1
print('\n'.join(bad[:30]) or '통과', f'(끝난 묶음 {done}, 남은 묶음 {len(left)}: {" ".join(left)})')
