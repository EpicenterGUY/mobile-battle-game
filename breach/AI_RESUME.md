# BREACH AI 재개 카드 — Vite / TypeScript 독립 후보

- 활성 브랜치: `breach-vite-candidate-b297`; 기준 입력 후보 `cd77d233` (CI 48055665238 성공).
- 공개 main: B297 `18ebf3f` (이번 변경 없음; 재조회 필수).
- Vite 8.4.1 / TypeScript 5.9.3 / Node 22.12+ 실험: `breach/vite-lab/`. SW 목록 원본을 .stage에 복사하고 probe.ts만 번들링. 게임 실행 코드 변경 없음.
- 첫 CI 48056658451 성공: 원본 바이트 비교 및 dev/preview HTTP/MIME 검사. 개발 서버 시작 로그 249ms(단일 CI 표본).
- CI 48057357310: 설치·타입 검사 성공, Playwright 1.56의 Ubuntu 26.04 미지원으로 브라우저 설치 실패. 런타임 회귀 미실행.
- `e06e9c7`: 위 CI에서 생성한 lockfile(44개 패키지) 고정. `2ca1f8c`: Ubuntu 24.04 및 npm ci로 변경. CI 48057475309: npm ci·타입 검사·Chromium 설치·42개 파일 3,163,320바이트 동일·HTTP/MIME 검사 통과, dev의 SW 준비 대기 30초 초과. 루트 URL의 precache 대응을 가설로 수정(`292e845`, `1b3a812`), 양 서버에서 `/` 바이트 비교 추가. CI 48057887762 실패: 빌드·원본 일치 통과, dev 서버 연결 불가. `a8497cc`에서 middleware 등록 함수가 Vite 후처리 훅으로 해석될 반환값을 제거, `3ff1936`에서 실패 시 서버 로그 출력. 실제 시작/오프라인 검증은 재실행 결과 필요.
- 브라우저 검증: dev/preview 각각 70인 및 TypeScript probe, 기존 서버와 207 DOM 대조, 새 오프라인 설치; preview에서 기존 browser_regression의 전투/로스터/연구소/캐시 재사용. 실제 설치 마이그레이션·실기기·전체 별도 규격 게이트·HMR 및 FPS 미검증.
- 다음: `3ff1936` CI 확인/실패 수정 → Vite 변경 반영/경로 호환·전체 게이트 → 실제 독립 런타임 모듈 TypeScript 점진 전환 검토 → 후보 통합·공개 배포 승인.
- 공개판, 신캐/정규 리워크 변경 없음. 정규 63/70 · 27/70, 궁극기 코드 분석 70/70.
- 관련: [VITE_CANDIDATE.md](./VITE_CANDIDATE.md), [AGENTS.md](./AGENTS.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md).
- 이번 단계는 TypeScript 실험이지 기존 게임 전환 완료나 AI 사용량 개선 증거가 아니다.
