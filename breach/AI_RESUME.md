# BREACH AI 재개 카드 — B301 퀴버

- 최신 원격 main, 활성 후보 및 Pages를 다시 확인한다. [루트 지침](../AGENTS.md) · [12개 필수 기준](./AGENTS.md) · [B301 검수 및 인수인계](./REWORK_HANDOFF.md#b301-퀴버-특별-리워크와-후반-재감사-시작)
- 퀴버 특별 리워크 런타임 `4ff00ca`, 비교 main `da8f168`, 후보 분기 `breach-quiver-integration`. 일반 GPT의 자세 `0114e43`과 전투·발사·피격·음향 `073686b`를 통합했다. 반전점과 귀환 목표, Q 단일 반동, 터치·AI 사거리를 맞췄다. 공개 배포는 [GitHub Actions](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)에서 실제 SHA와 확인한다.
- B301에서 전체 27/27, 비대상 전투 77개, 실제 양방향 전투 프레임 및 Web Audio 16개 비교, PC·Fold 커버/내부 입력과 B300→B301 설치 갱신을 검증했다. 직접 청취·주관 타격감, 실기기, 장비·레벨·장기 PvP와 난전 전수는 후속이다. [전투 검사](./tests/browser_quiver_combat.py) · [시각·음향 캡처](./tests/browser_quiver_review.py)
- 정규 1차 **69/70**의 글리프, 2차 **33/70**의 램파트·캘리버·텍톤을 이어간다. 글리프 복합 인장 후보 `df8b3dd`의 네 실전 연출·12개 판정 비교를 이어서 검수한다. [글리프 독립 브랜치](https://github.com/EpicenterGUY/mobile-battle-game/tree/breach-glyph-regular-review) 궁극기 코드 분석 **70/70**. 후반 51–70번의 80개 렌더는 초기 선별이고 12개 기준 완료 인원은 0명이다. 글리프·오로라와 램파트·텍톤의 실제 252개 모션 시점을 기준으로 삼는다.
- 모션 평가기는 별도 `breach-motion-integration`(`a21f5a2`)에서 최신 코드와 적용 범위를 확인한다. 568개 보행과 1,120개 정지 지원손 표본을 실제 엔진 두 작업 트리에서 비교했다. [최신 모션 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48127829682) [제작실 PR #95](https://github.com/EpicenterGUY/mobile-battle-game/pull/95)는 main에 병합됐다. 고정 시드 1대1은 다음 독립 자동화 과제다.
- 품질 > 안정성 > 효율 > 경량화 순서. 추가 경량화·대규모 엔진 분할·신규 6인 등록은 동결. `ㄱ`·`ㄱㄱ`·`다음`은 최신 상태를 확인한 뒤 다음 실제 개발·검수를 실행한다. 기존 이력이나 성공한 CI는 해당 SHA의 확인 범위로 읽는다.

## B301 실플레이 피드백 및 자동화
- 사용자 직접 플레이: 퀴버의 스킬 구성은 만족, 이펙트의 규모감·임팩트 부족. 기믹 유지하고 연출(특히 궁극기) 후속 검수. 후반 51–70번에 이상한 모션이 집중된다는 지적: 공격/시전/파지/관절 포함 실제 연속 프레임 우선 재감사. 자동 보행 통과와 시각 승인 구분.
- 모션 평가기 PR #98 main 병합 `d9a1dd1`, 후보 CI 48130691071: B301 보행 568/568 screen-pass, 정지·공중 파지 1120개 중 linked 560 screen-pass, no-linked-support-contact 560(해당 접촉 없음; 자연스러움 합격 아님). 통합 후 main CI 별도 확인.
- 밸런스 1v1 PR #99 후보 `a79035b`, CI 48131258113 성공: 시드 2개×좌우 4회, 동일 조건 재실행 일치, 퀴버 4승/럽처 0승(평지·AI·첫 처치 표본일 뿐 PvP 밸런스 판정 금지). PR base 갱신/mergeability 확인 필요로 병합 보류. 다음은 PR 상태 확인 후 도구 통합 및 시드/거리/역할 표본 확대. 게임 코드 및 수치 변경 없음.

## 이전 B300 재개 기록

재개 진입점: [루트 AGENTS](../AGENTS.md). 아래는 마지막 확인 기록이며 HEAD/CI는 해당 작업에서만 재확인. 상세 근거·수치·실험 이력은 [압축 전 원본](https://github.com/EpicenterGUY/mobile-battle-game/blob/79b2a7f47d9bb6c400b8c0b992da804e6fec21bf/breach/AI_RESUME.md)과 [이력](./AI_RESUME_HISTORY.md)에 보존.

## 다음 작업
- 사용자 확인: 코덱스 재설정권 이미 사용. B300에서 끊긴 게임 개발 재개가 최우선이며 재설정권 사용 권유/대기 금지. 추가 경량화 및 엔진 분할 동결. 기존 전체 CI 통과를 기반으로 퀴버 검수와 제작 자동화를 병행하며, 실제 조회량/품질 비교는 대표 작업에서만 실시. 3000자는 연성 목표, 기존 품질/출시 승인 유지.
- 우선 퀴버 [#94](https://github.com/EpicenterGUY/mobile-battle-game/issues/94): 발사 FX CI 48111472122, 피격 FX CI 48112874035(c746ffa), 음향 CI 48113990387(073686b) 모두 success. 다음은 최신 main과 후보 분기 차이 확인(22 ahead/65 behind), 실제 시각 캡처·청취·스킬 연계 평가, 전체 통합 회귀. 리퍼·오르빗·오로라 품질 기준. 후보만 수정.
- 정규 리워크: 1차 글리프(69/70), 2차 램파트·캘리버·텍톤(33/70), 궁극기 분석 70/70. 후반 표시 순번 51–70 재감사 유지. 신규 6인 동결.
- 병행 자동화: 제작실 PR #95 main 병합 확인(검토 전용, 자동 AI 호출/엔진 적용 없음). 자동 모션 평가기 후보 80873b12, CI 48104133956 성공, main과 8 ahead/67 behind; 다음은 최신 main과 충돌/회귀 검수 및 퀴버 실제 검수에 활용. 그 뒤 현행 엔진 기반 고정 시드 1v1 자동 밸런스, 3v3/레벨 확대, 통합 개발 관리. 정규 리워크를 기다리게 하지 않으며 검증/승인 생략 금지. [ROADMAP](./ROADMAP.md).

## 활성 후보·근거 (최신 원격 상태 아님)
| 범위 | 마지막 확인 코드/근거 |
|---|---|
| 공개 B300 | bb3bcee; Pages 48090498274 성공 기록, 공개 접근 별도. 27/27·전투92·파지1728·보행568+특수20·시점630. |
| main | ee17c543 설계 문서 기준 이후 AI 작업 규칙 문서 갱신; 실제 HEAD 재조회. |
| breach-quiver-quality-b300 | 0114e43, CI 48108768325 성공. 파지/모션, 162쌍/24 비교 시트 artifact 16189336987; 실제 시각 승인 남음. |
| breach-quiver-combat-b300 | 24215bc CI 48110900457 성공. 발사 FX 1bbd477, 검증 0d6f461; CI 48111472122 성공(0d6f461707fa19029fa56251aebf7d60980ff012). |
| breach-motion-assessment-b300 | 80873b12, CI 48104133956 성공. |
| CI 경량화 / Vite | 세 후보(Vite 63488b73, CI e11f6c59, phase3 c951710) 모두 main 조상, ahead 0. e11f6c59의 48098306515/48097548719 성공 확인. 최신 코드 ae55401 CI 48115273962: typed 생성 JS 일치/빌드·전체 회귀·모션 연구소/오프라인·Vite 브라우저 포함 최종 success. |

## 퀴버 핵심 기믹 (공개 미반영)
Q 실탄 최대 4발, 0.34초 뒤 사수 현재 위치로 역행, 탄당 10.5/12.5 피해, 관통 3·감쇠·엄폐 차단·헤드샷 제외. 정밀 E 첫 실제 HP 감소에서 일반탄 1회 회수. 연사 E 0.12초 간격 3발, 발사 순간 조준, 탄약 일회 예약, 다른 행동 제한 및 사망/리스폰 취소. SHIFT 속도/변질 유지. 정밀 E/Q 실제 총구·탄도 전용 FX 및 연사 발사별 FX. [이전 설계](./QUIVER_REDESIGN.md).
통합 전에 최신 main 회귀, 도감/연구소·변질·장비·팀전·70인, 실제 시각 및 음향 검수. 후보 분기 이력 주의(이전 13 ahead/38 behind).

## 작업 규칙
해당 심볼/호출자·필요 절만 조회; CI SHA별 1회; 일반 메타데이터 3000자 목표. [12개 기준](./AGENTS.md)·[도구](./DEV_START.md)·[배치 이력](./REWORK_HANDOFF.md)·[AI 이전](./AI_PORTABILITY.md). 자동 성공≠A/S 시각 승인. 실기기·장기 대전·장비/레벨·음향/타격감·난전 전수 미검증. 계정 한도 절감 보장 없음. 종료 시 현재 다음 작업/근거/미검증만 갱신하고 이전 카드 고정 링크 보존.

- AI 측정기 `tools/context_meter.py` 추가(cddcd5c): `python breach/tools/context_meter.py --log /tmp/breach-session.jsonl --kind metadata --label status -- python breach/tools/dev.py status`. 작업 단위별 새 로그, source/evidence 별도 분류. 출력·종료코드 보존, 메타데이터 누적 3000자 초과 경고. 로컬 단위 검사 통과; CI/실제 계정 사용량 미측정. CLI 출력용이며 채팅 커넥터는 반환 문자수 별도 집계.

- 퀴버 피격 FX 5c8f743: 실제 HP 감소에만 정밀/연사/왕복 Q별 충돌점 전용 효과. 검사 c746ffa: 왕복 각 1회·정밀 관통·연사 3회·엄폐/실패/보호. CI 마지막 조회 [{"id":48112874035,"name":"Breach Quiver combat experiment","status":"in_progress","conclusion":null}]. 실제 프레임 심미·음향·전체 회귀·공개 통합 미완료.
- AI 조회 도구 `tools/symbol_packet.py` (95cefc6): `--symbol bQTurn --symbol bQVolleyRound --plan-only` 또는 제한된 소스 미리보기. 기존 locate/packet 재사용, 중복 병합·예산 초과 거절, 완전한 함수/호출자는 별도 확인. 테스트 추가 b7b5676, 경로 제한 CI c1cb734. CI 48113473573 성공(c1cb734): 단위 검사와 실제 소스 계획/패킷 smoke 통과. 계정 사용량 미측정.

- 퀴버 음향 후보 5c014f2: 실제 피해 시 왕복/정밀/연사 3단계 음색 분리, 기존 타격 게이트·음량·동시 발음 제한 유지, 왕복 전환/탄약 회수 로컬 피드백. 수치/탄약 규칙 변경 없음. 검사 073686b: 6개 고유 음색, 실제 명중 라우팅, 엄폐/보호/빗나감 배제, 왕복/회수 피드백. CI 48113990387 queued, 청취·시각 승인 및 전체 회귀 미완료. 이전 피격 CI 48112874035 이번 조회 in_progress. 공개 통합 금지.

- 경량화 부작용 감사: 신규 경량화·추가 엔진 분할 잠정 중단. 기존 조회에서 TS/TSX/MTS/CTS 누락 발견, dev.py·hero_index.py 및 TS 검색→패킷 회귀 추가(b7d223d). 게임 런타임 변경 없음. 해당 SHA push CI 조회 시 실행 목록 없음, 통과 미확인. 다음은 이 CI 및 CI 경량화/통합 검증, 대표 작업의 누락·비용 대조. 정규 리워크 우선순위는 코덱스 재개 이후.

- 안정화 2차: TS 조회 CI 48114972688 성공(b7d223d, 단위/실제 소스 smoke). 동일 SHA 출시 회귀 48114972313 실행 중(브라우저 설치 단계 확인). CI 도구 중복 감사: release_packet→ci_release_pair→ci_status 재사용, artifact 별도 역할; 통합/삭제 불필요. 상태 판정에서 빈 단계·실패/미완료 단계가 job 성공으로 가려지면 UNVERIFIED로 처리하도록 보강(ae55401), 단일/쌍 CI 테스트 보강. 해당 SHA CI 조회 [{"id":48115273962,"status":"in_progress","conclusion":null}]; 새 수정 검증 완료 전까지 성공 주장 금지. 다음: 위 CI 확인, Vite/CI 후보 실제 통합 근거 및 대표 작업 비교. 추가 경량화 동결, 게임 코드 변경 없음.

- 안정화 3차: 세 후보는 이미 main 조상이므로 재병합 금지. main의 release-ready.yml은 타입 검사·Vite 빌드·생성 JS 원본 cmp·full profile·연구소/오프라인·Vite dev/preview를 유지한다. 48098306515의 full/연구소/Vite 성공 확인. 48115273962 최신 조회에서 생성 런타임 일치/빌드 성공, full 실행 중, 연구소/Vite 대기. 전체 성공·실기기·계정 사용량은 미확인. 다음은 해당 CI 결과 및 코덱스 인수인계 최종 승인; 추가 모듈화/경량화 및 후보 재병합 금지. 문서만 변경.

- 안정화 4차 및 손상 감사: CI 48115273962(ae55401) 최종 success, 모든 단계 통과. 기존 CI 상태 도구 main 자동 검사 8c05d9a의 48115813526 success. B297(18ebf3f)→B300(bb3bcee) 85개 변경, 삭제 파일 0; B300→8c05d9a 85커밋/31개 변경, 게임 런타임 파일 변경 0. 전체 프로필은 hero standard/browser regression/release notes이며 연구소·오프라인·Vite 별도 통과. 시각·음향·실기기 전수, 실제 AI 계정 절감은 미검증. 추가 경량화 동결; 자동 검증 준비 충족, 코덱스에서 퀴버 후보 검수 및 대표 작업의 정확성/사용량 실측을 우선. 재설정권 이미 사용(사용자 확인), 게임 개발 재개 우선.
