# B311 증거

## 개념 스케치 (런타임 변경 없음)
- 대상: 래티스 33(런타임 32), 릴레이아 30(29), 넥서스 21(20).
- 각 시안은 1·2안이고, [B311_CONCEPT_SKETCH.md](../../B311_CONCEPT_SKETCH.md)에서 설명한다.
- 기준 런타임: 공개 B310 `a84a2fd`.
- 도구: `tests/browser_b311_concept_sheet.py`, 스케치 코드는 `tests/b311_concept_sketches.js`.
- `concept/b311-concept-<번호>-<영웅>-{1280|360-low}.jpg`: 시전(S/E/Q)마다 한 줄이다. 맨 앞은 현재 엔진 적중 프레임이고, 이어서 1안·2안의 예고·적중·여운 프레임이 온다.
- `concept/b311-concept-areas-*.json`: 실제 피해·회복 범위(틱·위치·반경)와 큐 기록이다. 1280과 360 저품질에서 같다.
- 정지 프레임 시안일 뿐이며 승인 판정이 아니다.
