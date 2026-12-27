# 말레이어 → 인도네시아어 합치기: 여섯 질문의 답 (2026-12-27)

견준 판: 말레이어 `520f082`, 인도네시아어 `e422751`. 코드와 서버 목록을 읽어서만 견줬다. **그림 파일은 동네 지도 두 장 말고는 열어 보지 않았고**, 4번은 낱말 뜻과 대사 글을 견준 결과다. 합친 코드로 시험해 본 것은 없다.

## 먼저 볼 것 — 그냥 합치면 깨지는 여섯 가지

1. **그림 자동 고르기**: 말레이어 `art_service` 의 `cutNo`/`sceneFor` 는 대사에 `art` 가 없어도 서버 그림을 찾아 보여 준다. 인도네시아어는 안 맞는 그림을 **일부러 `art` 를 비워** 숨겼다(통째로 23편 = l2 짝수 편 19개·l3_05·l3_31·l3_36·l3_41, 일부 줄만 14편; tv 10편은 그림이 아직 없음). 말레이어 방식을 그대로 넣으면 숨긴 그림이 다시 나온다 → 「일부러 비움」 표시를 따로 두어야 한다.
2. **번역 묶음 꼴이 다르다**: 뜻이 겹치는 낱말을 말레이어는 묶음의 `c` 칸(+`trWord`)에, 인도네시아어는 `낱말|뜻` 열쇠(+`glossTr`)에 둔다. 깔린 앱이 서버 묶음을 읽으므로 새 코드는 둘 다 읽고, 서버 묶음은 언어마다 지금 꼴을 유지한다.
3. **저장 이름이 다르다**: 그림 「나중에」 = 말레이어 `art_later_v1`(글자) / 인도네시아어 `art_download_later`(참·거짓). 받은 원고 파일 = `@hash` / `.hash`. 데이터베이스 = `malay_universe` / 인도네시아어 쪽 이름. 하나로 바꾸면 깔린 앱의 진도·받은 파일이 안 보일 수 있으니 옛 이름도 읽게 한다.
4. **데이터 파일 이름에 언어가 섞여 있다**: 말레이어에도 `assets/curriculum_id.json`, `sentences/id_l0_*.json`, `variants/id_ms_diff.json` 이 `id` 이름 그대로 있고 속은 말레이어다. 한 폴더에 모으면 덮어쓴다 → 언어별 폴더로.
5. **통합 앱**(`talkverse-app`)이 `indo_universe`·`malay_universe` 를 따로 끌어 쓴다(`languages.dart`, 에셋 앞이름 `packages/<이름>/`). 한 앱 안에서 **두 언어가 동시에** 돌므로 언어를 전역 변수 하나나 빌드 옵션만으로 가르면 안 된다.
6. **옛 평생 상품**: 인도네시아어 `purchase` 의 `_legacy` 목록을 말레이어에 넣지 말 것(말레이어는 빈 목록).

## 1. 말레이어 쪽이 나은 것

| 곳 | 무엇이 나은가 |
|---|---|
| `progress_screen` | 통과한 회화를 실제로 세어 단계별 막대로 보여 준다. 인도네시아어는 늘 0이던 숫자를 뺐다 |
| `flashcard_screen` | 지금 회화로 카드를 만든다(통과한 편 → 마지막 연 편 → 첫 무료 편). 채점을 `flash_grades_v1` 에 저장하고 다시·어려움을 먼저 낸다. 인도네시아어는 옛 L1 대사를 무작위로 쓰고 채점이 안 남는다 |
| `widgets/quit_guard.dart` | 퀴즈·시험 도중 나가면 한 번 묻는다(`loanword_quiz_screen`·`curriculum_screen`) |
| `widgets/art_download_tile.dart` | 설정 안에서 그림 받기 진행·멈춤이 바로 보인다 |
| `main_screen` | 연속 학습일이 실제 값(인도네시아어는 1로 고정) |
| `ui_lang` | 「💡 메모」를 통째로 먼저 찾기(`_lead0`), 앞말 떼기(`_lead`), 화면 문구 우선 찾기(`trUi`), 새 언어를 받으면 다시 읽기, 이름 든 문장은 화면 문구 → 고른 언어 → 영어 차례 |
| `art_service` | 컷을 대사 전체에 고르게 나누고 빠진 컷은 가까운 컷으로. 단 위 1번 주의 |
| `l0_map` | 그림 3:2 비율 유지, 좁은 화면은 가로로 밀기, 핀 겹침 처리(인도네시아어는 그림을 세로로 늘인다) |
| `embed`·`main` | 준비 전에 시작 화면을 먼저 그림, `startupDone`, 그림 기다림 10초, 앱이 뒤로 가면 소리 멈춤 |
| `purchase` | 끝난 구독이 복원으로 되살아나지 않음, `isLangSub`, `withoutReplaced`, `reloadProducts` |
| `paywall`·`usage` | 무료 범위 안내, 환불 문구가 스토어 정책 기준(인도네시아어 `refundLine` 에는 「{0}% 이상 열람」이 남아 있음) |
| `seed_loader` | 원고가 바뀌면 옛 L1 줄을 다시 채우며 진도를 (단계·편·줄 번호)로 다시 붙임. 인도네시아어는 비었을 때만 채움 |
| `affix_util`·`WordAnalysisSheet` | ter-+r(terasa→rasa), 한 글자 낱말에서 멈추지 않음, 올림말이면 쪼개지 않고 그 뜻을 보여 줌 |
| 그 밖 | `achievement_desk` 카드 높이가 줄 수에 맞음 · `letter_sound_sheet` 비교 설명이 한국어 아닌 화면에서도 맞음 · 필수 회화 `EssentialBadge` · 옛 이야기 숨김(`kShowLegacyStories=false`) · 안드로이드 `REQUEST_INSTALL_PACKAGES` 권한 뺌 |
| `tools/script_publish.py` | `--check`(서버 파일 전부 대조)·`--fill`(빠진 파일만 채움) |
| `tools/i18n/check_tv.py`·`check_fill.py`, `tools/tts/cfg.py`·`numread.py` | 번역 검사, 음성 도구의 언어값 분리, 숫자 읽기. `tts/pack.py` 는 wrangler 판 고정과 재시도 대기가 있음 |

## 2. 인도네시아어 쪽이 나은 것

| 곳 | 무엇이 나은가 |
|---|---|
| `dialogue_screen` 외 | 서버 원고가 늦게 와도 열린 화면이 다시 그려짐(`DialogueService.revision`; `curriculum_service`·`achievement_desk` 도). 필수 회화를 맨 위 한 줄로. 한글 독음은 한국어 화면에서만 |
| 낱말 누르기 | 칩의 어근을 분석 창에 넘김(`WordAnalysisSheet.show(lemmas:)`, `AffixUtil.parse(root:)`), 기능어는 통째로 |
| `sync_screen`·`content_sync` | 화면을 닫으면 멈춤, 90초 무응답 처리, 설정에서도 같은 화면, 남녀 두 음성으로 판 번호 계산, 순위로 그림을 잇지 않음(`_byRank` 제거), 시험용 고리 |
| `purchase`·`paywall` | `requery` 중복 막기, 열 때 상품 다시 조회, 복원 30초 |
| `l10n`·`main_screen` | 「1 episodes」 바로잡기, 연속일·탭 이름·판 번호 번역, 홈 메뉴에 전 항목과 긴 글자 줄임 |
| 작은 것 | `LessonVideo` 뒤로 가면 멈춤 · `sense_course`·`word_freq` 글자 넘침 수정 · 칩 글자 18자 · 계정 삭제 안내 문단 · 모음표 이름표 |
| `tools/ios_release.sh` | `EXPORT SUCCEEDED` 가 있어야 성공으로 봄, `--no-pc` |
| `analysis_options` | 빌드 폴더 제외(아직 커밋 안 된 변경) |

**양쪽을 섞어야 하는 것**: `ui_lang`(찾는 차례는 말레이어 + 두 묶음 꼴), `purchase`(복원 판단은 말레이어 + 다시 조회는 인도네시아어), `sync_screen`(인도네시아어 + 말레이어 설정 칸), `dialogue_screen`(인도네시아어 + `EssentialBadge`), 낱말 분석(인도네시아어의 어근 넘김 + 말레이어의 올림말 먼저).

## 3. 하나로 합치면 안 되는 값

| 값 | 말레이어 | 인도네시아어 |
|---|---|---|
| 언어 코드(`Entitlement`·`Usage`·`Purchase.lang`, clientId) | `ms` | `id` |
| 앱 이름 | 말레이어유니버스 / Malay Universe | 지금 값 그대로 |
| 안드로이드 ID | `com.talkverse.malay_universe` | `com.talkverse.indo_universe` |
| 아이폰 ID | `com.talkverse.malayUniverse` | 지금 값 그대로 |
| 로그인 주소 | `talkverse.ms://auth` | `talkverse.id://auth` |
| 저장 앞이름·폴더 | `ms_`, `Application Support/ms` | `id_`, 지금 값 |
| 1개월(정가) | `lang_ms_1m` 3,900(5,500) | `lang_id_1m` 3,900(5,500) |
| 3개월 | `lang_ms_3m` 9,000(12,900) | `lang_id_3m` 9,000(12,900) |
| 1년 | `lang_ms_1y` 19,900(28,500) | `lang_id_1y` 19,900(28,500) |
| **평생** | `lang_ms_life` **49,000(69,900)** | **65,000(92,900)** |
| 기기 음성 | `ms-MY` | `id-ID` |
| 개인정보 주소 | `talkverse.uk/talkverse/ms/privacy/` | `/id/` |
| 화면 언어 목록 | 자기 대신 `id` 가 있음 | 자기 대신 `ms` 가 있음 |
| 절벽 순위 | 87·112·186·345, 카드 1,922위까지, 96.7% | 104·139·249·523, 2,000위, 91.6% |
| `version.json` db | 10 | 9 |

- 이용권: 어느 쪽을 사도 서버가 두 언어를 다 열어 준다(auth 0011, 사용자 결정). 상품 ID 만 따로.
- 언어마다 따로 둘 자료: 회화 211편, 단어표, 어근·접사, 외래어와 퀴즈 규칙(말레이어 -ti·-syen·z), L0 문장·지도 핀(`ix`/`iy`), 감각 강좌, 발음 설명과 한글 독음 규칙(khabar 하바르 / kabar 까바르), 시작 화면 문구·인사(Helo), about 문구, 아이콘, 접사 예문, 번역 묶음.
- 인물 이름과 목소리: Amir(Raka), Hafiz(Dimas), Mak Cik Rosnah(Bu Sri), Pak Cik Hamid(Pak Darto). Ayu·Nadia 는 같다. 말레이어 `dialogue_service` 의 고정 목소리 표에는 아직 인도네시아어 이름이 남아 있다 — 합칠 때 두 언어 이름을 언어별로 넣고, 편 파일의 `genders` 를 함께 확인.
- 상대역을 바꾼 판(`swap`)이 있는 편도 다르다. 말레이어에만: l3_14·l3_23·tv_07·tv_08·tv_10.
- 필수 회화 `tv_01`~`tv_10` 은 **번호만 같고 내용이 전혀 다르다**. 그림·음성을 번호로 같이 쓰면 안 된다.

## 4. 그림

### 낱말 그림 (인도네시아어 1,909개, 말레이어 0개)
말레이어 카드 낱말 1,883개 가운데 철자가 같은 것은 811개다. 나머지 1,072개 중 301개는 한국어 뜻이 같은 그림이 있어 이을 후보다(risau 걱정하다, bilik 방, polis 경찰). **철자가 아니라 뜻으로 잇되 사람이 확인**해야 한다.

**철자는 같지만 뜻이 달라 쓰면 안 되는 것** (말레이어 뜻 ← 그림 뜻)
- 확실히 다름: kereta 자동차←기차 · pusing 돌다←어지러운 · senang 쉽다·편하다←기쁘다 · sulit 기밀의←어렵다 · bilang 세다←말하다 · pekan 읍내←주(週) · gang 패거리←골목 · ban 금지하다←타이어 · pelan 계획·설계도←느린 · lewat 늦다←지나가다 · lahan 천천히←땅 · tewas 지다·패하다←사망하다 · korban 희생·제물←피해자 · upaya 능력·수단←노력 · peringkat 단계←순위 · perdana 수석의←첫 · isu 쟁점←소문 · nak 원하다←얘야 · kang 나중에(입말)←형 · tu 그(것)←저것
- 어긋남이 커서 바꾸는 편이 나음: awal 이르다←처음 · mulai ~부터←시작하다 · saat 순간·초←때 · dasar 정책·기본←기초 · jumlah 합계←수량 · bila·apabila 언제·~할 때←만약 · maksud 뜻←의도 · kaum 민족←무리 · babak 장면·막←라운드 · kendali 조작하다←통제 · nikmat 은혜·즐거움←맛있는 · mohon 신청하다←부탁드립니다 · pesan 당부하다·주문하다←메시지 · sementara 임시의·~하는 동안←잠시 · sebut 말하다←부르다 · lepas ~한 뒤에←풀리다 · tenang 조용하다←차분하다
- 뜻이 일부만 겹쳐 그림을 보고 정할 것: rapat 촘촘하다(그림 회의·촘촘) · kasih 사랑(사랑/주다) · buat 만들다(~을 위해) · lucu 웃기다(귀엽다) · pukul 때리다·~시 · gua 동굴·나(그림은 「나」) · undang 법·초대 · layar 돛·화면 · sidang 회의·재판 · negeri 주(州)·나라 · minggu 주(일요일) · cek 확인·수표 · ahli 회원·전문가 · kisah 이야기·신경 쓰다 · bicara 말하다·재판 · pasal 조항·~에 대해 · aman 평화롭다 · kakak·kak **누나·언니만**(그림 형/누나 — 남자면 안 됨)
- 따로 볼 문화 요소: 돈(uang·루피아 지폐), 경찰·군인 제복, 국기, 집·교통수단, 돼지고기·술.

### 장면 그림 (인도네시아어 892컷 = 200편 + 여자 학습자판 25편, 말레이어 0컷)
말레이어 211편 가운데 그림이 없는 것은 l3_41 과 tv 10편이다. 인도네시아어가 숨긴 편은 말레이어에서도 숨긴다. 아래는 그 밖에 **말레이어 대사가 달라져 그대로 쓰면 안 맞는 편**이다.

- **탈것이 다름**(오토바이 → 택시·승용차): r1_travel_a1, r1_travel_a2(비옷 → 우산), r1_travel_a3(시장·닭 → 식당), r1_travel_a4(헬멧 → 열쇠고리), l3_37, r3_travel_a2
- **이야기·장소가 다름**: r1_friends_a1, r1_friends_a2(둘이 원룸 → 넷이 노래방), r1_love_a3(집 거실 → 쇼핑몰 카페), r1_work_a2, r3_life_a1(와이파이 → 식당 일), r2_work_a1, r4_love_a1, r0_culture_a3, l2_37(사극 장군 → 현대 백만장자), l2_39, l3_03, l3_27(내기 → 점수 맞히기)
- **신체 접촉·예절 때문에 고친 편**: l2_08(손 잡기), l2_12·l3_19(어머니도 계신 집, l3_19 는 밤 → 낮), l2_16(허리 → 손잡이), l2_25, l2_26(집 안 → 베란다), l2_30(포옹 → 꽃), l3_14(둘 → 친구들), l3_23(하이파이브 없음), l3_25(한잔 → 커피·첸돌)
- **음식이 다름**: 박소 → 미 버볼라(l1_12·l1_27·l2_34·l3_13·l3_35·r3_life_a2), 나시 우둑 → 나시 르막(l1_34), 오포르 → 렌당(l2_31·r2_culture_a1), 구득 → 아삼 페다스(l3_05·r3_travel_a2), 나시 파당 → 나시 참푸르(l3_35), 마르타박 → 무르타박(l1_09·l2_26)·아팜 발릭(l3_40)
- **돈**(지폐가 보이면 링깃이어야 함): r0_life_a1, r1_life_a1, r1_life_a5, r2_friends_a2, l3_12, l3_29, l3_30, l3_32, l3_33
- **나라·장소·날**: r0_culture_a2(바틱 금요일 → 목요일, 달력·글자), l2_36(독립기념일 — 국기·장식), r2_culture_a1(기차역), r2_travel_a1(발리 → 랑카위), r2_travel_a2(화산 → 산), l3_01, l1_03
- 모든 편 공통으로 볼 것: 국기, 간판 글자, 루피아, 경찰·교복, 자카르타·발리 건물, 오젝 초록 헬멧, 자동차 번호판, 운전석(두 나라 모두 오른쪽).

동네 지도 `l0_town.jpg` 는 서로 다른 그림이다(말레이어 = 고상 가옥 학교·초록 버스, 인도네시아어 = 붉은 기와·오토바이). 핀 자리도 그림에 맞춘 것이라 **그림과 핀을 한 짝으로** 두 벌 유지.

**제안**: 말레이어 자료에 「빌려 쓸 그림」 목록(낱말 → 인도네시아어 그림 낱말, 편·컷 허용)을 두고, 목록에 있는 것만 인도네시아어 그림을 보여 준다. 목록에 없으면 그림 없음이 틀린 그림보다 낫다.

## 5. 서버 (12-27 읽어서 확인)

| 무엇 | 말레이어 | 인도네시아어 |
|---|---|---|
| 원고 `auth.talkverse.uk/art/script/<언어>/index.json` | rev **15**, 256파일 | rev **40**, 256파일 |
| 낱말 그림 `art/<언어>/manifest` | 0 | 1,909 |
| 장면 그림 `…/scene/manifest` | 0 | 892 |
| 음성 `…/audio/manifest` | 4,274 | 4,810 |
| 영상 `art/video/ms/sense_L1.mp4` | 있음 | — |
| 지도 `art/map/ms/l0_town.jpg` | 있음(앱에도 들어 있음) | 앱에 들어 있음 |
| `talkverse.uk/api/curriculum/<언어>` | rev 0, 빈 목록(앱 안 것을 씀) | rev 3 |

- 창고는 R2 `talkverse-art` 하나, 표는 D1 `talkverse-db` 의 `art_scenes`·`audio_lines`(`lang` 칸으로 가름). 계정·상품은 `auth.talkverse.uk`.
- **원고 길과 rev 는 언어마다 따로 둔다.** 앱은 서버 rev 가 앱 안 번호보다 클 때만 받는다. 합치거나 낮추면 깔린 앱이 새 원고를 못 받는다.
- **깔린 말레이어 빌드 14 는 계속 `ms` 길만 읽는다.** 서버가 `ms` 목록에 인도네시아어 그림을 그대로 넣어 주면 새 코드의 거르는 목록 없이 틀린 그림이 빌드 14 에 바로 나온다. 그러니 코드가 그림 언어를 따로 고르거나, 서버 `ms` 목록에는 확인한 그림만 넣는다.
- 음성은 절대 같이 쓰지 않는다. 음성 도구는 편의 줄을 지우고 다시 넣으므로 `lang` 값을 꼭 확인.
- 뜻풀이를 고치면 `pack_content.py` → `pack_ui.py` → `script_publish.py`(미리 보기) → `--publish` → `--check`. 옛 문구(`ui_legacy.json`)와 옛 뜻(`words1226/old_ko.json`)은 깔린 앱이 쓰니 빼지 않는다.
- 지우기(올리기 미리 보기의 「빠짐」이 1 이상인 것 포함)는 uk 승인.
- 올리기 전 서버 목록 백업: `data/newdlg/server_backup_rev3`~`rev14`(git 에 들어 있음).

## 6. 빌드 설정과 남은 일

| | 말레이어 | 인도네시아어 |
|---|---|---|
| 버전 | `0.1.0+14` (빌드 14 가 올라가 있음 → 다음은 15 이상) | `0.1.0+2` |
| 안드로이드 서명 | 인도네시아어와 같은 키 파일 | 같음 |
| 서명 키가 없을 때 | Release 만 멈추고 디버그 빌드는 됨 | 디버그 빌드도 멈출 수 있음(검사가 조건 없이 걸림) |
| Podfile | `platform :ios, '15.0'` 켜짐, `Podfile.lock` 있음 | 주석 처리 |
| CI Flutter | 3.47.7 | 3.50.1 — M6 에 깔린 판과 맞출 것 |
| `PrivacyInfo.xcprivacy` | 없음 | 없음 |
| Zealot·PC 백업 이름 | 「Malay Universe」 | 따로 |

- 두 앱을 같이 빌드하려면 번들 ID·앱 이름·아이콘·로그인 주소·버전 번호를 앱별로 나눠야 한다(안드로이드 flavor, 아이폰 scheme). 출력 폴더도 나눠야 서로 덮어쓰지 않는다. 빌드는 `READY/build_turn.sh` 차례로.
- `flutter_launcher_icons` 는 아이폰 번들 ID 를 망가뜨리므로 돌리지 않는다.
- 말레이어 서명 키의 Doppler 이름은 따로 없다. 같은 키가 `SIGNKEY_TALKVERSE_TR_ANDROID_APP_SIGNING_KEY_JKS`·`SIGNKEY_TALKVERSE_VI_ANDROID_KEY_PROPERTIES` 에 있다.
- 커밋 안 된 것: 없음.

**기다리던 일**
1. 다음 안드로이드 빌드 — 사용자 지시 뒤. 회화 그림 고르게 나누기, `shortGloss`, 이름 든 문장 차례 등은 코드에만 있고 깔린 앱(14)에는 없다.
2. 아이폰 — App Store Connect 에 앱 레코드가 생긴 뒤.
3. 음성 527줄 다시 녹음과 PC 백업 — PC 가 다시 켜진 뒤.
4. 말레이어 그림이 생기면 `ContentSync.estimate` 를 다시 잰다.
5. 구독 바꾸기 실제 결제 확인.
6. uk 의 힌트 파일 `l4/ms.json` 에 aji·tahi 옛 힌트가 남아 있음(uk 에 알림).
