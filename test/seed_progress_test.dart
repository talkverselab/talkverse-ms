import 'package:drift/drift.dart';
import 'package:drift/native.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/core/prefs.dart';
import 'package:malay_universe/data/db/app_database.dart';
import 'package:malay_universe/data/db/seed_loader.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// 자료 번호가 바뀌어 다시 채워도 학습 기록은 같은 턴·같은 어근에 남아야 한다(사용자 결정 2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late AppDatabase db;
  late SeedLoader seed;

  Future<void> reseed() async {
    await (await Prefs.getInstance()).setInt('db_version', -1);
    await seed.seedIfNeeded();
  }

  setUp(() async {
    SharedPreferences.setMockInitialValues({});
    db = AppDatabase.forTesting(NativeDatabase.memory());
    seed = SeedLoader(db);
    await reseed(); // Prefs 가 시험 사이에 남아 있어 번호를 되돌리고 채운다
  });
  tearDown(() => db.close());

  test('다시 채우면 턴은 새 글로 바뀌고 학습 기록은 같은 턴에 남는다', () async {
    final turns = await db.select(db.turns).get();
    final t = turns[3];
    final when = DateTime(2026, 11, 1);
    await db.into(db.userProgress).insert(UserProgressCompanion.insert(
          turnId: Value(t.id),
          learned: const Value(true),
          favorite: const Value(true),
          lastReviewed: Value(when),
          reviewCount: const Value(5),
        ));
    // 옛 판에만 있던 턴과 그 기록, 옛 글
    final gone = await db.into(db.turns).insert(TurnsCompanion.insert(level: 'L1', episodeId: const Value('gone'), num: 1, speaker: 'A', body: 'x'));
    await db.into(db.userProgress).insert(UserProgressCompanion.insert(turnId: Value(gone), learned: const Value(true)));
    await (db.update(db.turns)..where((r) => r.id.equals(t.id))).write(const TurnsCompanion(body: Value('옛 글')));

    await reseed();

    final after = await db.select(db.turns).get();
    expect(after.length, turns.length);
    final same = after.singleWhere((r) => r.level == t.level && r.episodeId == t.episodeId && r.num == t.num);
    expect(same.id, isNot(t.id)); // id 가 정말 새로 매겨졌다
    expect(same.body, t.body);
    final p = await db.select(db.userProgress).getSingle(); // 없어진 턴의 기록만 버려짐
    expect(p.turnId, same.id);
    expect(p.learned, isTrue);
    expect(p.favorite, isTrue);
    expect(p.reviewCount, 5);
    expect(p.lastReviewed, when);
  });

  test('되붙이다 멈추면 턴과 기록이 옛 상태로 남는다', () async {
    final t = (await db.select(db.turns).get())[3];
    await db.into(db.userProgress).insert(UserProgressCompanion.insert(turnId: Value(t.id), learned: const Value(true)));
    await db.customStatement("CREATE TRIGGER stop BEFORE INSERT ON user_progress BEGIN SELECT RAISE(ABORT, 'stop'); END");
    await expectLater(reseed(), throwsA(anything));
    expect((await db.select(db.userProgress).getSingle()).turnId, t.id);
    expect((await db.select(db.turns).get()).map((r) => r.id), contains(t.id));
    expect((await Prefs.getInstance()).getInt('db_version'), -1); // 다음에 다시 시도
  });

  test('다시 채워도 아는 어근 표시가 남는다', () async {
    final root = (await db.select(db.roots).get()).first.root;
    await db.into(db.rootProgress).insert(RootProgressCompanion.insert(root: root, known: const Value(true)));
    await reseed();
    final p = await db.select(db.rootProgress).getSingle();
    expect((p.root, p.known), (root, true));
  });
}
