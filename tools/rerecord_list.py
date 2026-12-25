#!/usr/bin/env python3
"""다시 녹음할 줄 → ~/talkverse/READY/rerecord/ms.tsv, 녹음된 줄이 바뀐 편 → data/publish_hold.txt (서버에 다음 빌드 때까지 올리지 않음).

  python3 tools/rerecord_list.py <서버 음성 목록 JSON>   # {"items":[{episode,turn,voice(m|f),text}]}

· 바뀐 줄 = 녹음 글과 원고가 다른 줄. · 상대역 판(`swap`) = 음성 id `<편>_swap`(그 학습자 성별의 판만), 학습자 줄은 원래 편 id 의 그 성별 판.
· 목소리 성별이 틀린 6편(VOICE_FIX)은 상대 줄 전부. 녹음이 한 줄도 없는 편은 새로 녹음할 때 통째로 하므로 넣지 않는다."""
import glob, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
VOICE_FIX = {'l3_05': '여', 'l3_24': '여', 'l3_31': '여', 'l3_36': '여', 'l3_42': '여', 'l3_33': '남'}
norm = lambda s: re.sub('[^a-z0-9]', '', re.sub(r'\([^)]*\)', '', s).lower())


def same(rec, tl):
    parts = [re.escape(norm(p)) for p in re.split(r'\{[a-z_]+\}', re.sub(r'\([^)]*\)', '', tl))]
    return re.fullmatch('[a-z0-9]*'.join(parts), norm(rec)) is not None


def main():
    rec = {}
    for x in json.load(open(sys.argv[1], encoding='utf-8'))['items']: rec[x['episode'], x['turn'], x['voice']] = x['text']
    eps = {k[0] for k in rec}
    rows, hold, n = [], [], {}
    for f in sorted(glob.glob(str(R / 'assets/data/dialogues/R*/*/*.json'))):
        d = json.load(open(f, encoding='utf-8')); i = d['id']
        if i not in eps: continue
        sw = d.get('swap'); sv = {'female': 'f', 'male': 'm'}[sw['for']] if sw else None; changed = False
        def add(ep, t, tl, voice, why):
            nm = {**d['speakers'], **(sw['speakers'] if ep.endswith('_swap') else {})}.get(t['speaker'], '')
            rows.append([ep, str(t['num']), t['speaker'], '학습자' if t['speaker'] == 'A' else nm, voice, tl, why]); n[why] = n.get(why, 0) + 1
        for t in d['turns']:
            a = t['speaker'] == 'A'
            vs = [v for v in 'mf' if v != sv]  # 상대역 판이 있는 편의 기본판은 다른 성별 학습자만 듣는다
            bad = [v for v in vs if not same(rec.get((i, t['num'], v), ''), t['id'])]
            if bad: changed = True; add(i, t, t['id'], '·'.join(bad), '대사 바뀜')
            elif i in VOICE_FIX and not a: add(i, t, t['id'], '·'.join(vs), f'목소리 성별 틀림 → {VOICE_FIX[i]}')
            if sw:
                tl = sw['turns'].get(str(t['num']), {}).get('id', t['id'])
                if not a: add(i + '_swap', t, tl, sv, f"상대역 판({'남' if sw['genders']['B'] == 'male' else '여'})")
                elif not same(rec.get((i, t['num'], sv), ''), tl): add(i, t, tl, sv, '상대역 판의 학습자 줄')
        if changed: hold.append(str(Path(f).relative_to(R / 'assets/data')))
    out = Path.home() / 'talkverse/READY/rerecord/ms.tsv'
    out.write_text('\n'.join('\t'.join(r) for r in [['편', '줄', '화자', '이름', '판(m=남자 학습자·f=여자 학습자)', '새 대사', '까닭']] + rows) + '\n', encoding='utf-8')
    (R / 'data/publish_hold.txt').write_text('# 녹음된 줄이 바뀐 편 — 다음 빌드(또는 재녹음) 뒤에 이 파일을 비우고 올린다(tools/rerecord_list.py 가 만듦)\n' + '\n'.join(hold) + '\n', encoding='utf-8')
    print(len(rows), '줄', n, '· 보류', len(hold), '편')


main()
