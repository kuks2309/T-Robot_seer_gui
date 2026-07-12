# 2026-07-11 T-Robot_seer_gui 개발 기록

독립 실행형 로봇 조작 UI (User Interface / 사용자 인터페이스) `T-Robot_seer_gui` 의 기능 구현 · 버그 수정 누적 기록입니다. 최신 항목이 위에 오도록 관리합니다.

## 개요

`T-Robot_seer_gui` 는 기존 T-AMR (Autonomous Mobile Robot / 자율주행 이동로봇) ROS UI 와 독립적인 PyQt5 데스크톱 애플리케이션입니다. SEER Robokit TCP/IP API (Transmission Control Protocol / Internet Protocol, Application Programming Interface) 로 로봇과 직접 통신하며, 실제 로봇 없이 검증할 수 있도록 SIL (Software-In-the-Loop / 소프트웨어 인 더 루프) 시뮬레이터를 함께 제공합니다.

- 검증 근거: `references/seer/robokit-api/` 추출 API 문서
- 테스트: `test_seer_gui.py`, `test_sil.py`, `test_robokit_client.py` (총 45개, 전부 통과)

## 구성 파일

| 파일 | 역할 |
|---|---|
| `robokit_client.py` | `RobokitClient` — 16바이트 헤더 + JSON 본문 wire 프로토콜, 소켓 재연결 복구 |
| `robokit_sim.py` | `SimRobot` / `SimServer` — 실제 포트 · 실제 프로토콜을 말하는 SIL 시뮬레이터 |
| `seer_gui.py` | PyQt5 UI 본체 (탭 5개, 지도 렌더링, 워커 스레드) |
| `maps/Foil_A082.model.json`, `maps/260709_test.smap` | 실제 로봇에서 내려받은 모델·지도 파일 (API 1500 / 4011) |

## 프로토콜 요약

- 헤더: 16바이트 big-endian (0x5A, 버전 0x01, serial uint16, dataLen uint32, apiNo uint16, reserved 6바이트) + JSON 본문
- 응답 번호 = 요청 번호 + 10000
- 포트: 19204 상태 / 19205 제어 / 19206 내비게이션 / 19207 설정 / 19210 기타

## UI 구성

탭 순서: **Map → Model → Task Chain → Robot Status → Log**

### Map 탭

- 노드 간 내비게이션: 재측위(2002) → 폴링(1021) → 확정(2003) → 경로 주행(3051) → 폴링(1020)
- 지도 클릭-드래그로 재측위 지점 · 방향 지정 (2002)
- 노드를 로봇 모델의 실제 footprint 크기 + 회전반경으로 그림 (노드 = 외곽선, 실제 로봇 = 채워진 빨강). 노드 회전반경 점선은 로봇 회전반경 선 스타일과 일치
- 라이다(1009) 표시: **기본 ON**, 전면 · 후면 라이다를 연한 색으로 구분 (연분홍/살몬 + 연청록/시안). RoboShop 맵처럼 로봇을 꼭짓점으로 하는 **반투명 부채꼴 채움** + 실제 반사점 dot 을 라이다별 색으로 표시
- 로봇 실제 경로(1020 `finished_path` / `unfinished_path`)로 경로 하이라이트
- 최고 속도(`max_speed`) · 최고 회전속도(`max_wspeed`) 지정 (화면 표시는 deg/s, 전송은 rad/s)
- **맵 Push/Pull**: `Pull Map` = 로봇 현재 맵을 다운로드(4011)해 로컬 `.smap` 파일로 저장, `Push Map` = 로컬 `.smap` 파일을 로봇에 업로드·적용(4010) 후 화면 재로드. SIL 시뮬레이터도 4010 저장 → 4011/1301 반영으로 왕복 검증 가능
- **맵핑(SLAM)**: `Start Mapping`(6100) → RoboShop 형태의 "Configure Mapping Parameters" 다이얼로그(laser distance·resolution·update step·loop closure 등, 기본값 RoboShop 동일) → 조그로 주행하며 스캔 → `Complete Scan`(6101 종료 + 1025 폴링으로 완성 맵 수신) → `Save`(.smap 저장) / Push(4010 적용). 주의: 6100 문서에는 `slam_type`/`real_time`만 있고, 다이얼로그 상세 파라미터는 RoboShop 호환용으로 함께 전송(로봇이 무시할 수 있음, 코드에 명시). SIL 도 6100/6101/1025 처리 → 종료 시 현재 맵을 결과 맵으로 반환해 전체 흐름 검증
- **위치추정 신뢰도(confidence)**: 1004 응답의 `confidence`(0~1, 맵-레이저 정합도)를 하단 상태바에 "loc 0.97"로 색상 표시(초록≥0.7 / 주황≥0.4 / 빨강<0.4) + Robot Status 탭에도 표기. RoboShop 하단바의 신뢰도 수치와 동일한 의미
- **노드/경로 편집**: `Edit map` 체크 시 맵 위에서 직접 편집 — 빈 곳 클릭=노드 추가(자동 명명 LM<n>), 클릭=선택, 드래그=이동(연결된 엣지 끝점도 따라옴), Shift+다른 노드 클릭=경로(엣지) 양방향 토글, Delete=노드+엣지 삭제. `Save Map`=편집본 `.smap` 저장, `Apply (Push)`=로봇에 적용(4010). 편집은 raw smap(`advancedPointList`/`advancedCurveList`) 사본에 순수 함수(`smap_add_station`/`smap_move_station`/`smap_delete_station`/`smap_toggle_edge`)로 반영. Jog·Relocate·Edit 모드는 상호 배타

### Model 탭

RoboShop 의 Model 화면과 유사한 형태로 로봇 모델(1500 다운로드 / 4200 업로드)을 표시 · 편집합니다.

- 툴바 순서: Load · Save · Upload(적용 4200) · Download
- 표시 항목: 로봇 이름, 섀시 크기, 회전반경, 라이다별 설정 (id, x, y, z, yaw, step)
- **바퀴 위치**: `motor` deviceType 의 구동/조향 모터(FrontWalk·RearWalk·FrontSteer·RearSteer 등)를 파싱(`wheels_from_model`)해 그래픽 뷰에 타이어로 표시, 좌측 목록에서 선택 시 강조 + x·y·yaw 편집(각 모터의 `basic` arrayParam 에 write-back)
- 입력 항목은 값 우측 정렬 · 행 압축 · 상단 정렬. 편집 시 모델에 write-back, Upload 시 적용
- 좌측 목록(섀시 + 라이다) · 중앙 `ModelView` 그래픽 · 우측 편집 패널

### Jog (수동 주행)

매핑(SLAM) 등에서 로봇을 손으로 몰기 위한 open-loop 수동 주행입니다. Map 탭에 통합되어 있습니다(별도 탭 없음).

- **Map 탭 `Jog mode` 체크**: 지도를 보며 **키보드**로 조종 (`W/↑` 전진, `S/↓` 후진, `A/←` 좌회전, `D/→` 우회전, `Q/E` 횡이동). `jog speed`/`jog rot` 로 속도 조절
- 명령: 각 방향은 open-loop(2010)를 `duration` 400 ms 로 **눌림 유지 중 ~5 Hz 재전송** → 버튼/키를 놓거나 UI 가 죽으면 로봇이 스스로 정지. 놓으면 정지(2000)
- **키보드 오작동 방지(안전)**: 키보드 처리는 **맵 뷰가 직접** 담당하므로, **맵에 포커스가 있을 때만** 조그가 동작한다(입력창·다른 탭이 포커스를 쥐면 키가 맵으로 오지 않아 구조적으로 차단). 모델 이름 `ws_11` 입력 중 `w` 로 전진해 버리는 사고 원천 차단. 맵 밖 클릭 · 탭 전환(포커스 아웃) · Jog mode 해제 시 즉시 정지. Jog mode 체크 시 맵에 자동 포커스
- open-loop 주행은 진행 중 내비 작업을 취소함(API 명세)
- SIL 시뮬레이터도 2010/2000 을 처리하고 속도를 pose 에 적분 → 지도에서 실제로 움직임

### Calibration 탭 (2D LiDAR)

센서 캘리브레이션 탭(서브탭 구조). 첫 서브탭 **2D LiDAR** 는 후면 라이다를 전면 라이다에 SVD (Singular Value Decomposition / 특이값 분해) 기반 ICP (Iterative Closest Point / 반복 최근접점) 로 정렬합니다. **ROS 미사용** — T-AMR `lidar_calibration_2d` 패키지의 순수 알고리즘(icp/tf)만 이식하고, 스캔은 SEER 1009 API 로 받습니다.

- 알고리즘: `lidar_cal2d/icp_algorithm.py`(mutual-NN (Nearest Neighbor / 최근접 이웃) + SVD `align_svd_icp`), `lidar_cal2d/tf_calculator.py`(`transform_points_2d` flip 포함, `compute_symmetry_info` / `mirror_front_to_rear`, MAD (Median Absolute Deviation / 중앙값 절대편차) outlier). 1009 beams(각도 deg·거리 m) → 로컬 점 변환은 브리지에서 처리
- **원본 UI 그대로 임베드**: `lidar_cal2d/` 에 원본 `lidar_calibration_2d` 패키지를 ROS 만 빼고 이식(캔버스 `scan_canvas.py`, 리전 `region_manager.py`, ICP `icp_algorithm.py`, tf `tf_calculator.py`, 엔진 `calibration_engine.py`, `.ui` 레이아웃, 윈도우 `calibration_window.py`). 독립 실행: `lidar_cal2d/calibrate.py <ip>` (라이다 = SEER 1009 API, ROS 토픽 아님)
- `calibration_tab.py`: T-Robot_seer_gui 본 UI 의 Calibration 탭이 이 **원본 윈도우를 그대로 임베드**. 스캔은 `WorkerScanBridge`(SeerScanBridge 호환 어댑터)가 본 UI 워커의 `lasers_raw`(1009)로 먹임. 리전·대칭·Save(YAML)·전 컨트롤 원본 동일
- 워커: `lasers_raw`(1009) 시그널 — Calibration 탭이 열려 있을 때만 방출(`set_calib`); `apply_calib_rear` 명령 — 모델 다운로드(1500) → 후면 라이다 write-back → 업로드(4200)
- Apply(원본 "Apply & Broadcast"): ROS TF broadcast 대신 **모델 업로드(4200)로 대체 + 확인창 추가**(바로 업로드 방지). Save Results/Current Jog 는 YAML 저장만(로봇 불변)
- 초기 jog 는 각 라이다 `install_info`(x·y·yaw deg·upside) 에서 로드
- 의존성: numpy, scipy(KDTree)
- SIL: 시뮬레이터 1009 가 전/후 2개 라이다를 반환하므로 캔버스 · 리전 · ICP 흐름 검증 가능

### Task Chain 탭

- 작업 체인(3066), 일시정지 · 재개(3001/3002), 취소(3003)
- **노드별 대기시간(`wait`)**: 노드마다 도착 후 대기 초를 지정 → 3066 각 항목의 `duration`(도착 후 대기, ms)으로 전송. 자동 삽입된 중간 경유 노드에는 적용되지 않고 사용자가 고른 노드에만 적용
- **독립 Wait 스텝**: `Wait` 버튼으로 제자리 대기 스텝을 추가. 앞에 이동이 없으면 `id=SELF_POSITION`(제자리) `duration` 세그먼트로 선두 전송, 이동 뒤면 현재 위치 노드의 `duration` 에 합산
- **루프(반복)**: `Loop` 체크 + 횟수(`0 = ∞`). 3066 자체에는 체인 반복 필드가 없어 클라이언트 측 구현 — 체인 완료(`TASK_COMPLETED`) 감지 시 새 task_id 로 재전송, 취소 · 실패 시 루프 해제
- SIL 시뮬레이터도 `duration` 대기를 실제로 재현(노드 도착 후 해당 초만큼 정지 후 다음 leg 진행, 선두 · 제자리 대기 포함) — SIL 에서도 대기 · 루프를 눈으로 검증 가능

### Robot Status 탭

- 약 5초 주기 자동 갱신 + 수동 Refresh 버튼
- 명령권(제어락) 3-상태 버튼: none(기본) / mine(초록 "Release Control") / other(주황 "Seize Control (held by X)") — 다른 곳에서 선점 중이면 표시
- 연결 실패 시 안내 배너 표시 (WiFi 연결 상태 / T-drive 전원 / Safety 비상정지 버튼 확인)

### Log 탭

- 송수신 이벤트 라이브 로그

## 사용 API

| API | 용도 |
|---:|---|
| 1000 | 로봇 정보 |
| 1004 | 위치(+`confidence` 신뢰도) |
| 1009 | 라이다 |
| 1025 | 스캔(SLAM) 상태 · 결과 맵 |
| 1012 | 소프트 비상정지 상태 |
| 1020 / 1021 | 내비게이션 · 재측위 상태 폴링 |
| 1060 | 제어권 소유자 조회 |
| 1500 | 로봇 모델 다운로드 |
| 2000 / 2010 | open-loop 정지 · 수동 주행(조그) |
| 2002 / 2003 | 재측위 요청 · 확정 |
| 3001 / 3002 / 3003 | 일시정지 · 재개 · 취소 |
| 3051 | 경로 주행 |
| 3066 | 작업 체인 |
| 4005 / 4006 | 제어락 획득(seize) · 해제 |
| 4010 / 4011 | 맵 업로드(push) · 다운로드(pull) |
| 4200 | 로봇 모델 업로드(적용) |
| 6004 | 소프트 비상정지 |
| 6100 / 6101 | SLAM 맵 스캔 시작 · 종료 |

## 제어락(명령권) 동작 정리

- 제어락은 컨트롤러 간 **상호배제** 용도이며, 잠금 해제 상태에서 주행의 전제조건은 아닙니다.
- 다른 컨트롤러(예: 다른 PC 의 RoboShop)가 제어락을 쥐고 있으면 `goto` 가 FAILED 되고, 일시정지된 작업이 CANCELED 됩니다.
- 사용자 확인: seize 로 제어락을 쥐고 있으면 pause/resume 이 정상 동작.

## 버그 수정

### SIL 주행 경로가 실제 로봇과 다름 (대각선으로 질러감)

- 증상: 조그로 로봇을 경로 밖으로 옮긴 뒤 노드로 보내면, 가까운 노드로 갔다가 경로를 따라가지 않고 대각선으로 질러감. 실제 로봇과 경로가 달랐음
- 원인: (a) 시뮬레이터가 낡은 `current_station` 기준으로 경로를 계획, (b) 노드 사이를 직선으로만 이동하며 첫 노드를 "이미 있다"고 가정해 건너뜀, (c) 조그가 `current_station` 을 갱신하지 않음
- 수정: 3051/3066 모두 **로봇의 실제 위치에서 가장 가까운 노드**를 시작점으로 계획하고, 노드에서 벗어나 있으면 **그 노드로 먼저 복귀 후** 경로 그래프를 따라가도록 변경(`_nearest_station`, off-node 판정 0.05 m). 조그 중·정지 시 `current_station` 을 최근접 노드로 갱신 → UI 가 짜는 체인 시작점도 정상화. 노드 위에 있을 때는 기존처럼 0-길이 leg 없이 바로 다음 노드로

### TCP 스트림 desync 복구

- 증상: 실제 로봇에서 타임아웃 후 `bad sync byte 0x7B`, `serial mismatch` 발생
- 원인: 응답을 다 받지 못한 소켓을 재사용하여 스트림 정렬이 깨짐
- 수정: `call()` 에서 송수신을 try/except 로 감싸고, `(OSError, RobokitError, ValueError)` 발생 시 `_drop(role)` 으로 소켓을 닫고 잊은 뒤 재발생시켜 다음 호출에서 깨끗이 재연결. 수동 Reconnect 버튼도 추가

### 라이다 좌표 오정렬

- 증상: 실제 로봇에서 라이다 점이 흩어지고 줄무늬로 표시
- 원인 및 수정:
  1. 무반사 빔(거리 0 또는 최대거리 근처) 건너뜀
  2. `upside` 처리 (스캔 뒤집힘)
  3. **핵심** — 설치 `yaw` 값이 도(degree) 단위(실측 -45.57, 134.80)인데 라디안으로 더하고 있었음. `math.radians(yaw)` 로 수정

### 일시정지 → 재개 미동작

- 진단: UI 버그가 아님. 로봇이 SUSPENDED 후 즉시 CANCELED 되는 것은 다른 PC 의 RoboShop 이 제어락을 쥐고 있었기 때문
- 부수 수정: 버튼 상태를 로컬 플래그가 아닌 로봇의 `task_status` 에서만 도출하도록 리팩터링(경쟁 상태 제거)

### Download 버튼 무반응

- 원인: 버튼이 소켓만 재연결하는 `reconnect` 에 연결되어 있었고 모델 fetch 는 연결 시 한 번만 실행됨
- 수정: 전용 `download_model` 명령 추가, 연결 시와 버튼 클릭 시 `_fetch_model` 재사용

### 시뮬레이터 업로드 무반영

- 원인: `_h_upload_model` 이 모델을 저장하지 않아 업로드 → 다운로드 왕복이 안 됨
- 수정: 업로드 시 `self.model = data` 로 저장 (yaw -45→90 반영 확인)

## 미해결 사항

- 배터리 표시 이슈: 1007 이 기본 `battery_level 0.99`(전압 -0.0)를 반환. 로봇 측 데이터 문제로 판단. 사용자 지시로 추가 조사 중단.

## 실행 방법

`usage/README.md` 참조.
