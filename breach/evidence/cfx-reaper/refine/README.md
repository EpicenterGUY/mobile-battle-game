# 19 리퍼 · 낫의 연결과 월식 재검수

독립 이미지 6종 검수에서 A 후보로 평가된 게임 `a1f8058a828745fd72d912f95ca0ab0af016c7ee`와 재검수 후보 `ca1850a99e8c7dbf7112e9951073587fb2f72c7b`를 비교한다. 제작 A 후보 유지. 새 후보의 독립 육안·전투 재미 평가 및 진행·최종 승인 대기.

## 화면 읽는 법

연속 프레임은 왼쪽 기존판, 오른쪽 후보 순서다. 모바일은 위쪽 기존판, 아래쪽 후보다. 표의 링크로 전체 해상도 이미지를 연다. 전투 시계는 초당 120틱이다.

|공격|시간 순서|접힘 915×412|펼침 840×760 · 적군|접힘 저품질·동작 감소|
|---|---|---|---|---|
|평타|[t13·18·24·79](B-sequence.jpg)|[t18](cover-B.jpg)|[t18](inner-B.jpg)|[t18](low-B.jpg)|
|SHIFT|[t0·7·17·22](S-sequence.jpg)|[t7](cover-S.jpg)|[t7](inner-S.jpg)|[t7](low-S.jpg)|
|E|[t0·6·12·23](E-sequence.jpg)|[t6](cover-E.jpg)|[t6](inner-E.jpg)|[t6](low-E.jpg)|
|월식|[t21·62·103·111](Q-sequence.jpg)|[t103](cover-Q.jpg)|[t103](inner-Q.jpg)|[t103](low-Q.jpg)|

평타는 낫 끝에서 좁고 짧은 베기가 이어진다. SHIFT는 갈고리와 회수선이 남는다. E는 두 면이 갈라져 먼저 사라지고 상승하는 날이 뒤따른다. 낫 자체의 길이와 판정 섹터는 다르다. 표적 중심에 직접 무기가 닿는지와 무기 끝에서 참격이 시작되는지를 구별한다. 발밑 플랫폼 높이를 기준으로 장식이 감쇠하므로 플랫폼 끝과 단차에서는 실제 위험 경계를 우선해서 본다.

![평타 낫의 가속과 두 번째 타격](B-sequence.jpg)

월식의 첫 타격은 서로 반대편에서 파고드는 두 날, 두 번째 타격은 안쪽으로 당기는 네 갈고리, 마지막은 밝은 교차 절단과 어두운 절단면으로 구분한다. 각 타격 경계, 95 거리 점선과 예약된 마지막 타격의 예고는 유지했다. 작은 화면에서 여러 반경이 겹치는 t21과 t62를 확인한다.

![월식 세 단계와 회수](Q-sequence.jpg)

## 측정과 한계

- [필수 27/27](full.json) · [전투·B290·터치 결과](results.json) · [장식과 실제 위험 경계 분리 검사](hierarchy.json). 공개 B312 피해 206/206 일치. [기존 전투](../combat.json)와 동일한 고정 입력 기준으로 14조건 × 2방향 × 2시점 × 3너비 = 168건 11,412틱의 전투 상태 일치. 숫자 표본 3,456개, 숫자 간 겹침 0. 캐릭터나 무기와의 겹침은 육안 검수 대상이다.
- [접점](../contact.json) 72건, [공중·피격](../interrupt.json) 10건 및 [범위](../ranges.json)·[영혼·특수 조건](../conditions.json) 대조. [오른쪽](grip-1.jpg)과 [왼쪽](grip--1.jpg)에서 공중 평타·SHIFT·E, t10 피격 취소, t22 피격 순으로 읽는다. 1,100개 손 위치 표본 누락 0. 기준 런타임의 일부 실행 파일이 준비되기 전 첫 비교는 연습 진입 시간이 초과됐다. 파일을 갖추고 다시 통과했다.
- 측정용 915×412 캔버스에서 세 공격 × 좌우 × 수평·하향 × 아군·적군 × 3시점의 원호 반경·각도·색·선·투명도가 전후 같다. 캐릭터와 판정선을 제외한 독립 렌더에서 지면 28단위 아래부터 장식 알파 합계가 14,192,226 → 0. 고정 반경을 주입한 렌더 검사다. 실제 게임 사거리는 별도 범위 검사로 검증했다. CRIT · 44 표본의 외곽선 포함 환산 폭은 106.62 → 69.97 CSS px이다.
- 지면 감쇠 직후 첫 시안의 평타·E vshake는 0.60·0.32로 한도를 초과했다. 평타의 수직 이동을 제한하고 E의 절단면은 더 일찍, 상승하는 날은 더 늦게 소멸시켰다. 표준 표본과 60Hz 추가 표본 모두 평타·SHIFT·E·Q가 0. 공개 B312 허용폭 +0.15 유지.
- 텍톤 E·Q 48건과 기타 렌더 24쌍 동일. 이동 비교에서 캘리버 5발 위치·속도 일치. 리퍼와 텍톤은 투사체가 없어 위치·HP를 확인했다. 공통 관절 및 타 캐릭터 연출 변경 없음. 70인 관절 전수는 이번에 재측정하지 않았다.
- [접힘 타이틀](title-915.png) · [펼침 연습 전투](play-840.png). 로컬 브라우저 모사. 소유자 인증 후 원격 전투, 실제 Fold7, 장시간 플레이, 청취는 미확인이다.

## 재현

이전 게임과 새 게임의 저장소 루트를 PREV와 CUR로 지정한다. 새 게임의 도구로 두 런타임을 실행한다.

```sh
python3 breach/tools/cfx/reaper_hierarchy.py --reference "$PREV" --out /tmp/reaper-hierarchy.json
python3 breach/tools/cfx/reaper_frames.py "$PREV" /tmp/reaper-pre movie cover inner low
python3 breach/tools/cfx/reaper_frames.py "$CUR" /tmp/reaper-post movie cover inner low
python3 breach/tools/cfx/reaper_interrupt.py --reference "$PREV" --out /tmp/reaper-impact
python3 breach/tests/browser_b312_motion_survey.py --only 19 --full --out /tmp/reaper-gate
python3 breach/tools/dev.py verify --profile full --out /tmp/breach-full
```

### B290 별도 기록

수정 전 a1f8058a에서 기존 트라이곤 검사(`python3 breach/tests/browser_b290.py --hero trigon --screenshots <서로 다른 출력 경로>`)를 두 프로세스씩 세 번 실행했다. 세 번째 쌍의 두 번째 실행에서 공중·착지 발 간격 최솟값 0.8834로 기준 >4 실패를 재현했다. 같은 단언의 종전 실패값은 3.2614다. 후보에서는 다른 검사가 진행 중인 동안 세 쌍 6/6 통과, 별도 단독 1/1 통과. 부하와 프레임 타이밍을 동일하게 통제하지 않았다. 동시 실행 중 간헐적으로 실패하는 원인은 미확정이다. 트라이곤과 검사 단언 모두 변경하지 않았다.
