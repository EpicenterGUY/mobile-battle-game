# BREACH AI 재개 카드 — Vite / TypeScript 독립 후보

- 활성 브랜치: `breach-vite-candidate-b297`; 기준 입력 후보 `cd77d233` (CI 48055665238 성공).
- 공개 main: B297 `18ebf3f` (이번 변경 없음; 재조회 필수).
- Vite 8.4.1 / TypeScript 5.9.3 / Node 22.12+ 실험: `breach/vite-lab/`. 44개 패키지 lockfile, npm ci, Ubuntu 24.04.
- 기준 호환성 CI [48058234828](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48058234828) 성공: 42개 3,163,320바이트 원본 일치; dev/preview 각각 70인·207 DOM·TypeScript probe·신규 오프라인, preview 기존 전투·60인 자세/이동·연구소/캐시 회귀. 앞선 SW/서버 실패 이후 실제 통과 확인.
- `8c5c198`: 오프라인 실패 진단. `3f2cead`~`f583723`: 입력 정책 9개 함수의 strict TypeScript 후보, classic JS 출력 및 비교 테스트; 현재 실제 게임의 input/rules.js는 그대로. CI 48058717294 성공: 입력 정책 비교 3,596개, 기존 Vite 브라우저·오프라인 회귀 통과.
- `042b14f`~`5f04862`: BREACH_TYPED_INPUT=1일 때만 컴파일된 input/rules.js를 Vite 스테이징/배포 결과에 적용. 0/1 두 CI 환경에서 원본/후보 파일 바이트 검증, 실제 브라우저 스크립트와 오프라인 캐시 비교 및 기존 전투/HUD 회귀 실행. 다른 41개 런타임 원본 일치 유지. CI 48059203267 두 환경 성공: typed 3,596 비교, 41개 원본 3,160,579바이트 일치, dev/preview 70인·각 207 DOM·실제 입력 JS 및 오프라인 캐시 바이트 검증, 기존 전투/60인/연구소 회귀.
- `768c32d`·`10f4f79`: 공개 B297 18ebf3f에서 Pages형 서브경로의 후보 dist로 기존 설치 전환 시험 추가. SW 캐시 이름만 별도 시험용 revision으로 변경하며 실제 title build 업데이트 UI는 시험하지 않는다. 저장 선택/조작/연구소/설정, 캐시 제거·새 TS 입력 바이트, 오프라인 훈련 진입 확인 요청. CI 48059583443: 두 환경 기존 브라우저 회귀 성공; typed 마이그레이션은 저장값·온라인 입력 바이트 비교 후 cache.match 결과 undefined로 실패. `3f8ae81`에서 실제 새 controller 활성화·named cache 및 입력 항목 확인을 강화. CI 48060041851: reload 이후 이전 B297 캐시로 돌아오는 문제 재현, HTTP 로그에서 sw.js 304 확인. `29bf831`에서 fixture 서버의 초 단위 수정시각 충돌 가능성을 제거하기 위해 sw.js 조건부 수정시각 요청 무시 및 no-store, 교체 직후 새 worker 본문 확인을 추가. CI 48060546086 typed: dev/preview 및 개발 반영 통과, SW 200 응답 확인 후에도 reload 후 두 캐시가 함께 남아 실패. 캐시 생명주기 원인은 미확정. `48193c8`·`80bd7f7`에서 별도의 임시 B999(비공개 시험 전용) dist에 meta/런타임 fallback/SW/매뉴얼/업데이트 기록을 동기화하고 실제 타이틀 업데이트 버튼을 거치는 기존 upgrade 시험 추가. 같은 번호 fixture 실패와 독립 실행. 공개 SW/호스팅 정책은 변경하지 않음.
- `00e4357`·`6e8d75d`·`47d6a0f`: 개발 서버 요청 시 변경된 원본을 갱신하고 typed 입력 수정 시 strict 재컴파일. 실제 브라우저 새로고침 3회/복원으로 반영 여부와 시간 측정 요청. CI 48060041851에서 양쪽 3회 반영 및 복원 통과. 원본 JS 중앙값 329.19ms (332.66/329.19/322.86), TS 중앙값 1088.96ms (1088.96/1089.69/1077.22). 자동 HMR/상태 보존 아님; SW 차단 조건, 각 별도 CI runner 3회 표본이며 기존 개발 방식 대비 절감률 아님.
- `bceea97`: typed Vite 산출물을 CI checkout의 입력 JS에만 임시 덮어쓰고 기존 입력 정책/DOM 소유권/HUD/저장/음향/접촉 이펙트·전투 비교, full 검수 20단계 및 정적 번들 검사를 재사용하는 통합 게이트. CI 48060546099: 입력 정책, DOM 소유권, HUD, 저장, 음향, 접촉 이펙트·전투 및 정적 번들 비교 성공; full 단계 진행 중. GitHub 비교에서 main 기준 분기 및 dev/FX/audio/settings/input 후보 모두 Vite의 조상(behind 0) 확인.
- 다음: `80bd7f7` CI와 48060546099 full 결론 확인, 기존 설치 캐시 중복 및 실제 타이틀 업데이트 확인·수정 → 출시 후보의 실제 버전/타이틀 갱신 검수 → main 통합 여부 판단.
- 입력 정책 TS 실제 적용은 Vite 후보에 한정; 전체 게임 TS 전환 및 공개 반영은 미완료. 상태 보존 HMR, FPS, AI 사용량 절감 실측·실기기·B298 충돌 검수 미완료.
- 공개판, 신캐/정규 리워크 변경 없음. 정규 63/70 · 27/70, 궁극기 코드 분석 70/70.
- 관련: [VITE_CANDIDATE.md](./VITE_CANDIDATE.md), [AGENTS.md](./AGENTS.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md).
