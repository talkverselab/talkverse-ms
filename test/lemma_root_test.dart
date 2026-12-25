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
}
