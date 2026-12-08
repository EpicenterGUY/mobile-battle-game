# BREACH AI 재개 카드 — 입력 후보

- 활성 브랜치: `breach-input-candidate-b297`
- 공개 main 기준: B297 `18ebf3f` (재조회 필수)
- 최근 런타임/검증: 설정·경기 HUD·전투 HUD 파일 분할, 207 DOM 비교 유지 및 신규 오프라인 자원 검사 요청.
- 검증: 직전 9e92267 CI 48054840792 전체 성공. 신규 HEAD CI 실제 결론 확인 필요.
- 측정: control-view 12427 → 3461 / 3035 / 5931 UTF-16 코드 단위; 합계 동일. 실제 토큰/전송량/FPS 실측 아님.
- 다음: 신규 CI 확인/실패 수정 → 별도 Vite 실험 후보, [VITE_CANDIDATE.md](./VITE_CANDIDATE.md).
- 미검증: 물리 기기, 실제 포인터 캡처/스킬 이벤트 연쇄, 기존 설치 마이그레이션, B298 충돌.
- 범위: 후보 브랜치만. 공개 배포, 신캐, 정규 리워크 진척 변경 금지. 강제 push 금지.
- 정규 리워크: 63/70 · 27/70; 궁극기 코드 분석 70/70.
- 상세 규칙: [AGENTS.md](./AGENTS.md), [DEV_START.md](./DEV_START.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md) 최신 절.
- 조회 규칙: HEAD/CI를 먼저 확인하고 수정 대상 함수와 호출부만 읽는다. 전체 자동 회귀는 그대로 실행한다.
- 종료 시 재개 카드와 상세 인수인계를 갱신. 카드와 HEAD/CI가 충돌하면 최신 GitHub 증거 우선.
