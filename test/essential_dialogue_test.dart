import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/screens/dialogue_screen.dart';
import 'package:malay_universe/services/dialogue_service.dart';
import 'package:shared_preferences/shared_preferences.dart';

Dialogue _d(String id, String island, {String series = ''}) => Dialogue(
    id: id, region: 'R1', free: true, island: island, title: 'T $id', emoji: '', scene: '', series: series,
    speakers: const {}, genders: const {}, expressions: const [], turns: const []);

void main() {
  final svc = DialogueService.instance;
  setUp(() => SharedPreferences.setMockInitialValues({}));

  test('series 가 달린 편은 필수 회화 줄로 맨 위에 모이고 원래 주제 줄에서 빠진다(편 id 를 코드에 박지 않음)', () {
    svc.debugSetAll([
      _d('r1_life_a1', 'life'),
      _d('r1_friends_a1', 'friends'),
      _d('any_id_1', 'life', series: '토크버스 필수 회화'),
      _d('any_id_2', 'survival', series: '토크버스 필수 회화'),
    ]);
    expect(svc.bucketsOf('R1'), [DialogueService.kEssential, 'friends', 'life']);
    expect(svc.bucket('R1', DialogueService.kEssential).map((d) => d.id), ['any_id_1', 'any_id_2']);
    expect(svc.bucket('R1', 'life').map((d) => d.id), ['r1_life_a1']);
    expect(svc.bucket('R1', 'survival'), isEmpty);
    // 태그를 빼면 필수 줄이 사라지고 원래 주제로 돌아간다
    svc.debugSetAll([_d('any_id_1', 'life')]);
    expect(svc.bucketsOf('R1'), ['life']);
  });

  testWidgets('필수 회화 목록에 ★ 필수 뱃지', (t) async {
    svc.debugSetAll([_d('any_id_1', 'life', series: '토크버스 필수 회화'), _d('r1_life_a1', 'life')]);
    await t.pumpWidget(const MaterialApp(home: DialogueListScreen(region: 'R1', island: DialogueService.kEssential)));
    await t.pump();
    expect(find.byKey(const ValueKey('essential-badge')), findsOneWidget);
    expect(find.text('T any_id_1'), findsOneWidget);
    expect(find.text('T r1_life_a1'), findsNothing);
  });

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
