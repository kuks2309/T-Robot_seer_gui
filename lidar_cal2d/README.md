# 2D LiDAR Calibration (독립 실행, ROS 없음)

원본 `lidar_calibration_2d` UI (User Interface / 사용자 인터페이스) 에서 ROS 연동만 제거하고, 라이다 값을 SEER Robokit 1009 API (Application Programming Interface) 로 받도록 이식한 독립 실행 도구입니다. 후면 라이다를 전면 라이다에 ICP (Iterative Closest Point / 반복 최근접점) 로 정렬합니다.

## 준비

- Python 3, PyQt5, numpy, scipy
- 로봇과 같은 네트워크 (WiFi 등), 로봇 IP (Internet Protocol) 주소

## 실행

```bash
cd ~/Project/jsy/T-Robot_seer_gui/lidar_cal2d
python3 calibrate.py <로봇IP>          # 예: python3 calibrate.py <robot_ip>
```

- IP 는 **인자 필수**입니다. 생략하면 `usage` 만 출력하고 종료합니다.

## 화면 구성

- **왼쪽 캔버스**: 전면(front) · 후면(rear) 스캔을 위에서 본(top-down) 뷰. 휠 = 확대/축소, 드래그 = 이동.
- **오른쪽 패널**: Jog Front/Rear, Sensor Flip, ICP 파라미터, Regions, Run Calibration, Symmetry Review, Results.

## 사용 순서

1. **스캔 확인** — 실행하면 전면/후면 스캔이 캔버스에 뜹니다.
2. **`Load Initial TF`** — 로봇의 라이다 장착값(1009 install_info)을 Jog 스핀박스로 불러옵니다.
3. **Jog 로 대략 정렬 (선택)** — Jog Rear 의 `X / Y / Yaw` 를 조정해 후면 스캔을 전면에 대충 겹칩니다. 많이 뒤집혀 보이면 `Flip rear` 체크. (ICP 는 초기 정렬이 어느 정도 돼 있어야 잘 수렴)
4. **리전(ROI (Region Of Interest / 관심영역)) 추가** — `Add Region` 클릭 후 캔버스에서 두 모서리를 찍어 **전면·후면이 겹치는 벽/구조물** 영역을 감쌉니다. 여러 개 추가하면 정확도가 올라갑니다.
5. **`Run Calibration`** — 선택한 리전들에서 ICP 로 후면을 전면에 정렬합니다. Results 에 리전별 결과와 최종 보정값(dx·dy·dyaw, 대응거리)이 표시되고, Jog Rear 스핀박스가 보정값으로 갱신됩니다.
6. **결과 판단** — 대응거리(correspondence distance)가 작을수록(대략 < 0.02 m) 잘 맞은 것. 캔버스에서 후면(초록)이 전면(노랑) 벽에 잘 포개졌는지 확인.
7. **(선택) 대칭 검토** — `Check Symmetry` 로 전/후 대칭성 확인, `Mirror Front→Rear` 로 전면 기준 대칭 후면값 적용.
8. **저장 / 적용**
   - `Save Results` / `Save Current Jog` = 결과를 **YAML 파일로만 저장** (로봇 안 건드림).
   - `Apply & Broadcast` = **확인창 뜬 뒤** 후면 라이다 x·y·yaw 를 **로봇 모델에 업로드(4200)** → 실제 로봇 모델이 바뀝니다.

## 버튼 요약

| 버튼 | 동작 | 로봇 변경 |
|---|---|---|
| Load Initial TF | 장착값 불러오기 (1009) | 없음 |
| Add / Remove / Clear Region | 리전 편집 | 없음 |
| Run Calibration | ICP 정렬 (계산만) | 없음 |
| Check Symmetry / Mirror | 대칭 검토·적용 | 없음 |
| Save Results / Save Current Jog | YAML 저장 | 없음 |
| **Apply & Broadcast** | **모델 업로드 (4200)** | **있음 (확인창)** |

## 팁

- **처음 많이 어긋나 있으면**: `Max corr. dist` 를 크게(0.5~1.0 m) 올려 Run → 대충 맞으면 0.2~0.3 으로 낮춰 다시 Run (coarse→fine, 두세 번 반복).
- **"did not converge"**: `Min correspondences` 를 20~10 으로 낮추거나 리전을 겹침이 많은 곳으로 다시.
- **로봇 위치**: 양쪽 라이다에 **공통으로 보이는 벽/기둥**이 많은 곳에 두면 정확도가 올라갑니다.
- 적용(4200) 전에 **Save 로 값을 파일에 남겨** 두면 되돌리기 쉽습니다.
