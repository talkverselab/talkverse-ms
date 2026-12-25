import 'dart:async';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/data/db/seed_loader.dart';
import 'package:malay_universe/embed.dart';
import 'package:malay_universe/screens/ui_lang_select_screen.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// 연결이 영영 끝나지 않는 망.
class _DeadNet extends HttpOverrides {
  int asked = 0;
  @override
  HttpClient createHttpClient(SecurityContext? context) => _DeadClient(this);
}

class _DeadClient implements HttpClient {
  final _DeadNet net;
  _DeadClient(this.net);
  @override
  Future<HttpClientRequest> getUrl(Uri url) {
    net.asked++;
    return Completer<HttpClientRequest>().future;
  }

  @override
  Future<HttpClientRequest> openUrl(String method, Uri url) => getUrl(url);
  @override
  void close({bool force = false}) {}
  @override
  dynamic noSuchMethod(Invocation i) => null;
}

/// 망이 멈춰 있어도 embedInit 은 금방 끝나 시작 화면이 보이고, 기다림이 끝나면 다음 화면(언어 고르기)으로 넘어간다.
/// embedInit 은 한 실행에 한 번뿐이라 단독·통합을 다른 시험 파일에서 부른다.
void startupTest(String name, {required bool standalone}) {
  testWidgets(name, (t) async {
    final dir = Directory.systemTemp.createTempSync('startup');
    addTearDown(() => dir.deleteSync(recursive: true));
    final m = t.binding.defaultBinaryMessenger;
    m.setMockMethodCallHandler(const MethodChannel('plugins.flutter.io/path_provider'), (_) async => dir.path);
    if (!standalone) {
      // 통합 앱처럼 에셋이 packages/malay_universe/ 아래에만 있게 한다
      m.setMockMessageHandler('flutter/assets', (b) async {
        final key = Uri.decodeFull(String.fromCharCodes(b!.buffer.asUint8List(b.offsetInBytes, b.lengthInBytes)));
        const p = 'packages/malay_universe/';
        final f = File(key.startsWith(p) ? key.substring(p.length) : '-');
        return f.existsSync() ? ByteData.sublistView(f.readAsBytesSync()) : null;
      });
      addTearDown(() => m.setMockMessageHandler('flutter/assets', null));
    }
    SharedPreferences.setMockInitialValues({});
    final net = _DeadNet();
    HttpOverrides.global = net;
    addTearDown(() => HttpOverrides.global = null);

    await t.pumpWidget(const BootScreen()); // 준비 전에도 그려진다
    expect(find.byType(CircularProgressIndicator), findsOneWidget);

    final w = Stopwatch()..start();
    await t.runAsync(() => embedInit(standalone: standalone));
    expect(w.elapsed, lessThan(const Duration(seconds: 3)));
    expect(embedded, !standalone);

    await t.pumpWidget(embedApp());
    expect(find.byType(BootScreen), findsOneWidget);
    expect(find.byType(UiLangSelectScreen), findsNothing);

    await t.runAsync(() => startupDone.timeout(const Duration(seconds: 15)));
    expect(net.asked, greaterThan(0)); // 멈춘 망을 실제로 거쳤다
    expect(await t.runAsync(() => SeedLoader(appDb).wordCount()), greaterThan(1000)); // 낱말 저장도 끝났다
    await t.pump();
    expect(find.byType(BootScreen), findsNothing);
    expect(find.byType(UiLangSelectScreen), findsOneWidget);
    expect(t.takeException(), isNull);
    await t.pumpWidget(const SizedBox());
    await t.runAsync(appDb.close);
  });
}
