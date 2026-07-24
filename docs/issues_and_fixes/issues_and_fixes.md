# 이슈 및 수정 기록 (Issues and Fixes)

프로젝트에서 발생한 이슈의 진단·원인·해결을 최신순으로 기록한다.

---

## 2026-07-24

### [Fix] seer_sim 기동 실패 `OSError: [Errno 98] Address already in use` — 이전 세션 잔존 시뮬레이터의 포트 점유

- **문제**: `python3 seer_sim.py --smap maps/20260722_133445.smap` 기동 시
  `SimServer.start()` 의 `srv.bind()` 에서 Errno 98 로 즉사
  (`seer_sim.py:912`).
- **원인**: 코드 버그 아님. 이전 Claude 세션이
  `~/Downloads/AMR_seer_stack/T-Robot_seer_gui2/` 에서 띄운 구
  `seer_sim.py`(PID 870303)가 Robokit 포트 19204~19210 을 계속 점유.
  같은 세션의 부속 프로세스(seer_web_bridge 서버, vite dev 서버)도 잔존.
  시뮬레이터 포트는 고정이며 CLI 에 포트 변경 옵션이 없다.
- **해결**: 사용자 승인(전부 종료) 후 구 스택 5개 프로세스(sim·bash
  래퍼·web bridge 부모/자식·vite/esbuild) kill → `ss -tln` 으로
  19204~19210 전부 해제 확인. 이후 재실행하면 정상 기동.
- **재발 방지 메모**: 세션 종료 시 background 로 띄운 sim/bridge 는 남을
  수 있다. 기동 전 점유 확인: `pgrep -af seer_sim` /
  `ss -tln | grep 192`.
- **상태**: 해결(2026-07-24). 코드 변경 없음(환경 정리).

### [Diagnosis] 실로봇 CAN 버스 간헐 단절 — 모터 응답 타임아웃·odo 데이터 유실 (하드웨어)

- **문제**: 밤샘 감시(anomaly watchdog, 폴링 모드)에서 로봇 자체 알람이
  대량 검출됨. `log/anomaly_20260723.log`(1,431건)·
  `log/anomaly_20260724.log`(1,873건), 23:00~01:00 집중(23시 717·00시
  871·01시 61건), 02시 이후에는 monitor gap 몇 건 외 조용.
- **검출된 알람 체인** (로봇 발행, 1050):
  1. `54022` CAN1 에러 — "Acknowledgement error, **check CAN router**"
     (151회), "Bit Recessive error"(101회), "Bit Dominant error"(89회)
     — CAN 물리 계층 에러
  2. `52111` "Motor[1][2] / Motor[1][2][3][4] response timeout"
     (164회 발생) — 걷기 모터(FrontWalk/RearWalk) 또는 **4개 모터 동시**
     타임아웃
  3. `52106` "odo data lost" (210회 발생/해제 반복) — 모터 타임아웃
     ~120ms 뒤 발생 (00:00:38.942 → 00:00:39.061 예시)
- **핵심 정황 증거**:
  - `is_stop: True`, 속도 0 — **정지 상태에서 발생**, 주행 부하와 무관
  - 4개 모터 동시 타임아웃 다수 — 개별 모터/케이블이 아니라 **CAN1 버스
    전체(라우터·종단저항·배선·노이즈)** 문제
  - `controller_temp` 62.0~62.3°C 지속
  - 1040 `err` 플래그는 계속 False, confidence 0.92 유지 — 짧은 단절 후
    자동 복구가 반복되는 간헐 장애
- **판단**: 소프트웨어(GUI) 문제 아님. TONGY 휠 드라이버 CAN 통신의
  하드웨어성 간헐 단절. 알람 원문의 "check CAN router" 권고와 Bit
  에러 패턴상 종단저항/배선 접촉/노이즈 계열 유력. 23~01시 집중 원인은
  미확인(당시 로봇 활동 여부 확인 필요).
- **후속**: ① CAN 배선·커넥터·종단저항 점검(벤더 트러블슈팅 절차),
  ② 재현 시 push 모드(19301)로 loc_state·driver_emc 포함 재수집,
  ③ 23~01시 활동 이력 대조.
- **상태**: 진단 완료 — 하드웨어 점검 대기. GUI 감시 체계는 의도대로
  동작 확인(발생·해제 시각 + 전후 4줄 기록).
- **상세 보고서**: [2026-07-24_can-bus-error-report.md](2026-07-24_can-bus-error-report.md)
  (두 파일 합산 집계·오류 연쇄·권고 조치)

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
