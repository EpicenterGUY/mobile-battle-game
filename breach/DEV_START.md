# BREACH 개발 시작점 (경량 작업용)

이 문서는 최신 상태를 빠르게 찾는 진입점이다. 상세 승인 기준은 [AGENTS.md](./AGENTS.md), 이력은 [REWORK_HANDOFF.md](./REWORK_HANDOFF.md)이다. 과거 이력을 삭제하거나 완료로 간주하지 않는다.

## AI 채팅 초경량 재개 절차

채팅에서 `ㄱㄱ`로 재개할 때는 [AI_RESUME.md](./AI_RESUME.md)를 먼저 읽는다. 해당 브랜치의 현재 HEAD와 공개 main을 확인하고, 기록된 CI의 실제 결론을 조회한다. 다른 브랜치의 파일을 현재 작업 증거로 혼동하지 않는다.

- 기본 조회량: 재개 카드 1개, 최신 인수인계 절 1개, 필요한 심볼·호출부, CI 단계 요약. 과거 절 및 전체 HTML/로그는 문제 해결에 필요한 경우만 읽는다.
- 도구 결과를 가공할 수 있으면 원문 전체 대신 SHA, 변경 파일명, 관련 함수, 실패 단계만 대화에 반환한다. 소스가 필요한 경우 해당 함수의 전체 본문과 호출부를 확인한다.
- 매 배치 종료 시 재개 카드의 다음 작업·기준 커밋·검증 링크·미검증 사항을 갱신한다. 카드 자체를 갱신하는 커밋은 게임 코드 검증 SHA와 구분한다.
- 검수 명령과 품질 기준은 줄이지 않는다. 자동 검증 성공과 실제 시각/실기기 승인을 구분한다. 이 절차는 채팅 읽기 전용 전환 방지나 사용량 절감을 보장하지 않는다.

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

## 작업 레인 (B297 기준, 변경 전 재조회)
- main B297 `18ebf3f` — 공개 안정판. B298 Codex 작업을 덮어쓰지 않는다.
- `breach-team-audit-b297` — 협동전 AI/지원 검수 후보. 해당 브랜치의 [TEAM_BALANCE_AUDIT.md](./TEAM_BALANCE_AUDIT.md)와 REWORK_HANDOFF 최신 절을 읽는다. 공개 main의 문서는 후보의 결과를 포함하지 않을 수 있다.
- `breach-dev-automation-b297` — 도구/자동검증 후보. 런타임, 빌드, SW, 스킬, 로스터는 변경하지 않는다.
- 정규 리워크 63/70·27/70, 궁극기 구조 분석 70/70, 신캐 6인 동결. 실제 최신 진행표 및 재개 조건을 확인한다.

## 다음 자동화 순서
1. 경량 탐색/검증 도구 실사용 및 [CI 48007728698](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48007728698) 통과: 구문 17개, full 총 20개 단계.
2. 변경 파일별 회귀 추천 및 검증 기록 요약 구현. CI 48008343138 통과. 캐릭터별 집중 검수 추천·작업 스냅샷 구현. 이전 CI의 full 20/20 통과, 생성된 Python bytecode 때문에 clean 증거 단언 실패; 환경 설정 수정 후 재검증.
3. [CI 48008836168](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48008836168) 70인/191개 소스 파일 인덱스 및 전체 회귀 통과. 중복 CI 정리 및 심볼 탐색 보강은 후속 단계.
4. 제작 초안 생성 및 구조 검증 구현; 신규 CI 확인 필요. 이후 [MODULARIZATION_PLAN.md](./MODULARIZATION_PLAN.md) 순서의 FX 등 독립 모듈 추출. 비교 검증 없이 대규모 분할 금지.

AI 사용량 절감은 탐색/출력/반복의 개선 목표이며 공식 한도나 토큰 절감률을 보장하지 않는다. 실제 비용은 동일 작업 전후 측정 후 기록한다.
