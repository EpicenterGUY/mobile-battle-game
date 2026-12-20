# 36 텍톤 · C-FX 01 두 번째 육안 검수

게임 `89b7e7011a746316098fd3e5eb9dd4f4302d8060` → `65b9fd93cda86a9c4bf71c03b6f482d9c7fe6ca1`. 이전판 정지 화면 6종에 대한 독립 검수 의견을 반영했다. **제작 A 후보 유지.** 이번 후보의 독립 시각 평가, 실전 재미 평가, 사용자 승인은 대기 중이다.

![네 공격의 실제 렌더. 왼쪽 이전, 오른쪽 수정](Four-attacks.jpg)

## 원본 해상도 비교

각 링크는 위가 이전, 아래가 수정이다. 캔버스 크기를 바꾸지 않고 화면 밖에 설명만 붙인 JPEG다. 접힘·펼침은 Chromium 터치 화면 모사다. 게임에서 실제 선택한 캔버스 해상도와 CSS 화면 크기를 구분했다.

| 화면 | 캔버스 | 평타 t24 | SHIFT t7 | E t16 | Q t12 |
|---|---|---|---|---|---|
| PC 1280×800 | 1280×800 | [평타](PC-BASIC.jpg) | [SHIFT](PC-SHIFT.jpg) | [E](PC-E.jpg) | [Q](PC-Q.jpg) |
| 접힘 915×412 | 1830×824 | [평타](Cover-BASIC.jpg) | [SHIFT](Cover-SHIFT.jpg) | [E](Cover-E.jpg) | [Q](Cover-Q.jpg) |
| 펼침 840×760 | 1524×1378 | [평타](Inner-BASIC.jpg) | [SHIFT](Inner-SHIFT.jpg) | [E](Inner-E.jpg) | [Q](Inner-Q.jpg) |
| 접힘 · 동작 감소 · 밀도 2 | 1830×824 | [평타](Low-BASIC.jpg) | [SHIFT](Low-SHIFT.jpg) | [E](Low-E.jpg) | [Q](Low-Q.jpg) |
| 펼침 · 저품질 · 동작 유지 | 1524×1378 | [평타](Density-BASIC.jpg) | [SHIFT](Density-SHIFT.jpg) | [E](Density-E.jpg) | [Q](Density-Q.jpg) |

[적 시점의 경계와 표식](Hostile.jpg) · [접힘 실제 조작 UI](play-915.png) · [펼침 실제 조작 UI](play-840.png). 적 시점 검사는 시전 후 렌더할 때만 관찰자를 바꿔 색과 모양을 확인한다. 피해 수신자용 숫자 검사는 포함하지 않는다. 비교용 게임 캔버스에는 DOM 터치 버튼과 배지가 없다.

## 변경과 검수 포인트

- 텍톤이 만드는 판정선만 b315Boundary로 분기했다. 평타 자체 호, SHIFT·E의 b88Contact 전방 호, Q 반경 160 원의 실제 중심과 각도를 유지했다. 중복 장식 호를 제거해 공통 호의 지속 시간 0.24초 이후에는 SHIFT·E의 잔향만 남는다. 아군 실선과 적의 붉은 점선이 작은 화면에서도 보이는지 확인한다.
- b256Armor의 큰 육각형, b124kUlt와 기본 시전 연출, 중앙 팀 표식이 몸과 겹쳤다. b315Status·b315CastTab·b315Team으로 방패·압축·속도·팀 표식을 뒤로 뺐다. 지속 중갑 표시인 양쪽 푸른 가드는 유지했다. 첫 시안에서 Q 압축 표시가 이름에 닿아 후방 시전 표시 위로 내렸다. 후방 표식끼리 밀집하는 SHIFT와 E는 직접 검수가 필요하다.
- 텍톤이 낸 피해 숫자에만 drawDamageLabel의 크기 상한과 머리 위 배치를 적용했다. 치명타 표기와 값, 우선순위, 수명은 유지한다. 두 표적의 CRIT · 26과 20이 구분되는지 본다.
- b312gStrike는 실제 끝점 기준으로 짧은 압력판과 양방향 배기, b312dPile은 압축 고리와 퍼지는 증기, 휘어진 전선을 그린다. b314TectonCrush는 순차 상승하는 b315PressPlate에 날, 금속 반사, 홈, 어두운 측면과 접지 그림자를 추가했다. b314TectonUlt는 지반 단면, 양쪽 수직 분출, 들리는 강판을 실제 반경 안에 그린다. 기존 접점·반동·복귀와 동작 감소 시 진동 억제를 유지한다.
- 타격 시점과 체감의 일치는 [직전 접점 검수](../instant/README.md)와 함께 본다. Q는 skill 호출 즉시 피해가 발생한다. 낮은 자세에서 바닥 간격 0.50px, 높은 조준에서 35.90px다. 높은 자세는 E1에서 실제 선딜과 피해 시점을 함께 검토할 문제로 남겨 두었다. 승인 전 전투 변경은 없다.

## 측정과 한계

[검증 기록 및 전달물 해시](results.json) · [클린 full](full.json) · [전투 48장면](scenarios.json) · [연속 틱](timeline.csv) · [텍톤 좌우 관절](joints35.json) · [흔들림](motion.json) · [다른 캐릭터와 적 시점 비교 해시](isolation.json)

- 클린 게임 full 27/27, B290 트라이곤 발목 17.60·무릎 8.80. 공개 B312 피해 206/206 동일. 텍톤 이동 위치·HP 차이 0, 투사체 0건. 직전 게임 대비 E·Q 좌우 48장면의 피해·자원·위치·재사용·엄폐·침묵·후속 입력·사망과 재생성·변질·초월 등 표본 일치. 취소 경로 전체는 미확인이다.
- 두 표적을 +70, +118에 고정했다. E·Q는 압축 3으로 시작한다. 시전 전 t−1, skill 직후 t0, 이후 1/120초 간격이다. 최초 피해는 평타 t23, 나머지 t0이다. 카메라 흔들림은 같은 위치를 비교하려고 고정했다. 네 공격 × 108시점과 5개 화면 조건 × 4개 공격 × 12시점, 총 672쌍의 기록값이 같다. HP·위치·자원·공격 타이머·양손 파지·해머 좌표·표시 큐 등을 비교했다. 영상은 실제 게임 렌더를 자른 무음 MP4로 전달했다. 1배속은 2틱마다 1장으로 60fps, 4배 슬로모션은 매 틱 1장으로 30fps이다. 구간 앞뒤에 잠시 정지 화면이 있다.
- 텍톤 양방향 이동·평타·SHIFT·E·Q에서 튐, 뒤집힘, 팔 누락, 파지 오차 0. 공통 관절과 보행 코드를 변경하지 않았다. 70인 140구성 튐 10·뒤집힘 6은 직전 89b7e701의 기록이다. 럽처·램파트·트라이곤의 SHIFT·E·Q 양방향 t7 캔버스 부분 18개가 이전판과 픽셀 단위로 같았다.
- vshake 평타/SHIFT/E/Q는 공개 0.54/0.23/0/0.13, 직전 0.56/0.23/0/0.14, 이번 0/0/0/0.07. 모두 공개 +0.15 이내다. 값 0은 해당 지표의 결과이며 육안상 완전한 정지를 뜻하지 않는다.
- DOM 입력 27개와 저장 7개 일치, 새 설치 오프라인 및 서비스워커 통과. 기존 설치 업그레이드 미확인. 로컬 HTTP 200으로 단일 HTML 두 화면과 25파일판 PC에서 게임 배지·타이틀 복귀·연습 진입을 확인했다. 두 터치 화면에서 이동+E와 Q 탭을 확인했다. 검수 패키지의 온라인·PWA·서비스워커는 대상에서 제외했다. file:// 직접 열기는 환경에 따라 제한된다.
- 저품질·동작 감소 360×840에서 텍톤만 네 공격 합계 192회 render()를 순서 교차로 빌드별 6회 측정했다. 평균 5.20→5.00ms, 회차별 p95 중앙값 2.10→2.60ms. 긴 프레임을 포함한 헤드리스 결과로 실기기 성능은 판단하지 않는다. 게임 커밋 push Actions 실행 0건. 원격 CI, 실제 Fold7, 청취, 장시간 플레이는 미확인이다.

## 재현

저장소 루트에서 도구 3ba91885 이후 버전을 사용한다. OLD는 89b7e701 체크아웃 절대 경로이고 OUT은 새 출력 폴더다. 이전판 캡처는 같은 명령에서 현재 경로를 OLD로, after 태그를 before로 바꾼다. pickle은 직접 생성한 파일만 연다.

~~~sh
mkdir -p "$OUT"
python3 breach/tools/cfx/tecton_check.py --reference "$OLD" --out "$OUT/scenes.json"
python3 breach/tools/cfx/tecton_isolation.py --reference "$OLD" --out "$OUT/isolation"
python3 breach/tools/cfx/capture_frames.py "$PWD" afterMovie normal "$(seq -s, -1 106)" -1,0,1,2 --timeline --movie --out "$OUT"
capture_tecton_canvas() {
  VW="$1" VH="$2" DPR="$3" TOUCH="$4" python3 breach/tools/cfx/capture_frames.py "$PWD" "after$5" "$6" -1,0,3,7,12,16,24,28,32,42,60,96 -1,0,1,2 --timeline --native --out "$OUT"
}
capture_tecton_canvas 1280 800 1 0 PC normal
capture_tecton_canvas 915 412 2.625 1 Cover normal
capture_tecton_canvas 840 760 2 1 Inner normal
capture_tecton_canvas 915 412 2.625 1 Low low
capture_tecton_canvas 840 760 2 1 Density density
python3 breach/tools/cfx/stage_candidate.py --out "$OUT/play" --standalone "$OUT/index.html" --label 'C-FX 텍톤'
~~~
