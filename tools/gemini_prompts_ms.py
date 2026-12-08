#!/usr/bin/env python3
"""회화 편마다 Gemini 검수 프롬프트를 만든다(보내지는 않는다).

  python3 tools/gemini_prompts_ms.py            # data/review/gemini_prompts/<편>.txt + list.tsv(아직 검수 안 한 편만)
보내기: GEMINI_CDP_PORT=<포트> /usr/bin/python3 tools/gemini_batch.py data/review/gemini_prompts/list.tsv -j 1 --gap 60
"""
import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL = re.search(r'```\n(.*?)\n```', (ROOT / 'tools/prompts/review_gemini_ms.md').read_text(encoding='utf-8'), re.S).group(1)
OUT = ROOT / 'data/review/gemini_prompts'
REG = {'polite': '공손한 말(saya·awak)', 'casual': '친구 사이 반말(aku·kau)', 'mixed': '공손한 말과 반말이 섞임'}


def main():
    rows = []
    for p in sorted(glob.glob(str(ROOT / 'assets/data/dialogues/R[0-4]/*/*.json'))):
        d = json.loads(Path(p).read_text(encoding='utf-8'))
        sp = d.get('speakers') or {}
        roles = ' / '.join(f"{k} = {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}" for k, v in sp.items()) or '(정보 없음)'
        lines = '\n'.join(f"{t['num']}. {t['speaker']}: {t['id']}  — {t.get('ko', '')}" for t in d['turns'])
        txt = (TPL.replace('{code}', d['id']).replace('{register}', REG.get(d.get('register'), str(d.get('register') or '보통')))
               .replace('{roles}', roles).replace('{scene}', d.get('scene', '')).replace('{lines}', lines))
        f = OUT / f"{d['id']}.txt"
        f.write_text(txt + '\n', encoding='utf-8')
        dst = ROOT / f"data/review/dialogues/{d['id']}_gemini.md"
        if not dst.exists():
            rows.append(f"{f.relative_to(ROOT)}\t{dst.relative_to(ROOT)}")
    (OUT / 'list.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(f'프롬프트 {len(list(OUT.glob("*.txt")))}편 · 아직 검수 안 한 편 {len(rows)}')


if __name__ == '__main__':
    main()
