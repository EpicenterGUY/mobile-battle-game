# BREACH AI 재개 카드

- B299 런타임·검수 기준은 `5c001b0`, B298 비교 기준은 `a4a330f`다. 작업 시작 시 최신 원격 `main`과 실제 배포 결과를 확인한다. [B299 인수인계](./REWORK_HANDOFF.md#b299-정규-리워크와-회귀) · [main 출시·배포 실행](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)
- 1차 **66/70**. 텟센은 이동하는 Q 예고와 부채 형태별 마무리, 포포는 실제 회복 수혜자 표식, 바리온은 방벽·수렴 자세와 궁극기의 안쪽 화살촉·적중 표시를 적용했다. 2차 **30/70**. 앵커의 말뚝, 리코셰의 도탄, 릴레이아의 이동 구호 회귀를 확인했다. 궁극기 코드 분석 **70/70**.
- 최종 B299 HTML의 `full` 27/27, 대상 90개 전투 타임라인, 모션 연구소 630개 시점, 6인 파지 1,728개, 70인 보행 568개·특수형 20개 비교를 통과했다. PC·Fold 커버·내부 실제 브라우저 입력, B298→B299 캐시·오프라인 갱신과 인게임 업데이트 기록을 검수했다. [B299 검증](./tests/browser_b299.py)
- 실기기, 주관적 음향·타격감, 장기전 밸런스, 고급 장비 조합과 바리온 난전의 FX 겹침은 후속 검수다. 다음 정규 순서는 1차 레반트·녹스·퀴버와 2차 메리디언·업드래프트·래티스다. 협동전 감사와 신규 6인 동결을 이어간다.
- 견적·탐색은 `dev.py status/locate/show`, `dev_plan.py plan/report`, `hero_index.py`, `work_session.py hero-plan`을 사용한다. [개발 시작점](./DEV_START.md) · [필수 기준](./AGENTS.md)
- 제작 에디터, 자동 밸런스 시뮬레이터, 자동 모션 평가기는 별도 순서를 따른다. [로드맵](./ROADMAP.md#b298-이후-병행-제작-도구)
- 경량화 2차 후보의 전체 회귀 `9d457c5` 27/27, [CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48080821236). 실제 6인 탐색 14,329→6,757바이트; [고유 코드 보존 비교](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48082093091) 4,973→2,243바이트. 신규 도구와 사용량 기록 규격은 [DEV_START.md](./DEV_START.md#경량화-2차-후보-도구-b299-기반) 참조. 원격 통합 및 실제 계정 한도 절감은 별도 확인하며 필수 검수는 생략하지 않는다.
