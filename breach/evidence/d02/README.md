# D-02 · GitHub Actions 후보 자동 검수 · Dot 인수인계

활성 브랜치 `breach-b313-c-batch`의 시작점은 `513c95632a67ea70a3cb0a7422eaa91aa7354770`이다. 게임은 `cdfe2beb1b683bbe87b420399c17ac237b23f5b1`, 기존 시각 검수 증거는 a853d6bc다. 이번 작업은 개발 환경에 한정했다. 사용자 전달 Dot v6 결과는 [품질 관리대장](../../HERO_STANDARD_AUDIT.md)에 기록했다.

## 원격 실행 결과

|push 대상|검사한 Git SHA|Actions|워크플로 / 작업 / 검사 단계|업로드|
|---|---|---|---|---|
|워크플로·실행기|[be75a33cacd539b71a304d2f898bb5fab9d8f001](https://github.com/EpicenterGUY/mobile-battle-game/commit/be75a33cacd539b71a304d2f898bb5fab9d8f001)|[50106881385](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50106881385) 성공 26/26|35초 / 30초 / 5초|[요약](summary-50106881385.json) · [상태](status-50106881385.json) · [출처](artifacts-50106881385.json)|
|검수 도구 단독|[f8e1f65a3abdda234a89d12c15dcb0d230d1cc9d](https://github.com/EpicenterGUY/mobile-battle-game/commit/f8e1f65a3abdda234a89d12c15dcb0d230d1cc9d)|[50107444008](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50107444008) 성공 26/26|30초 / 26초 / 3초|[요약](summary-50107444008.json) · [상태](status-50107444008.json) · [출처](artifacts-50107444008.json)|

[실행 시간과 검증 조건](checks.json)을 함께 보존한다. [증거 JSON만 바꾼 push](https://github.com/EpicenterGUY/mobile-battle-game/commit/e86952b178aafc179863a22b69df388c15409806)에서는 SHA별 Actions 조회 결과 0건이었다. 워크플로 시간은 생성부터 완료 갱신까지, 작업은 러너의 시작부터 종료까지, 검사 단계는 GitHub의 Run candidate checks 구간이다. 두 push마다 별개 실행 1건, 시도 1회, 작업 시간 합계 56초다. 체크아웃이 각각 18초·16초를 차지했다. 실제 청구액과 취소에 따른 절약 시간은 측정하지 않았다.

두 ZIP 모두 956바이트, 파일은 summary.json 하나다. 실제 ZIP을 내려받아 GitHub의 SHA-256과 대조하고 정확한 run ID·시도·대상 SHA·26개 종료코드·런타임 해시를 확인했다. Actions 보관 기간은 7일이며 이 디렉터리에는 공개 가능한 요약본만 보존한다. 원본 테스트 로그·스크린샷·환경 변수·서명 URL·개인 데이터는 업로드하지 않는다.

## 변경과 기존 도구

- [breach-candidate.yml](../../../.github/workflows/breach-candidate.yml) · 후보 push 및 기존 수동 진입점이 공유하는 검수 작업이다. 코드·검수·워크플로 변경을 포함한다. Markdown, breach/docs, breach/evidence 단독 변경은 제외한다. 같은 브랜치의 이전 push는 취소하며 수동 실행은 독립 그룹이다. 자동 6분, 수동 20분 한도다.
- [breach-dev-helper.yml](../../../.github/workflows/breach-dev-helper.yml) · 후보를 지정한 수동 요청만 공용 작업의 full로 보낸다. 기존 다른 브랜치의 helper 본문과 트리거는 보존했다. release-ready·verification·ci-status 워크플로에는 변경이 없다.
- [dev.py](../../tools/dev.py) · 기존 syntax 24단계에 --engine으로 release-ready의 b66h2b·b652r-rider 합성 검사를 추가한다. 기존 옵션 없는 syntax와 full 27단계 구성은 그대로다. 첫 실패 즉시 원래 양수 종료코드를 반환한다.
- [ci_status.py](../../tools/ci_status.py) · dev_plan.report_summary 규격으로 공개 필드만 생성한다. 검사 상태와 실제 GitHub 작업 결론은 별개다. 취소·종료로 러너가 아티팩트를 만들지 못하면 GitHub 상태를 우선하고 증거 미생성으로 남긴다. 미실행을 성공으로 계산하지 않는다.
- [ci_artifacts.py](../../tools/ci_artifacts.py) · gh 2.46에 없는 --slurp 때문에 최초 수집이 실패했다. --paginate와 페이지별 JSON 배열을 조합하고 누락·비정상 페이지를 거부한다. 두 실제 실행을 다시 조회해 출처를 확인했다. CLI의 ZIP 리디렉션이 거부돼 GitHub 연결 도구로 ZIP을 받았다. 검사 자체를 다시 실행하지 않았다.
- work_session과 batch_draft는 동일 HEAD·해시와 미승인 상태를 다룬다. 각 자체 시험을 통과했다. release_packet은 특정 출시·Pages 실행 쌍을 요구하므로 후보 push에 연결하지 않았다. PR·릴리스·Pages·Sites·자동 병합 작업이나 저장소 설정 변경은 없다.

## 수동 실행 경계

기본 브랜치 main 5f67d39c에 workflow_dispatch가 있는 breach-dev-helper.yml이 존재하며 API에서 ID 445156207, active를 확인했다. GitHub의 수동 실행은 기본 브랜치에 등록된 파일에서 진입한다. 사용자가 full을 승인한 경우에만 해당 워크플로에서 **breach-b313-c-batch**를 선택한다. 기본값 main을 실행하지 않는다. 후보의 새 워크플로 자체에는 별도 dispatch가 없다. 이번에는 수동 요청을 보내지 않았고 실제 수동 full 실행 결과는 미확인이다. main 수정이 필요하지 않다. 사용자 승인 여부는 운영 절차로 관리하며 저장소의 권한이나 승인 설정을 바꾸지 않았다. 수동 실행에서 기존 helper 작업 전체가 skipped라면 보수적인 ci_status가 UNVERIFIED를 표시할 수 있다. 그 경우 실제 호출 작업과 full의 27개 결과를 대조하며 상태 수집기의 기준은 완화하지 않는다.

push에는 Node 22와 Python 3.12, 표준 라이브러리와 기존 합성 엔진만 쓴다. 수동 full에만 기존 Playwright 1.56.0·Pillow 11.3.0·jsonschema 4.25.1과 Chromium 설치를 적용한다. 경량 검사에는 캐시할 패키지가 없고 Chromium 캐시와 복원 비용은 도입하지 않았다. contents: read, 체크아웃 인증 정보 비보존, 아티팩트 단일 파일만 허용한다.

## 근거와 검수 범위

- clean 게임 커밋의 클라이언트 55개 파일과 두 원격 실행의 SHA-256은 모두 `6a2beb4166f127b330c9d1718b26079b144f49ca2968ec5de286f1105ee16f7b`이다. Git 추적 순서로 경로 UTF-8 + NUL + 파일 SHA-256 원시값을 이어 해시한다. 대상은 breach 아래 클라이언트·오프라인 워커·실험실이다. Markdown과 tools/tests/standards/evidence/docs/server/vite-lab은 제외한다. index.html SHA-256은 `3f1901184aa05e6cfa82ac974d5656d991fd129ac2b3092386b45e15ffd70ffc`로 같다. 변경 파일 목록으로도 게임 소스 변경 0을 대조했다.
- actionlint 1.7.9와 Bash 문법 검사, YAML 트리거·권한·호출 관계 점검, 경로 14개 합성 사례를 통과했다. GitHub 경로 필터에는 변경 파일 300개 제한과 대규모 push 예외가 있으므로 코드와 대형 증거 묶음은 별도 커밋·push로 분리하는 편이 안전하다.
- [로컬 성공](local-success.json)과 [합성 실패](synthetic-failure.json)의 run ID 0은 로컬 표본이다. 원격에서 실패를 유도하지 않았다. 로컬에서 동일한 Bash 명령으로 첫 엔진 검사에 17을 반환시켜 24개 통과·1개 실패·1개 미실행을 확인했다. 합성 로그의 비공개 표식은 공개본에 없었다. 잘못된 SHA, 미완료, 취소, 미실행은 자체 시험으로만 검증했다. 실시간 동시 push 취소 시험은 수행하지 않았다.
- B290 트라이곤의 간헐 실패는 원인 미확정 상태다. 이번 경량 검사에 B290, 브라우저 full, 실제 Fold7, 청취, 장시간 플레이, 밸런스·최종 품질 승인은 포함되지 않는다.

## 12월 18일 08:00 · Dot 독립 검수 완료 및 D-02 종료

사용자 전달 기준으로 Dot의 독립 검수가 완료됐다. 직전 문서 HEAD [6f938e8e](https://github.com/EpicenterGUY/mobile-battle-game/commit/6f938e8efd7d6f0921436ed911f647bfcfa76097)와 증거 전용 e86952b1의 push 실행은 각각 0건이었다. 재개 당시 원격과 로컬 이력 차이 및 미커밋 변경은 없었다. 종료 시점에는 문서만 보완했다. 두 경량 실행의 기존 증거를 사용했고, **원격 브라우저와 수동 full은 미실시**다. B290 트라이곤 간헐 실패는 미해결이다.

## D-03 제안 · 별도 승인 전 미착수

1. 승인 후 기존 Playwright·Chromium 환경에서 browser_regression과 browser_release_notes의 전투 준비 절차를 재사용한다. 타이틀→영웅 선택→연습→복귀, 접힘·펼침 터치, 서비스워커를 분리해 기록한다. 소요시간과 간헐 실패율을 확인한 뒤 자동 실행 편입 여부를 정한다.
2. [35% 저속 원본](../../c-return-walk/01/extra.json)의 리퍼·캘리버·텍톤은 모두 고정 디딤 표본이 0쌍이다. plant와 plant95는 null이며 **미계측**으로 표시한다. 접지 전체의 slip과 고정 디딤의 plant를 분리한다. 유효 표본 수가 0이면 0px 또는 합격으로 집계하지 않는다.
3. 급반전은 같은 쪽 관절의 프레임 간 이동 P95, 최대 이동량과 발생 프레임, 연속 두 프레임의 순간 왕복을 함께 기록한다. [기존 측정](../../c-return-walk/01/metrics.json)과 [반전 좌표](../../c-return-walk/01/reverse.json)를 기준으로 캘리버의 무릎 X가 f241~243에 +11.02→−9.11→+9.07px로 되돌아온 사례를 포함한다. 아래 수치는 60fps에서 얻은 기존 표본으로, D-02 신규 실측이나 합격선이 아니다.

|표본|35% 고정 디딤|급반전 무릎 P95|최대 이동량 f241→242|
|---|---|---:|---:|
|리퍼|0쌍 · 미계측|3.92px|17.93px|
|캘리버|0쌍 · 미계측|11.33px|20.46px|
|텍톤|0쌍 · 미계측|11.41px|19.73px|

D-03, C-FX 04S, C-RETURN 02, C-FX 05는 시작하지 않았다. 글레이셔는 제작 A 후보를 유지하며 최종 등급 확정과 공개 배포는 사용자 승인 사항이다.
