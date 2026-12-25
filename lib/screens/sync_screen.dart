import 'package:flutter/material.dart' hide Text;
import '../core/tr_text.dart';

import '../core/l10n.dart';
import '../core/theme.dart';
import '../services/content_sync.dart';
import '../widgets/indo_decor.dart';

/// 학습 자료(회화 음성·그림) 내려받기 — 먼저 개수·크기를 보여 주고 「지금 받기 / 나중에」를 묻는다(누르기 전에는 받지 않음, 사용자 승인 12-25 · de 방식).
/// 받는 동안 진행률을 보이고 끝나면 홈으로. 「나중에」·「그만 받고 앱 열기」는 정말 멈추고, 프로필 → 설정에서 이어 받는다.
class SyncScreen extends StatefulWidget {
  final Widget next;
  const SyncScreen({super.key, required this.next});

  /// 한 번 지나갔는가 — 화면 언어를 바꾸면 MaterialApp 이 새로 그려지는데, 그때 이 화면이 다시 나오지 않게(uk 공지 12-10, id 1b633d7 방식).
  static bool passed = false;

  @override
  State<SyncScreen> createState() => _SyncScreenState();
}

class _SyncScreenState extends State<SyncScreen> {
  bool _left = false;
  bool _started = false;
  int _failed = 0;
  final (int, int) _size = ContentSync.instance.estimate; // 받는 동안 줄어들지 않게 처음 값

  void _start() {
    setState(() {
      _started = true;
      _failed = 0;
    });
    ContentSync.instance.download().then((_) {
      if (!mounted || _left) return;
      final left = ContentSync.instance.missing;
      if (left > 0) {
        setState(() => _failed = left);
      } else {
        _go();
      }
    });
  }

  void _later() {
    ContentSync.instance.postpone();
    _go();
  }

  void _go() {
    _left = true;
    SyncScreen.passed = true;
    Navigator.of(context).pushReplacement(PageRouteBuilder(
      pageBuilder: (_, _, _) => widget.next,
      transitionsBuilder: (_, a, _, child) => FadeTransition(opacity: a, child: child),
      transitionDuration: const Duration(milliseconds: 350),
    ));
  }

  @override
  Widget build(BuildContext context) {
    final (n, mb) = _size;
    return Scaffold(
      backgroundColor: AppColors.washi,
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 420),
            child: SingleChildScrollView( // 작은 화면·긴 언어·가로 화면에서도 단추가 잘리지 않게
              padding: const EdgeInsets.all(28),
              child: ValueListenableBuilder<SyncProgress>(
                valueListenable: ContentSync.instance.progress,
                builder: (context, p, _) => Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Center(child: GradText(tr('말레이어유니버스'), style: const TextStyle(fontSize: 26, fontWeight: FontWeight.w900))),
                  const SizedBox(height: 28),
                  Text(tr(_started ? '학습 자료를 내려받는 중' : '학습 자료 내려받기'), textAlign: TextAlign.center, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800, color: AppColors.sumi)),
                  const SizedBox(height: 8),
                  Text(tr('회화 음성 같은 학습 자료를 미리 받아 두면 기다리지 않고 바로 들을 수 있어요.'), textAlign: TextAlign.center, style: const TextStyle(fontSize: 13, color: AppColors.sumiLight, height: 1.5)),
                  if (!_started) ...[
                    const SizedBox(height: 14),
                    Text(trf('파일 {0}개 · 약 {1}MB', [n, mb]), textAlign: TextAlign.center, style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: AppColors.sumi)),
                    const SizedBox(height: 8),
                    Text(tr('와이파이에서 받기를 권해요. 「나중에」를 고르면 받지 않고 앱을 엽니다.'), textAlign: TextAlign.center, style: const TextStyle(fontSize: 13, color: AppColors.sumiLight, height: 1.5)),
                    const SizedBox(height: 4),
                    Text(tr('받지 않은 파일은 프로필의 설정에서 받을 수 있어요.'), textAlign: TextAlign.center, style: const TextStyle(fontSize: 13, color: AppColors.sumiLight, height: 1.5)),
                    const SizedBox(height: 22),
                    _yes('지금 받기'),
                    const SizedBox(height: 10),
                    _no('나중에'),
                  ] else ...[
                    const SizedBox(height: 22),
                    ClipRRect(
                      borderRadius: BorderRadius.circular(8),
                      child: LinearProgressIndicator(value: p.total == 0 ? null : p.ratio, minHeight: 10, backgroundColor: AppColors.washiDeep, color: AppColors.beni),
                    ),
                    const SizedBox(height: 10),
                    Text('${p.done} / ${p.total}   ·   ${trf('파일 {0}개 · 약 {1}MB', [n, mb])}', textAlign: TextAlign.center, style: const TextStyle(fontSize: 12, color: AppColors.muted)),
                    const SizedBox(height: 28),
                    if (_failed > 0) ...[
                      Text(trf('파일 {0}개를 받지 못했어요.', [_failed]), textAlign: TextAlign.center, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: AppColors.beni)),
                      const SizedBox(height: 10),
                      _yes('다시 받기'),
                      const SizedBox(height: 10),
                    ],
                    _no(_failed > 0 ? '앱 열기' : '그만 받고 앱 열기'),
                  ],
                ]),
              ),
            ),
          ),
        ),
      ),
    );
  }

  Widget _yes(String label) => FilledButton(
        onPressed: _start,
        style: FilledButton.styleFrom(backgroundColor: AppColors.beni, foregroundColor: Colors.white, minimumSize: const Size.fromHeight(50), shape: const StadiumBorder()),
        child: Text(tr(label), style: const TextStyle(fontWeight: FontWeight.w800)),
      );

  Widget _no(String label) => OutlinedButton(
        onPressed: _later,
        style: OutlinedButton.styleFrom(foregroundColor: AppColors.sumi, minimumSize: const Size.fromHeight(48), side: const BorderSide(color: AppColors.line), shape: const StadiumBorder()),
        child: Text(tr(label), style: const TextStyle(fontWeight: FontWeight.w700)),
      );
}
