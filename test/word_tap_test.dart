import 'dart:convert';
import 'dart:io';

import 'package:drift/native.dart';
import 'package:flutter/material.dart' hide Text;
import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart' as w show Text;
import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/core/prefs.dart';
import 'package:malay_universe/core/ui_lang.dart';
import 'package:malay_universe/data/db/app_database.dart';
import 'package:malay_universe/data/db/seed_loader.dart';
import 'package:malay_universe/data/repositories/root_repository.dart';
import 'package:malay_universe/screens/loanword_quiz_screen.dart';
import 'package:malay_universe/screens/loanword_screen.dart';
import 'package:malay_universe/services/affix_util.dart';
import 'package:malay_universe/widgets/affix_text.dart';
import 'package:malay_universe/widgets/word_analysis_sheet.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// 단어를 눌렀을 때 엉뚱한 뜻이 나오지 않는다(사용자 확인 요청 2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  final hangul = RegExp('[가-힣]');
  Map<String, dynamic> read(String p) => json.decode(File(p).readAsStringSync()) as Map<String, dynamic>;
  List<Map> roots(String f) => (read('assets/data/roots/$f.json')['roots'] as List).cast<Map>();

  testWidgets('한 글자 낱말이 든 문장도 그린다(「jawapannya B, kan?」·한 글자 이름)', (t) async {
    await t.pumpWidget(const MaterialApp(home: Scaffold(body: AffixText('Aku pilih C, kau pun? A'))));
    expect(t.takeException(), isNull);
    expect(AffixUtil.parse('C').root, 'c');
  });

  test('단어 창: 굳은 말은 그 낱말의 뜻, 나머지는 어근', () async {
    SharedPreferences.setMockInitialValues({});
    final db = AppDatabase.forTesting(NativeDatabase.memory());
    addTearDown(db.close);
    await (await Prefs.getInstance()).setInt('db_version', -1);
    await SeedLoader(db).seedIfNeeded();
    final repo = RootRepository(db);
    await repo.primeAffixUtil();
    Future<String?> ko(String x) async {
      final (p, r) = await WordAnalysisSheet.resolve(repo, AffixUtil.parse(x));
      final word = x.toLowerCase();
      return (r == null ? null : repo.familyOf(r).where((f) => f.word == word).firstOrNull?.ko) ?? (p.root == word || r?.root == word ? r?.meaningKo : '어근 ${r?.root}');
    }

    expect(await ko('Terlalu'), '너무');
    expect(await ko('selalu'), '항상');
    expect(await ko('biasanya'), startsWith('보통'));
    expect(await ko('beringin'), '반얀나무');
    expect(await ko('baiki'), startsWith('고치다'));
    expect(await ko('hati-hati'), '조심하다');
    expect(await ko('sampai'), startsWith('도착하다'));
    expect(await ko('makanan'), '음식');
    expect(await ko('datanglah'), '어근 datang');
  });

  test('칩의 낱말은 문장에 실제로 있다', () {
    final bad = <String>[];
    void walk(dynamic x) {
      if (x is Map) {
        final id = x['id'];
        if (id is String) {
          for (final l in (x['lemmas'] as List? ?? const [])) {
            if (!RegExp('(^|[^a-z])${RegExp.escape('${l[0]}'.toLowerCase())}([^a-z]|\$)').hasMatch(id.toLowerCase())) bad.add('${l[0]} | $id');
          }
        }
        x.values.forEach(walk);
      } else if (x is List) {
        x.forEach(walk);
      }
    }

    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json'))) {
      walk(json.decode(f.readAsStringSync()));
    }
    expect(bad, isEmpty);
  });

  test('모든 낱말 뜻이 모든 화면 언어에서 낱말 번역으로 나온다(화면 문구 「회사 → Office」가 아니라)', () async {
    final glosses = <String>{
      for (final f in ['kata_dasar_core', 'kata_conv'])
        for (final r in roots(f)) ...['${r['ko'] ?? ''}', for (final m in (r['family'] as List? ?? const [])) '${m['ko'] ?? ''}'],
      for (final b in read('assets/data/vocab/loanwords.json')['branches'] as List)
        for (final x in b['words'] as List) '${x['ko']}',
    }..remove('');
    expect(glosses.length, greaterThan(500));
    for (final f in Directory('assets/data/i18n_content').listSync().whereType<File>()) {
      final code = f.uri.pathSegments.last.replaceAll('.json', '');
      final j = read(f.path);
      final word = {...(j['s'] as Map).cast<String, String>(), ...(j['c'] as Map).cast<String, String>()};
      await UiLang.set(code);
      for (final g in glosses) {
        expect(word[g], isNotNull, reason: '$code $g 번역 없음');
        expect(UiLang.trWord(g), word[g], reason: '$code $g');
      }
    }
    await UiLang.set('ko');
  });

  testWidgets('외래어 목록·퀴즈: 다른 화면 언어에서 뜻이 한국어로 남지 않는다', (t) async {
    t.view.physicalSize = const Size(1200, 6000);
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    await t.runAsync(() => UiLang.set('de'));
    addTearDown(() => UiLang.setForTest('ko', const {}));
    void noKorean() {
      final left = [for (final x in t.widgetList<w.Text>(find.byType(w.Text))) if (hangul.hasMatch(x.data ?? '')) x.data];
      expect(left, isEmpty);
    }

    await t.runAsync(() async {
      await t.pumpWidget(const MaterialApp(home: LoanwordScreen()));
      await Future<void>.delayed(const Duration(milliseconds: 300));
    });
    await t.pump();
    await t.pump(const Duration(milliseconds: 300));
    noKorean();
    for (final chip in t.widgetList(find.byType(ChoiceChip)).toList().asMap().keys) {
      await t.tap(find.byType(ChoiceChip).at(chip), warnIfMissed: false);
      await t.pump(const Duration(milliseconds: 300));
      noKorean();
    }

    await t.pumpWidget(const MaterialApp(home: LoanwordQuizScreen(words: [LQWord('foto', 'photo', '사진'), LQWord('kafe', 'cafe', '카페'), LQWord('teksi', 'taxi', '택시'), LQWord('kopi', 'coffee', '커피'), LQWord('sekolah', 'school', '학교')])));
    await t.pump(const Duration(milliseconds: 300));
    expect(find.byKey(const ValueKey('lq-stem')), findsOneWidget);
    noKorean();
  });
}
