/// 이 앱의 언어 값 — **인도네시아어앱과 말레이어앱의 `lib` 에서 다른 파일은 이것 하나뿐이다**(2026-12-27).
/// 나머지 `lib` 는 인도네시아어 저장소가 원본이고 `tools/sync_ms.py` 가 말레이어 저장소로 그대로 옮긴다(`test/shared_code_test.dart` 가 지킴).
/// 언어마다 달라지는 것이 생기면 코드에서 `Lang.code` 로 가르지 말고 여기에 값을 하나 더한다.
abstract final class Lang {
  static const code = 'ms';
  static const package = 'malay_universe'; // 통합 앱에서 에셋을 찾는 이름(pubspec name)
  static const packageId = 'com.talkverse.malay_universe';
  static const appName = '말레이어유니버스';
  static const appNameLatin = 'MalayUniverse';

  /// 배우는 말·나라 이름(한국어) — 화면 문구에 끼워 쓴다. 두 앱 모두 받침 없는 이름이라 조사가 같다.
  static const ko = '말레이어';
  static const nation = '말레이시아';
  static const native = 'Bahasa Melayu';
  static const subtitleChip = 'Melayu'; // 재생 화면 자막 단추
  static const badge = 'MS';
  static const hello = 'Helo!';
  static const sampleSentence = 'Saya belajar bahasa Melayu di perpustakaan.'; // 접사 분석 첫 문장

  /// 견줄 말(「ID ↔ MS」 화면).
  static const variantTitle = 'MS ↔ ID';
  static const variantMenu = '말레이어·인니어 차이';
  static const variantLesson = '말레이어 ↔ 인니어';
  static const otherFormMark = '≈'; // 어근 창에서 다른 쪽 꼴 앞에 붙는 표시

  // ── 저장 ──
  static const dbName = 'malay_universe';
  static const String? oldDbName = 'indo_universe'; // 단독 앱의 옛 파일 이름(있으면 처음 한 번 옮긴다)
  static const scriptFileMark = '@'; // 받은 원고 파일 이름과 해시 사이 글자 — 깔린 앱의 파일을 그대로 쓰려고 앱마다 둔다

  // ── 상품 ──
  static const lifetimeKrw = 65000, lifetimeListKrw = 92900;

  /// 옛 평생 상품 ID — 복원·영수증에 오면 `lang_<코드>_life` 로 친다.
  static const legacyProducts = <String, String>{}; // 말레이어앱은 옛 상품이 없다

  // ── 그림 ──
  /// 다른 언어 앱의 그림을 빌려 쓸 때 그 언어 코드(없으면 null). 낱말은 `assets/data/freq/art_borrow.json` 에 적은 것만, 회화 장면은 원고의 `art` 에 적은 것만 나온다.
  static const String? borrowArt = 'id';

  // ── 회화 인물 ──
  /// 고정 인물(data/review/uxui/CHARACTERS.md)과 이름 있는 조연의 목소리 성별. A = 학습자 프로필.
  static const voices = {
    'Ayu': 'female', 'Amir': 'male', 'Mak Cik Rosnah': 'female', 'Pak Cik Hamid': 'male', 'Nadia': 'female', 'Hafiz': 'male', 'Sofea': 'female', 'Prof. Rosnah': 'female',
  };

  /// 한국어 화면에 쓰는 이름.
  static const koNames = {
    'Alex': '알렉스', 'Stella': '스텔라', 'Ayu': '아유', 'Hafiz': '하피즈', 'Nadia': '나디아', 'Amir': '아미르', 'Sofea': '소페아', //
    'Mak Cik Rosnah': '로스나 아주머니', 'Pak Cik Hamid': '하미드 아저씨', 'Prof. Rosnah': '로스나 교수님',
    'Farah': '파라', 'Aisyah': '아이샤', 'Aina': '아이나', 'Faizal': '파이잘', 'Syafiq': '샤피크', 'Hani': '하니', 'Azlan': '아즐란', 'Liyana': '리야나', 'Suraya': '수라야', 'Norliza': '노를리자', 'Suhaila': '수하일라',
    'Mak Cik Zaiton': '자이톤 아주머니', 'Mak Cik Salmah': '살마 아주머니', 'Pak Cik Zainal': '자이날 아저씨', 'Pak Cik Osman': '오스만 아저씨', 'Pak Cik Rahim': '라힘 아저씨',
    'Puan Faridah': '파리다 씨', 'Encik Kamal': '카말 씨',
  };

  // ── 메뉴 아랫줄(배우는 말로) ──
  static const subL0 = 'Ayat harian', subDialogue = 'Perbualan', subSense = 'Rasa bahasa', subWords = 'Kekerapan', subAffix = 'Imbuhan meN-/ber-/-kan', subRoots = 'Kata dasar', subAlphabet = 'Abjad', subLoan = 'Kata pinjaman', subReview = 'Kad imbas';

  // ── 절벽 단어(누적 55/60/70/80% 에 처음 닿는 순위 · L3 은 [wordCap] 에서 끊음) ──
  static const wordCliffs = [87, 112, 186, 345];
  static const wordCap = 1922;
  static const wordCapPct = 96.7;
  static const wordFreqNote = '회화 빈도 1,922위 · 20어 단원 · 탭하면 발음';
  static const aboutLead = '말레이어 영화·드라마 대사에서 자주 나오는 말은 아주 적습니다. 처음 87개가 대사의 55%를 차지하고, 345개면 80%입니다. 그 뒤로는 단어를 아무리 더 외워도 들리는 비율이 조금씩만 오릅니다 — 이 급한 경사를 「절벽」이라 부르고, 절벽이 끝나는 자리마다 구간(L0~L3)을 나눕니다.';
  static const aboutCount = '낱말은 어근으로 모아 셉니다(makanan·dimakan → makan). 사람 이름·영어·글자 조각은 순위에서 뺐습니다. L3 은 1,922위에서 끊습니다(누적 96.7%).';
  static const aboutCorpus = '말뭉치 — 말레이어 영화·드라마 대사 자막 21,245편(8,544만 토큰). 인도네시아어로 쓴 자막은 낱말로 가려 뺐고, 소리 설명·기호·숫자도 뺐습니다.';
  static const aboutFreq = '빈도 — 각 어근의 등장 횟수 ÷ 전체 등장 횟수. 가중치 없음.';
  static const aboutUse = '절벽 단어 — L0→L3 순서로 20어씩 한 단원. 「회화 단어 포함」을 누르면 이 앱의 회화에 나오는 단어 중 절벽 단어표 밖의 말이 「회화」 구간으로 뒤에 붙습니다.';
  static const aboutVersion = '말레이어 절벽 · 2026-12-08';

  // ── 외래어 철자 퀴즈: 이 말에만 있는 어미의 틀린 꼴(어미, 바꿀 글자) ──
  static const loanEndings = [('ti', 'ty'), ('ti', 'tas'), ('syen', 'sion'), ('syen', 'si')];
}
