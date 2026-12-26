#!/usr/bin/env python3
"""학습 자료 뜻풀이 번역 → 앱 묶음 assets/data/i18n_content/<코드>.json (서버 원고로도 올라가 빌드 없이 고친다).

  python3 tools/i18n/pack_content.py

번역 = data/i18n/content_out/<코드>/<묶음>.json(번호순 목록, 입력 data/i18n/content_chunks/<묶음>.json 과 짝).
앱(lib/core/ui_lang.dart)은 화면 문구 묶음 뒤에 얹는다. 그래서 화면 문구와 같은 키는 뺀다(화면 문구가 이긴다).
`{name}` 이 든 문장은 앱이 이름을 넣은 뒤에 그리므로 틀(t)로 보낸다.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HAN = re.compile('[가-힣ㄱ-ㅎㅏ-ㅣ]')
PH = re.compile(r'\{[^{}]*\}')


def ph_key(x):
    return '|' + x.rsplit('|', 1)[1] if '|' in x else x


def main():
    ui = set(json.loads((ROOT / 'data/i18n/ui_src.json').read_text(encoding='utf-8'))['s'])
    import csv
    words = {r['ko'] for r in csv.DictReader((ROOT / 'assets/data/freq/lang_ms_cliff2000.csv').open(encoding='utf-8'))}
    words |= set(json.loads((ROOT / 'data/i18n/words1226/old_ko.json').read_text(encoding='utf-8')))  # 고치기 전 뜻 — 깔린 앱의 단어표가 아직 쓴다
    for f in ('kata_dasar_core', 'kata_conv'):  # 어근·파생어·외래어 뜻도 화면 문구에 밀리지 않게(12-26)
        for r in json.loads((ROOT / f'assets/data/roots/{f}.json').read_text(encoding='utf-8'))['roots']:
            words |= {r.get('ko')} | {m.get('ko') for m in r.get('family') or []}
    words |= {w['ko'] for b in json.loads((ROOT / 'assets/data/vocab/loanwords.json').read_text(encoding='utf-8'))['branches'] for w in b['words']}
    out_dir = ROOT / 'assets/data/i18n_content'
    out_dir.mkdir(parents=True, exist_ok=True)
    for d in sorted((ROOT / 'data/i18n/content_out').iterdir()):
        if not d.is_dir(): continue
        s, t, cw, empty, han, ph, todo = {}, {}, {}, 0, 0, 0, 0
        # 묶음 = 뜻풀이 조각들 + 필수 회화(data/i18n/tv/src.json ↔ tv/out/<코드>.json, 12-25) + 문화 점검·상대역 판(data/i18n/edit1225, 같은 꼴) + 고친 낱말 뜻(words1226 · 가른 뜻 words1226b · 이름 든 문장 names1226 · 굳은 말 words1226c)
        pairs = [(json.loads(c.read_text(encoding='utf-8')), d / c.name) for c in sorted((ROOT / 'data/i18n/content_chunks').glob('*.json'))]
        for x in ('tv', 'edit1225', 'words1226', 'words1226b', 'names1226', 'words1226c', 'notes1226', 'words1226d', 'words1226e'):
            tv = ROOT / f'data/i18n/{x}/src.json'
            if tv.exists():
                pairs.append((json.loads(tv.read_text(encoding='utf-8')), ROOT / f'data/i18n/{x}/out' / f'{d.name}.json'))
        for src, p in pairs:
            if not p.exists(): todo += len(src); continue
            out = json.loads(p.read_text(encoding='utf-8'))
            if len(out) != len(src): print(d.name, p.stem, '개수가 달라 건너뜀'); todo += len(src); continue
            for row, tr in zip(src, out):
                ko = row['ko']
                if ko in ui:
                    # 화면 문구가 이긴다. 다만 낱말 뜻은 따로 실어 낱말 화면에서만 쓴다(「저」= Low / I)
                    if ko in words and tr and not HAN.search(tr): cw[ko] = tr
                    continue
                if not tr: empty += 1; continue
                if HAN.search(PH.sub('', tr)): han += 1; continue
                if sorted(map(ph_key, PH.findall(ko))) != sorted(map(ph_key, PH.findall(tr))): ph += 1; continue
                if '{name}' in ko:
                    t[ko.replace('{name}', '{0}')] = tr.replace('{name}', '{0}')  # 같은 틀이면 나중 묶음이 이긴다
                else:
                    s[ko] = tr
        for n in json.loads((ROOT / 'data/i18n/note_lead.json').read_text(encoding='utf-8')):  # 깔린 앱(빌드 14까지)은 「💡 메모」를 틀에 먼저 걸어 깨뜨린다 → 그림 글자째 열쇠로도 싣는다(12-26)
            if n in s: s['💡 ' + n] = '💡 ' + s[n]
        f = out_dir / f'{d.name}.json'
        f.write_text(json.dumps({'s': s, 't': [[k, v] for k, v in t.items()], 'c': cw}, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
        print(f'{d.name}: 문장 {len(s)} · 겹친 낱말 뜻 {len(cw)} · 이름 틀 {len(t)} · 빈 값 {empty} · 한글 남아 뺌 {han} · 자리표 달라 뺌 {ph} · 아직 안 온 묶음 {todo}문장 · {f.stat().st_size // 1024}KB')


if __name__ == '__main__':
    main()
