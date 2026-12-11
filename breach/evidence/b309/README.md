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

## 구현 2단계
- 판정·설명: [B309_RING_FX_AUDIT 구현 2단계](../../B309_RING_FX_AUDIT.md#구현-2단계-바리온-기본s-강화--루베르-se--아스트레아-se-후보-소유자-육안-대기). 전 = `2e9110f`(공개 B308 런타임), 후 = B309 후보.
- `stage2/s2-<번호>-<영웅>-<시전>-<폭>[-low].jpg`
  - 대상: 바리온 B/S(표적 90·100, 명중 압축 표식 포함), 루베르 S/E(E는 표적 100, 피 줄기 포함), 아스트레아 S/E(E는 별핵 2개 연결).
  - 행: BEFORE/AFTER × 좌우 × 아군/적 시점.
  - 조건: 1280 일반, 1280 저품질, 360·656 저품질.
- `stage2/s2-key-<폭>.jpg` — 시전마다 전 1칸과 후 연속 4칸.
- `stage2/s2-compare-<폭>.json` — 최대 원 회전량·시전 결과.
- `stage2/s2-damage.json` — 사거리 안 24구성의 피해·당김·둔화·방벽·혈정·별핵·시전자 체력 시계열(기준선과 동일).
- 재현: `python breach/tests/browser_b309_lens_compare.py --reference <2e9110f 체크아웃> --set stage2 --width {1280|360|656} [--low] --out <경로>`. `--damage`를 붙이면 피해 비교만 한다.

## 패럴랙스 연출 감사
- 판정·제안: [B309_PARALLAX_FX_AUDIT.md](../../B309_PARALLAX_FX_AUDIT.md). 런타임 변경 없음.
- `parallax/prx-<영웅>-<폭>.jpg`
  - 패럴랙스는 기본·S·E 3종·Q, 비교군(밴티지·모노리스·볼트)은 기본·Q다.
  - 행: 시전 × 좌우 × 시전자/적 시점. 열: 연속 tick. 칸 제목의 fx%는 시전자 FX·투사체가 바꾼 픽셀 비율이다.
  - 0.42배로 줄인 사본이다.
- `parallax/prx-key-<폭>.jpg` — +1 시전자 시점만 모은 비교 격자.
- `parallax/prx-<폭>.json` — 시전 결과·피해·tick별 FX 면적·FX 종류.
- `parallax/b308-audit/` — `browser_b308_parallax_audit.py`(관측 표식, 교차 0°/최소/넓음/2단계, E 3종 발사·명중, 엄폐 해제·삼각 확정)를 3해상도·좌우로 다시 돌린 시트다.
- 재현: `python breach/tests/browser_b309_parallax_fx.py --width {1280|360|656} --out <경로>`, `python breach/tests/browser_b308_parallax_audit.py --width <폭> --side {1|-1} --out <경로>`.

## 구현 3단계
- 판정·설명:
  - [B309_RING_FX_AUDIT 구현 3단계](../../B309_RING_FX_AUDIT.md#구현-3단계-루베르-s-재작업--케른-지층-균열-seq-후보-소유자-육안-대기)
  - [B309_PARALLAX_FX_AUDIT 구현 3단계](../../B309_PARALLAX_FX_AUDIT.md)
  - 전 = `08cce01`(B309 2단계), 후 = 3단계 후보.
- `stage3/s3-<번호>-<영웅>-<시전>-<폭>[-low].jpg`
  - 대상: 루베르 S(각진 혈정 덩어리), 케른 S/E/Q(지층 균열). 케른 E·Q는 표적 40 앞에 말뚝을 둔다.
  - 행: BEFORE/AFTER × 좌우 × 아군/적 시점.
  - 조건: 1280 일반, 1280 저품질, 360·656 저품질.
- `stage3/s3-key-<폭>.jpg` — 시전마다 전 1칸과 후 연속 4칸.
- `stage3/s3-compare-<폭>.json` — 최대 원 회전량·시전 결과.
- `stage3/s3-damage.json` — 사거리 안 36구성(1·2단계 24 + 케른 12)의 피해·위치·둔화·혈정·별핵·시전자 체력 시계열. 기준선 `2e9110f`와 같다.
- `parallax/stage3/prx3-<시전>-<폭>[-low].jpg` — 패럴랙스 측거 레일 전후.
  - 대상: 기본, S, E 3종, 관측 없는 Q.
  - 순서 시나리오:
    - `cross1`/`cross2`: S 관측 적중 → 높은 발판 → 후속 격발 15–35° / 35°+
    - `qtri`: 관측 중 Q = 삼각 사격
    - `qtricover`: 표지 사선에 엄폐 1개
  - 행: BEFORE/AFTER × 좌우 × 시전자/적 시점.
- `parallax/stage3/prx3-key-<폭>.jpg` — +1 시전자 시점의 전후 쌍.
- `parallax/stage3/prx3-<폭>.json` — 시전 결과, 피해, 관측 여부, 탄 수, 삼각 확정 여부.
  - `qtri*`는 의도된 변경(INTENDED)이고, 나머지는 전후 같다.
- 재현:
  - `python breach/tests/browser_b309_lens_compare.py --reference <08cce01 체크아웃> --before-label "08cce01, B309 stage 2" --set stage3 --width {1280|360|656} [--low] --out <경로>`
  - 피해 비교: `python breach/tests/browser_b309_lens_compare.py --reference <2e9110f 체크아웃> --damage --set stage3 --out <경로>`
  - `python breach/tests/browser_b309_parallax_compare.py --reference <08cce01 체크아웃> --width <폭> [--low] --out <경로>`

## 구현 4단계
- 판정·설명: [B309_RING_FX_AUDIT 구현 4단계](../../B309_RING_FX_AUDIT.md#구현-4단계-포포-별빛-꽃잎-eq--라이멘-발판-판재-e-후보-소유자-육안-대기). 전 = `506f399`(3단계 후속), 후 = 4단계 후보.
- `stage4/s4-<번호>-<영웅>-<시전>-<폭>[-low].jpg`
  - 포포:
    - `E`: 치유. 시전자 체력 60%이고, 장면의 50% 아군은 허수아비라 치유 대상에서 빠진다.
    - `Ef`: 치유할 대상이 없는 피해 펄스, 적 90.
    - `Eb`: 환수 E, 적 100.
    - `Q`: 변신, 적 100.
    - `Qf`: 환수 Q 마무리, 적 120.
  - 라이멘:
    - `E`: 기본, 적 200.
    - `El`: 강화. 충격점 옆에 자기 발판을 미리 깔아 연결선이 산다.
  - 행: BEFORE/AFTER × 좌우 × 아군/적 시점.
  - 조건: 1280 일반, 1280 저품질, 360·656 저품질.
- `stage4/s4-key-<폭>.jpg` — 시전마다 전 1칸과 후 연속 4칸.
- `stage4/s4-compare-<폭>.json` — 최대 원 회전량과 시전 결과.
- `stage4/s4-damage.json` — 사거리 안 52구성의 피해·위치·둔화·상태 시계열. 1–3단계 36구성에 포포 12, 라이멘 4를 더했다. 기준선 `2e9110f`와 같다.
- `flatness/` — 70명 밋밋함 조사.
  - [B309_FX_FLATNESS_RANKING.md](../../B309_FX_FLATNESS_RANKING.md)의 원자료 `flatness-survey-360-low.json`.
  - 상위 10명 S/E/Q 프레임 `flatness-sheet-22-3-32-33-30-21-24-28-42-14.jpg`.
- 재현:
  - `python breach/tests/browser_b309_lens_compare.py --reference <506f399 체크아웃> --before-label "506f399, B309 stage 3" --set stage4 --width {1280|360|656} [--low] --out <경로>`
  - 피해: `python breach/tests/browser_b309_lens_compare.py --reference <2e9110f 체크아웃> --damage --set stage4 --out <경로>`
  - 조사: `python breach/tests/browser_b309_flatness_survey.py --out <경로> [--sheet 22,3,... --tick 10]`

## 구현 5단계
- 판정·설명: [B309_RING_FX_AUDIT 구현 5단계](../../B309_RING_FX_AUDIT.md#구현-5단계-포포-원호-제거꽃잎-맡김e-변질-2--아르카눔-룬-결정-eq--케른-q-예고-정리-후보-소유자-육안-대기). 전 = `1bf552b`(4단계), 후 = 5단계 후보.
- `stage5/s5-<번호>-<영웅>-<시전>-<폭>[-low].jpg`
  - 포포 `Ef`(피해 E, 적 90), `Eb`(환수 E, 적 100): 큰 휘두름 원호 제거.
  - 포포 `EP`: 변질 2. 50% 아군을 시전 순간만 회복 가능하게 하고, 16·30틱에 적이 그 아군을 때린다. 전(`1bf552b`)은 이전 변질 2(회복 +6), 후는 꽃잎 맡김.
  - 아르카눔 `E`(적 240), `Q`(룬 3개·마지막 불: 불 사선 + 마무리 폭발).
  - 케른 `Q`(말뚝 미리 설치, 6·12틱이 예고).
  - 행: BEFORE/AFTER × 좌우 × 아군/적 시점. 조건: 1280 일반, 1280 저품질, 360·656 저품질.
- `stage5/s5-key-<폭>.jpg` — 시전마다 전 1칸과 후 연속 4칸.
- `stage5/ep-zoom-{1280,360-low}.jpg` — 꽃잎 맡김 확대: 전달(t2), 몸 둘레(t8–14), 피격 찢김(t17·t20, t31·t34), 남은 1장(t60). 좌우 × 아군/적 시점.
- `stage5/s5-compare-<폭>.json`, `stage5/s5-damage.json`(60구성, 기준선 `2e9110f`와 같음).
- `stage5/s5-petal-levels.json`(후보), `s5-petal-levels-baseline-1bf552b.json`(이전 변질 2) — L1/5/10, 같은 레벨과 적 L10, 원시 12/20/32와 3×4.
- 재현:
  - `python breach/tests/browser_b309_lens_compare.py --reference <1bf552b 체크아웃> --before-label "1bf552b, B309 stage 4" --set stage5 --width {1280|360|656} [--low] --out <경로>`
  - 피해: `python breach/tests/browser_b309_lens_compare.py --reference <2e9110f 체크아웃> --damage --set stage5 --out <경로>`
  - 꽃잎 수치: `python breach/tests/browser_b309_petal_levels.py [--root <체크아웃>] --out <json>`
- B310 첫 묶음 개념 스케치(런타임 아님): [B310_CONCEPT_SKETCH](../../B310_CONCEPT_SKETCH.md), 이미지 `../b310/concept/`.
