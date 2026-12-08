# BREACH AI 재개 카드 — B300

## 지금 할 일
- 퀴버 특별 재감사 [#94](https://github.com/EpicenterGUY/mobile-battle-game/issues/94): 공격 모션·파지 CI 통과, 시각 확인 별도 → 역행 궤도 Q/정밀 E 회수 후보 검증 → 연사 E/SHIFT·FX·도감/연구소 재설계 및 실전 비교. 리퍼·오르빗·오로라 품질 기준 참고. 후반 표시 순번 51–70 재감사 유지.
- 정규 1차 글리프, 2차 램파트·캘리버·텍톤 별도 진행. 1차 69/70, 2차 33/70, 궁극기 코드 분석 70/70. 신규 6인 동결.
- 모션 평가기 검증, 자동 밸런스 시뮬레이터·통합 개발 관리 후속. 자동 검사 성공만으로 시각 등급 A/S 승인 금지.

## 기준 및 활성 후보
| 범위 | 기준 HEAD (재조회 필수) | 최근 확인 |
|---|---|---|
| main | ee17c543fcdaba35116908af02ba5d96f0e1f035 (설계 문서) | [출시 준비 CI 48105836854](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48105836854) 성공 |
| breach-quiver-quality-b300 | 0114e43d749e759900163e49ea6825f7dce07ea7 | [48108768325](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48108768325) 성공 |
| breach-motion-assessment-b300 | 80873b12c30b8969465dcb350f462010726d8652 | [48104133956](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48104133956) 성공 |

- 공개 B300 런타임 bb3bcee; B299 5c001b0. [Pages 48090498274](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48090498274) 성공 기록. 공개 접근 별도 확인. B300 27/27·전투92·파지1728·보행568+특수20·시점630; [검증](./tests/browser_b300.py).
- 퀴버 [FX CI 48104989002](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48104989002) 성공; E/Q 렌더 변경, 판정 보존. 공격 모션 b134Pose 분리(48105776237 성공). b144GripRig 지상 비활성 정밀/연사 보조손과 총기 각도 분리, 전투 판정 미변경. 48107062037의 전투 데이터 15개·자세 케이스 96개 동일, FX 전용 자세 불변 assertion 실패. 162쌍/24 비교 시트 artifact 16189336987 확보. 0114e43에서 지상 수평 퀴버 양 모드만 허용, 다른 자세·캐릭터·전투 동등성 검사 유지. 새 CI 성공, 실제 이미지 심미 검수 필요. 시각 승인 및 main 통합 미완료.
- AI 제작실 PR #95 main 통합, 자동 AI 호출/엔진 적용 없음. [제작 도구](./tools/HERO_EDITOR.md). release_packet.py 최종 후보 검증·통합 근거 별도 확인.

## 퀴버 전투 실험 (공개 미반영)
- 브랜치 `breach-quiver-combat-b300` (파지 검증 SHA 0114e43 기반), 런타임 fb0765d, 검수 a614f8a. Q 이중 탄창 가안은 밋밋한 버프 우려로 보류: 실제 탄이 0.34초 후 사수의 그 순간 위치를 향해 한 번 역행, 최대 4탄 지출, 탄당 10.5/12.5 피해, 각 통과 관통 3 및 감쇠, 엄폐 차단, 헤드샷 제외. 정밀 E는 첫 실제 HP 감소에서 일반 탄약 1회 회수. 역행 탄도/반전 및 회수 FX 후보. 연사 E·SHIFT·기본 공격 미변경.
- `browser_quiver_combat.py` 및 전용 workflow 추가. 1/2/4탄 양 태세, 귀환 각도 샘플, 엄폐·사망, E 적중/실패/보호 및 비대상 기존 B300 비교 검증 예정. 초기 CI 48109855216 조회 시 실행 중. 8e4103a에서 E 관통 2명 명중에도 1탄만 회수, Q 왕복 각각 1회 접촉 및 종료를 추가 자동 검사로 커밋(새 결과 미확인). main 대비 후보 13커밋 앞/38커밋 뒤였으므로 최종 통합은 변경분만 이식·최신 main 회귀 필수. 공개 main 런타임 변경 금지. 도감/연구소·변질/봇 설명·전체 70인·실기기·실제 FX 품질 및 반사/리스폰/궁극기 밸런스 별도 검수. [이전 설계](./QUIVER_REDESIGN.md)는 이력으로 보존.

- `24215bc` CI [48110900457](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48110900457) 성공: Q 왕복, 정밀 E 다중 관통 1회 회수, 연사 3발 예약·개별 조준·행동 제한·사망/리셋 취소 및 비대상 비교. `1bbd477` 정밀 E/Q 전용 실제 총구·탄도 일치 FX, Q 단일 축 발사와 탄약 압축 표시(가짜 다발 제거), 아군/적군 톤 및 저품질 분기. `0d6f461` 실제 총구 좌표/각도, 옛 FX 부재, 회수 1회, 연사 발사별 FX, 양방향 SHIFT 속도·태세 검사 추가. 신규 CI 48111472122 in_progress/미결. 공개 미반영. 다음: 실제 시각 캡처·타격 FX/음향·도감/연구소·변질·장비·팀전·전체 70인 회귀 및 정규 글리프/램파트·캘리버·텍톤 병행.

## 병행 트랙
- CI 경량화 후보 e11f6c59: 출시 준비 48098306515 및 compact CI 48097548719 성공 확인. 공개 통합 여부는 별도. Vite 후보 63488b73 문서 HEAD에는 push 실행 없음; 실제 런타임 증거 SHA 확인 필요. 정규 글리프/램파트·캘리버·텍톤과 후반 51–70 재감사, 모션 평가기·자동 밸런스·관리 시스템 순서 보존.
- 퀴버 연사 E/SHIFT 후보 구현 4eef81b, 검증 24215bc: 기존 3발 즉발 대신 0.12초 간격 3발, 매 발사 순간 조준, 탄약 일회 예약, 진행 중 기본/스킬/이동지원/장전 제한, 사망·리스폰 취소, 예약 HUD 및 발사별 총구 FX·음향·태세별 전환 FX. SHIFT 기존 속도/변질 효과 유지. 테스트 실행 및 시각 승인 미확정; 실제 프레임/조준 파지·도감/연구소·팀전/장비 검수 남음. 후보에서만 작업.

## 초경량 재개 규칙
1. main과 이번 작업 후보 HEAD만 확인. 실행 상태는 SHA별 1회, 이름/결론/ID만 출력. 동일 진행 중 CI 반복 조회 금지.
2. [DEV_START](./DEV_START.md)·[AGENTS 12기준](./AGENTS.md)·[로드맵](./ROADMAP.md)에서 필요한 절만 읽는다. [인수인계](./REWORK_HANDOFF.md)는 해당 배치만 조회한다.
3. dev.py/symbol_nav.py/source_packet.py로 대상 함수 전체와 호출자만 읽고 중복 구간 합치기. 기본 대화 반환량 목표: 소스 제외 메타데이터 3000자 이내. 필요시 확대, 필수 검수 생략 금지.
4. CI에서 기존 회귀 실행; 실패 원문과 필요한 시각 증거만 별도 조회. evidence_digest.py/evidence_inventory.py/release_packet.py 활용. 검증 SHA와 문서 SHA 구분.
5. 끝날 때 다음 대상·실제 변경·근거·미검증만 갱신. 상세 이전 상태는 [직전 카드 원본](https://github.com/EpicenterGUY/mobile-battle-game/blob/06f7d712c91b71c8a76e376d82822aa406aa4263/breach/AI_RESUME.md) 및 [이력](./AI_RESUME_HISTORY.md) 참조. [AI 이전](./AI_PORTABILITY.md).

실기기·장기 대전·장비/레벨 밸런스·주관적 음향/타격감·난전 전수 미검증. 계정 사용량 절감/읽기 전용 방지는 보장하지 않음. 코덱스 잔여율은 사용자 화면 기준.
