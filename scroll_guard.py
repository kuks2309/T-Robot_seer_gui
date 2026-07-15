#!/usr/bin/env python3
"""스핀박스 휠 오조작 방지 — 입력칸 위에서 휠을 굴려도 값이 바뀌지 않게.

Qt 기본은 커서가 스핀박스 위에 있기만 해도 휠이 값을 바꾼다. 패널을
스크롤하다 캘리브레이션 TF·수집 회수 같은 값이 조용히 틀어지는 사고를
막기 위해, 앱 전역 필터로 QAbstractSpinBox 로 가는 Wheel 이벤트를 전부
차단한다(키보드 입력·▲▼ 버튼·직접 타이핑은 그대로). 앱 전역이라 .ui
로드 위젯이든 나중에 동적 생성된 위젯이든 모두 적용된다.

사용: main() 에서 QApplication 생성 직후 scroll_guard.install(app).
"""

from PyQt5.QtCore import QEvent, QObject
from PyQt5.QtWidgets import QAbstractSpinBox


class _ScrollGuard(QObject):
    def eventFilter(self, obj, ev):
        if ev.type() == QEvent.Wheel and isinstance(obj, QAbstractSpinBox):
            return True          # 휠로 값 변경 금지
        return False


def install(app):
    """QApplication 에 휠 가드 설치. (참조 유지를 위해 가드 객체 반환)"""
    guard = _ScrollGuard(app)
    app.installEventFilter(guard)
    return guard
