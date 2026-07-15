# ADR(Architecture Decision Record): 2D LiDAR 캘리브레이션 로직의 seer_core 편입

- 날짜: 2026-07-13
- 상태: Accepted
- 결정자: 사용자 승인 (대화 중 구조·독립실행 제거 확정)

## 배경

`lidar_cal2d/`는 ROS2 `lidar_calibration_2d`의 독립 실행 이식본으로, GUI는
`calibration_tab.py`가 `sys.path.insert`로 이 폴더를 통째로 물고
`CalibrationUIWindow`를 탭에 박아넣는 방식이었다. 계산 코어(ICP·TF 수학·
영역·엔진)와 UI가 한 폴더에 섞여 있고 패키지 구조(`__init__.py`)도 없어,
PyQt5와 무관한 소비자(seer_web_bridge)가 재사용할 수 없었다.

## 결정

1. **계산 로직 → `seer_core/calib/`** (신규 서브패키지, Qt-free 불변조건 준수)
   - `icp_algorithm.py`, `tf_calculator.py`: 그대로 이동 (원래 Qt-free).
   - `calibration_engine.py`: `QObject`/`pyqtSignal` 제거 — 진행·결과·오류
     통지는 생성자 주입 콜백(`on_region_result`/`on_complete`/`on_error`/
     `on_progress`)으로 대체. 알고리즘(MAD 이상치 제거, 병합 프레임 ICP
     집계)은 변경 없음.
   - `region_manager.py`: `QColor` → `(r, g, b)` 튜플, `regions_changed`
     시그널 → `on_changed` 콜백. 필터·팔레트 로직 변경 없음.
   - `seer_core/__init__.py`는 `calib`를 **eager import 하지 않는다** —
     `icp_algorithm`이 scipy에 의존하므로, calib를 안 쓰는 소비자(웹
     브리지 등)에게 scipy를 강요하지 않기 위해 명시적
     `from seer_core.calib import ...`만 허용.
2. **GUI → `seer_gui_calib/`** (신규 패키지: `calibration_window.py`,
   `scan_canvas.py`, `calibration_main.ui`)
   - `sys.path` 꼼수 제거, 정상 패키지 import.
   - 엔진 콜백 → Qt 시그널 브릿지(`_EngineSignals`)로 감싸 기존과 동일하게
     워커 스레드 → GUI 스레드 queued 전달을 유지.
   - `SeerScanBridge` 의존 제거: 좌표 변환은 `seer_core.calib.
     transform_points_2d` 직접 호출, 스캔 공급은 주입된 브리지 객체
     (덕 타이핑 — `calibration_tab.WorkerScanBridge`)로 유지.
3. **독립 실행 제거**: `lidar_cal2d/` 폴더 삭제 (`calibrate.py`,
   `seer_scan_bridge.py` 포함). 캘리브레이션 진입은 seer_gui의
   Calibration 탭 단일 경로.

## Rollback Plan

git 리버트로 원복 가능(파일 이동+수정만, 영속 상태·스키마·펌웨어 변경
없음). 독립 실행이 다시 필요하면 삭제 커밋 이전에서 `lidar_cal2d/`를
복원한다.

## 영향

- 공개 표면: `seer_core.calib.*` 신설, `lidar_cal2d.*` 및
  `calibrate.py` 진입점 제거, `CalibrationEngine`·`RegionManager`
  시그니처 변경(시그널 → 콜백).
- 후속: seer_web_bridge가 `seer_core.calib`를 import해 웹 캘리브레이션
  구현 가능(본 ADR 범위 밖).
