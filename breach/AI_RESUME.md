# BREACH AI 재개 카드 — B297.1 출시 후보

- 활성 출시 브랜치: `breach-release-b297-1` (역사 후보 `breach-vite-candidate-b297`). 공개 main B297 `18ebf3f` 유지; 매 작업 재조회. B298 예약 보존.
- Vite 8.4.1/TS 5.9.3, lockfile 44개 패키지. 입력 정책 9개 함수 TS 변환, 3,596 동등성 표본 통과. CI 48059203267: 실제 typed Vite 런타임, 다른 41개 파일 원본 일치, 70인, dev/preview 207 DOM씩, 전투·60인·연구소·새 오프라인 통과.
- 개발 변경 반영: JS 329.19ms, TS 1088.96ms 중앙값, 각 3회 별도 CI runner, SW 차단 및 명시적 reload. 상태 보존 HMR/기존 대비 AI 사용량 절감/FPS 실측 아님.
- 통합 full CI 48060546099·48061704052 성공: 입력 정책/DOM 소유권/HUD/저장/음향/접촉 FX·전투/정적 번들/전체 프로필. 기존 dev/FX/audio/settings/input 후보 모두 Vite 조상 확인.
- CI 48061703998: 기존 설치 Pages 서브경로 이전 및 B999 시험 전용 타이틀 업데이트 통과. fixture HTTP no-store 및 서버측 실제 네트워크 차단 사용. 공개 SW 정책 변경 없음.
- B297.1 실제 출시 후보 CI 48062344005 성공: 패키지 42개 런타임 파일, 버전 관련 4개만 dist 대비 변경, 실제 타이틀 업데이트/오프라인 연구소 통과. artifact 16168453407 다운로드하여 42개 해시·크기 모두 직접 대조, 3,164,428 bytes; ZIP SHA256 ea619228ad91dad515641f52f7edd3baaea04eab5dfa6a88b5b4061993f09568. 후보 미배포.
- `6825a36`·`0c5946d`: B297.1 패키지 SHA256 확인 후 일회용 CI checkout에 설치하여 정확한 버전 파일의 full 검수 및 검사 후 재해시. 실제 배포 동작 없음. CI 48062825452, 48062825374 모두 성공. 48062343889: success.
- 출시 readiness CI 48063974940 실패 (`75f9e0d`): generated runtime/build, full regression, Vite dev/preview 70인/207 DOM 및 오프라인 통과. Vite preview 캘리버 SHIFT에서 발사 cue는 있었으나 8 pose snapshot 시 적 HP 2000. `e696234`에서 캘리버 실제 HP 감소를 최대 1500ms 대기 후 기존 단언을 그대로 검수하도록 테스트만 수정. 명중 지연 가설이며 아직 성공 미확인; 재발 시 실제 탄도/충돌 및 준비 상태 조사. 신규 CI 48064763284 대기. 게임 런타임 변경 없음.
- 다음: 최신 출시 브랜치 readiness CI 전체 성공 확인 → main fast-forward 전 공개 배포 승인/검수. 실패 시 배포 금지. `fc4aa5a`에서 실제 5개 배포 파일의 Git blob SHA가 패키지와 동일함을 확인. TypeScript 원본 수정 후 `cd breach/vite-lab && npm run sync-input`으로 배포용 JS 갱신. 기존 B297 전용 fixture는 역사 후보에서 재현.
- 정규 1차 63/70, 2차 27/70, 궁극기 코드 분석 70/70 유지. 신캐·전투 규칙 변경 없음. 실기기·시각 품질·AI 사용량 실측·B298 병합 충돌 미검증.
- 관련 [VITE_CANDIDATE.md](./VITE_CANDIDATE.md), [AGENTS.md](./AGENTS.md), [REWORK_HANDOFF.md](./REWORK_HANDOFF.md).
