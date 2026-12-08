# BREACH AI 재개 카드 — 입력 후보

- 활성 브랜치: `breach-input-candidate-b297`
- 공개 main 기준: B297 `18ebf3f` (재조회 필수)
- 최근 런타임 변경: 이 카드와 같은 커밋 — 조작 UI 표시 3개 헬퍼 추출, 로더/SW 동기화
- 검증: CI 48026944059 성공(입력 27개 DOM 및 full). 현재 UI 후보 push CI 확인 필요(24개 DOM 비교 및 새 오프라인 포함)
- 다음: 현재 UI 후보 push CI 확인/실패 수정 → renderSettings 표현 분리 경계 조사. 최신 handoff 참조.
- 미검증: 물리 기기, 실제 포인터 캡처/스킬 이벤트 연쇄, 기존 설치 마이그레이션, B298 충돌
- 범위: 후보 브랜치만. 공개 배포, 신캐, 정규 리워크 진척 변경 금지. 강제 push 금지.
- 정규 리워크: 63/70 · 27/70; 궁극기 코드 분석 70/70.
- 상세 규칙: [AGENTS.md](./AGENTS.md), [DEV_START.md](./DEV_START.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md) 최신 절.
- 조회 규칙: HEAD/CI를 먼저 확인하고 수정 대상 함수와 호출부만 읽는다. 전체 자동 회귀는 그대로 실행한다.
- 작업 종료: 이 카드와 상세 인수인계를 갱신한다. 카드 기록이 HEAD/CI와 충돌하면 최신 GitHub 증거가 우선한다.
