# maps/sim/

시뮬레이터(seer_sim.py, 127.0.0.1) Push/Pull 테스트 전용 맵 보관 폴더.

실사이트 원본(maps/*.smap)과 섞이지 않게 여기서만 저장·불러오기 한다:

- **Pull 테스트**: GUI → Map 탭 → Pull Map (4011) → `maps/sim/<이름>.smap` 로 저장
- **Push 테스트**: GUI → Map 탭 → Push Map (4010) → `maps/sim/` 의 파일 선택
  (시뮬레이터 메모리에만 올라가고 디스크에는 안 써짐 — 재시작하면 시작 인자
  `--smap` 파일로 되돌아감)

상위 maps/ 와 동일하게 `*.smap`/`*.json` 은 gitignore 대상(커밋 안 됨).
