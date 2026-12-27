# 말레이어앱 세션 — 인계 (2026-12-08 시작)

> **코드가 인도네시아어앱과 한 벌이 됨(2026-12-27)** — `lib` 는 여기서 고치지 말고 `~/talkverse/id` 에서 고친 뒤 `python3 tools/sync_ms.py`(id 저장소)로 옮긴다. 다른 파일은 `lib/core/lang.dart` 하나뿐. 규칙은 `id/HANDOFF.md` 의 「코드 한 벌」 칸.
> 아래 글 가운데 이제 틀린 것: 「그림 잇기가 다르다」(ms 도 턴에 `art` 를 적어야 나온다. `sceneFor`·`cutNo` 없음), 「빌드 15 에서 볼 것」의 그림 고르게 나누기(대신 빌려 온 그림 155편·낱말 954개를 볼 것), `claude -p` 설정 폴더(`~/.claude-jhaha`).

> **마지막 상태(12-27, 이 세션은 닫힘 — 인도네시아어 세션이 이어받음)**: 사용자 결정(uk 가 전함)으로 **앱 코드를 인도네시아어와 한 벌로 합친다**(기준 인도네시아어, 말레이어가 나은 곳은 말레이어 것, 그림·서버도 같이, 스토어 앱은 따로). 합치기는 인도네시아어 세션이 한다. **먼저 읽을 것 = `MERGE_ANSWERS.md`**(나은 곳·합치면 안 되는 값·쓰면 안 되는 그림·서버·빌드 설정). 이 세션은 합치기 코드를 하나도 고치지 않았다. 하던 일·커밋 안 된 것 없음. 계정은 `.claude-jhaha` 였다 — `claude -p` 는 이어받는 세션의 설정 폴더로.

## 인도네시아어 세션이 이어받음(12-27)
사용자 「말레이시아 인니어 부터 묶자」(uk 가 전함) — 처음에는 대화 창만 합치기로 했고, 같은 날 코드도 한 벌로 합치기로 바뀌었다(맨 위 칸). 하던 일은 없다. 이 칸이 아래 옛 기록보다 우선한다.

### 지금 상태
- 폴더 `~/talkverse/ms`, GitHub `talkverselab/talkverse-ms`(**공개 저장소**), `main`. 마지막 작업 커밋 12f5873(단어표 WORDFIX4), 이 인계 커밋이 그 위에 있음.
- 깔린 앱: 안드로이드 **0.1.0+14**(커밋 1493962) https://apps.talkverse.uk/osLT2/1541 . 아이폰은 아직 없음.
- 서버 원고 **rev 15**(파일 256개, `--check` 이상 없음). 단어표 자료 번호(`assets/data/version.json`) **10**.
- 시험 130개 통과(12-26). `flutter analyze` 오류 0, 남은 경고 1(`integration_test/dialogue_pane_test.dart` 안 쓰는 import).

### 기다리는 일 (먼저 시작하지 말 것)
1. **안드로이드 빌드 15** — 사용자가 말하면. 1493962 뒤의 코드·단어표(freq)·어근(roots) 변경은 모두 이 빌드부터 보인다: 켜기 빨라짐, 받기 전에 묻기, 학습 기록 남김, 한 글자 낱말에서 화면이 깨지던 것, 그림 고르게 나누기, 낱말 뜻·숨김. **기기에서 켜 본 적이 없으니 설치 뒤 이 여섯 가지를 볼 것.** 회화 원고와 번역 묶음은 서버로 이미 나갔다.
2. **아이폰** — 사용자가 App Store Connect 에 앱 레코드(번들 ID `com.talkverse.malayUniverse`, 안드로이드의 `malay_universe` 와 철자가 다름)를 만들면 `tools/ios_release.sh`. 그 전에 성공 판정을 `** EXPORT SUCCEEDED **` 가 나왔을 때만으로 고칠 것. 아래 기록의 「1493962 로」는 12-25 기준이니 어느 커밋으로 할지 그때 확인.
3. **재녹음 527줄** — `~/talkverse/READY/rerecord/ms.tsv`(머리줄 빼고 527), 사용자가 「PC 다시」 할 때. APK 14 의 PC 백업도 그때.
4. **회화 그림** — 서버에 ms 그림이 0장. 올라오면 화면으로 확인하고 `ContentSync.estimate` 의 장당 크기를 다시 잰다.
5. uk 에 넘긴 것: 암기 힌트 aji(옛 뜻 「주문」)·tahi(「파리똥」)가 새 뜻과 안 맞음.
6. 안드로이드 구독 바꾸기 실구매 확인.

### 자주 쓰는 명령 (`~/talkverse/ms` 에서)
- **서버 올리기**: ① 앞 목록 남기기 `mkdir -p data/newdlg/server_backup_rev15 && curl -sf https://auth.talkverse.uk/art/script/ms/index.json -o data/newdlg/server_backup_rev15/index.json`(번호는 지금 rev) ② `python3 tools/script_publish.py`(미리 보기, 「빠짐」 0 이어야 함) ③ `--publish`(배경으로) ④ `--check` ⑤ `assets/data/script_rev.json` 커밋. 빠진 파일 채우기 `--fill`.
- **서버 허락 범위**: 이 세션에서 사용자 「서버접근 및 읽기쓰기허용 지우기만uk승인」 — ms 서버 읽기·쓰기는 묻지 않고, 지우기와 「빠짐」 1 이상인 올리기는 uk 를 거친다. `wrangler r2 object delete` 는 설정에서 막혀 있으니 다른 길로 돌아가지 말 것.
- **시험**: `flutter test`(약 1분 반) · `flutter analyze` · `python3 tools/turn_lock.py`(경고 0) · `python3 ~/talkverse-uk/tools/i18n_server_diff.py ms`(서버에 없는 문구 0). 함께 돌려도 된다.
- **번역 묶음**: `data/i18n/<묶음>/src.json` ↔ `out/<코드>.json`(20개 언어) → `python3 tools/i18n/check_tv.py <코드> <묶음>` → 묶음 이름을 `tools/i18n/pack_content.py` 목록에 더함 → `pack_content.py` → **반드시 이어서 `pack_ui.py`**. 고친 뜻의 옛 한국어는 `data/i18n/words1226/old_ko.json` 에 더한다(깔린 앱이 옛 뜻으로 번역을 찾는다).
- **단어표**: `assets/data/freq/lang_ms_cliff2000.csv`. 빼기 = `kind` 만 `hidden`(순위·뜻은 둠), `version.json` 번호 +1, 뺀 낱말·철자 바꾼 낱말은 `~/talkverse/READY/hints_run/renamed/ms.tsv` 에 한 줄.
- **회화 JSON 쓰기**: `json.dumps(ensure_ascii=False, indent=1)` + 원래 끝 줄바꿈 그대로(안 그러면 파일 전체가 바뀐 것으로 나온다).
- **빌드**(사용자가 말할 때만, 배경): `pubspec.yaml` 번호 +1 → `~/talkverse/READY/build_turn.sh ms flutter build apk --release` → `~/bin/zealot-upload build/app/outputs/flutter-apk/app-release.apk "Malay Universe" -c "<바뀐 것>"` → PC `D:\OneDrive\app project\Malay Universe\`(`malay-universe-latest.apk`·`malay-universe-0.1.0-<번호>.apk`) → `~/talkverse/BUILD_DONE.tsv` 에 줄. GitHub 빌드(release.yml)는 꺼 둠, `tools/zealot_push.sh` 는 그때 것이라 쓰지 않음.
- **서명 키**: 인도네시아어앱과 같은 키 파일. `android/key.properties` + `android/app/signing-key.jks`(저장소에 없음). Doppler `keys/prd` 에 ms 이름은 따로 없고, 목록(`SIGNKEY_INDEX`)에서 id 경로로 적힌 `SIGNKEY_TALKVERSE_TR_ANDROID_APP_SIGNING_KEY_JKS`(키)·`SIGNKEY_TALKVERSE_VI_ANDROID_KEY_PROPERTIES`(속성)를 쓴다.

### 인도네시아어앱과 다른 점·조심할 점
- 앱 ID 안드로이드 `com.talkverse.malay_universe`, 서버 자리 `script/ms/`·`art/ms`. 도구 이름에 `_id` 가 남은 것이 있고(`rd_id.py` 등) 코드는 두 앱이 갈라졌으니 **파일을 통째로 베끼지 말고 필요한 곳만 옮길 것**. 명령 전에 지금 폴더가 ms 인지 id 인지 확인.
- **그림 잇기가 다르다**: ms 는 서버에 그림이 있으면 턴에 `art` 가 없어도 저절로 나온다(`sceneFor`, 빌드 15 부터). id 는 `art` 를 적어야 나온다. id 처럼 「비운 줄」이 필요해지면 ms 코드를 먼저 고쳐야 한다.
- **같은 뜻풀이 가르기**: ms 는 한국어 뜻을 괄호로 구별한다(「꿈(잠잘 때)」). id 의 `"key": 1`(낱말|뜻 열쇠) 방식은 ms 도구에 없다.
- **어근 바로잡기**: ms 는 `tools/add_lemmas.py` 의 `ROOT_FIX`, id 는 `WHOLE`·`SURF`.
- **인도네시아식 뜻을 넣지 말 것**: rapat(촘촘하다, 회의 아님)·tanggal(빠지다, 날짜 아님)·jemput(초대하다)·gang(패거리, 골목 아님)·punggung(엉덩이, 등 아님)·kaca(유리)·pamer(전시하다) 등. `test/word_table_test.dart` 가 일부를 지킨다. 철자도 다르다(kerana·khabar·berbeza).
- 새 필수 회화 쓰기는 Fable, 코드·번역·점검은 Opus 5.6. `claude -p` 는 `CLAUDE_CONFIG_DIR=$HOME/.claude-lab` 으로 한 번에 하나.
- 공개 저장소라 말뭉치·출처 이름, 작품 제목, 비밀값을 적지 않는다. `flutter_launcher_icons` 는 돌리지 않는다(iOS 번들 ID 를 망가뜨림). 시뮬레이터는 M4 에서만.
- 화면 문구에서 지운 옛 문구·옛 뜻도 서버 묶음에는 남긴다(깔린 앱이 쓴다).

### 메모리
- 이 세션의 메모리 폴더는 비어 있다. 대화에만 있던 규칙은 위에 모두 옮겨 적었다.
- 다시 열기: `~/logs/rc/start_ms_lab.sh`.

## ★★ 12-25 저녁 — 빌드 14 와 서버 rev 4 끝
- **안드로이드 0.1.0+14** https://apps.talkverse.uk/osLT2/1541 (커밋 1493962, 같은 서명 키, 시험 103개 통과, 기기 실행 확인은 안 함). PC 백업은 PC 재개 뒤.
- **서버 rev 4**: 문화 점검 40편·상대역 판·언어감각·자주 쓰는 문장·20개 언어 묶음 128개 파일, 「빠짐」 0, 다시 읽어 대조함. 올리기 전 목록 `data/newdlg/server_backup_rev3/index.json`(그때 파일은 커밋 1eb865a). 보류 목록은 비움.
- **번역**: `data/i18n/edit1225/`(263줄 × 20개 언어, Opus 5.6). 새 묶음은 `pack_content.py` 가 읽는다.
- **서버 rev 5**: tv_01 전화번호를 여덟 자리까지만 말하게(사용자 결정, 대사 Fable·번역 Opus 5.6) — 끝 두 자리는 휴대폰 화면으로. 다음 빌드에는 저절로 들어감(빌드 14 는 서버에서 받음). 1편은 녹음 없음.
- **앱 켜기(12-25 밤, 다음 빌드에 들어감 · 기기에서 안 켜 봄)**: 시작 화면(`BootScreen`)을 먼저 그리고 낱말 저장·서버 원고(3초까지)·그림 목록(10초까지)은 `lib/embed.dart` `_startupWork` 가 뒤에서 함께 함. 기기 시험은 `embedInit` 뒤에 `await startupDone`. 시험 `test/startup_*_test.dart`(망이 멈춘 상태, 단독·통합).
- **학습 자료 받기 전에 묻기(12-25 밤, 다음 빌드에 들어감 · 기기에서 안 켜 봄)**: `SyncScreen` 이 개수·크기·와이파이 권장을 보이고 「지금 받기 / 나중에」. 「나중에」는 정말 멈추고 다시 묻지 않음(`art_download_later`), 이어 받기는 프로필 → 설정(`ArtDownloadTile`). 성별을 바꿔도 다시 묻지 않음. **ms 는 서버 그림 목록이 0장이라 받는 것은 회화 음성 2,137개(실측 약 54MB)뿐** — 그림이 올라오면 `ContentSync.estimate` 의 장당 크기를 다시 잴 것. 새 문구는 서버(rev 7)에도 있음.
- **서버에 없던 파일 112개 채움(12-25 밤)**: 목록에만 있고 404 였음. 이제 256개 모두 있음. 찾기 `script_publish.py --check`(올린 뒤 저절로), 채우기 `--fill`.
- **자료를 다시 채워도 학습 기록 남김(12-26, 다음 빌드에 들어감 · 기기에서 안 켜 봄)**: ms 는 원래 지우지 않는 대신 옛 회화 80줄이 깔린 앱에서 새 글로 안 바뀌었음 → 이제 함께 다시 채우고 기록을 (단계·편·턴 번호)로 되붙임(한 트랜잭션, `seed_loader.dart`, 시험 `test/seed_progress_test.dart`). 자료 번호는 7 그대로. 이 80줄 화면(`ConversationScreen`)은 지금 메뉴에서 열리지 않음.
- **단어표 고침(12-26, 다음 빌드에 들어감 · 기기에서 안 켜 봄)**: 뜻 49개 고침(목록 `READY/hints_run/flags_all/ms.tsv` + 영어·다른 언어에서 동음이의어로 뒤바뀐 kapal·perut·kain·asap·teh 등), 29개 숨김(`kind=hidden`, 순위 번호 그대로: jahanam·bedebah, 사람 이름, 인니어, 조각 — `READY/hints_run/renamed/ms.tsv`). 번역 `data/i18n/words1226/`(Opus 5.6, 20개 언어), 서버 rev 8. 자료 번호 8. 옛 뜻 번역은 깔린 앱용으로 남김(`old_ko.json`). 한국어 뜻이 다른 낱말과 같아지면 번역이 섞이므로 괄호로 구별할 것. 시험 `test/word_table_test.dart`.
- **글자가 같은 뜻 가름(12-26)**: 카드·어근 풀이의 뜻 2,549줄을 20개 언어로 대조(Opus 5.6) → 낱말 30개의 뜻을 갈라 적고(mimpi 「꿈(잠잘 때)」, terjadi 「(일이) 일어나다」, tangki 등) 78개는 틀린 언어의 번역만 고침. `data/i18n/words1226b/`, 서버 rev 9. 한국어로 남는(번역 빠진) 낱말 0. 앞 줄의 kapal·kain 등 18개는 rev 8 에서 이미 가름.
- **회화 낱말 칩의 어근(12-26)**: 끝소리를 접사로 잘못 뗀 낱말 23개·68곳(50편: sarapan→sarap, lapan→lap, pasukan→pasu, bercuti→cut, perasaan→asa …)을 고침 — 서버 rev 10. 다시 만들 때는 `tools/add_lemmas.py` `ROOT_FIX`. 칩·단어 분석 창이 뜻을 먼저 옮긴 뒤 자르게 함(`shortGloss`), 분해기에 ter-+r(terasa→rasa) — 이 둘은 다음 빌드부터. 시험 `test/lemma_root_test.dart`. 단어표 순위(pasu·lap·asa)도 같은 분석기로 센 것이라 실제보다 높을 수 있음(안 고침).
- **이름이 든 회화 문장(12-26)**: 60문장이 영어 말고 19개 언어에서 영어로 나오던 것 고침 — 앱 코드(틀을 화면 문구 → 고른 언어 → 영어 차례로, 다음 빌드부터)와 화면 문구 묶음(이름 틀을 함께 실음, 서버 rev 11 → 깔린 앱도 고쳐짐, 옛 코드로 시험해 확인). **뜻풀이를 고치면 `pack_content.py` → `pack_ui.py` 차례로 둘 다 돌릴 것.** 번역 35곳도 고침(`data/i18n/names1226/`). 시험 `test/name_template_test.dart`.
- **단어를 눌렀을 때 엉뚱한 뜻(12-26, WORDCHECK2 2번)**: 회화 낱말 1,764개 가운데 뜻이 보이는 603개를 문장과 맞춰 봄(Opus 5.6) → 굳은 말 52개를 `kata_conv.json` 에 표제어(pos=lex)로 넣고(terlalu·biasanya·baiki …), 어근·파생어 뜻 고침(jadi·sampai·kena·petang …), 칩 기본형 136곳(83편). 단어 창은 `WordAnalysisSheet.resolve` — 파생어 표에 없고 표제어가 있으면 쪼개지 않음. 외래어 화면·퀴즈가 뜻을 붙인 뒤 번역을 찾아 한국어로 남던 것 고침. **한 글자 낱말(l3_23 「B」「C」, 한 글자 이름)에서 화면이 깨지던 것 고침(깔린 앱은 다음 빌드까지 남음).** 번역 `data/i18n/words1226c/`, 서버 rev 12(칩·번역), 뜻 표와 코드는 다음 빌드부터(그때까지 바뀐 칩은 뜻 없이 회색). 시험 `test/word_tap_test.dart`.
- **회화 메모·표현(12-26, WORDCHECK2 마~차)**: 그 줄에 없는 말을 설명하던 메모 20개, 끝난 뒤 보이는 표현 20개를 문장에 맞춤(번역 `data/i18n/notes1226/`). 「💡 메모」가 틀(「{0}어」)에 먼저 걸려 20개 언어마다 40개가 한국어로 남거나 깨지던 것 고침 — 코드(`UiLang._lead0`, 다음 빌드)와 묶음(그림 글자째 열쇠 `data/i18n/note_lead.json`, 깔린 앱). 서버 rev 13. 칩 뜻 번역 빠짐·문장에 없는 칩 0, 뜻으로 찾는 화면은 없음. `expression_notes` 7개도 문장과 안 맞지만 앱이 그리지 않아 둠.
- **단어표(12-26, WORDFIX3)**: 인도네시아식 뜻 등 18개를 말레이시아 뜻으로 고침(rapat·tanggal·kacau·jemput·gang·lahan·pamer·lamar·tagih·kaca·ceroboh·khas·nyata·upaya·kota·aman·pikir·paham, 번역 `data/i18n/words1226d/`), 카드에서 뺌 5(sial·celaka·jung·huh·tang). 단어표는 앱에 들어 있어 다음 빌드부터, 번역은 서버 rev 14.
- **단어표(12-26, WORDFIX4)**: tahi 「똥」→「점(tahi lalat)」, aji 「주문」→「하지(부름말)」(번역 `data/i18n/words1226e/`, 서버 rev 15, 단어표는 다음 빌드부터). berambus(욕이 아닌 명령)·gang(WORDFIX3 에서 이미 고침)은 그대로 둠.
- **회화 그림 나누기(12-26, CUT_SPLIT)**: 컷을 대사 전체에 고르게 나눔(`cutNo`·`sceneFor`, `lib/services/art_service.dart`). 저장소에 그림이 올라오면 턴에 `art` 가 없는 편(181편)도 나온다. `tools/attach_scenes.py` 도 같은 규칙. 다음 빌드부터.
- **아이폰**: uk 가 시작하라고 했으나 App Store Connect 에 앱 레코드가 없음(12-08·12-10 기록, 사이트에서 직접 확인은 안 함) → 「새로 만들지 말라」는 지시대로 빌드하지 않음. 사용자가 앱(번들 ID `com.talkverse.malayUniverse`)을 만들면 1493962 로 `tools/ios_release.sh`.
- **남은 것**: 아이폰(위) · 다시 녹음 527줄(`~/talkverse/READY/rerecord/ms.tsv`, 사용자가 「PC 다시」 할 때) · 안드로이드 구독 바꾸기 실구매 확인.

## ★ 12-25 저녁 필수 회화: 검수·20개 언어 번역·앱 코드 끝 — 서버 올림·빌드는 사용자 지시 대기
- 제미나이 검수(5편씩 2번) → Opus 5.6 판정, 54곳 고침·27곳 기각(5504c28, 기록 `data/newdlg/TV/review/`). 아티팩트(이 계정) https://claude.ai/artifact/GwbYQDLve7Y2PZGkovCqMq
- 번역 283줄 × 20개 언어 = Opus 5.6(`modelUsage` 전부 claude-opus-5-6), `check_tv` 전부 통과. en·it·lo 270번 줄 빠진 {name} 손으로 채움. `pack_content.py` 가 tv/out 도 묶음에 넣는다.
- 앱 코드(vi b8ba227d 방식): 편 파일 `series` → 그 레벨 회화 홈 맨 위 「⭐ 토크버스 필수 회화」 줄 + 「★ 필수」 뱃지, 원래 주제 줄에서 빠짐. 편 id 를 코드에 박지 않음. 10편은 `assets/data/dialogues/R1/essential/`(review·draft 칸 뺀 사본, 원본 `data/newdlg/TV/`). 시험 `test/essential_dialogue_test.dart`.
- 이용권 화면 무료 줄이 실제와 달랐음(왕초보 「절반」→ 실제 전부 무료, 초보 절반) → 「토크버스 필수 회화, 회화 왕초보 전부와 초보 절반, 중급·고급·최상급 다섯 편씩」, 20개 언어 Opus 5.6. 화면 목록 `tool/usage_catalog.json` 243개(+10) — uk 에 알림.
- **서버 올림 끝(rev 2)**: 사용자가 이 창에서 「서버접근 및 읽기쓰기허용 지우기만uk승인」 → 새 편 10·번역 묶음 40·map_places·id_l0_bundles(+13 빌드 것과 같음), 빠짐 0. 올리기 전 index 사본 `data/newdlg/TV/server_backup_20261225/`. **앞으로 ms 서버 읽기·쓰기는 진행, 지우기(「빠짐」 포함)만 uk 를 거친다.**
- 화면 문구를 바꾸면 옛 원문을 `data/i18n/ui_legacy.json` 에 적는다 — 안 그러면 깔린 앱에서 그 줄이 한국어로 나온다(`pack_ui.py` 가 옛 번역을 묶음에 남김).
- **조연 이름(rev 3)**: 역할로만 적힌 18편(tv_04·06, R1 4편, R3 12편)에 말레이 이름을 지어 이름표만 바꿈(대사 그대로), `genders` 는 대사 속 호칭대로 넣음. ⚠ 이미 만든 음성의 성별이 대사 호칭과 다른 편 6개(이름 전부터): l3_05·l3_24·l3_31·l3_36·l3_42(여자인데 남자 목소리)·l3_33(아저씨인데 여자 목소리) — 다시 만들지는 사용자·문법 세션 결정.
- **문화 점검 고침(12-25, 사용자 선택 「3편 + 44건 모두」)**: 회화 40편·낱말·문장·언어감각 고침(목록 `~/talkverse/READY/culture/ms.md`, 「하」 45건은 참고만·안 고침). 앱 아이콘은 「MS」로 바꿈(ac19fc2).
- **상대역이 학습자 성별을 따름(사용자 지시)**: 편 파일의 `swap`(for·speakers·genders·title·scene·turns) — `applySwap`(dialogue_service.dart). 연애 55편은 다른 성별, 친구·같이 사는 편 4편(tv_08·tv_09·l3_14·l3_23)은 같은 성별. 바꾼 상대역의 녹음 id 는 `<편>_swap`, 없으면 기기 음성. **편 대사를 고칠 때는 swap.turns 의 같은 줄도 함께 본다.**
- (12-25 저녁에 함) **빌드 때 할 일**: `data/publish_hold.txt`(녹음된 줄이 바뀐 40편 — 깔린 앱은 녹음 때의 옛 글을 보여 줘서 보류)를 비우고 `script_publish.py --publish`. 새 빌드는 앱 안의 새 원고를 그대로 쓴다.
- **다시 녹음**: `~/talkverse/READY/rerecord/ms.tsv`(만들기 `tools/rerecord_list.py`) — 바뀐 줄 + 상대역 판 + 목소리 성별이 틀린 6편. PC 녹음은 사용자가 「PC 다시」 할 때. 녹음 전까지 그 줄은 기기 음성.
- 남은 한계: 번역은 한국어 문장 하나에 하나라, 상대역 판에서 대사가 그대로인 줄은 성별이 문장에 드러나는 언어(es·fr·hi 등)에서 옛 상대의 성별로 보일 수 있다.
- **남은 것**: 빌드(사용자 「빌드」 때) — 그 전 앱에서는 새 10편이 뱃지 없이 원래 주제 줄에 보인다. 음성·그림 없음.

## ★ 12-25 번역 정지 풀림 — ms 는 남은 번역 없음(필수 회화는 검수 전이라 보류)
- 앱 안의 화면 문구·뜻풀이는 남은 것 없음(빈 칸은 한글 독음·내부 꼬리표 「가림:욕설·선정」·한 글자 낱말 「시」「독」뿐).
- 필수 회화 10편 281줄(`data/i18n/tv/src.json`)은 **검수 전 밑글이라 번역 보류**(uk 12-25 덧붙임 2 ③). 제미나이(또는 원어민) 검수가 끝나면 번역: Opus 5.6 으로만 — 이 세션 Agent `opus` 는 5.5 로 뜬다 → NOTICES 12-25 덧붙임의 `claude -p --model claude-opus-5-6` 방법(결과 `modelUsage` 확인). 출력 `data/i18n/tv/out/<코드>.json`(src 와 같은 차례 목록), 검사 `python3 tools/i18n/check_tv.py <코드>`, 지침 `data/i18n/TRANSLATE_CONTENT_BRIEF.md`. 뱃지 두 문구는 vi 묶음 것.

## ★ 12-21 필수 회화 10편 원고 + 아티팩트 (uk 전달, 사용자 지시)
- `data/newdlg/TV/tv_01~10.json` 새로 씀(Fable 하위 에이전트, 초안 148줄). 말레이어앱에는 필수 회화가 없어 10편 모두 새로: 숫자·시간·요일·돈·큰 숫자 + 호칭·나와 너(kami/kita)·세는 말·때를 나타내는 말·부정. 편별 까닭·의심 줄은 `data/newdlg/TV/NOTES.md`.
- 아티팩트 「말레이어 필수 회화」 https://claude.ai/artifact/Eo4SnKzVrduUu1mJfJVXEG — `python3 tools/tv_artifact.py <폴더>` 로 다시 만들어 같은 주소에 올린다.
- **안 한 것(사용자가 말할 때까지)**: 서버 원고 올림·`series` 태그를 읽는 앱 코드(본보기 ko 68c3d3e)·빌드·20개 언어 번역·음성·그림 요청. 제미나이 검수 못 함(말레이어 크롬 창 없음). 앱에는 아직 안 들어감(`assets/` 에 넣지 않음).
- 그 밖의 바뀐 규칙: 하위 에이전트는 전부 Fable(12-21) · 시뮬레이터는 M4 에서만(`~/bin/sim-m4`) · 빌드는 사용자가 말할 때 한 번에.

## ★ 12-13 외부 앱 리뷰 수정 + L0 동네 지도 → 최종 빌드 0.1.0+13 (27993df)
- 설치 https://apps.talkverse.uk/osLT2/1403 · PC 백업 `D:\OneDrive\app project\Malay Universe\`(latest·0.1.0-13). +12(d27b5f8, …/1399)는 새 번역 틀 7개가 "t" 칸에 들어가 빠졌던 판 — +13 에서 "s" 로 옮김(`trf` 에 글자 그대로 넣은 틀은 뽑기에서 "s" 로 나온다). 지도 장소 이름은 `UiLang.trUi`(화면 문구 우선, 뜻풀이 「school」에 안 덮임), 결제창 「언어감각 S6」 → 「6단계」. 지도 그림은 uk 12-13 「다시 내려받아」 때 서버 것과 같은 파일(SHA-1 일치) 확인.
- 확인 컷(TV-Duo) `~/talkverse/READY/shots/ms/review_1213/` — L0 지도 한·영, 결제창 X·무료 범위·해지 안내. Flutter 3.50 에서는 `flutter drive` 가 앱 print 를 안 넘겨 `tools/pane_shots.py` 가 못 찍음 → `flutter test <파일> -d <UDID>` 출력에서 SHOT: 을 잡아야 한다(옛 iPhone Duo UDID F31F… 는 없어짐, 지금은 TV-Duo 500B59CE…, 꺼져 있으면 boot 후 shutdown). 지시 = `RELAY_from_uk_20261213.md`(high·mid 만).
- **고친 것**: 구매 try/catch·복원 20초 제한·기한 지난 구독은 복원으로 안 셈·영수증 400 만 버림 / 결제창 X·해지 「설정 →」·환불 「스토어 정책」·가격 없는 상품과 빈 묶음 제목·구매 단추 숨김·무료 범위 화면 이름으로 / `usage_log.dart` 공용판 복사(로그인 때만)·로그아웃·탈퇴 때 `UsageLog.clear()` / 로그인 마무리·탈퇴 15초 제한·탈퇴 창에 구독 따로 해지 / 듀오: `core/platform.dart` `avoidDisplayFeatures`(좌우 시스템 여백 + 경첩, embed.dart builder 한 곳) / 시작 그림 목록 10초 제한·오류 잡음 / 뒤로 가면 소리 멈춤 / 연속 학습 칩 실제 값 / 퀴즈 두 곳 뒤로 가기 확인(`widgets/quit_guard.dart`) / REQUEST_INSTALL_PACKAGES 제거(tools:node=remove)·FileProvider·자체 업데이트 코드 삭제 / Gradle 9.3.1·AGP 9.1.1·Kotlin 2.4.0(Flutter 3.50.1) / key.properties 없으면 릴리스 빌드 멈춤 / DB 이름 `malay_universe`(옛 `indo_universe.sqlite` 단독 앱에서 옮김) / 로그인 주소 `talkverse.ms://auth`(서버 clients ms 에 이미 등록) / 자막 칩 Melayu / 원고 받기는 `files/<경로>@<해시>` 로(도중에 꺼져도 섞이지 않음) / 진행 탭 = 통과한 회화·단계별 막대, 복습 카드 = 통과한 회화 문장 + 평가 저장 / 스토어 문서 4개 말레이어로(상품 lang_ms_*, 숫자 자리는 [N]).
- **L0 동네 지도**: 문장 200 → 상황 묶음 17(`assets/data/sentences/id_l0_bundles.json`, 묶음 표는 인도네시아어앱 것과 같은 sid — 뜻이 1줄 빼고 같음), 장소 10(`assets/data/map_places.json`, ko ix·iy 그대로, 편의점 → 구멍가게), 그림 `assets/images/map/l0_town.jpg` = 서버 art/map/ms(12-13 열어 봄: 깃발·종교 건물·글자 없음). 좁은 화면은 최소 폭 560 으로 옆으로 밀기(핀 44pt·겹침 없음 테스트). 옛 일차 기록은 묶음 기록으로 옮김. L0 한글 독음은 한국어 화면에서만. 새 문구 46개 × 20개 언어.
- **해당 없음 2**: 종합 이용권 저장 칸 덮어씀(ms 는 합쳐 씀) · 마이크·음성 인식 선언(ms 는 마이크를 안 씀).
- **남김 9**: ① 아이콘이 인도네시아어앱과 같음(새 그림) ② 구독 기한 기기 계산(서버 확인 필요) ③ 안드로이드 구독 바꾸기 값(Play 기본 요금제 구성 뒤) ④ 이메일 로그인 모두에게 보임(사용자 11-02 지시) ⑤ 내려받기 자동 시작·「나중에」 뒤에서 계속(사용자 11-04 지시) ⑥ PrivacyInfo.xcprivacy(iOS 회차) ⑦ 서명 키가 debug 키·꺼 둔 워크플로에 debug 키 설정(키를 바꾸면 재설치 — 사용자 결정, 워크플로 삭제는 자동 검사가 막음) ⑧ 앱이 여는 `talkverse.uk/talkverse/ms/privacy/` 페이지가 사이트에 없음(uk) ⑨ 서버 올리기(L0 묶음·장소·이용 기록 목록 l0/day1~17)는 「배포해」 뒤.

## ★ 최종(12-10) — uk 화면 통과(2차, +9), 세션 닫아도 됨
- **12-10 저녁 영어 화면 네 곳(uk EN_SCREEN_CHECK) → 빌드 0.1.0+11** https://apps.talkverse.uk/osLT2/1325 (PC 백업은 PC 이전 중이라 미룸): 언어감각 묶음·회차 제목·💡·각주·화자 `tr()`, 영상 아래 「영상 자막은 한국어예요」(한국어 화면 빼고, 영상 자막을 바꿀지는 사용자 결정), 접사 예시 뜻·어근 뜻(≈ 붙은 줄) `trWord`, 모음 그림의 한국어 점·범례는 한국어 화면에서만(축 글자는 번역). 한글 자동 찾기 테스트 `integration_test/en_check_test.dart` — 11컷 한글 0, 컷 `READY/shots/ms/en_check/`. 글자 설명 본문 속 「Korean vowel [i]」 같은 한국어 비교 내용은 손대지 않음(uk 지침).
- **최종 빌드 0.1.0+10** https://apps.talkverse.uk/osLT2/1256 (f0df205, PC `D:\OneDrive\app project\Malay Universe\` 백업) — +9 에 회화 한국어 뜻 줄 이름을 꼬리표와 같게(한국어 화면 알렉스, `LearnerPrefs.fill(ko: true)` → `tagName`).
- 번역 누락 마지막 확인(12-10): 화면 문구 852개 × 20개 언어 — 빈 것은 한글 독음·낱글자 키(일부러 비움, 한국어 화면에서만 보임)뿐, 문장·틀 빠짐 0. 뜻풀이(회화·낱말·문법·언어감각) 7,141항목 × 20 = 각 7,140(숨김 낱말 표시 1줄만 빈 값). 커리큘럼 단계 설명도 뽑기에 들어감.
- 화면 컷 3차 49장 + 모음판 `~/talkverse/READY/shots/ms/`(uk 리뷰 `REVIEW.md`). 못 찍은 것: 첫 실행 내려받기 화면(uk: 못 찍어도 됨).
- **남은 일(사용자 결정 대기)**: ① 서버 자리 — 뜻풀이 묶음·원고 올리기(`pack_content.py --upload`, `script_publish.py --publish`)는 사용자 「배포해」/「올려」를 새로 받은 뒤(12-08 「올려」는 한 번 것) ② iOS/TestFlight 는 사용자가 App Store Connect 에 앱 레코드(번들 ID `com.talkverse.malayUniverse`)를 만든 뒤 ③ 원어민 검토 148줄 의심·「알파벳과 발음」 예시 검토·`assets/curriculum_id.json` 등 id 이름 파일 정리·`data/dialogue_new/` 정리는 지시 없음 ④ 복습 카드가 옛 40턴 이야기(L1 「Story」) 문장을 씀 — 숨길지 uk·사용자 판단.

## 지금 상태(12-08 오후) — 다음 세션은 여기부터
- **12-10 빌드 0.1.0+9** https://apps.talkverse.uk/osLT2/1255 (162ff43) — 3차 확인 컷 49장(READY/shots/ms)에서 리뷰 1차 10건 확인. 커리큘럼 단계 설명·3·4단계 제목 20개 언어(be8478b, `extract_ui.py` 가 assets/curriculum_*.json 도 읽음), 「1 episode」 단수.
- **12-10 빌드 0.1.0+8** https://apps.talkverse.uk/osLT2/1229 (39bd4f5) — 사용자 「번역작업안한거 있으면 마저 해」: 화면 문구 빈칸 101개(인도네시아어 화면 53·15개 언어 1~6개, 한글 독음 키는 일부러 비움)·뜻풀이 es 1줄(fca2593), 홈 「1 days」 → 1 day(d326fcc). uk 화면 리뷰 1차(READY/shots/ms/REVIEW.md) 10건: 한글 독음(알파벳 칸·발음 시트 「한글 표기」·예시 독음·완성 글자만의 「비슷한 소리」)은 한국어 화면에서만, 언어감각 단계·회차 제목 `tr()`·회차 꼬리표 줄바꿈 안 함, 앱 버전 = PackageInfo 「0.1.0 · 빌드 N」, 복습 카드 머리 = 단계 이름(번호 뺌), 한국어 화면 기본 이름 알렉스·스텔라(`LearnerPrefs.tagName`), 앱 소개 「모든 언어」, 어근 탭 「N단계」, 접사 예문 bahasa Melayu. NOTICES 12-10 00:55 ①(화면 언어 바꾸면 내려받기 화면이 다시 나옴)도 `SyncScreen.passed` 로 고침. 확인 컷(39·40·35c·31 en, 07·06·12·26·20·21·24 ko)은 찍기 줄에.
- **12-08 밤 빌드 0.1.0+7** https://apps.talkverse.uk/osLT2/1145 (db88fa2) — uk 지시로 이용권 창 실패 안내에 「다시 시도」 단추(`Purchase.reloadProducts()`, 닫기 옆, 20개 언어 번역). 2차 컷은 이 코드로 찍힌다(줄 대기, 배경 작업) — 찍히면 `tools/shot_sheets.py` 로 모음판을 다시 만들고 READY/shots/ms README 를 2차로 고친 뒤 uk 에 알린다.
- **12-08 밤 빌드 0.1.0+6** https://apps.talkverse.uk/osLT2/1144 (bc93646) — uk 판단대로 옛 40턴 이야기 편(ep1·ep2)을 회화 홈 「오늘의 컷」·목록에서 숨김(`kShowLegacyStories=false`, lib/services/dialogue_service.dart — 자료는 그대로), 화면 문구에 섞인 말레이어(메뉴 밑글 Percakapan·Kata dasar·Frekuensi·Flashcard, 제목 「접사 · Afiks」「회화 · Percakapan」「어근 · Kata Dasar」, 프로필 「Hari 1 · 입문」) 뺌. 컷 모음판 도구 `tools/shot_sheets.py`(Pillow 필요 — 세션 scratchpad venv 로 돌림). 공지 확인: 절벽 단어 뜻 2,000줄 영어 번역 빠짐 0·한글 남음 0 / 한국어 뜻이 같은 낱말 66묶음 134낱말은 모두 비슷한말(뜻이 다른 낱말이 섞인 것 0, 「~처럼」 seperti·bagai 의 영어에 (seperti) 가 붙은 1줄만 어색) / 이용권 창은 상품을 못 불러오면 「스토어에 연결하지 못했어요 …」+ 닫기가 뜸(다시 시도 단추는 없음) / 뜻풀이 받기 뒤 홈 다시 그리기(mn 버그)는 서버에 ms 뜻풀이 묶음이 없어 지금은 안 일어남 — 서버에 묶음을 올리게 되면 그때 확인.
- **12-08 밤 화면 찍기 1차 + 빌드 0.1.0+5** https://apps.talkverse.uk/osLT2/1142 . 시뮬레이터로 46컷(`~/talkverse/READY/shots/ms/`, 표는 그 폴더 README), 도구 `python3 tools/pane_shots.py <UDID> <폴더> integration_test/review_shots_test.dart`. 컷에서 찾아 고친 것: 홈 인사 Halo → Helo·「한국 학습자」 뺌, 영어 화면 회화 머리 「7턴」, 해지 안내 앱 이름 번역, 프로필 배지 ID → MS, 복습 카드 편 번호 뺌(+4, e777bf1), 회화 홈 단계 머리 R0 → L0(+5, 1be65f0). 공통 확인표 `~/talkverse/READY/_common_fixes.md` 에 ms 줄 채움. **2차 컷은 줄 대기 중**(+5 코드, 요일 낱말 컷 포함) — 끝나면 READY/shots/ms 에 덮어쓰고 README 를 2차로 고친 뒤 uk 에 알린다. 못 잡은 것: 첫 실행 내려받기 화면 컷. 남은 눈에 띈 것: 「1 days」 단수, 회화 홈 「오늘의 컷」이 옛 40턴 이야기 편.
- **12-08 밤 사용자 「올려」 → 서버 원고 기준표 올림 + 빌드 0.1.0+3** https://apps.talkverse.uk/osLT2/1113 . `script_publish.py --init` 으로 `assets/data/script_rev.json` 을 말레이어 rev 1(파일 244)로 새로 찍고 `script/ms/index.json` 올림 — 서버 확인 ms rev 1 · 인도네시아어 rev 15 그대로. 서버에는 index 만 있고 원고 파일은 없다(앱은 서버 rev 가 앱 안 rev 보다 클 때만 받으므로 지금은 받지 않음). **다음에 원고를 고치면 `script_publish.py --publish`(바뀐 파일만 올리고 rev+1)** — 이 「올려」는 이번 한 번 것이라 다음 올림은 다시 허락을 받는다. 위 「남음 — 서버 원고 기준표」 항목은 끝.
- **12-08 밤 사용자 「회화를 덜썼네… 인도네시아거를 수정해서 쓰라고 했잖아… 다하고 uk에 알려줘」** — 확인: 회화 201편 모두 말레이어로 바뀌어 있음(인도네시아어와 한 줄도 안 다른 편 0, 턴 수 같음, 인도네시아어 쪽은 12-03 뒤로 새 편 없음). 현황표에 「쓰는 중」으로 보인 까닭은 완료 기록이 빠져서였다 — `~/talkverse/CONV_DONE.tsv`(ms 201)·`BUILD_DONE.tsv`(빌드 2)·`MENU_DONE.tsv` 에 줄을 넣고, 빌드 줄을 잘못 넣었던 `TR_DONE.tsv` 를 바로잡음. **빌드할 때마다 BUILD_DONE.tsv 에 줄을 넣는다(TR_DONE 아님).** 작업용 `data/dialogue_new/` 는 인도네시아어 원본 그대로(앱에는 안 들어감).
- **12-08 밤 사용자 「번역작업 시작」 → 빌드 0.1.0+2 올림** https://apps.talkverse.uk/osLT2/1079 (PC 백업 함). 들어간 것: 낱말 뜻 덮임 72개·앞 기호 문장·탭 이름 번역·이용권 「매월/매년」 문구·내려받기 문구 「그림을 내려받는 중」·성과 카드 넘침·올림 도구 경로. 번역(Sonnet 2개): 모양 어긋난 뜻풀이 65줄 다시 옮김 + 새 화면 문구 3개 × 20개 언어 — 검사 `python3 tools/i18n/suspect_rows.py` 0줄(다시 생기면 이 도구가 `data/i18n/redo/` 를 내고, 번역 뒤 `merge`, 지침 `data/i18n/REDO_BRIEF.md`). 원문에 남은 인도네시아어 인사(siang/sore) 1줄도 고침.
- 아직 남음: 서버 원고 기준표(`script_publish.py --init`, 사용자 허락 대기 — 빌드 +2 도 묶음 자료로만 돈다) · 화면 찍기(줄 대기).
- **12-08 밤 제미나이 검수 안 함**(uk 가 전한 사용자 지시 「말레이어 제미나이 검수 필요없음」). 표본 1편을 보내려다 모드가 「자동」이라 도구가 보내기 전에 멈췄고(보낸 것 0), 터널은 닫음. 준비한 틀·도구는 저장소에 그대로 둠. 남은 것은 화면 찍기·리뷰.
- **12-08 20:45 uk 공지(사용자 「회화도 덜끝났지 빨리해」「제미나이 검수까지」, kk·ms·lo·fil·km)** — 말레이어는: ① 남은 회화 없음(201편 = 인도네시아어 앱과 같은 수, 전부 바꿈. 새로 쓰는 것은 사용자 12-08 「그대로 복사하고 리뷰식으로」와 어긋나 하지 않음) ② 제미나이 검수 0/201 — 준비 끝: 틀 `tools/prompts/review_gemini_ms.md`, `python3 tools/gemini_prompts_ms.py` → `data/review/gemini_prompts/`(저장소 밖), 보내기 `GEMINI_CDP_PORT=<포트> /usr/bin/python3 tools/gemini_batch.py data/review/gemini_prompts/list.tsv -j 1 --gap 60`. **말레이어에 배정된 크롬 포트·로그인된 프로필이 없어 못 보냄**(쿠키 복사 금지) — uk 에 물어 둠. 201편 × 약 3분 ≈ 10시간, 한 번에 한 세션만. 처음 1편은 표본으로 사용자에게 보인 뒤 나머지. ③ 새로 쓴 편이 없어 새 번역 없음 — 이 창 사용자 「번역작업은 하지 말것」은 그대로 지킴.
- **12-08 저녁 — 첫 빌드 뒤에 고친 것(빌드 0.1.0+1 에는 없음, 다음 빌드에 들어감)**: ① 올림 도구 `tools/script_publish.py`·`scene_upload.py`·`tts/pack.py` 가 인도네시아어 서버 경로를 가리키던 것을 ms 로(uk 경고). ② 영어 등 화면에서 낱말 뜻 72개가 화면 문구 번역에 덮이던 것(「저」= Low, 「금」= Fri) — 번역 묶음 "c" 칸 + `UiLang.trWord()`(절벽 단어·낱말 카드·어근·낱말 분석). ③ 앞에 그림 글자가 붙은 문장도 옮김(`UiLang.tr`). ④ 한국어 원문에 남은 인도네시아어 철자 5줄(karena·kabar·berbeda·halo·gimana)과 그 줄의 번역 97줄 철자.
- **남음 — 서버 원고 기준표**: `assets/data/script_rev.json` 이 아직 인도네시아어 것(rev 13, 인도네시아어 파일 지문)이다. `script_publish.py --init`(기준표를 지우고 rev 1 로 새로 찍어 `script/ms/index.json` 올림)을 돌리려다 자동 권한 검사에서 거부됨 — **사용자 허락 뒤에** 돌린다. 그 전 빌드는 서버 원고를 받지 않고 묶음 자료로만 돈다. 올린 뒤 ms index 200 · 인도네시아어 index rev(12-08 기준 15) 그대로인지 확인해 uk 에 알림.
- **남음 — 번역 모양 검사(고치지 않음, 사용자 「번역작업은 하지 말것」)**: 「낱말 = 뜻」 줄이 문장으로 바뀐 의심 약 50줄·짝 수 다른 의심 약 148줄(대부분 띄어쓰기 차이로 보이는 오탐, 확실한 것 예: en 「balik kampung = 귀성」). 12-14 번역 때 본다.
- 공통 지적 확인: 이용권 시트 네 가지(해지 경로·복원·결제 안내·약관 링크) 있음 · 첫 실행 순서(내려받기 → 언어 → 홈) 맞음 · 내려받기 화면 「그림 준비 중」→「그림을 내려받는 중」은 새 문구 번역이 필요해 12-14 로.
- 화면 찍기: 1차 끝(위), 2차는 줄 대기.
- **12-08 17:2x 사용자 「빌드 재개」 — 첫 빌드 올림.** 단독 APK 0.1.0+1(71.8MB), Zealot 앱 이름 **「Malay Universe」**(고정) https://apps.talkverse.uk/osLT2/1049 , PC 백업 `D:\OneDrive\app project\Malay Universe\`(latest + 판별). 서명 = 언어앱 공용 키(인도네시아어앱과 같은 `android/key.properties`·`android/app/signing-key.jks` 를 복사, 저장소에는 안 올라감 — Doppler `SIGNKEY_TALKVERSE_TR_ANDROID_APP_SIGNING_KEY_JKS`·`SIGNKEY_TALKVERSE_VI_ANDROID_KEY_PROPERTIES`). 빌드는 M6 에서 `flutter build apk --release` → `~/bin/zealot-upload <apk> "Malay Universe" -c "…"` → PC scp. **빌드할 때마다 `pubspec.yaml` 빌드 번호를 올린다.** GitHub Actions 「Release APK」 는 꺼 둔 그대로(저장소에 서명 시크릿이 없음 — 켜려면 시크릿부터). `flutter test` 80개 통과.
- **사용자 12-08 「번역작업은 하지 말것」** — 번역은 새로 시작하지 않는다(뜻풀이 20/20 은 끝나 있음).
- **12-08 uk 전달(사용자 지시)**: 보류 다섯 언어(kk·ms·lo·fil·km)의 번역 작업은 12-14(월)에 — 그 전에는 번역을 새로 시작하지 않는다(뜻풀이 20/20 은 끝나 있어 그대로). 12-14 에 uk 가 알린다. 빌드는 「아직빌드마」 그대로.
- **말레이어로 바꾸기 끝난 것**: 회화 201편(2,135턴) · 옛 이야기 L1 80턴 · L0 문장 200 · 언어감각 100문장 · 어근 core 178·회화 어근 193 · 접사 · 외래어 규칙(퀴즈 틀린 보기 -ti·-syen·z 추가) · 화면 글자 · 기본 목소리 ms-MY · 상품 ID lang_ms_*. 독음(rd)·낱말 칩(lemmas) 다시 만듦. 검사기 결과는 인도네시아어 원본과 같음(126편 — 원본의 반전 표시 누락).
- **검토 페이지** https://claude.ai/artifact/CqRuV6JSiAciUPtvxpmBqY (slug 5fd7930c-9db8-49cb-b462-9962fedc1b57) — 고친 곳 4,093 · 확인할 것 148. 다시 만들기 `python3 tools/review/ms_convert_review.py <폴더>` → 그 폴더 index.html(스크래치에 있던 틀 — 없으면 새로) + data.json 을 publish_files.
- **절벽구간(말레이어)**: 끝 순위 86·111·363·856·1,037·1,299(id 는 99·128·390·875·1,062·1,330) — `data/freq/cliff_ms.json`. 앱의 「절벽 단어」 화면은 아직 인도네시아어 표(`assets/data/freq/lang_id_cliff2000.csv`) — 말레이어 표로 바꾸는 것은 사용자 결정 전. 사전 밖 낱말 1,038개 분류(`ms_reviewed.json`·`ms_roots_extra.txt`).
- **12-08 사용자 「1. 응 2. 응」**: ① 절벽 단어 화면을 말레이어 표로 — 끝. `assets/data/freq/lang_ms_cliff2000.csv` 1,922어(+가림 78), 구간 55·60·70·80% = 87·112·186·345위, 뜻풀이는 Sonnet 이 말레이어 뜻으로 고침(234개 고침·457개 채움). 회화 낱말 `conv_words_ms.json`(tools/freq/build_conv_words_ms.py). 앱 소개 숫자도 바꿈. 화면 언어 목록 ms→id 끝(`tr/id.json` = uk 공용 표).
  ② **뜻풀이 20개 언어 번역 끝(12-08)** — 언어마다 7,141항목(숨김 낱말 표시 1줄만 빈 값), 묶음 `assets/data/i18n_content/<코드>.json` 20개. 도구 `tools/i18n/ms_tr.py prep|merge|status`(한국어 뜻을 고치면 extract_content.py → prep → `data/i18n/todo/<코드>/` 에 바뀐 줄만 나옴 → Sonnet 이 `fill/` 에 → merge → pack_content.py). 화면 문구 todo(`_ui.json`)에 남는 110여 개는 한글 독음이라 일부러 빈 값. **빌드는 안 함(「아직빌드마」) — 풀리면 단독 빌드 → Zealot → `~/talkverse/TR_DONE.tsv` 한 줄, uk 에 알려 서버 자리 받기, 화면 찍기(`READY/shots/ms/`).**
- **남은 것**: 알파벳과 발음 예시 낱말 · 앱 소개 숫자 · `assets/curriculum_id.json`(lang 칸) · 서버 자리(uk) · 그림·음성 · 원어민 검수.
- 심사 점검표 `~/talkverse/READY/ms.md`(12-08 uk 공지 ②) — **uk 판정 「보류」**(빌드 금지 중이라 통합 앱에 넣지 않음). 빌드가 풀리면 uk 에 알린다 → uk 가 서버 자리(art/ms·script/ms·curriculum/ms)를 만든다.
- **방향 바뀜(12-08 사용자 「말레이어앱은 인도시네아 앱을 그대로 복사하고 리뷰식으로 말레이어로 바꿔줘」)**: 새로 쓰지 않고 인도네시아어 자료를 한 줄씩 검토해 말레이어로 바꾼다. 지침 `data/review/ms_convert/GUIDE.md`(말씨·같은 꼴 다른 뜻·낱말·철자·인물/지명/음식 대응표), 편마다 바꾼 기록 `data/review/ms_convert/log/<편>.json`(before/after/why/doubt). 회화 201편 → 시험 6편(`batches/pilot.txt`) 뒤 b1~b8(25편씩, Sonnet 하위 에이전트 동시 2개).
- 칸 이름: 턴의 목표어 문장 칸은 코드 때문에 `id` 그대로(내용은 말레이어), 편 파일 맨 위 `"lang": "ms"`. `rd`·`lemmas` 는 바꾼 뒤 도구로 다시 만든다.
- 인물: Ayu→Aisyah · Dimas→Hafiz · Nadia 그대로 · Raka→Amir · Bu Sri→Mak Cik Rosnah · Pak Darto→Pak Cik Hamid (사용자가 바꾸라면 GUIDE 표만 고치고 다시 돌림).
- id 의 data/dialogue_new·review·tts·reports·scripts 도 「그대로 복사」에 맞춰 옮겨 옴.
- 빈도표(절벽구간): 말뭉치 `~/corpus/ms/ms_raw.zip`(자막 53k 파일 → 21,245편, 인니어로 보이는 1,086편 뺌, 89M 낱말), `tools/corpus/run_cliff_ms.sh` → `~/corpus/ms/full/`. 구간 끊기 `tools/freq/cliff_report_ms.py`(+`lemma_ms.py`: 사전 밖 말레이어 어근은 `data/freq/ms_roots_extra.txt`, 검수 낱말 `data/freq/ms_reviewed.json` — 아직 없음).
- GitHub `talkverselab/talkverse-ms`(공개) 푸시함. **Actions 「Release APK」 꺼 둠**(사용자 「아직 빌드 마」 — 켤 때 `gh workflow enable "Release APK" -R talkverselab/talkverse-ms`).
- 사용자 「아직빌드마」 → **빌드·Zealot 올리기 금지**(풀어 줄 때까지). 로컬 작업만.
- 로컬 git 저장소 `main` 커밋 18959d9: 인도네시아어앱 `talkverse-id` 73d033a 의 코드 뼈대를 옮김(`git archive`, id 폴더는 읽기만). **GitHub 원격 없음** — 새 저장소 공개/비공개를 사용자에게 아직 못 물음(다른 언어 저장소는 공개).
- 바꾼 것: 앱 이름 Malay Universe / 말레이 유니버스 · Dart 패키지 `malay_universe` · Android `com.talkverse.malay_universe` · iOS `com.talkverse.malayUniverse` · 서버 주소(art·script·curriculum·video·privacy)·이용권·열람 기록 lang = `ms` · 저장 접두 `ms_`.
- 안 옮긴 것: id 의 `data/dialogue_new`·`data/review`·`data/tts`·`data/reports`·`data/scripts`, id HANDOFF·CLAUDE_UPDATES.
- **아직 인도네시아어 그대로인 것**(말레이어로 바꿀 차례): `assets/data/{dialogues,sentences,vocab,freq,roots,grammar,i18n_content,audio_manifest.json,script_rev.json}`, `assets/curriculum_id.json`, `assets/audio`, 파일 이름 `*_id.*`(conv_words_id·curriculum_id·rd_id·usage_catalog_id·free_mark_id·turn_lock_id·lemma_id·build_freq_id), `lib/core/constants.dart` 의 LangVariant(id 기본·ms 변이 — 말레이어 앱에서는 ms 기본으로 뒤집을지 정할 것), 화면 문구 속 「인도네시아어」, README·docs, `data/i18n`(화면 문구 번역 — 화면 언어 목록에서 ms 를 빼고 id 를 넣어야 함), `tools/write_r*_batch*.py`(id 회화 작성 스크립트 — 지울 것).
- 서버 쪽(uk 몫, 아직 안 알림 — 정지 중): `ms` 커리큘럼·art·script 자리, 상품 `lang_ms_*`, 개인정보 페이지 `/talkverse/ms/privacy/`.
- 다음 차례(제안): ① 말레이어 빈도표 → 절벽구간 ② L0 문장 초안 ③ 회화 L1 40 · L2 30 · L3 40 (+L4) ④ assets 를 말레이어 자료로 바꿈.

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
- 12-22 06:23 문법 세션(2060 VoxCPM2, 사용자 「모두 진행해」 12-21): 앱 회화 전편(R0~R4) 첫 음성 — 음성 도구 새로(tools/tts, cfg.py·numread.py, pl 방식), 목소리 data/tts/voices.json — 201/201편 서버에 올림(후처리 2단계), 마지막 QA 나쁨 13조각(가장 나은 판 씀). 작업 폴더 ~/tts_work/ms/run_1221
