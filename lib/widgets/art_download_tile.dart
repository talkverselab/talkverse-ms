import 'package:flutter/material.dart' hide Text;

import '../core/l10n.dart';
import '../core/theme.dart';
import '../core/tr_text.dart';
import '../services/content_sync.dart';

/// 프로필 → 설정의 「학습 자료 내려받기」 — 첫 화면에서 「나중에」를 고른 파일을 이어 받는다. 받을 것이 없으면 안 보인다.
class ArtDownloadTile extends StatelessWidget {
  final Widget leading;
  final Widget Function(Widget child) frame;
  const ArtDownloadTile({super.key, required this.leading, required this.frame});

  @override
  Widget build(BuildContext context) => ValueListenableBuilder<SyncProgress>(
        valueListenable: ContentSync.instance.progress,
        builder: (context, p, _) {
          final sync = ContentSync.instance;
          final busy = p.phase == 'download' && p.running;
          final (n, mb) = sync.estimate;
          if (!busy && n == 0) return const SizedBox.shrink();
          return frame(ListTile(
            key: const ValueKey('art-download'),
            leading: leading,
            title: Text(tr('학습 자료 내려받기'), style: const TextStyle(fontWeight: FontWeight.w700)),
            subtitle: Text(
              busy ? '${p.done} / ${p.total} · ${tr('받는 중 — 누르면 멈춤')}' : '${trf('파일 {0}개 · 약 {1}MB', [n, mb])} · ${tr('지금 받기')}',
              style: const TextStyle(fontSize: 11, color: AppColors.kayuLight),
            ),
            trailing: Icon(busy ? Icons.pause : Icons.download, color: AppColors.merah, size: 18),
            onTap: () => busy ? sync.postpone() : sync.download(),
          ));
        },
      );
}
