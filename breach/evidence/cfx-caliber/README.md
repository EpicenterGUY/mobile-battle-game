# C-FX 02 · 35 캘리버

게임 `65b9fd93` → `cfa4e47bbbffc78a7ea68fe9e7940f5d25950c18`. 제작 A 후보. 독립 시각 검수, 실제 전투 재미, 사용자 승인 대기.

## 같은 입력과 시점의 실제 게임 화면

왼쪽이 이전, 오른쪽이 후보. 위부터 평타, 정밀탄, SHIFT 재입력, E 반동, 열린 Q, 밀폐 Q 순서다. [탄착 비교](contact.jpg) · [약실 개폐와 압력 0~3](chamber.png) · [견착과 반동](rig.jpg)

![발사와 약실 순환](launch.jpg)

아래 원본 크기 비교는 위가 이전, 아래가 후보다. 크기를 바꾸지 않은 캔버스 JPEG 두 장에 외부 설명을 붙였다. 터치 화면은 Chromium 모사다. 별도 DOM 조작부와 게임 SHA 배지는 실제 패키지 [접힘](play-915.png)과 [펼침](play-840.png)에서 확인할 수 있다.

| 화면과 캔버스 | 평타 | SHIFT | 재입력 | E | 열린 Q | 밀폐 Q |
|---|---|---|---|---|---|---|
| PC 1280×800 | [B](pc-B.jpg) | [S](pc-S.jpg) | [SC](pc-SC.jpg) | [E](pc-E.jpg) | [Q](pc-Q.jpg) | [QC](pc-QC.jpg) |
| 접힘 915×412 · 1830×824 | [B](cover-B.jpg) | [S](cover-S.jpg) | [SC](cover-SC.jpg) | [E](cover-E.jpg) | [Q](cover-Q.jpg) | [QC](cover-QC.jpg) |
| 펼침 840×760 · 1524×1378 | [B](inner-B.jpg) | [S](inner-S.jpg) | [SC](inner-SC.jpg) | [E](inner-E.jpg) | [Q](inner-Q.jpg) | [QC](inner-QC.jpg) |
| 접힘 저품질·동작 감소 · 1830×824 | [B](low-B.jpg) | [S](low-S.jpg) | [SC](low-SC.jpg) | [E](low-E.jpg) | [Q](low-Q.jpg) | [QC](low-QC.jpg) |

## 공격별 확인

- 평타의 짧은 황동 섬광과 탄피, 정밀탄의 가늘고 차가운 섬광과 탄착, E의 두 갈래 압력과 지상 반동을 b316CaliberFX에서 구분한다. b255Shot은 탄두 뒤로 가늘어지는 잔상을 그린다. 충돌 지점에만 탄착을, 엄폐에는 들어온 방향으로 파편을 그린다.
- 탄약을 쓴 뒤 SHIFT 적중 후 재입력하면 b313CaliberMeter의 잠금 표시가 닫힌다. 밀폐 잔여 시간은 양 팀에 보이고 압력은 본인만 확인한다. b306CaliberLever는 기존 레버 위치에 열과 반사를 더한다. b313RangedPose·손 위치·반동 시계와 실제 밀폐 7초는 보존했다. 피해 숫자는 텍톤의 작은 글자와 테두리를 활용하고 캘리버의 기존 높이와 복수 표적 배치를 유지했다.
- 열린 Q는 실제 발사된 3발 또는 초월 4발의 각도를 따른다. 밀폐 Q는 단일탄이 처음 피해를 준 지점에서 두 사선이 동시에 보인다. 선을 실제 분사 길이에서 자른다. 영상의 t11에서 주 대상과 두 번째 표적에 각각 피해 67.31, 23.17이 발생한다. 사선 길이는 131.00과 94.15다. 이 수치는 해당 표본의 결과다.
- 육안으로 평타·SHIFT의 탄착 차이와 밀폐 전후 단발·산개 구분을 확인했다. 밀폐 분사가 근접한 두 표적의 몸 일부와 겹치는 순간, 작은 화면의 잠금 시간선, 가파른 조준의 견착은 사용자 확인이 남았다. 견착은 화면 표본을 확인했고 별도 개머리판 접촉 거리 수치는 없다.
- 비교 영상은 각 장면마다 독립 입력을 사용한다. SC와 QC는 실제 정밀탄 적중과 재입력을 거쳤다. t0은 해당 행동의 첫 스텝이다. 시뮬레이션 120Hz에서 85시점씩 촬영했다. 정상은 두 틱당 한 장 60fps, 4배 슬로모션은 틱당 한 장 30fps다. 구간 끝에 짧은 정지 구간이 있고 음성은 없다. 첫 촬영은 피해 숫자가 잘려 세로 범위를 490에서 600으로 넓혔다. 최종 MP4 두 편은 채팅 제공.

## 검사

[결과·파일 해시](results.json) · [클린 full](full.json) · [양방향 관절](joints.json) · [다른 영웅 비교](other-heroes.json) · [흔들림](motion.json) · [성능](perf.json)

- full 27/27, B290 발목 17.60·무릎 8.80, 공개판 B312 피해 206/206 유지. 이동 사격 캘리버 5/5 발사 위치와 속도 차이 0. 텍톤은 투사체 0, 위치와 HP 동일. 텍톤 E·Q 좌우 48장면 전투 표본 동일.
- [1280](report-1280.json) · [360](report-360.json) · [656](report-656.json) 합계 88건, 8,424틱. 이전판과 전투 상태·발사·적중·재입력 동일. 4,310 렌더 표본의 숫자 개수 동일, 숫자 겹침 검사 통과. 총구 측정 가능 78건의 최대 위치 오차 0px. 기본 단일탄 각도 오차는 0에 수렴하고 쌍발이나 산개의 외곽 발사각은 최대 0.065rad 차이가 있다.
- 밀폐, 초월, 엄폐, 방어, 압력 유무, 쌍발, 빗나감, 원거리 등 [1280](1280-caliber.json) · [360](360-caliber.json) · [656](656-caliber.json) 각 10건의 기록과 음향 이벤트 동일. 동작 감소 포함 세 화면의 얼굴 가림 검사 통과. 6장면×85시점 영상과 4개 화면 조건×6장면×18시점에서 이미지 외 기록값 동일.
- 캘리버·텍톤 좌우 보행과 공격에서 튐·뒤집힘·누락·파지 오차 0. 럽처·램파트·트라이곤 및 적 시점 텍톤의 양방향 SHIFT/E/Q t7 영역 24쌍 일치. 70인 관절 수치는 이번 회차에 갱신하지 않았다.
- vshake 평타/SHIFT/E/Q는 공개 0/0/0/0, 직전 0/0/0/0.05, 후보 0/0/0/0으로 공개 +0.15 이내다. 별도의 밀폐 Q 점수는 없다. 360×840 저품질·동작 감소에서 캘리버만 192회 렌더를 각 3회 측정한 p95 중앙값은 2.50→2.30ms였다. 실기기 성능은 미확인이다.
- 입력 27개, 저장 7개 동일. 원본 신규 설치 오프라인 통과. 게임 커밋 push Actions 0건. CI·기존 설치 업그레이드·Fold7 실물·청취·장시간 플레이 미확인.
- Sites 소유자 한 명만 접근하는 비공개 버전 1 배포 성공. 배포 아카이브의 실행 파일 25개와 로컬 HTTP 검수본은 바이트 단위로 같다. PC·접힘·펼침에서 200 응답, 게임 배지·타이틀 복귀·캘리버 선택·연습 전투, 두 터치 화면에서 이동+E 및 Q 탭을 로컬 확인했다. 미리보기 중계 시간 초과와 클라우드 브라우저의 배포 주소 터널 오류로 로그인 후 원격 실행은 미확인이다. 온라인 서버·PWA·서비스워커는 후보 패키지 대상에서 제외한다.

## 재현

도구 e4462dbd 이후 저장소 루트에서 OLD를 65b9fd93 체크아웃 절대 경로, OUT을 새 출력 폴더로 지정한다.

~~~sh
python3 breach/tools/cfx/caliber_frames.py "$OLD" "$OUT/before" movie pc cover inner low
python3 breach/tools/cfx/caliber_frames.py "$PWD" "$OUT/after" movie pc cover inner low
python3 breach/tests/browser_b313_caliber.py --root "$OLD" --out "$OUT/old"
python3 breach/tests/browser_b313_caliber.py --reference "$OUT/old" --out "$OUT/new"
python3 breach/tests/browser_b306.py --reference "$OLD" --out "$OUT/collision"
python3 breach/tests/browser_b313_caliber_visibility.py --reference "$OLD" --out "$OUT/visibility"
python3 breach/tests/browser_b312_motion_survey.py --root "$PWD" --out "$OUT/gate" --only 35 --full
python3 breach/tests/browser_b308_late20_audit.py --width 1280 --ids 34,35 --out "$OUT/joints"
python3 breach/tools/cfx/stage_candidate.py --out "$OUT/play" --standalone "$OUT/index.html" --label 'C-FX 캘리버'
~~~
