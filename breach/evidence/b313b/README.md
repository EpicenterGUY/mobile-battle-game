# B313 2차 · 위버, 블룸, 미라지 Q

1차 `0f689437`(문서 포함 `9dd0fcf7`)와 2차 `3d5e37b9e495e57d051ca0d6fc5bfd40ea633bf5`의 실제 Chromium 비교다. 코드와 인수인계를 분리했다. 각 쌍의 first가 1차, second가 2차다. t는 120Hz 입력 기준 틱이다.

| 조건 | 기본 배치 | 추가 3명 밀집 |
| --- | --- | --- |
| PC 1280×800 일반 | [전후](1280-solo.jpg) | [전후](1280-crowd.jpg) |
| 커버 360×840 저품질 | [전후](360-solo.jpg) | [전후](360-crowd.jpg) |
| 내부 656×728 저품질 | [전후](656-solo.jpg) | [전후](656-crowd.jpg) |

각 표는 세 영웅의 좌우와 양 팀 시점을 담았다. 밀집 조건은 실제 전투 엔진에서 시전자 전방 44·97·184px에 아군 1명과 적군 2명을 추가했다. 이미지와 같은 이름의 JSON은 기준 대상의 HP 감소량을 기록한다. 72쌍에서 모두 같았다. 고정 배치 비교로 사람 대전의 가독성까지 보장할 수 없다.

- 위버는 설치 때 양끝에서 모이는 화살촉 모양의 북이 실제 명중 신호를 받으면 반전한다. 두 가닥이 벌어졌다 팽팽해지고 꼬리가 진행 방향을 표시한다. 기존 차단·폭 16·팀 경계는 유지했다. 커버에서 상단 대각선의 방향이 잘 보인다. 가로선은 피해 숫자가 겹치면 여전히 일부 가린다.
- 블룸은 바깥 꽃잎의 전개를 늦추고 잎맥이 팽창을 따라가게 했다. 일반 Q의 겹친 원호 대신 지면을 따라 뻗는 뿌리로 0.26초 개화와 0.6초 회복 사이를 이었다. t35~71의 새싹 위치에서 회복 가지가 솟는다. 이동 시 지면을 다시 계산한다. 기존 씨앗 전달 경로는 보존했다.
- 미라지는 분신의 판이 시차를 두고 열리며 각 면의 반사가 갈라진 뒤 따로 회전한다. 지면에 겹치는 분신은 짧은 한 면으로 줄였다. 중앙 인물과 조준 방향이 더 잘 보인다. 완전히 포개진 분신의 수를 식별하기는 여전히 어렵다.

[흔들림](motion.json) 수치 순서는 B312, 1차, 2차다. 기존 [1차 자료](../b313/shake.json)를 재사용했다. 12시전 모두 기준 대비 vshake +0.15 이내다. 위버 shape는 0.084에서 0.083으로 줄었으나 실제 이동 방향을 기준으로 판단했다. 블룸 0.163, 미라지 0.149다. 수치가 시각 승인 기준은 아니다.

저장소 루트에서 REF는 9dd0fcf7, PUBLIC은 5f67d39 체크아웃이다.

```bash
python breach/tests/browser_b313_crowd.py --reference "$REF" --out /tmp/crowd
python breach/tests/browser_b312_motion_survey.py --only 8,45,10 --every 2 --full --out /tmp/motion
python breach/tests/browser_b309_lens_compare.py --set b313 --damage --reference "$PUBLIC" --out /tmp/damage
python breach/tests/browser_contact_cues.py --reference "$PUBLIC" --out /tmp/contact.json
python breach/tests/browser_b308_dash_contact.py --survey --reference "$PUBLIC" --out /tmp/dash
python breach/tools/dev.py verify --profile full --out /tmp/full
```

피해·상태 206개 전 구간이 공개판 및 1차 기록과 일치했다. contact 568개·90개 Canvas 샘플과 12개 경로, dash 70명, full 27단계를 통과했다. 실제 Fold, 음향, 설치형 PWA 갱신과 장시간 실전은 미확인이다.
