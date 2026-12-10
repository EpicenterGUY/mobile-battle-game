# B308 증거 (브랜치 `breach-b308-steep-down`)

로컬 Chromium 실제 엔진 렌더. 실기기·직접 청취·소유자 승인과 별개다.

## 하향 자세 (B308 1번)
- `b308-steep-down-before-after.png` — 패럴랙스 급하향 기본 사격, 머리 레이어 수정 전후. 전 = main `fc10815`(B307), 후 = 코드 `ede6d30`.
  - 1280(데스크톱·일반 품질), 360·656(모바일 터치·저품질/모션 줄이기) 세 블록.
  - 열: 지상 0.75/1.05rad × 좌우, 공중 0.75/1.05rad × 좌우. 행: 발사 tick, 반동(+18 tick = 0.15초)의 전/후.
  - 지상은 첫 발(i12/i30), 공중은 점프 뒤 공중 발사(i115/i133).
- `steep-down-summary.json` — 같은 실행의 관절 요약(팔꿈치·손 최대 이동, 3px 초과 프레임, 후방 손 도달, 머리–총 거리). 세 해상도 모두 전후 동일(`joints_identical_before_after`).
- 재현: `python breach/tests/browser_b308_steep_down.py --width {1280|360|656} --key-frames --out <경로>`, 기준선은 `--root <fc10815 체크아웃>`.

## 패럴랙스 스킬 감사 (B308 2번, 런타임 변경 없음)
- `parallax-audit-observe-1280+1.png` — 관측 적중 후 0/0.1/0.5/1.25초, 시전자 시점(왼쪽)·적 시점(오른쪽).
- `parallax-audit-cross-1280+1.png`, `parallax-audit-cross-360+1.png` — 재시전: 같은 자리 0°, 발판 45px(실제 8.5°·총구 36px 이동, 무효), 발판 125px(27.5°·총구 99px, 유효).
- `parallax-audit-e-variants-1280+1.png` — E 기본(장거리)·중량·이동, 520 거리·측거 3, 발사/적중/적 시점.
- `parallax-audit-*.json` — 같은 실행의 수치(피해, 측거 변화, 큐 수명, 연계 창 유지 여부, 대상 주변 표식 목록, 시전자 HUD 문구).
- 재현: `python breach/tests/browser_b308_parallax_audit.py --width {1280|360} --out <경로>`.
- 피해 수치는 레벨 10 표본이며 밸런스 판정 근거가 아니다(비교용).
