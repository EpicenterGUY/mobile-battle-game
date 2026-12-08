# BREACH AI 재개 카드 — Vite 독립 후보

- 활성 브랜치: `breach-vite-candidate-b297`; 기준 입력 후보 `cd77d233` (CI 48055665238 성공).
- 공개 main: B297 `18ebf3f` (이번 변경 없음; 재조회 필수).
- Vite 8.4.1 / Node 22.12+ 독립 실험: `breach/vite-lab/`. SW precache 목록과 sw.js를 원본 그대로 별도 .stage에 복사, probe.html만 모듈 번들링; dist 원본 바이트 비교. 개발/미리보기 포트 5175/4175로 공개 서비스와 격리.
- CI 요청 커밋 `5ba4d4b`: 빌드·원본 비교·HTTP 응답/MIME 검사 및 lockfile 증거 생성. 결과 확인 전 성공 처리 금지. lockfile 저장소 고정 및 실제 브라우저 실행 아직 미완료.
- 다음: CI 확인/실패 수정, lockfile 검토 후 고정, 실제 70인/207 DOM/오프라인·실전 및 기존 전체 회귀. 개발 변경 반영 시간과 AI 조회 범위는 별도로 계측.
- 기존 게임 코드, SW, 공개 배포, 신캐/정규 리워크 변경 없음. 정규 63/70 · 27/70, 궁극기 코드 분석 70/70.
- 관련 규칙: [VITE_CANDIDATE.md](./VITE_CANDIDATE.md), [AGENTS.md](./AGENTS.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md).
- 이 단계는 보존 baseline 실험이며 게임 코드 자체 ESM 전환, HMR, 실제 FPS·AI 사용량 개선 증거가 아님.
