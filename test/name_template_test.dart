import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/core/ui_lang.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// 이름이 든 회화 문장이 고른 화면 언어로 나온다 — 전에는 영어 말고 다른 언어에서도 영어로 나왔다(2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  Map<String, dynamic> read(String p) => json.decode(File(p).readAsStringSync()) as Map<String, dynamic>;
  final codes = [for (final f in Directory('assets/data/i18n_content').listSync()) f.uri.pathSegments.last.replaceAll('.json', '')]..sort();

  /// [bare] 면 화면 문구 묶음에서 이름 틀을 빼고(옛 묶음) 앱 코드만으로 맞는지 본다.
  Future<void> check({required bool bare}) async {
    SharedPreferences.setMockInitialValues({});
    final m = TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger;
    m.setMockMessageHandler('flutter/assets', (b) async {
      final key = Uri.decodeFull(utf8.decode(b!.buffer.asUint8List(b.offsetInBytes, b.lengthInBytes)));
      final f = File(key);
      if (!f.existsSync()) return null;
      if (bare && key.startsWith('assets/data/i18n/')) {
        final j = read(key);
        final names = {for (final e in read(key.replaceFirst('i18n/', 'i18n_content/'))['t'] as List) e[0]};
        j['t'] = [for (final e in j['t'] as List) if (!names.contains(e[0])) e];
        return ByteData.sublistView(utf8.encode(json.encode(j)));
      }
      return ByteData.sublistView(f.readAsBytesSync());
    });
    addTearDown(() => m.setMockMessageHandler('flutter/assets', null));
    final bad = <String>[];
    var n = 0;
    for (final c in codes) {
      await UiLang.set(c);
      for (final e in read('assets/data/i18n_content/$c.json')['t'] as List) {
        n++;
        final got = UiLang.tr((e[0] as String).replaceAll('{0}', 'Xoxo'));
        final want = (e[1] as String).replaceAll('{0}', 'Xoxo');
        if (got != want) bad.add('$c ${e[0]} → $got (바른 것 $want)');
      }
    }
    expect(codes.length, 20);
    expect(n, greaterThan(1000));
    expect(bad, isEmpty, reason: '${bad.length}\n${bad.take(8).join('\n')}');
  }

  test('앱 코드: 고른 언어 틀을 영어보다 먼저 쓴다', () => check(bare: true));
  test('묶음: 화면 문구 묶음에도 이름 틀이 있다(깔린 앱)', () => check(bare: false));

  test('회화 메모(「💡 메모」로 붙여 그려도)가 모든 화면 언어에서 옮겨진다', () async {
    SharedPreferences.setMockInitialValues({});
    final notes = <String>{};
    void walk(dynamic x) {
      if (x is Map) {
        if (x['note'] is String && x['note'] != '') notes.add(x['note'] as String);
        x.values.forEach(walk);
      } else if (x is List) {
        x.forEach(walk);
      }
    }

    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.contains('/R') && f.path.endsWith('.json'))) {
      walk(json.decode(f.readAsStringSync()));
    }
    expect(notes.length, greaterThan(500));
    final bad = <String>[];
    for (final c in codes) {
      await UiLang.set(c);
      for (final n in notes) {
        for (final shown in [UiLang.tr('💡 $n'), UiLang.tr(n)]) {
          if (RegExp('[가-힣]').hasMatch(shown)) bad.add('$c $shown');
        }
      }
    }
    await UiLang.set('ko');
    expect(bad, isEmpty, reason: '${bad.length}\n${bad.take(10).join('\n')}');
  });
}
