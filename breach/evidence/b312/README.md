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

## B312c · 흔들림 수정(10명) + 트라이곤 무지개 제거 + 트라이곤 Q 1·2안 (공개 보류)
- 소유자 폰 판정:
  - 모션 도우미 10명이 거의 다 너무 흔들린다.
  - 트라이곤 무지개가 촌스럽고, Q 연출이 안 멋지다.
  - 넥서스 Q 주황 육각은 유지한다.
- 흔들림 측정: `tests/browser_b312_motion_survey.py --every 2`. 효과 인스턴스별 vshake·imove·shape를 잰다. 표는 [B312_MOTION_AUDIT.md](../../B312_MOTION_AUDIT.md)의 B312c 절에 있다.
  - `motion/motion-survey-shake-b311.json`: 공개 B311 `0ed0da2`.
  - `motion/motion-survey-shake-4d44907.json`: 이전 후보.
  - `motion/motion-survey-shake-b312c.json`: 이번 수정.
- 전후 시트(`--set b312m`, 기준 공개 B311 `0ed0da2`): `b312c/motion/b312m-key-{1280,1280-low,360-low,656-low}.jpg`, 시전별 1280 `b312c/motion/b312m-<번호>-<영웅>-<시전>-1280.jpg`(좌우·아군/적 시점).
- 판정·피해: `b312c/motion/b312m-damage.json`. 180구성이 공개 B311과 같다.
- 저품질 렌더 시간: `b312c/motion/b312-motion-perf-360-low.json`. 헤드리스이며 FPS가 아니다.
- 채팅용 시트: `b312c/motion/b312c-chat-motion10-1280.jpg`. 첫 열이 공개 B311, 이어지는 6열이 B312c 연속 프레임이다.
- 트라이곤 Q 1·2안: `b312c/trigon-q/b312c-trigon-q-options-{1280,1280-left,360-low}.jpg`. 도구는 `tests/browser_b312c_trigon_q_sheet.py`, 스케치는 `tests/b312c_trigon_q_sketches.js`다.
  - 실제 시전과 실제 게임 카메라로 찍었다. 열은 실제 명중 틱(시전 후 39틱)을 0으로 둔 상대 틱이다.
  - 행 1: 현재 런타임(무지개 제거 임시).
  - 행 2: 1안 결정 수렴.
  - 행 3: 2안 굴절 연쇄.
  - 시안이며 런타임이 아니다. 화면 위 잘림 없음(`cut_top:false`).

## B312d · 트라이곤 Q 1안 구현 + 정적/흐린 FX 그림 재작업 + 넥서스 S·E 안정 (공개 후보, 공개 보류)
- 런타임 `02c88ae`, 도구 `a4df99c`. 기준은 공개 B311 `0ed0da2`.
- 전후 시트(`--set b312d`): `b312d/b312d-key-{1280,1280-low,360-low,656-low}.jpg`. 시전별 1280은 `b312d/frames/b312d-<번호>-<영웅>-<시전>-1280.jpg`(좌우·아군/적 시점, 첫 칸 BEFORE).
  - 대상: 스위치백 Q, 벡터 S·Q, 풀크럼 S, 텍톤 S·평타, 콜로서스 평타, 모로우 Q, 넥서스 S·E, 트라이곤 Q.
- 판정·피해: `b312d/b312d-damage.json`. 180구성이 공개 B311과 같다. 비교 요약은 `b312d/b312d-compare-*.json`.
- 트라이곤 Q: `b312d/trigon-q/b312d-trigon-q-runtime-vs-sketches-{1280,1280-left,360-low}.jpg`.
  - 행 1: 실제 런타임 1안.
  - 행 2·3: B312c 1·2안 스케치(비교용).
  - 명중 틱 39, 피해 48.9, `cut_top:false`.
- 흔들림(`--every 2 --full`): `b312d/shake/motion-survey-full-{b311,b312d}.json`. 표는 [B312_MOTION_AUDIT.md](../../B312_MOTION_AUDIT.md) B312d 절에 있다. 초과 0개.
- 저품질 렌더 시간: `b312d/b312-motion-perf-360-low.json`. 헤드리스이며 FPS가 아니다.
- 원격 CI(`e6772e5`): 출시 준비 48834589034, 후반 12인 시각 48834593544 성공.

## B312e · 풀크럼 S 발동 조사 + 거절 표시 (공개 보류)
- 런타임 `e9aebb6`, 테스트 `682aa30`. 기준은 공개 B311 `0ed0da2`.
- `b312e/b312e-fulcrum-s-survey.json`: `tests/browser_b312e_fulcrum_s.py` 결과다. 26개 조건 × (B311·후보) × (PC 키·360 터치)로, 입력 수락·실행·실린더 그리기·거절 신호를 기록했다.
- `b312e/b312e-fulcrum-refusal-{1280,360-low}.jpg`: `tests/browser_b312e_fulcrum_deny_sheet.py` 결과다.
  - 행: 탄약 2발 필요(1발)·장전 중·약실 가득 참(2변형)·Q 탄약 필요(0발)·허용 S 비교 × 좌우.
  - 열: 실제 입력 후 시간. 칸 아래 숫자는 신호 실제 나이다.
- `b312e/motion-survey-full-44-b312e.json`: 풀크럼 흔들림(`--full`)이다. B/S/E/Q vshake 0이다.
- 원격 CI(`7191976`): 출시 준비 48940664712 성공, 후반 12인 시각 48940666915 성공(2회차; 1회차는 러너 apt 403 설치 실패).

## B312f · 풀크럼 S 1발 허용 (소유자 선택 1번, 공개 보류)
- 런타임 `5ad7b69`, 테스트 `40c024c`. 기준은 공개 B311 `0ed0da2`, 직전 후보는 B312e `19c6256`.
- `b312f/b312f-fulcrum-rule.json`: `tests/browser_b312f_fulcrum_rule.py` 결과다. 레벨 1/5/10 × 변형 0/1/2 × S 패턴 4종에 대해, 기존 규칙과 새 규칙의 60초 허수아비 피해·사격·S·S@1발·장전 횟수를 담았다.
- `b312f/b312f-fulcrum-s-survey.json`: B311·B312e·후보의 26개 조건 조사다(PC 키·360 터치).
- `b312f/b312f-fulcrum-refusal-{1280,360-low}.jpg`: 거절 4종(0발·장전 중·2변형 만탄·Q 0발)과 허용 S(6발·1발), 좌우.
- `b312f/duel-fulcrum-{rupture,caliber}-{b312e,b312f}.json`: 봇 결투다. 16판 결과·틱·피해가 같다(봇 S 조건 불변).
- `b312f/motion-survey-full-44-b312f.json`: 풀크럼 흔들림. B/S/E/Q vshake 0.
- 원격 CI(`e97385f`): 출시 준비 48955670441, 후반 12인 시각 48955672304 성공.

## B312g · 텍톤 평타 FX (소유자 폰 판정: 모션이 어색함, 공개 보류)
- 도구 `tests/browser_b312g_tecton_basic.py`: 같은 고정 틱(1/120초)·같은 입력으로 기준 체크아웃과 작업 트리를 나란히 뽑는다. 16개 시각(첫 입력 후 2~66틱), 위/아래 행은 효과 포함, 마지막 행은 효과를 모두 뺀 몸통 전용 프레임이다. 몸통 전용 프레임의 픽셀 비교로 몸 동작이 바뀌었는지 판별한다.
- `b312g/b312g-three-way.jpg`: 위에서부터 공개 B311, 후보 61375f4(소유자가 본 것), 수정본. 열은 틱 22(타격)·26·30·37. 1280 보통(우향·아군 시점), 1280 저품질(좌향·적 시점), 360(우향·아군 시점) 세 구간.
- `b312g/b312g-tecton-basic-*.jpg`: 전체 16틱 시트(1280/1280 저품질/360 × 좌우 × 아군/적, 각 시트는 기준/후보/몸통 전용 3단). `*.json`은 틱별 상태(공격 타이머, 큐 수, 피해)와 `body_differs_at_ticks`.
- 몸통 전용 프레임은 B311·61375f4·수정본이 모든 틱, 모든 구간에서 완전히 같다(`body_differs_at_ticks=[]`). 피해 39.2도 같다.

