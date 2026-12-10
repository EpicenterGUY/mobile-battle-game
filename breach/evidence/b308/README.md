# B308 증거 (브랜치 `breach-b308-steep-down`)

로컬 Chromium 실제 엔진 렌더. 실기기·직접 청취·소유자 승인과 별개다.

## 하향 자세 (B308 1번)
- `b308-steep-down-before-after.png` — 패럴랙스 급하향 기본 사격, 머리 레이어 수정 전후. 전 = main `fc10815`(B307), 후 = 코드 `ede6d30`.
  - 1280(데스크톱·일반 품질), 360·656(모바일 터치·저품질/모션 줄이기) 세 블록.
  - 열: 지상 0.75/1.05rad × 좌우, 공중 0.75/1.05rad × 좌우. 행: 발사 tick, 반동(+18 tick = 0.15초)의 전/후.
  - 지상은 첫 발(i12/i30), 공중은 점프 뒤 공중 발사(i115/i133).
- `steep-down-summary.json` — 같은 실행의 관절 요약(팔꿈치·손 최대 이동, 3px 초과 프레임, 후방 손 도달, 머리–총 거리). 세 해상도 모두 전후 동일(`joints_identical_before_after`).
- 재현: `python breach/tests/browser_b308_steep_down.py --width {1280|360|656} --key-frames --out <경로>`, 기준선은 `--root <fc10815 체크아웃>`.

## 패럴랙스 삼각 측거 (B308 2번, 소유자 선택 A안)
- `parallax-a-*.jpg` — 같은 감사 프로브(`browser_b308_parallax_audit.py`)를 기준선(B307 규칙, 브랜치 `18fbe97`, 왼쪽)과 A안 구현(오른쪽)에 돌린 비교. 1280(데스크톱·일반 품질)과 360(모바일·저품질).
  - `observe` — 관측 적중 후 0/0.1/0.5/1.25초, 시전자 시점·적 시점. 후: 대상 머리 위 렌즈 표식(시간 막대·첫 관측 방향 화살표), 양 팀에 보임.
  - `cross` — 재시전 0°, 8.5°(총구 36px), 27.5°, 39.8°. 후: 15° 미만 보상 없음, 27.5° 1단계(쐐기 1개), 39.8° 2단계(쐐기 2개+삼각형, 대상 위 삼각 확정 표식).
  - `counterplay` — 첫 관측 지점과 대상 사이 엄폐물(관측 해제 표시), 중량/기본 E의 엄폐 상황, 기본 E 교차 확정, 삼각 확정 후 근거리 E.
  - `e-variants` — E 세 형태의 발사·적중(후: 거리계 괄호 / 사각 파쇄 / 옆 쐐기).
- `parallax-a-audit.json` — 같은 실행의 수치(전/후). 피해는 레벨 10 표본이며 밸런스 판정 근거가 아니다.
- 이전 세션의 감사 시트(`parallax-audit-*.png`)는 커밋 `75470b2`에 있다. 이번 비교의 왼쪽이 같은 내용을 포함한다.
- 재현: `python breach/tests/browser_b308_parallax_audit.py --width {1280|360} --out <경로>` (기준선은 `--root <18fbe97 체크아웃>`).

## 패럴랙스 소유자 검토 반영 (2차)
- `parallax-a2-{e-variants,observe,counterplay}-{1280,360}+1.jpg` — 전 `0319bc2`(첫 A안) / 후(E 적중 연출 확대·대비, 시간 막대 보강, 2단계 수치 C2b). `parallax-a2-damage.json` — B307 기준선과 후보 수치 C1/C2/C2b/C2c/C3, L1/5/10 같은 레벨 및 대 L5 대상. 재현 `python breach/tests/browser_b308_parallax_damage.py --out <경로>`.

## 하향 손 경로 후보 1 측정
- `hand-path-candidate1.json` — 현재 vs 공중 바닥 여유 유지 시험(페이지 내 임시 덮어쓰기, 런타임 미반영): 팔꿈치 튐 프레임, 후방 손 최소 도달, 공중 총구 이동량.

## 모로우 구출 감사 (B308 3번)
- `morrow-audit-morrow-current-1280.jpg`, `morrow-audit-morrow-candidate-1280.jpg`(브랜치 `breach-b307-morrow-rescue` `6edff38`), `morrow-audit-suture-current-1280.jpg`, `morrow-audit-escrow-current-1280.jpg` — 행: 복수 부상자 선택 / 엄폐 뒤 / 자기 피격 / 합류 / 밀려남, 열: +0.02·0.3·1·2·3초. `morrow-audit.json` — 회복량·큐 종류.
- 재현: `python breach/tests/browser_b308_morrow_audit.py --hero {morrow|suture|escrow} [--root <체크아웃> --tag <이름>] --out <경로>`.

## 하향 손 경로 후보 1 적용 (소유자 선택, 패럴랙스 전용)
- `hand-path-option1-before-after.jpg` — 점프+급하향 1.05rad 연사, 이륙 i42–48·공중 사격 i116(발사 i115)·착지 i148–156. 1280/360 × 좌우, 행마다 전(`a96e0e0`, 공중 바닥 여유)/후(지상 높이 유지).
- `hand-path-option1.json` — 같은 프레임 번호의 총구(투사체 원점) 전후 차이와 관절 요약(1280·360·656, 좌우, 0.75/1.05rad, 지상·점프). **공중 급하향 발사 위치 변화: 0.75rad 위로 10.9px(최대 이동 11.7px), 1.05rad 위로 19.6px(최대 19.6px), 지상 0px.** 팔꿈치 3px 초과 프레임 점프 0.75 7→1(1280)/8→1(360·656), 1.05 12→1/10→1, 남은 1은 발사 시작 전환(i12). 후방 손 최소 도달 2.3→4.86(지상과 같음).
- 재현: `python breach/tests/browser_b308_steep_down.py --width {1280|360|656} [--angles 1.05 --every 2 --tiles] --out <경로>`(기준선 `--root <a96e0e0 체크아웃>`), 행 `muzzle`이 총구 위치.

## 모로우 R1 합류 구출 보강 (소유자 선택)
- `morrow-r1-keys-{360,1280}.jpg` — 위: 후보 `6edff38`, 아래: 이번. 같은 장면·같은 tick(0.3/0.42/0.47/0.55/0.7/0.92초): 엄폐 불발, 지목 뒤 0.4초 강피격(25+넉백, 아군은 계속 걸어옴), 지목 뒤 0.4초 약피격(4). 360은 모바일 저품질.
- `morrow-r1-audit-{360,1280}.jpg` — 이번 판 전체 감사(선택/엄폐/시전 직후 피격/지목 뒤 강·약 피격/합류/밀려남, 0.02–3초).
- `morrow-r1-audit.json` — B307 공개판(`a96e0e0`)·후보·이번의 아군 HP 변화(레벨 5, 1280·360 동일, 밀려남은 적 피해 포함): 합류 성공 38→53.2→53.2, 실패(밀려남) 30.3→30.3→18.9, 지목 직후 26.6(이전 38), 지목 뒤 강피격 38→53.2→**26.6(중단)**, 약피격 38→53.2→**39.9(약화)**, 엄폐 뒤 0.
- 재현: `python breach/tests/browser_b308_morrow_audit.py --width {1280|360} [--keys 36,50,56,66,84,110 --only cover,selfhit-tagged,lighthit-tagged] [--root <체크아웃> --tag <이름>] --out <경로>`.

## 후반 20인 12개 기준 감사 (B308 마지막 단계)
- 판정·등급·우선순위: [B308_LATE20_AUDIT.md](../../B308_LATE20_AUDIT.md). 승인 수는 바뀌지 않는다(후반 종합 0/20, 상체 3/12).
- `late20/1280-<표시번호>-<영웅>.jpg` — 영웅별 1280(일반 품질) 시트, 0.55배.
  - 행: +1 자세, +1 스킬, −1 자세, −1 스킬.
  - 자세: 대기·전진·후진·정점·착지·기본·기본+0.1초·S/E/Q 자세.
  - 스킬: S·E는 +0.05/+0.25초, Q는 +0.05/+0.33초. 시전자와 표적이 함께 보이는 넓은 화면.
- `late20/{360,656}-<번호>-<번호>.jpg` — 모바일 터치, 저품질+모션 감소. 4명씩 같은 행 구성, 0.45배.
- `late20/late20-{1280,360,656}.json` — 최종 코드 수치(관절 누락·분절 길이·tick당 팔꿈치 이동·pop/flip과 그 tick·발사점 대 총구·시전 결과·FX 종류). `late20-summary.json`은 영웅별 요약이다.
- `late20/cairn-banneret-elbow-before-after-1280.jpg` — 케른·배너렛 해머 팔꿈치 수정 전(`f24467a`)/후, 같은 tick 연속 프레임.
  - 관절 오버레이: 빨강 주 팔, 청록 보조 팔.
  - 행: 배너렛 기본 t26–37, 케른 기본 t29–39, 케른 Q 준비 t46–53, 케른 Q 내려찍기·마무리(+1, −1).
- `late20/shared-dash-contact-360.jpg` — 리벳 S·배너렛 E·녹스 S(360 저품질, 수정 전 코드, FX는 이번 수정과 무관)의 같은 청록 초승달 관(`area()`가 돌진 tick마다 `b88ContactCue`를 남김). 우선순위 P2.
- `late20/short-segments-check-1280.jpg` — 최단 팔 분절 프레임. 퀴버 착지 t252–258(0.7px, P4), 라이멘 Q, 시구레 S, 글리프 S(의도된 깊이 투영).
- 재현: `python breach/tests/browser_b308_late20_audit.py --width {1280|360|656} [--ids 53,54] [--strip 53:skill2:74-98] --out <경로>`. 기준선은 `--root <f24467a 체크아웃>`.

## P2 공용 돌진 접촉 경계 (B308)
- 원인과 수정: [B308_LATE20_AUDIT P2](../../B308_LATE20_AUDIT.md#p2-공용-돌진-접촉-경계-수정). 기준선 `d7739fc`(왼쪽 3칸) / 후보(오른쪽 3칸).
- `dash-contact/dash-<런타임ID>-<영웅>-<S|E|Q>-{1280,360,656}.jpg` — 영향받은 10개 시전(템페스트 E, 이지스 S, 탈론 S·Q, 오닉스 S, 램파트 S, 이너시아 S, 리벳 S, 배너렛 E, 녹스 S).
  - 행: +1 아군 시점, +1 적 시점, −1 아군 시점, −1 적 시점(시점 = 렌더할 때의 `me`; 아군 하늘색 실선 / 적 주황 점선).
  - 칸: 시전 뒤 t3·t12·t24(1/120초 tick). 제목의 `live N`은 그 순간 살아 있는 시전자 경계 수(전 5/14/26 → 후 1).
  - 1280은 데스크톱 일반 품질, 360·656은 모바일 터치·저품질+모션 감소. 이미지는 품질 70으로 다시 저장했다.
- `dash-contact/dash-contact-survey.json` — 70명 기본(0.5초)·S/E/Q의 경계 생성 수·최대 동시 수·적 피해, 기준선과 후보.
- `dash-contact/dash-contact-frames-{1280,360,656}.json` — 위 시트의 시전 성공과 시점별 경계 수.
- 재현: `python breach/tests/browser_b308_dash_contact.py --survey --reference <d7739fc 체크아웃> --out <경로>`, `--width {1280|360|656} --reference <…> --out <경로>`.
