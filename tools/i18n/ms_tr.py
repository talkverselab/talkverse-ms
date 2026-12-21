#!/usr/bin/env python3
"""말레이어앱 뜻풀이·화면 문구 번역 이어 하기 — 인도네시아어앱에서 물려받은 번역을 다시 쓰고 빈 것만 번역 담당에게.

  python3 tools/i18n/ms_tr.py prep          # content_src → content_chunks(400개씩) + 물려받은 번역 채움 + todo
  python3 tools/i18n/ms_tr.py merge [코드…]  # data/i18n/fill/<코드>/ 의 번역을 content_out·tr 에 넣음
  python3 tools/i18n/ms_tr.py status

todo  = data/i18n/todo/<코드>/<묶음>.json   [{"i": 번호, "ko": 한국어, "id": 말레이어(있으면)}]  ← 번역 담당 입력
        data/i18n/todo/<코드>/_ui.json       [한국어 화면 문구]
fill  = data/i18n/fill/<코드>/<묶음>.json   [번역]  (todo 와 같은 차례·개수)   ← 번역 담당 출력
        data/i18n/fill/<코드>/_ui.json       {한국어: 번역}
"""
import json
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]
I = R / 'data/i18n'
CODES = ['en', 'ja', 'zh-Hant', 'es', 'th', 'vi', 'id', 'fil', 'my', 'km', 'lo', 'hi', 'uz', 'kk', 'mn', 'pt', 'de', 'fr', 'it', 'nl', 'zh-Hans', 'ru', 'tr', 'pl', 'hu', 'el', 'ar', 'fa']
N = 400
SHARED = Path.home() / 'talkverse/_shared/menu/shared'
HAN = re.compile('[가-힣ㄱ-ㅎㅏ-ㅣ]')
PH = re.compile(r'\{[^{}]*\}')
K = lambda x: '|' + x.rsplit('|', 1)[1] if '|' in x else x  # {낱말|번호} 는 번호만 맞춘다
rj = lambda p: json.loads(Path(p).read_text(encoding='utf-8'))
def wj(p, o, indent=0):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=indent) + '\n', encoding='utf-8')
ok = lambda ko, v: isinstance(v, str) and v and not HAN.search(v) and sorted(map(K, PH.findall(ko))) == sorted(map(K, PH.findall(v)))


def memory():
    """옛 묶음(content_chunks) × 옛 번역(content_out) → {코드: {한국어: 번역}}."""
    mem = {c: {} for c in CODES}
    old = {p.stem: rj(p) for p in (I / 'content_chunks').glob('*.json')}
    for c in CODES:
        for name, src in old.items():
            p = I / 'content_out' / c / f'{name}.json'
            if not p.exists(): continue
            for a, b in zip(src, rj(p)):
                if ok(a['ko'], b): mem[c][a['ko']] = b
    return mem


def prep():
    mem = memory()
    chunks = {}
    for p in sorted((I / 'content_src').glob('*.json')):
        rows = rj(p)
        k = (len(rows) + N - 1) // N
        for j in range(k):
            chunks[p.stem if k == 1 else f'{p.stem}_{j + 1}'] = rows[j * N:(j + 1) * N]
    for d in ('content_chunks', 'content_out', 'todo'):
        if (I / d).exists():
            import shutil; shutil.rmtree(I / d)
    for name, rows in chunks.items():
        wj(I / 'content_chunks' / f'{name}.json', rows)
    ui = rj(I / 'ui_src.json')
    for c in CODES:
        have = 0
        for name, rows in chunks.items():
            out = [mem[c].get(r['ko'], '') for r in rows]
            have += sum(1 for x in out if x)
            wj(I / 'content_out' / c / f'{name}.json', out)
            todo = [{'i': i, **r} for i, (r, x) in enumerate(zip(rows, out)) if not x]
            if todo: wj(I / 'todo' / c / f'{name}.json', todo)
        tp = I / 'tr' / f'{c}.json'
        tr = rj(tp) if tp.exists() else {'s': {}, 't': {}}
        blank = {k for k, v in rj(SHARED / f'{c}.json').items() if v == ''} if (SHARED / f'{c}.json').exists() else set()  # uk 표가 일부러 비운 문구
        miss = [k for g in ('s', 't') for k in ui[g] if not tr.get(g, {}).get(k) and k not in blank]
        if miss: wj(I / 'todo' / c / '_ui.json', miss)
        print(f'{c:8} 물려받음 {have:5} / {sum(map(len, chunks.values()))} · 화면 문구 빈 것 {len(miss)}')


def merge(codes):
    ui = rj(I / 'ui_src.json')
    for c in codes or CODES:
        f = I / 'fill' / c
        if not f.exists(): continue
        n = bad = 0
        for p in sorted(f.glob('*.json')):
            if p.name == '_ui.json':
                tp = I / 'tr' / f'{c}.json'
                tr = rj(tp) if tp.exists() else {'s': {}, 't': {}}
                for k, v in rj(p).items():
                    g = 's' if k in ui['s'] else 't' if k in ui['t'] else None
                    if g and isinstance(v, str) and not HAN.search(v): tr.setdefault(g, {})[k] = v; n += 1
                wj(tp, tr)
                continue
            todo = rj(I / 'todo' / c / p.name) if (I / 'todo' / c / p.name).exists() else None
            fill = rj(p)
            if todo is None or len(fill) != len(todo):
                print(f'  {c}/{p.name}: 개수 안 맞음 — 건너뜀'); bad += 1; continue
            op = I / 'content_out' / c / p.name
            out = rj(op)
            for t, v in zip(todo, fill):
                if ok(t['ko'], v): out[t['i']] = v; n += 1
                elif v: bad += 1
            wj(op, out)
        print(f'{c:8} 넣음 {n} · 버림 {bad}')


def status():
    for c in CODES:
        tot = have = 0
        for p in (I / 'content_out' / c).glob('*.json'):
            o = rj(p); tot += len(o); have += sum(1 for x in o if x)
        print(f'{c:8} {have:5}/{tot} ({have * 100 // max(tot, 1)}%)')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'status'
    {'prep': prep, 'status': status}.get(cmd, lambda: merge(sys.argv[2:]))()
