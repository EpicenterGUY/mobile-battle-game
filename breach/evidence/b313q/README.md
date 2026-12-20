# B313q 리코셰 29·모노리스 60 · FX·모션 국소 보완 (2026-12-16)

기준 후보 `ccfd37d0` (게임 `d868c6f6`) → 이 커밋. 공개 B312 main `5f67d39c` 유지. **판정·피해·자원·공격 주기·탄도는 바꾸지 않았다.** 그림 함수와 시각 전용 큐 필드만 수정했다. 전투 설계 B는 그대로이며 [종합 리워크 대기열](../../COMBAT_IDENTITY.md)에 등록했다. 이번 보완만으로 두 인물을 S로 처리하지 않는다.

## 바꾼 것

| 인물 | 문제 (b313n·b313p 기록) | 보완 | 위치 |
|---|---|---|---|
| 리코셰 | 근거리 E·Q가 발사 직후와 벽 접촉에서 같은 3점 배치 | Q 발사에 반사판 관문(육각 판)이 열리는 1박, 총구에 가로막대가 닫히는 2박을 둔다. Q 벽 접촉은 부채꼴 대신 벽면 각인 막대와 고정 쐐기 두 박자로 그린다. E는 그대로다. | `b250Art`, `b313RicoRifle`, `tenthBounce` 큐 art에 `k` 추가 |
| 리코셰 | 같은 편 리코셰 탄과 자기 탄이 같은 청색 | 자기 탄에는 꼬리 흰 깃, 같은 편 다른 리코셰 탄에는 속 빈 머리. 색이 아니라 실루엣으로 구분한다. 적 탄은 그대로다. | `b250Shot` |
| 모노리스 | 수직 교차(Q 반전) 때 방아쇠팔이 길이 ~4/12로 접혀 정면의 총 뒤로 사라짐 | 좌우가 튀지 않도록 깊이 투영은 유지하고, 교차 구간에만 팔꿈치 끝 원판(소매 단면)과 팔 색 테두리를 그린다. | `b144GunLimb` hero 59 |
| 모노리스 | 여러 명의 동시 사격에서 탄 귀속이 모호 | 리코셰와 같은 규칙. 자기 탄은 꼬리 흰 깃, 같은 편 탄은 속 빈 구동 띠, 적 탄은 적색으로 채운 띠. | `b313MassRound` (b293-fx.js) |
| 모노리스 | 벽 관통 뒤 몸 적중이 벽 파쇄와 같은 밝은 중심 | 벽을 거친 탄(기존 `seen`의 `w` 키)의 몸 적중은 밝은 중심과 레일 갈라짐 띠를 빼고 어두운 탄체 압축, 벽 돌가루, 지연 압축 호로 그린다. 피해 0.8배를 반영한 약하고 무거운 두 번째 박자다. | `drawB293Monolith`, 몸 적중 큐 art에 `after` 추가 |

- 시도 후 되돌린 것: ① Q 큐 수명을 늘려 두 박자를 주는 안. 피해 숫자 세로 칸이 `fx.slice(-32)` 구성에 의존해 QM t28의 숫자 표시가 10→7로 바뀌었다. 공용 배치(70인 영향)를 건드리지 않으려고 2박을 총기 렌더로 옮겼다. ② 모노리스 팔꿈치를 교차 때 아래로 내리는 안. 상완은 3.7→6.1로 늘었지만 전완이 3.1→1.1로 접혀 폐기했다.

## 검증 (로컬 Chromium 158 헤드리스, Linux 컨테이너)

| 항목 | 결과 |
|---|---|
| 리코셰 전후 `browser_b313_ricochet.py --root <ccfd37d> → --reference` | 144쌍 상태·투사체·피해·자원·쿨 동일, 피해 숫자 표시 수 동일·겹침 0, 총구·양손 접점 오차 <0.001 |
| 모노리스 전후 `browser_b313_monolith.py --root <ccfd37d> → --reference` | 108쌍 통과 (Z는 의도된 실패 사례로 기준과 동일) |
| 모노리스 독립 검수 스크립트 `browser_b313_monolith_review.py --reference` | 통과, 파지 오차 <1e-14 |
| 흔들림 게이트 `browser_b312_motion_survey.py --only 29,60 --every 2 --full` | vshake 전부 0 (공개 B312도 0) → 통과. [공개](vshake-public-b312.txt) · [후보](vshake-candidate.txt) |
| 필수 `dev.py verify --profile full` | 27/27 (커밋 전 작업 트리, 커밋 후 재실행 결과는 재개 카드에 기록) |

- 측정 메모: 모노리스 E 표시 프레임 12→0, Q 17→3은 이번 수정 전 후보(`ccfd37d`)에서도 같다([기록](vshake-monolith-precandidate.txt)). 기존 B313 후보에서 E·Q 그림이 시전 FX 층에서 거치 장비 렌더로 옮겨진 결과로 보인다. 이번 변경과 무관하다.

## 화면 판독 (독립 검수)

- [리코셰 근거리 E·Q·초월 Q](rico-eq-close.jpg) (커버 360, 3배): Q는 t3~t11 관문이 열렸다 닫히고, t14 벽 접촉에서 세로 각인이 찍힌다. E는 짧은 탄체와 자기 탄 깃만 보인다. 발사·접촉 순간의 형태 구분이 생겼다.
- [리코셰 4인 교차 전후](rico-team-before-after.jpg): 위가 전, 아래가 후다. 같은 편 리코셰 탄은 속 빈 머리, 자기 탄은 흰 깃이다. 16발이 한 점에 겹치는 t7~t11 중심부는 여전히 판독이 어렵다(한계).
- [모노리스 수직 교차](mono-vertical-crossing.jpg) (PC 1280, 위가 전·아래가 후): 가슴 앞 소매 단면 원판으로 팔의 존재가 읽힌다. 커버 원배율에서는 작다.
- [모노리스 4인 동시 사격](mono-team-attribution.jpg) (커버 360, 3배): 적 탄의 적색 띠와 자기 탄의 흰 깃이 보인다. 총구 화염이 겹치는 순간에는 가려진다(한계).
- [모노리스 관통 후 두 번째 충격](mono-pierce-second-beat.jpg) (PC, 3배, 위가 전·아래가 후): 밝은 별 모양 파쇄가 어두운 압축과 압축 호로 바뀌어 벽 관통의 밝은 파쇄와 다른 박자로 읽힌다.

## 등급 (분리 기록)

| 인물 | 제작 측 | 독립 FX | 전투 설계 | 실기기·음향·장기전 | 최종 승인 |
|---|---|---|---|---|---|
| 리코셰 | S 후보 | A+ (보류 사유 2건 보완, 밀집 중심부 한계) | B → 리워크 대기열 | 미확인 | 대기 |
| 모노리스 | S 후보 | A+ (보완 3건, 커버 원배율 크기 한계) | B → 리워크 대기열 | 미확인 | 대기 |

같은 세션이 보완하고 검수했으므로, 이번 판독은 엄밀한 의미의 독립 검수가 아니다. 다음 다른 세션이나 소유자 확인에서 다시 본다.

## 재현

```sh
git worktree add --detach /tmp/c0 ccfd37d
python breach/tests/browser_b313_ricochet.py --root /tmp/c0 --out /tmp/r0
python breach/tests/browser_b313_ricochet.py --out /tmp/r1 --reference /tmp/r0
cd breach && python tests/browser_b313_monolith.py --root /tmp/c0 --out /tmp/mo0 && python tests/browser_b313_monolith.py --reference /tmp/mo0 --out /tmp/mo1
python tests/browser_b313_monolith_review.py --root /tmp/c0 --out /tmp/m0 && python tests/browser_b313_monolith_review.py --out /tmp/m1 --reference /tmp/m0
python -I evidence/b313q/zoom.py /tmp/r1 eq.jpg 120,60,294,140 3 14 6 360-E-1 360-Q-1 360-QT-1
```
