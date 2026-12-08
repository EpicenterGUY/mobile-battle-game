# Origin 경량화 계획 — L5 / A12 통합 후보

기준 A12 70e81632b5b09340acbc83338da08712ebad038d (origin-revival-01), 경량화 원본 c2353583363287d88360e721975acde59c728a8a (origin/lightweight-a1). 새 통합 후보 origin/a12-l1-integrated. 공개 main은 유지. 캐릭터 버전 A13+, 경량화 L1/L2+로 구분.

## 현황
- A12 index.html: 1,249,377 문자 → L1 1,159,095 문자. CSS 90,311 문자. JS 및 나머지 HTML 원본 복원 일치.
- L1: CSS를 ui/game.css로 이동, 같은 위치의 link로 연결. 원본 복원과 JS 문자열 동일성 확인. SW precache에 CSS 등록 및 후보 캐시 이름 분리. Chromium 3개 화면 및 오프라인 CI 통과; 실제 모바일 FPS 미검증.
- source_slice.py: 전체 소스의 모델 출력 없이 통계와 제한된 검색/범위 조회를 위한 도구. 런타임과 무관.
- README 첫 제목은 0.10.51.0으로 현재 런타임 0.10.67.0과 불일치. 과거 기록은 보존하고 별도 문서 정리에서 수정한다.

## 순서
1. L1 후보 검증: 원본 대비 계산 스타일/화면, 타이틀·빌드랩·전투·art-qa·PC/Fold7 입력, 온라인/오프라인 최초 로드 및 재시작. 실패 시 후보 수정, main 유지.
2. L2: joystickVector/directSlide/qualityScale 등 저결합 순수 함수 의존성 조사 및 동작 보존 추출. 인라인 스크립트 전용 검증 도구가 있는지 확인. 로더/서비스워커 업데이트.
3. L3: 입력·HUD 분리. 입력 이벤트·시전 예약/취소·공격 모드·조이스틱·설정 저장 회귀.
4. L4: 로스터/무기/변질 데이터와 등록 순서 분리. ID·슬롯·기본/변질·저장 호환 유지. 중복 덮어쓰기 목록 및 데이터 검증 자동화.
5. L5: 렌더/무기/FX, 맵/물리/AI, 전투/성장 순으로 의존성 경계 확립. 발사점과 실제 판정, 아군/적군, 소환 및 AI 회귀. 기능 개선과 추출 분리.
6. L6: Vite/TypeScript 점진 도입 후보 검토. 기존 Pages 경로, 캐시, 연구소와 공개 버전 유지.
7. 성능: 저/중/고품질 렌더·고정 시드 24인 경기·프레임 시간·메모리·로딩 측정. 기존 해상도/시뮬레이션/시각 품질 무단 하향 금지.

## 측정
- 작업별 읽은 경로/문자 수, 수정 파일, 실행 테스트, 결과/실패, 가능한 경우 실제 코덱스 사용량 기록.
- 원본 파일 분리는 총 배포 용량 절감이나 사용량 절감의 직접 증거가 아니다. 목표는 동일 난이도 작업에서 읽는 컨텍스트 50~80% 감소(검증 전 목표), 실제 코덱스 한도 절감률은 관측 후 보고.
- 소스의 전체 크기와 실제 로딩 전송량, 실행 FPS, AI에 제공하는 문자는 별도 지표로 관리.

## L1 검증 자동화
- `python metamorph/tests/a1_regression.py --static-only`: 기준 A12의 원본 복원, CSS URL 의존성, SW 자산, Node 구문, 부분 조회 도구 검증.
- `python metamorph/tests/a1_regression.py`: 실제 Chromium PC/Fold 커버/내부 크기에서 기준/후보 계산 스타일, 로비, 빌드랩 시작, 입력 스모크, 전원 3개 포즈, 캐시 후 오프라인 재시작 검사. 실제 전투 판정/실기 FPS/육안 품질의 완전 검수는 아님.
- 기존 L1 후보의 정적 CI 통과; 브라우저 설치 오류 대응으로 Ubuntu 24.04 고정. 통합 후보의 CI는 A12 기준 정적/기존 13개 CJS/Chromium 및 오프라인 검사를 수행하도록 설정. 통합 CI 48059674976 성공: 기존 13개 CJS, 기준/후보 720 포즈, PC/Fold 두 화면 및 오프라인.
- L1 통과 기준: fe6b6b47bc4b2cb63e3ce8ed93ae11c661da3111. 공개 main 미병합.

## L2 후보
- origin/a12-l2-candidate: 기존 조이스틱 벡터, 벽 이동, 해상도 계산 함수 3개를 core/math.js (971자)로 그대로 이동. 전역 상수 및 clamp 의존성 유지, 외부 classic script 선로드. 기존 소스 복원 검증 및 모의 엔진 외부 스크립트 로더 수정, 서비스워커 A12-L2 캐시.
- L2 비교 테스트 1,692조건(조이스틱/충돌/해상도), 기존 13개 CJS와 Chromium/PWA 회귀를 CI에 등록. CI 48060586245 성공: 1,692조건, 기존 13개 CJS, Chromium 3화면 및 PWA.
- L2 통과 기준: 4286357b844c3bc8e440a560938291675bffadc0. 공개 main 미병합.

## L3 1차 후보
- origin/a12-l3-candidate: ui/joystick.js로 조이스틱 벡터 적용, 설정 저장, 포인터 바인딩·취소·창 이탈 정리를 이동. 기존 초기화 지점에서 bindOriginJoystick 호출, 기존 함수와 상태 참조 유지. 원본 복원 비교 일치. SW A12-L3, 기존 모의 테스트 로더 및 정적/오프라인 검사 갱신.
- 14개 모의 입력 상태 스냅샷 전후 비교 테스트 및 이전 CI 검사 등록. CI 48061290131 전체 통과. 실제 복합 멀티터치/실기 FPS 미검증.
- L3b 후보: origin/a12-l3b-candidate. ui/combat-input.js(8,052자)로 스킬 입력 보정, 조준/드래그/취소, 공격 홀드, 전투 버튼·키보드 등록을 이동. 기존 초기화 지점 유지, 소스 복원 일치. 기존 로더 및 PWA 갱신.
- 10개 모의 전투 입력 스냅샷 및 기존 검증을 CI에 등록. L3b CI 48061770334 전체 성공. 실기/복합 멀티터치, 장시간 경기 별도.
- L3c 후보: origin/a12-l3c-candidate. ui/hud.js 10,179자에 전투 HUD, 빌드 연구소 HUD, 스킬 상세 표시 함수 3개를 원문 그대로 이동. 원본 복원 일치, SW A12-L3c 및 기존 모의 로더 갱신.
- Chromium 3개 화면에서 체력, 스킬 재사용/조준/예약, 강화 표시를 통제된 두 상태로 비교하고 HUD 오프라인 캐시 검증 추가. L3c CI 48062454369 전체 성공. 실제 기기·복합 멀티터치·장기 경기 미검증.
- L3c 통과 기준: 4215bad90982b085557cdfddb254eac3681aa217. 공개 main 미병합.

## L4 1차 후보
- origin/a12-l4-candidate: data/roster.js 38,860자에 40인 초기 정의, WAVE9/10, 초기 보정 및 팀 스킬 문구 등록을 원문 그대로 이동. 기존 ID/순서/초기 패치 유지. index.html 1,138,406 → 1,099,682자. SW A12-L4 및 모의 엔진 로더 갱신. 원본 재구성 일치.
- L4 Node 비교: 초기 데이터 전체 동등성, 40명 및 QWER 160슬롯 구조. Chromium 실제 런타임 C/MUT/ARMAMENTS/SKILL_CLIPS/MUTATION_CLIPS 전체 비교 및 캐시 검증. L4 CI 48063155047 전체 성공.
- L4b 후보: origin/a12-l4b-candidate. data/mutations.js 60,954자에 기본 변질, 적응·과잉·역변·소환, 등록/보정 및 WAVE9/10 확장 데이터를 원문 그대로 이동. 기존 순서 유지, 원본 복원 일치. index.html 1,099,682 → 1,039,029자. SW A12-L4b 및 모의 엔진 로더 갱신.
- L4b 등록 전후 전체 데이터 비교, 40명/160슬롯/1,000변질 및 소환 인덱스 검사 추가. Chromium 실제 데이터/오프라인 비교 확장. CI 48064183315 전체 성공.
- L4c 후보: origin/a12-l4c-candidate. data/equipment.js 20,429자에 무장/무기 수치, 코어·각인·프레임·시너지 등록을 원문 이동. 원본 복원 일치. index.html 1,039,029 → 1,018,767자. 전투 발동 규칙 PROC_RULES 등은 기존 위치 유지.
- tools/hero-source.cjs: 캐릭터 정확한 이름 또는 0 기반 ID로 초기 등록·변질 모드·직접 소스 히트(파일별 최대8개, 180자)를 조회. 간접 참조와 후속 보정은 별도 확인. 전체 카탈로그 동등성 및 조회 도구 회귀 검사와 Chromium 실제 데이터 비교 추가. L4c CI 48065818208 전체 성공: 40 전용 무장, 37 무기군, 70 고유 장비, 17 시너지 및 조회 도구 통과.
- L4c 통과 기준: fa116829290c2071cc3062f6b07b4a737b6b8686. 공개 main 미병합.

## L5 1차 후보
- origin/a12-l5-candidate: render/weapon-art.js 45,654자에 무기 벡터 아트, 총기 작동/장전 시각 표현, 무기 부품 모션과 측면 표현을 원문 그대로 이동. handRig/muzzleLocal 및 실제 전투 판정은 기존 위치 유지. index.html 1,018,767 → 973,260자. SW A12-L5 및 모의 엔진 로더 갱신, 원본 복원 일치.
- 40인×4방향×5자세=800 Canvas 표본/빌드/화면, 기준/후보 픽셀 해시 및 손·총구 좌표 비교를 기존 Chromium 3화면 테스트에 추가. L5 CI 48066617113 전체 성공: 4,800 Canvas 표본 포함. 실기 FPS 및 장시간 전투 별도.
- L5b 후보: origin/a12-l5b-candidate. render/weapon-rig.js 43,003자에 손 파지, 무기 자세, 전환 보간, 레이어, 카시안 조준 및 총구 좌표 함수 원문 이동. 실제 발사/탄도 판정 호출은 기존 위치 유지. index.html 973,260 → 930,480자. SW A12-L5b 및 모의 로더 갱신, 원본 복원 일치.
- 기존 4,800 Canvas 표본 및 좌표 비교, 전투 회귀, 오프라인 모듈 캐시 검증 유지. L5b CI 48067246143 전체 성공.
- L5c 후보: origin/a12-l5c-candidate. render/character-body.js 94,366자에 자세, 방향 전환, 몸체·의상·머리·패시브 장식 및 전투 캐릭터 렌더러를 원문 이동. 기존 충돌 크기와 전투 로직 유지. index.html 930,480 → 836,273자. SW A12-L5c 및 모의 로더 갱신, 원본 복원 일치.
- 기존 4,800 Canvas 표본 및 좌표 비교, 기존 회귀 검사에 40인 외형·헤어·몸체 데이터와 오프라인 자산 확인 추가. L5c CI 결과 미확인. 실기 FPS와 장시간 전투 미검증.
- 다음: L5c CI 확인 및 수정, 모션 클립 데이터 및 FX 엔진 분리. A13은 검증 후보 기준 별도 커밋. 공개 main 미병합.

## L5d 후보
- L5c CI 48067819451 전체 성공, 기준 b2583075487e6ed61485c75411e9b55f8c186809. 공개 main 미병합.
- origin/a12-l5d-candidate: 기본 모션/스킬 클립(초기 32인, WAVE9/10 확장 등록은 기존 위치) 및 무기 회복 클립을 render/motion-clips.js (15307자), 공용 전투 시각 효과(품질/테마, 탄흔, 준비/자기 오라/모션 차지)를 render/combat-fx.js (11634자)로 원문 이동. index.html 836,273 → 809,700자. L5c 원본 복원 일치. 변질/스킬/피해/AI 실행 및 후속 덮어쓰기 유지.
- 기존 전체 회귀, Chromium 클립/모션/FX 설정 비교 및 오프라인 캐시, 제한 조회 도구/모의 로더 갱신. CI 결과 대기. 실기 FPS/코덱스 실제 절감 미측정.
- 다음 L5e: 변질 클립 등록 순서 의존성과 스킬 FX 프로필/렌더러를 분리 검토. 이후 맵/물리/AI/전투/성장. main과 병합 전 충돌 검사 필수.

## L5e 후보
- L5d CI 48068677884 전체 성공, 기준 8caaa5fef05d7c2e5bcaca17c2075aad20740661. main 미병합.
- origin/a12-l5e-candidate: 변질 및 Wave9/10 스킬 모션 등록을 render/mutation-clips.js (26866자)로 이동. 기존 순서에서 한 번만 초기화하며 기존 MUT 이름/설명 보정과 SKILL_CLIPS 인덱스/후속 참조 유지. render/skill-fx.js (71948자)로 캐릭터별/변질/궁/팀 큐/적중 시각 효과 이동. SKILL_FX_PROFILES 생성 및 전투 판정, HUD hit-chain 렌더는 기존 위치 유지.
- index.html 809,700 → 712,242자. L5d 원본 복원 일치. 자동 복원/모의 로더/캐시/제한 조회 갱신, Chromium 실제 전체 스킬 및 변질 클립 픽셀 비교 추가(화면별 클립당 1조건, 품질·종류·시점 교대). 기존 회귀 및 새 CI 결과 대기. 실기 성능 및 한도 절감률 미측정.
- 다음: L5f 투사체 시각 렌더와 조준 예고 분리(실제 궤도/피해와 분리), L5g 맵/지형/물리/AI 및 성장 경계. main 충돌 확인 및 A13 품질 작업은 별도.

- L5e CI 48074718468: 정적 복원/구문과 L2~L4c 통과. A1 mock Canvas 테스트가 이동된 originPhase1Finish를 index.html에서 찾다가 실패. 테스트의 소스 위치만 script tag 기준으로 전환(기존 단일 HTML도 지원), 960조건/16종 구별 검증 그대로. Chromium은 해당 실행에서 미실행. 수정 CI 재검증 후 L5f 진행.

## L5f 후보
- L5e 수정 CI 48075325706 전체 성공, 기준 3569ef42e7141d7ea65efaa04c88d991dede68e5. 공개 main 미병합.
- origin/a12-l5f-candidate: render/aim-preview.js (33518자)로 스킬 조준/시전 범위 및 표시, render/projectile-art.js (15461자)로 총구 기준 시각 보간/탄흔/투사체/빔/지원 궤적 렌더 이동. 원본 복원 일치. 실제 생성/이동/충돌/피해, 필드 렌더와 후속 BASE_RADII 등록 기존 위치 유지.
- index.html 712,242 → 663,564자. PWA/제한 조회/모의 로더 갱신. 기존 전체 검사 및 브라우저 화면별 8 조준 표본, 120 투사체 세부 Canvas 픽셀, 360 시각 보간 조건 추가. CI 대기. 실기/전체 판정/실제 코덱스 소모 미측정.
- 다음 L5g: 맵 환경/지형 렌더/캐시 분리 및 물리·AI 경계 확인. 이후 전투/성장, L6 Vite·TS. main과 충돌 확인 후 별도 공개 통합.

- L5f CI 48076256101: 정적·L2~L4c·A1~A12 회귀 통과, 신규 Chromium projectile_samples에서 포괄적 invalid or mutated shot visual 오류. 같은 입력 360조건의 A12/분리 함수 독립 JS 실행에서는 각각 실패 0. 브라우저 원인 미확정. 상세 진단 및 원본/분리 독립 Node 비교 검사를 추가하고 브라우저 조건 유지. L5g는 최종 브라우저 결과 확인 이후 진행.

- L5f CI 48076926171: 독립 A12/후보 투사체 360조건 및 기존 엔진 회귀 통과. Chromium 후보에서 angle=0, alpha=0, style=orb, cassianStraight=true 합성 조건의 y/travel 비유한값(NaN 직렬화 null) 발생, 입력은 유한하고 불변. 원본 인라인 strict 모드와 달리 새 외부 스크립트는 non-strict였으므로 조준·투사체 모듈에 strict 선언을 추가해 실행 모드 일치(마커 내부 원문 그대로). 원인 확정은 재검증 이후. 기존 480조건 및 상세 실패 로그 유지.

## L5g 실험 후보 (L5f 승인 전 별도 브랜치)
- 기준 60d3d7971f2574bfe00fd674b371f84f260d8a00, L5f CI 48079092062 진행 중(기존 엔진/독립 360조건 통과, Chromium 미확정). 상위 검증이 통과해야 L5g 승인 가능. main 미병합.
- origin/a12-l5g-candidate: render/battlefield-art.js (36172자)로 16구역 지형 재질/실내/엄폐물/랜드마크/환경 연출, render/scene-cache.js (9755자)로 정적 오브젝트 캐시/가시 범위/미니맵 렌더 분리. 실제 맵 생성, 충돌, 시야 계산, AI 탐색은 기존 위치 유지. 마커 복원 원문 일치, strict 모드 유지.
- index.html 663,564 → 617,977자. SW, 모의 로더, 캐릭터 검색, CI 갱신. 브라우저 16구역 x 3품질의 픽셀 및 atlas LRU/캐시 초기화 비교 추가. L5f와 L5g 양쪽 CI 대기. 모바일 FPS와 Codex 절감률은 미측정.

- L5f strict 모드 보정 CI 48079092062에서 동일한 Chromium NaN 재발. 원인 미확정. L5g의 안전한 대안: shotVisual 좌표 보간 함수만 원래 index.html의 위치로 복귀(1614자), 나머지 투사체 아트/조준 모듈 유지. 전체 원문 재구성 일치; 독립 360조건 테스트를 유지하고 인라인 후보를 읽도록 변경. HTML 617,977 → 619,591자(원본 대비 50.41% 감소). 전체 Chromium CI 재검증 필요. 공개 main 미변경.

- L5g 안정화 CI 48080352113에서 정적·L2~L4c·A1~A12·독립 360조건 통과, Chromium 진행 중 확인. 추가 작업은 런타임 미변경: source_slice.py --all --stats/--all --find 지원. 실제 index.html 연결 모듈만 검색하며 모든 파일 합산 출력 제한 적용, 파일별 히트 요약. 기존 명령 유지 및 정적 회귀 추가. AGENTS.md 갱신. 실제 Codex 한도 절감률은 미측정.

## L6a Vite 호환 브리지 (별도 후보)
- L5g 기준 eefb97d30eccd06bd104e2907c77c3990469d15c: CI 48080352113 및 48080882305 전체 성공(Chromium 포함). shotVisual 선택적 인라인 복귀 및 AI 검색 검증 완료. main 미병합.
- origin/a12-l6a-vite-candidate: Vite 8.4.1 정확 버전, Node >=22.12. 기존 classic script 전역/실행 순서와 PWA 상대 경로를 유지하는 호환 빌드. SW precache에서 허용 목록을 추출하고 sw.js 포함, 임시 public에 복사, Vite 라이브러리 모드의 별도 ESM probe 빌드. dist 모든 런타임 파일 바이트 동등성/파일 목록 확인. 실제 게임 코드의 ESM 번들링·TS 전환은 아직 아님.
- CI: 소스 정적/기존 엔진 및 브라우저 검증에 더해 Vite 빌드, dist 대상 동일 Chromium/PWA 회귀 추가. lockfile 아직 없음: CI에서 npm install로 생성 후 npm ci; 확인된 lockfile 별도 반영 필요. 공개 Pages 배포 설정 및 breach 미변경. dev는 스테이지 스냅샷이며 변경 시 재스테이지 필요.
- 다음 L6b: 빌드 CI와 잠금 파일 확인, 저결합 순수 모듈부터 명시적 import/export 및 TypeScript 후보 전환. 기존 실제 전투/모션/FX 개선은 A13+ 별도 진행. 모바일 FPS·Codex 절감률 미측정.

## L6b TypeScript 순수 계산 실제 런타임 후보
- L6a 880b76e000d161fc0bfc87ce4e58ddaf9715e3a9 CI 48081797228 전체 통과: Vite 8.4.1 빌드, 자산 바이트 동등성, dist Chromium/PWA, lock artifact 생성. lockfile 소스 커밋은 아직 안 됨.
- origin/a12-l6b-ts-candidate: TypeScript 5.9.3 strict/noEmit, core/math.ts의 joystickVector/directSlide/qualityScale에 명시적 타입·의존성을 부여. Vite IIFE로 빌드하고 기존 classic-script API 래퍼로 dist/core/math.js를 실제 교체. 소스 index.html 및 core/math.js는 그대로 보존(원본 복원 및 Pages 호환). 나머지 dist 파일 바이트 동일 검증, 빌드된 math에 기존 A12 1692조건 재검사. dev 스테이지는 기존 JS, preview는 실제 TS 컴파일 dist. 전체 TS/ESM 번들화는 아님.
- CI 대기. npm install --package-lock-only + npm ci 및 lock artifact 유지; lock 소스 반영 별도. 실기 FPS·Codex 소모 미측정. 공개 main 미변경.

## L6c 입력 기하 TypeScript 후보
- L6b f9c7a3af9dd73fedfaa66e7d8a7f5260eff358c2 CI 48084185718 전체 성공: strict TS 컴파일, 1,692조건, 실제 dist Chromium/PWA, lock artifact. 소스 lockfile 미확정.
- origin/a12-l6c-input-candidate: ui/input-geometry.ts의 dragPoint/dragIntent/dragThresholds를 Vite IIFE로 빌드해 dist/ui/combat-input.js의 3개 정확한 경계에 적용. 기존 JS와 index는 그대로, 이벤트 캡처·시전·예약·실제 판정은 이전 코드 유지. 나머지 자산 동일성 검사. 컴파일된 실제 입력 1,601조건(좌표 1,200, 의도 392, 임계값 9), 기존 10개 모의 입력 상태 및 1,692 계산 검수, Chromium/PWA CI 추가. 실제 물리 멀티터치와 FPS, Codex 소모 미측정. main 미변경.
- 다음: 입력 CI 및 lock 확정, HUD의 순수 계산 경계 검토. 전체 전투 엔진 ESM/TS는 미완료.

## L6d HUD 표시 계산 TypeScript 후보
- L6c 4e39b235cbd12fd98e016cec7e6348ab99544500 CI 48090254905 전체 성공: 1,601 입력 기하 조건, 기존 1,692 계산 조건, 모의 전투 입력 및 실제 dist Chromium/PWA. lock artifact 생성; 소스 lock 미확정.
- origin/a12-l6d-hud-candidate: ui/hud-math.ts의 경기 시간, HP 바, 쿨다운 비율/숫자, 연구소 DPS 5개 순수 표시 함수를 Vite IIFE 빌드해 dist/ui/hud.js에 실제 연결. 원본 JS/HTML/전투 수치와 캐릭터 고유 표시 보존. 정확한 문자열 경계 및 나머지 자산 동등성 검사. 신규 4,658조건과 기존 검사 유지. CI 대기.
- 다음: HUD CI 후 의존성 잠금 확정 및 실제 컨텍스트/성능 측정, main 통합 충돌 검토. 전체 엔진 TS 전환 미완료. 물리 멀티터치/FPS/Codex 실측 미완료. 공개 main 미변경.

## L6e 재현성 및 소스 조회 측정 후보
- L6d 23c065c3a002742c9fcea1deb58a6c25abe5f1a2 CI 48101824712 전체 통과: TS HUD 4,658 + 입력 1,601 + 공통 1,692조건(합 7,951), dist Chromium/PWA 성공. Node v22.23.5/npm 10.9.9, 런타임 자산 23개 동일 + 3개 컴파일 적용, 빌드 런타임 자산 2,170,698바이트.
- origin/a12-l6e-repro-candidate: L6d CI artifact 16187771726에서 실제 package-lock.json 확보(44 패키지 항목, 루트 포함), Git blob 7b02222b54aaea0447815e763cff2bd47d90785f 원본 일치 확인 후 c0af606d9b394cfc66c291e5aa6a0329e93cad0f 커밋. SHA256 44b7e1e8cd0186c140793c8851a7d529d6f55b57b5dec481414e92a200139a71. CI에서 동일 Node 버전, npm ci, lock 체크 및 동일 설치 두 번의 clean build dist 전체 파일 SHA256 비교. 재현성 검사 CI 대기.
- context_probe.py 5개 대표 함수에 대해 통합 검색 출력 + 실제 대상 JS 파일 전체의 문자 수를 원본 HTML 전체 읽기와 비교. 현재 파일 크기 직접 확인: math 971, combat-input 8,052, HUD 10,179, battlefield-art 36,172, 인라인 shotVisual의 HTML 619,591자. 원본 1,249,377자. 이 비교는 위치 조회/파일 읽기 비용이지 동일 작업 완료나 토큰/한도 실측이 아니다. 실제 FPS·Codex 소모 미측정. 공개 main 변경 없음. 최신 main 06f7d712c91b71c8a76e376d82822aa406aa4263 확인, 통합 충돌 검토 필요.

## L6e 공개판 통합 리허설
- 재현성 CI 48106780757 전체 성공. 최신 main 2ca9866e6963cb1f83583495f1ad121e6c8349e6과 경량화 후보 a706639121b84d1c495b326c5b36fd1adf35bfd6의 공통 조상 18ebf3f4f4482b9b2b970a1891f07c48a9e73852. main 변경 103개 경로, 후보 66개 경로, 교집합 0. 후보는 metamorph/ 및 Origin CI만 변경.
- main 기반 별도 origin/a12-l6e-integration 생성 후 PR #96에서 검증된 후보 병합(기준 A12의 git show 테스트용 조상 보존). 병합 63e70b761d18d82c9be3103db0acf7f29170259c, main 대비 변경 66개 경로, 범위 밖 파일 0. 공개 main 미병합. 통합 브랜치 CI를 다시 통과해야 공개 반영 검토 가능. Pages에서 실제 TS dist 배포 여부 별도 검토(현재 소스 호환 경로와 빌드 결과는 구별). 실기 FPS·Codex 한도 미측정.

## L6f Pages 하위 경로 배포 리허설 후보
- 기준 e87d8d265962dd37e65414e10a66e8bba77f9e95, 통합 CI 48110100495에서 정적/엔진/독립 투사체 검사 성공, Chromium 이후 진행 중. main 44e7fba10598e50000ca9a8b5928534c53653265의 이후 변경은 breach/AI_RESUME.md만 확인.
- origin/a12-l6f-pages-preview: tools/pages_preview.py. HEAD의 추적 파일을 임시 /mobile-battle-game/ 사이트에 복사하고 dist를 metamorph/에만 덮는다. 빌드 해시 기반으로 임시 Origin SW 캐시 이름 분리(소스/원본 dist 변경 금지). 해시 비교로 변경 허용 범위 제한 및 Breach index 동일성 확인. Chromium 실제 하위 경로, 3개 컴파일 런타임 호출, Breach 형제 경로, Origin SW scope, 오프라인 재실행 및 연구소 진입 검사 추가. CI 대기. 결과 JSON만 artifact에 포함. 임시 사이트는 배포 산출물로 제공하지 않음.
- 저장소 Pages 설정은 직접 조회할 수 없었고 알려진 pages.yml/deploy.yml은 없음. 실제 Pages 설정·공개 주소 및 배포 권한은 별도 확인 필요. root/Breach/Pages 설정·공개 main 변경 없음. 실제 FPS 및 Codex 사용량 미측정.

## L6g 공개판 최종 통합 후보
- L6f CI 48112322520 전체 성공, 임시 Pages 하위 경로에서 3개 컴파일 자산 온라인/오프라인 검증 성공. 임시 사이트 변경 5개(컴파일 3개, sw.js, probe), 범위 밖 0개. 캐시 metamorph-vA12-L6f-648de468381a0f54.
- 최신 main da8f168c71f861ed7a4717a88e4b074616c0203c 기준 origin/a12-l6g-release-candidate 생성, PR #97 병합 4436ebd1d49e012bfc93f178336c011d4513c5d5. main 대비 67개 경로, 모두 metamorph/ 또는 Origin CI. 최신 Breach/root 변경 유지. 공개 main 미병합. 통합판 전체 CI 재검증.
- 공개판 선택지: (1) 검증된 classic 호환 소스 그대로 main 반영(현행 Pages 유지, TS 빌드는 개발용), (2) 별도 사이트 artifact 방식으로 Origin dist만 교체(실제 Pages 설정 및 전체 사이트 배포 경로 확인 필요). 현 단계에서 Pages 설정 변경/실제 공개 배포는 하지 않음. 공개 반영 전 최신 main 재비교, 실기 FPS 및 실제 Codex 소모 측정은 별도.
