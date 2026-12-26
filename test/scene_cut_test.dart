import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/services/art_service.dart';
import 'package:malay_universe/services/content_sync.dart';
import 'package:malay_universe/services/learner_prefs.dart';

/// 회화 그림이 대사보다 앞서 나오지 않게 컷을 대사 전체에 고르게 나눈다(2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  final sync = ContentSync.instance;
  setUp(() {
    sync.sceneIndex = {};
    LearnerPrefs.gender.value = 'male';
  });
  tearDown(() {
    sync.sceneIndex = {};
    LearnerPrefs.gender.value = 'male';
  });
  Map<int, String> cuts(String id, List<int> ns) => {for (final n in ns) n: '$id/$n'};
  List<int> split(int total) => [for (var i = 1; i <= total; i++) cutNo(i, total, 4)];

  test('8·10·12·14줄을 네 컷으로 고르게 나눈다', () {
    expect(split(8), [1, 1, 2, 2, 3, 3, 4, 4]);
    expect(split(10), [1, 1, 1, 2, 2, 3, 3, 3, 4, 4]);
    expect(split(12), [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]);
    expect(split(14), [1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4]);
  });

  test('저장소 그림은 턴에 art 가 없어도 나오고, 없으면 앱 그림이나 null', () async {
    expect(await sceneFor('ep', 1, 12), isNull);
    expect(await sceneFor('ep', 1, 12, art: 'assets/images/scenes/ep_1.jpg'), 'assets/images/scenes/ep_1.jpg');
    sync.sceneIndex = {'ep': cuts('ep', [1, 2, 3, 4])};
    expect(await sceneFor('ep', 6, 12), '${sync.base}/ep/2');
    expect(await sceneFor('ep', 12, 12, art: 'assets/images/scenes/ep_1.jpg'), '${sync.base}/ep/4');
  });

  test('빠진 컷은 가까운 컷, 여자판은 여자판 컷 수로 센다', () async {
    sync.sceneIndex = {'ep': cuts('ep', [1, 2, 4]), 'ep_f': cuts('ep_f', [1, 2])};
    expect(await sceneFor('ep', 7, 12), '${sync.base}/ep/2');
    LearnerPrefs.gender.value = 'female';
    expect(await sceneFor('ep', 6, 12), '${sync.base}/ep_f/1');
    expect(await sceneFor('ep', 7, 12), '${sync.base}/ep_f/2');
  });

  test('회화 자료: 줄 번호는 1부터 이어지고, 적어 둔 art 도 같은 규칙이다', () {
    var n = 0;
    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.contains('/R') && f.path.endsWith('.json'))) {
      final d = json.decode(f.readAsStringSync()) as Map;
      final turns = (d['turns'] as List).cast<Map>();
      expect([for (final t in turns) t['num']], [for (var i = 1; i <= turns.length; i++) i], reason: '${d['id']}');
      final art = [for (final t in turns) if (t['art'] != null) int.parse(RegExp(r'_(\d+)\.\w+$').firstMatch('${t['art']}')![1]!)];
      if (art.isEmpty) continue;
      n++;
      final c = art.reduce((a, b) => a > b ? a : b);
      expect(art, [for (var i = 1; i <= turns.length; i++) cutNo(i, turns.length, c)], reason: '${d['id']}');
    }
    expect(n, greaterThan(0));
  });
}
