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
