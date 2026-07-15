# T-Robot_seer_gui — SEER Robokit desktop GUI

git 협업 모드: team

A standalone PyQt5 desktop GUI (Graphical User Interface) that controls a
SEER Robokit robot over the Robokit TCP/IP API (no ROS). It provides map
navigation, task chains, jog driving, model editing, map push/pull, SLAM
mapping, node/path map editing, and 2D LiDAR calibration — with a
Software-In-the-Loop (SIL) simulator that speaks the real wire protocol so
everything can be tested without a robot.

- **Run the GUI**: `python3 seer_gui.py <robot_ip>` (tabs: Map / Model /
  Task Chain / Calibration / Robot Status / Log)
- **2D LiDAR calibration**: Calibration tab in the GUI (math in
  `seer_core/calib`, widgets in `seer_gui_calib`)
- **Run commands & usage**: see [RUN.md](RUN.md)
- **Feature details / changelog**: see [docs/code_updates/](docs/code_updates/)

Protocol: SEER Robokit API Protocol
(<https://seer-group.feishu.cn/wiki/> — TCP/IP API), followed by the tutorial
flow: relocation 2002 → poll 1021 → (confirm 2003, old Robokit only) → path
navigation 3051 → poll 1020 until task_status=4.

## Usage

```bash
python3 seer_client.py            # prompts for robot IP
python3 seer_client.py <robot_ip>
```

Flow: on connect the client first shows **battery status (1007)** and the
**station list of the loaded map (1301)**, then asks the relocation mode
(skip / auto / home / coordinates) once, then takes target station names
(e.g. `LM1`) repeatedly; a target not in the station list asks for
confirmation before sending; `q` quits. Battery below 20% (not charging)
prints a warning.

## Test (no robot required)

```bash
QT_QPA_PLATFORM=offscreen python3 -m unittest discover -p "test_*.py"
# unit + SIL + GUI, 136 tests (7 client / 21 SIL / 108 GUI)
```

`test_seer_client.py` runs a mock Robokit TCP server speaking the real
wire protocol (16-byte header + JSON, response no. = request + 10000) and
verifies framing, serial matching, the 2002→1021(→2003) relocation flow and
the 3051→1020 navigation flow. 7 tests.

A run that ends in `OK` is not enough: a Qt slot swallows exceptions, so a
`Traceback` on stderr can hide behind a green suite. Treat one as a failure:

```bash
QT_QPA_PLATFORM=offscreen python3 -m unittest discover -p "test_*.py" 2>&1 \
  | grep -E "Traceback|serial mismatch|bad sync" && exit 1
```

## SIL (Software-In-the-Loop)

`seer_sim.py` is a time-based Robokit simulator: relocation takes real
time, the robot travels between stations at a configurable speed with
interpolated position (1004), and 3001/3002/3003 pause/resume/cancel work.

Manual SIL session (two terminals):

```bash
# terminal 1 — simulator on the real ports 19204/19205/19206
python3 seer_sim.py            # options: --speed 0.5 --reloc-time 1.5 --old-rbk --map map.json

# terminal 2 — the unmodified client, pointed at localhost
python3 seer_client.py 127.0.0.1
```

Default map: LM1(0,0) LM2(2,0) LM3(2,2) LM4(0,2). A custom map is a JSON
file `{"LM1": [0, 0], ...}` passed with `--map`.

Automated SIL suite: `test_sil.py` (21 tests) drives the real client against
the simulator on ephemeral ports — full tutorial loop with travel timing,
mid-travel position interpolation, pause/resume/cancel, unknown-station
failure, and the pre-3.4.6.1800 (`--old-rbk`) 2003-confirm path.

The simulator also refuses motion the way the real robot does, so a bridge
can be written against those refusals without a robot on the bench:

- **Physical e-stop** — `robot.physical_estop = True` rehearses the red
  button on the robot body. 1012 reports it as `emergency` (distinct from
  `soft_emc`, the 6004 soft stop) and motion is refused.
- **Control lock** — 4005 does not evict an existing owner, 4006 releases
  only your own lock, and motion from anyone but the holder is refused with
  error `40020` ("Control seized by another entity"). The real robot may
  well preempt silently; a bridge written against a refusal survives either
  behaviour, one written against silent preemption does not.
- **`response_delay`** — holds each reply, widening the send/recv window.
  `SharedClientRaceTest` uses it to show that one `RobokitClient` shared by
  8 threads corrupts its own serial matching. That failure is the point: the
  bridge must give the client to exactly one worker thread.

## Loc Verify (위치추정 검증)

Seer 가 보고한 pose 를 비트일치 관측모델(seercmp)로 검산하는 도구는
**`~/Project/jsy/seer_localization_verify` 프로젝트로 이관**되었다
(CLI `python3 -m locverify`, GUI `python3 seer_verify_gui.py`, 그래프 포함
— 사용법은 그쪽 README 참조). 그 도구는 이 저장소의 `seer_core`
(client/smap/geometry/model)와 `seer_sim`·`scroll_guard` 를 sys.path 로
참조한다(단일 근원 유지) — 이 저장소를 옮기면 `$SEER_GUI_DIR` 로 위치를
알려줄 것. 시뮬레이터의 1100 배치·`laser_beams` 응답은 그 검증 도구의
SIL(Software-In-the-Loop) 테스트가 사용한다.

## Control UI (seer_gui.py)

Standalone PyQt5 app (independent of any ROS/T-AMR UI); the tabs below share
one worker thread:

```bash
python3 seer_gui.py 127.0.0.1        # or omit the IP to get a prompt
```

- **Map**: downloads the loaded map (1300 -> 4011, config port 19207); draws
  the point cloud, path edges and **the map's advanced points as-is**
  (LocationMark blue, ChargePoint amber, LandMark gray — LandMark 는 경유점이라
  클릭해도 이동하지 않음) and the live robot pose (1004, 200 ms poll).
  **Verify Map** 버튼은 GUI 에 떠 있는 맵과 로봇에 로드된 맵의 일치를
  검사한다(이름 1300 + 내용 4011 재다운로드 대조 + 로봇 파일 MD5 1302). Click a node -> confirm
  -> 3051 path navigation (robot auto-routes); the planned route is
  highlighted green. Wheel = zoom, drag = pan.
- **Task Chain**: add stations in the order you want, reorder (Up/Down),
  then "Send Task Chain (3066)" — a designated path the robot follows exactly
  (no re-planning). Non-adjacent picks are auto-expanded via shortest path so
  3066's "no jump" rule holds; the chain is drawn purple with sequence numbers.
  Cancel sends 3003.
- **Robot Status**: battery/charging/voltage (1007), position/angle/current
  station (1004), navigation status + target (1020), localization (1021).

위치추정 검증(Loc Verify)은 `~/Project/jsy/seer_localization_verify`
프로젝트의 `seer_verify_gui.py` 로 실행한다 — 위 "Loc Verify" 절 참조.

seer_gui(와 seer_localization_verify 의 검증 GUI)는 `scroll_guard.py` 를
앱 전역에 설치해 **스핀박스 위에서 휠을
굴려도 값이 바뀌지 않는다** (스크롤 오조작으로 캘리브레이션 TF·수집
설정이 틀어지는 사고 방지 — 값 변경은 타이핑·▲▼ 버튼만).

`parse_smap()` returns (points, curves, stations, graph); field names verified
against a real robot map (260709_test.smap, header v1.0.6). The graph is used
only to preview/validate routes — the robot does its own planning.

- 3051 (Map tab) = give one target, robot picks the path.
- 3066 (Task Chain tab) = give the exact node sequence, robot follows it.

SIL with a real map: `python3 seer_sim.py --smap maps/260709_test.smap`
serves the real .smap via 4011 and routes along its edge graph (BFS shortest
path), so a LM2->LM5 goto travels LM2->LM3->LM5 instead of cutting diagonally.

## Function table (seer_client.py)

| Function | Role | Notes |
|---|---|---|
| `RobokitClient._conn(role)` | lazy TCP connect per port role, reused | status 19204 / control 19205 / nav 19206 |
| `RobokitClient._recv_exact(sock, n)` | read exactly n bytes | raises `RobokitError` on close |
| `RobokitClient.call(role, api_no, data)` | one request/response (question-answer mode) | checks sync, serial, res_no=req+10000, ret_code |
| `RobokitClient.reloc_status()` | query 1021 | returns `reloc_status` |
| `RobokitClient.battery()` | query 1007 | battery_level [0,1], charging, voltage, ... |
| `RobokitClient.stations()` | query 1301 | station objects of the loaded map (id/type/x/y/r) |
| `_print_startup_info(client)` | show battery + station list at startup | returns known-station dict for input validation |
| `RobokitClient.relocalize(params, timeout)` | tutorial steps 3–5 | params None=wait only, `{"isAuto":true}`, `{"home":true}`, or x/y/angle |
| `RobokitClient.goto(target, source, ...)` | tutorial steps 6–7 | extra kwargs pass through to 3051 JSON (max_speed, method, ...) |
| `RobokitClient.goto_list(waypoints, ...)` | designated path (3066) | ordered adjacent node list; robot follows it exactly, no re-plan |
| `RobokitClient.close()` | close all sockets | |
| `_ask_reloc_params()` | interactive relocation mode prompt | |
| `main(argv)` | IP input → relocalize → target-input loop | IP from argv[1] or prompt |

Module globals: protocol constants only (ports, API numbers, status enums,
`POLL_INTERVAL=0.2s` per the wiki's 100–200 ms request-interval guidance).

## Function table (seer_sim.py)

| Function | Role |
|---|---|
| `SimRobot._pos_now()` / `_tick()` | position interpolation and time-driven state transitions (reloc done, arrival) |
| `SimRobot.handle(api_no, data)` | API router (2002/2003, 3051, 3001-3003, 1004/1005/1020/1021); unknown API -> ret_code 1 |
| `SimRobot._h_*` | one handler per API, mutate/read state under `self.lock` |
| `SimServer.start()` | bind status/control/nav ports (0 = ephemeral, `bound` exposes actual), thread per connection |
| `SimServer._serve_conn()` | wire protocol: parse header, dispatch, reply serial-matched response (+10000) |
| `main()` | CLI: `--speed --reloc-time --old-rbk --map`, runs on real ports 19204-19206 |

State: `SimRobot` holds map/pose/reloc/task state guarded by one lock; no other globals.

## Constraints from the wiki

- One request at a time per connection (question-answer mode).
- 3051 is for single-robot scenarios only — do not use under a fleet scheduler.
- `task_id` must be unique; a new 3051 cancels the task in progress.
