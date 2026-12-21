#!/usr/bin/env python3
"""뜻풀이 번역 모양 검사 — 다시 옮길 줄을 data/i18n/redo/<코드>.json 으로 낸다.

  python3 tools/i18n/suspect_rows.py            # 세기 + redo 쓰기
  python3 tools/i18n/suspect_rows.py merge      # data/i18n/redo_fill/<코드>.json({"rows":[번역…], "ui":{한국어: 번역}}) 을 content_out·tr 에 넣음

걸리는 줄: ① 「낱말 = 뜻」 메모인데 번역이 그 낱말로 시작하지 않음(문장으로 바뀜) ② 원문에 = 가 있는데 번역의 = 개수·줄 수가 다름(짝이 빠지거나 밀림) ③ 빈 번역.
redo = {"rows": [{"f": 묶음, "i": 번호, "ko": 한국어, "old": 지금 번역, "why": 까닭}], "ui": [새 화면 문구]}
"""
import json
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]
I = R / 'data/i18n'
CODES = ['en', 'ja', 'zh-Hant', 'es', 'th', 'vi', 'id', 'fil', 'my', 'km', 'lo', 'hi', 'uz', 'kk', 'mn', 'pt', 'de', 'fr', 'it', 'nl', 'zh-Hans', 'ru', 'tr', 'pl', 'hu', 'el', 'ar', 'fa']
NEW_UI = ['그림을 내려받는 중', '매월 자동 갱신 · 언제든 해지', '매년 자동 갱신 · 언제든 해지']
Q = '「」『』“”"\'‘’«»„‹›《》 '
HAN = re.compile('[가-힣ㄱ-ㅎㅏ-ㅣ]')
PH = re.compile(r'\{[^{}]*\}')
K = lambda x: '|' + x.rsplit('|', 1)[1] if '|' in x else x
norm = lambda x: re.sub(r'\s+', '', x).lower()
rj = lambda p: json.loads(Path(p).read_text(encoding='utf-8'))
eq = lambda x: x.count('=') + x.count('＝')


def why(ko, v):
    if ko.startswith('가림:') or 'tools/' in ko: return None
    if not v: return '빈 번역'
    if ' = ' in ko:
        head = ko.split(' = ')[0].strip(Q)
        if head and not HAN.search(head) and not norm(v.strip(Q)).startswith(norm(head)): return '낱말 메모가 문장으로 바뀜'
    if '=' in ko and (eq(ko) != eq(v) or ko.count('\n') != v.count('\n')): return '짝 수가 다름'
    return None


def dump(p, o):
    """원래 파일과 같은 모양으로 쓴다."""
    raw = Path(p).read_text(encoding='utf-8'); old = json.loads(raw)
    for kw in (dict(indent=0), {}, dict(indent=2), dict(separators=(',', ':')), dict(indent=1)):
        for tail in ('', '\n'):
            if json.dumps(old, ensure_ascii=False, **kw) + tail == raw:
                Path(p).write_text(json.dumps(o, ensure_ascii=False, **kw) + tail, encoding='utf-8'); return
    Path(p).write_text(json.dumps(o, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


def main():
    chunks = {p.name: rj(p) for p in sorted((I / 'content_chunks').glob('*.json'))}
    if sys.argv[1:2] == ['merge']:
        for c in CODES:
            f = I / 'redo_fill' / f'{c}.json'
            if not f.exists(): print(c, '없음'); continue
            todo, fill = rj(I / 'redo' / f'{c}.json'), rj(f)
            if len(fill['rows']) != len(todo['rows']): print(c, '줄 수 다름 — 건너뜀'); continue
            n = bad = 0; touched = {}
            for t, v in zip(todo['rows'], fill['rows']):
                ko = t['ko']
                if not v or HAN.search(PH.sub('', v)) or sorted(map(K, PH.findall(ko))) != sorted(map(K, PH.findall(v))) or why(ko, v): bad += 1; continue
                o = touched.setdefault(t['f'], rj(I / 'content_out' / c / t['f']))
                if o[t['i']] != v: o[t['i']] = v; n += 1
            for name, o in touched.items(): dump(I / 'content_out' / c / name, o)
            trp = I / 'tr' / f'{c}.json'; tr = rj(trp); u = 0
            for k in NEW_UI:
                v = (fill.get('ui') or {}).get(k)
                if v and not HAN.search(v): tr.setdefault('s', {})[k] = v; u += 1
            dump(trp, tr)
            print(f'{c}: 뜻풀이 {n}줄 고침 · 검사에 다시 걸려 뺌 {bad} · 화면 문구 {u}/{len(NEW_UI)}')
        return
    tot = 0
    for c in CODES:
        rows = []
        for name, src in chunks.items():
            out = rj(I / 'content_out' / c / name)
            for i, (r, v) in enumerate(zip(src, out)):
                w = why(r['ko'], v)
                if w: rows.append({'f': name, 'i': i, 'ko': r['ko'], 'old': v, 'why': w})
        (I / 'redo').mkdir(exist_ok=True)
        (I / 'redo' / f'{c}.json').write_text(json.dumps({'rows': rows, 'ui': NEW_UI}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        tot += len(rows)
        print(f'{c}: {len(rows)}줄', {k: sum(r["why"] == k for r in rows) for k in ('빈 번역', '낱말 메모가 문장으로 바뀜', '짝 수가 다름')})
    print('모두', tot)


if __name__ == '__main__':
    main()
