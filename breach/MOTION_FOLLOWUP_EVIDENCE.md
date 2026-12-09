# B306 모션 파일럿 실증 결과 — 캘리버

검사 코드 기준 dda9ee623334a79f8f7a85ba845a6df1136ced1d, [CI 48200925719](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48200925719), job 147952756976 success. Artifact motion-followup-pilot #16236116673 (28,408,179 bytes)의 ZIP을 내려받아 report와 전체 12개 trace의 이벤트/수치, 기본 공격 우향·장전 양방향의 선택 프레임 시트, 급반전/점프 우향 contact sheet를 직접 확인. 전체 연속 영상 판독이나 시각 승인 아님.

| 실제 실행 | 결과 |
|---|---|
| 이동 전환 | 8개 조건, 100개 캡처 프레임 |
| 공격·장전 | 4개 조건, 376개 프레임, 미확인 행동 0, 관측 geometry flags 0 |
| 기본 공격 좌우 | 탄 7→6, 적 HP 2000→1982.576 (양방향 동일) |
| 장전 좌우 | 탄 2→7, frame 42에 장전 완료 확인 |
| 점프 좌우 | tick 101 이륙, 215 착지 |
| 급반전 좌우 | tick 241 facing 변경, 246 속도 반전 |

## 다음 실제 품질 개선 후보
- 장전: frame 0/3/4/5/8/12/16/24/32/40/60/93 선택 프레임 양방향에서 총기 및 손 동작의 시각적 차이가 작다. 기능상 탄약 보충은 정상이나 레버액션 카빈 특유의 장전 과정, 손의 접점 변화, 조준 자세 복귀를 더 명확히 할 여지가 있다. 해당 모델의 실제 장전 방식과 기존 렌더 경로를 확인해 구현 후보를 결정. 재입력 SHIFT의 약실 동작과 혼동하지 않는다.
- 급반전: 우향 시작 tick 245–254에서 총구가 하향으로 크게 회전하고 지면 가까이 도달하는 실루엣. 회전 중 의도한 조준각인지, 시각 보간 때문인지 판정하려면 실제 각도·조준·손·총구 좌표와 발사 가능 시점을 함께 추적할 것. 현 자료만으로 실제 조준 오류나 관통을 확정하지 않는다.
- 점프: 우향 시작 tick 109/207에서 연구소 캔버스 상단에 머리가 잘리는 프레임이 보임. 캡처 구도 사각지대이며 게임 플레이의 카메라 결함으로 단정하지 않는다. 전체 점프 자연스러움을 확인할 때는 화면 여유 또는 실제 전투 카메라 캡처를 사용.
- 이동 전환 도구의 forward/retreat는 시작 이벤트만 관측했다. 현재 파일럿은 명시적 감속→완전 정지 및 정지 후 재출발을 검증하지 않았다.
- 공격 도구는 정지 평타·장전만 실제 실행. 이동 사격, 일반기·궁극기, 다른 대표 영웅, 실제 장비·변질·실기기, 직접 청취, 장기 팀전은 미실행. 42/48개는 계획 규모이지 완료 건수 아님.

## 통합 조건
PR #106은 초안 유지. B307 후보의 변경과 최신 main을 대조한 뒤 AI_RESUME의 다음 작업을 갱신하고, 위 관찰을 캐릭터 리워크에 사용. 이 파일은 CI 결과와 제한된 시각 판독을 보존할 뿐 런타임·수치·공개판을 수정하거나 모션/12항목 승인을 부여하지 않는다. 기존 검사 범위 및 품질 게이트 유지.
## 후속 후보 — 2026-12-09
- 장전 수정 `ee78cec`: [CI 48202774900](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48202774900) 성공. 캘리버 평타·장전 양방향의 실제 시뮬레이션 행과 큐가 B306과 동일, 장전 PNG 변경 확인, 기존 geometry flags 0. 시각 품질 승인 아님.
- 연구소 수정 `2fa6e910`, 검사 `065a125a`: [CI 48203491121](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48203491121) 성공. 연구소의 scripted turn만 기존 B180 이동 의도를 전달하고 점프 시 바닥 고정·85px 상단 실루엣 예산을 확보하도록 배율 변경. 모든 turn tick의 조준/회전 입력 일치와 jump tick의 12px 예산 통과. 실제 이미지의 잘림 없음 또는 전투 모션 개선으로 단정하지 않는다.
- 실제 전투 방향 전환 검사 `88e3b8f3`, CI 연결 `cfe949c4`: [CI 48204614467](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48204614467) 확인 시 실행 중. 캘리버 좌우 방향키 반전·고정 조준 후퇴·마우스 반전·반전 직후 단발의 8조건, 조건별 60프레임(480 예정), 17개 PNG(136 예정). 실제 tick 및 양의 render dt, 최종 렌더 rig에서 손·총구·각도 채집, 단발 탄약/피해 확인. 수치는 계획이며 결과 미확정. 마우스 회전의 자연스러움은 별도 시각 판정, 의도적 상하 조준을 금지하지 않는다.
- 다음: 신규 CI/실패 trace 확인, 장전·회전·점프 프레임 비교, 총기 대표군 확장, 최신 B307/main 대조. 공개판 및 Codex 작업분 미변경, PR #106 초안 유지.

## 실제 전투 반전 결과와 수평 마우스 후보
- [CI 48204614467](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48204614467), SHA `cfe949c4` 성공. 캘리버 8조건 480행·136 PNG. 좌우 결과 동일: 최대 렌더/aim 각도 오차 및 최저 tip 여유 각각 방향키 6.8755°/22.9274px, 후퇴 6.8755°/22.8206px, 마우스 반전 147.3414°/12.4233px, 반전 후 사격 9.0193°/22.9274px. 반전 후 적 HP 감소 17.424 양방향. 각도 오차에는 정상적인 무기 자세도 포함되며 화면 판독은 아직 하지 않았다.
- 후보 `57cb1283`: 비잠금/비장전 플레이어 총기군의 마우스 조준이 거의 수평인 반대편으로 불연속 변경될 때만 B180과 동일한 회전 이력 초기화 사용. 실제 조준/탄도/전투 수치 미변경. 연속 상하 조준 유지 의도; 로스터 전체 모션 승인이 아님.
- `78b61ef4`, `6857bdb3`: 기존 검사에 수평 마우스 각도 오차 <25° 및 조준/회전각 일치, 연속 상향 반원 조준의 단계 연속성 추가. 캘리버 10조건, 밴티지·크로노스 각 4조건, 합계 18조건 1080행·306 PNG 예정. 신규 실행 결과는 아직 미확정. 이전 통과 결과와 구별한다.
- 다음: 후보 CI 확인, 실패 원인 수정 또는 후보 철회, 실제 전후 이미지 판독, 실기기 입력/나머지 총기 회귀, B307 조정. 공개판/코덱스 브랜치 미변경.

## 수평 급반전 후보 CI 판정 및 전 총기군 비교 확장
- 검사 SHA `6857bdb3`, [후속 CI 48206525646](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48206525646) 및 [브라우저 검증 48206532821](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48206532821) success. Artifact 16238506596 (76,226,982 bytes) 등록. 로그에서 18조건/1080행/306 PNG와 각도·피해 확인. 캘리버 수평 마우스 반전 양방향 최대 각도 오차 147.3414°→6.8755°, tip 여유 12.4233→25.0736px. 밴티지/크로노스 수평 오차 5.7296°/6.8755°. 연속 상향 반원에서 밴티지·크로노스의 rig.angle 기준 최대 오차 180° 관측: 연속 turn 이력 검사 통과와 렌더 품질은 별도이며 해당 값의 실제 총기 축 의미와 화면 원인은 미확정. 전체 이미지 판독 미실행.
- 검사 확장 `8b055c3`: 실제 B147_EQUIPMENT gun 분류 전원을 대상으로 수평 반전/상향 반원 좌우의 수치와 전체 반원 구간 최대 오차 프레임/turn 이력 오차를 기록한다. 대표 시각 캡처의 반원 구간도 확대. CI 연결 `26a7fe6`: 동일 B306 기준과 후보 전 총기 비교, 누락/중복 커버리지 확인 및 25° 이상 또는 1° 초과 악화 후보를 별도 출력. 수치 전수는 캡처 없는 선별이며 실제 시각 승인이나 전체 무기군 검수 아님. 신규 CI 조회 시 실행 목록 없음; 결과 미확정. 기존 대표군 엄격 검사 유지.
- 다음: 전 총기 선별 실행 결과/실패 픽스처 확인, 높은 오차 사례의 실제 렌더 방향과 rig.angle 의미 대조 및 전후 캡처 판독, 실제 원인에 필요한 공용/개별 코드 수정. 감속·정지·재출발은 후속. PR #106 초안 유지, 공개판/코덱스 변경 없음.

## 공용 총기 수직 seam 회전 후보
- 최신 main B306 `9c10ba0` 유지. 기존 전수 상향 선별 [48208291226](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48208291226)은 이번 확인 시 실행 중.
- 원인 후보: b437rMix에서 좌우의 낮은 대기 총기 각을 최단 호로 혼합하면 상향 조준 seam에서도 하향 중앙각을 통과할 수 있다. 예: L=π−0.13, R=0.13, view=−π/2에서 최단 호 중앙은 +π/2. 실제 trace/이미지로 최종 원인 검증 필요. [런타임 후보 304d81b](https://github.com/EpicenterGUY/mobile-battle-game/commit/304d81bb0715ef03d8dc450354ecf73ea257bbdd)는 gun 분류에서 서로 반대편의 큰 각도 차이에 한해 의도한 view에 가까운 호를 선택한다. 짧은 각도 및 비총기 경로 유지; 손과 총구의 기존 rigid transform 유지. 전투 로직 변경 없음.
- [검사 cc30110](https://github.com/EpicenterGUY/mobile-battle-game/commit/cc30110c3ff3e595bd85588130d958058b1e4489): 실제 rig.point(0)→tip 축, rig.angle과 축 차이, 수직 프레임 오차, 상향/하향 반원 조준 추가. 대표 3인 후보의 수직 반대 반구 금지와 각도 함수 fixture를 검사한다. 기준판에서는 새 gate를 적용하지 않고 비교 수치를 수집한다. [CI 5f9c225 / 48208743538](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48208743538) 조회 시 queued. 신규 수정 효과 및 전수 결과 미확정.
- 다음: 신규 CI와 대표 수직 프레임 및 수치 확인. 전후 PNG 판독, 손·팔꿈치·레이어 자연스러움과 비대상 회귀, 저품질/모바일/실기기, 감속·정지·재출발 후속. 신규 후보는 PR #106 초안에만 기록; 공개판과 Codex 변경 없음.

## 전 총기군 선별 결과와 관절 검수 게이트
- [이전 전수 CI 48208291226](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48208291226) job 147977692854 success. 로그의 비교 요약: 총기 분류 23명, 92조건, 빌드당 5,520프레임(기준+후보 11,040), review_count 46, regression_candidates 0. 수평 급반전 후보의 비교 회귀 플래그 0이며 상향 반원에서 남은 높은 오차를 포함한 선별이다. 시각 승인 없음.
- [수직 seam 후보 CI 48208743538](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48208743538) job 147979233149: 실제 motion/attack/reload, B306 대비 캘리버 전투, 방향전환·반전 직후 명중 파일럿 단계 success. 전체 총기군 기준/후보 비교 단계 조회 시 in_progress. 최종 CI 및 전수 수치 미확정.
- 다음 관절 검수는 캘리버·밴티지·크로노스의 좌우 상하 반원, 수직 전후 seam 프레임을 우선 비교한다. 손과 무기 손잡이 접점, 양손 무기의 보조 손 접점, 어깨→팔꿈치→손목의 길이·굴곡 연속성, 총기 축과 발사 방향, 몸통/팔 레이어 순서를 각각 확인한다. 한손 무기의 반대팔은 별도 자연 자세를 판정하고 양손 파지를 강제하지 않는다. 정상적인 관절 가동과 반동을 오차로 오인하지 않도록 장전/공격/대기 상태를 분리한다. 전후 캡처를 실제 판독하기 전에는 자동 수치 통과만으로 자연스러움 승인을 하지 않는다.
- 이후 감속→완전 정지→재출발과 반전, 70인 비대상 회귀 및 최신 main/Codex 대조. 현재는 문서 갱신만 수행하며 추가 런타임 수정, 공개판 통합, 실기기 확인은 하지 않았다.

## 수직 후보 CI 완료 및 실제 관절 관측 확대
- [CI 48208743538](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48208743538) job 147979233149 success. 총기 분류 23명, 138조건, 각 빌드 8,280행(합계 16,560), 비교 회귀 후보 0, 최대 오차 25° 이상 review_count 92. 수평 peak 175.9893°→24.2277°, 25° 이상 44→0/46. 상향 수직 프레임 반대 반구(>=90°) 42→4/46. 잔여는 aegis 좌우 180°, switchback 좌우 98.5944° (frame 23). 하향 peak 81.4056° 동일. 상향 전체 구간 peak 180°도 남는다. PC 기본형 수치이며 시각 승인 없음.
- [관절 관측 코드 f1238c0](https://github.com/EpicenterGUY/mobile-battle-game/commit/f1238c0ac2a630d6d89777ceea03d97e0f173879): b162PaintArm 실제 어깨 인자와 B169_WRISTS에 기록된 팔꿈치/손을 결합한다. qa.poses의 linked grip 간격, 투영 위팔/아래팔 길이, 어깨 상대 팔꿈치 프레임 이동, 미관측/중복 역할을 보고한다. 그 외 렌더 경로와 실제 손목 회전/레이어는 미검증. 정상적인 투영·회전도 수치에 포함되므로 미학 합격 기준 아님.
- [잔여 2인 비교 CI 연결 d535568](https://github.com/EpicenterGUY/mobile-battle-game/commit/d5355680d3fa062248a35a364b92efe2a7127e8b): 이지스·스위치백 상하 반원 좌우 8조건/빌드당 480행 및 PNG를 기준/후보에서 수집한다. 신규 검사 실행 결과 및 화면 판독 미확정. 공개판/코덱스 미변경. 다음은 잔여 원인 경로 대조와 전후 프레임 실제 판독 후 해당 코드 수정, 감속·정지·재출발 순.

## 스위치백 전용 조준 후보와 이지스 원인 추적
- 소스 경로 확인: `drawActor`의 hero 39는 `b289LiveRig` → `b289RiflePose`로 공용 `b437rPose`를 우회한다. idle carry가 `readyPose<=.28`에서 수직 입력도 낮은 고정 rest 각으로 그리므로 상향 오차의 직접적인 원인 후보다. [22e7751](https://github.com/EpicenterGUY/mobile-battle-game/commit/22e775177742b49fd3d9866015283717edbc94de)에서 carry 전용으로 |sin(aim)| .30→.78 구간에 smooth easing을 적용해 실제 조준각으로 혼합한다. 기존 useAim=true의 발사/고정 사선, carry=false 시뮬레이션 총구, 무기 손 접점과 하체 코드는 변경하지 않았다. 전체 품질 및 하향 바닥·손 도달 가능성은 미검증.
- 이지스는 공용 rig와 `b184AegisRig` 방패 경로를 거친다. [5c019ac](https://github.com/EpicenterGUY/mobile-battle-game/commit/5c019ace170f857394c715cfa1ad51537269d4a3)에서 대표 이지스에 한해 실제 mix→render-in→shield→render-out 축/각도/회전 가중치를 수집한다. 원인을 측정하지 않고 방패나 공용 자세를 추측 수정하지 않았다.
- [3c583c3](https://github.com/EpicenterGUY/mobile-battle-game/commit/3c583c374d19f061cc6f7b455a8a271329ad679e) CI에 스위치백 상하 수직 표본 양방향 5° 미만 gate, 이지스 stage 존재 검사와 양쪽 관절 요약 로그를 추가했다. 스위치백 모듈 변경도 CI trigger에 포함. 이전 관절 CI 48209841974는 조회 시 전수 비교 실행 중이며 잔여 2인 관측 단계는 종료; 새 후보 CI 결과 및 캡처 판독은 미확정. 최신 main B306/코덱스 작업 유지, PR #106 초안 유지.

## 감속·정지·재출발 실제 전투 검사 후보
- [371c032](https://github.com/EpicenterGUY/mobile-battle-game/commit/371c032c5c3a1c3c34315122a09933bff3e8ecb0): 기존 실제 전투 fixed tick/render 검사에 선택형 stop-restart 시나리오 추가. 120 프레임(30fps 표본), 0–29 이동, 30–84 입력 해제, 85–119 동일 방향 재출발. 조준 방향 고정. 초기/재출발 속도 >30px/s, 마지막 정지 5표본 |vx|<=1px/s, 방향 유지 검사. 정지까지 프레임, 정지 중 이동 거리, 재출발 시점, 관절 수치와 PNG 기록. 기존 기본 시나리오 목록은 유지했다.
- [dff2603](https://github.com/EpicenterGUY/mobile-battle-game/commit/dff2603316f6aa59439d2ba9a27d11db2368aff9): 캘리버·이지스·스위치백 양방향 6조건, 빌드당 720표본, 기준판/후보의 이동 수치 일치 검사를 연결했다. 총 1,440표본은 계획이며 실제 실행·모션 판독 미확정. 정지 자연스러움과 하체 접지는 수치 검사만으로 승인하지 않는다. 이번에는 이동 런타임을 변경하지 않았다.
- 기존 [관절 CI 48209841974](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48209841974)는 조회 시 전수 비교 중, [수직 후보 CI 48210300369](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48210300369)는 대표 전투 방향전환 검사 중. 아직 스위치백/이지스 신규 결과 미확인. 먼저 두 CI 및 Aegis stage 결과, 이후 정지 검사 확인. main B306과 Codex 작업 보호, PR #106 초안 유지.

## 수직 잔여 및 이동 검사 결과, 이지스 수정 후보
- CI [48209841974](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48209841974), [48210300369](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48210300369), [48210692841](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48210692841) success. 스위치백 상향 수직 오차 98.5944°→약 0°, 하향 81.4056°→0°, 좌우 동일. 각 상하 반원 60표본에서 linked grip 60/60, 최대 간격 0px. 상향 상대 팔꿈치 step 최대 주손 9.698px, 보조손 10.314px는 시각 검수 대상. 전 총기 138조건의 25° 이상 review_count 92→90, 기준 B306 대비 peak 회귀 후보 0.
- 이지스 상향 좌우 frame 23의 stage trace에서 mix 각도/총구 축 +π/2, view -π/2(또는 3π/2); render-in, shield, render-out도 동일 +π/2. 방패 단계가 원인이 아니라 공용 mix 단계의 반대 방향임을 확인. 하향 수직 표본은 0° 오차. [17a4704](https://github.com/EpicenterGUY/mobile-battle-game/commit/17a4704ef5e7ef14919dd6f7718b1a573b0874bd)는 Aegis 상향 seam 안에서만 중앙 가중치를 사용해 aim으로 보간, 경계에는 기존 side pose 유지. 실제 사격/방패 동작 변경 없음. 최단 호의 부호 전환·팔 관절 및 화면 연속성은 별도 확인 필요. [4402900](https://github.com/EpicenterGUY/mobile-battle-game/commit/4402900ad18d3ef4ad4b786ce907e34c0eb56cc5) 이지스 상하 수직 좌우 오차 5° 미만 gate 연결. 새 후보 CI/이미지 미확정.
- 감속·정지·재출발 [48210692841](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48210692841) 6조건 전후 1,440표본 통과. 30프레임 입력 해제→36프레임 최초 |vx|<=1(30fps 기준 약 0.20초), 85프레임 재출발 모두 일치. 감속 이동 거리 캘리버 13.565px, 이지스 11.646px, 스위치백 13.735px; 기준/후보와 좌우 일치. 시뮬레이션만 확인, 보행 접지/연출 품질은 미승인. 다음은 이지스 새 CI, 전후 프레임 실제 판독, 상향 스위치백 관절 튐 및 정지 시 하체/상체 개선. main B306 및 Codex 보호, PR #106 초안 유지.
