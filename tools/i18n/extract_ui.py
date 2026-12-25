#!/usr/bin/env python3
"""화면 문구 뽑기 — lib/**/*.dart 의 한국어 문자열을 번역 원본 `data/i18n/ui_src.json` 으로.

  python3 tools/i18n/extract_ui.py

· 보간(`$이름`, `${식}`)이 든 문자열은 자리표 `{0}`,`{1}`… 로 바꿔 틀(t)로, 나머지는 문장(s)으로 낸다.
· 붙여 쓴 문자열('가' '나')은 이어서 한 문장으로 본다. 주석은 뺀다.
· 번역 묶음 = assets/data/i18n/<코드>.json {"s": {한국어: 번역}, "t": [[한국어 틀, 번역 틀]]} — tools/i18n/pack_ui.py 가 만든다.
"""
import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HAN = re.compile('[가-힣]')


def literals(src):
    """(문자열 조각 목록)들을 낸다 — 붙여 쓴 것끼리 한 묶음."""
    i, n, group, out = 0, len(src), [], []
    while i < n:
        c = src[i]
        if src.startswith('//', i):
            i = src.find('\n', i)
            i = n if i < 0 else i
            continue
        if src.startswith('/*', i):
            j = src.find('*/', i)
            i = n if j < 0 else j + 2
            continue
        raw = c == 'r' and i + 1 < n and src[i + 1] in '\'"' and (i == 0 or not (src[i - 1].isalnum() or src[i - 1] == '_'))
        if c in '\'"' or raw:
            if raw:
                i += 1
            q = src[i]
            tri = src.startswith(q * 3, i)
            end = q * 3 if tri else q
            i += len(end)
            parts, buf = [], ''
            while i < n and not src.startswith(end, i):
                ch = src[i]
                if ch == '\\' and not raw:
                    nx = src[i + 1]
                    buf += {'n': '\n', 't': '\t'}.get(nx, nx)
                    i += 2
                elif ch == '$' and not raw:
                    if src[i + 1] == '{':
                        d, j = 1, i + 2
                        while d:
                            if src[j] == '{': d += 1
                            elif src[j] == '}': d -= 1
                            elif src[j] in '\'"':      # 식 안의 문자열은 건너뛴다
                                qq = src[j]; j += 1
                                while src[j] != qq:
                                    j += 2 if src[j] == '\\' else 1
                            j += 1
                        parts.append(buf); buf = ''; parts.append(None); i = j
                    else:
                        m = re.match(r'\$[A-Za-z_][A-Za-z0-9_]*', src[i:])
                        if m:
                            parts.append(buf); buf = ''; parts.append(None); i += m.end()
                        else:
                            buf += ch; i += 1
                else:
                    buf += ch; i += 1
            parts.append(buf)
            i += len(end)
            group.append(parts)
            continue
        if not c.isspace():
            if group: out.append(group); group = []
        i += 1
    if group: out.append(group)
    return out


def main():
    S, T = {}, {}
    for p in sorted(glob.glob(str(ROOT / 'lib/**/*.dart'), recursive=True)):
        for g in literals(Path(p).read_text(encoding='utf-8')):
            flat = [x for parts in g for x in parts]
            text = ''.join('\0' if x is None else x for x in flat)
            if not HAN.search(text): continue
            if '\0' not in text:
                S.setdefault(text, Path(p).name)
            else:
                k = 0
                def rep(_):
                    nonlocal k; k += 1; return '{%d}' % (k - 1)
                tpl = re.sub('\0', rep, text)
                if HAN.search(re.sub(r'\{\d+\}', '', tpl)): T.setdefault(tpl, Path(p).name)
        # 다른 문자열의 `${…}` 안에 든 tr('…')·trf('…') — literals() 는 식 안의 문자열을 건너뛰므로 따로(12-25, 내려받기 화면 「그림 {0}장 · 약 {1}MB」가 빠졌던 것)
        code = re.sub(r'^\s*//.*$', '', Path(p).read_text(encoding='utf-8'), flags=re.M)
        for m in re.finditer(r"""\btrf?\(\s*'((?:[^'\\$]|\\.)*)'""", code):
            v = re.sub(r'\\(.)', lambda x: {'n': '\n', 't': '\t'}.get(x[1], x[1]), m[1])
            if HAN.search(v): S.setdefault(v, Path(p).name)
    # 커리큘럼 단계 제목·설명(assets/curriculum_*.json) — 코드 밖 문구라 따로 넣는다(uk 공지 12-10 10:55)
    for p in sorted(glob.glob(str(ROOT / 'assets/curriculum_*.json'))):
        for st in json.loads(Path(p).read_text(encoding='utf-8')).get('stages', []):
            for k in ('title', 'desc'):
                v = st.get(k)
                if isinstance(v, str) and HAN.search(v): S.setdefault(v, Path(p).name)
    # L0 상황 묶음 제목·동네 지도 장소 이름 — 코드 밖 문구(uk L0_MAP_GUIDE 12-13, 장소 이름은 화면 언어로)
    for rel, arr, k in (('assets/data/sentences/id_l0_bundles.json', 'sets', 'title'), ('assets/data/map_places.json', 'places', 'name')):
        f = ROOT / rel
        if f.exists():
            for it in json.loads(f.read_text(encoding='utf-8')).get(arr, []):
                v = it.get(k)
                if isinstance(v, str) and HAN.search(v): S.setdefault(v, f.name)
    out = ROOT / 'data/i18n/ui_src.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({'s': sorted(S), 't': sorted(T)}, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print('문장', len(S), '틀', len(T), '글자', sum(map(len, S)) + sum(map(len, T)), '→', out.relative_to(ROOT))


if __name__ == '__main__':
    main()
