# 개발 기록 — 2026-07-13

맵 편집기 다중 선택 + 일괄 속성 편집, 편집 후 goto 실패(활성 맵 미전환) 수정.

## 맵 편집기 — 다중 선택 및 일괄 편집

사용자 요청: "컨트롤 누른체로 선 클릭으로 다중 선 선택 / 다중 노드 선택 / 거기서 속도 같은 속성 한번에 다 바꾸기", 제약 "노드랑 경로 둘다 선택되는일이 없어야함".

### 선택 메커니즘 (MapView)

- `edit_sel_nodes`(set) / `edit_sel_edges`(set) 두 개의 선택 집합.
- `_toggle_sel_node` / `_toggle_sel_edge` — 각각 상대 집합을 먼저 비운다(상호 배타). 노드와 경로가 동시에 선택되는 일이 없음.
- Ctrl+클릭: 노드/경로 토글 추가. 박스 드래그(select 툴): 드래그 범위에 **완전히 포함된** 경로만 선택(부분 포함 제외). Ctrl+박스는 기존 선택에 합집합.
- Delete: 선택된 노드/경로 일괄 삭제. Escape: 선택 해제.
- paint: 다중 선택 노드는 하이라이트 링, 다중 선택 경로는 하이라이트 선으로 표시.
- 선택 변경 시 `selection_changed(nodes, edges)` 시그널 emit.

### 일괄 편집 패널 (MapTab)

- `on_selection_changed` 라우팅: 노드 1개 → 단일 노드 패널, 노드 >1 → 노드 일괄 패널, 경로 1개 → 단일 경로 패널, 경로 >1 → 경로 일괄 패널.
- `_show_batch` — 종류별 속성마다 enable 체크박스 + 값 위젯 생성.
  - 경로: direction(forward/backward), movestyle, maxspeed, holdDir.
  - 노드: type(class), angle.
- `_apply_batch` — 체크된 속성만 선택된 모든 대상에 적용. 경로는 양방향(a→b, b→a) 모두 기록.

### 검증

- `test_seer_gui.py::MultiSelectBatchTest` 6종 추가:
  - 경로 선택 시 노드 선택 해제 / 노드 선택 시 경로 선택 해제(상호 배타)
  - 경로 일괄 maxspeed 양방향 적용
  - 미체크 속성은 무시(기본값 유지)
  - 노드 일괄 angle 적용
  - 라우팅(다중→일괄 패널, 단일→숨김)
- 전체 90개 통과.

> 참고: 개발 중 스모크 테스트에서 maxspeed 미적용으로 보였던 것은 `_apply_batch` 버그가 아니라, 테스트 하네스에서 `edit_mode.setChecked(True)` 가 수동 할당한 `_edit_smap` 을 덮어쓴 하네스 문제였음. 실제 GUI 흐름(edit 체크 → `_edit_smap` 세팅 → 선택 → 일괄 적용)에서는 정상 동작.

## 편집 후 goto 실패 수정 — 활성 맵 전환(2022)

- 증상: 노드를 편집·추가하고 Apply/Push(4010) 후 새 노드로 goto 시 "can not find target id LMx" 실패.
- 원인: 4010(upload)은 맵을 **저장만** 하고 로봇의 활성(로드된) 맵을 바꾸지 않음.
- 수정: push_map 워커 핸들러에서 4010 성공 후 `switch_map`(2022, control 포트, `{"map_name": ...}`)을 호출해 활성 맵 전환 → `_load_map` 재로드.
- SIL: `seer_sim._h_switch_map` 추가(2022 디스패치), 없는 맵 이름이면 ret_code 1.
- 클라이언트: `seer_client.API_SWITCH_MAP = 2022`, `switch_map(map_name)` 추가.

## UI/UX 개선 및 버그 수정 (동일 세션 후속 작업)

### 맵 뷰 — 상호작용 수정

- **플레인 클릭 시 속성 미표시 수정**: 노드/경로를 그냥 클릭하면 속성 패널이 안 뜨고 Ctrl+클릭해야만 떴음. 원인은 `_select()`가 패널을 띄운 직후 잉여 `_emit_selection()`이 빈 `selection_changed([], [])`를 emit해 `on_selection_changed` else 분기가 패널을 즉시 숨긴 것. 단일 클릭 경로에서 잉여 emit 제거 + `on_node_selected`/`on_edge_selected` 시작부에 `batch_box` 숨김 추가.
- **휠 줌 방향 반전**: 휠 다운 = 줌인, 휠 업 = 줌아웃 (`wheelEvent`).
- **편집 진입 시 줌 초기화 수정**: `resizeEvent`가 무조건 `fit()`을 호출 → edit 켜면 우측 패널로 레이아웃이 바뀌며 리사이즈 → 줌 리셋. `_fitted` 플래그 도입해 **최초 1회만 자동 fit**, 이후 리사이즈는 사용자 줌/이동 유지. `set_map(refit=True)`(새 맵 로드)은 여전히 재fit. `fit()`에 크기 유효성 가드 추가.

### Jog 정지 로그 스팸 수정

- 증상: "jog stop (2000)" 로그가 조작과 무관하게 자주 뜸.
- 원인: `stop_jog()`가 무조건 `_jog="stop"`으로 설정 → 포커스 아웃/탭 전환/키 릴리스/모드 해제 4개 호출부마다 실제 jog 여부와 무관하게 2000 전송+로그.
- 수정: `stop_jog()`가 **실제 jog 중(`_jog`가 속도 튜플)일 때만** 정지 요청. 워커 한 곳 수정으로 4개 호출부 모두 커버, 안전 동작(활성 jog는 포커스 상실 시 정지) 유지.

### Push/Pull 및 맵 반영

- **버튼 순서**: Push Map → Pull Map 순으로 변경.
- **Pull Map = 받아오기 + 저장 + 화면 반영**: 기존엔 파일 저장만 했음. 워커 pull 핸들러에서 다운로드한 smap을 파싱해 `map_loaded` emit → 화면 재그리기. 이미 받은 smap 재사용(4011 중복 호출 없음).

### Edit 모드 강화

- **다른 컨트롤 차단**: edit 진입 시 Pull/Push/Path Nav/Free Nav/Start Mapping/Relocate/Jog 비활성화, 해제 시 복구 (`_set_nonedit_controls`).
- **Apply 후 edit 모드 자동 해제**: Apply(Push)로 로봇에 올린 뒤 `_raw_smap=_edit_smap` 커밋 → "저장 안 된 편집" 재확인 없이 edit 모드 종료.
- **Edit를 색상 토글 버튼으로**: 체크박스 → 체크형 버튼. 활성 시 초록색(`_edit_btn_style`), 텍스트 `Edit ↔ Exit Edit` 토글, 버튼 크기 확대(높이 34, 너비 96).
- **S/N/P/D 도구 팔레트 이동**: 맵 왼쪽 세로 배치 → 편집 행 Apply 뒤로 이동(사이 28px 간격). 맵 뷰가 그만큼 넓어짐.

### Model 탭

- **그림 클릭으로 선택**: `ModelView`에 클릭 히트테스트 추가 → `element_clicked(kind, idx)` emit → `ModelTab._on_view_click`이 좌측 리스트 해당 행 선택. 우선순위 휠 → chassis 본체 → 레이저 섹터. paint와 히트테스트가 `_transform()` 좌표변환 공유, 레이저는 그릴 때와 동일한 `arcTo` 각도로 `QPainterPath.contains()` 판정.
- **클릭 시 모델 크기 변동 수정**: 선택 항목에 따라 속성 패널 라벨 길이(예: `useForLocalization:`)가 달라져 패널 폭이 변동 → 가운데 뷰 폭이 흔들려 `min(폭,높이)` 기반 스케일이 바뀜. 속성 패널(고정 300px)·좌측 리스트(고정 190px) 폭 고정으로 해결.

### 검증

- 회귀 테스트 추가(단일 클릭 패널 표시, 줌 유지, jog idle 정지 안 함, Pull 화면 반영, edit 컨트롤 차단/복구, Apply 후 모드 해제, Edit 토글 버튼, 모델 클릭 선택, 패널 고정폭 등).
- 전체 **105개 통과**.

## 후속 작업 2 — Load Map, Relocate 토글, 안전 수정, 모듈 rename

### Map 탭 — Load Map (로컬 파일 불러오기)

- 상단에 **Load Map** 버튼 추가: 로컬 `.smap`/`.json` 을 열어 **화면에 표시만** 한다(로봇 업로드 없음).
- `MapTab.local_map_loaded` 시그널 → MainWindow `_on_map` 에 연결(Pull 과 동일한 화면 반영 경로 재사용). 맵 이름은 `header.mapName`, 없으면 파일명.
- Edit 모드 중에는 Load Map 도 비활성화(편집 내용 덮어쓰기 방지).
- 세 기능 구분: **Load**(로컬→화면) / **Pull**(로봇→파일+화면) / **Push**(로컬 파일→로봇 업로드+적용).

### Relocate — 색상 토글 버튼 + 단발성

- `Relocate mode` 체크박스 → **`Relocate` 체크형 버튼**으로 변경, 활성 시 **호박색**(`_reloc_btn_style`, Edit 초록과 구분).
- 클릭+드래그(위치·heading 지정) 방식은 그대로 유지.
- **제스처 1회로 토글 자동 해제**: `view.relocate_pose` emit 시 `reloc_mode.setChecked(False)` → 단발성 relocate.
- 모드 상호배타 정리: Relocate 켜면 Edit·Jog 해제, Jog 켜면 Relocate 해제.
- 상단 버튼 순서: **Relocate → Path Nav → Free Nav**.

### Free Nav 경고 — 앱 실행당 1회

- Free Nav 는 경로망을 무시하고 직선 이동하는 위험 동작이라, **첫 사용 시 1회만** 경고 표시 후 이후엔 바로 진행(`_free_nav_warned` 플래그, UI 재시작 시 초기화). 경고를 거절(No)하면 미이동 + 다음에 재경고.
- Path Nav 는 기존대로 매 클릭 확인 유지.

### 안전·종료 수정 (issues_and_fixes 기록 참조)

- **Ctrl+C 로 GUI 종료 불가** → `install_sigint(win)` 추가(SIGINT 핸들러 + 200ms no-op QTimer). Ctrl+C 1회로 `closeEvent` → `worker.stop()` 정상 종료.
- **E-STOP 이 조그를 해제하지 않음** → `request_estop()` 에서 `_jog = None`, `_toggle_estop()` 에서 `jog_mode` 해제. 6004 직후 2010 재전송 차단(SIL 와이어 검증: 6회 → 0회).

### 모듈 rename — `seer_*` 통일

- 파일: `robokit_client.py` → **`seer_client.py`**, `robokit_sim.py` → **`seer_sim.py`**, `test_robokit_client.py` → **`test_seer_client.py`** (git mv, 이력 보존).
- stale 별칭 `rnc`(구 `robot_nav_client` 잔재) → **`seer`** (192곳).
- **클래스명은 SEER API 공식 명칭 유지**: `RobokitClient`, `RobokitError` (변경하지 않음).
- 문서 참조 일괄 갱신(README, RUN, docs/*).

### 검증

- 회귀 테스트 추가: Load Map(로컬 로드/취소), Relocate 토글(색상·단발 해제·상호배타), Free Nav 1회 경고, SIGINT 종료, E-STOP 조그 해제.
- 전체 **117개 통과**. E-STOP·Ctrl+C 는 SIL 대상 실제 구동으로 end-to-end 확인.

> 참고: SIL 순간이동 증상은 코드 버그가 아니라 **잔재 시뮬레이터 프로세스**(고속 `--speed` 로 띄운 것이 포트를 점유)에 GUI 가 붙은 것이 원인. 새 시뮬레이터는 `OSError: Address already in use` 로 죽는다. 증상 시 `pgrep -af seer_sim` → `pkill -f seer_sim` 후 재기동.

## 구조 리팩터 — `seer_core/` 추출 (UI / 로직 분리)

### 왜

앞으로 만들 웹 서버(`seer_web_bridge`)가 `seer_gui.py` 의 로직(smap 파싱·경로 계산·좌표 변환)을 **복사해서** 갖게 되면, GUI 를 고칠 때마다 서버를 손으로 따라가야 하고 결국 어긋난다. Qt 와 무관한 순수 로직을 `seer_core/` 로 꺼내 **GUI 와 서버가 같은 것을 import** 하게 만든다 — 로직이 세상에 한 벌만 존재한다. 서버를 만든 뒤에 하면 서버 코드까지 갈아엎어야 하므로 지금 한다.

선례는 TM(`tm_task_manager/services/`) — 이미 로직을 GUI 에서 분리했고 `tm_web_bridge` 가 그 services 를 직접 import 한다. 다만 TM 은 `RobotMotionService` 가 Qt `QObject` 라 **서버가 Qt 를 끌고 들어가야 하는 부채**가 남았다. SEER 는 모듈 레벨 함수 32 개가 Qt 참조 0 건이므로 **PyQt import 가 단 하나도 없는 순수 패키지**로 만들 수 있다 — TM 을 따라가되 그 부채는 물려받지 않는다.

### 무엇을

| 새 모듈 | 내용 | seer_gui.py 원본 |
| --- | --- | --- |
| `seer_core/smap.py` | `parse_smap` ~ `smap_toggle_edge` (24개) | 42~414 |
| `seer_core/model.py` | `lidar_config_from_lasers` ~ `chassis_from_model` (6개) | 415~634 |
| `seer_core/geometry.py` | `laser_world_points` | 635~671 |
| `seer_core/routing.py` | `preview_route` | 672~694 |
| `seer_core/client.py` | 기존 `seer_client.py` 그대로 이동 (수정 0) | — |
| `seer_core/__init__.py` | 위 전부 re-export + `NAV_STATUS_NAMES` | 38 |

- `install_sigint`, `main`, 모든 클래스(UI·`RobotWorker`)는 Qt 의존이라 `seer_gui.py` 에 남는다.
- `seer_gui.py` 가 `seer_core` 에서 import 해 re-export → `seer_gui.parse_smap` 같은 기존 참조·테스트가 그대로 동작.
- `import seer_client as seer` 6곳 → `from seer_core import client as seer` 로 갱신 (최상위 잔재 모듈 없음).
- 클래스명은 SEER API 공식 명칭 유지(`RobokitClient`/`RobokitError`) — 개명 없음, 따라서 alias 불요.

### 불변 조건 (이 작업의 전부)

- **`seer_core/` 에 PyQt import 0 건.**
- 함수 시그니처·동작 무변경. 순수 이동이지 리팩터링이 아니다 — 로직 개선·버그 수정 동반 금지.

### 검증

| 항목 | 결과 |
| --- | --- |
| 테스트 개수 유지 | **117 통과** (`Ran 117 tests ... OK`) |
| `seer_core` 에 Qt 참조 | **0 건** |
| stderr Traceback/KeyError | **0 건** |
| 함수 32개 원본 대조 | **32/32 바이트 동일** (변경·누락 0) |
| `import seer_core` 시 PyQt5 로드 | **False** ← 서버가 Qt 를 안 끌고 옴 |
| 실제 GUI 구동(SIL) | 맵 로드·nav 정상, `seer_gui.parse_smap` 유지 |

### 앞으로의 규칙

**UI 와 로직은 항상 분리한다.** 순수 로직(Qt 불필요)은 `seer_core/` 에 작성하고, `seer_gui.py` 에는 Qt(위젯·`RobotWorker`·시그널)만 둔다. 판단 기준: *그 함수에 Qt 가 필요한가?* 아니면 `seer_core`.

## 제어권 게이트 — Seize 하지 않은 로봇에 명령하지 않는다

### 왜

로봇은 **누군가 락을 쥐고 있을 때만** 제어권을 강제한다. 아무도 안 쥐면 누구나 운전 가능하다(SIL 의 `test_unlocked_robot_still_accepts_motion` 이 이를 명시). 따라서 "Seize 를 눌러야만 명령이 나간다"는 **로봇 규격이 아니라 우리 GUI 의 정책**이다.

### 정책

| 동작 | 제어권 |
| --- | --- |
| **E-STOP 걸기** | **불필요** — 단, 제어권 없이 누르면 **확인창** |
| **E-STOP 해제** | **필요** |
| goto / free_goto / task chain / cancel / pause / resume / reloc / jog(2010) / push map / mapping / 모델 업로드 | **필요** |
| Pull Map · Load Map · 상태 폴링 · Seize/Release | 불필요 (읽기 전용) |

**E-STOP 을 게이트하지 않는 이유** — 피해가 비대칭이다. 멈춰야 할 때 못 멈추면 충돌(되돌릴 수 없음), 안 멈춰도 될 때 멈추면 작업 중단(재개하면 됨). 게다가 빨간 `EMERGENCY STOP` 을 눌렀는데 아무 일도 안 일어나면 조작자는 "멈췄다"고 믿는다 — **버튼이 없는 것보다 위험하다.** 실수 클릭은 확인창으로 막고, 비상 정지 능력은 잃지 않는다. 반대로 **해제**는 로봇을 다시 움직이게 만드는 위험한 방향이므로 제어권자만 할 수 있다.

### 구현

- **워커에 게이트** (`RobotWorker.NEEDS_CONTROL`): 명령 큐의 초크포인트에서 차단. 버튼만 막으면 **키보드 조그·맵 클릭이 새어나간다** (E-STOP 조그 사건에서 배운 교훈) — 조그 재전송 루프도 함께 막는다.
- 워커가 1060 폴링으로 `_has_control` 을 갱신(권위), seize/release 성공 시 즉시 반영(5 초 대기 없음). release 시 조그도 해제.
- **UI 는 이유를 보여준다**: `MapTab._refresh_enabled()` 가 단일 판단 지점(편집 모드 ∧ 제어권) — 버튼 비활성화 + 힌트 `no control — press Seize Control to command the robot` + 툴팁. `MainWindow._apply_control_gate()` 가 Pause/Cancel/모델 업로드까지 전파.
- **E-STOP 버튼은 절대 비활성화하지 않는다.**

### 검증 (SIL, 헤드리스 코드 구동)

| 단계 | 결과 |
| --- | --- |
| Seize 전 | Path Nav·Jog·Push Map 비활성, Pull Map·E-STOP 활성, **goto 차단** |
| Seize 후 | 버튼 활성, **goto 실행** (5,0) → (5,1.01) |
| E-STOP | 정지 + 조그 자동 해제 |
| 해제 → Release | 제어권 반납 후 **goto 다시 차단** |
| 제어권 없이 E-STOP | **확인창** → Yes 시 전송 |

- 전체 **132 개 통과** (기존 125 + `ControlGateTest` 7).
- 기존 테스트는 제어권 없이 명령 후 도착을 기다려 **행(hang)** 이 났다 → 실사용대로 **Seize 를 먼저** 하도록 수정(`_grant_control` 은 실제로 4005 를 보낸다. 플래그만 세우면 1060 폴링이 덮어쓴다).

### 알려진 한계

- 남이 제어권을 **탈취**하면 최대 5 초(1060 폴링 주기) 동안 모른다. 그 사이 보낸 명령은 로봇이 `ERR_LOCKED` 로 거절한다(SIL 도 동일) — 안전하지만 사용자에겐 에러로만 보인다. 거절 응답 수신 시 즉시 게이트를 닫는 보강은 미적용.

## 실행 방법

`usage/README.md` 참조.
