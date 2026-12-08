# BREACH AI 재개 카드

- B298 런타임 검증 기준은 `7961fe7`이다. 보행 568/568, 기존 프로필 27/27, 특수형·FX·연구소·오프라인을 확인했다. 공개 HEAD와 배포 상태는 최신 `main`에서 확인한다. [B298 인수인계](./REWORK_HANDOFF.md#b298-작업-재개-및-b2971-통합)
- 통합 출발점 B297.1 `fafe8788`의 Pages #2781 빌드·배포·상태 보고 및 최종 출시 준비 CI는 성공했다. 이전 후보의 캘리버 적중 관측 실패는 역사 기록이다. [Pages](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48065363649) · [최종 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48065372619)
- B298 로컬 체크포인트 `a20ddd0`은 원본 브랜치에 보존했다. B297.1 위 통합은 포지 외골격과 모션 연구소를 가져오고, 이미 공개된 접촉 FX와 Vite·TypeScript 입력을 재사용한다. SW 목록에서 두 변경의 자원을 합쳤다.
- 매 작업 시작 시 원격 `main`을 다시 확인한다. `dev.py status/locate/show`, `dev_plan.py plan/report`와 최신 인수인계 절로 탐색·출력을 줄인다. 원본 로그는 실패 단계 확인용으로 보존한다. 실제 검수는 [AGENTS.md](./AGENTS.md)를 따르며 AI 비용은 별도 측정한다.
- 활성 순서는 캐릭터별 파지·모션·FX·스킬·궁극기 회귀와 정규 재개 조건 확인이다. 포지의 특수형 공격·피격 및 실기 시각 검수는 보강 대상으로 둔다. 1차 63/70, 2차 27/70, 궁극기 코드 분석 70/70. 협동전 감사는 독립 레인, 신규 6인 기획은 동결이다.
- 제작 에디터·밸런스 시뮬레이터·모션 평가기는 기존 리워크와 병행 가능한 독립 단계로 나눈다. [로드맵](./ROADMAP.md#b298-이후-병행-제작-도구)
- 최신 증거·미검증·재개 순서는 [인수인계](./REWORK_HANDOFF.md) 상단에 둔다. [개발 시작점](./DEV_START.md)
