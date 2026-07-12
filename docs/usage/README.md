# 설치 · 실행

`T-Robot_seer_gui` UI (User Interface / 사용자 인터페이스) 와 SIL (Software-In-the-Loop / 소프트웨어 인 더 루프) 시뮬레이터 실행 방법입니다.

## 의존성

- Python 3, PyQt5

## UI 실행

로봇 IP (Internet Protocol) 주소를 인자로 넘기거나, 생략하면 실행 시 입력창이 뜹니다.

```bash
# 실제 로봇에 연결
python3 seer_gui.py <robot_ip>

# IP 생략 시 입력 대화상자
python3 seer_gui.py
```

## SIL 시뮬레이터 실행

실제 로봇 없이 검증할 때 사용합니다. 실제 포트 · 실제 wire 프로토콜을 그대로 말합니다.

```bash
# 기본 실행
python3 robokit_sim.py

# 실제 SEER .smap 지도를 4011 로 서빙, 실제 모델 JSON 을 1500 으로 서빙
python3 robokit_sim.py --smap maps/260709_test.smap --model maps/Foil_A082.model.json
```

시뮬레이터를 띄운 뒤 다른 터미널에서 UI 를 localhost 로 연결합니다.

```bash
python3 seer_gui.py 127.0.0.1
```

### 시뮬레이터 옵션

| 옵션 | 기본값 | 설명 |
|---|---|---|
| `--speed` | 0.5 | 주행 속도 (m/s) |
| `--reloc-time` | 1.5 | 재측위 소요 시간 (s) |
| `--old-rbk` | off | 구형 RBK 응답 형식 |
| `--map` | — | `{station: [x, y], ...}` JSON 지도 |
| `--smap` | — | 실제 SEER `.smap` 파일 (4011 로 서빙) |
| `--model` | — | 실제 로봇 모델 JSON (1500 으로 서빙) |

## 테스트

```bash
python3 -m pytest test_seer_gui.py test_sil.py test_robokit_client.py -q
```
