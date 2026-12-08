# BREACH AI 재개 카드 — B300

## 지금 할 일
- 퀴버 특별 재감사 [#94](https://github.com/EpicenterGUY/mobile-battle-game/issues/94): 공격 모션 통과·평상시 양손 파지 검사 수정 후 새 CI/시각 확인 → [탄창 운용형 스킬 재설계 가안](./QUIVER_REDESIGN.md) 별도 구현 → 실전/시각 비교. 리퍼·오르빗·오로라 품질 기준 참고. 후반 표시 순번 51–70 재감사 유지.
- 정규 1차 글리프, 2차 램파트·캘리버·텍톤 별도 진행. 1차 69/70, 2차 33/70, 궁극기 코드 분석 70/70. 신규 6인 동결.
- 모션 평가기 검증, 자동 밸런스 시뮬레이터·통합 개발 관리 후속. 자동 검사 성공만으로 시각 등급 A/S 승인 금지.

## 기준 및 활성 후보
| 범위 | 기준 HEAD (재조회 필수) | 최근 확인 |
|---|---|---|
| main | ee17c543fcdaba35116908af02ba5d96f0e1f035 (설계 문서) | [출시 준비 CI 48105836854](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48105836854) 성공 |
| breach-quiver-quality-b300 | 0114e43d749e759900163e49ea6825f7dce07ea7 | 새 CI 미확인; [48107062037](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48107062037) 실패 원인 확인 |
| breach-motion-assessment-b300 | 80873b12c30b8969465dcb350f462010726d8652 | [48104133956](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48104133956) 성공 |

- 공개 B300 런타임 bb3bcee; B299 5c001b0. [Pages 48090498274](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48090498274) 성공 기록. 공개 접근 별도 확인. B300 27/27·전투92·파지1728·보행568+특수20·시점630; [검증](./tests/browser_b300.py).
- 퀴버 [FX CI 48104989002](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48104989002) 성공; E/Q 렌더 변경, 판정 보존. 공격 모션 b134Pose 분리(48105776237 성공). b144GripRig 지상 비활성 정밀/연사 보조손과 총기 각도 분리, 전투 판정 미변경. 48107062037의 전투 데이터 15개·자세 케이스 96개 동일, FX 전용 자세 불변 assertion 실패. 162쌍/24 비교 시트 artifact 16189336987 확보. 0114e43에서 지상 수평 퀴버 양 모드만 허용, 다른 자세·캐릭터·전투 동등성 검사 유지. 새 CI 및 실제 이미지 확인 필요. 시각 승인 및 main 통합 미완료.
- AI 제작실 PR #95 main 통합, 자동 AI 호출/엔진 적용 없음. [제작 도구](./tools/HERO_EDITOR.md). release_packet.py 최종 후보 검증·통합 근거 별도 확인.

## 초경량 재개 규칙
1. main과 이번 작업 후보 HEAD만 확인. 실행 상태는 SHA별 1회, 이름/결론/ID만 출력. 동일 진행 중 CI 반복 조회 금지.
2. [DEV_START](./DEV_START.md)·[AGENTS 12기준](./AGENTS.md)·[로드맵](./ROADMAP.md)에서 필요한 절만 읽는다. [인수인계](./REWORK_HANDOFF.md)는 해당 배치만 조회한다.
3. dev.py/symbol_nav.py/source_packet.py로 대상 함수 전체와 호출자만 읽고 중복 구간 합치기. 기본 대화 반환량 목표: 소스 제외 메타데이터 3000자 이내. 필요시 확대, 필수 검수 생략 금지.
4. CI에서 기존 회귀 실행; 실패 원문과 필요한 시각 증거만 별도 조회. evidence_digest.py/evidence_inventory.py/release_packet.py 활용. 검증 SHA와 문서 SHA 구분.
5. 끝날 때 다음 대상·실제 변경·근거·미검증만 갱신. 상세 이전 상태는 [직전 카드 원본](https://github.com/EpicenterGUY/mobile-battle-game/blob/06f7d712c91b71c8a76e376d82822aa406aa4263/breach/AI_RESUME.md) 및 [이력](./AI_RESUME_HISTORY.md) 참조. [AI 이전](./AI_PORTABILITY.md).

실기기·장기 대전·장비/레벨 밸런스·주관적 음향/타격감·난전 전수 미검증. 계정 사용량 절감/읽기 전용 방지는 보장하지 않음. 코덱스 잔여율은 사용자 화면 기준.
