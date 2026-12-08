# METAMORPH ORIGIN 작업 지침

범위: metamorph/만 수정. breach/ 및 배포 설정은 독립 유지.
공개 main의 버전과 저장 키, 로스터 ID/순번, QWER, 변질 슬롯, 기존 전투·AI·렌더 품질을 보존한다. 기능 변경과 동작 동일 추출은 별도 커밋한다.

## AI 컨텍스트 절약
- 시작: git status --short, git log -1 --oneline, 이 문서와 MODULARIZATION_PLAN.md 및 REWORK_HANDOFF.md의 최신 배치/다음 작업만 확인. 캐릭터 품질은 A13부터, 경량화는 L1/L2 등으로 구분.
- 먼저 python metamorph/tools/source_slice.py --stats 또는 --find 함수명. 전체 index.html, guide.html, README.md를 모델 컨텍스트에 반복 출력하지 않는다.
- 검색 결과의 줄 범위만 --lines 시작 끝으로 읽는다. 긴 데이터 행은 --find 출력에서 최대 240자로 제한하며, 필요할 때만 정확한 범위를 펼친다.
- 수정 범위가 넓어질 때 호출부와 전역 의존성, 후반 재정의, 테스트 및 PWA 자산 목록을 확인한다.
- 대량 테스트는 파일에 저장하고 요약과 실패 사례만 출력한다. 테스트 생략이나 시각 품질 하향으로 사용량을 줄이지 않는다.
- 작업 마무리: 변경 파일, 후보 커밋, 검사 결과 및 미검증, 다음 작업을 MODULARIZATION_PLAN.md에 짧게 갱신. 다른 대화에서도 이어갈 수 있게 한다.
- 공개 반영은 최신 main과 후보의 충돌 및 필수 회귀 확인 이후. 강제 push 금지. 실제 모바일과 배포 미확인 시 명시.

## 캐릭터 소스 조회 (L4c 이후)
- `node metamorph/tools/hero-source.cjs 카이른` 또는 0 기반 ID로 초기 등록 및 변질 모드와 직접 참조 위치를 먼저 조회. 결과는 파일당 8개 히트로 제한되며 간접 참조/후속 보정은 완전하지 않다. 이어서 `python metamorph/tools/source_slice.py --file data/mutations.js --find 'cairn' --limit 8`처럼 범위를 제한해 읽는다.
- data/roster.js, data/mutations.js, data/equipment.js에서 정의를 확인하고 실제 전투 처리 및 최종 덮어쓰기를 별도로 확인한다.

## L5g 이후 통합 조회
- 모듈 위치가 불명확하면 `python metamorph/tools/source_slice.py --all --find 'function fieldAtlas(' --limit 6`부터 실행. HTML과 실제 연결된 JS/CSS만 내부 탐색하고 전체 파일 합산 최대 6개 발췌(각 240자) 및 파일별 히트 수를 출력한다. 이후 --file/--lines로 필요한 파일만 조회한다.
- `--all --stats`는 런타임 파일별 문자 수를 확인한다. 전체 코드 출력이나 실제 토큰/한도 측정이 아니다. 전체 렌더 파일을 다시 모델에 붙이지 않는다.

## L6a Vite 후보
- metamorph/에서 Node 22.12+와 npm install 후 npm run build. dist는 생성물이고 공개 main 배포 대상 아님. npm run preview 후 /index.html. npm run dev는 스테이지 스냅샷을 제공하므로 소스 수정 후 재시작한다. 기존 classic script를 무작정 type=module로 바꾸지 않는다.
- 빌드 결과 byte-identical 검사와 `python tests/a1_regression.py --candidate-dir dist` 브라우저 검사를 먼저 통과해야 한다. Vite 호환 브리지는 번들링/TS 전환 완료가 아니다.

## L6b TypeScript 경계
- `npm run typecheck`는 core/math.ts만 엄격 검사한다. `npm run build`는 dist/core/math.js에 컴파일된 실제 계산을 넣고 1,692조건 비교한다. 원본 core/math.js는 호환 소스로 보존한다. 수식 변경은 두 소스의 동등성 및 실제 브라우저를 검증해야 한다.
- TS 실제 적용을 확인할 때는 dev 스냅샷이 아닌 npm run preview의 dist를 사용한다. 나머지 엔진은 아직 classic JS.

- L6c: ui/input-geometry.ts의 세 순수 함수를 dist/ui/combat-input.js에만 적용. 기존 DOM/시전 코드는 유지. `npm run build`로 1,601조건과 기존 입력 10 스냅샷 비교. dev 스테이지는 호환 JS, preview는 컴파일 적용 dist.

- L6d: ui/hud-math.ts의 5개 표시 계산 함수만 dist/ui/hud.js에 적용. DOM 갱신 및 캐릭터별 수치는 기존 JS. npm run build로 4658개 표시 계산 비교 및 기존 테스트 유지.

## L6e 재현 빌드 및 컨텍스트 측정
- Node 22.23.5 및 커밋된 package-lock.json으로 `npm ci` 후 `npm run build`. 의존성을 변경하는 작업 외에는 lock을 재생성하지 않는다. CI는 같은 설치에서 두 번 clean build한 dist 파일 해시를 비교한다.
- `python metamorph/tools/context_probe.py`는 5개 함수 위치 조회 결과 + 해당 JS 파일 전체를 읽는 경우의 문자 수를 A12 전체 HTML 대비 비교한다. 같은 작업 완료에 필요한 실제 토큰, Codex 한도, FPS를 측정한 것이 아니다. TS 수정 시 대응 TS 파일과 실제 빌드 경계도 확인한다.

## L6f Pages 리허설
- npm run build 이후 `python metamorph/tools/pages_preview.py --report /tmp/origin-pages-preview.json` (Playwright Chromium 설치 필요). 임시 Git snapshot에 dist를 Origin 경로에만 덮고 해시/서브경로/PWA 검증. 실제 Pages 배포 아님. 배포 설정이나 브리치 파일을 임의 변경하지 않는다.

## A12-L6g 이후
- 짧은 재개 요청에서는 AI_RESUME.md의 현재 작업·검증 SHA부터 확인. 필요할 때만 REWORK_HANDOFF.md의 해당 배치와 MODULARIZATION_PLAN.md의 세부 근거를 조회. 컨텍스트 절감은 검수 생략을 정당화하지 않는다.
- A13 의도적 품질 변경은 A12의 exact reconstruction/픽셀 동등성 테스트와 구별한다. 기존 검증 SHA 및 검사 보존, 승인된 변경만 새 회귀 기대값에 반영. 실제 공개 TS 배포와 소스 호환 배포를 구분한다.
