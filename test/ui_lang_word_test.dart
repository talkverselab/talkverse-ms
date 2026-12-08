import 'package:flutter_test/flutter_test.dart';
import 'package:malay_universe/core/ui_lang.dart';

void main() {
  test('낱말 뜻은 화면 문구와 한국어가 같아도 학습 자료 쪽 번역을 쓴다', () {
    UiLang.setForTest('en', const {'저': 'Low', '금': 'Fri'});
    UiLang.setWordsForTest(const {'저': 'I · me (polite)', '금': 'gold'});
    expect(UiLang.tr('저'), 'Low');
    expect(UiLang.trWord('저'), 'I · me (polite)');
    expect(UiLang.trWord('금'), 'gold');
  });
  test('앞에 그림 글자·기호가 붙은 내용은 앞을 떼고 옮긴다', () {
    UiLang.setForTest('en', const {'수업 끝나고': 'After class'});
    expect(UiLang.tr('☕ 수업 끝나고'), '☕ After class');
    expect(UiLang.tr('☕ 없는 말'), '☕ 없는 말');
  });
}
