# T-Robot CAN 통신 이상 보고 (2026-07-23~24 밤샘 감시)

- **로봇**: Foil_A082 (192.168.44.82, RBK v3.4.5.22)
- **감시 도구**: seer_gui 상태 모니터(1초 주기 폴링) + anomaly watchdog
  (이상 발생 시각 + 전후 로그 4줄 자동 기록)
- **근거 로그**: `log/anomaly_20260723.log`(1,431건),
  `log/anomaly_20260724.log`(1,873건)
- **작성**: 2026-07-24, Claude (세션 2b5c6a78) — 수치는 위 로그에서
  기계 집계(✓)

## 발생 개요

- **발생 구간**: 7/23 **23:13:23** ~ 7/24 **01:05:31** (약 1시간 52분
  집중), 이후 07:02 관측 종료 시점까지 재발 없음 (monitor gap 수 건 제외)
- **총 이상 기록**: 3,304건 (로봇 자체 알람 1050 기준, 발생·해제 포함)
- **로봇 상태**: 발생 당시 **정지 상태**(`is_stop: true`, 속도 0) —
  주행 부하와 무관

## 검출된 오류 (RAISED 발생 횟수순, 두 파일 합산)

| 알람 코드 | 내용 | 발생 |
|---|---|---|
| 54022 | **CAN1 버스 에러** — Acknowledgement error "**check CAN router**"(250회), Bit Recessive(183회), Bit Dominant(104회), Stuff error(7회) | 544회 |
| 52106 | **odo data lost** — 오도메트리(주행거리) 데이터 유실 | 408회 |
| 54301 | Motor is calibrating — 통신 복구 후 모터 재캘리브레이션 | 347회 |
| 52111 | **모터 응답 타임아웃** — **Motor[1][2][3][4] 4개 동시** 302회, Motor[1]만 24회, Motor[1][2] 16회, Motor[1][2][3] 2회 | 344회 |
| 55602 | vibration occurs when robot is stationary | 3회 |
| 54014 | motor following warning | 3회 |

## 오류 연쇄 (매번 동일 패턴, 수 초 간격 반복)

```
CAN1 버스 에러 (Ack/Bit error)
 → 모터 응답 타임아웃 (대부분 4개 모터 동시)
 → ~0.12초 뒤 odo data lost (오도메트리 유실)
    (예: 00:00:38.942 Motor timeout → 00:00:39.061 odo data lost)
 → 수 초 내 자동 복구 + 모터 재캘리브레이션 → 다시 반복
```

## 판단

- 소프트웨어(GUI/Robokit 설정)가 아닌 **하드웨어성 CAN 버스 간헐 장애**
- **4개 모터 동시 타임아웃이 압도적(302/344회)** → 개별 모터·개별
  케이블이 아니라 **CAN 공용 구간(라우터·버스 배선·종단저항·노이즈)**
  문제
- 알람 원문이 "check CAN router"를 직접 지목
- 참고 정황: 컨트롤러 온도 62.0~62.3°C로 일정, 위치추정 신뢰도
  0.92 유지(끊김이 짧아 자동 복구), 1040 `err` 플래그는 계속 False
  (알람으로만 보고되는 수준의 순간 단절)

## 권고 조치

1. CAN 라우터~드라이버(TONGY) 간 **커넥터/배선 접촉** 점검 — 공용 구간
   우선
2. CAN 버스 **종단저항** 확인
3. 7/23 23:13~7/24 01:05 시간대의 로봇/주변 작업·장비 가동 여부 확인
   (재현 조건 특정)
4. 다음 감시는 push 모드(19301)로 — 로봇 자체 판정 필드
   (loc_state·driver_emc)까지 수집됨

## 이상 항목 로그 예시 (원본)

```
=== 2026-07-24 01:05:05  alarm RAISED warnings:54022: [2026-07-24T01:05:23.785+0900] CAN1 new error:0x30, count:128,Acknowledgement error,check CAN router
=== 2026-07-24 01:05:05  alarm RAISED errors:52111: [2026-07-24T01:05:23.827+0900] Motor[1] response timeout.
=== 2026-07-24 01:05:06  alarm RAISED warnings:54301: [2026-07-24T01:05:24.656+0900] Motor is calibrating
```

각 항목의 전후 4줄(당시 pose/속도/모터/IMU(Inertial Measurement Unit)
상태)은 anomaly 로그 파일 본문 참조.
