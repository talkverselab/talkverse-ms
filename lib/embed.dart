import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'services/dialogue_service.dart';
import 'screens/l0_course_screen.dart';
import 'screens/sense_course_screen.dart';

import 'core/constants.dart';
import 'core/embed_env.dart';
import 'core/platform.dart';
import 'core/theme.dart';
import 'core/ui_lang.dart';
import 'screens/ui_lang_select_screen.dart';
import 'data/account.dart';
import 'data/db/app_database.dart';
import 'data/db/seed_loader.dart';
import 'data/entitlement.dart';
import 'data/purchase.dart';
import 'data/repositories/dialogue_repository.dart';
import 'data/repositories/root_repository.dart';
import 'screens/main_screen.dart';
import 'screens/sync_screen.dart';
import 'services/achievement_service.dart';
import 'services/content_sync.dart';
import 'services/learner_prefs.dart';
import 'services/script_sync.dart';
import 'services/usage.dart';
import 'services/audio_service.dart';
import 'services/tts_service.dart';
import 'services/dialogue_audio.dart';

export 'core/embed_env.dart' show embedded;

/// 통합 앱(Talkverse) 연결점 — 2026-11-09 EMBED_GUIDE(일본어앱 lib/embed.dart 와 같은 틀).
/// 단독 앱 `main()`: `await embedInit(standalone: true)` → `runApp(embedApp())`.
/// 통합 앱: `await embedInit()` → 이 언어 화면을 열 때 `embedApp(onSwitchLanguage: …)`.

late final AppDatabase appDb;
late final DialogueRepository dialogueRepo;
late final RootRepository rootRepo;
bool _inited = false;

/// 켤 때 할 일(낱말 저장·서버 원고·그림 목록)의 결과 — null 이면 하는 중(시작 화면), 끝나면 내려받기 화면을 먼저 띄울지.
final ValueNotifier<bool?> _startup = ValueNotifier(null);
final Completer<void> _startupDone = Completer();

/// 켤 때 할 일이 끝나면 끝난다(기기 시험이 화면을 바로 띄울 때 기다리는 자리).
Future<void> get startupDone => _startupDone.future;

/// 「다른 언어 배우기」 — 통합 앱이 넘긴 콜백(없으면 메뉴를 안 보인다).
VoidCallback? switchLanguage;

/// 초기화(화면 방향·runApp 제외). 여러 번 불러도 한 번만 한다.
/// 기기 안에서 금방 끝나는 것만 기다린다 — 오래 걸리는 일은 [_startupWork] 가 시작 화면 뒤에서 한다(12-25, ko 8c71c99 방식).
Future<void> embedInit({bool standalone = false}) async {
  if (_inited) return;
  _inited = true;
  embedded = !standalone;
  WidgetsFlutterBinding.ensureInitialized();
  appDb = AppDatabase();
  dialogueRepo = DialogueRepository(appDb);
  rootRepo = RootRepository(appDb);
  await Entitlement.load();
  await LearnerPrefs.load();
  await AchievementService.instance.load();
  WidgetsBinding.instance.addObserver(_StopSoundOnPause()); // 앱이 뒤로 가면 소리를 멈춘다(외부 리뷰 12-13, 영상은 video_player 가 스스로 멈춤)
  Usage.init().ignore(); // 화면 열람 기록(환불 규정의 열람률) — 실패해도 앱에는 영향 없음
  Account.load(); // 저장된 로그인 표시 + 뒤에서 토큰 갱신(기다리지 않음)
  Purchase.ownStream = standalone; // 통합 앱이면 결제 스트림은 공용 결제가 넘겨준다
  // 가격·상품 ID = Talkverse 공통(~/talkverse/PRICING.md, 사용자 확정 2026-11-09). 앱 할인가(30%) / 앱 정가. 스토어 등록은 사용자(docs/STORE_PRODUCTS.md).
  Purchase.configure(Entitlement.lang, const [
    Plan('lang_ms_1m', 1, 3900, listKrw: 5500),
    Plan('lang_ms_3m', 3, 9000, listKrw: 12900),
    Plan('lang_ms_1y', 12, 19900, listKrw: 28500),
    Plan('lang_ms_life', 0, 49000, listKrw: 69900),
    Plan('all_1y', 12, 79000, listKrw: 112900, bundle: true),
    Plan('all_life', 0, 329000, bundle: true), // 종합 평생은 할인 없음 — 정가 표시를 하지 않는다
  ]);
  DialogueService.onScriptChanged = () {
    SenseCourse.clearCache();
    L0Data.clearCache();
  }; // 서버 원고가 바뀌면 문법(언어감각) 과정도 다시 읽는다(2026-11-23)
  await UiLang.init(); // 화면 언어(설명 언어) — 번역 묶음은 서버 원고로도 받는다(12-03)
  _startupWork().then((v) => _startup.value = v).whenComplete(_startupDone.complete); // 기다리지 않는다
}

/// 오래 걸리는 시작 일 — 시작 화면을 띄워 둔 채 셋을 함께 한다. 하나가 실패해도 앱은 열린다.
Future<bool> _startupWork() async {
  Future<void> seed() async {
    try {
      await SeedLoader(appDb).seedIfNeeded();
      await rootRepo.primeAffixUtil();
    } catch (e) {
      debugPrint('SeedLoader: $e');
    }
  }

  // 회화 원고는 켤 때마다 무조건 서버 판을 확인해 받는다 — 그림·음성 내려받기(선택·「나중에」)와 따로(일본어앱 빌드 113·114, 사용자 지시 2026-11-18).
  // 느린 망에서는 startupWait 까지만 기다리고 앱을 연다(받기는 뒤에서 이어지고, 끝나면 번역 묶음·회화 목록을 다시 읽는다).
  Future<void> script() async {
    final all = ScriptSync.instance.refresh().then((changed) async {
      if (!changed) return;
      DialogueService.onScriptChanged?.call();
      await UiLang.reload();
    });
    try {
      await all.timeout(ScriptSync.startupWait);
    } catch (_) {}
  }

  // 그림(단어 그림·장면 컷)·회화 음성 기기 내려받기: 버전이 다르면 로딩 화면에서 받고 시작(사용자 지시 2026-11-04)
  // 그림 목록은 10초까지만 기다리고, 오류가 나도 앱을 연다(외부 리뷰 12-13). 못 받으면 다음에 켤 때 다시.
  Future<bool> art() async {
    try {
      final view = WidgetsBinding.instance.platformDispatcher.views.first;
      final large = view.physicalSize.shortestSide / view.devicePixelRatio >= 600;
      return await ContentSync.instance.init(large: large, female: LearnerPrefs.isFemale).timeout(const Duration(seconds: 10));
    } catch (_) {
      return false;
    }
  }

  final (_, _, syncFirst) = await (seed(), script(), art()).wait;
  return syncFirst;
}

/// runApp 에 넘기는 위젯(통합 앱은 이 언어 화면으로). [onSwitchLanguage] 가 있으면 프로필 → 설정 맨 위에 「다른 언어 배우기」.
Widget embedApp({VoidCallback? onSwitchLanguage}) {
  switchLanguage = onSwitchLanguage;
  return IndoUniverseApp(startup: _startup);
}

class IndoUniverseApp extends StatelessWidget {
  /// 켤 때 할 일의 결과(null = 하는 중 → 시작 화면, true = 그림 내려받기 화면 먼저).
  final ValueListenable<bool?> startup;
  const IndoUniverseApp({super.key, required this.startup});

  @override
  Widget build(BuildContext context) {
    // 화면 언어가 바뀌면 앱을 처음부터 다시 그린다 — const 화면까지 새 언어로 나오게(12-03)
    return ValueListenableBuilder<String>(
      valueListenable: UiLang.notifier,
      builder: (context, lang, _) => MaterialApp(
        key: ValueKey('app-$lang-${UiLang.chosen}'),
        title: AppInfo.appName,
        debugShowCheckedModeBanner: false,
        theme: AppTheme.light(),
        darkTheme: AppTheme.dark(),
        themeMode: ThemeMode.light,
        builder: (c, child) => avoidDisplayFeatures(c, child ?? const SizedBox.shrink()), // 듀오 옆 상태 표시줄·경첩 비키기(core/platform.dart, 외부 리뷰 12-13)
        home: ValueListenableBuilder<bool?>(
          valueListenable: startup,
          builder: (_, sync, _) => sync == null
              ? const BootScreen()
              : sync && !SyncScreen.passed
                  ? const SyncScreen(next: _FirstLang())
                  : const _FirstLang(),
        ),
      ),
    );
  }
}

/// 켜자마자 보이는 시작 화면. 화면 언어를 읽기 전에도 그리므로 글자는 언어 이름(말레이어)만.
class BootScreen extends StatelessWidget {
  const BootScreen({super.key});
  @override
  Widget build(BuildContext context) => const Directionality(
        textDirection: TextDirection.ltr,
        child: ColoredBox(
          color: AppColors.washi,
          child: Center(
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              Text('Bahasa Melayu', style: TextStyle(fontSize: 32, fontWeight: FontWeight.w800, color: AppColors.sumi, decoration: TextDecoration.none)),
              SizedBox(height: 24),
              SizedBox(width: 28, height: 28, child: CircularProgressIndicator(strokeWidth: 3, color: AppColors.beni)),
            ]),
          ),
        ),
      );
}

/// 처음 켰을 때 한 번 화면 언어를 고른다(이 앱은 로그인 없이 시작하므로 첫 화면에서). 그 뒤에는 프로필 → 설정에서 바꾼다.
class _FirstLang extends StatefulWidget {
  const _FirstLang();
  @override
  State<_FirstLang> createState() => _FirstLangState();
}

class _FirstLangState extends State<_FirstLang> {
  @override
  Widget build(BuildContext context) => UiLang.chosen ? const MainScreen() : UiLangSelectScreen(onDone: () => setState(() {}));
}

/// 앱이 뒤로 갈 때(홈 버튼·다른 앱) 회화 음성·TTS·효과음을 멈춘다.
class _StopSoundOnPause with WidgetsBindingObserver {
  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state != AppLifecycleState.paused && state != AppLifecycleState.hidden) return;
    DialogueAudio.instance.stop().ignore();
    TtsService.instance.stop().ignore();
    AudioService.instance.stop().ignore();
  }
}
