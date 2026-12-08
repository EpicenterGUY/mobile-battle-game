# BREACH AI 재개 카드 — 입력 후보

- 활성 브랜치: `breach-input-candidate-b297`
- 공개 main 기준: B297 `18ebf3f` (재조회 필수)
- 최근 런타임/검증: 고유 자원 텍스트 출력·추가 스킬 슬롯·보조/보급 HUD 표현 분리 및 174 DOM 표본 요청(54 조작 + 120 HUD). 게임 변경 커밋은 git log/HEAD 확인.
- 검증: 직전 e70f47f CI 48048428084 compare job 전체 성공. 신규 HEAD CI 실제 결론 확인 필요.
- 측정: HTML -979, control-view +1722, 합계 743 UTF-16 코드 단위. 토큰/전송량/FPS 실측 아님.
- 다음: 신규 CI 확인/실패 수정 → 재시전/장비/훈련 HUD 표현 경계 및 모듈 크기 검토. 최신 handoff 참조.
- 미검증: 물리 기기, 실제 포인터 캡처/스킬 이벤트 연쇄, 기존 설치 마이그레이션, B298 충돌.
- 범위: 후보 브랜치만. 공개 배포, 신캐, 정규 리워크 진척 변경 금지. 강제 push 금지.
- 정규 리워크: 63/70 · 27/70; 궁극기 코드 분석 70/70.
- 상세 규칙: [AGENTS.md](./AGENTS.md), [DEV_START.md](./DEV_START.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md) 최신 절.
- 조회 규칙: HEAD/CI를 먼저 확인하고 수정 대상 함수와 호출부만 읽는다. 전체 자동 회귀는 그대로 실행한다.
- 종료 시 재개 카드와 상세 인수인계를 갱신. 카드와 HEAD/CI가 충돌하면 최신 GitHub 증거 우선.
