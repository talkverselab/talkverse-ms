# 말레이어앱 세션 — 인계 (2026-12-08 시작)

- 폴더 `~/talkverse/ms`(아직 저장소 없음) · lab 계정 · screen `rc-ms-lab` · 재시작 `~/logs/rc/start_ms_lab.sh`.
- 시작 안내 `RELAY_from_mac_control.md`(맥미니6 제어 세션). CLAUDE.md 는 만들지 않는다.
- `~/talkverse/id` 는 인도네시아어앱 세션(`rc-id-lab`) 폴더 — **여기서 고치거나 커밋하지 않는다(읽기만).** 필요하면 이 폴더에 따로 clone.
- 출시국 43개국 — `~/talkverse/LAUNCH_COUNTRIES.md`. 말레이어에 걸리는 나라: 말레이시아·싱가포르·브루나이(동남아 11 안). 화면 언어 21개에도 `ms` 가 들어 있다(번역 대상 언어로서).

## 1. 말레이어는 지금 어디에 있나 (12-08 조사, talkverse-id main 73d033a 기준)

말레이어는 **독립 앱이 아니라 인도네시아어 앱(`talkverselab/talkverse-id`, 공개, 설명 「id·ms, ID↔MS 변이」) 안의 곁가지**다. 들어 있는 것은 아래가 전부다.

| 무엇 | 어디 | 양 |
|---|---|---|
| ID↔MS 차이 낱말 쌍 | `assets/data/variants/id_ms_diff.json`(v2, 08-20) | 41쌍(어휘·철자·대명사·관용, 예 bisa↔boleh) |
| 「ID ↔ MS」 차이 화면 | `lib/screens/variants_screen.dart`, 홈 메뉴·학습 「참고」 칸 | 쌍마다 id-ID / ms-MY 기기 음성 |
| 회화 속 말레이어 병기 | 옛 `assets/data/dialogues/id/L1.json` 턴의 `ms` 칸 | **2,830턴 중 20턴뿐** — 새 회화(R0~R4 201편)에는 없음 |
| 말레이어 회화 자리 | `assets/data/dialogues/ms/_meta.json` | 파일 없음(L1 은 id 의 ms 칸 참조, L2·L3 「미작성」), 인물 Mark·Aisyah 만 정해 둠 |
| 회화 화면 MS 토글 | `lib/screens/episode_screen.dart` | 위 20턴에만 의미 있음 |
| 기기 음성 | `lib/services/tts_service.dart`, `LangVariant.ms`(`ms-MY`) | |

- 인도네시아어 `docs/DIALOGUE.md` §1·§5-3: 「말레이어는 별도 파일로 둔다 — 턴 `ms` 칸을 `dialogues/ms/` 로 옮기고 토글이 그 파일을 읽게(앱 코드 변경 필요)」 — **아직 안 함.**
- 말레이어 쪽에 없는 것: 절벽구간(낱말 빈도표)·L0 문장·회화(새 형식)·언어감각·커리큘럼(`talkverse.uk/api/curriculum/ms` = rev 0, 빈 단계)·진행률 아티팩트·음성(MOSS 는 Malay 지원 — id 의 `tools/tts/trial.py` 가 「language Malay」로 시험한 적 있음)·발음 자료(문법 세션 phon 에 「말레이어는 아직 없음」).
- 전체 공지 위치: 「말레이어(ms)는 인도네시아어와 묶음이고 소수언어 지정은 아니다」(NOTICES 12-03 그리스어 항목). 출시 일정(11-29)에 말레이어 줄은 없다(인도네시아어는 튀르키예어 다음).
- `BUILD_DONE.tsv`·`CONV_DONE.tsv`·`MENU_DONE.tsv` 에 ms 줄 없음.

## 2. 지금 걸려 있는 전체 공지 (일을 고를 때 지킬 것)
- **12-04 전 언어 세션 정지**(사용자 「지금 에이전트만 마무리하고 추가 작업은 중지 … 토큰 없음」) — 새 하위 에이전트·번역 묶음·빌드 금지, 다시 시작은 사용자가 말할 때. Fable 한도는 12-08 09:00 에 풀림.
- 12-03 밤: MOSS 음성은 표시만(`~/talkverse/train/moss_pending/<lang>.tsv`), 앱은 기기 TTS. 회화 본문은 Claude 밑글 그대로(젬마 바꿔쓰기 그만), Claude 로만 쓴 편은 `written_by` 표시(원본·M6 목록에만).
- Grok(`~/logs/rc/RELAY_grok_20261109.md`): 자기 크롬 + M4 `grok_cookie_sync.py`, 전문가 모드, 프롬프트 최소, 답은 3분까지. 회화는 일상 안에서 반전·러브·플러팅.
- VI_STANDARD(L0A·L0B·L1… 표기, S1~S10, 무료 S5, 열람 기록 v2·결제 문구, 음성, 맞춤 회화): **말레이어 앱이 아직 없으므로 지금은 해당 없음** — 따로 앱을 만들게 되면 처음부터 이 기준으로 만든다. id 앱 안의 곁가지로 가면 id 세션 몫.

## 3. 정해야 할 것 (사용자)
1. **형태**: (가) 말레이어 독립 앱(새 저장소 `talkverse-ms`, id 구조 복제, 절벽구간·L0·회화를 말레이어로 새로) / (나) 인도네시아어 앱 안에서 말레이어를 키움(id 저장소 — id 세션과 겹침, 이 세션은 자료만 만들어 넘기는 식) / (다) 차이(변이) 자료만 넓힘.
2. **범위**(독립 앱이면): 소수언어 범위(절벽 ~1,500 · L3 까지 · 회화 L1 20 · L2 30)인지, 큰 언어 범위인지. 공지상 「소수언어 지정 아님」.
3. **표준**: 말레이시아 표준어(Bahasa Melayu Malaysia, ms-MY) 기준 — 지금 자료가 이 기준.
4. 지금은 전 언어 정지 중이라, 사용자가 시작을 말해야 작업한다.

## 3-1. 사용자 결정 (12-08)
- **형태 = 독립 앱**(새 저장소, id 구조 복제, 말레이어 자료를 새로 만듦). VI_STANDARD 기준으로 처음부터.
- **범위 = 큰 언어 범위**(L4 까지, 회화 L1 40 · L2 30 · L3 40 — vi·id 와 같음).
- 다음 할 일(제안, 시작은 사용자 확인 뒤): ① 저장소 만들기(id 를 이 폴더에 따로 clone → 이름·번들 ID `com.talkverse.ms` → 새 GitHub 저장소) ② 말레이어 빈도표로 절벽구간 ③ L0 문장 초안 ④ 회화 L1 부터. 12-04 전 언어 정지가 아직 걸려 있어 시작 여부를 확인받는다.

## 4. 기록
- 12-08 세션 시작: 안내문·공지·id 저장소를 읽고 위 현황 정리. 파일을 고친 곳은 이 HANDOFF.md 뿐.
