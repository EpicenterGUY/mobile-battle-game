# 35 캘리버 · 열린 Q와 밀폐 Q 재검수

게임 `cfa4e47b` → `10d9ddb384e343340e61bd401b9bf48c5bdccdc2`. 이전판 독립 정지 화면 평가는 A 후보. 이번 제작 평가도 A 후보를 유지한다. 이번 독립 검수와 실전 재미 평가, 소유자 최종 승인은 대기 중이다.

## 같은 전투의 120 Hz 연속 렌더

왼쪽은 이전판, 오른쪽은 후보. 위에서 아래로 시간이 흐른다. [전체 발사 비교](launch.jpg)와 [전체 적중 비교](contact.jpg)는 평타, 정밀탄, 약실 순환, E, 열린 Q, 밀폐 Q 순서다.

**열린 Q** · 실제 산개 방향을 따라 총구 양쪽에 압력이 모였다가 바깥으로 풀린다. 총구의 초기 최대 틱간 이동은 수평 1280 좌우에서 1.592 → 2.468 게임 좌표 단위다. t0 발사점과 t31 이후 자세가 같은지 확인했다. 동작 감소 시에는 기존 반동을 유지한다.

![열린 Q 발사와 복귀](Q-sequence.jpg)

**밀폐 Q** · t11 적중과 두 갈래 시작점·방향·길이는 같다. 두 갈래 길이는 이 장면에서 각각 131.00과 94.15다. 심부부터 투명해지고 외곽과 판정 끝점이 남는다. 1280×800에서 두 분사를 그릴 때마다 중심의 좌우·상하 22 게임 좌표 구간 안에서 그리기 직전과 직후의 RGB 절대 차를 합산했다. t11~14 합계는 1,140,055 → 596,345로 약 48% 감소했다. [원자료](vent.json)는 주변 색 변화의 측정값이며 표적 신체가 가려진 비율은 알 수 없다.

![밀폐 Q 적중과 두 갈래](QC-sequence.jpg)

## 높은 조준과 약실

[이전 견착](aim-old.jpg)과 [수정 견착](aim-new.jpg)에서 좌우 약 76도 평타와 열린 Q를 비교한다. 매 틱 렌더한 85틱 중 9개 시점을 뽑았다. t0 총구와 t84 복귀가 양쪽 모두 기준판과 일치한다. 개머리판의 기준점과 어깨 기준점 거리는 열린 Q의 표본 최대 13.60 → 14.14, t36은 양쪽 9.77이다. 실제 외곽 사이의 간격과는 다르다. 높은 각도에서 총구와 이름·체력 표시가 짧게 겹치며, 반동 정점의 밀착감은 추가 육안 검수가 필요하다.

![좌우 높은 조준](aim-new.jpg)

[이전 표시](meter-old.png)와 [새 표시](meter-new.png). 실제 정밀탄 적중과 SHIFT 재입력 후 위치를 고정하고 경과 시간과 압력만 조합했다. 위부터 폭 360, 915, 840이다. 민트색 잠금 및 시간 막대와 황동색 압력 0~3칸을 구별한다. [HUD 측정](aim-meter.json)에서 밀폐 7s, 5s, 3s, 0.3s, 개방과 압력 숫자가 세 화면 모두 상태 영역 안에 들어왔다. 다른 경고가 밀집하는 경우와 실기기 가독성은 추가 확인 대상이다.

![밀폐 시간과 압력](meter-new.png)

## 원본 해상도 비교

각 파일에서 위는 이전판, 아래는 수정판이다. 화면 크기는 CSS 기준이다. PC와 접힘·펼침은 같은 입력의 실제 게임 캔버스다. 저품질에는 동작 감소도 적용했다.

|화면|평타|정밀탄|SHIFT 재입력|E|열린 Q|밀폐 Q|
|---|---|---|---|---|---|---|
|1280×800|[B](pc-B.jpg)|[S](pc-S.jpg)|[SC](pc-SC.jpg)|[E](pc-E.jpg)|[Q](pc-Q.jpg)|[QC](pc-QC.jpg)|
|접힘 915×412|[B](cover-B.jpg)|[S](cover-S.jpg)|[SC](cover-SC.jpg)|[E](cover-E.jpg)|[Q](cover-Q.jpg)|[QC](cover-QC.jpg)|
|펼침 840×760|[B](inner-B.jpg)|[S](inner-S.jpg)|[SC](inner-SC.jpg)|[E](inner-E.jpg)|[Q](inner-Q.jpg)|[QC](inner-QC.jpg)|
|접힘 저품질|[B](low-B.jpg)|[S](low-S.jpg)|[SC](low-SC.jpg)|[E](low-E.jpg)|[Q](low-Q.jpg)|[QC](low-QC.jpg)|

## 비공개 연습과 검증

[접힘 타이틀](title-915.png) · [펼침 타이틀](title-840.png) · [폭 360](title-360.png) · [접힘 전투](play-915.png) · [펼침 전투](play-840.png)

- 비공개 스테이징에서만 캘리버 즉시 연습과 이전 대상 텍톤 선택을 제공한다. 일반 게임 시작은 그대로다. 기존 설정을 읽고 변경은 메모리에만 둔다. 검증한 파일 25개와 배포 아카이브가 일치한다. 서비스워커와 서버 대전은 후보 검증 범위에서 제외했다.
- Chromium에서 915×412, 840×760, 360×840, 1280×800과 915×412 단일 HTML의 일반 진입, 로비·타이틀 복귀, 두 영웅의 즉시 연습을 확인했다. Storage.setItem 호출 0. 모사한 양쪽 Fold 화면에서 이동과 E 동시 입력 후 Q를 탭했다. 펼침 이동 표본에서는 엄폐 차단이 기록돼 발사광이 없었고 정지 상태 추가 검사에서는 E와 열린 Q 세 발이 발사·적중했다. 로그인한 실기기 플레이, 청취, 장시간 부하는 미확인이다.
- [클린 full 27/27](full.json)과 B290 통과. [검증 집계](results.json)에 공개 B312 대비 피해 206/206 일치, 직전판 대비 좌우 88건 8,424틱 동일, 총구 78건 위치 오차 0, 충돌·약실·음향 이벤트 30건 동일, 이동 사격 5/5 동일을 기록했다. [FX 흔들림](motion-survey-1280-full-35.json)은 네 공격 모두 0이다.
- [70인 좌우 관절](late20-1280.json) 140구성에서 튐 10, 뒤집힘 6, 오류·팔 누락 0. 캘리버는 튐·뒤집힘·파지 오차 0이다. [텍톤 E·Q 48건](tecton.json)과 [타 캐릭터 24장](isolation.json)이 일치했다. 기존 잔여 결함은 C-RETURN에 보존한다.
- 정지 화면용 B313 검사를 그대로 드문 시점의 복귀 측정에 쓰면 전환 시계가 멈춘다. 영상과 높은 조준 검사는 매 틱 전환 시계를 진행한다. 정지 이미지 비교는 기존 B313 조건을 유지했다.

저장소 루트에서 `OLD`는 cfa4e47b 체크아웃, `OUT`은 새 출력 폴더로 지정한다.

```sh
python3 breach/tools/cfx/caliber_review.py --reference "$OLD" --out "$OUT"
python3 breach/tools/cfx/caliber_vent.py --reference "$OLD" --out "$OUT/vent.json"
python3 breach/tools/cfx/caliber_frames.py "$OLD" "$OUT/before" movie pc cover inner low
python3 breach/tools/cfx/caliber_frames.py . "$OUT/after" movie pc cover inner low
python3 breach/tools/cfx/stage_candidate.py --out "$OUT/play" --review caliber,tecton --label "C-FX 캘리버" --standalone "$OUT/index.html"
```
