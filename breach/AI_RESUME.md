# BREACH AI 재개 카드

- **우선 품질 피드백**: [퀴버 및 후반 캐릭터 재감사 #94](https://github.com/EpicenterGUY/mobile-battle-game/issues/94) · [로드맵](./ROADMAP.md#b300-이후--사용자-실플레이-기반-품질-재감사-우선). 퀴버 자세·전투 구조·FX 특별 리워크를 우선한다. 후반 51–70 표시 순번부터 질적 재감사, 기존 12개 기준 유지. 1차/2차 이력은 현재 품질 승인과 별개이며 자동 회귀 통과만으로 A/S를 판정하지 않는다. 정규 글리프/램파트·캘리버·텍톤은 별도 순서 유지.

- B300 런타임 기준은 `bb3bcee`, 비교 기준은 B299 `5c001b0`이다. [B300 인수인계](./REWORK_HANDOFF.md#b300-정규-리워크와-난전-fx) · [main 출시·배포 실행](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)
- 정규 1차 **69/70**, 2차 **33/70**, 전체 궁극기 코드 분석 **70/70**. 레반트·녹스의 다음 타격 예고, 퀴버의 소비·보충 탄수, 메리디언의 궁극기 차수, 업드래프트의 상승·밀치기, 래티스의 회랑과 바리온의 난전 FX를 갱신했다.
- B300 전체 27/27, 통제 전투 92개, 이전 B299 전투 90개, 지상·공중 5도 간격 파지 1,728개, 전원 보행 568개와 특수형 20개, B299 모션 연구소 630개 시점 비교. PC와 Fold 커버·내부 실제 브라우저 입력, B299→B300 캐시와 오프라인 연구소를 검수했다. [B300 검증](./tests/browser_b300.py)
- 다음 정규 순서는 1차 글리프와 2차 램파트·캘리버·텍톤이다. 신규 6인 동결을 유지한다. 실기기, 장기 대전과 장비·레벨별 밸런스, 주관적 음향·타격감과 난전 조합 전수는 후속이다.
- 시작 때 최신 원격 `main`과 실제 Pages 상태를 확인한다. `dev.py`, `dev_plan.py`, 70인 인덱스 한 번, `batch_prepare.py`, `symbol_nav.py`, `source_packet.py`를 이용해 탐색한다. 동일 실행 증거는 `evidence_digest.py`와 `evidence_inventory.py`로 확인하고 실패 원문은 필요한 범위만 읽는다. [개발 시작점](./DEV_START.md) · [12개 필수 기준](./AGENTS.md)

## 병행 제작 도구

- AI 협업 기획실·고급 편집기·검토용 변경안 및 요청서 검사: 후보 CI [48101978347](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48101978347) 성공, [PR #95](https://github.com/EpicenterGUY/mobile-battle-game/pull/95) main 통합. [사용법](./tools/HERO_EDITOR.md). 실제 AI 자동 호출/엔진 적용 없음. 통합 후 CI·공개 접근은 별도 확인.
- 모션 평가 후보 `breach-motion-assessment-b300`: 보행·검수 큐·파지. 의존성 설치 순서 수정 후 실제 CI 재검증 필요. 퀴버 후보 `breach-quiver-quality-b300`: [B300 기준 캡처 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48103303991) 성공, 전투 15·비교 자세 96. 실제 시각 평가 및 리워크는 미완료. 리퍼·오르빗·오로라 품질 비교 방향은 ROADMAP 참조.

- 퀴버 FX-only 전후 비교 CI [48104989002](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48104989002) 성공: 통제 전투·자세 자료 동일, E/Q 렌더 변경 조건 통과. 후보 `dd505b75337ab3a33c53e25ff84deddcf614ec6e`에 전후 이미지 병렬 검수 시트·목록 생성 추가(새 CI 미확인). 정밀/연사 모두 피해·탄수 중심인 구조는 별도 역할 재설계 대상으로 유지하며, FX 변경과 판정 변경을 분리해 검증한다. 자세 변경과 주관적 승인, main 통합은 미완료.

- 퀴버 시각 시트 첫 CI `48105366626`는 YAML 문자열 삽입 오류로 실패(작업 생성 없음). `502f2606358ecc6f1804185f55770805170b1121`에서 수정, 재검증 [48105629605](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48105629605) 진행 중. `a6ff0f8a83fcf5916de2a07c080b6ccbe3a95f95`에서 b134Pose의 정밀/연사 및 SHIFT/E/Q 공격 모션 트랙을 분리했다. 전투 코드·평상시 파지 미변경, 최신 CI 및 실제 렌더 검수 미확인. 차후 평상시 파지/역할·스킬 재설계와 기존 정규 배치를 유지한다.

## B300 출시 확인 및 다음 작업

- B300 인수인계 기록 커밋은 `46211dc672d1a9458acce0820ef9a4ffbbad6673`. [Pages](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48090498274) 성공 확인. [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48090498752)는 브라우저 설치 중 취소된 작업을 재실행하여 전체 단계 성공을 확인했다. 최신 원격 실행과 공개 게임은 작업 시작 시 확인한다.
- CI 조회·검수 자료 목록·보고서 자동화의 후보 검증은 [48095824882](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48095824882)에서 성공했다. 통합 요약 도구 `release_packet.py`의 최종 후보 검증 및 main 반영은 별도 확인한다.
- 다음 배치: 1차 글리프, 2차 램파트·캘리버·텍톤. B300을 불필요하게 다시 수행하지 않되 필요한 실패 검사와 기존 회귀는 모두 수행한다. 이전 12개 품질 기준과 미검증 사항은 유지한다.
- 코덱스 한도는 사용자 화면에서 실제 잔여율을 확인한다. 추가 재설정권을 가정하지 않는다. 클로드 이전 절차는 [AI_PORTABILITY.md](./AI_PORTABILITY.md), 이전 재개 카드와 경량화 증거는 [AI_RESUME_HISTORY.md](./AI_RESUME_HISTORY.md) 참조.
