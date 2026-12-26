import 'dart:convert';
import 'dart:io';

import 'package:csv/csv.dart';
import 'package:flutter_test/flutter_test.dart';

/// 단어 카드 자료: 거친 말·이름은 안 나오고, 보이는 뜻은 20개 언어에 모두 번역이 있다(2026-12-26).
void main() {
  final rows = const CsvToListConverter(eol: '\n', shouldParseNumbers: false)
      .convert(File('assets/data/freq/lang_ms_cliff2000.csv').readAsStringSync())
      .skip(1)
      .where((r) => r.length >= 8);
  final shown = {for (final r in rows) if (r[7] != 'hidden') '${r[1]}': '${r[6]}'};

  test('거친 말은 단어 카드에 없다', () {
    const rough = {'jahanam', 'bedebah', 'bangsat', 'jalang', 'lacur', 'rogol', 'seks', 'sial', 'celaka'};
    expect(shown.keys.toSet().intersection(rough), isEmpty);
  });

  test('보이는 뜻은 20개 언어에 모두 번역이 있다', () {
    final files = Directory('assets/data/i18n_content').listSync().whereType<File>().toList();
    expect(files.length, 20);
    for (final f in files) {
      final c = json.decode(f.readAsStringSync()) as Map;
      final u = json.decode(File(f.path.replaceFirst('i18n_content', 'i18n')).readAsStringSync()) as Map;
      final miss = shown.values.where((ko) => (c['c'][ko] ?? c['s'][ko] ?? u['s'][ko] ?? '') == '').toList();
      expect(miss, isEmpty, reason: f.path);
    }
  });

  test('한국어가 같은 다른 낱말 때문에 뜻이 뒤바뀌지 않는다(영어)', () {
    final en = json.decode(File('assets/data/i18n_content/en.json').readAsStringSync())['s'] as Map;
    expect(en[shown['kapal']], 'ship');
    expect(en[shown['perut']], contains('stomach'));
    expect(en[shown['kain']], contains('cloth'));
    expect(en[shown['asap']], 'smoke');
    expect(en[shown['tangki']], contains('storage'));
    expect(en[shown['mimpi']], contains('sleep'));
    expect(en['(일이) 일어나다'], contains('to happen'));
  });

  test('인도네시아식 뜻이 아니라 말레이시아 뜻이다', () {
    const indo = {'rapat': '회의', 'tanggal': '날짜', 'gang': '골목', 'khas': '특유의', 'kaca': '거울', 'pamer': '자랑', 'lamar': '지원', 'upaya': '노력', 'ceroboh': '경솔'};
    for (final e in indo.entries) {
      expect(shown[e.key], isNot(contains(e.value)), reason: e.key);
    }
    expect(shown['jemput'], startsWith('초대하다'));
    expect(shown['tahi'], '점(tahi lalat)');
    expect(shown['aji'], startsWith('하지('));
  });
}
