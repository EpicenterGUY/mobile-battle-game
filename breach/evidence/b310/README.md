# B310 증거

## 개념 스케치 (런타임 변경 없음)
- [B310_CONCEPT_SKETCH.md](../../B310_CONCEPT_SKETCH.md), `concept/` — 배라지·세라프·업드래프트 1·2안 시트와 실제 범위·시간 json.

## 구현 1차: 배라지 1안 · 세라프 1안 · 업드래프트 1안 (소유자 육안 대기)
- 설명: [B310_CONCEPT_SKETCH 구현 1차](../../B310_CONCEPT_SKETCH.md#구현-1차-브랜치-breach-b310-fx-flat-소유자-육안-대기)와 구현 2차(업드래프트 정리). 전 = 공개 B309 main `d988103`, 후 = `90e9862`(업드래프트 정리 반영 후 다시 렌더한 시트).
- `fx-flat/b310-<번호>-<영웅>-<시전>-{1280,360-low}.jpg`
  - 행: BEFORE/AFTER × 좌우(+1/−1) × 아군/적 시점. 열: tick(1/120초). 예고 → 낙하/적중 → 여운 순서.
  - 칸 제목 `turns`는 반경 10px 이상 원호가 쓴 바퀴 수(캐릭터 포함), `full`은 0.9바퀴 이상 원호 개수. 0.75배 사본.
- `fx-flat/b310-key-{1280,1280-low,360-low,656-low}.jpg` — 시전마다 전 1칸과 후 연속 칸(+1 아군 시점).
- `fx-flat/b310-compare-<폭>.json` — 전/후 시전 성공·장면 표적 피해·최대 원 회전량. 장면 표적 피해는 시전 직후부터 재므로 세라프·업드래프트 즉발분은 0으로 찍힌다(양쪽 같음). 실제 피해는 아래 damage.
- `fx-flat/b310-damage.json` — 사거리 안 표적 80구성(B309 60구성 + 배라지 S/E/Q/Q근거리, 세라프 S/E/Q, 업드래프트 S/E/Q, 좌우). 피해·위치·둔화·방벽·스택·상승 배율·시전자 체력 시계열이 기준선과 모두 같다.
- 1280-low·656-low 시전별 시트는 용량 때문에 넣지 않았다(키 시트와 json은 있다). 같은 명령으로 재현한다.
- 재현:
  - `python breach/tests/browser_b309_lens_compare.py --set b310 --reference <d988103 체크아웃> --width {1280|360|656} [--low] --before-label 'd988103 public B309' --after-label 'B310 candidate' --out <경로>`
  - `python breach/tests/browser_b309_lens_compare.py --set b310 --reference <d988103 체크아웃> --damage --out <경로>`
