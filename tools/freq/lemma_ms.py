#!/usr/bin/env python3
"""빈도표를 원형(레마) 기준으로 다시 묶는다 — 인도네시아어앱 lemma_id.py 를 말레이어로 옮김(2026-12-08).
말레이어에 맞춘 것: 어근 사전 = 인도네시아어 어근 사전 ∪ data/freq/ms_roots_extra.txt(말레이어에만 있는 어근, 사람이 고른 것).
검수한 낱말·가린 낱말은 data/freq/ms_reviewed.json {"낱말": "뜻" 또는 "제외:이유"} 에서 읽는다.
  ~/.venvs/id-corpus/bin/python tools/freq/lemma_ms.py <전체 빈도표.csv(word,freq)> <출력.csv>   → word,freq (묶은 뒤) + 뺀 몫 출력
tools/corpus/cliff_ms.py 가 낸 표는 이미 어근 + 접사로 쪼개져 있다. 여기서는 어근 사전에 없는 채 통째로 남은 낱말만 다시 본다.
 1) 접사·중첩 표지, 어근 사전에 있는 낱말 → 그대로.
 2) 입말 꼴·못 쪼갠 꼴 → 사전 어근으로 묶는다: 입말 비음 접두(nyari → N- + cari), -in(bantuin → bantu + -in), 입말 모음(bener → benar, sampe → sampai),
    ku-(kubilang → ku- + bilang), 그리고 분석기가 놓친 글말 접사(menangis → meN- + tangis).
 3) 그래도 사전에 없으면: 앱 절벽 단어 목록에서 사람이 뜻을 단 낱말(nggak·udah 같은 입말 낱말)만 남기고, 나머지(사람 이름·외국어·오타·조각)는 셈에서 뺀다.
"""
import csv, json, os, sys
from collections import Counter
import Sastrawi
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DICT = set(open(os.path.join(os.path.dirname(Sastrawi.__file__), 'Stemmer/data/kata-dasar.txt'), encoding='utf-8').read().split())
_EX = os.path.join(R, 'data/freq/ms_roots_extra.txt')
if os.path.exists(_EX):
    DICT |= {l.split('#')[0].strip() for l in open(_EX, encoding='utf-8') if l.split('#')[0].strip()}
REVIEWED, HIDDEN = set(), set()   # 사전 밖이지만 뜻을 단 낱말 / 셈에서 뺄 낱말(사람 이름·조각)
_RV = os.path.join(R, 'data/freq/ms_reviewed.json')
if os.path.exists(_RV):
    for w, v in json.load(open(_RV, encoding='utf-8')).items():
        (HIDDEN if v.startswith('가림:') else REVIEWED).add(w)
is_affix = lambda t: t.endswith('-') or t.startswith('-') or t == 'RED'

# (겉모양, 형태소, 되살릴 첫 글자 후보) — 자카르타 입말 N-·-in 은 말레이어에 없어 뺐다
PRE = [('', None, ['']),
       ('menge', 'meN-', ['']), ('meng', 'meN-', ['', 'k']), ('meny', 'meN-', ['s']), ('mem', 'meN-', ['', 'p']), ('men', 'meN-', ['', 't']), ('me', 'meN-', ['']),
       ('peng', 'peN-', ['', 'k']), ('peny', 'peN-', ['s']), ('pem', 'peN-', ['', 'p']), ('pen', 'peN-', ['', 't']), ('pel', 'per-', ['']), ('per', 'per-', ['']), ('pe', 'peN-', ['']),
       ('ber', 'ber-', ['']), ('ter', 'ter-', ['']), ('di', 'di-', ['']), ('ke', 'ke-', ['']), ('se', 'se-', ['']), ('ku', 'ku-', [''])]
SUF = [('', []), ('an', ['-an']), ('nya', ['-nya']), ('ku', ['-ku']), ('mu', ['-mu']), ('lah', ['-lah']), ('kan', ['-kan']), ('i', ['-i']),
       ('annya', ['-an', '-nya']), ('kannya', ['-kan', '-nya'])]


def vowels(b):
    yield b, 0
    i = b.rfind('e')
    if i > 0 and len(b) >= 4:
        yield b[:i] + 'a' + b[i + 1:], 1          # bener → benar, dateng → datang
    if b.endswith('e') and len(b) >= 4:
        yield b[:-1] + 'ai', 1                    # sampe → sampai, pake → pakai
    if b.endswith('o') and len(b) >= 4:
        yield b[:-1] + 'au', 1                    # kalo → kalau


def regroup(w, c, rootfreq):
    """사전에 없는 낱말(등장 c 번) → 형태소 목록, 못 묶으면 None. 잘못 묶지 않게 좁게 잡는다."""
    best = None
    for suf, st in SUF:
        if suf and (not w.endswith(suf) or len(w) - len(suf) < 3):
            continue
        body = w[:len(w) - len(suf)] if suf else w
        for pre, morph, restore in PRE:
            if pre and (not body.startswith(pre) or len(body) - len(pre) < 2):
                continue
            for first in restore:
                for root, vop in vowels(first + body[len(pre):]):
                    ops = (1 if pre else 0) + len(st) + vop
                    rf = rootfreq.get(root, 0)
                    if ops == 0 or root not in DICT:
                        continue
                    if len(root) < 4 and not (suf == 'in' and not pre and not vop and len(root) == 3 and rf >= 50):
                        continue
                    if vop and rf < 5 * c:               # 모음만 다른 꼴은 표준 꼴이 훨씬 흔할 때만(ribet → ribat 같은 우연 막기)
                        continue
                    if pre in ('m', 'n') and rf < c:      # 한 글자 비음 접두는 어근이 더 흔할 때만(이름 nania → tania 막기)
                        continue
                    if st in (['-i'], ['-an'], ['-ku'], ['-mu'], ['-lah']) and not pre and rf < c:
                        continue
                    key = (ops, -rf)
                    if best is None or key < best[0]:
                        best = (key, ([morph] if morph else []) + [root] + st)
    return best[1] if best else None


# 12-02 사용자 확정(「세 가지 다 고침」): 절벽 순위에는 배울 낱말만 둔다.
#  ① 접사·접어·중첩 표지는 낱말 순위에서 뺀다(접사 체계 메뉴와 L0 문장으로 배움).
#  ② 같은 말의 철자 변이는 한 낱말로 합친다(대표 꼴 하나).
#  ③ 감탄사·지명·나라 이름·약어·종교 인사는 「○○로 제외」(목록에는 남기되 순위·구간 계산에서 뺌).
VARIANT = {'x': 'tak', 'nk': 'nak', 'aje': 'je', 'ajer': 'je', 'jer': 'je', 'ko': 'kau', 'hey': 'hei', 'hai': 'hei', 'okey': 'okay', 'ok': 'okay',
           'tau': 'tahu', 'takde': 'tiada', 'mcm': 'macam', 'sbb': 'sebab', 'dgn': 'dengan', 'utk': 'untuk',
           'assalamualaikum': 'assalamualaikum', 'asalamualaikum': 'assalamualaikum', 'alaikumsalam': 'waalaikumsalam'}
_VX = os.path.join(R, 'data/freq/ms_variant_extra.json')
if os.path.exists(_VX):
    VARIANT.update({k: v for k, v in json.load(open(_VX, encoding='utf-8')).items() if ' ' not in v})
EXCLUDE = {}
for why, ws in (('감탄사', 'oh eh ah hah ha nah yah woi wah wow hmm heh ih hehe ssst hahaha ups aduh alamak astaga aiyo aiya ish'),
                ('지명·나라 이름', 'malaysia kuala lumpur kl selangor johor penang pulau pinang sabah sarawak melaka kelantan perak kedah pahang terengganu singapura indonesia jakarta amerika eropah england inggeris jepun korea cina china thailand perancis jerman arab'),
                ('약어', 'tv hp sms dll dr km kg pm am'),
                ('종교 인사', 'assalamualaikum waalaikumsalam astaghfirullah insyaallah inshaallah allahu alhamdulillah bismillah amin subhanallah masyaallah')):
    for x in ws.split():
        EXCLUDE[x] = why
# 뜻풀이 파일(data/freq/ms_reviewed.json)에서 「제외:이유」로 적은 낱말(사람 이름·조각·외국어 등)
_GX = _RV
GLOSS_EXTRA = json.load(open(_GX, encoding='utf-8')) if os.path.exists(_GX) else {}
for x, v in GLOSS_EXTRA.items():
    if v.startswith('제외:'):
        EXCLUDE[x] = v[3:]


def learn_token(t):
    """빈도표·회화 토큰 → 절벽 순위에 쓰는 낱말. 접사는 None, 제외 낱말은 ('제외', 이유)."""
    if is_affix(t):
        return None
    t = VARIANT.get(t, t)
    return ('제외', EXCLUDE[t], t) if t in EXCLUDE else t


def build(rows):
    """rows = [(word, freq)] → (묶은 Counter, 뺀 토큰 수, 낱말 → 형태소 목록 또는 None)"""
    rootfreq = {w: c for w, c in rows if w in DICT}
    out, dropped, mp = Counter(), 0, {}
    for w, c in rows:
        if is_affix(w) or (w in DICT and w not in HIDDEN):
            toks = [w]
        elif w in HIDDEN:
            toks = None
        else:
            toks = regroup(w, c, rootfreq) or ([w] if w in REVIEWED else None)
        mp[w] = toks
        if toks is None:
            dropped += c
        else:
            for t in toks:
                out[t] += c
    return out, dropped, mp


if __name__ == '__main__':
    rows = [(r['word'], int(r['freq'])) for r in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig'))]
    out, dropped, mp = build(rows)
    tot = sum(c for _, c in rows)
    with open(sys.argv[2], 'w', encoding='utf-8', newline='') as fo:
        wr = csv.writer(fo); wr.writerow(['word', 'freq']); wr.writerows(out.most_common())
    print(f'낱말 종류 {len(rows)} → {len(out)} · 뺀 종류 {sum(v is None for v in mp.values())} · 뺀 몫 {dropped / tot * 100:.2f}% · 다시 묶은 종류 {sum(v is not None and v != [w] for w, v in mp.items())}')
