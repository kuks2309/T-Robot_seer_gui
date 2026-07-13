# 이슈 및 수정 기록 (Issues and Fixes)

프로젝트에서 발생한 이슈의 진단·원인·해결을 최신순으로 기록한다.

---

## 2026-07-13

### [Fix] 비상정지(E-STOP)가 조그를 해제하지 않아 6004 직후에도 2010 재전송

- **문제**: Jog 키를 누른 채 EMERGENCY STOP 을 누르면, GUI 가 6004(soft estop)를 보낸 **직후에도 매 사이클 2010(open-loop)을 계속 재전송**했다. 실제 정지는 로봇 펌웨어가 estop 중 모션을 거부해 주는 것에만 의존 — GUI 측 방어가 없었다.
- **원인**: 같은 처리가 한 경로에만 있었다. 통신 실패(연결 끊김) 경로는 `self._jog = None` 으로 조그를 해제(`seer_gui.py:1038`)하지만, `RobotWorker.request_estop()`(`seer_gui.py:818`)은 명령 큐만 비우고 `_jog` 필드는 건드리지 않았다. 그 결과 워커 루프의 `elif isinstance(self._jog, tuple)` 분기가 살아남아 2010 재전송이 지속됐다.
- **해결**: (1) 워커 — `request_estop(on)` 에서 `on` 일 때 `self._jog = None` (4줄). (2) UI — `MainWindow._toggle_estop()` 에서 estop 진입 시 `map_tab.jog_mode.setChecked(False)` (4줄) 로 estop 중 키 재입력에 의한 조그 재무장 차단. 두 구멍(이미 나간 조그 / 새로 나가는 조그)이 달라 이중으로 막았다.
- **파일**: `seer_gui.py` (`request_estop` 4줄, `_toggle_estop` 4줄), `test_seer_gui.py` (`EstopClearsJogTest` 3종)
- **상태**: 완료 — SIL 와이어 레벨 검증: 조그 유지 중 2010 이 실제 6회 전송되던 것이 EMERGENCY STOP 이후 **0회**로 확인, 시뮬레이터 estop engage 확인, 전체 117 개 테스트 통과

### [Fix] 터미널 Ctrl+C 로 GUI 가 종료되지 않고 엉뚱한 곳에서 KeyboardInterrupt

- **문제**: `python3 seer_gui.py <ip>` 실행 후 터미널에서 Ctrl+C 를 눌러도 GUI 가 종료되지 않음. `LogTab.append` (`seer_gui.py:3428`) 같은 무관한 위치에서 KeyboardInterrupt traceback 만 출력되고, 3 회 이상 눌러야 했음. 워커 스레드·소켓도 정리되지 않음.
- **원인**: Qt 이벤트 루프(`app.exec_()`, `seer_gui.py:4130`)가 C++ 내부에서 블록되어 Python 시그널 핸들러가 실행될 틈이 없음 — `signal.SIGINT` 핸들러는 Python 바이트코드 실행 중에만 동작한다. 그래서 워커의 로그 시그널로 Python 슬롯(`LogTab.append`)이 실행되는 찰나에만 인터럽트가 터져 그 지점에 traceback 이 찍혔고, Qt 슬롯 안에서 올라간 예외는 이벤트 루프를 종료시키지 못해 앱이 계속 살아있었다. 또한 `main()` 에 SIGINT 핸들러가 없어 `closeEvent`(`seer_gui.py:4113`)가 호출되지 않아 `worker.stop()` 도 실행되지 않았다.
- **해결**: `install_sigint(win)` 함수 추가 (12줄) — `signal.SIGINT` 핸들러가 `win.close()` 를 호출하게 등록하고(→ `closeEvent` → `worker.stop()`), 200ms 주기의 no-op `QTimer` 를 띄워 Python 바이트코드가 주기적으로 실행되어 핸들러가 발화할 수 있게 함. `main()` 에서 `win.show()` 직후 호출. `import signal`, `QTimer` import 추가.
- **파일**: `seer_gui.py` (import 2줄, `install_sigint` 12줄, `main` 1줄), `test_seer_gui.py` (`SigintShutdownTest` 2종)
- **상태**: 완료 — SIL 시뮬레이터 대상 실제 앱 구동 후 `kill -INT` 1 회로 정상 종료·traceback 0 확인, 전체 114 개 테스트 통과
