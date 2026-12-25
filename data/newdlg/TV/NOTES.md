# 말레이어 필수 회화 10편 (2026-12-21, Fable 하위 에이전트 작성 · 초안)

uk 전달 `READY/RELAY_tv_from_ko_20261221.md`. 말레이어앱에는 필수 회화가 한 편도 없었으므로 10편 모두 새로 썼다.
아티팩트(검수 반영판): https://claude.ai/artifact/GwbYQDLve7Y2PZGkovCqMq (처음 판 Eo4SnKzVrduUu1mJfJVXEG 는 다른 계정 것이라 더 못 고침) (`python3 tools/tv_artifact.py <폴더>` 로 다시 만든다)
서버 올림·태그 읽는 앱 코드·빌드·번역·음성·그림 요청은 하지 않음(사용자가 말할 때까지). **12-25 제미나이 검수 끝**(M6 9226 창, 5편씩 두 건). 프롬프트 만들기와 답 판단은 claude-opus-5-6 — 고침 54건 반영·27건 받지 않음(까닭은 `review/decision_*.json`), 새로 쓴 편 없음. 주요 고침: 떼 따릭 RM3.50 으로 계산 줄 맞춤, sejuta, tersalah hantar, temu janji → date, akan 겹침을 nak 으로, -lah 붙여쓰기, 6편 한국어 뜻의 언니·형님 → 카칵·아방.

| 편 | 주제 | 고른 까닭 | 줄 | 반전 |
|---|---|---|---|---|
| 01 | 숫자 | 전화번호·층·호수는 하나씩 끊어 읽는다. 0 = kosong, 8 = lapan | 15 | 카오스 |
| 02 | 시간 | pukul + 숫자, setengah·suku, pagi/malam 을 빼면 12시간이 어긋난다 | 15 | 말실수 |
| 03 | 요일 | 약속은 요일과 semalam·esok·lusa 로 잡는다 | 16 | 의외의 사실 |
| 04 | 돈 | berapa·ringgit·sen·baki, 큰 지폐를 내면 잔돈이 없다 | 14 | 카오스 |
| 05 | 큰 숫자 | 월급·집세는 ratus·ribu, 1 은 se-(seratus·seribu) | 15 | 엇박자 |
| 06 | 호칭 | 처음 본 사람도 abang·kakak·adik·pak cik·mak cik 으로 부른다 | 16 | 말실수 |
| 07 | 나와 너 | kami(듣는 사람 뺌)/kita(넣음), aku·kau 와 saya·awak 의 거리 | 14 | 설렘(여자가 먼저) |
| 08 | 세는 말 | 숫자와 명사 사이에 orang·ekor·buah·biji·batang·helai·keping | 15 | 카오스 |
| 09 | 때를 나타내는 말 | 동사는 그대로, dah·belum·tengah·akan·pernah 만 붙는다 | 14 | 엇박자 |
| 10 | 부정 | tak(동사·형용사)·bukan(명사)·jangan(하지 마)·belum(아직) | 14 | 설렘 |

가상 번호: `015-023 4689`(tv_01 만). 015 는 보통 휴대폰 국번이 아니고 자릿수도 하나 모자라 실제로 있을 수 없는 꼴. 공식 번호 계획표로는 확인 못 함.

## 원어민·제미나이 검수 때 볼 줄
- tv_01 `group penduduk blok ni` — 입말 `group`(표준 `kumpulan`). 상표를 피하려고 WhatsApp 을 뺌.
- tv_02 `Bas jalan pukul…` — 입말(표준 `bertolak`).
- tv_03 `lapang` — 입말은 `free` 가 더 흔함.
- tv_04 kuih 한 개 50센 — 요즘 KL 은 RM0.50~1, 싼 쪽 값. 81개 계산(40.50 ÷ 0.50)에 맞춘 값.
- tv_05 월급 RM3,500·방세 RM800·차 RM80,000·집 RM1,000,000 — 그럴 법한 값, 통계 확인 안 함.
- tv_06 망고 주스 RM5(추정) · `lebih dua cucuk satay` 어순 · 15턴 `Pandai awak!`(바로 앞에서 `dik` 이라 불렀으니 `Pandai adik ni!` 가 나을 수 있음).
- tv_09 `Semua pinggan belum basuh` — 입말(표준 `belum dibasuh`), 동사가 안 바뀌는 것을 보이려고 둠 · `akan` 은 입말에서 `nanti`·`nak` 가 더 흔함.
- tv_10 `temu janji` — 젊은 층은 `dating`/`date` · `teman istimewa`·`orang istimewa`(tv_07) 는 학습자 성별을 감추려고 고른 말이라 글말 느낌.
- 독음(rd): `tools/rd_id.py` 로 채움 — `enam` 이 「에남」(약한 e 면 「으남」), `telefon` 이 「뜰르폰」으로 나온다. 앱의 다른 자료와 같은 규칙이라 그대로 둠, 독음 규칙 검수 때 함께.
- tv_04 와 tv_06 의 `Peniaga` 는 서로 다른 사람(04 아주머니, 06 스물다섯 살 여성).
