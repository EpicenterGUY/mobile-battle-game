# B313 리코셰 29 · 독립 검수 (2026-12-16)

대상 후보 게임 `d868c6f6` (브랜치 HEAD `22d47e90`, 문서만 추가된 상태) · 기준 게임 `da9a58a3` · 공개 B312 main `5f67d39c`.
검수자는 제작 측(b313o)과 별개 세션이며, 제작 측 증거 그림을 재사용하지 않고 같은 스크립트를 다시 실행해 나온 원본 프레임으로 판독했다. **코드·판정·수치 변경 없음.**

## 결론

- **독립 FX A+ · S 보류.** 차단 결함(관절·파지·보행·판정 오류, 자원 악용, 입력 교착)은 찾지 못했다.
- S 보류 사유 두 가지는 제작 측 기록과 같은 결론이며, 이번에 원본 프레임으로 다시 확인했다.
  1. **근거리 E와 Q:** 비행 중에는 구분된다. E는 짧은 물방울형 탄체 3개, Q는 사수에서 이어지는 긴 예광선 3줄과 발밑 원형 표시, 더 큰 화염이다. 하지만 발사 직후(t0~t3)와 벽 접촉(t11~t14)에서는 둘 다 같은 3점 확산 배치라 거의 같아 보인다. 초월 Q(5발)는 분명히 다르다. [근거리 비교](eq-close.jpg) (커버 360, 3배 확대)
  2. **나와 같은 편 동료:** 적과 아군은 청색·적색으로 분명히 갈린다. 하지만 나와 같은 편 리코셰의 탄은 둘 다 청색이라, 같은 방향으로 겹친 t7 교차 구간에서는 어느 탄이 내 것인지 구분하기 어렵다. t14 이후에는 탄도별로 분리된다. [4인 16발](team-overlap.jpg)
- 모션: 양손 파지(앞손 총열 아래, 뒷손 손잡이), 후진 교대 보행, 장전 시 총구를 들었다가 복귀, 공중 착지에서 과신장·역관절 프레임을 찾지 못했다. [전후진·공중·장전](motion.jpg) (PC 1280, 3배)
- 전투 설계 B는 별도 평가이며 이번 검수로 바꾸지 않는다. 실기기·음향·장기전·사용자 최종 승인은 미확인이다.

## 실행 검증 (이 세션, 로컬 Chromium 158 · Playwright 헤드리스, Linux 컨테이너)

| 항목 | 명령 | 결과 |
|---|---|---|
| 필수 회귀 | `python breach/tools/dev.py verify --profile full` | 27/27 통과, HEAD 22d47e90, dirty false · [요약](full-summary.json) |
| 표준 | `python breach/tests/check_hero_standard.py` | 70 ID, 350 렌더 표본, 2,240 급반전 프레임, 210/210 액션, 오류 0 · [기록](standard.txt) |
| 리코셰 전후 | `browser_b313_ricochet.py --root <da9a58a3> → --reference` | 144쌍 13,392틱, 상태·투사체·피해·자원·쿨 동일 단언 통과, 총구·양손 접점 단언(<0.001) 통과 |
| 재현성 | 이번 실행 다이제스트 대 b313o `report.json` | 144/144 일치 · [기록](reproduction.json) |
| 흔들림 게이트 | `browser_b312_motion_survey.py --only 29 --every 2 --full` (공개 B312·후보 각각, `--root`는 저장소 최상위) | vshake 평타·S·E·Q 모두 0 → 0, 게이트(+0.15) 통과. 레이어 shake 평타 2.26→1.14, S 1.03→0.52, Q 1.07→0.71. Q 표시 프레임 17→10(반사 잔광 축소와 일치) · [공개](vshake-public-b312.txt) · [후보](vshake-candidate.txt) |

- 실행 환경 메모: 테스트 스크립트가 `/usr/bin/chromium`을 고정 경로로 쓴다. 이 컨테이너에서는 설치된 Chrome for Testing 158을 그 경로에 심볼릭 링크로 연결했다. 저장소는 바꾸지 않았다.
- GitHub Actions: 게임 SHA의 마지막 실행 49254440681(출시 준비)·49254446551(후반 12인) 성공. 이 세션에서는 새로 실행하지 않았다(문서·증거만 추가).

## 재현

```sh
git worktree add --detach /tmp/ricobase da9a58a3
python breach/tests/browser_b313_ricochet.py --root /tmp/ricobase --out /tmp/ricobefore
python breach/tests/browser_b313_ricochet.py --out /tmp/ricoafter --reference /tmp/ricobefore
python -I breach/evidence/b313p/zoom.py /tmp/ricoafter eq.jpg 120,60,294,140 3 14 6 360-E-1 360-Q-1 360-QT-1
python -I breach/evidence/b313p/zoom.py /tmp/ricoafter team.jpg 0,30,294,150 2 40 5 360-QM-1 360-QM--1
python -I breach/evidence/b313p/zoom.py /tmp/ricoafter motion.jpg 160,220,330,335 3 200 6 1280-BACK-1 1280-AIR-1 1280-R-1
```

## 보완 후보 (미착수 · 소유자 결정 필요 · FX 전용, 판정 불변 조건)

- Q 첫 3틱과 벽 접촉에만 Q 전용 형태를 하나 더하는 안. 예: 반사판 개방이나 접점 십자 각인. 같은 3점 배치라도 순간 판독이 가능해진다.
- 자기 탄에만 사수 쪽 짧은 꼬리 표식을 두는 안. 같은 편 겹침에서 내 탄을 구분할 수 있게 한다. 공용 팀 신호(`effects/team-cues`)를 바꾸면 70인 영향이므로 리코셰 국소 처리를 우선 검토한다.
