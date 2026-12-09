# BREACH 개발 시작점 (경량 작업용)

이 문서는 최신 상태를 빠르게 찾는 진입점이다. 상세 승인 기준은 [AGENTS.md](./AGENTS.md), 이력은 [REWORK_HANDOFF.md](./REWORK_HANDOFF.md)이다. 과거 이력을 삭제하거나 완료로 간주하지 않는다.

## AI 채팅 초경량 재개 절차

채팅에서 `ㄱㄱ`로 재개할 때는 [AI_RESUME.md](./AI_RESUME.md)를 먼저 읽는다. 해당 브랜치의 현재 HEAD와 공개 main을 확인하고, 기록된 CI의 실제 결론을 조회한다. 다른 브랜치의 파일을 현재 작업 증거로 혼동하지 않는다.

- 기본 조회량: 재개 카드 1개, 최신 인수인계 절 1개, 필요한 심볼·호출부, CI 단계 요약. 과거 절 및 전체 HTML/로그는 문제 해결에 필요한 경우만 읽는다.
- 도구 결과를 가공할 수 있으면 원문 전체 대신 SHA, 변경 파일명, 관련 함수, 실패 단계만 대화에 반환한다. 소스가 필요한 경우 해당 함수의 전체 본문과 호출부를 확인한다.
- 매 배치 종료 시 재개 카드의 다음 작업·기준 커밋·검증 링크·미검증 사항을 갱신한다. 카드 자체를 갱신하는 커밋은 게임 코드 검증 SHA와 구분한다.
- 검수 명령과 품질 기준은 줄이지 않는다. 자동 검증 성공과 실제 시각/실기기 승인을 구분한다. 이 절차는 채팅 읽기 전용 전환 방지나 사용량 절감을 보장하지 않는다.

## 중복 조회 방지: 기존 도구 중 목적에 맞는 하나부터 선택

아래는 기존 도구의 선택 순서이며 새 검사, 캐시 승인 또는 자동 생략 규칙이 아니다. 각 도구의 self-test와 원래 승인 기준은 그대로 유지한다.

| 목적 | 우선 선택 | 추가 조회 조건 |
|---|---|---|
| 여러 캐릭터 탐색과 계획 | 현재 인덱스에서 `batch_prepare.py` 1회 (이미 hero_batch.collect 사용) | 누락된 분류·새 심볼·인덱스 변경 때만 별도 탐색 |
| 알려진 심볼의 위치/발췌 | `symbol_packet.py` 또는 정확한 범위의 `source_packet.py` | 실제 수정 전 전체 정의·호출자·최종 override·공유 상태를 확인; 위치 탐색만으로 충분하지 않음 |
| 단일 검사 결과 | `evidence_digest.py` 또는 `dev_plan.py report` | 복수 실행의 출처 비교에는 evidence_inventory; 실패 원인 확인에는 failure_digest/inventory 및 필요한 원문 |
| 출시·Pages·자료 상태 | 실제 SHA/run ID로 `release_packet.py` | 특정 실패 단계, 자료 누락, 실행 상태 변경 또는 다른 SHA가 있을 때 원본 조회 |
| 종료 보고 초안 | `work_session.py snapshot` + `batch_draft.py` | 자료와 HEAD/해시/dirty가 다르면 원본 증거 확인 및 필요한 재검사 |

- 도구를 연속 실행하는 예시는 모두 매번 필수라는 뜻이 아니다. 예를 들어 batch_prepare 출력으로 충분하면 같은 인덱스·대상에 hero_batch를 다시 호출하지 않는다. 위 도구 출력은 검사 실행이나 합격을 대신하지 않는다.
- 시각 증거는 기준 SHA/후보 SHA, 영웅·동작·뷰포트·품질·프레임 시각 및 자료 경로를 묶어 기록한다. 동일 자료를 여러 보고서에서 참조할 때는 기존 검토 근거를 링크하고 동일 이미지를 다시 올리지 않는다. 자료가 다르거나 아직 미판독, 흐림/축소로 판단 불가, 후보 변경, 범위 불충분인 경우 원본 스틸·연속 프레임·GIF를 확인한다. 파일명/유사 이미지/대표 프레임 하나로 실제 모션이나 시각 품질을 승인하지 않는다.
- 동일 HEAD라도 dirty 상태, 입력 조건, 로그/자료 출처가 다르면 재사용 가능하다고 단정하지 않는다. 새로운 브라우저 실행, 필수 회귀, 실패 원문, 시각·실기기 검수는 해당 승인 조건에 따라 유지한다. 출력 절감률은 별도로 측정하며 계정 한도 절감을 추정하지 않는다.

## CI 조회 비용 관리 (후보)

GitHub CLI 인증 환경에서 `python breach/tools/ci_status.py --run <run-id> --head <full-sha>`로 특정 실행의 상태를 한 번 조회한다. 같은 실행이 진행 중이면 대화에서 연속 조회하지 말고 독립 작업을 진행하거나 필요시 `--wait 600`을 사용한다. 이 옵션은 최대 600초 동안 gh CLI가 60초 간격으로 확인하고 마지막 상태를 한 번 요약한다. 실행 환경의 시간 제한이 더 짧다면 단발 조회만 사용한다.

실행 ID와 전체 커밋 SHA는 실제 원격 기록에서 가져온다. 잘못된 커밋, 실패, 취소, 미완료, 모순된 상태는 성공으로 처리하지 않는다. 이 도구는 네트워크 호출 자체를 없애지 않으며 계정 한도 절감을 보장하지 않는다. 기존 필수 검수·실패 원문·Pages 별도 확인을 유지한다. GitHub CLI를 사용할 수 없는 환경에서는 연결 도구로 실행별 상태를 한 번 확인한다.

출시·Pages·검수 자료 메타데이터를 한 번에 확인할 때는 아래 명령을 사용한다. 예시는 B300 기록이며 이후에는 실제 최신 실행 ID와 SHA로 교체한다.

```sh
python breach/tools/release_packet.py --head 46211dc672d1a9458acce0820ef9a4ffbbad6673 --release 48090498752 --pages 48090498274
```

보고서는 실행별 상태와 자료 존재를 구분한다. 검수 자료 본문·공개 화면·실기기 승인과 별개이며, 자동 게시하지 않는다. 작업 종료 시 `work_session.py snapshot`의 출력으로 `batch_draft.py <snapshot.json>`를 실행하여 검토용 초안을 만든다. 현재 진행 상황만 AI_RESUME에 유지하고 과거 내용은 AI_RESUME_HISTORY에 보존한다. [AI 공용 이전 지침](./AI_PORTABILITY.md).

## 캐릭터 제작실

[제작 에디터 사용법](./tools/HERO_EDITOR.md)에 따라 현재 70인의 설계 초안을 가져와 편집하고, 변경안 JSON을 생성·검증할 수 있다. 생성된 변경안은 설계 검토용이며 엔진 직접 수정이나 품질 승인이 아니다. 기존 12개 기준과 시각·실기기 검증을 유지한다.

## 한 번의 작업
1. 최신 원격 main과 활성 후보 브랜치 HEAD를 확인하고 로컬 변경을 보호한다. `python breach/tools/dev.py status`는 로컬 상태만 표시한다. 네트워크/푸시/병합은 자동으로 수행하지 않는다.
2. 현재 작업 범위에 해당하는 인수인계의 최신 절과 AGENTS의 해당 기준을 읽는다. 전체 과거 이력과 전체 index.html을 대화에 반복 출력하지 않는다.
3. `locate`로 심볼 위치를 찾고 `show` 또는 에디터로 관련 함수 전체·호출자·소유 상태·실제 채택 정의를 확인한 뒤 수정한다. 검색 결과는 구문 분석이나 호출 그래프가 아니다.
4. 구문 검증 → 수정 범위의 실제 브라우저 검증 → 필수 회귀 → 변경 전후 시각 검수 순서. 실패하면 중단하고 로그를 보존한다. 전체 검사를 임의로 생략하지 않는다.
5. 변경·근거·미검증·다음 작업을 인수인계 최신 절에 기록한다. 공개 배포는 빌드/매뉴얼/SW/업데이트 기록 및 실제 배포 확인 이후 별도 수행한다.

## 짧은 명령
저장소 루트에서 실행한다. Python 3.10+ 및 Node 필요, full은 기존 Chromium/Playwright 환경 필요.

```sh
python breach/tools/dev.py status
python breach/tools/dev_plan.py plan --base <previous-commit> --focus motion
python breach/tools/dev.py locate b168LiftReach
python breach/tools/dev.py locate updraft --scope tests
python breach/tools/hero_index.py build --out /tmp/breach-hero-index.json
python breach/tools/hero_index.py hero 스위치백 --index /tmp/breach-hero-index.json --group motion
python breach/tools/work_session.py hero-plan --index /tmp/breach-hero-index.json --hero 스위치백 --hero 바리온 --focus motion
python breach/tools/hero_draft.py init --hero 릴레이아 --index /tmp/breach-hero-index.json --out /tmp/breach-relaya-draft.json
python breach/tools/hero_draft.py review /tmp/breach-relaya-draft.json
python breach/tools/dev.py show index.html 3480 3500
python breach/tools/dev.py verify --profile syntax --out /tmp/breach-syntax
python breach/tools/dev.py verify --profile full --out /tmp/breach-full
python breach/tools/dev_plan.py report /tmp/breach-full/summary.json
python breach/tools/work_session.py snapshot --base <previous-commit> --task '작업명' --change '실제 변경' --blocker '미검증 항목' --next '다음 작업' --evidence /tmp/breach-full/summary.json --out /tmp/breach-handoff.json
python breach/tools/work_session.py resume /tmp/breach-handoff.json
```

locate는 기본 최대 12개 줄의 짧은 발췌, show는 기본 6,000문자/최대 100줄로 제한한다. 필요한 범위는 명시적으로 확대한다. verify는 단계별 PASS/FAIL, 실제 HEAD·작업트리 변경 여부·HTML 해시·실행 시간·종료 코드를 summary.json으로 남기고 전체 로그는 파일에 저장한다. 로그와 캡처는 증거가 필요한 경우에만 읽는다. syntax는 index의 classic inline/외부 JS와 SW 구문만, full은 이에 더해 기존 roster/browser/release-notes 검사를 실행한다. 특정 리워크/모션/AI 비교 및 기기/시각/밸런스 검증은 별도 필수이며 full 이름이 전체 품질 승인을 뜻하지 않는다.

plan은 명시한 로컬 기준 커밋 대비 변경 파일(추적 파일의 삭제·수정·스테이징과 비추적 파일)을 분류하고 검수 명령을 추천한다. index.html 변경은 전투·모션·FX·팀전·배포 전부를 추천하며, --focus는 항목을 추가할 뿐 줄이지 않는다. report는 예정 단계 목록과 실제 종료 코드가 일치하는 기록만 통과로 표시하고 실패·미완료는 별도로 표시한다. 이전 기록과 현재 작업트리의 일치 또는 시각 품질은 보증하지 않는다.

hero_index는 Chromium에서 실제 70인 ID·표시명·역할을 읽고 roster-order.json과 대조한 뒤 소스 참조를 로컬 JSON으로 생성한다. 캐릭터 한글명/영문 표시명/ID/슬롯으로 검색하며 분류별 기본 3개(특정 분류 최대 12개)만 출력한다. 입력 소스의 SHA256이 바뀌면 이전 인덱스를 거부하므로 재생성한다. 명시적 ID·번호·함수명 기반 휴리스틱이며 공유 규칙/간접 호출/숫자 switch case/최종 override까지 완전히 찾는 호출 그래프가 아니다. 빈 분류는 누락이 아닌 미확인으로 취급한다. 실제 수정 전 전체 관련 함수와 호출 경로를 확인한다.

hero-plan은 최신 인덱스로 대상 ID를 해석하고 집중 보행·시각 비교·공용 FX/전투 회귀 및 관련 테스트 후보를 추천한다. 추천은 실제 대상별 스킬 검수를 대체하지 않는다. snapshot은 기준/현재 커밋, 로컬 작업트리 상태, 변경 파일, 기록된 검증 결과, 사람이 명시한 변경/블로커/다음 작업을 저장한다. 저장된 증거와 현재 HEAD 및 HTML 해시가 같고 양쪽 모두 clean일 때만 일치 힌트를 표시한다. dirty 증거는 현재 상태의 증거로 자동 승인하지 않는다. resume은 기록을 압축 출력하고 불일치 경고를 준다. 저장소 밖에 JSON을 생성하며 기존 파일은 --replace 없이는 덮어쓰지 않는다. 보고서에는 원격 상태·시각·실기기·밸런스·품질 승인을 자동 부여하지 않는다. 검토된 핵심 내용만 REWORK_HANDOFF.md에 반영한다.

hero_draft는 기존 제작 스키마를 바탕으로 신캐 또는 리워크 설계 초안을 저장소 밖에 생성한다. 기존 캐릭터는 최신 인덱스에서 ID·슬롯·이름·역할만 복사하고, 실제 수치·핸들러·표현 등은 null/빈 목록으로 남긴다. 6개 행동 기본 슬롯과 6개 미검증 증거 분류를 제공한다. review는 스키마 및 ID/슬롯 호환성, 행동 참조·중복, 승인 상태를 검사하며 미완성 초안은 의도적으로 실패한다. 스키마 통과가 실제 구현이나 등록을 의미하지 않는다. 신캐 등록은 동결한다. 로컬 검증 전에는 PYTHONDONTWRITEBYTECODE=1 환경 설정을 권장하며 CI에서도 사용한다. dirty 증거 검사는 완화하지 않는다.


## 경량화 2차 후보 도구 (B299 기반)

- 먼저 최신 HEAD·재개 카드·기존 필수 검수 기준을 확인한다. 후보 도구는 기존 `verify --profile full` 및 캐릭터별 실제 브라우저 검수를 대체하지 않는다.
- 다수 캐릭터는 인덱스를 한 번 만들고 일괄 조회한다. 위치 중복을 제거하되 출력에 없는 관련 호출부, 실제 채택 정의, 간접 참조는 반드시 별도로 확인한다.
- 겹치는 소스 줄은 `source_packet.py`로 합친다. 출력 한도가 넘으면 범위를 분할한다. 해시·줄 번호가 바뀌면 다시 읽는다.
- 전체 회귀의 원본 로그는 보존하고 동일 실행의 summary.json을 digest와 inventory에서 공유한다. 다른 HEAD·dirty·실패·누락 로그를 현재 성공으로 간주하지 않는다. 자동 검수는 시각적 품질 승인과 별개다.

```sh
python breach/tools/hero_index.py build --out /tmp/breach-hero-index.json
python breach/tools/hero_batch.py --index /tmp/breach-hero-index.json --hero 레반트 --hero 녹스 --hero 퀴버 --hero 메리디언 --hero 업드래프트 --hero 래티스
python breach/tools/source_packet.py --span index.html:3480:3500 --span index.html:3490:3510
python breach/tools/dev.py verify --profile full --out /tmp/breach-full
python breach/tools/evidence_digest.py /tmp/breach-full/summary.json
python breach/tools/evidence_inventory.py /tmp/breach-full/summary.json
```

보행 전후 비교는 `python breach/tools/gait_digest.py --help`로 입력 형식을 확인한 뒤 독립적으로 생성한 기준판과 수정판 보고서를 사용한다. 동일 파일의 자기 비교는 형식 검사일 뿐 전후 회귀 증거가 아니다.

6인 탐색 벤치마크는 14,329→6,757바이트, 선택 위치는 68회→51개 고유 위치였다. 코드 발췌문을 제외한 탐색 출력 비교이며 AI 토큰·한도 감소율은 아니다. [검증 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48078510052) · [증거 관리 검증](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48079088759).

## 경량화 3차 후보 도구

B300 대상 배치는 최신 로컬 인덱스에서 한 번에 준비한다. 아래 출력은 탐색 및 검사 계획이며 실제 테스트 결과가 아니다.

```sh
python breach/tools/hero_index.py build --out /tmp/breach-hero-index.json
python breach/tools/batch_prepare.py --index /tmp/breach-hero-index.json --hero 레반트 --hero 녹스 --hero 퀴버 --hero 메리디언 --hero 업드래프트 --hero 래티스
python breach/tools/symbol_nav.py --symbol b168KeepRelay --symbol b168UpperGoal
python breach/tools/failure_digest.py /tmp/breach-full/summary.json
python breach/tools/failure_inventory.py /tmp/breach-full/summary.json
```

함수 탐색은 리터럴 위치 힌트이고 실제 호출 그래프가 아니다. 정의와 재할당, 호출부 및 공유 코드를 직접 확인한다. 실패 로그 발췌는 오류 신호와 마지막 줄을 우선하며 생략 수를 표시한다. 중복 실패 기록은 로그 바이트 해시만으로 묶으며 서로 다른 실행 상태와 출처를 보존한다. 같은 로그가 같은 원인이라는 뜻은 아니다. 실제 수정 전 원본 로그 및 소스를 읽고 필수 검수를 다시 수행한다.

[3차 함수·실패 발췌 검증](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48082944994)에서 모의 실패 로그 54,041→940바이트. 실제 계정 한도 절감률은 아직 측정하지 않았다.

## 실제 AI 사용량 기록 (코덱스 재개 후)

작업 시작·종료 시 같은 사용량 화면에서 5시간/주간 잔여율, 다음 리셋 시각, 기록 시각을 남긴다. 추론 수준, 작업 시작/종료 커밋, 대상 캐릭터와 검수 범위, 다른 세션의 동시 사용, 완료/실패/중단도 기록한다. 리셋을 가로지르거나 다른 작업이 혼입되면 직접 비교 불가로 표시한다.

| 작업 | 추론 수준 | 대상·검수 범위 | 5h 시작→종료 | 주간 시작→종료 | 리셋/동시 작업 | 결과 |
|---|---|---|---|---|---|---|
| B298 | Extra High | 모션 연구소와 통합 | 100→65% (시작 가정) | 100→95% (시작 가정) | 미확인 | 기존 관측, 비교 불가 |
| B299 | High | 1차 3명·2차 3명 | 65→36% | 95→90% | 미확인 | 기존 관측, 참고용 |
| B300 | 세션 화면 미조회 | 1차 3명·2차 3명, 바리온, 기존 캐릭터 회귀 | 미조회 | 미조회 | 기록 불가 | `c951710`→`bb3bcee` 런타임. 계정 한도 비교 불가 |
| B301 이후 | 실제 기록 | 실제 기록 | 실제 기록 | 실제 기록 | 실제 기록 | 실제 기록 |

- 잔여율 차이는 퍼센트포인트로 기록한다. 계정 한도에 대한 역산 토큰 추정은 하지 않는다.
- 도구별 출력 바이트·선택 위치 수·실행 시간은 독립 측정치다. 이를 계정 한도 절감률로 환산하지 않는다.
- 같은 품질 기준과 유사한 작업량, 추론 수준에서 여러 실제 배치를 비교한다. 측정만을 위한 중복 전체 검수는 피한다. 필요한 본문·실패 로그·필수 시각 검수는 읽고 수행한다.
- 20%p 이하의 5시간 한도 소모는 초기 운영 목표이지 검증된 성능이나 강제 중단 기준이 아니다.

## 작업 레인

- B298의 통합 출발점은 실제 배포된 B297.1 `fafe8788`이다. 다음 작업마다 원격을 다시 확인하고 [재개 카드](./AI_RESUME.md)와 [인수인계](./REWORK_HANDOFF.md) 상단을 따른다.
- 캐릭터별 리워크는 해당 캐릭터의 실제 파지·모션·공격 판정·스킬·FX·궁극기 전후 근거를 확보한다. 협동전 감사와 동결 기획은 별도로 기록한다.
- [제작 도구 로드맵](./ROADMAP.md#b298-이후-병행-제작-도구)은 제작 에디터, 자동 밸런스 시뮬레이터, 모션 평가기를 기존 리워크와 병행한다. `hero_draft.py`, 실제 엔진 실험과 보행 비교를 먼저 활용한다.
- 입력 정책의 TS 원본이 바뀌면 `cd breach/vite-lab && npm run sync-input`으로 배포 JS를 갱신한다. `npm run typecheck`, `npm run build`, `npm run check` 및 브라우저를 함께 검사한다. 새 모션 연구소 수정에는 `python breach/tests/browser_b298_lab.py`를 추가한다.

AI 사용량 절감은 탐색/출력/반복의 개선 목표다. 실제 비용은 동일 작업 전후 측정 후 기록한다.
