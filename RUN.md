========================================
 Robokit 네비게이션 UI 실행 명령어 모음
========================================

프로젝트 폴더: ~/Project/jsy/T-Robot_seer_gui


────────────────────────────────────────
[A] 실로봇에 연결해서 UI 켜기
────────────────────────────────────────
cd ~/Project/jsy/T-Robot_seer_gui
python3 seer_gui.py <로봇IP>

예)
python3 seer_gui.py <robot_ip>

# IP 없이 켜면 입력창이 뜸
python3 seer_gui.py


────────────────────────────────────────
[B] SIL 테스트 (로봇 없이, 시뮬레이터로) — 터미널 2개
────────────────────────────────────────

# 터미널 1 : 시뮬레이터 (실제 지도 + 실제 로봇 모델로 실행)
cd ~/Project/jsy/T-Robot_seer_gui
python3 robokit_sim.py --smap maps/260709_test.smap --model maps/Foil_A082.model.json --speed 1.0

# 터미널 2 : UI (시뮬레이터에 연결)
cd ~/Project/jsy/T-Robot_seer_gui
python3 seer_gui.py 127.0.0.1

# 시뮬레이터 옵션:
#   --speed 1.0        이동 속도 (m/s)
#   --reloc-time 1.5   재위치 걸리는 시간 (초)
#   --old-rbk          구버전 로봇 흉내 (2003 확정 필요)
#   --smap <파일>      실제 지도 파일 서빙 (4011)
#   --model <파일>     실제 로봇 모델 서빙 (1500) → Model 탭/맵 footprint 반영


────────────────────────────────────────
[C] 시뮬레이터 이미 켜져 있을 때
────────────────────────────────────────
# "Address already in use" 나면 시뮬레이터가 이미 떠있는 것.
# 그럴 땐 UI만 켜면 됨:
cd ~/Project/jsy/T-Robot_seer_gui
python3 seer_gui.py 127.0.0.1

# 시뮬레이터 실행중인지 확인:
ss -ltn | grep 19204

# 시뮬레이터 강제 종료:
pkill -f robokit_sim.py


────────────────────────────────────────
[D] 2D 라이다 캘리브레이션 (독립 실행, ROS 없음)
────────────────────────────────────────
# 원본 lidar_calibration_2d UI를 ROS만 빼고 그대로 독립 실행.
# 라이다는 SEER 1009 API로 받고, 결과는 모델(4200)에 반영.
cd ~/Project/jsy/T-Robot_seer_gui/lidar_cal2d
python3 calibrate.py <로봇IP>          # 예: python3 calibrate.py <robot_ip>
# IP 없이 켜면 입력창이 뜸: python3 calibrate.py
#
# 사용: (스캔 뜨면) Load Initial TF → 겹치는 영역에 Add Region 여러 개
#       → Run Calibration → Results 확인 → Apply(모델 4200) / Save Results(YAML)
#       Check Symmetry / Mirror Front→Rear 로 대칭 검토
#
# (참고) T-Robot_seer_gui 본 UI의 Calibration 탭도 이 원본 UI를 그대로 임베드함
#        (라이다는 본 UI 워커의 1009 스트림으로 먹임). 독립 실행은 위 calibrate.py.


────────────────────────────────────────
[E] 테스트 실행 (자동 검증)
────────────────────────────────────────
cd ~/Project/jsy/T-Robot_seer_gui
QT_QPA_PLATFORM=offscreen python3 -m unittest discover -p "test_*.py"


────────────────────────────────────────
UI 사용법 요약
────────────────────────────────────────
탭 6개 (Map / Model / Task Chain / Calibration / Robot Status / Log):
 - Map         : 노드 클릭 → 그 노드로 이동 (로봇이 알아서 경로 계산, 3051)
                 휠=확대/축소, 드래그=지도 이동
                 라이다(1009) 기본 표시 ON — 전면=핑크/후면=청록 부채꼴+점
                 Relocate mode 체크 후 지도 클릭-드래그 = 재측위(2002)
                 노드는 로봇 모델 크기(footprint)+회전반경으로 그려짐
                 Pull Map = 로봇 현재 맵을 .smap 파일로 저장 (4011)
                 Push Map = 로컬 .smap 파일을 로봇에 올려 적용 (4010)
                 Start Mapping = SLAM 스캔 시작(6100). 파라미터 창 뜬 뒤
                   조그로 주행하며 맵 작성 → Complete Scan(6101+1025)로 완성
                   → Save(.smap 저장) / Push(적용)
                 하단 상태바 "loc 0.97" = 위치추정 신뢰도(1004 confidence, 0~1)
                   맵-레이저 정합도. 초록=양호 주황=보통 빨강=나쁨
                 Edit map 체크 = 노드/경로 편집
                   빈 곳 클릭=노드 추가, 클릭=선택, 드래그=이동
                   Shift+다른노드 클릭=경로(엣지) 토글, Delete=노드 삭제
                   Save Map=.smap 저장, Apply(Push)=로봇에 적용(4010)
                 Jog mode 체크 = 키보드로 수동 주행 (지도 보며 조종, 2010)
                   W/↑ 전진  S/↓ 후진  A/← 좌회전  D/→ 우회전  Q/E 횡이동
                   (놓으면 정지, jog speed/jog rot 로 속도 조절)
                   * 맵에 포커스 있을 때만 동작 (맵 클릭 시 포커스),
                     입력창에 커서 있으면 안 먹음 → 오작동 방지
                     맵 밖 클릭/탭 전환 시 자동 정지
 - Model       : 로봇 모델(1500 다운로드 / 4200 업로드) 보기·편집
                 툴바 Load · Save · Upload(적용) · Download
                 로봇 이름/섀시 크기/회전반경/라이다(id·x·y·z·yaw·step) 편집칸
                 바퀴(FrontWalk/RearWalk/Steer 등) 위치도 표시·편집(x·y·yaw)
                 좌측 목록에서 바퀴 선택 → 그림에 강조 + x/y/yaw 편집
 - Calibration : 센서 캘리브레이션 (서브탭 "2D LiDAR")
                 2D LiDAR = 후면 라이다를 전면 라이다에 ICP로 정렬
                   라이다는 1009 API로 수신, 캔버스에 front(노랑)/rear(초록)
                   Jog Front/Rear(x·y·yaw) + Flip, Run Calibration(ICP)
                   Check Symmetry / Mirror Front→Rear, Apply to Model(4200)
                 * ROS 미사용, T-AMR lidar_calibration_2d 알고리즘 이식
 - Task Chain  : 원하는 노드를 순서대로 담아서 전송 (3066)
                 콤보에서 노드 선택 → Add, Up/Down 재배열, Send Task Chain
                 wait: 스핀박스 = 노드 도착 후 대기 초 (3066 duration)
                 Wait 버튼 = 제자리 대기 스텝 단독 추가 (⏱)
                 Loop 체크 + 횟수(0=∞) = 체인 완료 시 자동 반복
 - Robot Status: 배터리/위치/각도/네비상태/localization + Refresh 버튼
                 제어권(명령권) 버튼: Seize/Release, 다른 곳 선점 시 표시
                 연결 실패 시 WiFi/T-drive/Safety 확인 안내 배너
 - Log         : 송수신 이벤트 실시간 로그

상단 항상 표시:
 - ⚠ EMERGENCY STOP : 비상정지 (6004). 누르면 즉시 정지 +
                      해제 전까지 모든 이동 명령 거부. 다시 누르면 해제.
 - Cancel Navigation : 현재 이동만 취소 (3003). 바로 다음 명령 가능.
 - Pause/Resume      : 일시정지/재개 (3001/3002).
 - Seize/Release Control : 제어권 획득/해제 (4005/4006).
