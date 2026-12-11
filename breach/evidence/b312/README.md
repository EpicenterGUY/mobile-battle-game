# B312 증거

## 개념 스케치 (런타임 변경 없음)
- 대상: 칸토르 24(런타임 23), 앵커 28(27), 트라이곤 42(41). [B309_FX_FLATNESS_RANKING](../../B309_FX_FLATNESS_RANKING.md) 7–9위다.
- 설명: [B312_CONCEPT_SKETCH.md](../../B312_CONCEPT_SKETCH.md). 기준 런타임은 B311 공개 후보 `223951e`다.
- 도구: `tests/browser_b312_concept_sheet.py`, 스케치 코드는 `tests/b312_concept_sketches.js`.
- `concept/b312-concept-<번호>-<영웅>-{1280|360-low}.jpg`: 시전(S/E/Q)마다 한 줄이다. 맨 앞은 현재 엔진 프레임이고, 이어서 1안·2안의 예고·적중·여운 프레임이 온다.
- `concept/b312-concept-areas-*.json`: 실제 범위(팀 경계 큐 또는 범위 큐), 큐 기록, 선행 상태(음표 순서·말뚝·프리즘)다.
- 정지 프레임 시안일 뿐이며 승인 판정이 아니다.

## 구현 1차 · 칸토르·앵커·트라이곤 1안 + 래티스·넥서스 버튼별 분리 (소유자 육안 대기)
- 규칙: S 작고 짧게, E 방향성, Q 크고 시그니처. 표: [B312_SKILL_SHAPE_AUDIT.md](../../B312_SKILL_SHAPE_AUDIT.md).
- 도구: `python breach/tests/browser_b309_lens_compare.py --set b312 --reference <공개 B311 e37b708 체크아웃> --out <경로> [--width 360|656] [--low]`, 판정·피해는 `--damage`.
- `fx-flat/b312-<번호>-<영웅>-<시전>-<1280|1280-low|360-low|656-low>.jpg`: 좌우(±1)와 아군/적 시점, BEFORE(공개 B311)·AFTER(B312 후보) 연속 프레임.
- `fx-flat/b312-key-*.jpg`: 시전마다 BEFORE 한 장 + AFTER 연속(오른쪽, 아군 시점).
- `fx-flat/chat/b312-chat-SEQ-1280.jpg`: 열 S/E/Q, 행 칸토르·앵커·트라이곤·래티스·넥서스(1280 아군 시점 한 장씩).
- `fx-flat/b312-damage.json`: 128구성(64 시전 × 좌우)이 공개 B311과 같다.
- `fx-flat/b312-compare-*.json`: 시전별 피해와 원 회전량(캐릭터 포함) 전후.
- 시전 접미사: `L` = 실제 S를 먼저 써서 격자점·말뚝·프리즘·드론을 놓음, `LL` = 트라이곤 프리즘 두 개.
- 정지 프레임 판정 자료이며 승인이 아니다. 움직임·소리·실제 Fold·성능은 미확인.

## 2차 · 소유자 육안 반영 + 움직임(상위 10명)
- 소유자 육안 판정: 칸토르·앵커·래티스는 승인했다. 넥서스는 명령선이 좋지만, Q 공격 빨강이 적 팀색과 겹쳐 주황·금색(`#ffb24a`)으로 바꿨다. 트라이곤 Q는 무지개 삼각 면을 빼고 노드 결정 첨탑과 분광 파편을 중심으로 했다.
- 움직임 감사: [B312_MOTION_AUDIT.md](../../B312_MOTION_AUDIT.md). 도구는 `tests/browser_b312_motion_survey.py`다.
  - `motion/motion-survey-before-1280.json`: 70명 × B/S/E/Q 적용 전.
  - `motion/motion-survey-after-top10-1280.json`: 적용 후 12명(상위 10명 + 트라이곤·넥서스).
- 전후 시트: `python breach/tests/browser_b309_lens_compare.py --set b312m --reference <공개 B311 0ed0da2 체크아웃> --out <경로> [--width 360|656] [--low]`.
  - `motion/b312m-<번호>-<영웅>-<시전>-1280.jpg`: 전후 연속 프레임.
  - `motion/b312m-key-{1280,1280-low,360-low,656-low}.jpg`: 키 시트.
  - `motion/b312m-chat-motion-1280.jpg`: 리퍼 S, 시구레 E, 콜로서스 Q, 녹스 E, 넥서스 Q(주황), 트라이곤 Q(파편). 적용 후 연속 6프레임이다.
- `motion/b312m-damage.json`: 180구성이 공개 B311과 같다(`--damage`). `motion/b312m-compare-*.json`은 시전별 비교 결과다.
- `motion/b312-motion-perf-360-low.json`: `tests/browser_b312_motion_perf.py`로 쟀다. 360x840 터치, reduceMotion, render() 시간이다. 기준과 후보의 평균이 겹친다. 헤드리스 수치이며 기기 FPS가 아니다.
- 남은 것: 트라이곤 Q의 공용 팀 경계선(`b270BeamEdge`)은 팀 위험 표식이라 유지했다. 앵커 말뚝 상태 원과 넥서스 드론 범위 원도 남아 있다. 움직임은 헤드리스 프레임으로만 확인했고, 소리·실제 Fold·장시간 플레이는 미확인이다.
