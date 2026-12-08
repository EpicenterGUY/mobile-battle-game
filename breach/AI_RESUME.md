# BREACH AI 재개 카드

- B300 런타임 기준은 `bb3bcee`, 비교 기준은 B299 `5c001b0`이다. [B300 인수인계](./REWORK_HANDOFF.md#b300-정규-리워크와-난전-fx) · [main 출시·배포 실행](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)
- 정규 1차 **69/70**, 2차 **33/70**, 전체 궁극기 코드 분석 **70/70**. 레반트·녹스의 다음 타격 예고, 퀴버의 소비·보충 탄수, 메리디언의 궁극기 차수, 업드래프트의 상승·밀치기, 래티스의 회랑과 바리온의 난전 FX를 갱신했다.
- B300 전체 27/27, 통제 전투 92개, 이전 B299 전투 90개, 지상·공중 5도 간격 파지 1,728개, 전원 보행 568개와 특수형 20개, B299 모션 연구소 630개 시점 비교. PC와 Fold 커버·내부 실제 브라우저 입력, B299→B300 캐시와 오프라인 연구소를 검수했다. [B300 검증](./tests/browser_b300.py)
- 다음 정규 순서는 1차 글리프와 2차 램파트·캘리버·텍톤이다. 신규 6인 동결을 유지한다. 실기기, 장기 대전과 장비·레벨별 밸런스, 주관적 음향·타격감과 난전 조합 전수는 후속이다.
- 시작 때 최신 원격 `main`과 실제 Pages 상태를 확인한다. `dev.py`, `dev_plan.py`, 70인 인덱스 한 번, `batch_prepare.py`, `symbol_nav.py`, `source_packet.py`를 이용해 탐색한다. 동일 실행 증거는 `evidence_digest.py`와 `evidence_inventory.py`로 확인하고 실패 원문은 필요한 범위만 읽는다. [개발 시작점](./DEV_START.md) · [12개 필수 기준](./AGENTS.md)

## B299 및 B300 재개 전 기준

- B299 런타임·검수 기준은 `5c001b0`, B298 비교 기준은 `a4a330f`다. 작업 시작 시 최신 원격 `main`과 실제 배포 결과를 확인한다. [B299 인수인계](./REWORK_HANDOFF.md#b299-정규-리워크와-회귀) · [main 출시·배포 실행](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)
- 1차 **66/70**. 텟센은 이동하는 Q 예고와 부채 형태별 마무리, 포포는 실제 회복 수혜자 표식, 바리온은 방벽·수렴 자세와 궁극기의 안쪽 화살촉·적중 표시를 적용했다. 2차 **30/70**. 앵커의 말뚝, 리코셰의 도탄, 릴레이아의 이동 구호 회귀를 확인했다. 궁극기 코드 분석 **70/70**.
- 최종 B299 HTML의 `full` 27/27, 대상 90개 전투 타임라인, 모션 연구소 630개 시점, 6인 파지 1,728개, 70인 보행 568개·특수형 20개 비교를 통과했다. PC·Fold 커버·내부 실제 브라우저 입력, B298→B299 캐시·오프라인 갱신과 인게임 업데이트 기록을 검수했다. [B299 검증](./tests/browser_b299.py)
- 실기기, 주관적 음향·타격감, 장기전 밸런스, 고급 장비 조합과 바리온 난전의 FX 겹침은 후속 검수다. 다음 정규 순서는 1차 레반트·녹스·퀴버와 2차 메리디언·업드래프트·래티스다. 협동전 감사와 신규 6인 동결을 이어간다.
- 견적·탐색은 `dev.py status/locate/show`, `dev_plan.py plan/report`, `hero_index.py`, `work_session.py hero-plan`을 사용한다. [개발 시작점](./DEV_START.md) · [필수 기준](./AGENTS.md)
- 제작 에디터, 자동 밸런스 시뮬레이터, 자동 모션 평가기는 별도 순서를 따른다. [로드맵](./ROADMAP.md#b298-이후-병행-제작-도구)
- 경량화 2차 후보의 전체 회귀 `9d457c5` 27/27, [CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48080821236). 실제 6인 탐색 14,329→6,757바이트; [고유 코드 보존 비교](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48082093091) 4,973→2,243바이트. 신규 도구와 사용량 기록 규격은 [DEV_START.md](./DEV_START.md#경량화-2차-후보-도구-b299-기반) 참조. 원격 통합 및 실제 계정 한도 절감은 별도 확인하며 필수 검수는 생략하지 않는다.

## B300 재개 조건 및 경량화 3차

- 공개 main 및 Pages, 3차 후보 전체 회귀와 실제 6인 준비 CI의 성공을 확인한 후 후보를 통합한다. [3차 최종 후보 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48083627171). 이 링크만으로 성공을 가정하지 않는다.
- B300은 1차 레반트·녹스·퀴버, 2차 메리디언·업드래프트·래티스와 바리온 난전 FX 및 이전 대상 회귀. 신규 6인 동결 유지. 모든 12개 기준과 독립 궁극기·실제 입력·시각 비교·미검증 사항 기록을 유지한다.
- 최신 clean 인덱스를 한 번 생성하고 `batch_prepare.py`로 배치 탐색과 검수 후보를 준비한다. 필요한 정의·재할당·호출부는 `symbol_nav.py`와 원본 소스로 확인하고, 겹치는 명시적 소스 범위만 `source_packet.py`로 합친다. 실패 시 `failure_digest.py`로 위치를 찾은 뒤 원본 로그를 확인한다.
- 검수 및 배포 절차는 [AGENTS.md](./AGENTS.md), 실행 예시는 [DEV_START.md](./DEV_START.md#경량화-3차-후보-도구)를 따른다. 코덱스는 High 수준에서 작업 전후 5시간·주간 잔여율과 리셋, 작업량을 기록한다. 15~20%p는 초기 목표이지 절감 보장이나 필수 검수 중단 기준이 아니다.
