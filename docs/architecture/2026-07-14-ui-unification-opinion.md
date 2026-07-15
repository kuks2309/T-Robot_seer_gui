# 의견: GUI / 웹 UI 이중 개발 해소 — UI 단일화 방향

- 날짜: 2026-07-14
- 작성: 사용자 의견 기록 (Claude 정리)
- 상태: **의견 (Opinion)** — 결정 아님. 채택 시 별도 ADR(Architecture Decision Record) 로 승격.

## 의견 요지

같은 로직을 사용하는 로봇 인터페이스를 만들면서 GUI(Graphical User Interface / 그래픽 사용자 인터페이스)와
웹 UI(User Interface / 사용자 인터페이스)를 **각각 따로 만드는 것은 아닌 것 같다.**

React 나 Flutter 같은 단일 UI 기술로 만들어 **GUI 와 웹 UI 를 하나로 통일해야 할 것 같다.**

## 배경 — 현재의 이중 구조

TM 로봇 프로젝트가 GUI 는 PyQt, 웹 UI 는 React 로 만들어져 있고,
그것을 참고해서 만든 seer_gui 도 같은 패턴을 따라갔다:

| 프로젝트 | 데스크톱 GUI | 웹 UI |
|---|---|---|
| TM 로봇 | PyQt | React |
| SEER (본 프로젝트) | `T-Robot_seer_gui/seer_gui.py` (PyQt5) | `seer_client_web/` (React 19 + TypeScript) |

같은 기능의 화면(지도 캔버스, 조그 컨트롤, 상태 패널 등)이 PyQt 한 벌, React 한 벌로
**두 번 구현되어 있다.**

## 문제 — 2중 유지보수

GUI 가 변경되면 그에 맞게 웹 UI 도 변경해야 하는 **2중 문제**가 있다.
기능을 하나 추가하거나 고칠 때마다 두 코드베이스에 같은 작업을 반복해야 하고,
한쪽만 고치면 두 UI 의 동작이 어긋난다.

## 제안 방향

React 나 Flutter 같은 크로스플랫폼 UI 기술 **한 벌**로 데스크톱 GUI 와 웹 UI 를 통일한다.

- 웹: 브라우저에서 그대로 실행
- 데스크톱: 같은 코드를 데스크톱 래퍼(Tauri / Electron 등)로 감싸 PC(Personal Computer) 앱으로 실행

## 참고 — 2026-07-14 조사 시점의 관련 사실

의견 검토 시 참고할 현황 (이 저장소 및 인접 저장소 확인 결과):

1. **UI 자산이 실제로는 세 벌**이다:
   - `T-Robot_seer_gui/seer_gui.py` — PyQt5, SEER 프로토콜 TCP(Transmission Control Protocol) 직결
   - `seer_client_web/` — React 19 + MUI(Material UI) + Redux, `seer_web_bridge` 경유
   - `TRobotics_Client/` — React 19 + MUI + Redux + roslib, rosbridge 경유 ROS2 통신
2. 두 웹 클라이언트는 스택이 사실상 동일(React + TypeScript + MUI + Redux + Vite)하므로,
   통일 시 화면 컴포넌트를 공유하고 통신 어댑터(SEER 용 / ROS2 용)만 교체하는 구조가 가능하다.
3. 이 저장소는 이미 Qt-free 로직을 `seer_core/` 로 분리 중(프로토콜·캘리브레이션·SIL(Software-In-the-Loop) 인터록)
   — UI 통일 시 Python 로직은 브리지 뒤 백엔드로 재활용 가능하다.
4. 브라우저는 로봇과 raw TCP 직결이 불가하므로, 통일 후에는 웹/데스크톱 모두
   브리지(`seer_web_bridge`) 경유로 통신 경로를 일원화하는 것이 관리가 단순하다.
5. 실로봇 안전장치(미장악 로봇 명령 거부 등)는 UI 가 아니라 브리지/코어 계층에
   동일하게 존재해야 한다.

## 후속 (채택 시)

- 기준 기술 선정: 기존 React 자산 재활용 vs Flutter 신규 (기존 자산 규모상 React 우세 예상)
- seer_gui 기능 목록 대비 `seer_client_web` 현황 갭 분석
- 채택 결정은 별도 ADR 로 기록
