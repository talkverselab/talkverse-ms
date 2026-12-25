// 12-13 리뷰 수정·L0 동네 지도 확인 컷 — L0 지도(한국어·영어), 결제창 닫기(X).
// 실행: python3 tools/pane_shots.py <아이폰 UDID> <출력폴더> integration_test/l0_map_shots_test.dart
// ignore_for_file: avoid_print
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:malay_universe/core/ui_lang.dart';
import 'package:malay_universe/main.dart';
import 'package:malay_universe/screens/l0_course_screen.dart';
import 'package:malay_universe/screens/paywall_screen.dart';

void main() {
  final binding = IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  binding.framePolicy = LiveTestWidgetsFlutterBindingFramePolicy.fullyLive;

  Future<void> wait(WidgetTester t, int ms) async {
    final end = DateTime.now().add(Duration(milliseconds: ms));
    while (DateTime.now().isBefore(end)) {
      await t.pump(const Duration(milliseconds: 100));
      await Future<void>.delayed(const Duration(milliseconds: 100));
    }
  }

  Future<void> shot(WidgetTester t, String name) async {
    await wait(t, 1800);
    print('SHOT:$name');
    await wait(t, 2500);
  }

  NavigatorState nav(WidgetTester t) => t.state<NavigatorState>(find.byType(Navigator).first);

  Future<void> back(WidgetTester t) async {
    while (nav(t).canPop()) {
      nav(t).pop();
      await wait(t, 500);
    }
  }

  testWidgets('l0 map shots', timeout: const Timeout(Duration(minutes: 10)), (t) async {
    await embedInit(standalone: true);
    await startupDone;
    await t.pumpWidget(embedApp());
    await wait(t, 2500);
    final later = find.textContaining('나중에');
    if (later.evaluate().isNotEmpty) {
      await t.tap(later.first);
      await wait(t, 2000);
    }
    for (final lang in const ['ko', 'en']) {
      await UiLang.set(lang);
      await t.pumpWidget(const SizedBox());
      await t.pumpWidget(embedApp());
      await wait(t, 4000);
      nav(t).push(MaterialPageRoute<void>(builder: (_) => const L0CourseScreen()));
      await wait(t, 3000);
      await shot(t, '01_l0_map_$lang');
      await back(t);
    }
    final ctx = t.element(find.byType(Scaffold).first);
    PaywallScreen.show(ctx);
    await wait(t, 2500);
    await shot(t, '02_paywall_close_en');
  });
}
