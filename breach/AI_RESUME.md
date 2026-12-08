# BREACH AI 재개 카드 — Vite / TypeScript 독립 후보

- 활성 브랜치: `breach-vite-candidate-b297`; 기준 입력 후보 `cd77d233` (CI 48055665238 성공).
- 공개 main: B297 `18ebf3f` (이번 변경 없음; 재조회 필수).
- Vite 8.4.1 / TypeScript 5.9.3 / Node 22.12+ 실험: `breach/vite-lab/`. 44개 패키지 lockfile, npm ci, Ubuntu 24.04.
- 기준 호환성 CI [48058234828](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48058234828) 성공: 42개 3,163,320바이트 원본 일치; dev/preview 각각 70인·207 DOM·TypeScript probe·신규 오프라인, preview 기존 전투·60인 자세/이동·연구소/캐시 회귀. 앞선 SW/서버 실패 이후 실제 통과 확인.
- `8c5c198`: 오프라인 실패 진단. `3f2cead`~`f583723`: 입력 정책 9개 함수의 strict TypeScript 후보, classic JS 출력 및 비교 테스트; 현재 실제 게임의 input/rules.js는 그대로. CI 48058717294 성공: 입력 정책 비교 3,596개, 기존 Vite 브라우저·오프라인 회귀 통과.
- `042b14f`~`5f04862`: BREACH_TYPED_INPUT=1일 때만 컴파일된 input/rules.js를 Vite 스테이징/배포 결과에 적용. 0/1 두 CI 환경에서 원본/후보 파일 바이트 검증, 실제 브라우저 스크립트와 오프라인 캐시 비교 및 기존 전투/HUD 회귀 실행. 다른 41개 런타임 원본 일치 유지. 신규 CI 결과 미확인.
- 다음: 5f04862 CI 두 환경 성공 확인/실패 수정 → 개발 변경 반영/서브경로/기존 설치 마이그레이션·전체 게이트 → 후보 통합.
- 아직 기존 게임의 TS 전환 완료 아님. HMR, FPS, AI 사용량 절감 실측·실기기·B298 충돌 검수 미완료.
- 공개판, 신캐/정규 리워크 변경 없음. 정규 63/70 · 27/70, 궁극기 코드 분석 70/70.
- 관련: [VITE_CANDIDATE.md](./VITE_CANDIDATE.md), [AGENTS.md](./AGENTS.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md).
