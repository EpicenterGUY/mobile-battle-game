# BREACH AI 재개 카드 — 입력 후보

- 활성 브랜치: `breach-input-candidate-b297`
- 공개 main 기준: B297 `18ebf3f` (재조회 필수)
- 최근 런타임 변경: `8bc8e24` — 키보드 해제·입력 소유권 초기화 분리, 기존 순서 유지
- 검증: 직전 CI 48021784978 성공; 신규 27개 DOM 비교/전체 회귀는 `f19d921` push CI 확인 필요
- 다음: [CI 48026944059](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48026944059) 결론 확인 → 성공 시 음향 버튼 표시·설정 화면 표시만 소규모 UI 추출 및 DOM 대조, 실패 시 입력 후보 수정. UI 경계 조사 기록 `3380078` 완료(런타임 변경 없음).
- 미검증: 물리 기기, 실제 포인터 캡처/스킬 이벤트 연쇄, 기존 설치 마이그레이션, B298 충돌
- 범위: 후보 브랜치만. 공개 배포, 신캐, 정규 리워크 진척 변경 금지. 강제 push 금지.
- 정규 리워크: 63/70 · 27/70; 궁극기 코드 분석 70/70.
- 상세 규칙: [AGENTS.md](./AGENTS.md), [DEV_START.md](./DEV_START.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md) 최신 절.
- 조회 규칙: HEAD/CI를 먼저 확인하고 수정 대상 함수와 호출부만 읽는다. 전체 자동 회귀는 그대로 실행한다.
- 작업 종료: 이 카드와 상세 인수인계를 갱신한다. 카드 기록이 HEAD/CI와 충돌하면 최신 GitHub 증거가 우선한다.
