# F-01 · Dot 독립 검수 요청

## 비교 기준

- 활성 후보 6e60045ecbc2b89adb4e530e43a15d009911c790 · 기준 게임 598dfe903fabf0db11cfd7d40313c5090e25ca90
- 로컬 게임 후보 44350d106794093b4ead94f3a025c513216ec180 · 공개 B312 및 소유자 전용 Sites v10에는 반영하지 않음
- 120 Hz 실게임 Chromium 연습 엔진, 레벨 5. 기존 QA의 고정 난수 0.37을 사용했다. 첫 판정 틱은 입력 직후 첫 tick을 0으로 센다. 발사점 X는 발사 당시 캐릭터 중심 대비 월드 px이다.

|오른쪽 정지 표본|기존 OFF → ON 발사 X|기존 OFF → ON 최초 HP 감소 틱|수정 후 양쪽 틱|
|---|---|---|---|
|글레이셔 평타 215|41.895 → 35.625|18 → 19|18|
|글레이셔 SHIFT 215|41.758 → 35.506|16 → 17|16|
|아스트레아 평타 215|35.505 → 30.649|18 → 19|18|
|스위치백 정밀 평타 218|32.385 → 34.783|13 → 12|13|

## 원인과 국소 수정

- breach/index.html의 fire → projectileStart → muzzle → b75eGeometry → b258StaffGrip에서 이전 감소 자세가 지팡이 방출량을 0.70으로 제한했다. 전투 경로에는 일반 설정의 뻗기와 보행값을 전달한다. 감소 렌더는 준비 동작과 보행 흔들림을 생략하고, 발사 순간의 손·지팡이 끝은 온전히 뻗은 뒤 감쇠한다. 원래부터 일반 설정에서 나타난 연속 평타 떨림과 파지 결함의 단독 원인이라는 근거는 없다.
- breach/b289-switchback.js의 b289RiflePose에서 반동뿐 아니라 어깨 보정과 모드 전환 길이도 발사와 요격선에 사용됐다. 전투 계산에는 일반값을 명시하고 감소 렌더는 발사 순간 기록한 로컬 총구에 양손과 총을 함께 맞춘다. 전역 설정을 덮어쓰지 않는다.
- 추가 발견 · 오닉스 왼쪽 엄폐 표본에서 t13 벽 HP 500→484(OFF), 500 유지(ON). onyxBasicHit이 onyxArtPose의 상체 이동 35%를 그대로 읽었다. 접촉 계산에만 원래 뻗기를 적용해 두 경우 484로 일치한다. 해당 표본은 적 HP 피해가 없다.
- 직접 변경한 런타임은 위 두 파일뿐이다. 피해·쿨다운·이동·충돌 규칙, 보행 및 다른 영웅의 연출은 수정하지 않았다.

## 기록 해석

cases.csv는 전체 조건, delta.json은 기존 차이가 있던 62건의 원본 요약과 수정 후 공통 기록이다. launch 배열은 틱, 상대 x와 y, vx와 vy, 수명, 피해 인자, 장애물 대체 여부 순이다. events는 적 HP 변화다. hash는 매 틱 3인의 위치·속도·HP·일부 보호·상태·자원·쿨다운, 투사체 좌표와 수명, 필드와 엄폐 HP의 JSON에 대한 SHA-256이다.

평타 B, SHIFT S, E, Q, 초월 QT, 보조 X, 일반기 1·2 변질을 포함했다. 70인 모두 평타 효과가 관측된 표본이 있다. 좌우·달리기·공중·엄폐·근접·거리 경계는 시나리오별로 다르게 배치했다. 투사체 발사는 fire에서 직접 추적했다. 421조건에서 발사를 관측했고 이 중 13조건은 지연 발사다. 아크라이트는 매 틱 clearInput으로 당기기를 취소하던 초기 검사 오류를 제거해 24틱 놓기로 발사했다. 풀크럼 SHIFT 2는 재장전 가능한 탄약 상태로 준비했다.

- 기존 옵션별 차이 62건은 글레이셔 30(평타 14, SHIFT 14, SHIFT 변질 각 1), 아스트레아 15, 스위치백 16, 오닉스 1이다. 최초 적 HP 감소 틱이 달랐던 건은 각각 21, 6, 4, 0이다. 수정 후 1,408쌍의 수집값에서 옵션 차이와 기존 OFF 대비 변화 모두 0이다.
- effect 1,177건은 투사체·필드·HP·돌진·둔화·아군 회복·벽 피해 중 한 가지 이상을 감지한 기록이다. 이 중 적 HP 감소가 관측된 조건은 1,031건이다. accepted 230건은 요청 수락 또는 공격 개시만 확인했다. 효과가 관측되지 않았으므로 효과 검증 통과에서 제외한다.
- blocked 1건은 모노리스 E 왼쪽 이동 중 설치 거절이다. b291SkillReason의 정지 설치 조건을 좌우·양 옵션으로 따로 확인했다. 비교기는 미발동을 숨기지 않고 종료 코드 2를 낸다. 누락·빈 입력·미발동·불완전 틱·범위 밖 발사·불일치에 대한 자체검사를 수행했다.
- 평타 120틱, SHIFT·E·보조 240틱, Q 360틱까지다. 이후 예약·지속 효과, 모든 상태·지원·패시브 내부값, 모든 변질·초월 세부 분기와 거리의 전수 조합, AI·네트워크·실시간 렌더 빈도 및 난수 소비의 전 조합, 실기기·청취·장시간 실전은 미검증이다. 고정 틱 일치만으로 모든 공정성 문제의 종결을 선언하지 않는다.

## 회귀와 독립 확인

- 필수 full 27/27. full.json의 dirty는 검사 도구가 미추적이던 시점이다. 게임은 44350d10에서 고정했다. B312 피해 비교 206/206 일치. 별도 B289 스위치백 검사 통과.
- 글레이셔 기존 72조건 중 52건 원기록 동일, 저품질 20건은 의도한 발사·적중 변화가 있다. 동일 해상도·밀도에서 이전 게임의 동작 감소만 OFF로 바꿔 20건을 다시 측정했다. track의 전투 21열, states, sites, chain 일치. 원래 ON과 동일하다는 의미는 아니다. gl-report.json에 조건별 차이를 남겼다.
- drawActor에서 첫 발사 틱의 끝점과 실제 발사점 사이 거리 48표본씩 측정. 수정 후 최대 글레이셔 1.316, 아스트레아 1.766, 스위치백 1.530px로 이전 최대 이내다. 정지·이동·공중과 양방향을 포함한다. 고각 연사, 엄폐 대체점, 복귀 자세의 자연스러움은 육안 확인이 필요하다.
- 고정 난수와 별개로 각 시나리오에서 0xF01로 시드를 초기화한 난수열을 사용해 같은 1,408조건을 다시 실행했다. 62→0, 일반 설정 변화 0, 효과 관측과 미관측 건수가 동일했다. 이 결과를 별도 1,408개 고유 조건으로 합산하지 않는다.
- 기존 리퍼·캘리버·텍톤 양방향과 중장 8인 저속 계측에서 전후 전체 결과가 동일했다. 접촉발 증가 이력과 기존 미달 항목을 유지한다.

## 보조 계측

최초 비교기의 기본 항목에 없던 스위치백 E 요격선 원점, 프로토콜·모드, 보조 방어·속도, 설치 상태 등을 따로 추적했다. 첫 실행은 검사 변수 lane 범위 오류로 실패했다. 계측 코드를 고친 후 효과 미관측 230건과 스위치백 E의 나머지 표본을 합친 234건을 실행했다. follow.json에 변경 내역을 기록했다.

- 기존에는 스위치백 E 4건에서 요격선 원점이 달랐다. 정지 기본·변질 2종은 월드 y 715.6282→715.6000, 왼쪽 이동 시 x 2388.8721→2390.4157이다. 정지 적중은 각각 45·45·28틱으로 동일했고 이동 표본은 적중하지 않았다. 수정 후 OFF 보존, ON과 차이 0이다.
- 기본 62건과 항목이 겹치지 않아 측정된 차이가 있던 고유 조건은 총 66건이다. 발동만 관측한 기본 집계를 임의로 효과 통과로 바꾸지 않았다. 케이스별 상태 로그의 일치가 각 효과의 유효성이나 대상 선정의 완전성까지 보증하지는 않는다.

## 재현

저장소 루트에서 REF는 6e60045e, PUB는 5f67d39c의 별도 체크아웃이다. 비교기 종료 코드 2는 미발동 조건을 표시한다. 원시 JSON은 재현 가능하며 Lite에는 1,408행 조건표와 차이 난 62건을 넣었다.

```sh
t=breach/tests
o=$(mktemp -d)
python3 $t/browser_f01.py --self-test
for mode in fixed seeded; do
  opt=""
  if [ "$mode" = seeded ]; then opt=--seeded; fi
  python3 $t/browser_f01.py "$REF" "$o/$mode-ref.json" $opt
  python3 $t/browser_f01.py . "$o/$mode-new.json" $opt
  python3 $t/browser_f01.py --compare "$o/$mode-ref.json" "$o/$mode-new.json"
done
python3 $t/browser_f01_follow.py "$REF" . "$o/fixed-ref.json" "$o/follow.json"
python3 $t/browser_f01_contact.py "$REF" "$o/ref-tip.json"
python3 $t/browser_f01_contact.py . "$o/src-tip.json"
python3 $t/browser_b313_glacier.py --root "$REF" --out "$o/gl-base"
python3 $t/browser_b313_glacier.py --out "$o/gl"
python3 $t/browser_f01_glacier.py "$REF" "$o/gl-base" "$o/gl" "$o/gl-report.json"
python3 $t/browser_b309_lens_compare.py --set b313 --damage --reference "$PUB" --out "$o/damage"
python3 $t/browser_b289.py --switch-only
python3 breach/tools/dev.py verify --profile full --out "$o/full"
python3 breach/tools/gait_review/return02.py "$REF" . "$o/r02.json"
python3 breach/tools/gait_review/return02.py "$REF" . "$o/rev.json" --lite --heroes all
python3 $t/browser_gait_roster.py --root "$REF" --report "$o/gait0.json"
python3 $t/browser_gait_roster.py --report "$o/gait1.json"
python3 $t/browser_motion_grip.py --root "$REF" --out "$o/grip0.json"
python3 $t/browser_motion_grip.py --out "$o/grip1.json"
```

## 대기

최종 도구 215ff1c905e365650709aa8431e603de16cc8050. 자동 승인 검토가 활성 후보 원격 push를 거절해 독립 검수용 로컬 브랜치에 보관했다. 원격 CI 50437805138은 이전 통합 기록이다. Dot은 지팡이 회수, 움직이는 스위치백 견착, 오닉스 엄폐 경계와 관측 누락 조건을 우선 확인한다. 사용자 승인 전 통합·배포·후속 작업을 보류한다.

## 보행 및 파지 최종 대조

- C-RETURN 02 양방향 70인 × 2, 각 750프레임의 계측 결과 전후 동일. 급반전 최대·왕복, 이동 경로, 탄도, 탄약, 보행 위상을 포함한다. regressions.json의 rev.count 2는 heroes·heavy 두 최상위 키다.
- 보행 568행 모두 screen-pass, JSON 동일. 기본 형태 정지 파지 1,120행 동일. 연결 보조 손 560행 screen-pass, 나머지 560행은 연결 접점 없음으로 미계측이다. 실전 연속 파지와 별개다.
- browser_b289.py --switch-only 통과. B290 단독 간헐성 재현 검사는 이번 범위에서 미실시다. 이전의 미해결 상태를 유지한다.
