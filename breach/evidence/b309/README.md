# B309 증거

## P3 고리 FX 과다 감사 (런타임 변경 없음)
- 판정·제안: [B309_RING_FX_AUDIT.md](../../B309_RING_FX_AUDIT.md). 기준 코드 main `9af86e7`(공개 B308).
- `ring-audit/ring-<표시번호>-<영웅>-{1280,360,656}.jpg` — 대상 시전 전부.
  - 행: 시전 × 좌우 × 아군/적 시점. 열: tick(1/120초).
  - 칸 제목: `turns`는 반경 10px 이상 원호가 쓴 바퀴 수, `full`은 0.9바퀴 이상 원호 개수.
  - 0.7배로 줄인 사본이다.
- `ring-audit/ring-<번호>-<영웅>-<폭>-sources.jpg` — +1 아군 시점의 출처 분리. 칸마다 FX 출처 하나만 그렸고 제목은 출처와 그 출처가 더한 바퀴 수다. `actor state`는 FX 없이 몸에 그려진 증가분이다.
- `ring-audit/ring-compare-{1280,360,656}.jpg` — 대상 시전 전체를 같은 시점(두 번째 tick, +1 아군 시점)으로 나란히 둔 비교 격자.
- `ring-audit/ring-audit-{1280,360,656}.json` — 시점별 총량·캐릭터 기본값·출처별 기여.
- `ring-audit/ring-pulse-survey.json` — 70명 S/E/Q의 공용 펄스 고리·전체 원 경계 사용(49명 88시전).
- `baryon-options/baryon-options-{360,1280}{+1,-1}-{ally,enemy}.jpg` — 1행 현재 게임 실제 프레임, 2–4행 안 1–3의 개념 스케치. FX를 지운 대기 장면에 실제 크기로 겹쳤으며 런타임이 아니다.
- 재현:
  - `python breach/tests/browser_b309_ring_audit.py --width {1280|360|656} [--only 65] --out <경로>`
  - `python breach/tests/browser_b309_ring_audit.py --survey --out <경로>`
  - `python breach/tests/browser_b309_baryon_sketch.py --width {360|1280} --out <경로>`

## 구현 1단계: 바리온 중력 렌즈 · 글리프 결 룬
- 판정·설명: [B309_RING_FX_AUDIT 구현 1단계](../../B309_RING_FX_AUDIT.md#구현-1단계-바리온-중력-렌즈--글리프-결-룬-각인-후보-소유자-육안-대기). 전 = `2e9110f`(공개 B308 런타임), 후 = B309 후보.
- `lens/lens-<번호>-<영웅>-<시전>-<폭>[-low].jpg`
  - 대상: 바리온 B/S/E/Q, 글리프 E/Q.
  - 행: BEFORE/AFTER × 좌우 × 아군/적 시점. 열: tick(1/120초).
  - 조건: 1280 일반, `1280-low`(저품질+모션 감소), 360·656 저품질. 0.75배로 줄인 사본이다.
- `lens/lens-key-<폭>.jpg` — 시전마다 전 1칸과 후 연속 4칸(+1 아군 시점). 당김선·나선 머리가 안쪽으로 흐르는 움직임을 본다. 제목의 룬 글자는 PIL에 한글 글꼴이 없어 깨져 보인다.
- `lens/lens-compare-<폭>.json` — 전/후 시전 성공·적 피해(장면 표적 300px)·최대 원 회전량.
- `lens/lens-damage.json` — 사거리 안 표적 12구성. 피해·당김·둔화·방벽·스택·반중력 배율 시계열의 기준선/후보 비교(동일).
- 재현:
  - `python breach/tests/browser_b309_lens_compare.py --reference <2e9110f 체크아웃> --width {1280|360|656} [--low] --out <경로>`
  - `python breach/tests/browser_b309_lens_compare.py --reference <2e9110f 체크아웃> --damage --out <경로>`
