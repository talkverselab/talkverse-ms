import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

void main() {
  test('앱에 든 필수 회화 10편: series 태그·R1·무료·턴 번호', () {
    final files = Directory('assets/data/dialogues/R1/essential').listSync().whereType<File>().where((f) => f.path.endsWith('.json')).toList();
    expect(files.length, 10);
    for (final f in files) {
      final m = json.decode(f.readAsStringSync()) as Map<String, dynamic>;
      expect(m['series'], '토크버스 필수 회화', reason: f.path);
      expect(m['region'], 'R1');
      expect(m['free'], true);
      final turns = (m['turns'] as List).cast<Map<String, dynamic>>();
      expect([for (final x in turns) x['num']], List.generate(turns.length, (i) => i + 1));
      expect(turns.every((x) => (x['id'] as String).isNotEmpty && (x['rd'] as String).isNotEmpty), isTrue);
    }
  });
}
