# 38 글레이셔 · C-FX 04 · 1c994bde

제작 A 후보. 이전 게임 ca1850a9와 같은 조준·표적 거리 215, 120Hz 전투에서 캡처했다. 독립 평가와 실전 재미, 사용자 진행·최종 승인은 대기 중이다.

|기술|연속 프레임 · 왼쪽 이전 / 오른쪽 개선|접힘 915×412|펼침 840×760 · 적 시점|저품질 + 동작 감소|
|---|---|---|---|---|
|평타|[t1·10·18·24](B-sequence.jpg)|[t19](cover-B.jpg)|[t19](inner-B.jpg)|[t19](low-B.jpg)|
|SHIFT|[t5·16·24·36](S-sequence.jpg)|[t25](cover-S.jpg)|[t25](inner-S.jpg)|[t25](low-S.jpg)|
|E|[t0·6·13·24](E-sequence.jpg)|[t13](cover-E.jpg)|[t13](inner-E.jpg)|[t13](low-E.jpg)|
|Q|[t30·90·150·160](Q-sequence.jpg)|[t160](cover-Q.jpg)|[t160](inner-Q.jpg)|[t160](low-Q.jpg)|

모바일은 위가 이전, 아래가 개선 후 전체 캔버스다. 연속 프레임은 1280×800 DPR 2 화면의 880×720 영역이다. 별도 무음 영상은 위아래 비교로 정상 60fps와 4배 슬로모션 30fps를 제공한다. 기술 사이에 약 0.48초씩 마지막 프레임을 유지한다. 평타·SHIFT·E는 6636f2fd에서 캡처했다. 이후 게임 코드 변경은 Q 파편 조건에 한정돼 Q만 최종 게임에서 다시 캡처했다.

### 육안 검수 포인트

- 평타는 지팡이에서 응축한 가느다란 빙정, SHIFT는 껍질이 갈라지며 바깥으로 뻗는 서리로 구분했다. 발사와 직격에서 이중 회전을 제거했다. [6방향 × 2종](bonus.json)의 최대 각도 오차가 π에서 0으로 줄었다.
- E는 이미 느려진 표적에 두 충전을 갖고 시전했다. 솟아오르는 결정의 단면과 내부 균열이 순차적으로 무너진다. t0 적중과 냉각 소모 표시가 맞는지, 적 몸통·무기가 보이는지 확인한다.
- Q는 낮고 넓은 빙판에서 좁은 두 결정벽으로 수축한다. 현재 경계와 다음 단계 예고를 따로 읽고, 적군 파선과 아군 실선을 비교한다. 결정 사이 틈은 장식으로 실제 안전지대가 아니다. 둔화와 무장 해제는 이동 불가를 뜻하지 않는다. 저품질에서는 굴절과 겹면을 줄인다.
- [좁은 화면의 접점](contact-360.jpg) · [Q 추가 조건](more-Q-360.jpg) · [E 난전](EM-360.jpg) · [Q 난전](QM-360.jpg) · [접힘 타이틀](title-915.png) · [펼침 연습](play-840.png)

### Q 3타 효과 분리

[b66h2bImpact 독립 조건 검사](bonus.json)는 기존 추가 피해 조건과 실제 HP 감소가 함께 있을 때만 3타 좌우 파편을 허용한다. 보호막 전량 흡수 때도 파편을 내던 조건을 폐기했다. 기존 FX 슬롯 수를 유지하며 무장 해제 표시는 적용에 성공했을 때만 별도로 그린다. 피해값은 이 검사 표적의 보정 후 수치다.

|조건|HP 감소|좌우 파편|무장 해제 표시|
|---|---:|---:|---:|
|둔화 없음|14.3022|0|0|
|둔화 중|21.4533|1|1|
|재적용 잠금|21.4533|1|0|
|바리온 방패 전량 흡수|0|0|1|
|보호 상태|0|0|0|
|둔화 중 2타|11.4418|0|1|
|둔화 중 초월 4타|10.0115|0|1|

### 회귀와 한계

- [필수 full](full.json) 27/27. [측정 요약](results.json) 공개 B312 5f67d39c 대비 피해 206/206 일치. B290 트라이곤 단독 통과. 이전 동시 실행 발 간격 실패의 원인은 미확정이다.
- [360](report-360.json) · [656](report-656.json) · [1280](report-1280.json) 양방향 72조건 14,524틱에서 ca1850a9와 전투 기록·상태·위치·연계 일치. 3,108 프레임 쌍에서 측정한 숫자 4,700건 유지, 검출한 숫자 간 겹침 0. 그림의 모든 가림을 검사하는 지표는 아니다.
- 영상 조건의 평타 t18, SHIFT t16, E t0, Q t30/90/150. 저품질 표본은 평타 t19, SHIFT t17로 양 버전 동일. Q 반경 160→115→75, 초월 추가 t204 반경 75. 무장 해제는 일반 표적 t90, 사전 둔화 t30. 경계 표적 4개 피격 수 2/2/1/0.
- FX vshake 기본 4틱 간격은 공개판과 최종 모두 평타·SHIFT·E·Q 0. 2틱 간격도 대조했으며 E만 0→0.13으로 허용 증가 0.15 이내다. results의 pub·pub60은 공개판, finalgate·final60은 최종, gate·fine60은 수정 중 표본이다.
- Q 조건 보강 전 보조 검사도 보존했다. [피격](impact.jpg) 및 [기록](impact.json)에서 양방향 피격 후 SHIFT·Q 유지, 사망 후 Q 후속타 없음. [다른 8인](isolation.json) 좌우 SHIFT·E·Q 48쌍 캡처 해시 일치. 이동 사격 글레이셔·캘리버 각 5발 위치·속도 차이 0, 텍톤·리퍼는 투사체가 없어 위치와 HP만 대조했다.
- 소유자 전용 Sites v5와 동일한 런타임 25개 파일을 ZIP과 바이트 대조했다. 로컬 Chromium에서 4인 즉시 연습 20회, SHA 배지, 접힘·펼침 이동과 E 동시 터치 뒤 Q 3타, 저장 쓰기 0을 확인했다. 소유자 로그인 후 원격 전투, 실제 Fold7, 청취, 장시간 플레이는 미확인이다.

### 재현

저장소 루트에서 REF는 ca1850a9 체크아웃, PUB은 공개 B312 체크아웃이다. 비교용 원본 JSON과 캡처는 별도 임시 경로에 생성한다.

```sh
python3 breach/tools/dev.py verify --profile full --out /tmp/breach-full
python3 breach/tests/browser_b290.py --hero trigon --screenshots /tmp/glacier-b290
python3 breach/tests/browser_b309_lens_compare.py --set b313 --damage --reference "$PUB" --out /tmp/glacier-damage
python3 breach/tests/browser_b313_glacier.py --root "$REF" --out /tmp/glacier-before
python3 breach/tests/browser_b313_glacier.py --reference /tmp/glacier-before --out /tmp/glacier-after
python3 breach/tools/cfx/glacier_contact.py --reference "$REF" --out /tmp/glacier-contact.json
python3 breach/tests/browser_b312_motion_survey.py --only 38 --full --every 4 --out /tmp/glacier-gate
python3 breach/tools/cfx/glacier_frames.py . /tmp/glacier-film movie cover inner low
python3 breach/tools/cfx/stage_candidate.py --out /tmp/glacier-review/play --standalone /tmp/glacier-review/index.html --review glacier,reaper,caliber,tecton --label 'C-FX 글레이셔'
```
