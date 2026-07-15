# T-Robot_seer_gui 문서

SEER Robokit TCP/IP API (Transmission Control Protocol / Internet Protocol, Application Programming Interface) 로 로봇을 조작하는 독립 PyQt5 UI (User Interface / 사용자 인터페이스) `seer_gui.py` 의 프로젝트 문서 진입점입니다.

## 진입점

| 폴더 / 문서 | 역할 |
|---|---|
| [usage/](usage/README.md) | 설치 · 실행 · SIL 사용법 |
| [architecture/](architecture/README.md) | 구조 · 설계 방향 (의견 · 검토 자료, 결정은 adr/) |
| [code_updates/](code_updates/README.md) | 코드 변경 · 개발 기록 (시간 누적, 최신 위) |

## 관련 자산

- API 명세: [../../references/seer/robokit-api/README.md](../../references/seer/robokit-api/README.md) — SEER Robokit API Protocol 위키 추출본
- 코드: `../seer_gui.py`, `../seer_client.py`, `../seer_sim.py`
- 테스트: `../test_*.py` (SIL (Software-In-the-Loop / 소프트웨어 인 더 루프) 포함)
