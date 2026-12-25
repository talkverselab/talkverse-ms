import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/core/ui_lang.dart';
import 'package:malay_universe/services/affix_util.dart';
import 'package:malay_universe/widgets/lemma_chips.dart';

/// 회화 낱말 칩: 접사가 아닌 끝소리를 떼어 딴 낱말이 되지 않는다(2026-12-26, sarapan → sarap).
void main() {
  test('회화 칩의 어근이 딴 낱말로 쪼개지지 않는다', () {
    const wrong = {'sarap', 'cut', 'cur', 'nal', 'kesi', 'lap', 'pasu', 'atus', 'asa', 'mulas', 'sunti', 'teks', 'tel', 'kanto', 'baba', 'likat', 'renah', 'aji', 'antuk', 'pana', 'timbal'};
    final bad = <String>[];
    var n = 0;
    void walk(dynamic x) {
      if (x is Map) {
        for (final l in (x['lemmas'] as List? ?? const [])) {
          n++;
          if (l[0].toString().toLowerCase() != l[1] && wrong.contains(l[1])) bad.add('$l');
        }
        x.values.forEach(walk);
      } else if (x is List) {
        x.forEach(walk);
      }
    }

    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json'))) {
      walk(json.decode(f.readAsStringSync()));
    }
    expect(n, greaterThan(1000));
    expect(bad, isEmpty);
  });

  test('단어 분석: r 로 시작하는 어근(terasa·perasaan → rasa)', () {
    AffixUtil.setKnownRoots(const ['rasa', 'buka', 'kenal']);
    expect(AffixUtil.parse('terasa').root, 'rasa');
    expect(AffixUtil.parse('perasaan').root, 'rasa');
    expect(AffixUtil.parse('terbuka').root, 'buka');
    expect(AffixUtil.parse('berkenalan').root, 'kenal');
  });

  test('칩의 뜻은 먼저 옮기고 첫 뜻만 보인다', () {
    UiLang.setForTest('en', const {'달다(맛)': 'sweet (taste)', '달다': 'to hang'});
    expect(shortGloss('달다(맛)'), 'sweet');
    UiLang.setForTest('en', const {'(일이) 일어나다': '(event) to happen'});
    expect(shortGloss('(일이) 일어나다'), '(event) to happen');
  });

  test('끝난 뒤 보이는 표현과 「말 = 뜻」 메모의 말이 그 회화·그 줄에 있다(상대역 판까지, 2026-12-26)', () {
    String n(String x) => ' ${x.toLowerCase().replaceAll(RegExp(r"[^a-z0-9{}']+"), ' ').trim()} ';
    bool has(String e, String line) => e.split(RegExp(r'…|/')).map(n).where((p) => p.trim().isNotEmpty).every((p) => n(line).contains(p.trimRight()));
    final bad = <String>[];
    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json') && f.path.contains('/R'))) {
      final m = json.decode(f.readAsStringSync()) as Map;
      final sw = ((m['swap'] as Map?)?['turns'] as Map?) ?? const {};
      for (final turns in [
        (m['turns'] as List).cast<Map>(),
        [for (final t in (m['turns'] as List).cast<Map>()) {...t, ...?(sw['${t['num']}'] as Map?)}],
      ]) {
        for (final e in (m['expressions'] as List).cast<String>()) {
          if (!turns.any((t) => has(e, '${t['id']}'))) bad.add('${m['id']} 표현 $e');
        }
        for (final t in turns) {
          final note = '${t['note'] ?? ''}';
          final k = RegExp(r"^([A-Za-z][A-Za-z '…]*?) = ").firstMatch(note)?[1]; // 붙임표로 접사를 가른 설명은 보지 않는다
          if (k != null && !n(k.replaceAll('…', ' ')).trim().split(' ').every(n('${t['id']}').contains)) bad.add('${m['id']}#${t['num']} 메모 $note | ${t['id']}');
        }
      }
    }
    expect(bad, isEmpty);
  });
}
