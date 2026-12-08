# BREACH AI 재개 카드 — Vite / TypeScript 독립 후보

- 활성 브랜치: `breach-vite-candidate-b297`; 기준 입력 후보 `cd77d233` (CI 48055665238 성공).
- 공개 main: B297 `18ebf3f` (이번 변경 없음; 재조회 필수).
- Vite 8.4.1 / TypeScript 5.9.3 / Node 22.12+ 실험: `breach/vite-lab/`. 44개 패키지 lockfile, npm ci, Ubuntu 24.04.
- 기준 호환성 CI [48058234828](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48058234828) 성공: 42개 3,163,320바이트 원본 일치; dev/preview 각각 70인·207 DOM·TypeScript probe·신규 오프라인, preview 기존 전투·60인 자세/이동·연구소/캐시 회귀. 앞선 SW/서버 실패 이후 실제 통과 확인.
- `8c5c198`: 오프라인 실패 진단. `3f2cead`~`f583723`: 입력 정책 9개 함수의 strict TypeScript 후보, classic JS 출력 및 비교 테스트; 현재 실제 게임의 input/rules.js는 그대로. CI 48058717294 결과 확인 필요.
- 다음: strict 컴파일/입력 동등성 확인 → 후보 JS를 격리된 빌드에 적용·실제 입력/오프라인 회귀 → 개발 변경 반영/서브경로/기존 설치 마이그레이션·전체 게이트 → 후보 통합.
- 아직 기존 게임의 TS 전환 완료 아님. HMR, FPS, AI 사용량 절감 실측·실기기·B298 충돌 검수 미완료.
- 공개판, 신캐/정규 리워크 변경 없음. 정규 63/70 · 27/70, 궁극기 코드 분석 70/70.
- 관련: [VITE_CANDIDATE.md](./VITE_CANDIDATE.md), [AGENTS.md](./AGENTS.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md).
