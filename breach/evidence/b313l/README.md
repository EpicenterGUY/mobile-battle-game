# B313 캘리버 35 · 1차 독립 검수 후 국소 보완

기준 [32f6e625720de962507b6d09e7e7f3bd2ec67856](../b313k/README.md) · 기준 인계 `93b5d2f5` · [보완 게임 7cc5477dfaaeb9fe10a7269e8ab655ae1adf1e59](https://github.com/EpicenterGUY/mobile-battle-game/commit/7cc5477dfaaeb9fe10a7269e8ab655ae1adf1e59) · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/7cc5477dfaaeb9fe10a7269e8ab655ae1adf1e59/breach/index.html). Cloud의 링크 요청은 HTTP 403이었다. 로컬 검증에는 해당 커밋의 게임 파일을 썼다.

[8인 독립 검수 원문 요약](../../B313_REVIEW_8.md) · 제작 측 FX S 후보 이력과 **독립 FX A**를 보존한다. 보완 후 독립 재평가, 실기기, 사용자 최종 승인은 대기다. 설계 B 부분 리워크 대기열과 전투 규칙은 그대로다. [유사 5인 비교](../b313k/README.md)의 전투 중복 중간, 시각 중복 중간을 유지한다.

## 확인 순서

1. [커버 원배율](native-360.png)에서 BEFORE와 AFTER의 같은 열을 비교한다. S 명중 후 압력 2→3, 재입력 직후부터 t44까지 밀폐 상태, Q 발사 뒤 0을 본다. 마지막 네 칸은 압력 표시 0~3을 각각 지정한 추가 표본이다. [원본 커버 전](canvas-360-0.png) · [후](canvas-360-1.png).
2. [약실 확대](chamber.jpg)에서 레버와 덮개가 같은 움직임을 따르고 두 손이 같은 지점에 남는지 확인한다. 이전에는 월드 좌표에 고정된 잠금판과 탄약, 재입력 그림이 겹쳤다. 이 출력을 총기 레이어의 슬라이드와 레버로 통합하고, 정적 장식과 이중으로 그려지던 재장전 레버를 정리했다. 압력은 본인 체력바 아래 세 칸으로, 밀폐는 양끝 탭으로 표시한다. 발밑의 짧은 금속 조각은 실제 보충 탄수다. 캘리버의 시전·변질 표시와 Q 팀 표식은 몸 뒤 낮은 위치로 옮겼다.
3. [탄체와 접촉 확대](rounds.png)에서 평타의 구리 피막과 짧은 파편, S의 은빛 단면과 얇은 절단, E의 열을 띤 골과 가로로 벌어지는 금속편을 본다. 공용 접점 표시가 탄체 중심을 덮어 접점 뒤쪽에 재질을 드러냈다. 원래의 총구 클리핑과 적아 표시를 쓴다. [접점 앞뒤](contact.jpg) · [극각](steep.jpg) · [변질·초월·피격](kit.jpg) · [혼전](crowd.jpg). 열린 Q의 탄수와 각도, 밀폐 Q의 명중점 분사·엄폐 절단을 유지했다.

## 원배율과 검증 범위

|Chromium|원배율 전후|전체 캔버스|얼굴과 양손 기록|평타·S·E·Q 전후|기록|
|---|---|---|---|---|---|
|PC 1280×800|[시전 순서](native-1280.png)|[전](canvas-1280-0.png) · [후](canvas-1280-1.png)|[우향](face-1280.json)|[비교](compare-1280.jpg)|[16쌍](report-1280.json)|
|Fold 커버 360×840|[시전 순서](native-360.png)|[전](canvas-360-0.png) · [후](canvas-360-1.png)|[우향](face-360.json)|[비교](compare-360.jpg)|[56쌍](report-360.json)|
|Fold 내부 656×728|[시전 순서](native-656.png)|[전](canvas-656-0.png) · [후](canvas-656-1.png)|[좌향](face-656.json)|[비교](compare-656.jpg)|[16쌍](report-656.json)|

- 원배율은 DPR 1의 실제 게임 Canvas에서 리사이즈 없이 잘랐다. 얼굴 중앙은 렌더 헤드 중심 기준 폭·높이 각각 PC 14px, 커버 6px, 내부 10px다. 시전자 소유의 followArt·castFX·evolutionArt·auxArt 호출 직전과 직후에 하나라도 픽셀이 바뀐 표본을 셌다. 세 화면 각각 14장 중 13→0장이다. 양손 그리기 좌표와 머리 위치도 전후 대조했다. 이 수치는 얼굴 전체나 다른 캐릭터가 만드는 가림을 측정하지 않는다.
- [전후 비교 집계](comparison.json). 120Hz 고정 스텝 88쌍, 8,424틱에 걸쳐 위치·체력·탄약·압력·쿨다운·투사체·명중·엄폐 기록이 동일하다. 4,310프레임 쌍 중 실제 관측된 3,960개 자세의 양손·총구·각도와 전체 충돌 큐 배열을 직접 대조했다. 화면 내 대표 발사 78건의 총구 오차 0.001px 미만, 접촉 120건의 틱과 좌표 일치. 중심탄이 없는 쌍발과 열린 초월은 대표 탄과 중앙 자세에 각차가 있다. 숫자 2,622회 유지, 표본 내 상자 교차 0.
- [기존 B306 조건 PC](1280-caliber.json) · [커버](360-caliber.json) · [내부](656-caliber.json). 초월 산개각과 분사, 벽·무적 차단, 압력·반동·빗나감, 재생 이벤트, 밀폐 만료와 새 생명을 포함한다. [밴티지 공용 회귀](vantage.json)는 커버 양방향 평타·S·E·Q다. [FX 이동](motion.json)은 관절 판정과 분리한다. [필수 회귀](full.json) · [B305 모로우 조사 유지](../b313j/b305.md).
- 잔여 확인은 작은 화면에서 세 칸과 양끝 탭을 동시에 읽는 속도, 완전 중첩 시 발밑 보충량과 시전자 귀속, 공용 접점 표시와 탄피막 구분, 실제 Fold의 성능·터치와 장시간 대전이다. 공용 판정선은 수정하지 않았다. 다른 7인의 재제작, 전신 관절 승인과 스킬 재설계는 이번 범위 밖이다.

## 회귀와 CI

게임 `7cc5477dfaaeb9fe10a7269e8ab655ae1adf1e59`의 깨끗한 작업 트리에서 필수 회귀 27/27이 통과했다. B306은 3화면 30쌍의 전후 결과가 일치했다. 밴티지는 커버 좌우 8쌍에서 프레임을 포함한 시나리오별 기록이 모두 동일했다. [파지와 복귀 확대](rig.jpg)에서 캘리버의 발사와 복귀를 함께 확인할 수 있다.

- [출시 준비 49208810755](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49208810755) 성공 15/15 · [실행 요약](run49208810755.json)
- [후반 12인 49208813485](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49208813485) 성공 9/10 · 통합 전환 검사 한 단계는 건너뛰었다. [실행 요약](run49208813485.json)

## 재현

최종 인계 브랜치에서 실행한다. 1차 기준 렌더는 같은 게임 파일과 같은 스크립트로 저장한 원본을 재사용했다. 아래에는 원본 생성 명령도 포함했다.

```sh
git worktree add --detach /tmp/b313k 93b5d2f5
cd breach
python tests/browser_b313_caliber.py --root /tmp/b313k --out /tmp/a2
python tests/browser_b313_caliber.py --reference /tmp/a2 --out /tmp/last35
python tests/compare_b313_caliber_review.py --reference /tmp/a2 --current /tmp/last35 --out /tmp/review35
python tests/browser_b313_caliber_visibility.py --reference /tmp/b313k --out /tmp/lastface
python tests/browser_b313_chamber.py --reference /tmp/b313k --out /tmp/last35/chamber.jpg
python tests/browser_b306.py --reference /tmp/b313k --out /tmp/last306
python tests/browser_b313_vantage.py --case B,S,E,Q --width 360 --root /tmp/b313k --out /tmp/va
python tests/browser_b313_vantage.py --case B,S,E,Q --width 360 --reference /tmp/va --out /tmp/last13
python tests/browser_b312_motion_survey.py --only 35 --every 2 --full --out /tmp/lastmotion
python tools/dev.py verify --profile full --out /tmp/lastreg
```
