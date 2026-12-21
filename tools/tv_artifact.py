#!/usr/bin/env python3
"""필수 회화(data/newdlg/TV/tv_*.json)를 한 장짜리 HTML 로 만든다.

    python3 tools/tv_artifact.py [출력 폴더]

한 화면에 한 편, 채팅형(화자 · 말레이어 · 한국어 뜻), 편 머리에 주제와 고른 까닭.
출력: <폴더>/index.html (기본 build_tv_artifact/ — 저장소에 넣지 않는다).
"""
import glob
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data', 'newdlg', 'TV')
TITLE = '말레이어 필수 회화'

CSS = r"""
:root{
  /* 배치: 위에 편 고르는 띠, 아래는 옆으로 넘기는 한 화면 한 편(머리 + 채팅) */
  --paper:#f3f6f4; --card:#ffffff; --ink:#12231f; --muted:#5b6f69;
  --line:#d5dfdb; --accent:#0b7a6b; --accent-ink:#ffffff;
  --me:#dff1ec; --me-ink:#0c2b25; --note:#8a5a00; --note-bg:#fff4d6;
  --twist:#b3261e;
  --display:"Gowun Batang","Noto Serif KR",serif;
  --body:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;
  --target:"Atkinson Hyperlegible","IBM Plex Sans KR",sans-serif;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    color-scheme:dark;
    --paper:#0e1614; --card:#16211e; --ink:#e7efec; --muted:#93a8a1;
    --line:#2a3a36; --accent:#4cc3ae; --accent-ink:#06211c;
    --me:#1d3b35; --me-ink:#e7efec; --note:#f1c768; --note-bg:#2e2710;
    --twist:#ff8a80;
  }
}
:root[data-theme="dark"]{
  color-scheme:dark;
  --paper:#0e1614; --card:#16211e; --ink:#e7efec; --muted:#93a8a1;
  --line:#2a3a36; --accent:#4cc3ae; --accent-ink:#06211c;
  --me:#1d3b35; --me-ink:#e7efec; --note:#f1c768; --note-bg:#2e2710;
  --twist:#ff8a80;
}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--body);
  font-size:16px;line-height:1.55;display:flex;flex-direction:column}
button{font:inherit;color:inherit}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}

.bar{display:flex;align-items:center;gap:12px;padding:10px 16px;
  border-bottom:1px solid var(--line);background:var(--card);flex-wrap:wrap}
.bar h1{font-family:var(--display);font-size:1.15rem;margin:0;font-weight:700;
  white-space:nowrap}
.eps{display:flex;gap:6px;overflow-x:auto;flex:1;min-width:0;padding:2px}
.eps a{flex:none;min-width:36px;height:32px;padding:0 8px;border-radius:16px;
  border:1px solid var(--line);display:flex;align-items:center;justify-content:center;
  text-decoration:none;color:var(--muted);font-variant-numeric:tabular-nums;
  font-size:.9rem}
.eps a[aria-current="true"]{background:var(--accent);border-color:var(--accent);
  color:var(--accent-ink);font-weight:700}
.tools{display:flex;gap:6px}
.tools button{height:32px;padding:0 12px;border-radius:8px;border:1px solid var(--line);
  background:transparent;cursor:pointer;font-size:.85rem}
.tools button[aria-pressed="true"]{background:var(--me);color:var(--me-ink)}

.deck{flex:1;min-height:0;display:flex;overflow-x:auto;overflow-y:hidden;
  scroll-snap-type:x mandatory;scrollbar-width:none}
.deck::-webkit-scrollbar{display:none}
.ep{flex:none;width:100%;min-width:0;scroll-snap-align:start;overflow-y:auto;
  padding:20px 16px 40px}
.wrap{max-width:680px;margin:0 auto;display:flex;flex-direction:column;gap:18px}

.head{display:flex;flex-direction:column;gap:8px;padding-bottom:16px;
  border-bottom:1px solid var(--line)}
.kicker{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:.82rem;
  color:var(--muted)}
.num{font-variant-numeric:tabular-nums;font-weight:700;color:var(--accent)}
.chip{border:1px solid var(--line);border-radius:12px;padding:1px 9px}
.chip.new{border-color:var(--accent);color:var(--accent)}
.head h2{font-family:var(--display);font-size:1.6rem;line-height:1.3;margin:0;
  text-wrap:balance}
.scene{margin:0;color:var(--muted)}
.why{margin:0;padding:10px 12px;border-left:3px solid var(--accent);
  background:var(--card);border-radius:0 8px 8px 0;font-size:.95rem}
.why b{color:var(--accent);font-weight:700;margin-right:6px}
.goal{margin:0;font-size:.85rem;color:var(--muted);font-family:var(--target)}

.chat{display:flex;flex-direction:column;gap:12px;list-style:none;margin:0;padding:0}
.turn{display:flex;flex-direction:column;gap:3px;max-width:86%;align-items:flex-start}
.turn.me{align-self:flex-end;align-items:flex-end}
.who{font-size:.78rem;color:var(--muted);padding:0 4px;display:flex;gap:6px}
.who .n{font-variant-numeric:tabular-nums}
.bubble{background:var(--card);border:1px solid var(--line);border-radius:4px 16px 16px 16px;
  padding:9px 13px;display:flex;flex-direction:column;gap:2px}
.me .bubble{background:var(--me);color:var(--me-ink);border-color:transparent;
  border-radius:16px 4px 16px 16px}
.twist .bubble{border-color:var(--twist);box-shadow:0 0 0 1px var(--twist)}
.tl{font-family:var(--target);font-size:1.12rem;line-height:1.4;font-weight:700}
.rd{font-size:.8rem;color:var(--muted)}
.me .rd{color:inherit;opacity:.7}
.ko{font-size:.95rem}
.hide-ko .ko,.hide-ko .rd{visibility:hidden}
.note{font-size:.82rem;color:var(--note);background:var(--note-bg);
  border-radius:8px;padding:4px 9px;max-width:100%}
.tw{color:var(--twist);font-weight:700}

.nav{display:flex;justify-content:space-between;gap:12px;padding-top:8px}
.nav button{border:1px solid var(--line);background:var(--card);border-radius:8px;
  padding:8px 14px;cursor:pointer}
.nav button:disabled{opacity:.35;cursor:default}
.foot{font-size:.8rem;color:var(--muted);margin:0}
@media (max-width:480px){
  .head h2{font-size:1.35rem}.turn{max-width:94%}.bar h1{font-size:1rem}
}
@media (prefers-reduced-motion:no-preference){.deck{scroll-behavior:smooth}}
"""

JS = r"""
const deck=document.getElementById('deck'),eps=[...deck.children],
 links=[...document.querySelectorAll('.eps a')];
function cur(){return Math.round(deck.scrollLeft/deck.clientWidth)}
function mark(){const i=cur();links.forEach((a,k)=>a.setAttribute('aria-current',k===i));
 const h='#'+eps[i].id;if(location.hash!==h)history.replaceState(null,'',h)}
function go(i,quick){i=Math.max(0,Math.min(eps.length-1,i));
 deck.scrollTo({left:i*deck.clientWidth,behavior:quick?'auto':'smooth'})}
function fromHash(quick){const i=eps.findIndex(e=>'#'+e.id===location.hash);go(i<0?0:i,quick)}
let t;deck.addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(mark,80)});
links.forEach((a,k)=>a.addEventListener('click',e=>{e.preventDefault();go(k)}));
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',
 ()=>go(cur()+Number(b.dataset.go))));
addEventListener('keydown',e=>{if(e.target.closest('input,textarea'))return;
 if(e.key==='ArrowRight')go(cur()+1);if(e.key==='ArrowLeft')go(cur()-1)});
addEventListener('hashchange',()=>fromHash());
addEventListener('resize',()=>go(cur(),true));
const kb=document.getElementById('ko-toggle');
kb.addEventListener('click',()=>{const on=kb.getAttribute('aria-pressed')!=='true';
 kb.setAttribute('aria-pressed',on);document.body.classList.toggle('hide-ko',on);
 kb.textContent=on?'뜻 보이기':'뜻 가리기'});
fromHash(true);mark();
"""


def e(s):
    return html.escape(str(s or ''), quote=True)


def name(v):
    return '나' if v == '{name}' else v


def fill(s):
    return str(s or '').replace('{name}', '알렉스')


def episode(d, i, n):
    sp = d.get('speakers', {})
    topic, _, sub = d.get('title', '').partition(' · ')
    new = int(d['id'].split('_')[1]) > 5
    out = [f'<section class="ep" id="{e(d["id"].replace("_", "-"))}" '
           f'aria-label="{e(d.get("title"))}"><div class="wrap">',
           '<header class="head">',
           f'<div class="kicker"><span class="num">{i + 1:02d} / {n:02d}</span>'
           f'<span class="chip{" new" if new else ""}">{e(topic)}</span>'
           f'<span class="chip">{len(d["turns"])}줄</span></div>',
           f'<h2>{e(sub or topic)}</h2>',
           f'<p class="scene">{e(fill(d.get("scene")))}</p>']
    if d.get('topic_why'):
        out.append(f'<p class="why"><b>고른 까닭</b>{e(d["topic_why"])}</p>')
    if d.get('goal'):
        out.append(f'<p class="goal">{e(d["goal"])}</p>')
    out.append('</header><ol class="chat">')
    for t in d['turns']:
        me = t['speaker'] == 'A'
        tw = t['num'] == d.get('twist')
        cls = 'turn' + (' me' if me else '') + (' twist' if tw else '')
        out.append(f'<li class="{cls}"><div class="who"><span class="n">{t["num"]}</span>'
                   f'<span>{e(name(sp.get(t["speaker"], t["speaker"])))}</span>'
                   + ('<span class="tw">반전</span>' if tw else '') + '</div>'
                   f'<div class="bubble"><span class="tl" lang="ms">{e(fill(t["id"]))}</span>'
                   + (f'<span class="rd">{e(fill(t["rd"]))}</span>' if t.get('rd') else '')
                   + f'<span class="ko">{e(fill(t.get("ko")))}</span></div>'
                   + (f'<div class="note">{e(t["note"])}</div>' if t.get('note') else '')
                   + '</li>')
    out.append('</ol><div class="nav">'
               f'<button type="button" data-go="-1"{" disabled" if i == 0 else ""}>← 앞 편</button>'
               f'<button type="button" data-go="1"{" disabled" if i == n - 1 else ""}>다음 편 →</button>'
               '</div>')
    if i == n - 1:
        out.append('<p class="foot">초안입니다. 원어민 검수 전이고, 음성과 그림은 아직 없습니다. '
                   '학습자 이름 자리는 알렉스로 보입니다.</p>')
    out.append('</div></section>')
    return '\n'.join(out)


def main():
    dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'build_tv_artifact')
    eps = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(SRC, 'tv_*.json')))]
    n = len(eps)
    links = ''.join(f'<a href="#{e(d["id"].replace("_", "-"))}" '
                    f'title="{e(d.get("title"))}">{i + 1:02d}</a>' for i, d in enumerate(eps))
    desc = (f'말레이어를 배울 때 꼭 걸리는 기초 {n}가지를 짧고 웃긴 회화 {n}편으로 묶은 원고 모음. '
            '한 화면에 한 편씩 채팅 모양으로 화자, 말레이어 문장, 한글 독음, 한국어 뜻을 보여 주고 '
            '편마다 주제와 고른 까닭을 적었다. 옆으로 넘겨 읽고 뜻을 가릴 수 있다.')
    page = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="claude:search" content="{e(desc)}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Gowun+Batang:wght@400;700&family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap">
<style>{CSS}</style>
</head>
<body>
<header class="bar">
<h1>{TITLE}</h1>
<nav class="eps" aria-label="편 고르기">{links}</nav>
<div class="tools"><button type="button" id="ko-toggle" aria-pressed="false">뜻 가리기</button></div>
</header>
<main class="deck" id="deck">
{chr(10).join(episode(d, i, n) for i, d in enumerate(eps))}
</main>
<script>{JS}</script>
</body>
</html>
"""
    os.makedirs(dst, exist_ok=True)
    out = os.path.join(dst, 'index.html')
    open(out, 'w', encoding='utf-8').write(page)
    print(out, n, '편', sum(len(d['turns']) for d in eps), '줄')


if __name__ == '__main__':
    main()
