# BREACH AI 재개 카드 — B300
재개 진입점: [루트 AGENTS](../AGENTS.md). 아래는 마지막 확인 기록이며 HEAD/CI는 해당 작업에서만 재확인. 상세 근거·수치·실험 이력은 [압축 전 원본](https://github.com/EpicenterGUY/mobile-battle-game/blob/79b2a7f47d9bb6c400b8c0b992da804e6fec21bf/breach/AI_RESUME.md)과 [이력](./AI_RESUME_HISTORY.md)에 보존.

## 다음 작업
- 우선 퀴버 [#94](https://github.com/EpicenterGUY/mobile-battle-game/issues/94): 신규 발사 FX CI 48111472122 성공 → 신규 피격 FX 5c8f743 및 검사 c746ffa CI 48112874035 (이번 조회 실행 중) 다음 세션에서 확인 → 음향 후보 5c014f2 및 검사 073686b CI 48113990387 대기 → 실제 청취·시각 캡처·스킬 연계 평가. 리퍼·오르빗·오로라 품질 기준. 후보만 수정.
- 정규 리워크: 1차 글리프(69/70), 2차 램파트·캘리버·텍톤(33/70), 궁극기 분석 70/70. 후반 표시 순번 51–70 재감사 유지. 신규 6인 동결.
- 병행 대기: CI 경량화/Vite 실제 typed 런타임 증거·통합, 모션 평가기, 자동 밸런스 시뮬레이터, 통합 개발 관리. 제작실 PR #95 기반 통합(자동 AI 호출·엔진 적용 없음). 자세한 순서 [ROADMAP](./ROADMAP.md).

## 활성 후보·근거 (최신 원격 상태 아님)
| 범위 | 마지막 확인 코드/근거 |
|---|---|
| 공개 B300 | bb3bcee; Pages 48090498274 성공 기록, 공개 접근 별도. 27/27·전투92·파지1728·보행568+특수20·시점630. |
| main | ee17c543 설계 문서 기준 이후 AI 작업 규칙 문서 갱신; 실제 HEAD 재조회. |
| breach-quiver-quality-b300 | 0114e43, CI 48108768325 성공. 파지/모션, 162쌍/24 비교 시트 artifact 16189336987; 실제 시각 승인 남음. |
| breach-quiver-combat-b300 | 24215bc CI 48110900457 성공. 발사 FX 1bbd477, 검증 0d6f461; CI 48111472122 성공(0d6f461707fa19029fa56251aebf7d60980ff012). |
| breach-motion-assessment-b300 | 80873b12, CI 48104133956 성공. |
| CI 경량화 / Vite | e11f6c59: 48098306515/48097548719 성공. Vite 63488b73 문서 HEAD에는 push 실행 없음; 실제 런타임 SHA 별도 확인. |

## 퀴버 핵심 기믹 (공개 미반영)
Q 실탄 최대 4발, 0.34초 뒤 사수 현재 위치로 역행, 탄당 10.5/12.5 피해, 관통 3·감쇠·엄폐 차단·헤드샷 제외. 정밀 E 첫 실제 HP 감소에서 일반탄 1회 회수. 연사 E 0.12초 간격 3발, 발사 순간 조준, 탄약 일회 예약, 다른 행동 제한 및 사망/리스폰 취소. SHIFT 속도/변질 유지. 정밀 E/Q 실제 총구·탄도 전용 FX 및 연사 발사별 FX. [이전 설계](./QUIVER_REDESIGN.md).
통합 전에 최신 main 회귀, 도감/연구소·변질·장비·팀전·70인, 실제 시각 및 음향 검수. 후보 분기 이력 주의(이전 13 ahead/38 behind).

## 작업 규칙
해당 심볼/호출자·필요 절만 조회; CI SHA별 1회; 일반 메타데이터 3000자 목표. [12개 기준](./AGENTS.md)·[도구](./DEV_START.md)·[배치 이력](./REWORK_HANDOFF.md)·[AI 이전](./AI_PORTABILITY.md). 자동 성공≠A/S 시각 승인. 실기기·장기 대전·장비/레벨·음향/타격감·난전 전수 미검증. 계정 한도 절감 보장 없음. 종료 시 현재 다음 작업/근거/미검증만 갱신하고 이전 카드 고정 링크 보존.

- AI 측정기 `tools/context_meter.py` 추가(cddcd5c): `python breach/tools/context_meter.py --log /tmp/breach-session.jsonl --kind metadata --label status -- python breach/tools/dev.py status`. 작업 단위별 새 로그, source/evidence 별도 분류. 출력·종료코드 보존, 메타데이터 누적 3000자 초과 경고. 로컬 단위 검사 통과; CI/실제 계정 사용량 미측정. CLI 출력용이며 채팅 커넥터는 반환 문자수 별도 집계.

- 퀴버 피격 FX 5c8f743: 실제 HP 감소에만 정밀/연사/왕복 Q별 충돌점 전용 효과. 검사 c746ffa: 왕복 각 1회·정밀 관통·연사 3회·엄폐/실패/보호. CI 마지막 조회 [{"id":48112874035,"name":"Breach Quiver combat experiment","status":"in_progress","conclusion":null}]. 실제 프레임 심미·음향·전체 회귀·공개 통합 미완료.
- AI 조회 도구 `tools/symbol_packet.py` (95cefc6): `--symbol bQTurn --symbol bQVolleyRound --plan-only` 또는 제한된 소스 미리보기. 기존 locate/packet 재사용, 중복 병합·예산 초과 거절, 완전한 함수/호출자는 별도 확인. 테스트 추가 b7b5676, 경로 제한 CI c1cb734. CI 48113473573 성공(c1cb734): 단위 검사와 실제 소스 계획/패킷 smoke 통과. 계정 사용량 미측정.

- 퀴버 음향 후보 5c014f2: 실제 피해 시 왕복/정밀/연사 3단계 음색 분리, 기존 타격 게이트·음량·동시 발음 제한 유지, 왕복 전환/탄약 회수 로컬 피드백. 수치/탄약 규칙 변경 없음. 검사 073686b: 6개 고유 음색, 실제 명중 라우팅, 엄폐/보호/빗나감 배제, 왕복/회수 피드백. CI 48113990387 queued, 청취·시각 승인 및 전체 회귀 미완료. 이전 피격 CI 48112874035 이번 조회 in_progress. 공개 통합 금지.
