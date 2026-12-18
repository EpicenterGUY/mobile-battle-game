# BREACH AI 재개 카드 · 공개 B312 · 활성 후보 breach-b313-c-batch (04U·04U-V 통합 완료, 활성 HEAD는 `git ls-remote --heads origin breach-b313-c-batch`) (병렬: breach-b313-fx d77111b · breach-b313-difficulty-p6 94062f0d · breach-b313-title b724fe2) · 실기기·소유자 검토 전 병합·공개 금지

## 2026-12-18 · C-RETURN 02 급반전·저속 접지 시범 · Dot 독립 검수 대기

- 시작: 로컬·원격 `claude/fervent-carson-29qgla` a1114d2f(활성 후보 544d883e보다 04U 배포 인수인계 1커밋 앞섬, 미통합 유지). Codex Sites v9(게임 aa17983a, 사이트 소스 2ddd89e0, 소유자 전용) 배포 완료는 사용자 전달 사항이다. 실제 배포 주소 전투 재검증은 터널 오류로 미실시다.
- 게임 `598dfe903fabf0db11cfd7d40313c5090e25ca90`(1차 b86416ad, 대시·넉백 보정), 도구 82b3cc4(gait_review/return02.py·return02_film.py). [보고서](evidence/c-return-walk/02/README.md). 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`. 변경 파일은 breach/index.html뿐이다. legacyLegPose·c3HeavySole·physics 한 줄(b322LegDir)이 바뀌었고, 이동·충돌·전투·a.walk·투사체는 그대로다.
- 결과:
  - 급반전 무릎 최대 리퍼 17.93→3.32, 캘리버 20.46→4.17, 텍톤 19.73→8.62px(A→D 6.35/4.06/6.98). 2프레임 8px 원복 0.
  - 중장 8인 35% 양발 비접지 0, 저속 디딤 P95 0, 정속 고정 디딤 100% 보존.
  - 리퍼 무릎 골반 초과 0, 무릎 P95 6.26 **목표 미달**.
  - 70인 140회 반전 10px 초과 73→11, 전투 기록 동일.
  - full 27/27(82b3cc44 clean), 피해 206/206, 글레이셔 72조건, 대표 8인 48/48, 이동 사격 4/4, vshake 동일, 70인 보행·파지 회귀 통과, B290 단독 통과(간헐 미해결).
  - 원격 CI 0건(이 브랜치는 후보 워크플로 대상 아님). 실기기·실제 아날로그 입력·청취·장시간 미검증.
- 신규 대기열: 글레이셔 평타 떨림(b258StaffGrip 발사·복귀 전환 후보, 미확정). 아스트레아와 함께 연속 평타 관절·파지 검사를 후속 공격 모션 개선 대기열에 둔다. 리퍼 무릎 P95, 가벼운 체형 저속 고정 디딤, 70인 잔여 8명 반전은 C-RETURN 03~04로 넘긴다. 기존 F-01, B290, SW, 난전 가림, 04U-V 도구 잔여 5건, 승인 이력 유지.
- **정지** Dot 독립 검수 대기. 활성 후보 통합, Sites 배포, 공개판 병합, 최종 S, F-01, C-RETURN 03은 별도 승인 전 미착수.

## 2026-12-18 · C-FX 04U 비공개 Sites 배포 시도 · 미배포, Codex 인수인계

- **배포하지 않았다.** Claude 환경에 기존 소유자 전용 Sites 도구가 없고(아티팩트 도구의 옛 d74f842는 별개 저장소), 승인대로 우회·신규 사이트 없이 중단했다. Sites는 v8(게임 435b6bca) 그대로다. 접근 권한·주소·공개 설정 변경 없음.
- 기준: 활성 `breach-b313-c-batch` HEAD 544d883e, 게임 `aa17983a`, 통합 CI 50342300911 성공. 이 문서 커밋은 `claude/fervent-carson-29qgla`에만 있고 활성 후보에는 아직 없다(이번 승인 범위 밖). 활성 후보 반영은 별도 빨리 감기 승인이 필요하다.
- 산출: [배포 인수인계](evidence/cfx-glacier/04u-deploy/HANDOFF-CODEX.md) · 직접 실행 [stage](evidence/cfx-glacier/04u-deploy/direct-stage.json)·[단일 HTML](evidence/cfx-glacier/04u-deploy/direct-standalone.json) · 도구 glacier_04u_direct.py. CFX04U-Deploy.zip(1,991,974바이트, SHA-256 `c442833262408e67f74f8e7cc5ca6c3ed8fe5f1e5b0fb32f9462753813f74db8`): stage/ 25개 파일, 단일 HTML, SHA256SUMS 26개(압축 해제 후 전부 OK), MANIFEST, 인수인계, 직접 실행 결과.
- 로컬 직접 실행(배포 환경 아님): 4화면(PC 키보드·360·접힘·펼침 터치)에서 배지·검수 패널·글레이셔 즉시 연습·전투 시계·일반 Q 1/3→3/3(반경 160/115/75)·초월 Q 1/4→4/4(마지막 75)·저장 쓰기 0·오류 0, 리퍼·캘리버·텍톤 재선택 통과. 충전·쿨다운·초월 플래그는 상태 보조, 키/탭은 실제 입력. 런타임 25개 중 23개 aa17983a와 동일, index.html·storage.js는 검수 후보 변환만 다르며 되돌리면 원본과 일치.
- 다음 작업은 Codex의 Sites 갱신(v9 예상)과 소유자 라이브 확인이다. 배포 후 Sites 버전·주소·사이트 소스 SHA·확인 결과를 이 카드에 기록한다. 04U-V 신규 잔여 5건, F-01, B290, 서비스 워커, 난전 가림, 보행·관절, 1·2타 잔여·3/4 외곽 조각 제안 유지. 제작 A 후보 유지, 게임 코드·공개판·권한·FX·C-RETURN 02 미착수.

## 2026-12-18 · C-FX 04U·04U-V 활성 후보 통합 · Dot v11 반영, 제작 A 후보 유지

- 소유자 승인으로 `breach-b313-c-batch`를 ffe3a70e → `16a94d48309332ee956483405dd319f9e6d20bfa`로 **빨리 감기만** 갱신했다(+8/-0 재확인, 강제 push·재작성·충돌 해결·main 병합 없음). 실제 게임 `aa17983a4a6ce4859eb57c3f8923d3ae90548321`, 런타임 27개 파일(stage_candidate 25 + fx-b285.html·sw.js) 바이트 일치. 이 통합 기록 커밋이 이후 문서 HEAD이며 확인은 `git log -1 --format=%H -- breach/AI_RESUME.md`.
- Dot v11 독립 재검수 완료: 일반·초월 Q 위험선 구분 확인, 추가 FX 수정 없이 통합 권고, 델타 검사 결함 해결, 대표 8인 렌더 간헐성은 품질 고정 조건에서 해결. 제작 A 후보 유지. 최종 등급·공개·Sites 갱신 없음.
- 원격 경량 검사: 통합 push가 비문서 파일(breach/tools, breach/tests)을 포함해 후보 워크플로가 자동 실행됐다. [실행 50342300911](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50342300911) 대상 16a94d48 push, syntax 프로필 `Run candidate checks` **success**, 요약 아티팩트 breach-syntax-50342300911-1(955바이트). 브라우저 설치 단계는 수동 full 전용 정책대로 생략됐다. 원격 full·브라우저, 실기기·청취·장시간은 미검증. 이 문서 커밋은 문서만 바꿔 후보 워크플로가 걸리지 않는다. 권한·정책 변경 없음.
- **신규 잔여 검수 항목(이번에 수정하지 않음)**
  1. glacier_04u_delta.py: 기준·후보 양쪽 프레임 배열의 공백(빈 frames) 검출 없음.
  2. 기록 행의 b258Ult 각도·수명 변조를 검출하지 못함(좌표·반경·단계·개수·생성 수명 중심).
  3. 공통 촬영 도구(glacier_04s_frames.py·glacier_d03.py·b312 동작 조사 등)의 적응형 품질 b124zPerf.level 표준화 필요. 현재 고정은 glacier_04uv_iso8.py에만 있음.
  4. 초월 4/4타 t266 부근 꼬리 반전(2틱 간격 3.1px 1회) 실기 확인.
  5. 초월 상태 아이콘(b321 태그) 귀속은 04uv 촬영에서 미계측.
- 기존 대기열 유지: F-01 동작 감소 적중 차이, B290 간헐 실패, 서비스 워커 재연결, 360px 난전 무기 가림(E 중앙·2타 아군 참격), 보행·관절(C-RETURN 02), C-FX 05, D-04·05, 04U 정정 항목(1·2타 다음 범위 밖 2% 미만 잔여 t+36/43), 3/4타 외곽 조각 수정 제안(미적용).
- **정지** 비공개 Sites 갱신, 공개판 배포, 추가 FX 수정, C-RETURN 02 및 후속 개발은 별도 승인 전 미착수. 다음 입력은 사용자 지시다.

## 2026-12-18 · C-FX 04U-V 검증 신뢰성 보강 · 제작 A 후보 유지, Dot 독립 재검수 대기

- 브랜치 `claude/fervent-carson-29qgla`(시작 7bc1fb79, breach-b313-c-batch ffe3a70e 직계, 활성 후보 미갱신). 검수 게임 `aa17983a` 그대로: 런타임 27개 바이트 일치. 도구 2d793c1(델타·계측) · 50446ee(초월 촬영·전 수명·8인). [04U-V 보고서](evidence/cfx-glacier/04uv/README.md). 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`.
- 델타: 이전 도구가 같은 좌표·반경 연출을 합쳐 초월 4타 삭제·지연·3타 복제를 통과시킨 결함을 재현했다. browser_b313_glacier.py에 객체 단위 생성·제거 기록(읽기 전용)을 추가했다. 새 glacier_04u_delta.py는 72조건 집합을 강제하고, Q를 생성 순서대로 하나씩 비교하며, 승인 수명과 그에 따른 표시 지속만 허용한다. 실제 04T→04U 72조건·Q 128개 통과, `--self-test` 합성 실패 17/17 거부.
- 초월 Q: 360·접힘·펼침·저품질+동작 감소, 아군·적군 촬영. 타격 t30·87·90·150·204, 대상 상태·경고·필드 전 프레임 동일. 3/4 외곽 조각 t+31~42, 링 밖 면적 최대 49 월드px²(거리 아님), 거리 최대 12.5 월드px(360에서 7.5 CSS px), t+43~53 경고선만, t+54 재결빙. 04U 정정: 1·2타 다음 범위 밖 2% 미만 잔여가 t+36/43까지 남는다. 두 항목 모두 수정 제안만 남겼다(미적용). 전 수명 레이어 통과, D-03·접점 통과, 0~270틱 vshake 일반 0.06·초월 0.06/0.03(04T 0.10/0.09/0.02, 기준 이내). 초월 4/4 꼬리 3.1px 반전 1회 신규, 층 shake 증가 기록.
- 8인 간헐성: 원인은 적응형 품질 단계 b124zPerf.level(실제 프레임 비용 기반)이 프로브 렌더 밀도를 바꾸는 것. performance.now 고정·단계 고정에서 0, Date.now·시드 고정에서는 재현. glacier_04uv_iso8.py(단계 고정, 발견 단계 기록)로 6/6 비교 48/48. 다른 render() 기반 촬영 프로브의 같은 위험은 미해결로 남긴다.
- 검증: 로컬 full 27/27(50446ee7, dirty=false), 공개 B312 피해 206/206. **원격 CI 0건**(정책 불변). 실기기·청취·장시간 미검증. CFX04UV-Lite.zip 1,622,165바이트 SHA-256 `e11532b4145bbab9e60de9fcb6836adf7f9339eefbe0440b475e59bf68a10ec4`(초월 비교 영상 정상·¼속도, 시트 4장, 보고서, 델타·자체시험·8인 결과). 실행 HTML은 04U의 Glacier-aa17983a.html 그대로(런타임 불변).
- **정지** Dot 재검수 대기. 3/4 외곽 조각·1·2타 잔여의 혼동 여부와 수정 제안 채택은 승인 후에만 진행. 빨리 감기 통합·배포·병합·C-RETURN 02·보행·기타 대기열(F-01, B290, SW, 난전 가림) 미착수 유지.

## 2026-12-18 · C-FX 04U 글레이셔 Q 시간 완급 · 제작 A 후보, Dot 독립 검수 대기

- 시작 `breach-b313-c-batch` ffe3a70e(기준 게임 435b6bca). 세션 제한으로 커밋은 **`claude/fervent-carson-29qgla`**에 push했다(ffe3a70e 직계, breach-b313-c-batch 미갱신). 최종 게임 `aa17983a4a6ce4859eb57c3f8923d3ae90548321`(1차 08ffc2b2, 흔들림 교정 4b4037e0), 도구 2cb3fe6. [04U 보고서](evidence/cfx-glacier/04u/README.md). 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`.
- 게임 변경: b285-fx.js(Q 경과 초 기반 타격·유지·해제, 수명 표 B322_ICE_LIFE/CHIP), index.html 3곳(수명 참조·3타 파편 0.45초·Q 후면 감쇠 위임), fx-b285.html(실험실이 실제 수명으로 그림). 1·2타 0.48초, 3타·4/4 0.56초, 3/4 0.44초. 타격 구간은 04T 속도 그대로. 피해 t30·90·150, 반경 160→115→75, 상태·입력·판정 불변.
- 측정: 판독 ≥35% 구간 1타 8→11·2타 9→13·3타 32→46틱, 정점 질량·밝은 픽셀 모두 04T 이하. 다음 범위 밖 띠(≥2%) 19→22~24틱, t+24 전 소멸. 1차의 Q 4틱 vshake 0.06과 첫 full 실패(fx-b285 End 미표시)를 교정·기록했다.
- 검증: 로컬 full 27/27(dirty=false), 전투 72조건 b258Ult 수명 외 일치, 공개 B312 피해 206/206, vshake 4틱 Q 0·E 0.13(기존)·2틱 0, 레이어 64/구멍 0, 접점 7조건 동일, B290 단독 통과, 4화면 즉시 연습·저장 쓰기 0. 대표 8인은 48/48 2회·40/48 2회이며 같은 8개가 04T끼리도 바뀌는 프로브 간헐성(원인 미확인). **원격 CI 실행 없음**(이 브랜치에는 후보 워크플로 미적용). 실기기·청취·장시간·원격 브라우저 미검증.
- 전달물(저장소 밖, 세션 scratchpad에서 사용자에게 전달): CFX04U-Lite.zip 2,554,605바이트 SHA-256 `69480e4ccbd1e172dd764eefec279a32b313e9956c91fe0c8e0f3fd68038ed3c`. Lite-1x.mp4(정상)·Lite-quarter.mp4(¼속도)·Glacier-aa17983a.html(SHA-256 `233b9a38…2a31`)·README·정지 시트 3장·SHA256SUMS. Sites 갱신 없음.
- **정지** Dot 독립 검수 대기. 검수 포인트: 1·2타 유지 결정(불투명도 .58)의 360px 판독성, 세 타격 리듬 차이, t+9~24 이전 범위 잔광 오인, 3타 여운 0.56초 과다 여부. C-RETURN 02, C-FX 05, D-04·05, F-01, 배포·병합·최종 등급은 별도 승인 전 미착수. 04T 이전 대기열(E 무기 가림, 동작 감소 적중 차이, B290, SW) 유지.

## 2026-12-18 · C-FX 04T 글레이셔 Q 선명도 · 제작 A 후보, 검수 대기

- `breach-b313-c-batch` 시작 f2f38c0c, 기준 게임 52cd8b97. 최종 게임 `435b6bca5b0e1fda0418b230d3667c4984f52725`, [비교·검수 보고서](evidence/cfx-glacier/04t/README.md) `c5b927e6b7a47bddd7b1da9ccdf3db796e41a5fa`. 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`. 도구 변경 없음. **게임 변경은 breach/b285-fx.js 한 파일**이다. index.html 마지막 커밋은 04S이므로 stage_candidate.py 사용 시 `--sha 435b6bca --label 'C-FX 04T' --review glacier,reaper,caliber,tecton`을 명시한다.
- 1·2타의 심부·모서리와 굴절 띠, 3타 하단 파쇄를 인물 뒤에서 강조했다. 첫 시안 8b7bda6c의 Q 4틱 흔들림 0.21 실패를 보존했다. 정점부터 감쇠하도록 고쳐 4틱·2틱 모두 0. [최종 경량 CI 50317189638](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50317189638) 성공. 로컬 full 27/27(미추적 증거로 dirty=true, 코드 일치), B312 피해 206/206, 글레이셔 72조건, 8인 48개 일치. 실기기·청취·장시간·원격 브라우저 및 full 미검증.
- 사용자 전달 Dot v8 04S 독립 검수 완료. 비공개 Sites v7은 소유자 전용 04S 유지. 04T 배포·최종 승인 없음. CFX04T-Lite.zip 2,608,605바이트 SHA-256 `81b94ddbcc0d6309f55bcde6a79e2f921c7f87641640998bbdfacdfc141cb7ed`.
- 재개 시 원격·로컬 대조 후 이 절과 04t 보고서 기준으로 360px Q 타격·무장 해제 식별성과 정상 속도 피드백을 먼저 확인한다. 04T 독립·사용자 검수 대기. E 중앙 무기 가림, F-01 동작 감소에 따른 적중 차이(글레이셔·아스트레아·스위치백), B290 간헐 실패와 기존 대기열을 보존한다. 별도 승인 전 F-01, C-RETURN 02, C-FX 05, D-04·05, 배포·병합 금지.

## 2026-12-18 · C-FX 04S 글레이셔 · 구현·계측 종료, Dot 및 사용자 검수 대기

- 활성 `breach-b313-c-batch`. 재개 시 원격·로컬 모두 `aeaece07e1afdc8ba8347b66091eb0162afe57ce`, 미추적 04s 경량 CI 증거를 보존했다. 이전 게임 `cdfe2beb` → 게임 `52cd8b977604e8b898b3f85569cfe22619d0cef2`, 도구 `aeaece07e1afdc8ba8347b66091eb0162afe57ce`, [증거·Dot 보고서](evidence/cfx-glacier/04s/README.md) `87521d89bb4583d17e4f25f6b3f3327146f08f2e`. 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인. 게임·도구 이후 런타임 변경 없음.
- 사용자 전달 기준으로 D-03 Dot 독립 검수 완료, 관리대장 v7 반영. v7 원본 대조는 미실시. **04S 제작 A 후보, 진행·최종 승인 대기**. 36 텍톤·35 캘리버·19 리퍼의 A+ 진행 승인과 잔여 대기열 유지.
- index.html과 b285-fx.js에 SPACE 발동 틱 지팡이 자세·양측 냉각·실제 둔화 표식, E 중앙 전경 절제, Q 경계 전환과 대상별 무장 해제 연결을 반영했다. glacier_04s.py와 glacier_04s_frames.py로 좌우 자세·발사점·실제 표시 귀속을 대조했다. 도구와 게임 커밋을 다시 적용하지 말 것.
- 로컬 full 27/27, 공개 B312 피해 206/206, 글레이셔 72조건 14,524틱, 대표 8인 48/48, 4화면 입력·즉시 연습 통과. SPACE ±111 적중, ±112 미적중. Q t90 3명 제어, 연속 표본 t150 신규 제어 0·파편 3. [원격 경량 26/26](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50227491396). 원격 full·브라우저, 실기기·청취·장시간 미검증. B290 단독 통과에도 이전 f74 간헐 실패 유지.
- 360px E 아군 템페스트 참격이 중앙 무기를 일부 가린다. 공통 순서는 유지. 이동 t40 기존 팔꿈치 도약 잔존. 동작 감소가 b258StaffGrip을 거쳐 발사점을 약 6.3px 뒤로 옮겨 평타 t18→19, SHIFT t16→17. 전후 동일한 기존 전투 의존성이며 판정 변경은 별도 승인 대상이다. SW 재연결 문제도 유지.
- 별도 전달물 CFX04S-Dot.zip SHA-256 `29db2da66cf426f0dd09b7e3b4b0ed730b74f335aff8ccb152f3842539ed9d66`. 내부 SHA256SUMS.txt, 원본, 정상·¼속도 영상, Glacier-52cd8b97.html 포함. HTTP 즉시 연습에 글레이셔 기본 및 이전 3인 유지. 관리형 브라우저 file 직접 접근은 차단. 기존 Sites는 갱신하지 않았다.
- **Claude Code 재개점** · git status --short --branch, git rev-parse HEAD, git ls-remote --heads origin breach-b313-c-batch 확인 후 이 절과 04s 보고서만 먼저 확인한다. 다음 입력은 Dot·사용자의 360px EM t8·13, 두 진영 QM t89~99·149~150, SPACE 식별 피드백이다. 새 승인 전 후속 구현·배포·병합 금지. C-RETURN 02, C-FX 05, D-04·05, B290, SW, Sites 모두 보류. 공개 B312 및 병렬 후보 보존.

## 2026-12-18 · D-03 종료 · Dot 독립 검수 대기

- 활성 `breach-b313-c-batch` 시작 46ba6b0c 원격·로컬 일치, 미커밋 0. 게임 `cdfe2beb1b683bbe87b420399c17ac237b23f5b1` 그대로다. 심층 도구 969febbd, 재연결 구분 6efbdcb7, 최종 도구 `74acbf0a1d35408b9df1431d2d43528ca2a778b5`. 문서·증거 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인한다. [Dot 보고서·실행법·좌표](evidence/d03/README.md).
- D-02 원격 경량 50221490486·50221904972 각 26/26. 브라우저는 로컬만 실행했다. 자체검사 5/5, 온라인 재기동 4화면×2와 열린 탭 재연결 4화면 통과. 초기 PC buildCheck 실패는 원인 미확정이다. 글레이셔·보행 각 2회 재현. B290 실시간 단독 f74에서 2.717px 실패, 동시 2건 통과, 미해결. 원격 브라우저·full, 실기기·청취·장시간 미검증.
- 글레이셔 제작 A 유지. SPACE 반경 100, 5시점 손 좌표 대기와 동일. 360px E 가림 및 Q 2→3 경계·무장 해제 귀속 사용자 검수 대기. 저속 일반·혼합 접지 209·219·166쌍, 고정 0쌍 미계측. 반전 최대·왕복 기록 보존. 기존 승인·백업·공개 B312·병렬 후보·배포 유지.
- **정지** D-03 검수 도구만 완료했다. 다음 시작점은 사용자 및 Dot 검토 결과 확인이다. C-FX 04S·C-RETURN 02·C-FX 05·D-04·D-05는 별도 승인 전 미착수다.

## 2026-12-18 · D-02 최종 종료 · Dot 08:00 독립 검수 완료

- 활성 `breach-b313-c-batch` 재개 시 원격·로컬 6f938e8e 일치, 미커밋 0건. 실제 게임 `cdfe2beb1b683bbe87b420399c17ac237b23f5b1`과 기존 배포 상태 유지. 이번 종료 커밋은 문서만 변경했다.
- [D-02 최종 보고서와 D-03 제안](evidence/d02/README.md). 기존 원격 경량 50106881385·50107444008 각 26/26 성공, 증거 e86952b1·문서 6f938e8e 각각 실행 0건. 재실행 없음. 원격 브라우저·수동 full 미실시, B290 트라이곤 간헐 실패 미해결.
- Dot 추가 판독 기준을 반영했다. 35% 저속 고정 디딤 0쌍은 미계측으로 유지한다. 급반전은 P95, 최대 이동량과 해당 프레임, 순간 왕복을 함께 확인한다. 기존 전진·후진 유효 표본과 구분한다.
- **정지** D-02 완료. 별도 승인 전 D-03·C-FX 04S·C-RETURN 02·C-FX 05에 착수하지 않는다. 글레이셔 제작 A 유지, 최종 등급·공개 배포는 사용자 승인 대기.

## 2026-12-17 · D-02 GitHub Actions 정상화 · 작업 종료

- `breach-b313-c-batch` 시작 513c9563, 게임 `cdfe2beb1b683bbe87b420399c17ac237b23f5b1` 유지, 기존 시각 증거 a853d6bc. 클라이언트 55개 변경 0, SHA-256 `6a2beb4166f127b330c9d1718b26079b144f49ca2968ec5de286f1105ee16f7b`. main B312 및 병렬 후보 유지. 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인한다.
- [D-02 보고서](evidence/d02/README.md) · 도구 be75a33c [50106881385](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50106881385) 성공 26/26, gh 2.46 수집기 호환 f8e1f65a [50107444008](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50107444008) 성공 26/26. 두 실행의 ZIP·대상 SHA·공개 요약 검증. 증거 e86952b1 push 0건. 문서와 증거만 바꾸면 경량 실행을 제외한다. 최초 --slurp 오류를 페이지별 JSON으로 해결했다. 로컬 합성 실패 exit 17 전파, 이후 1개 미실행. 원격 실패·취소 유도는 미실시.
- 기존 main 등록 dev-helper에서 후보를 지정한 사용자 승인 수동 full만 허용한다. 이번에는 실행하지 않았다. main 변경·자동 병합·공개 및 비공개 배포 없음. D-02에서 B290 미실시, 간헐 실패 원인 미확정 유지. 실기기·청취·장시간 미확인.
- Dot v6 전달 사항과 D-01 1차 조사 완료를 [관리대장](HERO_STANDARD_AUDIT.md)에 반영했다. 글레이셔 제작 A 유지, E 가림과 Q 중앙 위험 면 개선 확인, 일반 FX 사용자 육안 확인. 360px 난전은 사용자 검수 미완료. 평타·SHIFT 보존, Q 2→3타 전환과 밀집 무장 해제 귀속, SPACE 냉각 배출 발동 모션·방출·범위·둔화는 별도 후속 검수. C-RETURN 02는 급반전 관절과 저속 접지부터 검토하고 교대 주기는 그 뒤에 다룬다.
- **정지 지점** 사용자와 Dot의 D-02 결과 검토 대기. D-03·C-FX 04S·C-RETURN 02·C-FX 05 자동 착수 금지. 글레이셔 최종 승인과 공개 배포는 사용자 결정 사항이다.

## 2026-12-17 · Dot v4 후속 · 글레이셔 04R + C-RETURN 01

- 활성 `breach-b313-c-batch`. 기준 문서 acc13061, 게임 1c994bde. 새 실제 게임 `cdfe2beb1b683bbe87b420399c17ac237b23f5b1`. index SHA-256 `3f1901184aa05e6cfa82ac974d5656d991fd129ac2b3092386b45e15ffd70ffc`, b285-fx.js `2c768328abee0d99a4dd338d8b9c029e15e76f1b7cc204eccc1e4f9da93761eb`. 도구·[Dot 검수 기록](evidence/cfx-glacier/refine/README.md) a853d6bc77bf30445175c7c7ed4746b6277df9f9. 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`. a853d6bc push workflow 0건, CI 실행 ID와 성공 결론 없음. 공개 B312 및 병렬 후보 보존.
- b320IceBehind와 drawB285Effect가 E·Q 장식을 인물 뒤에 그리고 위험 경계와 무장 해제 표식을 앞에 남긴다. Q 예고와 타격은 실제 반경 안의 중앙까지 연결한다. 피해·시간·상태·입력·이동·보행 코드 불변. 평타·SHIFT 전체 JPEG는 일부 차이가 있어 단독 레이어 64쌍을 따로 검증해 일치했다. 360px 난전의 다른 공격과 이름표 일부 가림은 남는다.
- clean full 27/27, B312 피해 206/206, 72조건 14,524틱, 3,108 프레임 쌍, 추가 피해·무장 해제 7/7, 기존 8인 좌우 48쌍 일치. 4틱 vshake 모두 0, 2틱 E 0.13 외 0. B290 단독 통과, 동시 실행 간헐 실패 미해결. 원격 인증 플레이·실제 Fold7·청취·장시간 실전 미확인.
- [C-RETURN 01](evidence/c-return-walk/01/README.md) 70인 설정 재확인. 3인 전후 2,250쌍, 중장 8인 디딤 785쌍. 70인 전체 실측은 미실시. f241→242 급반전 무릎 이동과 텍톤 저속 접지, 리퍼 무릎 상승이 남았다. 02 수치는 제안이다. 주기만 감속하지 않는다.
- 소유자 전용 breach-private v6 배포 성공·활성. 동일 주소는 Sites current_live_url 참조. 사이트 소스 723fb4c78aebe2f73dbc999a59cbfb4bad162050, 런타임 25개 일치. 글레이셔 기본과 리퍼·캘리버·텍톤 즉시 연습 20회, 일반 진입·복귀, 모사 멀티터치, 저장 쓰기 0 확인. /workspace/round8에 단일 HTML, ZIP, 양쪽 과제별 영상 2종, Dot-review.zip 보관.
- **다음 한 가지** 사용자와 Dot이 360px E와 적 시점 Q 중앙·아이콘, 급반전 연속 장면을 검수한다. 글레이셔 제작 A 유지, 독립 재검수·실전 재미·진행 및 최종 승인 대기. 텍톤·캘리버·리퍼의 A+ 진행 승인 유지. C-FX 05·보행 02는 승인 대기. 이후 잔여 관절·파지·취소, D → E1 → E2 → E3 → F 유지.

## 2026-12-17 · C-FX 04 글레이셔 · 1c994bde 검수 대기

- 활성 `breach-b313-c-batch`의 실제 게임 `1c994bde570e0c4f01e395b19d4a4a3f884c4710`. index.html SHA-256 `eef21882f022624abc7f7388ec691f945a587554b27026a97bc2e1397020b030`, b285-fx.js `e5f248cadd50199d22eb4811a2f2af9be7bfa90182c6ed5f29b75c50533fd01b`. 캡처 도구 d0d8c93d, [검사 도구·전후 비교](evidence/cfx-glacier/README.md) c8726beed39d475bde53f9e338a6d986fea44005. 최신 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인한다. c8726bee push workflow 0건. 공개 B312 5f67d39c·병렬 3개 유지.
- 리퍼 ca1850a9 독립 정지 6종 A+ 및 진행 승인. 텍톤·캘리버·리퍼의 진행 승인과 최종 S는 구분한다. 글레이셔 제작 A, 독립 평가·실전 재미·사용자 진행 및 최종 승인 대기.
- 복구한 6636f2fd의 빙정 탄축, 캡슐 파열, E 결정 단면·균열, Q 단계별 수축과 중앙 시야, 저품질·적아 표시를 유지했다. b66h2bImpact에서 추가 피해 조건만 쓰면 전량 흡수 때도 파편이 나와 3타 + 추가분 + 실제 HP 감소로 제한했다. 무장 해제 성공 표시와 분리하고 기존 FX 슬롯도 보존했다. 전투·보행 변경 없음.
- 최종 clean 게임 full 27/27, 공개판 피해 206/206 동일. ca1850a9 대비 72조건 14,524틱 일치, 3,108 프레임 쌍 숫자 겹침 0. 7조건 효과 분리, 발사·직격 각 6방향 표본 최대 각도 오차 π→0. vshake 기본 4틱 모두 0, 2틱 E 0→0.13 이외 0. B290 단독 통과, 과거 동시 실행 실패 원인 미확정. 조건 보강 전 8인 48장 일치·이동 사격·피격 후속타 검증은 [증거](evidence/cfx-glacier/README.md)에 분리했다. 70인 관절 재측정 없음.
- 소유자 전용 breach-private v5 배포 성공·활성, 사이트 소스 1c9b18b69fe65b2ebe2d3fe7d1adb38fd7c115d5. 동일 URL은 Sites의 current_live_url에서 확인한다. 25개 런타임 대조, 로컬 배지·일반 시작·복귀·글레이셔 기본·리퍼·캘리버·텍톤 즉시 연습 20회, 저장 쓰기 0, 접힘·펼침 이동+E와 Q 3타 확인. 원격 인증 플레이·실기기·청취·장시간·원격 CI 성공 미확인. /workspace/round7에 단일 HTML·게임 ZIP·영상 2개와 검수 ZIP 보관.
- **다음 한 가지** 소유자가 글레이셔의 모바일 Q 3타 파편·무장 해제와 E 표적 가독성을 직접 검수한다. 피드백과 진행 승인 전 C-FX 05 미착수. 이후 루베르·세라프 비교 → C-RETURN [조급한 공통 보행 우선](evidence/c-return-walk/README.md) 및 잔여 관절·파지·동작 → D 우클릭 → E1 기본 전투·일반 스킬 → E2 변질 280 → E3 초월 70 → F 종합 검증. 보행은 일괄 감속 없이 보폭·주기·접지를 함께 검토한다.

## 2026-12-17 · C-FX 03 리퍼 재검수 · 진행 승인 대기

- `breach-b313-c-batch` 게임 `ca1850a99e8c7dbf7112e9951073587fb2f72c7b`, index SHA-256 `d403b63b567ca65e67be7f4c636901c1ebafc4459125577243f1de0648be1b6f`. 검사 도구 7bc26558, [비교 이미지와 측정 기록](evidence/cfx-reaper/refine/README.md) f80e48cf. 이후 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인한다. f80e48cf push workflow 0건, CI ID·성공 결론 없음. 공개 B312와 병렬 브랜치 보존.
- 직전 a1f8058a는 독립 GitHub 이미지 6종 검수 A 후보. 새 후보는 제작 A 유지, 독립 육안·실전 재미·사용자 진행 및 최종 S 승인 대기. 텍톤·캘리버 진행 승인과 C-RETURN·공통 UI·E1 대기열은 아래 이력대로 보존한다.
- 리퍼의 b313ReapBlade에서 낫 끝 연결, 짧은 교대 베기, 회수 갈고리, E 상승 날과 먼저 사라지는 절단면을 구분했다. b318GroundInk는 조준 공간에서 발밑 플랫폼 아래 장식만 감쇠한다. b279Art·b313HarvestFinish의 두 날 → 수렴 → 교차 절단에서 보조 원호를 줄였다. 영혼·회복·팀·시전 표시를 뒤로 옮기고 리퍼 피해 숫자만 기존 compactHit 경로에 추가했다. 공통 관절·판정·입력 변경 없음.
- full 27/27, 공개 피해 206/206, 168건 11,412틱·접점 72건 동일. 파지 1,100점 누락 0, t10 취소·t22 피격 시 t18 피해 유지. 텍톤 E·Q 48건과 기타 렌더 24쌍 동일, 캘리버 이동 사격 5/5 동일. 지면 감쇠 첫 시안에서 평타·E vshake 0.60·0.32 실패. 회수와 소멸 순서를 바꾼 뒤 표준·60Hz 모두 네 공격 0. reaper_hierarchy.py 독립 렌더 72표본에서 실제 경계와 95 점선 유지. 접힘 CRIT · 44 환산 폭 106.62 → 69.97 CSS px. 70인 전수 재측정 없음.
- B290 트라이곤 동시 실행을 두 프로세스씩 세 쌍 시험했다. 수정 전 a1f8058a에서 1/6회 공중·착지 발 간격 0.8834로 기준 >4 실패 재현. 후보 동시 6/6, 단독 1/1 통과. 원인은 미확정이다. 트라이곤 코드와 검사 기준을 유지했으며 해결로 분류하지 않는다.
- 소유자 전용 Sites breach-private v4 배포 성공·활성, 사이트 소스 85317225. 주소는 같은 사이트의 current_live_url에서 확인한다. 기존 배지·일반 시작·리퍼 기본·캘리버·텍톤 재선택 유지. 검증한 런타임 25개만 배포. 로컬에서 즉시 연습 15회, 접힘·펼침 멀티터치 이동+E와 Q 세 타격, 저장 쓰기 0 확인. 원격 인증 후 접속·실제 Fold7·청취·장시간 플레이 미확인. /workspace/round6에 HTML·게임 ZIP·비교 MP4·검수 ZIP 보관.
- **다음 한 가지** 소유자가 ca1850a9의 접힘 평타와 SHIFT·E 연결, 적군 월식 수렴과 교차 절단을 재검수한다. 피드백과 진행 승인 전 글레이셔 보류.

## 2026-12-17 · C-FX 03 리퍼 · 소유자 검수 대기

- `breach-b313-c-batch` 게임 `a1f8058a828745fd72d912f95ca0ab0af016c7ee`, index SHA-256 `2bb33e50663aedcdfe5edce033c6321fe246b1d7604510cf060a5ca9398c6756`. 게임 구현 9411fc3f + E 감쇠 a1f8058a. 캡처 98de45c9, 피격 검사 및 [GitHub 비교·실측](evidence/cfx-reaper/README.md) 0864b969. 이 카드 포함 최신 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인한다. 게임과 자료 푸시 후 0864b969 push workflow 조회 0건, CI ID와 결론 없음. 공개 B312와 병렬 후보 유지.
- 캘리버 10d9ddb3은 소유자 독립 정지·연속 검수 A+ 후보, C-FX 진행 승인. 높은 조준 견착·반동 밀착은 C-RETURN, 총구와 머리 위 상태 겹침은 공통 UI 대기. 텍톤 65b9fd93의 높은 조준 Q 접점은 E1, 적군 경계선·후방 표시 밀집은 공통 UI 대기. 두 캐릭터 모두 최종 S 승인 전이다.
- 19 리퍼(reaper, 인덱스 18)만 변경. b317ScytheWake는 양손 자세의 실제 끝점을 사용한다. 별도 이력 잔상은 궤적이 겹쳐 폐기했다. b213ReapWeapon·b313ScytheSteel은 낫날의 명암과 반사를, b313ReapBlade·b213ReapArt는 평타 교대, SHIFT 회수, E 역베기와 영혼 적중을 구분한다. b66h2eHarvestWarning·b313HarvestFinish·b279Art는 월식의 타격별 위험 경계와 마지막 교차 절단을 분리한다. 평타 t18/79, SHIFT·E t0, Q t21/62/103 유지. 금속 끝을 넘는 기존 판정 구역은 날에서 이어진 효과로 표시한다.
- full 27/27, 공개 B312 대비 피해 206/206 동일. 10d9ddb3 대비 168건 11,412틱 일치. 접점 72건, 공중·피격 10건 양손 1,100점 누락 0. 리퍼·캘리버·텍톤 좌우 관절 측정 이전과 동일, 70인 최신 전수 측정 없음. 텍톤 E/Q 48건·타 캐릭터 렌더 24쌍 동일. 이동 비교 3인 동일, 실제 발사 비교는 캘리버 5/5. B290 첫 동시 실행 공중 발 간격 3.261 실패, 기준판·후보 개별 재실행 통과. 원인 미확정. E 절단면이 남던 중간판 vshake 0.50을 감쇠 수정으로 0까지 낮췄다. 표준 네 공격 모두 0, 추가 60Hz에서 SHIFT만 0.09.
- 소유자 전용 Sites breach-private v3 활성, 소스 2e92bb7f. 고정 주소는 Sites의 현재 배포 URL로 확인한다. 공개 저장소에 비공개 URL·설계 원본을 넣지 않는다. `python3 breach/tools/cfx/stage_candidate.py --out /tmp/reap-play --standalone /tmp/reap.html --review reaper,caliber,tecton --label 'C-FX 리퍼'`로 게임 커밋에서 재현. 런타임 25개 동일, 리퍼 기본·캘리버·텍톤 즉시 연습, 기존 시작·복귀, 저장 쓰기 0, 접힘·펼침 이동+E·Q 3단을 로컬에서 확인했다. 원격 인증 후 플레이, Fold7 실기기, 청취, 장시간 검증은 미확인. 영상과 패키지는 클라우드 /workspace/round5에 있다.
- **다음 한 가지** 소유자가 리퍼의 SHIFT 회수와 Q 두 번째 예고→마무리를 모바일에서 직접 검수한다. 제작 A 후보, 독립 육안·전투 재미·진행 승인·최종 S 대기. 피드백을 먼저 반영하고 진행 승인 전 글레이셔 착수 금지. 이후 C-FX 04·05 → C-RETURN → D → E1~3 → F 순서 및 미해결 대기열 유지.

## 2026-12-17 · C-FX 02 캘리버 Q 재검수 · 제작 A 후보 유지

- 활성 `breach-b313-c-batch` 게임 `10d9ddb384e343340e61bd401b9bf48c5bdccdc2`, index SHA-256 `9295f43d6e8637bcf4b81105baad8a4950d5ec2487edc322c29c27df526abb98`. 검수 도구·품질 기준 `fbfcc272`, 추가 실측 도구와 [비교 이미지·검증 기록](evidence/cfx-caliber/q-review/README.md) `fdabd1ac`. 그 뒤 이 절을 추가한 문서 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인한다. 게임·증거 푸시 후 GitHub push workflow 조회 0건, CI 실행 ID와 성공 결론 없음. 공개 B312 및 병렬 후보 유지.
- 소유자는 직전 게임 `cfa4e47b` 정지 화면을 A 후보로 평가했다. 이번 제작 평가도 A 후보. 독립 육안·전투 재미·최종 승인 대기. 캘리버의 b316CaliberFX에서 실제 열린 Q 발사 방향에 한 번의 압력 방출을 더하고 밀폐 Q 심부·외곽을 시간차로 감쇠했다. b313RangedPose는 일반 모션의 열린 Q 반동과 복귀 곡선만 조정했다. b313CaliberMeter와 currentStatus는 황동색 압력 0~3칸과 민트색 잠금·시간 막대, 개방/밀폐 초와 압력 숫자를 구분한다.
- 깨끗한 게임 커밋에서 full 27/27, B290, 공개 B312 피해 206/206 일치. 직전판 대비 88건 8,424틱 전투 기록 일치, 총구 78건 위치 오차 0, 약실·엄폐 등 30건과 이동 발사 5/5 일치. 캘리버 vshake 네 공격 모두 0. 70인 좌우 140구성 튐 10·뒤집힘 6·오류 및 팔 누락 0, 캘리버 튐·뒤집힘·파지 오차 0. 텍톤 E/Q 48건과 타 캐릭터 24장 동일.
- 높은 조준 약 76도 좌우 t0 및 t84 복귀 일치. 열린 Q의 개머리판과 어깨 기준점 거리 표본 최대 13.60 → 14.14. 반동 정점의 실제 밀착감과 총구·머리 위 표시 겹침은 추가 검수 대상이다. 정지 화면용 running=false에서 드문 시점만 뽑으면 자세 전환이 멎는다. 복귀 판정은 매 틱 렌더하는 caliber_review.py와 caliber_frames.py movie로 한다. 밀폐 Q 주변 RGB 변화량 감소는 신체 가림 비율을 의미하지 않는다.
- 비공개 Sites 기존 소유자 전용 프로젝트 v2 배포 성공. 사이트 소스 `d133c49ce0d161d2b0fe261ccaee338f454a2262`. 실주소는 `/workspace/sites/breach-private/.openai/hosting.json`의 project_id로 Sites get_site의 current_live_url을 조회한다. URL은 공개 저장소에 기록하지 않는다. 이번과 후속 동일 주소 갱신은 승인됨. `stage_candidate.py --review caliber,tecton`의 첫 ID가 현재 대상이며 나머지는 이전 대상이다. 개인 설정 읽기 허용, 변경은 메모리에만 두고 새로고침 시 폐기한다. 검수용 즉시 연습·SHA 배지·저장 분리는 스테이징 전용이다.
- 배포 아카이브 25개 파일과 동일한 로컬 후보에서 일반 시작·타이틀 복귀·두 영웅 즉시 연습, 게임 배지, 저장 쓰기 0, 접힘·펼침 터치 검사. 발사광만 기다리는 방식은 엄폐 차단 시 시간 초과가 나서 실제 발사와 차단 기록을 확인했다. 펼침 이동 중 엄폐 차단, 정지 E와 열린 Q 발사·적중 확인. 실제 URL 로그인 후 플레이, Fold7 실기기, 청취, 장시간 검증은 미확인. HTML·런타임 ZIP·정상 및 4배 슬로모션·검수 ZIP은 `/workspace/round4`.
- **다음 한 가지** 소유자가 새 후보의 열린 Q 반동과 밀폐 Q 표적 가독성, 작은 화면의 약실 표시를 직접 검수한 뒤 피드백을 반영한다. 진행 승인 전 리퍼 착수 금지. 텍톤 높은 조준 Q는 E1, 모바일 적 판정선·후방 표시 밀집은 공통 UI, 나머지 관절은 C-RETURN 유지. 기존 설계 백업과 이후 로드맵 유지.

## 2026-12-17 · C-FX 02 캘리버 · 제작 A 후보 · 소유자 검수 대기

- 활성 `breach-b313-c-batch` 게임 `cfa4e47bbbffc78a7ea68fe9e7940f5d25950c18`, index SHA-256 `778aa514c5b28117129b745811c51f25f2f12d30a8cdc3bc136883c518bb7400`. 도구 `e4462dbd`, [검수 화면·검증 기록·재현](evidence/cfx-caliber/README.md) `657336e7`, 다음 커밋은 이 카드다. main B312와 병렬 후보 변경 없음.
- 텍톤 65b9fd93은 소유자 독립 정지 화면 A+ 후보 및 C-FX 진행 승인. 캐릭터 전체 S 승인은 보류. 높은 조준 Q 접점 35.90px는 E1, 적 판정선의 모바일 가독성·후방 상태 밀집은 공통 UI 대기열에 유지한다.
- 35 캘리버의 b316CaliberFX, b313CaliberMeter, b306CaliberLever, b255Shot 및 제한된 피해 숫자 표시만 보완했다. 실제 발사·접촉·엄폐 이벤트와 열린 Q 3발(초월 4발), 밀폐 Q 단발 후 사선 두 개, 압력 및 7초 밀폐 조건과 모션 시계는 유지했다.
- 클린 full 27/27, B290, B312 피해 206/206 동일, 캘리버 이동 사격 5/5 차이 0. 직전 대비 좌우 88건 8,424틱 동일, 총구 78건 위치 오차 0, 밀폐·엄폐·반동 등 30건 동일. vshake 평타·SHIFT·E·Q 전부 0. 캘리버·텍톤 양방향 튐·뒤집힘·누락·파지 오차 0. 70인 전수는 이전 89b7e701 기록이다. 텍톤 48장면, 다른 영웅 24개 영역, 입력 27개, 저장 7개도 일치. 게임 SHA의 push Actions 실행 0건으로 CI 결과·ID 없음.
- **비공개 Sites** 소유자는 이번 및 이후 캐릭터별 후보의 동일 주소 갱신을 승인했다. 기존 프로젝트 작업 폴더는 `/workspace/sites/breach-private`. .openai/hosting.json의 project_id로 Sites get_site를 조회하여 소유자만 허용되는지와 current_live_url을 확인한다. 폴더가 없으면 Sites의 METAMORPH BREACH · 개발 후보를 조회한다. 새 사이트 생성이나 공개 변경 금지. 채팅으로만 링크를 제공한다. 후보 v1의 Sites 소스 a8f3bd2d와 게임 SHA는 별개다. stage_candidate.py로 배지와 런타임 25개를 검증한 뒤 dist만 갱신한다. 설계·증거·서비스워커 제외.
- Sites 미리보기 중계 시간 초과. 소스 동기화와 실제 비공개 배포는 성공했다. 클라우드 브라우저는 ERR_TUNNEL_CONNECTION_FAILED로 실제 URL 로그인 후 플레이 미확인. 배포 아카이브와 일치하는 파일로 로컬 HTTP 200, 배지·타이틀 복귀·캘리버 선택·연습 진입, 915×412 및 840×760에서 이동+E와 Q 탭 통과. 영상 첫 촬영의 상단 잘림은 1000×600으로 재촬영해 해소했다. 1배·0.25배 영상과 검수 ZIP은 채팅에 제공한다.
- **다음 한 가지** 소유자가 캘리버의 밀폐 표시, 근거리 분사 시 표적 가림, 견착과 탄착을 검수한 후 피드백을 반영한다. 이번 독립 평가·실전 재미·최종 승인·Fold7 실물·청취·장시간 미확인. 승인 전 리퍼 착수 금지. 이후 리퍼 → 글레이셔 → 루베르·세라프 비교 → C-RETURN → D 우클릭 → E1 전투 → E2 변질 → E3 초월 → F 종합 검증 순서와 기존 설계 백업·미확보 원본·잔여 결함 유지.

## 2026-12-17 · C-FX 01 텍톤 가독성 재검수 · 제작 A 후보 유지

- `breach-b313-c-batch` 게임 `65b9fd93cda86a9c4bf71c03b6f482d9c7fe6ca1`, index SHA-256 `84fdc7224d7a06e85949abfd420b2c3b17c96a3322c42f87eb4c728d1422a23e`. 도구 `3ba91885`, [비교 이미지·검증 기록·재현 명령](evidence/cfx-tecton/readability/README.md) `30a0d6a5`. 그 다음 커밋은 이 카드 갱신이다. 공개 B312와 병렬 브랜치는 유지한다.
- 89b7e701 정지 화면 6종 독립 검수에서 S 미달. 텍톤만 판정선 중복 제거, 방패·팀·압축 표시 후방 배치, 피해 숫자 축소 및 분리. Q 압축 표시가 이름에 닿던 첫 시안 수정. 평타 해머 배기, SHIFT 증기, E 금속 강판, Q 수직 분출과 지반 단면 보완. 전투 시점·범위·모션·파지 로직은 유지했다.
- 게임 클린 full 27/27, B290, B312 피해 206/206 일치, 이동 위치·HP 차이 0(발사 0). 전후 E·Q 48장면과 네 공격 672시점의 표본값 동일. vshake 0/0/0/0.07 통과. 텍톤 좌우 튐·뒤집힘·누락·파지 오차 0. 다른 세 영웅 18개 렌더 영역 동일. 70인 10/6은 89b7e701 측정치다. 저품질 p95 중앙값 2.10→2.60ms, 실제 기기에서 재확인 필요.
- 채팅 전달물 `index.html`, `Tecton-65b9fd93.zip`, `Review-65b9fd93.zip`, 1배·0.25배 영상. 단일 HTML을 로컬 HTTP로 두 터치 크기에서 열어 배지·타이틀 복귀·텍톤 연습·이동+E·Q 탭 확인. 외부 배포 없음, Claude 링크는 구판이다. 게임 SHA push Actions 실행 0건으로 CI 결과와 ID 없음. 실기기·청취·장시간·실전 재미·이번 독립 시각 평가·사용자 최종 승인 미확인.
- **남은 문제와 다음 한 가지** 높은 조준의 즉시 Q 접점 35.90px는 E1 승인 대기. 후방 표식 밀집, 경계선 가독성, E와 Q의 중량감을 사용자가 검수한 뒤 텍톤 피드백만 반영한다. 승인 전 캘리버와 70인 공통 적용 금지.

## 2026-12-17 · Codex C-FX 01 텍톤 재검수 · 제작 A 후보 · 사용자 검수 대기

- `breach-b313-c-batch` 게임 `89b7e7011a746316098fd3e5eb9dd4f4302d8060` (일반 push 완료), `breach/index.html` SHA-256 `a4082f5657518f38476c9cae2dcdb0fb023014186c5fed55a44abd7daaf10266`. 도구 `2a235fdf`, 문서·증거 `99867183`. 이 카드만 추가한 HEAD는 `git log -1 --format=%H -- breach/AI_RESUME.md`로 확인. 원격 시작점 `68b7673f`, 이전 게임 `d74f8422`. main B312 `5f67d39c` 및 병렬 후보 불변. 작업 트리 /workspace/tecton. 원래 work(B283)의 미추적 breach/server/node_modules는 보존.
- [검수 자료·재현 명령](evidence/cfx-tecton/instant/README.md) · Q는 skill 호출 즉시 피해를 보존하고 b314QuakePose와 b655bGrip으로 낮은 자세의 해머 하단을 바닥에 밀착한 뒤 반동·복귀한다. 피해 순간 하단 간격 44.23→0.50px, 양손 파지 오차 <0.01. 중복 몸통 보정 시험안 제외. E는 압력 도달에 맞춰 강판이 솟고 금속 베벨과 방향성 파편이 식는다. E/Q 장식과 지면은 시전 위치에 고정하고 공통 확대·침하를 제외했다. 전투 로직·입력·주기 변경 없음.
- 클린 게임 full 27/27, B290, 공개판 대비 피해 206/206 동일, 텍톤 이동 차이 0(투사체 0), 좌우 E/Q 전후 48장면 동일. vshake 평타/SHIFT/E/Q 0.56/0.23/0/0.14, 모두 공개 +0.15 이내. 70인 140구성 **이번 게임에서 재측정** 튐 10·뒤집힘 6·오류 및 누락 0, 1563157 대비 방향·동작별 신규 악화 없음. 이전 절 C-RETURN 대기열 유지. DOM 입력 27·저장 7·새 오프라인 통과. 저품질 평균 렌더 5.25→5.75 ms, 실기기 비용 미확인.
- 모바일 참고 크기 두 곳에서 로컬 HTTP 200, 배지·연습 전투·타이틀 복귀·이동+E 동시 터치·Q 탭 확인. 채팅 전달물 `index.html`, `Tecton-89b7e701.zip`, `Tecton-EQ.mp4`(1배·0.25배), `Tecton-review-89b7e701.zip`. file:// 직접 실행은 관리형 브라우저 정책상 미확인. 신규 외부 링크 없음. 기존 Claude 링크는 이전 게임이다. 공개 배포·병합 없음. 비공개 백업 7건 메모리 해시 대조 일치, ZIP 실제 파일명은 확장자 앞에 ` (1)`이 붙음. 초기 변질 84종 상세 미확보 유지.
- **미해결** 높은 조준에서 즉시 Q는 간격 35.90px. 순간이동·늦은 가짜 적중 없이 반동에 연결했다. 실제 선딜·피해 이동은 E1 별도 승인 전 금지. 공중·모든 취소 전환, 난전 표식 가림, 실기기 Fold7·청취·장시간·실전 재미·독립 검수 미확인. 게임 SHA 원격 Actions push 실행 0건(ID 없음, CI 미확인).
- **다음 한 가지** 소유자에게 텍톤 시전 접점·반동과 E의 마지막 강판·모바일 가독성 검수 의견을 받아 반영한다. 텍톤과 Q 모두 제작 A 후보. 사용자 승인 전 캘리버 착수 금지.

## 2026-12-16 · C-FX 텍톤 파일럿 완료 + Codex 인수인계 · `breach-b313-c-batch` 게임 `d74f842`
> **새 AI(Codex 포함)는 이 절만 먼저 읽는다.** 게임 코드 SHA는 `d74f84222cdb4314ef74cc289c81e3a9edb9b26f`(`breach/index.html` sha256 `020dc27dd75d24b5b000598b9346106b2a481b7ceef404f4b6ede38c73c27bee`). 이 카드를 갱신하는 커밋은 게임 코드 검증 SHA와 다르다(문서 커밋은 게임 파일을 바꾸지 않는다). 공개판은 **B312(main `5f67d39c`) 그대로**이고 main 병합·공개 배포는 소유자 승인 전 금지다.

### 1. 상태 한눈에
| 항목 | 값 |
|---|---|
| 활성 브랜치 | `breach-b313-c-batch` (원격 = 로컬, 코드 `d74f842`) |
| 병렬 후보 | `breach-b313-fx` d77111b · `breach-b313-difficulty-p6` 94062f0d(2축 난이도, 푸시됨) · `breach-b313-title` b724fe2. 통합은 [INTEGRATION_PLAN.md](INTEGRATION_PLAN.md), 아직 병합하지 않았다 |
| 필수 full | **27/27 PASS, dirty false, head `d74f842`**(`dev.py verify --profile full`) |
| 전투 판정 보존 | 공개 B312 대비 피해 **206/206 same**, 텍톤 이동 사격 차이 0(텍톤은 투사체가 없어 발사 0건: 위치·HP만 비교됨), 장면 피해 평타 25.8/20.5·S 22.5·E 31.4·Q 44.4 전후 동일 |
| B290 | 통과(트라이곤 대기 발목 17.60·무릎 8.80) |
| CI | **미확인**(gh 토큰 무효, 자동 실행 없음). 성공으로 가정하지 않는다 |
| 실기기·Fold7·청취·장시간 | **미확인** |
| 비공개 플레이 후보 | https://claude.ai/artifact/KirioH9hxVPDjvbuNcEvVY · 버전 `1797458560-dbf0` · 배지 "후보 breach-b313-c-batch · 게임 d74f842 · C-FX 텍톤 · 공개판 아님". 뷰어 모사에서 타이틀→배치→전투 진입 확인(서비스워커 403만 정상 오류) |
| 승인 3분리 | **제작 판단: 텍톤 C-FX = A 후보(제작 S 후보 아님)** · **독립 검수: 미실시** · **사용자 최종 승인: 0(육안 검수 대기)** |

### 2. C-FX 텍톤 파일럿 (이번 회차의 실제 변경, 표현 전용)
- **수정 파일:** `breach/index.html`(+123줄), `breach/HERO_QUALITY_STANDARD.md`("선(stroke) 품질 기준" 절 추가), `breach/evidence/cfx-tecton/`. 피해·범위·콘·타이밍·자원·이동·입력은 건드리지 않았다.
- **주요 함수**(모두 `// C-FX Tecton pilot` 주석부터, "Colossus B (충격 건틀릿)" 주석 앞):
  - 공용 어휘(텍톤 전용으로만 사용): `B314T`(팔레트), `b314Rib`(가변 두께 리본, `w1=0`이면 날카로운 끝, `swell`이면 양끝 뾰족한 부풂), `b314Hot`(그림자·외곽 잔광·본체·흰 심부 4층, 저품질은 잔광 생략), `b314Shard`(비행 방향을 향한 쐐기 파편), `b314Block`(윗면 베벨이 있는 강판), `b314Dust`, `b314Shake`(Q 최초 시전에 국소 진동 3.4, 저품질·동작 감소는 0), `b314Sub`.
  - 기술별: `b312gStrike`(평타, 기존 함수에 층 추가), `b312dPile`(S, 램 몸통 삭제·유압 분사로 교체), `b314TectonCrush`(E), `b314TectonUlt`(Q, 초월 여진 stage 2는 가볍게 진동 없음).
  - 디스패치: `b312dArt(f)`에 `h===35` 분기 3줄(`b256Basic`/`b256Crush`/`b256Ult`; `b256Drive`는 기존 연결).
- **기술별 요약**
  - 평타: 실제 망치 끝(무기 그림에서 표본 추출) 접점 유지, 2프레임 백열 충격, 타격축으로 열리는 압력 초승달 한 쌍, 비행 방향 금속 파편, 배기 연기. 위계 최하.
  - S(SHIFT): 가짜 램 막대 삭제. 망치→머리로 넓어지는 반투명 유압 분사(흰 심부+본체+외곽 3층), 압축 고리, 양끝 뾰족한 충격판, 후방 반동 증기.
  - E: 바닥 기준. 강판 2~3장이 바닥에서 차례로 솟아 마지막이 실제 사거리에 선다(3충전이면 금테). 바닥 압력파, 흉터+식어 가는 열의 테이퍼 균열.
  - Q: 위는 좁고 바닥은 흰 빛기둥, 바닥 섬광, 분기하는 테이퍼 균열, 압력 전선을 따라 솟는 강판, 방향성 파편, 충전 각인.
- **판정 경계 구분:** 콘 가장자리(±1.16)·Q 반경선·말뚝은 팀 색의 일정한 선을 유지한다. 장식 선만 테이퍼로 바꿨다(일괄로 얇게 만들지 않음). 소멸은 "가까운 것부터, 판정 경계는 마지막"(E의 경계는 알파 √fade).
- **FX 흔들림 게이트(vshake, 기준 = 공개 B311/B312 + 0.15):** 평타 0.54→0.56, S 0.23→0.23, E 0→0.10, Q 0.13→0.13 전부 통과.
- **시각 확인:** 2배 확대 전후 비교(PC), Fold 커버 크기(915×412, dpr 2.625), 저품질 모드. 테이퍼한 선이 가늘거나 흐려지지 않는다. 평타 적중 틱에서 충격 중심이 그려진 망치 끝에 있고 양손은 손잡이에 붙어 있다.
- **비교 자료:** [`breach/evidence/cfx-tecton/`](evidence/cfx-tecton/README.md) — `basic|s-drive|e-crush3|q-ult3-before-after.png`(기존 위·개선 아래, 같은 틱), `*-low.png`(저품질), `fold-e-q-before-after.png`. **4배 슬로 GIF(기존|개선, 연속 틱)는 저장소 용량(약 5 MB) 때문에 저장소에 넣지 않고 소유자에게 직접 전달했다.** 같은 GIF는 아래 "자료 재현" 명령으로 다시 만든다.
- **이번에 새로 기록한 결함(미해결, 대기열):** Q의 실제 판정은 시전 틱(t1)이고 몸이 내려찍는 동작은 t11~56이다. 새 FX는 판정 시점에 정직하게 맞췄으므로 망치가 아직 머리 위인데 바닥 충격이 먼저 보인다. 판정·주기 불변 조건 때문에 FX로는 못 고친다. 고치려면 시전 자세 선행 같은 **애니메이션 쪽** 조정이 필요하다(소유자 승인 필요).
- **제작 판단의 한계(A 후보 사유):** E의 썸네일 존재감이 예전 굵은 부채보다 조용하다. Q는 판정 틱과 몸 동작이 어긋난다. 소유자 육안 검수 전에는 S 후보로 부르지 않는다.

### 3. 신규 FX 공통 품질 기준 (보존 위치: [HERO_QUALITY_STANDARD.md](HERO_QUALITY_STANDARD.md) "C-FX 위엄·중량감·타격감 기준" + "선(stroke) 품질 기준")
- 5단계(예고·발동·전달·적중·잔향), 위계 평타 < 우클릭 ≤ 일반 스킬 < Q < 초월, 무기별 정체성(중장·공성은 디딤 무게·기계 압력·금속 충격·엄폐 파괴와 직접 피해의 구분).
- **선 기준(소유자 2026-12-16):** 균일하게 굵은 stroke 지양, 두께 변화·테이퍼·날카로운 끝, 내부 심부와 외곽 잔광 분리, 명암·투명도·재질·깊이, 원과 부채꼴 반복 지양, 방향성 파편과 자연스러운 소멸, 질량감은 선 굵기가 아닌 움직임·충격·리듬, 모바일에서 너무 가늘거나 흐려지지 않는지 검증. **판정 경계와 장식 FX를 구분**하고 모든 선을 일괄로 얇게 하지 않는다.
- 금지: 파티클 수만 늘리기·일괄 확대·색상만 변경, 모든 Q에 같은 원형 폭발, 모든 영웅에 같은 화면 진동, 지속 과발광, 가짜·중복 무기, 피해 범위 과장, 캐릭터·표적 완전 가림, 무제한 생성.
- 파일럿 순서 텍톤 → 캘리버 → 리퍼 → 글레이셔, 루베르·세라프는 비교 기준. **70인 일괄 적용은 소유자의 텍톤 육안 승인 뒤에만.** `b314*` 도구는 텍톤 전용이며 다른 영웅은 새 파일럿에서 필요한 만큼만 일반화한다.

### 4. C 배치 전체 결과 (관절·보행·시선, 증거는 아래 링크)
- **70인 관절 전수(1280 px, 양방향 140구성):** 튐 **56→10**, 뒤집힘 **42→6**(오류 0, 팔 누락 0, 직전 대비 악화 0). 마지막 측정 = 게임 `1563157`([evidence/c3j](evidence/c3j/README.md) `joints70-1563157.json`). **텍톤 C-FX는 관절·애니메이션을 바꾸지 않았으므로 이 수치는 `d74f842`에서도 유지되는 것으로 본다. 재측정하지 않았다.**
- 주요 변경: C1/C1b 트라이곤·스위치백 심층, C2 목 28인 검토, C3a 보행 시계 분리(`a.walk` 판정용 / `a.walkVis` 표현용, `drawActor` 안에서 교체, 이동 사격 판정 차이 0), C3e 중장 8인 보행(`c3HeavySole`, 디디고 끄는 걸음), C3g 대기 진입 팔꿈치 연결(`b170Elbow` neutral 분기, 0.1초 혼합), C3k/l 접힘·재안착(`B308_FOLD_IDS`, `C3_RESEAT`, `C3_FREE_TUCK`), 셰이드 A안 평타 잔향(`b287-fx.js`의 `b275ShadeBasic`).
- 증거: [c1](evidence/c1/README.md)·[c1b](evidence/c1b/README.md)·[c3](evidence/c3/README.md)·[c3b](evidence/c3b/README.md)·[c3c](evidence/c3c/README.md)·[c3d](evidence/c3d/README.md)·[c3g](evidence/c3g/README.md)·[c3h](evidence/c3h/README.md)·[c3j](evidence/c3j/README.md)·[cfx-tecton](evidence/cfx-tecton/README.md).
- **내가 만든 회귀 2건을 직접 찾아 고쳤다**(할버드 Q 팔 0.1px 붕괴, 오닉스 튐 2). 앞으로도 70인 전수 재측정으로 신규 결함을 확인한 뒤에만 완료로 처리한다.

### 5. 실패했거나 되돌린 방식 (반복 금지)
- 관절: 6/38/33/35 전역 reseat, 형태 변경에 걸친 팔꿈치 캐시 승계, 그레이븐·텍톤(군)·셰이드의 fold 경로, 밸러스트 soft fold 가중, 축 프레임 혼합+검토 반사 생략, 미라지·폴라리스 S의 free tuck, 시전 동작에 중립 브리지 적용, 6 px arc 트리거(오닉스 튐 2 유발 → 3 px로 낮춤).
- 보행: 전역 `C3_CADENCE`로 `a.walk`를 직접 바꾸면 총구 원점이 1.4 px 이동 → 시계 분리로 해결. 중장 보행의 무접지·무릎 순서 위반은 평발·접지 ≥ 0.53·스텝 리프트 상한 4.4로 해결.
- FX 흔들림 게이트(텍톤 파일럿에서 실패한 안):
  - E 판이 잔향에서 가라앉는 안(vshake 0.37 실패): 먼 판이 먼저 줄어 중심이 되돌아왔다. → 가까운 것부터 소멸.
  - 판정 경계를 일찍 지우는 안(0.49 실패). → 경계는 √fade로 가장 늦게.
  - 일반 도구로 판정 경계까지 테이퍼 처리하는 안은 쓰지 않는다(경계는 일정한 팀 색 선).
- 셰이드 X자 절삭은 "취소"로 읽혀 칼날 모양 절삭으로 교체. 평타에 되돌림(retract) 움직임 금지(vshake 반전).
- 도구 실수: `git -C <worktree> checkout HEAD`는 그 worktree 자신의 HEAD를 가리킨다. 명시적 SHA로 이동한다.

### 6. 잔여 결함 대기열 (삭제·완료 처리 금지)
- **밸러스트: 튐 2·뒤집힘 2**(평타·S, 손이 어깨를 가로지를 때 IK 쪽이 바뀜), **그레이븐: S 튐 2·뒤집힘 1**, **펜듈럼: S 튐 1**(접힘 뒤 신규), **미라지: 최소 분절 1.3(짧은 팔)**, **포포 Q: 최소 분절 0(미확인, 분절 붕괴 의심)**, **브레이크노트 E: 측정 0이나 화면상 정상 추정(측정값과 실제 자세 대조 필요)**, **폴라리스·릴레이아·라이멘: 접힘 자세 재검수**(빈손 붕괴형 대기, 이전 시도는 위 목록 참고), **중장 6인 걷기 심층 육안**("디디고 끄는" 느낌), **리퍼·텍톤·케른 장전·피격·공격 취소 모션**, 텍톤 Q 판정/동작 어긋남(위 2절), 모로우 구조 실패 표시까지 약 4초 공백(후속 UI 후보, 리워크 없음 소유자 지시), CI, 실기기·Fold7.
- 제외: 돌진 중복 참격(재현 안 됨), 아크라이트 24.4 px 파지(측정 정의 오류, 자세 정상).

### 7. 후속 로드맵 (Codex가 이 순서로 이어감 — 실제 다음 작업은 8절)
- C-FX 02 캘리버 → 03 리퍼 → 04 글레이셔 → 05 루베르·세라프 비교와 품질 기준 확정 → **C-RETURN**(잔여 관절·보행·파지) → **D0** 우클릭 공통 엔진 → **D1~D5** 우클릭 채택 30인과 시험 7인 → **E1** 70인 기본 공격·패시브·일반 스킬·궁극기 개선(재미·정체성이 부족한 스킬은 **완전 교체 허용**) → **E2** 변질 280종 → **E3** 초월 70인 → **F** AI·밸런스·성능·모바일·실기기·최종 출시 검증.
- 유지 방침: 롤보다 낮은 진입 난이도, 모바일 접근성, 인간형 체형, 캐릭터별 개성, 신규 캐릭터 추가 금지(품질 작업이 끝날 때까지).
- 병합은 INTEGRATION_PLAN의 통합 후보 브랜치에서 4개 브랜치를 합쳐 검증한 뒤 소유자 승인으로만 한다.

### 8. 다음 작업의 정확한 시작점
1. **소유자 육안 검수 결과를 기다리거나 받는다.** 후보 링크와 `evidence/cfx-tecton/`의 비교로 위엄·타격감·중량감·선 두께·궁극기를 본다. 소유자가 텍톤 승인/수정을 주면 반영한다(승인 전 다른 영웅 FX 착수 금지).
2. 승인 뒤 **C-FX 02 캘리버**: 캘리버의 런타임 인덱스·표시번호를 `standards/roster-order.json`에서 확인(`tools/cfx/capture_frames.py`는 JS 안의 `id:'tecton'`과 더미 배치가 텍톤 전용이므로 영웅 id와 표적 거리를 인자 수준으로 바꿔 쓴다. `select_hero(pg,39)`의 39는 시작 영웅 선택일 뿐이다) → 평타·S·E·Q의 기존 FX를 5단계로 진단 → `tools/cfx/capture_frames.py`로 기존 대비 같은 조건 비교 → 위 "선 품질 기준"을 만족하는 새 안 → 흔들림 게이트(`browser_b312_motion_survey.py --only <표시번호> --full`)와 피해 206/206·full 27/27.
3. 텍톤 Q 판정/동작 어긋남을 고칠지 소유자에게 묻는다(애니메이션 변경이 필요).

### 9. 명령 (저장소 루트, Python 3.10+, Chromium/Playwright 필요 — 이 컨테이너는 `/opt/pw-browsers/chromium`)
```sh
python3 breach/tools/dev.py verify --profile full --out /tmp/breach-full        # 필수 27단계, summary.json의 head·dirty·passed·index_sha256 확인
python3 breach/tests/browser_b290.py --hero trigon --screenshots /tmp/b290
cd breach && python3 tests/browser_b309_lens_compare.py --set b313 --damage --reference <공개 main worktree> --out /tmp/dmg   # 206행 모두 same
python3 breach/tools/cfx/move_fire_check.py tecton,caliber --ref <공개 main worktree>
python3 breach/tests/browser_b312_motion_survey.py --root <root> --out /tmp/ms --only 36 --full   # 표시번호 36=텍톤. vshake <= 공개 + 0.15
python3 breach/tests/browser_b308_late20_audit.py --width 1280 --ids <런타임 인덱스,...> --out /tmp/joints   # 관절(--strip id:phase:a-b, --root 지원)
```
공개 main worktree: `git worktree add /tmp/pub origin/main`(커밋 `5f67d39c`). 비교 기준 worktree 이동은 `git -C <wt> checkout -q --detach <SHA>`.

### 10. 비교 자료 / 후보 재현 (Claude 전용 아티팩트를 Codex가 못 갱신할 때)
- **런타임 파일 목록 / 스테이징:** `python3 breach/tools/cfx/stage_candidate.py --out /tmp/stage --label "C-FX 텍톤"`(25개 파일: `index.html`, `manifest.webmanifest`, `icon-192.svg`, `audio/tone-scheduler.js`, `effects/{contact-cues,follow-art-dispatch,team-cues}.js`, `input/rules.js`, `settings/storage.js`, `ui/{control-view,hud-combat-view,hud-match-view,release-notes}.js`, `b284~b294-fx.js`, `b289-switchback.js`). **`sw.js`는 넣지 않는다**(호스트가 서비스워커를 막아 403, 이 한 건이 유일하게 정상인 콘솔 오류). 외부 요청은 호스트 허용 목록에 막힌다(폰트·CDN 의존 금지).
- **후보 배지:** 스크립트가 `</body>` 앞에 `후보 <브랜치> · 게임 <짧은 SHA> · <라벨> · 공개판 아님`을 넣는다. `--artifact-meta`는 claude:search 메타(Claude 아티팩트 전용).
- **브라우저 전투 진입 검증:** `/usr/bin/python3 -I /mnt/skills/examples/artifact-emulator/scripts/auto_look.py see --source /tmp/stage --click '#btEnter' --click '#toDeployment' --click '[data-mode=practice]' --click '#start'` (이 컨테이너 전용 스킬). 다른 환경에서는 `python3 -m http.server -d /tmp/stage`로 열어 타이틀 `#btEnter` → 배치 `#toDeployment` → 연습 `[data-mode=practice]` → `#start` 순서로 눌러 전투 화면과 배지를 확인한다.
- **Claude 아티팩트 갱신:** `list_files` → `publish_files`(slug `979ca1c3-9fdc-48fa-9804-419912fc8543`, 변경 파일만, `base_version` = 직전 버전). 비공개(소유자 전용).
- **비교 이미지·GIF:** `python3 breach/tools/cfx/capture_frames.py <root> <tag> [low] <틱 목록> <스킬 목록> --out <dir>`을 기존 커밋 worktree와 현재에 각각 실행(같은 조건), 결과 `.pkl`의 프레임(base64 PNG)을 Pillow로 나란히 붙여 PNG/GIF를 만든다. Fold 커버는 `VW=915 VH=412 DPR=2.625`. GIF는 저장소에 넣지 말고 4배 슬로(틱당 67 ms)로 소유자에게 전달한다.
- **모바일 플레이용 대체 배포:** 확인된 대체 링크는 **없다.** 정적 호스팅(예: 별도 비공개 Pages)이 필요하면 소유자 승인 뒤 만든다. 만들지 않았고 만들었다고 주장하지 않는다.

### 11. 설계 백업 인수인계 (공개 저장소에 원본 업로드 금지)
- 식별 정보와 SHA-256은 [DESIGN_BACKUP_MANIFEST.md](DESIGN_BACKUP_MANIFEST.md)에 있다. **원본은 소유자의 비공개 저장소 `EpicenterGUY/breach-design-archive`에만** 두었다(접근·비공개·SHA-256 검증은 이전 회차에서 확인, 내용은 세션 스크래치패드에서만 읽음). 파일: `HANDOFF.md`(12/14 중간 백업, 70인·280 변질 명칭·8~24차 상세 196, 1~7차 84는 명칭만), `design.json`(Batch24 설계 원장 `c28a1b7f`), `audit.json`=`phase2_audit.json`(바이트 동일, 1단계 감사 원본은 미확보), `transcendence.json`(초월 심층 70/70 후보, 구현 0·승인 0), `inventory.csv`(초월 요약 70행), `BREACH_MASTER_HANDOFF_2026-12-16_PHASE6_ADDENDUM.zip`(6-05-01~04, ROSTER JSON, README, MANIFEST). 우클릭 설계 원장·기본 전투 재미 감사·변질 280종 감사·AI 전투 체계 감사·Phase 7 감사는 위 파일과 Phase 6 Addendum에 들어 있다(원문은 비공개 저장소 기준).
- **초기 변질 84종(1~7차 21인 × 4) 상세 원문은 여전히 미확보.** 복구 방법은 매니페스트의 "대조 결과" 절(현행 코드의 `a.mutations` 분기와 설명을 추출 → 백업 명칭·단편과 대조 → 불일치는 미확보로 두고 지어내지 않음).
- **Codex가 별도로 제공받아야 하는 파일:** 비공개 저장소 `EpicenterGUY/breach-design-archive`의 위 7개 파일(소유자가 Codex 환경에 접근을 연결하거나 직접 전달). 필요 시 `BREACH_MASTER_HANDOFF_...PHASE6_ADDENDUM.zip` 안의 Phase 7 REVISED 지시서. 저장소에는 해시만 있다.

### 12. 공식 명칭·ID (등록 순서와 내부 ID는 바꾸지 않는다)
기준 `breach/standards/roster-order.json`(70개, 런타임 인덱스 = 표시번호 − 1): **30 릴레이아 `relaya`(인덱스 29) · 58 라이멘 `limen`(57) · 62 루베르 `sanguis`(61) · 67 레반트 `vark`(66)**, 36 텍톤 `tecton`(35). 렌더·문서에서는 공식 한글 명칭을 쓰고 내부 ID를 공식 이름에 맞춘다는 이유로 바꾸지 않는다(렐라야·리멘 같은 오표기 금지).

### 13. Phase 7 REVISED 요구사항 보존 체크
- 사용자 승인 없는 main 병합·공개 배포 금지, 강제 푸시·저장소 초기화·브랜치 삭제 금지, 비공개 원본 공개 업로드 금지, 신규 캐릭터 추가 금지, 실행하지 않은 검사를 통과로 처리 금지(CI 미확인은 미확인), 실패해 되돌린 방식 반복 금지, 전체 수치 개선으로 개별 신규 결함 누락 금지.
- 모델 분담: 설계·FX·IK·공통 엔진은 고성능 모델, 국소 수정·문서는 경량 모델. 푸시 실패 시 새 작업 전에 `git bundle`/바이너리 패치로 미푸시 커밋을 보존한다(이전 백업: `/home/user/mobile-battle-game-backup/`, 컨테이너 임시 경로라 영구 보관이 아님).
- 보고 형식: 현재 작업 / 실제 변경 / 전투·시각적 개선 / 검증 / 육안 검수(최신 후보 링크·SHA·비교 자료·사용자가 볼 것) / 품질 평가(제작·독립·사용자 승인 분리) / 다음 작업.
- C-FX 기준과 파일럿 순서는 3절. 기준 문서가 사라지지 않았는지 `grep "선(stroke) 품질 기준" breach/HERO_QUALITY_STANDARD.md`로 확인한다.

## 2026-12-16 · C 배치 인수인계 체크포인트 (C-FX 진입 전) · `breach-b313-c-batch` `1563157`
- **게임 `1563157`**, 필수 full 27/27(dirty false), B290 통과, 공개 B312 대비 피해 206/206·이동 사격 12인 판정 불변. 증거: [C3j](evidence/c3j/README.md), 이전 [C3h/i](evidence/c3h/README.md)·[C3g](evidence/c3g/README.md)·[C3f](evidence/c3d/README.md)·[C3e](evidence/c3c/README.md)·[C3](evidence/c3b/README.md)·[C1b](evidence/c1b/README.md).
- **후보 링크(소유자 전용):** https://claude.ai/artifact/KirioH9hxVPDjvbuNcEvVY 버전 1797441806-5844, 게임 1563157. 뷰어 모사에서 전투 진입 확인, 실기기 미확인.
- **70인 관절 전수:** 튐 56→10, 뒤집힘 42→6(오류·팔 누락 0). 남은 것: 밸러스트 2/2, 그레이븐 2/1, 펜듈럼 S 1/0, 최소 분절 미라지 1.3·포포 Q 0·브레이크노트 E 0(후자 둘은 화면상 정상 추정, 미확인).
- **셰이드 A안**(범위 광선 잔향 + 주 참격 바깥 접점 절삭) 구현, 저품질에서 범위 경계·접점 유지. 판정 불변.
- **이번 회차에 내 변경으로 생긴 회귀 2건을 직접 찾아 고쳤다**(할버드 Q 팔 0.1px 붕괴, 오닉스 튐 2). 앞으로 70인 전수 재측정으로 신규 결함을 확인한 뒤에만 완료 처리한다.
- **하지 않은 것(완료 아님):** 밸러스트·그레이븐·미라지 개별 해결, 텍톤 해머 파지·끝 접점의 육안 검수, 중장 6인 걷기 육안 심층, 리퍼·텍톤·케른 장전·피격·취소 검수, CI(토큰 무효), 실기기·Fold7.
- **소유자 확인 대기(사용자 승인 0):** 셰이드 접점 절삭이 폰에서 보이는 크기인지, 램파트·텍톤 기본 공격 팔, 중장 걷기("디디고 끄는" 느낌).
- **제외 방침:** 모로우(재현 결함 없음, 구조 실패 표시까지 약 4초 공백은 후속 UI 후보), 돌진 중복 참격(재현 안 됨).
- **다음 정확한 시작점 = C-FX 텍톤 파일럿:** 기준은 [HERO_QUALITY_STANDARD.md "C-FX"](HERO_QUALITY_STANDARD.md). 텍톤의 평타·S·E·Q 기존 FX를 5단계(예고·발동·전달·적중·잔향)로 진단 → 기존 대비 새 안 1개를 제작 → 실제 비교(전후 프레임, 후보 링크) → 소유자 피드백. 판정·피해·주기·자원 불변, 시각 전용 히트스톱만 허용, 70인 일괄 적용 금지. 먼저 현재 텍톤 FX 코드 위치(`b256Basic`, `b256Drive`, `b256Armor`, `b256Crush`)와 흔들림 게이트 기준값을 측정한다.

## 2026-12-16 · C3h/i 셰이드 참격 A안·램파트 관절·돌진 중복 재현 (`breach-b313-c-batch` fc10a88)
- 게임 `fc10a88`. [증거](evidence/c3h/README.md). full 27/27, B290 통과, 피해 206/206 불변, 셰이드 평타 vshake 0.
- **셰이드 평타(소유자 A안):** 실제 ±75.5° 범위를 얇은 광선 잔향으로, 주 참격 바깥 실제 접점은 칼날 모양 절삭으로 표시. 부채꼴 덧씌움 금지·둔중한 연출 금지 준수.
- 램파트 기본·S 튐 4→0(E +1). 셰이드 Q 팔꿈치는 시도 후 되돌림(대기열).
- 돌진 중복 참격: 재현 안 됨(최대 6건).
- 모로우: 소유자 지시로 리워크 없음. 구조 실패 표시까지 약 4초의 피드백 공백은 후속 UI 개선 후보.
- **후보 링크:** https://claude.ai/artifact/KirioH9hxVPDjvbuNcEvVY (버전 1797439570-7ec5, 게임 fc10a88).
- **다음 정확한 시작점:** 텍톤 해머 파지·끝 접점 육안 + 대기 연결 직선 보간 확인 → 밸러스트·그레이븐·펜듈럼 → 짧은 분절 4인 개별 → C-FX 텍톤 파일럿.

## 2026-12-16 · C3g 대기 진입 팔꿈치 연결(공통) + C4 재현 (`breach-b313-c-batch`)
- 게임 `33c8934`. [증거](evidence/c3g/README.md). 70인 팔꿈치 튐 56→24, 뒤집힘 42→18, 악화 0. 셰이드 S 종료 튐 해소. full 27/27.
- C-FX 위엄·중량감·타격감 기준을 [품질 기준](HERO_QUALITY_STANDARD.md)에 기록했다(소유자 피드백 "이펙트 위엄 부족"). 기존 S 후보 재검토 대상.
- 모로우: 실제 결함 재현 없음. B305 실패는 B307 잠금 설계가 대체한 구형 기준선.
- 셰이드 반각: 판정·경계선 1.318로 일치. 밝은 참격 그림만 부채꼴 일부를 덮는다(그림 방식 소유자 판단 대기, 판정 불변).
- **후보 링크(소유자 전용):** https://claude.ai/artifact/KirioH9hxVPDjvbuNcEvVY — 버전 1797438657-f070, 게임 33c8934. 전투 진입까지 뷰어 모사 확인, 실기기 미확인.
- **다음 정확한 시작점:** 램파트 기본·S 팔꿈치(튐 4·뒤집힘 2) 추적 → 밸러스트·그레이븐·펜듈럼 → C4 돌진 중복 참격 표시 재현 → C-FX 파일럿(텍톤).

## 2026-12-16 · C3f + Phase 7 지시 반영 시작 (`breach-b313-c-batch` `592ba5b`)
- **후보 플레이 링크(소유자 전용 아티팩트):** https://claude.ai/artifact/KirioH9hxVPDjvbuNcEvVY — 커밋 592ba5b3. 뷰어 모사에서 로비 진입 확인, 실기기 미확인. 수정마다 같은 방식(런타임 25파일 + 후보 배지)으로 새 버전을 올린다. 절차는 [증거](evidence/c3d/README.md).
- 셰이드 기본 연타 팔꿈치 튐 해결(대기 판정 0.06초 유예, 기본 연타만). 이너시아는 손-어깨 교차 원인이라 해머 접힘으로 전 동작 0.
- 측정 도구: 최단 분절 시점·상태·좌표, `--strip` 틱 추적, 활 측정 기준.
- 짧은 분절 6인 분류 완료(브레이크노트·포포 정상, 미라지·릴레이아·폴라리스·라이멘 빈손 붕괴형 대기). 아크라이트 24.4는 측정 정의 오류이고 자세는 정상이다.
- 기각 가설 4개는 증거 문서에 기록(반복 금지).
- **다음 정확한 시작점:** 셰이드 S 끝의 대기 진입 해 전환을 부드럽게 잇기(`b170Elbow` neutral 분기, 이전 팔꿈치 → `b180NeutralJoint` 0.1초 혼합) → 램파트 기본 → 그다음 C4 모로우 재현.
- 승인 상태: 사용자 최종 승인 0. main 병합·배포 없음.

## 2026-12-16 · C3e 중장 보행 재설계 + 팔꿈치 원인 조사 (`breach-b313-c-batch`)
- 게임 `7e94292`. [증거](evidence/c3c/README.md). full 27/27, 이동 사격 판정 11인 동일.
- 중장 8인 디딤→끌기→내딛기(소유자 승인). 디딤발 월드 이동 중앙값 0.00px(이전 5~6px). 영웅별 들림·끌기 차등, 공격·착지 중에는 기존 발놀림. 걷기 기하 8인 양방향 통과. 실전·착지 기하 위반은 기존부터 있었고 기준 이하로 유지.
- 팔꿈치 1·2묶음: 공통 원인 가설 2개를 실측으로 기각하고 되돌렸다. 영웅별 무기 자세 경로 문제다. 셰이드·램파트·텍톤·이너시아·펜듈럼·그레이븐·템페스트·탈론·밸러스트 개별 대기.
- **미실행:** 짧은 분절 6인 분류, 아크라이트 측정 정의, 리퍼·텍톤·케른 장전·피격·취소 육안 검수, CI.
- **다음:** 셰이드(기본 공격 튐, 가장 자주 보는 동작) 개별 팔꿈치 → 프로브에 최단 분절 시점 기록 추가 후 6인 분류 → C4 모로우·공용 판정선.

## 2026-12-16 · C3 후속 (`breach-b313-c-batch`) · 판정 불변 보행 시계, 퀴버 P4, 트라이곤 등 장식, 70인 전수 측정
- 게임 `d36e729`. [증거](evidence/c3b/README.md). full 27/27, B290 통과. 공개 B312 대비 피해 206/206 동일, 이동 사격 16인 발사 원점·속도·HP 동일.
- **C3a 결함 수정:** 빨라진 걸음 시계가 이동 중 발사 원점을 약 1.4px 바꿨다. 판정용 `a.walk`(이전 속도)와 그리기용 `a.walkVis`로 분리했다.
- 퀴버 P4는 실제 붕괴였다(팔 0.71px). 그리기 전용 팔꿈치 접힘으로 해결. 트라이곤 등 결정 조각은 등 뒤로 옮겼다.
- 70인 미끄러짐: 전진 중앙값 45%, 최악은 중장 셔플 8인. 중장 전용 ×1.35로 62~65%. 완전 고정은 설계 판단 필요.
- 70인 관절: 근접 무거운 무기 9인에서 튐·뒤집힘. 밸러스트만 해머 접힘으로 개선, 그레이븐·텍톤은 제외.
- **미실행:** 장전·피격·취소 검수, CI(토큰 무효·자동 트리거 없음).
- **다음:** 기본 공격 튐 영웅 묶음(셰이드·이너시아·램파트·텍톤) 개별 팔꿈치 → 짧은 분절 육안 분류 → C4 모로우·공용 판정선 → 통합 후보 → D0.

## 2026-12-16 · C3 1차 (`breach-b313-c-batch`) · 공통 접지 미끄러짐, 트라이곤 후속, B290 기준선, 케른 Q
- 게임 `3202a40`, `78f63ef`, `06e4ef5`. [증거](evidence/c3/README.md). full 27/27, B290 트라이곤 통과.
- 공통: 보행 시계 ×1.75(`C3_CADENCE`). 디딤발 미끄러짐 60~85% → 28~60%(8인 실측). 후반 20인 팔 회귀 0.
- 트라이곤: 보폭 ±27, 공중 자세 3단계, 착지 정착 중 발 교차 수정. **등 장식 가림 미해결.**
- B290 실패 2건은 B291·B294가 대체한 구형 기준선이다(이전 커밋 재현). 공중·착지 4px 규칙은 유지했고, 이 규칙이 실제 회귀를 잡았다.
- 케른 Q 팔꿈치 뒤집힘 0. 퀴버 P4는 소유자 판단 대기(수정 안 함).
- 배치·검수 규칙을 `breach/AGENTS.md` "가변 배치와 검수 단위"에 기록했다.
- **다음:** 트라이곤 등 장식 렌더 분리, 리퍼·텍톤 전용 보행 미끄러짐, 1~50번 관절 프로브(후반 20인 도구 확장) → C4 모로우·공용 판정선 → 통합 후보 → D0.

## 2026-12-16 · C1b·C2 트라이곤 하체·체형, 공통 무릎 보간, 목 28인 검수 (`breach-b313-c-batch`)
- 게임 `5d7851b`, `5bc76b9`. [증거](evidence/c1b/README.md). 공통 `b291PelvisLeg` 무릎 위치 보간이 다리를 줄이던 결함 수정(94% 하한). 트라이곤 15.6→24.4, 스위치백 17.1→24.4, 이지스 불변. 트라이곤 발 들림 10→7.6, 어깨 ×1.14. 목 보정 28인 전원 육안 확인, 예외는 트라이곤 하나. full 27/27.
- 기존 실패 발견: `browser_b290.py --hero trigon` 정지 단언이 C1b 전에도 실패(17.60/8.80). `browser_b294_gait.py`는 B293 기준선이 필요해 현행 실행 불가.
- 트라이곤 모션 제작 측 B+ 후보. 남은 것: 공중 자세 고정, 넓은 보폭, 70인 공통 접지 미끄러짐(4~6px/프레임, 원인 미조사).
- **다음:** C3 후반 관절·파지(3~4인 묶음), C4 모로우·공용 판정선, 그다음 통합 후보, D0.

## 설계 원본 참조 (모든 세션 공통)
- **설계 원본은 비공개 저장소 `EpicenterGUY/breach-design-archive`에만 있다.** 새 세션은 `add_repo`로 이 저장소를 붙이고(소유자가 접근 권한 부여함) 아래 파일을 읽는다. 게임 개발은 `mobile-battle-game`에서 하고, **원본을 공개 저장소에 복사·커밋하지 않는다**(요약·해시·파일명 인용만 허용, 읽기는 스크래치패드에서).
- 2026-12-16 확인: 저장소 `visibility: private`, 푸시 가능, 커밋 `55480b0`. 파일 7개 SHA-256이 [DESIGN_BACKUP_MANIFEST.md](DESIGN_BACKUP_MANIFEST.md)와 전부 일치. 파일명 주의: ZIP은 `BREACH_MASTER_HANDOFF_2026-12-16_PHASE6_ADDENDUM (1).zip`로 올라가 있다(내용 동일).
- 파일: HANDOFF.md, design.json, audit.json(=phase2_audit.json 바이트 동일, 별도 진척 아님), phase2_audit.json, transcendence.json, inventory.csv, Phase 6 ZIP(지시서·70인 ROSTER JSON·README·MANIFEST).

## 2026-12-16 · C 배치 시작 (`breach-b313-c-batch`) · 후보, 병합·공개 금지

- 게임 `9813c67`(기준 fx `d77111b`). C1: 큰 머리/좁은 어깨 목 굵기 보정(공통 렌더, 28인, 시각만). 필수 full 27/27(HEAD, dirty false). [증거·한계](evidence/c1/README.md). **트라이곤 목·체형·하체는 미완**: 몸통·하체 미착수, 나머지 후속(후반 관절·파지, 모로우, 공용 판정선) 미착수.
- 모노리스·리코셰 FX 보완은 소유자 지시로 **잠정 마감**. 최종 S·실기기 보류, 전투 설계 B는 [종합 리워크 대기열](COMBAT_IDENTITY.md) 유지.
- [통합 후보 검증 계획](INTEGRATION_PLAN.md) 작성(main 병합·배포 제외).
- 변질 현행 구현 280개 추출 [`mutations_current.json`](evidence/c1/mutations_current.json). 초기 84종 원문 대조는 백업 파일 부재로 **시작 못 함**.
- **차단(소유자 필요):** ① Phase 6 ZIP(ROSTER JSON)과 설계 백업 원본이 이 세션에 없다. 두 축(기본 운용·숙련) 난이도 값을 지어내지 않으므로 난이도 개편은 파일 수령 전 미착수. 리코셰·밴티지는 JSON 기준에 통합할 예정(별도 변경 없음). ② 비공개 저장소 `breach-design-archive` 생성은 소유자 본인 로그인 필요.
- **다음:** 트라이곤 체형·하체(개별), 후반 관절·파지 묶음, 모로우, 공용 판정선 → 통합 후보 검증 → D0 우클릭. 포지·신규 캐릭터·병합·배포 금지.
## 2026-12-16 · B313q 리코셰·모노리스 FX·모션 국소 보완 · 사용자·실기기 확인 대기

- 게임 `0665f8ffb8be68dd44f5342cda7d54663adfe7c9` (기준 `ccfd37d`) · [증거](evidence/b313q/README.md). 판정·피해·자원·주기·탄도 불변: 리코셰 144쌍, 모노리스 108쌍 전후 동일, 흔들림 vshake 0, 필수 full 27/27(커밋 HEAD, dirty false). 게임 SHA [출시 준비 49788734496](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49788734496) 성공 · [후반 12인 49788739293](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49788739293) 성공. 공개 B312 main 5f67d39c 유지.
- 리코셰: Q 발사 관문 2박·벽 각인 접점(근거리 E와 형태 구분), 자기 탄 꼬리 깃·같은 편 탄 속 빈 머리(귀속). 모노리스: 수직 교차 시 소매 단면 표시, 같은 귀속 형태 규칙, 벽 관통 후 몸 적중을 어두운 압축 2박으로 분리. 피해 숫자 칸이 `fx.slice(-32)`에 의존하므로 큐 수명 변경은 되돌렸다(공용 70인 영향).
- 등급: 두 인물 제작 S 후보·독립 A+ 유지(보완 후 판독은 같은 세션이라 엄밀한 독립 아님)·**설계 B는 [종합 리워크 대기열](COMBAT_IDENTITY.md)**. 한계: 리코셰 16발 밀집 중심, 모노리스 커버 원배율 표식 크기·총구 화염 가림. 실기기·음향·장기전·최종 승인 미확인.
- 설계 백업: [목록·해시·대조](DESIGN_BACKUP_MANIFEST.md). 초월 심층 **70/70 후보 작성**(백업 3-12 FINAL이 벡터·콜로서스·블룸·브레이크노트 작성, 66/70은 12/14 시점 기록), 구현·승인 0. 받은 audit.json은 phase2_audit.json과 바이트 동일해 1단계 원본은 미확보로 본다. 초기 84종 원문은 배치 E에서 현행 코드 변질 분기와 대조해 복구한다. 원본 파일은 공개 저장소에 올리지 않는다.
- **다음:** 소유자 확인(두 인물). B 배치 병행분 완료: 타이틀 가림 검사 추가(`breach-b313-title` b724fe2, 폰 확인 대기), 난이도 누락 13인 수정(`breach-b313-difficulty` 78604420, 병합 대기). 다음 허용 작업은 C 배치(트라이곤 목·체형·하체, 후반 관절·파지, 모로우, 공용 판정선)이며 우클릭(D0) 이후는 그다음이다. 포지·신규 기능·병합·배포 금지.

## 2026-12-16 · 리코셰 29 독립 검수 완료 · 독립 FX A+ · S 보류 · 사용자 확인 대기

- 게임 `d868c6f6` 불변. [독립 검수 증거](evidence/b313p/README.md)는 별도 세션에서 같은 스크립트를 다시 실행하고 원본 프레임을 판독한 결과다. 144쌍 13,392틱 전후 동일, b313o 다이제스트 144/144 재현, 필수 full 27/27(HEAD 22d47e90), 표준 70인 오류 0, 흔들림 게이트 vshake 평타·S·E·Q 0→0(공개 B312 대비 통과). 새 CI 실행 없음(문서·증거만 추가). 공개 B312 main 5f67d39c 유지.
- 리코셰: 제작 S 후보 · **독립 A+** · 설계 B. 차단 결함 없음. S 보류 사유는 두 가지다. ① 근거리 E와 Q의 발사 직후·벽 접촉 3점 배치가 같다. ② 나와 같은 편 동료 리코셰가 같은 청색이라 겹친 순간 내 탄을 구분하기 어렵다. 보완안은 README 끝에 적었고 미착수다.
- 모노리스: 제작 S 후보 · 독립 A+ · 설계 B (변동 없음). 두 인물 모두 실기기·음향·장기전·사용자 최종 승인 전이다.
- 설계 백업: 소유자가 12/16 채팅으로 HANDOFF.md·design.json·audit.json·phase2_audit.json·transcendence.json·inventory.csv와 Phase 6 추가 ZIP을 제공했다. transcendence.json의 phase2 해시는 phase2_audit.json과 일치(cc120a5a…)한다. 그 JSON 기록은 70/70을 "심층 후보 작성"으로 표시하지만, 이 카드의 66/70(벡터·콜로서스·블룸·브레이크노트 잔여)과 대조가 끝나기 전에는 70/70으로 집계하지 않는다. 초기 84개 변질 원문은 여전히 미확보다. 저장소에는 아직 커밋하지 않았다.
- **다음:** 소유자의 모노리스·리코셰 확인. 리코셰 S 보완(위 두 항목, FX 전용)을 진행할지 결정받는다. 게이트 해제 전에는 포지·타이틀·우클릭·변질·초월·병합·배포를 하지 않는다. 해제 후 순서는 B(타이틀 `breach-b313-title` 7aeb405 이어받기, 난이도 누락 13인) → C → D0다.
- 실행 메모: 테스트가 `/usr/bin/chromium` 고정 경로를 쓴다. 클라우드 컨테이너에서는 `ln -sf /opt/pw-browsers/chromium /usr/bin/chromium`이 필요했다. motion_survey의 `--root`는 저장소 최상위 경로다.

## 2026-12-14 · 모노리스·리코셰 사용자 확인 대기

- breach-b313-fx 게임 `d868c6f6bce5869f72ecef325e18da48fd6e15a6` · [증거](evidence/b313o/README.md) `1e8e7fb9`. 공개 B312 main 5f67d39c 유지. Cloud CONNECT 403 미해결.
- 리코셰 제작 FX C → S 후보, 독립 미검증, 설계 B. 반사판·양손 복귀·실제 반사와 피해 분리·장전과 충전·팀별 경로·숫자 배치. Chromium 144쌍 13,392틱 동일, 필수 27/27. 출시 준비 49254440681·후반 12인 49254446551 성공. 근거리 E/Q 유사성·겹친 동료 탄 귀속 검토.
- [모노리스](evidence/b313n/README.md) 제작 S 후보·독립 A+·설계 B 잠정 마감. 수직 팔·견착 겹침, 동시 귀속, 관통 후 강약과 실기기 판독 보류. 두 인물 모두 실기기·사용자 최종 승인 전이다.
- [채팅 설계](HERO_QUALITY_STANDARD.md) 변질 70인 280종 후보 감사와 초월 70인 예비 분류 완료. 초월 심층 감사 66/70, 벡터·콜로서스·블룸·브레이크노트가 남았다. 구현 실적으로 집계하지 않는다.
- 다음은 리코셰 독립 검수 및 두 인물 사용자 확인이다. 포지·타이틀·신규 추가·병합·배포 금지. B305 모로우 조사, 8인 후속, 공용 판정선, 트라이곤 체형·목·하체, 후반 관절·파지, 난이도 누락 13명 유지. 아래는 이전 이력이다.

## 2026-12-14 · 모노리스 60 독립 FX A → A+ · 사용자 확인 대기

- 후보 `breach-b313-fx` · 이전 게임 `3461db58`, 증거 `72673a2`, 인계 `a01fbe0`. 보완 게임 `da9a58a3e287f44b9c91386cac18374f12eec9cd` · [독립 검수 증거](evidence/b313n/README.md) `9b9138672e1218d650e64eb6a07f125f45a0c602` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/da9a58a3e287f44b9c91386cac18374f12eec9cd/breach/index.html). Cloud CONNECT 403 재현, 원격 실행 미확인. B312 main `5f67d39c` 유지. 승인 없는 병합·배포 금지, 신규 추가 보류.
- [동일 배율 전신](evidence/b313n/body-1280-png.png), [Q 반전](evidence/b313n/peak.png), [4인 거치](evidence/b313n/team-360-png.png), [원배율 안정도·공성탄](evidence/b313n/meter.png), [탄종](evidence/b313n/rounds.png). 접힌 주팔과 자기 상태 표시, 발판·예고·탄체를 국소 보완했다. 제작 측 S 후보와 [70인 표](B313_ROSTER_FX_AUDIT.md) S 9·A 24·B 24·C 10·D 0·미검증 3, 심층 후보 7명 유지. 독립 A+와 실기기·최종 승인은 별개다. [전투 설계 B](COMBAT_IDENTITY.md) 3/5, [Q 중복성](ULTIMATE_IDENTITY.md) 대기. X 약실 재정비 포함 전투 규칙 유지.
- Chromium 108쌍 13,644틱, 추가 9쌍 1,571틱 동일. [비거치 반전](evidence/b313n/reversal.webp) 11.83, 거치 Fold 11.76·PC 12.19 월드 단위/틱. 필수 full 27/27, 밴티지 8쌍·캘리버 10쌍, 6인 Fold 터치 모사 통과. 게임 SHA의 [출시 준비 49250614533](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49250614533) 성공 15/15 · [후반 12인 49250619864](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49250619864) 성공 9/10, 통합 전환 단계 skipped.
- [장기 설계](HERO_QUALITY_STANDARD.md) 70인 초월 감사, 변질 33인 132/280종 초안까지다. 다음 채팅 설계는 밴티지·그레이븐·아크라이트다. 구현 진척으로 합산하지 않는다. 모노리스 2차 원문 수령 뒤 감사와 대조한다.
- **다음은 모노리스 사용자 검토와 우선순위 결정이다. 다음 캐릭터에 착수하지 않는다.** 수직 조준의 팔·견착 겹침, 동시 발사 귀속, 연속 충격 강약, Fold7 실기기 판독·장기 대전·음향·설치 PWA와 최종 승인 대기. [B305 모로우 조사](evidence/b313j/b305.md), [8인 후속 검수](B313_REVIEW_8.md), 공용 판정선 보류, 트라이곤 목·체형·하체, 후반 관절·파지, 난이도 누락 13명을 유지한다. 아래는 이전 이력이다.

## 2026-12-14 · 모노리스 60 FX C → S 후보 · 사용자 검토 대기

- 활성 `breach-b313-fx` · 기준 게임 `7cc5477d` · 게임 `3461db58005e6d3255558c6d13bccbdaafe23811` · [증거·재현](evidence/b313m/README.md) `72673a21dc36b15974df9b4f7105046612cfb8f8` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/3461db58005e6d3255558c6d13bccbdaafe23811/breach/index.html) Cloud CONNECT 403으로 원격 실행 미확인. 공개 B312 main `5f67d39c` 유지. 승인 없는 병합·배포 금지. 신규 추가 보류.
- [거치·해제](evidence/b313m/mount.jpg), [안정도·공중](evidence/b313m/stance.jpg), [탄착](evidence/b313m/cover.jpg), [Q 반전](evidence/b313m/turn.jpg). 두 발판과 총기 결합, 거치탄 안착과 빈 홈, 무게추 및 상체 반동, 초월·사망·보호 처리의 시각 보완. 전투 규칙 유지. [설계 B](COMBAT_IDENTITY.md), 난이도 3/5 유지. 밴티지 정지 축적과 볼트 [관통 Q](ULTIMATE_IDENTITY.md) 중복을 4단계에 검토한다.
- PC·Fold7 커버·내부 Chromium 108쌍 13,644틱, 6,060프레임 쌍, 총구 70건·접촉 102건, 피해 숫자 상자 교차 222→0. 필수 full 27/27, 밴티지 8쌍·캘리버 10쌍, B293 자세와 모바일 터치 통과. [출시 준비 49245099334](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49245099334) 성공 15/15 · [후반 12인 49245103698](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49245103698) 성공 9/10, 통합 전환 단계 skipped.
- [70인](B313_ROSTER_FX_AUDIT.md) 임시 S 9·A 24·B 24·C 10·D 0·미검증 3, 심층 FX 후보 7명. [캘리버 독립 A→A+](B313_REVIEW_8.md), 제작 측 S 후보·설계 B, 실기기 압력 판독 미확인. 기존 8인 후속 9동작·공용 판정선 보류. [채팅 설계 현황](HERO_QUALITY_STANDARD.md) 70인 초월 감사·21인 84변질 초안은 원문·호환 검증 전이다. 구현으로 집계하지 않는다.
- **다음은 모노리스 사용자 검토다. 다음 캐릭터로 자동 진행하지 않는다.** 커버 장전과 안정도 식별, 다중 거치 귀속, 공용 표식 뒤 탄체, 실기기·장기 대전·음향·설치 PWA·독립 평가·최종 승인 미확인. [B305 모로우 원인 조사](evidence/b313j/b305.md)와 검사, 트라이곤 목·체형·하체, 후반 관절·파지, 난이도 누락 13명 유지. 아래는 이전 이력이다.

## 2026-12-14 · 1차 독립 검수 반영 · 캘리버 35 국소 보완 확인 대기

- 기준 게임 `32f6e625`·인계 `93b5d2f5`. 게임 `7cc5477dfaaeb9fe10a7269e8ab655ae1adf1e59` · [검증 증거](evidence/b313l/README.md) `26c95c6160a3fbd42d99fe0801eb0497838e8f87` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/7cc5477dfaaeb9fe10a7269e8ab655ae1adf1e59/breach/index.html) Cloud HTTP 403으로 원격 실행 미확인. 공개 B312 유지, 신규 추가 보류, 승인 없는 main 병합·배포 금지.
- **다음은 사용자의 캘리버 보완 결과 확인이다. 그 전에는 모노리스 60에 착수하지 않는다.** [커버 원배율](evidence/b313l/native-360.png) · [약실](evidence/b313l/chamber.jpg) · [탄체·탄착](evidence/b313l/rounds.png). 개폐판과 레버를 총기 움직임에 연결하고 체력바 아래 압력 3칸과 밀폐 탭을 분리했다. 평타·S·E 재질과 접촉 반응을 구분했다. 밀폐 Q 분사, 전투 규칙과 공용 판정선은 유지했다.
- [독립 FX 8인](B313_REVIEW_8.md) A 케른·배너렛·캘리버, A+ 메리디언·밴티지, S 후보 리퍼·텟센·글레이셔. 캘리버 A는 보완 전 평가다. [70인 제작 측 등급](B313_ROSTER_FX_AUDIT.md)과 [독립·실기기·최종 승인](HERO_QUALITY_STANDARD.md) 각각 유지. 공용 판정선 대안, 나머지 4인 9동작, 8인 동일 배율 관절·체형 검수는 대기다. [전투](COMBAT_IDENTITY.md)와 [궁극기](ULTIMATE_IDENTITY.md) 대기열은 설계 단계에 검토한다.
- Chromium PC·Fold 커버·내부에서 시전자 효과의 얼굴 중앙 가림 39/42→0/42. [88쌍](evidence/b313l/comparison.json) 8,424틱, 양손·총구 자세 3,960개, 접촉 120건 일치. 필수 27/27, B306 30쌍, 밴티지 8쌍 통과. [출시 준비 49208810755](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49208810755) 성공 15/15 · [후반 12인 49208813485](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49208813485) 성공 9/10, 통합 전환 1단계 skipped.
- 커버 밀폐 탭과 압력 판독 속도, 완전 중첩 귀속, Fold 실기기·장시간 대전·음향·설치 PWA·사용자 최종 승인 미확인. [B305 모로우 기존 검사와 원인 조사](evidence/b313j/b305.md), 트라이곤 체형·목·하체, 후반 관절·파지, 난이도 누락 13명 대기열 유지. 아래는 이전 이력이다.

## 2026-12-14 · 캘리버 35 FX C → S 후보 · 8인 독립 검수 대기

- 기준 게임 `d8588460`, 인계 `0e7a357a`. 게임 `32f6e625720de962507b6d09e7e7f3bd2ec67856` · [검수 증거](evidence/b313k/README.md) `fa9528a3` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/32f6e625720de962507b6d09e7e7f3bd2ec67856/breach/index.html) Cloud 403으로 실접속 미확인. main B312 유지. 병합·배포 승인 없음.
- [8인 검수 인덱스](B313_REVIEW_8.md)에서 케른·배너렛·리퍼·텟센·메리디언·글레이셔·밴티지·캘리버의 기존 자료와 최신 기술 구성을 검토한다. **사용자 중간 종합 검수와 방향 확정 전 모노리스 60 착수 금지.** 신규 추가 보류.
- 설계 B 부분 리워크형, 권장 3/5(도감 누락). 전투·시각 중복 각각 중간. 정밀탄 후 밀폐 여부와 E 후퇴 선택 보존, S A·두 쌍발 B·초월은 4단계 대기. 모든 리워크 단계에서 [유사 3~5인과 Q 포함 독립 채점](HERO_QUALITY_STANDARD.md#모든-리워크-단계의-중복성-검수) 필수. [70인](B313_ROSTER_FX_AUDIT.md) 임시 S 8·A 24·B 24·C 11·D 0·미검증 3. 심층 FX 후보 6/70, 승인 수 유지.
- [약실](evidence/b313k/chamber.jpg) · [극각](evidence/b313k/steep.jpg) · [접촉](evidence/b313k/contact.jpg). 세 화면 88쌍 8,424틱, 접촉 120건, 숫자 교차 566→0. 필수 full 27/27, B306 30쌍, 밴티지 8쌍 통과. [출시 준비 49206100804](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49206100804) 성공 15/15 · [후반 12인 49206105025](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49206105025) 성공 9/10, 통합 전환 단계 skipped.
- 커버 잠금 표시·얼굴 가림, 동일 영웅 중첩, 실기기·장시간 대전·음향·설치 PWA·소유자 승인 대기. [기존 B305 모로우 조사](evidence/b313j/b305.md)와 검사 유지. 트라이곤 체형·목·하체, 후반 관절·파지, 난이도 누락 13명 기존 대기열 유지. 아래는 이전 이력이다.

## 2026-12-13 · 밴티지 13 FX C → S 후보 · 다음은 캘리버 35

- 기준 게임 `96e45f509`·인계 `66c9b756`. 게임 `d858846043ea97d9816671db17d493c911b33dba` · [검수 증거와 재현](evidence/b313j/README.md) `f71d30ef` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/d858846043ea97d9816671db17d493c911b33dba/breach/index.html) Cloud 프록시 CONNECT 403으로 실접속 미확인. main `5f67d39c` B312 유지. 승인 없는 병합·배포 금지.
- 설계 **A 유지형**, 권장 난이도 4/5. 밴티지도 도감 누락 13명에 포함된다. 정지 집중을 평타·S·Q가 공유한다. E 후 평타는 표식 유지, S·Q는 소비, E 적중 재입력은 후퇴다. 4단계에서 변질 A 보상과 E 재입력·X·Z 후퇴의 실전 중복 재평가.
- [총구·양손 복귀](evidence/b313j/rig.jpg) · [명중·약점](evidence/b313j/contact.jpg) · [장거리·초월](evidence/b313j/range.jpg). 620px 평타 t30·S t28·E t39·Q t25. 집중 탄선과 정밀 표시, 표식 조리개, Q의 눈금·개방과 별도 지연 잔향. PC와 Fold 두 화면 82건, 7,702틱 쌍 동일. 화면 내 발사 66건과 충돌 96건 일치. [혼전](evidence/b313j/mixed.jpg) 포함 3,902프레임 쌍, 숫자 3,014회 유지, 교차 522 → 0.
- 필수 full 27/27, B290 밴티지·vshake 통과. [추가 B305 모로우 실패](evidence/b313j/b305.md)는 변경 전 기준판에서도 재현됐다. B307 잠금과 과거 우선순위 단언의 차이를 별도 조사하며 검사 유지. 이전 49169101473·49169104286 성공. 게임 SHA [출시 준비 49171480608](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49171480608) 성공 15/15 · [후반 12인 49171484406](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49171484406) 성공 9/10, 통합 전환 단계 skipped. 실기기·장시간 대전·음향·동일 영웅 완전 중첩·설치 PWA·사용자 승인 대기. 승인 수 유지.
- [70인 표](B313_ROSTER_FX_AUDIT.md) 임시 S 7·A 24·B 24·C 12·D 0·미검증 3. 새 기준 FX S 후보 5/70. 다음은 **캘리버 35** 한 명이다. 설계·난이도 평가 후 [기존 화면](evidence/b313-roster/1280/35.jpg)에서 평타 탄착과 약실, S/E 구분, Q 연속 피해의 귀속을 검토한다. 이후 모노리스 60. 트라이곤 체형·목·하체, 후반 관절·파지, 난이도 누락 13명은 별도 대기열. 신규 추가 보류. 아래는 이전 이력이다.

## 2026-12-13 · 글레이셔 38 FX C → S 후보 · 다음은 밴티지 13

- 기준 게임 `985cd14a`·인계 `ac2d9550`. 게임 `96e45f50902de3910261104004026d929b035a4a` · [검수 증거와 재현](evidence/b313i/README.md) `b987cda9` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/96e45f50902de3910261104004026d929b035a4a/breach/index.html) Cloud 프록시 CONNECT 403으로 접속 미확인. 공개 main `5f67d39c` B312 유지. 승인 없는 병합·배포 금지.
- 설계 **A 유지형**, 난이도 권장 3/5. 글레이셔는 도감 누락 13명에 포함된다. 둔화 중 평타로 냉각을 얻어 즉발 E와 단계별 Q 중 선택한다. S 기본·A에는 둔화가 없고 B는 추가 관통과 둔화다. E B는 좁은 압축형이다. 4단계에 A 반경 확대의 연계성과 초월 4타의 재진입 억제 가치를 재평가한다.
- [연속 접점](evidence/b313i/contact-360.jpg)에서 평타 t19, S t17 서리 전파, E t0 얼음 기둥, Q t30·90·150 빙판 결빙·압착·개열. [조건부·초월](evidence/b313i/kit.jpg) 무장 해제 성공 시 표식, 같은 반경의 t204 재결빙. [템페스트와 혼전](evidence/b313i/QM-360.jpg) 포함 3,108프레임 쌍에서 숫자 4,700회 유지, 교차 2,046 → 0. 14,524틱 쌍 전투 기록과 [실제 피격](evidence/b313i/impact.jpg) 별도 1,812틱 쌍 일치. 경직 후 발사·설치분 유지, 탈락 후 후속 중단.
- full 27/27·vshake 통과. 추가 B305 전체는 기준판 모로우 회복 우선순위에서 중단, 분리한 글레이셔 세 화면 반경·피해 통과. 이전 49140998457·49141001605 성공. 게임 SHA [출시 준비 49169101473](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49169101473) 성공 15/15 · [후반 12인 49169104286](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49169104286) 성공 9/10, 통합 전환 단계 skipped. 실기기·음향·장시간 대전·동일 영웅 완전 중첩·설치 PWA·사용자 승인 대기. 기존 승인 수 유지.
- [70인 현황](B313_ROSTER_FX_AUDIT.md) 임시 S 6·A 24·B 24·C 13·D 0·미검증 3, 새 기준 FX 후보 4/70. 다음은 기존 감사 3순위 **밴티지 13** 한 명. 설계와 난이도 평가 후 [기존 장면](evidence/b313-roster/1280/13.jpg)에서 장거리 평타와 강화탄의 발사점·접점·반동 복귀를 대조한다. 이후 캘리버 35 → 모노리스 60. 트라이곤 체형·목·하체, 후반 관절·파지, 난이도 누락 13명은 별도 대기열이다. 신규 추가 보류. 아래는 과거 이력이다.

## 2026-12-13 · 메리디언 31 FX C → S 후보 · 다음 글레이셔 38

- 기준 `336426b4`·인계 `bf6b4250` 이후 원격 게임 `985cd14a97798121a89bfe203c6f833db1e94631` 확인. [증거와 재현](evidence/b313h/README.md) `abf2859f` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/985cd14a97798121a89bfe203c6f833db1e94631/breach/index.html) Cloud 프록시 CONNECT 403으로 접속 미확인. main `5f67d39c` B312 유지, 병합·배포 금지.
- 설계 A 유지형, 난이도 3/5가 적합하나 도감은 누락 13명 중 하나. [연속 적중](evidence/b313h/contact.jpg) · S 실제 변위별 측량 장치, E 삼각 착점과 수평 타격, Q 선택 순서별 수직 공명과 마지막 금빛 축. 15,472틱·2,584프레임 쌍, 숫자 교차 1,344 → 0. 별도 [Transit Yard 4층](evidence/b313h/yard.jpg) 668틱·84프레임 쌍, 템페스트 S 혼합 숫자 522회 유지, 교차 306 → 0. 경직 후 설치 유지·탈락 후 중단·엄폐·변질·초월 확인.
- full 27/27, B291, vshake, 리퍼·텟센 커버 통과. 이전 49138544222·49138548199 성공. 게임 SHA의 [출시 준비 49140998457](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49140998457) 성공 15/15 · [후반 12인 49141001605](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49141001605) 성공 9/10, 통합 전환 단계 skipped. 실기기·음향·장시간 대전·설치 PWA·소유자 승인 대기. 승인 수 유지.
- [70인 현황](B313_ROSTER_FX_AUDIT.md) 임시 S 5·A 24·B 24·C 14·D 0·미검증 3, 새 기준 후보 3/70. 다음은 **글레이셔 38** 설계 사전 분류 후 [기존 자료](evidence/b313-roster/1280/38.jpg)의 S 겹원·E/Q 눈꽃 중복부터 확인한다. 이후 기존 감사 순. 트라이곤 목·체형·하체, 후반 관절·파지, 난이도 누락은 별도 대기열이다.
- [장기 원칙](HERO_QUALITY_STANDARD.md) 한 달 이상 걸려도 캐릭터별 완성 우선, 신규 추가 보류. 4단계에서 변질 A 확장·B 대체 280종과 초월 70종 전수 재평가. 아래는 이전 이력이다.

## 2026-12-13 · 텟센 64 FX A → S 후보 · 다음은 메리디언 31

- 공개 B312 main `5f67d39c` 유지. 이전 게임 `04c72c66`·인계 `d7668b91`. 후보 코드 `336426b4e461fd8767e01608d2beb4aca04f73f3` · [증거와 재현 방법](evidence/b313g/README.md) `cd72255b` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/336426b4e461fd8767e01608d2beb4aca04f73f3/breach/index.html)는 Cloud CONNECT 403으로 실접속 미확인.
- 설계 A 유지형, 난이도 3/5 유지. [120Hz 연속 장면](evidence/b313g/sequence.jpg)에서 평타 t18 직선과 열린 쓸기, S 실제 핀 중심 개폐, E t0 닫힌 덧판 회수와 열린 다섯 날, 반격 t19 적중·환급을 확인했다. [Q t26·71](evidence/b313g/forms-1280.jpg) 전방·원형 절정 및 초월 +8 유지. [템페스트 혼전](evidence/b313g/canvas-360.jpg)에서 금색 끝선과 표적별 숫자를 분리했다. 경직 취소·공중·변질·S→E·X 포함 16,088틱 쌍 기록 일치. 2,740프레임 쌍에서 숫자 3,652회 유지, 숫자 상자 교차 3,468 → 0. 접점 144·경계 64·리퍼 커버·흔들림·full 27/27 통과.
- 이전 49136720624·49136723642 성공 확인. 후보 [출시 준비 49138544222](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49138544222) 성공 15/15, [후반 12인 49138548199](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49138548199) 성공 9/10(통합 전환 단계 skipped). 실물 Fold·동일 영웅 완전 중첩·폭 초과·장시간 대전·음향·설치 PWA·사용자 승인 대기. 승인 수 유지. main 병합·배포 금지.
- [70인 표](B313_ROSTER_FX_AUDIT.md) 임시 S 4·A 24·B 24·C 15·D 0·미검증 3. 새 기준 FX S 후보 2/70(리퍼·텟센). **다음 메리디언 31**은 설계와 난이도를 먼저 평가한 뒤 [기존 PC](evidence/b313-roster/1280/31.jpg)와 커버·내부에서 E 삼각점과 Q 자오선의 형태 중복을 확인한다. S 후보 이후 글레이셔 38 순서다. 난이도 누락 13명과 트라이곤 체형은 별도 대기열이다. 아래는 이전 이력이다.

## 2026-12-13 · 리퍼 FX A → S 후보 · 다음은 텟센 64

- 공개 B312 main `5f67d39c` 유지. 기준 `96f1e765`·이전 인계 `e52dbaa1`. 후보 게임 `04c72c6678fb0998fd2ad455897e87a21aab451b` · [검수 증거](evidence/b313f/README.md) `e162b23e` · [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/04c72c6678fb0998fd2ad455897e87a21aab451b/breach/index.html)는 프록시 403으로 접속 미확인.
- [S 회수](evidence/b313f/return-360.jpg)는 t23 날끝 간격 0.36px 이하, t24 이후 잔류 없음. [세 표적 Q와 템페스트 S](evidence/b313f/canvas-360.jpg)는 t103~111 이름·연결선·표적별 열로 구분. 혼합 숫자 표시 1,624회 유지, 표본 교차 208 → 0. 이전 550프레임·11,412틱 근거 재사용, 추가 6,792틱 쌍 전투 기록과 696프레임 쌍 미변경 동작 픽셀 일치. Z·경직 취소 등 14건, 접점 144·범위 64, 흔들림, full 27/27 통과.
- [출시 준비 49136720624](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49136720624) 성공, [후반 12인 49136723642](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49136723642) 성공(통합 전환 단계 skipped). 설계 A 유지형. 실제 Fold·음향·장시간 대전·설치 PWA 갱신·사용자 최종 승인 대기. 승인 수 유지. 동일 영웅 완전 중첩과 화면 폭 초과는 별도 확인.
- [70인 표](B313_ROSTER_FX_AUDIT.md) 임시 S 3, 새 기준 S 후보 1. **다음 텟센 64**의 닫힌 E 끝점, 열린 쓸기와 S 차별성부터 사전 설계 분류·연속 비교한다. 텟센 S 후보 이후 메리디언 → 글레이셔 순이다. 난이도 누락 13명·트라이곤 체형은 별도 대기열. 아래는 이전 작업 이력이다.

## 2026-12-13 · 현재 작업은 리퍼 19 FX · S 후보 전까지 유지

- 공개 main `5f67d39c` B312 유지. 이전 게임 `218cb80d`, 인계 `9f414974`에서 복구. 게임 `96f1e7653a2926a0afe40de1f6217bf4e630e5ba`, 증거 `49edd425`. [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/96f1e7653a2926a0afe40de1f6217bf4e630e5ba/breach/index.html)는 Cloud CONNECT 403으로 실접속 미확인.
- [연속 프레임·설계·검사](evidence/b313e/README.md) · [현황](B313_ROSTER_FX_AUDIT.md) · [장기 7단계와 개별 S 기준](HERO_QUALITY_STANDARD.md). 설계 A 유지형, FX B → A. 평타 교대 날, 즉발 S 갈고리와 E 역베기·광역 변질, Q 견인·교차 절단·초월, 피해 숫자 분리. Z·패시브·공중·경직 확인. 피해 숫자 표시 3,456회 유지, 표본 교차 2,524 → 0. 전투 11,412틱 쌍 동일, full 27/27, 70인 규격·206 피해·접촉·각도·대시·B307·흔들림 통과.
- 이전 CI 49109196781·49109199303 성공. 현재 [release readiness 49135350601](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49135350601) 성공, [last twelve 49135353528](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49135353528) 성공(통합 전환 단계 skipped). 실기기·사람 대전·소리·기설치 PWA·소유자 승인 대기. 승인 수 0/20·3/12·42/70 유지.
- **다음은 리퍼**. [S t19~25](evidence/b313e/flow-S.jpg) 바닥에 남는 말단을 날끝으로 회수하고 [밀집 Q t103~111](evidence/b313e/viewport-QC.jpg) 동일 수치의 표적별 열과 타 영웅 혼합 가독성을 검증한다. 텟센 A → 메리디언 → 글레이셔 → 기존 감사 순으로 한 명씩 진행한다. 이전 묶음 지시를 대체한다.
- 후속은 트라이곤 목·체형·하체, 후반 20인 상체, 동일 배율 70인 실루엣, [도감 13명 undefined와 필터 누락](evidence/b313e/codex.json), 난이도·설계 재평가. 신규 캐릭터 보류. 타이틀은 별도 브랜치다.

## 2026-12-13 · B313 전수 진단 후 1차 · 리퍼와 텟센

- 기준 코드 `953735f1`, 진단 `9bfc7346`. 최종 게임 코드 `218cb80dd1809551b392c2adf3822d608b1454c0`, [전후 화면·접촉·회귀](evidence/b313d/README.md) `2045d4d5`. 공개 B312·승인 수 0/20·3/12·42/70 유지. 타이틀 복귀 문제는 별도 브랜치.
- 리퍼 S 걸어 당기기와 E 올려 베기·절단면 분리, 텟센 S 철선 개폐와 E 닫힌 찌르기·열린 쓸기. 즉발 판정에 맞춰 무기 첫 자세를 바꿨다. [현황표](B313_ROSTER_FX_AUDIT.md) 화면 한정 리퍼 C → B, 텟센 B → A. 다음은 메리디언 31·글레이셔 38의 네 동작과 E/Q 중복 확인.
- PC·Fold 커버·내부 양방향 양팀 144쌍, 9,024틱 전투 상태 동일. 평타·Q 672프레임 쌍 픽셀 동일. 기본 및 준비 상태 S/E의 t0 실제 날 끝과 효과 시작점 대조, 범위·각도 64건, vshake 8개, 피해·상태 206, contact·dash·B307 paths 및 full 27/27 통과.
- GitHub [last twelve 49109199303](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49109199303) 성공. [release readiness 49109196781](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49109196781)는 조회 시 진행 중이므로 다음 세션에서 결론 확인. [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/218cb80dd1809551b392c2adf3822d608b1454c0/breach/index.html)는 GitHub HTML blob 일치, Cloud 프록시 CONNECT 403으로 실접속 미확인.
- 커버 화면 리퍼 E 숫자 겹침과 텟센 닫힌 E의 끝점, 실기기 난전·음향·PWA 갱신·소유자 승인 대기. 모든 변이와 경사까지 정밀 비교하지 않았다. 공개 병합·배포 보류.
## 2026-12-13 · B313 70인 전수 화면 진단 · 검수 진행

- 게임 코드 `953735f14a862eac3a1a09e0b20b42e546f85300` 유지, 직전 인계 `3a26d3c4`, [증거와 재개 방법](evidence/b313-roster/README.md) `426109fe`. 공개 B312, 승인 수 0/20·3/12·42/70 유지. 런타임·밸런스 변경 없음. 타이틀 복귀 문제는 별도 브랜치 유지.
- [70명 현황과 차수별 순서](B313_ROSTER_FX_AUDIT.md) · [280행 진행표](evidence/b313-roster/progress.csv). PC 일반 우향 시전자와 Fold 내부 저품질 우향 표적·커버 저품질 좌향 인물 중첩에서 대표 프레임 대조. 화면 한정 S 2, A 24, B 25, C 16, D 0, 미검증 3. 풀크럼 후속 사격·인터셉트 적탄·에스크로 정산을 별도 재현한다.
- 다음은 리퍼 19·텟센 64의 평타 대비 S/E 편차, 이후 메리디언 31·글레이셔 38의 E/Q 중복이다. 평타와 기존 우수 동작을 보존하고 매번 네 버튼과 유사 역할 평타를 함께 본다. 배너렛·케른 폰 검토도 여전히 대기다.
- Chromium 기본 회귀 통과. 기본 210장과 보충 9장 검사 통과. 16 평타는 bow, 17·23 근접은 close 참조. 스킬 호출 중 즉발 피해는 CSV에서 빠진다. 54·55 외 68명의 정밀 궤적 동기, 전 조합, 장시간·실기기·실전·소유자 승인 미검증. 게임 코드의 CI는 아래 3차 기록을 유지하며 이번에는 재실행하지 않았다. 수정 시 피해·범위·판정·쿨다운·흔들림과 전후 렌더를 다시 검증한다.

## 2026-12-13 · B313 FX 3차 · 배너렛과 케른

- 기준 `3d5e37b9`, 인계 `8964f793`. 최종 코드 `953735f14a862eac3a1a09e0b20b42e546f85300`, [검증 자료](evidence/b313c/README.md) `0889865d`. 공개 B312 유지. 타이틀 후보 분리, 승인 수 0/20·3/12·42/70 유지.
- 두 영웅 8개 동작을 같은 조건에서 비교했다. 배너렛 S 버팀대 잠금·E 피스톤과 명중 쐐기·Q 지점별 압착과 잠금쇠 분리, 케른 B 실제 망치 끝 절리와 파편·Q 후속 판석 파괴를 추가했다. 배너렛 B·케른 S/E는 캡처 픽셀 동일.
- PC·커버·내부 좌우 양팀 96쌍, 70px 근접 몸통과 무기 240개 일치. 케른 t22·배너렛 t23에 평타 피해와 큐 일치. 235px 방벽 연계 및 초월 지진 안전 구간 확인. 피해·상태 206, vshake 8시전, full 27/27, contact·dash·B291/292·B307 경로 통과. GitHub release readiness 49105632422·last twelve 49105635531 성공.
- [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/953735f14a862eac3a1a09e0b20b42e546f85300/breach/index.html). GitHub HTML blob과 로컬 동일. Cloud 프록시 CONNECT 403으로 링크 실접속은 미확인이다.
- 다음은 폰에서 배너렛 E 돌진 경계 겹침, 케른 평타 망치 끝과 암편, 두 Q의 후속 파괴와 피해 숫자 가림을 확인한다. 실기기·음향·장시간 대전·기존 PWA 갱신·소유자 승인 대기. 다음 영웅도 네 동작 전체를 [대기열](B312_MOTION_AUDIT.md#b313-후속-검수-대기열)에 따라 비교한다.


## 2026-12-13 · 실플레이 피드백 반영 · 다음은 배너렛과 케른

- 다음 작업은 [후속 대기열](./B312_MOTION_AUDIT.md#b313-후속-검수-대기열) 1번이다. 배너렛과 케른의 평타 완성도 편차, 일부 스킬이 평타보다 단조로운 현상이 보고됐다. 두 평타를 맞대고 각 영웅의 평타·S·E·Q를 함께 검수한다. 어느 동작을 고칠지는 아직 미정이다.
- [70명 공통 기준](./HERO_QUALITY_STANDARD.md#70명-공통-이펙트-비교)에 영웅 간 평타 비교, 영웅 내 역전 확인, Q 전개·절정·여운을 추가했다. 좋은 평타와 피해·판정은 보존하고 부족한 동작만 상향한다.
- 이번 변경은 문서만 해당한다. 새 렌더·수정·승인 없음. 런타임 `3d5e37b9e495e57d051ca0d6fc5bfd40ea633bf5`와 기존 CI 49082320989·49082323068 성공 기록 유지. 공개 B312와 아래 실기기 확인 대기 항목 유지.


## 2026-12-13 · B313 FX 2차 · 세 궁극기

- 이전 1차 `0f689437`·인계 `9dd0fcf7`. 최종 코드 `3d5e37b9e495e57d051ca0d6fc5bfd40ea633bf5`, [전후 증거](evidence/b313b/README.md) `f1d91a36`. 위버 Q 장력·방향·명중 반전, 블룸 Q 꽃맥·지면 뿌리·회복 새싹, 미라지 Q 분신별 지연·반사·파쇄와 조준 방향을 수정했다.
- Chromium PC 일반 및 Fold 커버·내부 저품질, 좌우·양팀, 기본·밀집 배치 72쌍. 피해·상태 206구성 동일, 12시전 흔들림 초과 0, full 27/27·contact·dash 통과. GitHub release readiness 49082320989·last twelve 49082323068 성공. 시각 승인 보류, 승인 수 0/20·3/12·42/70 유지. main 5f67d39 공개 B312 유지.
- [모바일 후보](https://raw.githack.com/EpicenterGUY/mobile-battle-game/3d5e37b9e495e57d051ca0d6fc5bfd40ea633bf5/breach/index.html). GitHub HTML과 로컬 blob 동일. Cloud 프록시 CONNECT 403으로 RawGitHack 응답 미확인. 도메인 추가 확인이 완료되지 않아 설정 변경 없음.
- 다음은 실제 폰에서 링크 접속, 위버 가로선과 숫자 겹침, 블룸 밀집 회복, 미라지 완전 중첩을 확인한다. 소리·설치 PWA 갱신·장시간 대전은 미확인이다. 타이틀은 별도 브랜치 유지. 이전 대기열은 아래 1차 기록 참조.


## 2026-12-13 · 배너렛 검증과 후속 6명

- 기준 main `5f67d39`(공개 런타임 `d4bbd5c`, 롤백 `0ed0da2`), 시작 후보 `12c8c8d`, 시험 `cdabad2`. 코드 `3ae21d0eedaf3d4f499b16d199c9045283c5c18b` → 공중 보완 최종 `0f68943705e9eb3ee7fb6fd22dc19ed854bdcb9d`. 버전·캐시·로스터·공개본 유지. 승인 수 0/20·3/12·42/70 유지.
- [설계 근거·비교표·재현](evidence/b313/README.md) · [배너렛 3판](evidence/b313/banneret-trial.jpg) · [공중](evidence/b313/banneret-air.jpg) · [커버 저품질](evidence/b313/360-low.jpg). 배너렛 B는 망치 끝에서 황동판과 리벳이 갈라진다. 급경사에서는 실제 끝과 조준축 간격을 연결했다. 럽처 S 걸쇠와 파열, 블룸 Q 개화와 회복 싹, 위버 Q 철선 위를 달리는 북, 리벳 E 명중 쇠턱, 텟센 B 주름과 Q 두 자세, 미라지 Q 거울을 적용했다. 네 버튼을 전부 비교했고 변경은 8개 동작이다.
- 로컬 Chromium 156. B312 대비 206구성 피해·상태 동일, 28시전 흔들림 게이트 초과 0. 배너렛 70px 근접 192개 몸통 프레임 동일, 23틱 큐와 피해 일치. PC·커버·내부 양방향·양팀·일반/저품질 캡처, full 27/27, contact·dash·combat·B291/292/293/300/312e 통과. 오프라인 새로고침 1회 오류 뒤 contact 재실행과 별도 신규 설치 3회 성공. 기존 설치 PWA는 미검증.
- GitHub Actions는 `3ae21d0e` release readiness 49079022376·last twelve 49079025226 성공. 최종 `0f689437` [release readiness 49079867837](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49079867837)·[last twelve 49079870681](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/49079870681) 모두 성공. 증거 커밋 `d61f136e`.
- 별도 [breach-b313-title](https://github.com/EpicenterGUY/mobile-battle-game/tree/breach-b313-title/breach) 코드 `74640b29`, 인수인계 `7aeb4053`, CI 49079502838 성공. B311·312 모두 일시정지 후 타이틀 복귀가 막혀 수정했다. 경기 종료 뒤 타이틀이 이미 뜬 상태의 소유자 증상은 아직 재현하지 못했다. FX 브랜치와 분리 유지.
- **다음** 실기기에서 배너렛 급경사 타격, 위버 Q 축소 가독성, 블룸·미라지 Q 다인 겹침을 먼저 본다. 럽처·배너렛 Q 겹원, 텟센 S/E 유사성, 배라지·세라프·업드래프트 E/Q 분리와 밴티지 이후 대기열이 남았다. 음향·장시간 플레이·사람 대전·기존 PWA 갱신·실제 Fold와 소유자 승인은 미확인이다. 아래 시험 제작과 대기 지시는 당시 기록이다.

## B313 FX 후보 · 배너렛 평타 시험 제작 · 2026-12-13
- 기준: main `0bb32ef` (B312 공개 런타임 `d4bbd5c`). 브랜치 `breach-b313-fx`. 런타임 후보 `cdabad227525fbf125e6c0845b2c48344d9587e4`. B312 공개판/버전/캐시/판정은 변경하지 않았다.
- 소유자 지시: Claude에서 개선한 역동성·밀도·마감 수준을 다른 영웅으로 확장한다. 다음 작업부터 가급적 Codex로 진행한다. 어색한 영웅 목록은 아직 없고, 이번 시험 대상은 기존 움직임 감사표의 배너렛 평타(기준 shape .011, 페이드 전용)를 AI가 선택했다.
- 수정: `breach/b292-fx.js`의 `drawB292Effect` 중 `b292BannerHammer`만 정적인 두꺼운 원호 대신 금속 압력판 5개(저품질 3개)가 타격 직후 한 방향으로 팽창·감속 정지하고, 밝은 금속 조각과 짧은 중심 섬광을 남기도록 분리했다. 기존 135px/±1.16 범위 외곽선 및 별도 팀 접촉 큐, 방벽 블록 연출 유지. 새 무기 실루엣 없음. 피해·판정·모션·큐 수명·쿨다운 불변(소스 변경 범위 기준).
- 확인: 로컬 Node에서 신규 분기와 같은 코드의 독립 모의 캔버스 테스트 244조건(양팀 색, 두 품질, 61시점) 통과: 유한 좌표, 기존 반경 내 도형, 고정 외곽선, save/restore 균형. 단, 실제 게임 파일 전체 구문 검사·Chromium·실전 회귀·시각 검수·CI는 미실행. 컨테이너 GitHub DNS 차단으로 전체 체크아웃 불가. 이 증거는 승인 아님. 승인 0/20·3/12·42/70 그대로.
- **Codex 다음 행동:** main과 후보 HEAD 확인 후 실제 소스와 기존 루베르·세라프/B309~B312 렌더 증거 비교. 후보/공개 B312 동일 조건에서 `python breach/tests/browser_b312_motion_survey.py --root breach --out <dir> --only 55 --every 2 --full`을 각각 실행해 평타 shape·vshake(공개 B312+0.15 이내) 비교. 실제 전후 연속 프레임(1280·360/656 저품질, 좌우·양팀) 확인, 타격과 무기 경로 일치 확인. 필요하면 재제작. `browser_b309_lens_compare.py` 대상 세트에 배너렛 B/S/E/Q 피해 비교 추가 및 기존 180구성, 관련 contact/dash/combat/full 회귀 유지. 실제 시각 및 소유자 승인 전 공개 금지. 코드/CI/미확인 기록 갱신.
- 다음 후보(검토 후): 럽처 S, 블룸 Q, 위버 Q, 리벳 E, 텟센 평타, 미라지 Q. 타이틀 버튼 버그는 별도 `breach-b313-title`에서 처리하며 동시에 같은 브랜치를 변경하지 않는다.


## 인수인계 · B312 공개 후 대기 · 2026-12-12 21:45
- **상태:** main = 공개 B312(`d4bbd5c`, 롤백 `0ed0da2`). 활성 작업 브랜치 없음. 승인 수 0/20·3/12·42/70 그대로. 소유자 폰에서 B312를 봤고 **어색한 영웅이 있다고 함 — 목록은 아직 못 받음.**
- **소유자 기준(판정 아님):** 이펙트 모양·재질은 영웅마다 다르게, 밀도·마감은 루베르·세라프 수준, 예고→발동→여운 리듬·팀 경계·저품질 가독성은 공통으로 유지.
- **다음 작업:** ① 소유자에게 어색한 영웅·스킬 목록을 받는다(없으면 묻는다). ② main에서 새 브랜치(`breach-b313-...`)를 만들고 이 카드 첫 줄에 적는다. ③ 목록의 영웅만 진단→수정(FX만이면 판정·피해 불변, 흔들림 게이트 공개 B312 기준 +0.15, 기존 회귀 유지). 그다음 움직임 대기열 11–20위, 배라지·세라프·업드래프트 E/Q 분리. 몸통 동작(예: 텍톤 해머 복귀 틱 28~40)을 바꿀 땐 영향 범위부터 보고.
- **모델 가이드:** 진단·병합·문서는 Sonnet, 디자인 판단·밀도 기준·밸런스는 Opus high.
- **미확인:** 실제 Fold, 소리, 장시간·사람 대전, 설치된 PWA의 서비스 워커 갱신.
- **B312에서 고친 영웅 요약(상세는 아래 B312c~g 절·업데이트 기록):**
  - 칸토르·앵커·트라이곤: S/E/Q 모양 규칙 적용. 트라이곤은 무지개 제거, Q는 결정 창 수렴→명중 틱 폭발→파편(B312d).
  - 래티스·넥서스: 스킬별 분리. 넥서스 S·E는 명령선 흔들림 고정(B312d).
  - 모션 도우미 10명(리퍼·시구레·스위치백·벡터·텍톤·모로우·풀크럼·콜로서스·레반트·녹스): 한 방향으로 한 번 움직이고 감속 정지, 떨림 제거(B312c).
  - 스위치백 Q, 벡터 S·Q, 풀크럼 S: 안 보이던 그림을 새로 그림(B312d).
  - 풀크럼: S·Q 거절 표시 추가(B312e), **S를 탄 1발에서도 허용·1발 소모**(B312f, 소유자 선택 1번. 0발·장전 중은 거절).
  - 텍톤 S·평타, 콜로서스 평타, 모로우 Q: 새로 그림(B312d). 텍톤 평타는 램을 없애고 실제 해머 끝 충격으로 교체(B312g). 몸통 모션은 B311과 픽셀 동일, 느린 복귀(틱 28~40)는 안 건드림.
  - 판정·피해·범위·쿨다운은 풀크럼 S 사용 조건 외에 불변. 피해 180구성이 공개 B311과 동일.
- **미해결 버그(소유자 폰 판정, 2026-12-12 21:46):** **게임 플레이 후 타이틀로 돌아오면 타이틀 버튼이 안 먹힌다.** 어떤 버튼인지·어떻게 타이틀로 돌아왔는지·새로고침하면 되는지는 아직 모름. 공개 B311(`0ed0da2`)에서도 그런지 먼저 재현·비교하고(B312 때문인지 구분), 오버레이가 클릭을 가리는지·리스너 해제·상태 플래그·입력 잠금 잔존을 본다. 판정·밸런스 불변, 타이틀 복귀 반복 회귀 테스트 추가. **FX 작업과 브랜치를 나눈다**(`breach-b313-title` 따로, `breach-b313-fx` 따로. 같은 브랜치에서 동시에 하지 않는다).
- **작은 문서 다듬기(선택):** B312 업데이트 기록 마지막 줄 "판정, 피해, 범위, 시간, 회복, 보호막은 바뀌지 않았습니다"는 풀크럼 S 사용 조건 변경(탄 1발 허용)과 같이 있어 헷갈릴 수 있다. "풀크럼 S 사용 조건 외에는 바뀌지 않았습니다"로 고치는 것을 다음 릴리스 때 검토.
- **참고:** 원격의 `breach-title-leap`은 이전(2026-12-04, 이전 전) 소유자 작업 브랜치라 이 카드와 무관하다. 건드리지 않는다.

## B312 공개 완료 · 2026-12-12
- 소유자 육안 OK(텍톤 평타 B312g, 풀크럼 S 1발 규칙 B312f, B312d 전부) 후 공개했다. 공개 빌드 B312, 서비스 워커 캐시 `breach-offline-v312-b312`.
- **병합:** main이 `0ed0da2`에서 문서 전용 커밋 `32da5c7`(AI 공통 규칙 문서)만큼 앞서 있어 `0dce926`으로는 fast-forward가 불가능했다. 브랜치에 main을 병합(`d4bbd5c`, 변경은 문서 파일뿐: `AGENTS.md`, `AI_RULES.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `breach/AI_PORTABILITY.md`)한 뒤 main을 `32da5c7`→`d4bbd5c`로 fast-forward했다. 강제 push 없음.
- **병합 SHA CI:** 출시 준비 48974337730, 후반 12인 시각 48974339576 모두 성공. Pages 배포 48974639835 성공.
- **실제 공개 파일 확인:** `/breach/` 200, `index.html`의 `breach-build`=B312, `sw.js`의 `BUILD='B312'`·`breach-offline-v312-b312`, 릴리스 노트 `version:'B312'`, 매뉴얼 B312g 문구. `index.html`·`sw.js`·`ui/release-notes.js`·`manual.html`의 SHA-256이 저장소 파일과 일치한다.
- **롤백 기준: `0ed0da2`**(B311 공개본 런타임). 롤백은 소유자 승인 전에는 하지 않는다. 문서 커밋 `32da5c7`은 런타임과 무관하다.
- **한계:** 실제 기기(Fold 포함)·청각·장시간 플레이 확인은 하지 않았다. 설치된 PWA는 서비스 워커 업데이트 후 새 캐시로 바뀐다(기기에서 확인 안 함). 승인 수치는 그대로다(늦은 20 종합 0/20, 상체 3/12, 일반 2차 42/70).

## B312g · 텍톤 평타 FX 수정 (소유자 폰 판정 "평타 모션이 어색함", 공개 보류) · 2026-12-12
- **진단(기준 후보 `61375f4`, 공개 B311 `0ed0da2`, 같은 고정 틱):** `tests/browser_b312g_tecton_basic.py`로 16개 시각을 좌우·1280·저품질·360에서 뽑았다.
  - **몸통(원래 모션)은 원인이 아니다.** 효과를 전부 뺀 몸통 전용 프레임이 B311·61375f4가 모든 틱, 모든 구간에서 픽셀까지 같다. `git diff 0ed0da2 HEAD`에도 텍톤 몸 동작 코드 변경이 없다. 피해 39.2도 같다. 해머 팁 궤적(실측): 틱 16에서 앞·위, 틱 20~24(타격)에 앞쪽 약 60px, 틱 28~34에 천천히 되돌아와 틱 40에 몸 쪽으로 복귀. 피해와 큐는 틱 22(`attack` ≈ 0.157)에서 같이 생긴다.
  - **어색함의 원인은 B312d FX(`b312dPile` 평타 분기)다.** 가슴 높이에 슬리브·막대·해머 머리의 램을 가로로 새로 그려서 세 가지가 어긋났다. (1) 실제 해머는 앞·아래로 내려치는데 램은 수평이라 무기가 두 개로 보였다. (2) 램은 큐가 생긴 뒤 0.07초에 걸쳐 뻗어 틱 30~37에야 가장 길어진다. 몸통 타격은 틱 22에 끝점이고 그 뒤 되돌아오는 중이라 FX가 몸통을 0.1초쯤 뒤따랐다. (3) 슬리브 상자가 앞팔을 덮었다.
  - 공개 B311 FX는 길쭉한 마름모 창이 가슴 높이에서 나가는 별개의 모양이다(몸통 타격과는 역시 따로).
- **수정(FX만):**
  - 새 `b312gSample`/`b312gTip`: `b44Armory` 텍톤 분기가 그려질 때 무기 프레임의 캔버스 변환과 팁을 기록하고, FX가 그 변환으로 실제 무기 팁(위치·축)을 읽는다. 좌우·모든 자세에서 정확하다. 못 읽으면 조준 방향 60px로 대체한다.
  - 새 `b312gStrike`(텍톤 평타 전용): 램을 그리지 않는다. 큐가 생기는 틱(=몸통 타격)에 그때의 실제 해머 팁에 별 모양 충격 한 번, 광선 3줄(저품질 2), 돌 조각 4개(저품질 2)가 앞·아래로만 흩어진다. 실제 범위(110/135, ±1.16)는 가는 단층선으로 남는다. 팀색 가장자리, 바닥 클립은 유지한다. 충격은 유지하다 여운에서 한꺼번에 사라진다.
  - `b312dPile`은 이제 S 전용이다. 평타 분기만 걷어냈고 S 그림은 같다(S 흔들림도 같음).
  - 판정·피해·사거리·쿨다운·큐 생성 시점은 그대로다. 몸 동작 코드도 건드리지 않았다.
  - 중간에 충격을 따로 일찍 사라지게 했더니 FX 중심이 앞뒤로 움직여 vshake가 0.17이 되어(공개 B311 0 + 0.15 초과) 함께 사라지게 바꿨다. 돌 조각이 뒤로 가거나 위로 뜨던 것도 없앴다.
- **업데이트 기록·매뉴얼:** 텍톤 평타 문구를 바꿨다.
- **로컬 검증(기준 `0ed0da2`):**
  - 흔들림(`browser_b312_motion_survey.py --every 2 --full --only 36`): 평타 vshake **0**(공개 B311 0, 직전 후보 0.15, 게이트 ≤ 0.15). S는 0.2로 직전 후보와 같다(B311 0.1, 게이트 이내).
  - 피해(`browser_b309_lens_compare.py --set b312d --damage`): 180구성이 공개 B311과 같다.
  - 통과: b293_regular, contact_cues, b308 dash survey, b307 combat followup, b300 quiver-current, b291 focus, release_notes, full 프로필. b299는 기존처럼 `browser_b296.upgrade` 단계에서 실패한다(이번 변경과 무관한 기존 실패, 위 로그 확인).
  - 몸통 전용 프레임 불변(1280/1280 저품질/360 × 좌우).
- **원격 CI(`add35e5`):** 출시 준비 48959006199, 후반 12인 시각 48959008164 모두 성공.
- **증거:** `evidence/b312/b312g/`(3단 비교 `b312g-three-way.jpg`, 전체 시트와 JSON).
- **한계:** 실제 폰·손맛은 확인하지 않았다. 몸통의 해머 스윙 리듬(예고→타격→복귀)을 더 다듬으려면 FX가 아니라 몸 동작 변경이라 이번 범위 밖이다. 소유자가 어색하다고 한 부분이 몸통 스윙 자체(틱 28~40의 느린 복귀)라면 다음 단계에서 따로 판단해야 한다. 승인 수치는 그대로다(늦은 20 종합 0/20, 상체 3/12, 일반 2차 42/70).
- **다음:** 폰으로 텍톤 평타를 다시 보고 어색함이 남는지 판정. 남으면 어색한 순간을 알려 달라(몸통 복귀 vs 충격 위치).

## B312f · 풀크럼 S 규칙 변경: 탄 1발에서도 사용(1발 소모) (소유자 선택 1번, 공개 보류) · 2026-12-12
- **소유자 결정:** B312e 거절 표시 OK, 규칙은 1번. S(약실 넘기기)를 탄 1발에서도 허용하고 그 1발만 소모한다. 0발·장전 중은 지금처럼 거절하고 거절 표시는 유지한다. 2발 이상일 때 동작은 그대로다.
- **변경 전 영향 범위 조사:**
  - `b291SkillReason`을 쓰는 곳은 다섯 군데다. 모두 같은 함수를 부르므로 한 줄 변경으로 일관된다.
    - 입력 수락 `b125bInputPlan`
    - 실행 `b82SkillCore`
    - 버튼 상태 `abilityState`
    - 거절 표시 `b312eDenied`
    - 메리디언(30)·모노리스(59) 조건(풀크럼 분기 밖이라 영향 없음)
  - 봇: `b291FulcrumBot`은 자체 조건 `a.ammo>1`이 있어 S를 1발에서 쓰지 않는다. 바꾸지 않았다. 실제 엔진 봇 결투(풀크럼 대 럽처·캘리버, 시드 4 × 좌우 = 16판, 30초)는 B312e와 결과·틱·피해가 16판 모두 같다.
  - 2변형(즉시 장전)은 원래 탄약 수 게이트를 거치지 않는다(만탄이면 "약실 가득 참"만). 영향 없음.
  - 1변형(사격 지연 초기화)은 1발에서 써도 남은 탄이 없어 이득이 없다.
  - 승천형은 Q에만 있다. Q 게이트(탄 1발 이상)는 그대로다.
  - 장전: 0발에서는 사격 입력이나 R로 장전이 시작되고, 장전 뒤 약실 순서는 결투탄부터 다시 시작한다. 그래서 1발에서 S를 쓰는 것은 "마지막 탄을 버리고 장전을 앞당기는" 선택이 된다.
  - S 시전에 붙는 장비 cast 발동, E 쿨 반환, 이동 속도는 5.85초 쿨다운에 묶여 있어 횟수 상한이 그대로다.
- **밸런스 시뮬레이션:** `tests/browser_b312f_fulcrum_rule.py`. 실제 엔진을 고정 스텝으로 돌린다. 플레이어 입력 경로로 기본 사격을 유지하고, 300px 앞 허수아비를 60초 동안 쏜다. 같은 빌드에서 규칙만 바꿔 두 번 잰다. 레벨 1(연습), 5·10(승천 성장, 10은 명사수 장비 +2발) × 변형 0/1/2 × S 사용 패턴 4종이다.
  - S를 안 쓰거나, 쿨마다 쓰거나, 제동탄을 노려 쓰는 패턴은 모든 레벨·변형에서 두 규칙의 결과가 같다(차이 0). 예외는 레벨 10 제동 노림인데 +0.3%(0변형)·+1.1%(1변형)다.
  - "1발 남았을 때만 S" 패턴과 S를 안 쓴 경우의 비교:
    - 레벨 1: 0변형 −1.4%, 1변형 +1.3%
    - 레벨 5: 0변형 +3.1%, 1변형 +3.0%
    - 레벨 10: 0변형 +4.5%, 1변형 +4.5%
    - 이유: 마지막 탄(대개 제동탄 20)을 버리는 대신 장전이 약 0.55초 빨라진다.
  - 플레이어가 고를 수 있는 최선 패턴끼리 비교한 피해 상한(0/1변형): 레벨 1은 1408 → 1408(0%), 레벨 5는 3485 → 3492(+0.2%), 레벨 10은 10423 → 10542(+1.1%).
  - 2변형의 최선(1520·3891·11326)은 바뀌지 않았고 여전히 가장 높다.
  - 판단: 상한 변화가 최대 +1.1%라 "눈에 띄게 달라짐"은 아니라고 보고 구현했다. 허수아비 DPS일 뿐 승률이 아니다. 원자료는 `evidence/b312/b312f/b312f-fulcrum-rule.json`.
- **런타임 `5ad7b69`:**
  - `b291SkillReason`의 풀크럼 S·Q 조건을 "탄 1발 이상"으로 바꿨다(S 소모는 원래대로 1발). 거절 이유는 "탄약 필요"로 통일했다.
  - 거절 표시가 요구하는 탄을 1발로 바꿨다(0발이면 빈 칸 하나가 주황 테).
  - 봇·피해·쿨다운·사거리·장전·Q는 그대로다.
  - 업데이트 기록과 매뉴얼 문구를 고쳤다.
- **테스트 `40c024c`(의도된 변경):**
  - `browser_b291`의 풀크럼 테스트에 다음 확인을 추가했다: 1발에서 S가 실제 키로 발동하고 탄이 0이 된다. 0발("탄약 필요")과 장전 중("장전 중")은 거절되고 쿨이 시작되지 않는다. 봇은 1발에서 S를 쓰지 않는다.
  - `browser_b312e_fulcrum_s` 기대값을 바꿨다. 1발, 2발에서 쏜 직후, 1발 연타가 거절에서 발동으로 바뀌었다. 0발·장전 중·2변형 만탄은 계속 거절이다. 이제 B311·B312e·후보 세 빌드를 같은 26개 조건으로 비교한다.
  - 거절 시트의 첫 행은 "0발, 장전 전"으로 바꾸고, "허용 S(1발)" 행을 추가했다.
- **회귀(로컬, 기준 `0ed0da2`):**
  - 통과: b291 focus, b312e 조사 `--check`, b293_regular, contact_cues, b308 dash survey, b307 combat followup, b300 quiver-current, release_notes, full 프로필.
  - 피해: `--set b312d --damage` 180구성이 공개 B311과 같다.
  - 흔들림: 풀크럼 `--full`, B/S/E/Q vshake 0으로 공개 B311과 같다.
  - b299: 이전과 같은 B298→B299 업그레이드 단계 타임아웃.
- **증거:** [evidence/b312/b312f](./evidence/b312/README.md).
- **원격 CI(`e97385f`, workflow_dispatch):** 출시 준비 48955670441, 후반 12인 시각 48955672304 **성공**.
- **한계:** 실제 폰·소리·사람 대전 확인 안 함. 시뮬레이션은 허수아비 DPS와 봇 결투이며 승률 판단이 아니다.
- **승인 수 변화 없음:** 0/20, 3/12, 42/70. B312 공개 보류는 그대로다.

## B312e · 풀크럼 S "가끔 발동 안 됨" 원인 조사 + 거절 표시 (공개 보류) · 2026-12-12
- **소유자 폰 판정:** 풀크럼 S가 가끔 발동이 안 된다.
- **재현 도구:** `tests/browser_b312e_fulcrum_s.py`. 실제 S 입력으로 26개 조건을 누른다(PC 1280은 ShiftLeft 키, 360 터치는 `#touchSkill1` 탭). 누를 때마다 다음을 기록한다.
  - 입력 수락(`bufferCombatInput`)과 그때의 게이트 값
  - 실제 실행(`b291FulcrumSkill`)
  - 실린더 신호 생성·그리기 횟수
  - 거절 신호
- **B311과 비교:** 공개 B311 `0ed0da2`와 후보에서 실행/거절이 **26개 조건 모두 같다**. B312d 그림 재작업이 만든 문제가 아니다.
  - 발동이 정상인 조건: 준비 상태, 4연타(첫 입력만), 쿨다운 0.15초 전 선입력, 쿨다운 직후, 탄 2~3발, 기본탄 직후, 연사 유지 중(0.35·1.2초), 피격·넉백 중, 조준 위·아래·뒤, 점프, E 이동, Q 결투 자세, 1변형, 2변형(4발).
  - 발동이 막히는 조건은 전부 기존 B291 탄약 게이트(`b291SkillReason`)다.
    - 탄 1발이나 0발(장전 시작 전 약 0.6초 포함): "탄약 2발 필요"
    - 장전 중: "장전 중"
    - 2변형인데 탄이 가득 참: "약실 가득 참"
    - 탄 2발에서 기본탄을 쏜 직후 S: 1발이 남아 거절된다. 실제 플레이에서 가장 흔한 "가끔"이다.
  - 쿨다운 0.3초 이상 남았을 때의 선입력은 0.22초 선입력 창 밖이라 버튼의 쿨다운 표시로 끝난다. 입력 시점에 따라 갈린다.
  - 연사를 유지하면(6발, 장전 1.395초) S는 약 절반 시간 동안 막힌다. 5초 측정에서 준비 45, 장전 중 25, 탄약 부족 22, 대기 5 표본이었다.
- **원인:** 판정 규칙(S는 탄 2발 이상·장전 아님)은 의도대로 작동한다. 그런데 거절될 때 화면 피드백이 작은 버튼 글자뿐이라 폰에서는 "S가 안 나간다"로 읽혔다. 실린더 그림 자체는 발동 시 B311보다 약 3배 크고 오래 보인다(가시 픽셀: 1280 약 2600 대 1000, 360 저품질 약 410 대 140). FX 예산에서 빠지지도 않는다(followArt는 예산 대상이 아님).
- **수정(FX만, `e9aebb6`):** 풀크럼 S·Q를 탄약 게이트가 거절하면, 누른 순간 총 옆(실린더 자리)에 표시가 뜬다.
  - 회색 약실이 한 칸 딸깍 돈다(한 방향, 0.09초 감속 정지).
  - 남은 탄은 밝은 칸이고, 필요한데 빈 칸은 주황 테다. 장전 중이면 진행만큼 파란 점이 찬다.
  - 이유 글자는 총 쪽 옆에 둔다(이름표와 겹치지 않게).
  - 0.62초 뒤 가라앉아 사라진다. 0.3초에 한 번만 뜨고, 내 영웅만 마른 딸깍 소리를 낸다.
  - 사용 조건·피해·재사용 대기·선입력 창은 바꾸지 않았다. 업데이트 기록과 매뉴얼에 문구를 추가했다.
- **판정 쪽 선택지(소유자 결정 전 구현 안 함):**
  - ① S를 탄 1발에서도 허용(약실 넘기기에 1발만 소모)
  - ② 장전 중 S로 장전 취소 후 넘기기
  - ③ 현행 유지 + 거절 표시(이번 구현)
- **회귀(로컬, 기준 `0ed0da2`):**
  - 통과: `browser_b312e_fulcrum_s --check cand`(26개 조건, B311 비교 포함), `browser_b291 --mode focus`(풀크럼 실린더·장전·결투), b293_regular, contact_cues, b308 dash survey, b307 combat followup, b300 quiver-current, release_notes, syntax, full 프로필.
  - 피해: `browser_b309_lens_compare --set b312d --damage` 180구성이 공개 B311과 같다.
  - 흔들림: 풀크럼 `--every 2 --full`, B/S/E/Q vshake 0/0/0/0으로 공개 B311과 같다.
  - b299: 이전과 같은 B298→B299 업그레이드 단계(`browser_b296.upgrade`) 타임아웃.
- **증거:** [evidence/b312/b312e](./evidence/b312/README.md). 조사 JSON과 거절 연속 프레임(1280·360 저품질, 좌우, 이유 4종 + 허용 S 비교).
- **원격 CI(`7191976`, workflow_dispatch):** 출시 준비 48940664712 **성공**. 후반 12인 시각 48940666915는 1회차 실패였다. 테스트 전 브라우저 설치 단계에서 러너의 apt 저장소(packages.microsoft.com)가 403을 냈고, 코드와는 무관하다. 실패 작업만 재실행한 2회차는 **성공**이다.
- **한계:** 실제 폰(Fold)·소리 확인 안 함. 소유자가 겪은 정확한 상황(탄 수·변형)은 모른다. 위 재현 조건 중 하나로 추정한다.
- **승인 수 변화 없음:** 0/20, 3/12, 42/70. B312 공개 보류는 그대로다.

## 인수인계 · 소유자 육안 대기 + FX 일관성 기준 · 2026-12-12
- **상태:** 후보 `015aaf8`(B312d, CI 48834589034·48834593544 성공). 공개는 B311(main), B312 공개 보류. 승인 수 0/20·3/12·42/70 그대로.
- **소유자 육안 대기(폰):** 트라이곤 Q(수렴→폭발→파편), 스위치백 Q·벡터 S/Q·풀크럼 S 가시성, 텍톤 S/평타·콜로서스 평타·모로우 Q·넥서스 S/E 흔들림. 아직 결과 없음 → **공개 승인으로 보지 말 것.**
- **소유자 의견(판정 아님):** 새 FX가 다른 영웅과 동떨어지면 일관성이 떨어진다. 루베르 응혈 결정·세라프 "빛기둥과 깃털 칼"이 좋았다(B309 순위 문서의 기준, 세라프 B310 승인). → **모양·재질은 영웅별로 다르게, 밀도·마감은 루베르·세라프 수준**을 기준으로 삼는다. 육안 때 같은 판에서 비교해 부족한 영웅/스킬만 알려 주기로 함.
- **다음:** ① 육안 결과 반영. ② OK면 B312 공개(main fast-forward, 롤백 `0ed0da2`) 후 실제 공개 파일 확인 — Sonnet 보통. ③ 밀도 보강(루베르·세라프 기준)과 움직임 대기열 11–20위 — Opus high. 배라지·세라프·업드래프트 E/Q 분리도 대기.

## B312d · 트라이곤 Q 1안 구현 · 정적/흐린 FX 그림 재작업 · 넥서스 S·E 안정 (공개 후보, 공개 보류) · 2026-12-11
- **기록 보충:** 다른 세션이 2026-12-12에 남긴 "코드만 push됨, 기록·검증 미완" 메모(`c66813c`)의 빈칸을 이 절이 채운다. 회귀·피해·프레임·흔들림은 아래와 같고, CI 실행 ID도 이 절에 있다.
- **소유자 폰 판정(판정만, 승인 수 반영 아님):** 흔들림 OK(리퍼 S·시구레 E·바크 E·녹스 E·콜로서스 Q 좋음). 스위치백 Q·벡터 S·풀크럼 S는 거의 안 보이고, 텍톤 S는 흐리고, 모로우 Q는 그냥 원이다. 트라이곤 Q는 1안(결정 수렴)으로 정했다.
- **런타임 `02c88ae`(FX만, `b312dArt` 묶음):**
  - 트라이곤 Q 1안: 예고 0.32초 동안 세 노드에서 결정 창이 솟고(화면 위 10px 안으로 고정), 마지막 0.18초에 중심으로 수렴한다. 실제 명중 틱에 중심 폭발(`b312TrigonBurst`)이 한 번 터지고, 파편 12개(저품질 6개)가 실제 링크 띠로 날아갔다가 가장 가까운 발판 위로 떨어져 사라진다. 노드 첨탑·무지개 링크는 그리지 않는다. 공용 팀 빔 경계는 유지한다.
  - 스위치백 Q(교전 프로토콜): 머리 위(이름표 위) 정밀판(청)·연사판(주황)이 미끄러져 맞물리고 이음새가 잠긴다. 바라보는 방향으로 반전되고 몸을 따라간다.
  - 벡터 S(엇박 조준): 두 탄피가 서로 다른 레인·박자로 앞으로 나가고 갈라진 조준선. 벡터 Q(기동 연사): 탄창 두 개가 올라오며 채워지고, 속도 쉐브론이 뒤로 빠지고, 박자 점 4개.
  - 풀크럼 S(약실 넘기기): 총 쪽에 6약실 실린더가 −60°→0 한 번 돌아 멈추고, 맨 위 약실이 탄종 색. 빈 탄피가 뒤로 떨어진다.
  - 텍톤 S·평타(유압 파일드라이버): 실제 사거리의 균열선 + 슬리브·피스톤·해머 헤드가 한 번 뻗는다. S는 지층 판과 바닥까지 떨어지는 돌 조각, 평타는 갈래 균열. 바닥 아래는 잘라낸다.
  - 콜로서스 평타: 건틀릿 주먹이 한 번 뻗고 압력판 3장이 차례로 멈춘다.
  - 모로우 Q(녹광 집결): 바닥 화살표가 양쪽에서 안으로 모이고 빛기둥(96px)·구조 십자가가 선다. 공용 지원 경계 원은 38% 투명도로 낮췄고, 예고는 기둥 채움 카운트다운으로 바꿨다(괄호·십자·호 삭제, 견인선·등불 유지).
  - 위 영웅들의 `B312M_PLAN` 변형(펼침·쓸기·회전)은 뺐다. 모양 자체가 한 방향으로 한 번 움직이고 감속 정지한 뒤 가라앉는다.
  - 넥서스 S·E: 명령선 점선 흐름·목적지 괄호 출렁임·배치 줄·번쩍임·이동 반짝임을 없앴다. 쉐브론은 한 방향, 육각은 끝까지 남아 서서히 사라진다.
  - 업데이트 기록·매뉴얼 B312 문구를 고쳤다.
- **도구 `a4df99c`:** 렌즈 세트 `b312d`, `browser_b312_motion_survey.py --full`(효과 인스턴스 중심을 8px 격자 대신 전체 해상도로 잼). 격자에서는 한 방향으로 움직이는 얇은 선이 격자 칸을 넘을 때 왕복처럼 잡혔다(인스턴스 궤적으로 확인). 기준·후보를 같은 `--full`로 다시 쟀다.
- **흔들림 게이트(`--every 2 --full`, 12명 48시전, 기준 공개 B311 `0ed0da2`):** 초과 0개. 텍톤 평타 0 → 0.15(한도), 텍톤 S 0.1 → 0.2, 콜로서스 평타 0 → 0.15, 벡터 Q 0 → 0.11, 트라이곤 Q 0 → 0.02. 넥서스 S 0/0, E 0/0. 표: [B312_MOTION_AUDIT](./B312_MOTION_AUDIT.md) B312d 절.
- **판정·피해:** `browser_b309_lens_compare --set b312d --damage` 180구성이 공개 B311과 같다. 트라이곤 Q 시트: 명중 틱 39, 피해 48.9, 화면 위 잘림 없음(1280·1280 왼쪽·360 저품질).
- **전후 프레임:** 1280·1280 저품질·360 저품질·656 저품질, 좌우·아군/적 시점([evidence/b312/b312d](./evidence/b312/README.md)).
- **저품질 성능:** render() 평균 기준 4.55–4.60ms, 후보 4.46–4.67ms. 헤드리스이며 기기 FPS가 아니다.
- **회귀(로컬, 기준 `0ed0da2`):**
  - exit 0: b293_regular, contact_cues, b308 dash survey, b307 combat followup, b300 quiver-current, full 프로필.
  - b299: 이전과 같은 B298→B299 업그레이드 단계(`browser_b296.upgrade` 빌드 표시 대기) 30초 타임아웃.
  - 회귀 도중 트라이곤 파편 투명도만 한 번 고쳤다. 최종 코드로 프레임·피해·성능·흔들림은 다시 찍었다.
- **원격 CI(`e6772e5`, workflow_dispatch):** 출시 준비 48834589034, 후반 12인 시각 48834593544 **성공**.
- **남은 것:**
  - 모로우 Q 공용 지원 원은 팀 의미라 남겼다(흐리게).
  - 넥서스 드론 범위 원, 앵커 말뚝 원.
  - 움직임 대기열 11–20위.
  - 소리·실제 Fold·장시간 플레이 미확인.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:** 소유자가 폰으로 B312d를 확인한다. 승인하면 B312 공개(main fast-forward, 롤백 `0ed0da2`)를 한다.

## B312c · 흔들림 수정 · 트라이곤 무지개 제거 · 트라이곤 Q 1·2안 (공개 보류) · 2026-12-11
- **소유자 폰 판정(판정만, 승인 수 반영 아님):** 모션 도우미 10명이 거의 다 너무 흔들린다. 트라이곤 무지개가 촌스럽고, Q 연출이 안 멋지다. 넥서스 Q 주황 육각은 유지한다. B312 공개는 보류한다.
- **런타임 `0dfe0eb`(FX만):**
  - 도우미 움직임은 한 방향으로 한 번만 일어나고 ease-out으로 정지한다(최소 0.1초).
  - 여운은 한 덩어리로 가라앉기만 하고, 쓸기·비행 그림은 가라앉히지 않는다.
  - 명중 펄스는 0이다.
  - 쐐기 조각·납작/넓힘·오버슈트·반복 회전을 없앴다.
  - 텍톤·콜로서스 평타는 공개 B311 그림 그대로다. 텍톤·콜로서스·풀크럼·모로우 집결의 펼침을 뺐다.
  - 트라이곤 S/E/Q는 청록·흰 결정 재질이고, 가장자리에만 얇은 보라·연금빛 굴절을 둔다.
  - 업데이트 기록·매뉴얼 B312 문구를 수정했다.
- **증거 `e8838e1`:** [B312_MOTION_AUDIT](./B312_MOTION_AUDIT.md) B312c 절, [evidence/b312/b312c](./evidence/b312/README.md).
  - 흔들림 측정은 `browser_b312_motion_survey --every 2`의 인스턴스별 vshake다.
  - 적용 10명의 시전은 모두 공개 B311 + 0.15px/프레임 이하다.
  - 초과는 도우미 밖의 트라이곤 Q 임시(0.24 대 0.08)와 넥서스 S·E(B312 1차 명령선 디자인, E 1.52 대 0.10)다.
- **트라이곤 Q 1·2안:** `tests/browser_b312c_trigon_q_sheet.py`. 실제 시전·실제 카메라로 찍었고, 명중 틱 기준 연속 프레임이다(1280·1280 왼쪽·360 저품질).
  - 1안: 결정 수렴 → 실제 명중 틱에 한 번 폭발 → 파편이 실제 링크 띠에 박힌 뒤 바닥으로 떨어진다.
  - 2안: 굴절 연쇄로 매 튕김마다 밝아지고, 실제 명중 틱에 세 링크가 번쩍 → 결정 막대가 금 가고 떨어진다.
  - 구현은 소유자 선택 후다. 현재 Q는 무지개만 뺀 임시 상태다.
- **판정·피해:** `browser_b309_lens_compare --set b312m --damage`에서 180구성이 공개 B311 `0ed0da2`와 같다. 전후 프레임은 1280·1280 저품질·360 저품질·656 저품질이다.
- **저품질 성능:** render() 평균 기준 4.62–5.11ms, 후보 4.53–4.62ms. 헤드리스이며 기기 FPS가 아니다.
- **회귀(로컬, 기준 `0ed0da2`):**
  - exit 0: b293_regular, contact_cues, b308 dash survey(피해 변화 0), b307 combat followup, b300 quiver-current, full 프로필.
  - b299: 전투 타임라인 90개 통과 뒤, 고정된 B298→B299 서비스워커 게이트에서 이전과 같은 타임아웃이 났다.
- **원격 CI(`e8838e1`):** 출시 준비 48824445916, 후반 12인 시각 48824450315 **성공**.
- **남은 것:**
  - 텍톤 평타·콜로서스 평타·모로우 Q는 다시 거의 정적이고, 벡터 Q는 페이드 판정이다. 변형만으로는 흔들림 없이 살릴 수 없어 그림을 바꿔야 한다.
  - 넥서스 S·E 흔들림.
  - 트라이곤 Q 최종 디자인.
  - 소리·실제 Fold·장시간 플레이 미확인.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:** 소유자가 트라이곤 Q 1·2안 중 하나를 고르고 B312c 흔들림을 육안으로 판정한다. 그다음 선택안 구현과 B312 공개 후보 재정리를 한다. 움직임 2차(감사 11–20위)는 흔들림 기준 승인 후 진행한다.

## B312 2차 · 소유자 육안 반영 + 움직임 상위 10명 · B312 공개 후보 · 2026-12-11
- **소유자 육안(판정만, 승인 수 반영 아님):** 칸토르·앵커·래티스 승인. 넥서스 명령선 좋음, Q 공격 빨강이 적 팀색과 겹침 → 주황·금색 `#ffb24a`. 트라이곤 Q 무지개 삼각 면 제거 → 노드 결정 첨탑·분광 파편(`b312TrigonUltLink`).
- **움직임:** 소유자 "개선한 애들 말고 전체적으로 정적이다." 70명 B/S/E/Q 연속 프레임 모양 변화 측정 → [B312_MOTION_AUDIT.md](./B312_MOTION_AUDIT.md). 적용 전 280캐스트 중 페이드 전용 16개. 공통 도우미 `b312MDraw`(펼침·쓸기·회전·비행·잔상·파쇄, `B312M_PLAN`)를 상위 10명(리퍼·시구레·스위치백·벡터·텍톤·모로우·풀크럼·콜로서스·레반트·녹스)에 적용, 상위 10명 페이드 전용 0개. 나머지는 다음 빌드 대기열(배너렛·럽처·블룸·위버·리벳·텟센…).
- **커밋:** 런타임 `9271c4f`(FX만), 증거·도구 `9f0aac6`, 공개 후보 `4d44907`(빌드 B312, 서비스워커 `breach-offline-v312-b312`, 업데이트 기록, 매뉴얼 `#b312`). 강제 push 없음. main 병합·공개는 소유자 승인 후.
- **판정·피해:** `browser_b309_lens_compare --set b312m --damage`에서 180구성이 공개 B311 `0ed0da2`와 같다. `browser_b308_dash_contact --survey` 피해 변화 0.
- **전후 프레임:** 1280, 1280 저품질, 360 저품질, 656 저품질([evidence/b312/motion](./evidence/b312/README.md)).
- **저품질 성능:** `browser_b312_motion_perf.py`(360x840 터치, reduceMotion) render() 평균 기준 5.56–5.75ms, 후보 5.68–5.82ms로 겹친다. 헤드리스이며 기기 FPS가 아니다.
- **회귀(로컬, 기준 `0ed0da2`):**
  - exit 0: `browser_b293_regular`, `browser_contact_cues`, `browser_b308_dash_contact --survey`, `browser_b307_combat_followup`, `browser_b300 --only quiver-current`, `browser_release_notes`, full 프로필.
  - `browser_b299`: 전투 타임라인 90개 통과 뒤, 고정된 B298→B299 서비스워커 업그레이드 게이트에서 이전과 같은 타임아웃(exit 1).
- **원격 CI(`4d44907`, workflow_dispatch):** 출시 준비 48772967770, 후반 12인 시각 48772971723 **성공**.
- **남은 것:** 트라이곤 Q의 공용 팀 경계선(`b270BeamEdge`, 팀 위험 표식이라 유지), 앵커 말뚝 상태 원, 넥서스 드론 범위 원, 모로우 S 모양 변화 .10(낮음), 리퍼 Q 미적용. 움직임은 헤드리스 프레임만이며 소리·실제 Fold·장시간 난전·공개 배포는 미확인.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:** 소유자 연속 프레임 육안 → 승인 시 B312 공개(main fast-forward, 롤백 `0ed0da2`). 그다음 움직임 대기열 11–20위 적용 + 배라지·세라프·업드래프트 E/Q 분리.

## B312 구현 1차 · 버튼별 FX 모양 규칙 · 2026-12-11
- **소유자 지시:** "스킬마다 이펙트가 너무 똑같다." 영웅당 색·재질만 공유하고 모양은 **S 작고 짧게 / E 방향성(선·경로·회랑) / Q 크고 시그니처(구조물·폭발)**. 칸토르·앵커·트라이곤 각 1안 + 래티스·넥서스 버튼별 분리. 넥서스는 드론 지휘가 주인공.
- **브랜치:** `breach-b312-fx-flat`. 개념 스케치 `66b162c` 위에 공개 B311(main `0ed0da2`)을 병합했다(강제 push 없음). 런타임 `43c6439`(FX만), 증거·문서 `4adc126`.
- **감사표:** [B312_SKILL_SHAPE_AUDIT.md](./B312_SKILL_SHAPE_AUDIT.md). B310–B311 6명 중 배라지·래티스 반복(높음), 세라프 중상, 업드래프트·릴레이아 중, 넥서스 부분. 이번에 래티스·넥서스를 분리했고 배라지·세라프·업드래프트·릴레이아는 다음 후보다.
- **런타임 요약:** `b312Art`/`b312Cue`(여운 `b312After`), 트라이곤 연결 `b312TrigonBand`, 래티스 `b312LatticeSE`(Q만 돔), 넥서스 `b311NexusPulse` 재작성(명령선·드론 중심 육각 펄스 공격 `#ff6a55`/의료 `#79e8a2`, 스캔 띠 1줄 보조) + `b312NexusDeploy`·`b312NexusCommand`. 세 영웅 영웅색 원은 quiet, 팀 경계 유지. 자세한 내용: [구현 1차](./B312_CONCEPT_SKETCH.md#구현-1차-1안--새-fx-규칙-소유자-육안-대기).
- **판정·피해:** `browser_b309_lens_compare --set b312 --damage`에서 128구성이 공개 B311 `e37b708`과 같다.
- **전후 프레임:** 1280, 1280 저품질, 360 저품질, 656 저품질, 좌우·아군/적 시점([evidence/b312](./evidence/b312/README.md)).
- **회귀(로컬, `4adc126`, 기준 `e37b708`):**
  - exit 0: `browser_b293_regular`, `browser_contact_cues`, `browser_b308_dash_contact --survey`(피해 변화 0), `browser_b307_combat_followup`, `browser_b300 --only quiver-current`, full 프로필.
  - `browser_b299`: 전투 타임라인 90개 통과. 앵커 FX delta(`ring:` 제거, `b312After` 추가)를 문서화해 허용했고, 기준이 공개 B311이 되어 릴레이아 delta를 양쪽에서 빼도록 고쳤다(테스트만). 뒤쪽 B298→B299 서비스워커 게이트는 이전과 같은 historical 시간 초과.
- **원격 CI(`4adc126`, workflow_dispatch):** 출시 준비 48768378213, 후반 12인 시각 48768381318 **성공**.
- **미확인:** 소유자 육안, 움직임 전체, 실제 Fold, 성능, 소리, 장시간 난전, 공개 배포. 앵커 말뚝 상태 원·넥서스 드론 범위 원은 남아 있고, 트라이곤 Q 첨탑은 높은 노드에서 화면 위로 잘릴 수 있다.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:** 소유자 육안 → 수정 또는 B312 공개 후보(빌드 표기·업데이트 기록·매뉴얼·서비스워커). 공개는 소유자 승인 후. 그다음 감사표의 배라지·세라프·업드래프트 E/Q 분리.

## B311 공개 완료 · 2026-12-11
- **소유자 승인:** 넥서스 2차(`e181e02`) 육안 승인, B311 공개 승인.
- **공개:** main을 `e2dde1f`(B310 공개 기록)에서 `e37b70837dc34abb08e4cfc5bf5fb3ebaaa59471`(B311 공개 후보 `223951e` + CI 기록)로 fast-forward했다(강제 push 없음). **롤백 기준점은 `e2dde1f`**(공개 B310 런타임 `a84a2fd`)이고, 소유자 승인 없이 되돌리지 않는다.
- **CI(main, `e37b708`, push):** 출시 준비 48766655321, compact 상태 48766654856, Pages 배포 48766653558 모두 **성공**. 후보 CI 48764319836·48764324046(`223951e`, `e37b708`과 런타임 동일, 차이는 AI_RESUME뿐)도 성공.
- **실제 공개 파일 대조**(`https://epicenterguy.github.io/mobile-battle-game/breach/`): `index.html`(meta `breach-build`=B311), `sw.js`(`BUILD='B311'`), `ui/release-notes.js`, `manual.html`이 `e37b708`의 파일과 바이트 단위로 같다.
- **미확인:** B310→B311 실제 기기 설치 갱신, 실제 Fold, 직접 청취, 성능, 장기 PvP.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:** B312(`breach-b312-fx-flat`, 공개 B311 위로 병합) — 새 FX 규칙(S 작고 짧게, E 방향성, Q 크고 시그니처)으로 칸토르·앵커·트라이곤 1안 + 래티스·넥서스 스킬별 분리.

## B312 개념 스케치 · 칸토르·앵커·트라이곤 · 2026-12-11
- **브랜치:** `breach-b312-fx-flat`(B311 공개 후보 `223951e`에서 분기). 테스트 도구·문서·증거만 있고 **런타임 변경은 없다.**
- **시안:** [B312_CONCEPT_SKETCH.md](./B312_CONCEPT_SKETCH.md), 시트는 [evidence/b312/concept](./evidence/b312/README.md)(1280, 360 저품질).
  - 권장: 칸토르 1안(오선 음파), 앵커 1안(사슬 견인), 트라이곤 1안(프리즘 분광).
- **다음:** 소유자가 안을 고르면 B311 공개 뒤 같은 순서로 구현한다. 승인 수 변화 없음.

## B311 구현 2차 · 넥서스 보강 · 2026-12-11
- **소유자 육안(1차 `9968cef`):** 래티스·릴레이아 S/E/Q **승인**. 넥서스는 면을 빼면서 너무 밋밋해졌다(1280에서 드론 범위 원·금색 괄호·얇은 점선만 보임).
  - 이 승인은 B311 연출(래티스·릴레이아 1안)에 대한 소유자 육안 판정이다. 후반 종합·상체·정규 2차 승인 수와는 별개이고, 그 수는 바꾸지 않았다.
- **넥서스 변경(FX만):**
  - 굵은 스캔 띠가 여러 줄(Q 4, 일반 3, 저품질 2) 바닥 현까지 쓸어내린다.
  - 현 끝 팀색 기둥을 34 px로 키웠다.
  - 드론 발사 섬광과 조준 잠금 번쩍임을 추가했고, Q 명령선을 굵게 했다.
  - Q 여운 `b311NexusAfter`(0.6초)는 바닥 띠, 가라앉는 기둥, 모서리 파편으로 그린다.
    - 본 파동 수명 75% 지점에서 시작한다.
    - 공용 수명 페이드에 지워지지 않도록 자기 투명도를 쓴다.
  - 삼각 면·삼각선은 쓰지 않는다(패럴랙스와 구분).
  - 자세한 내용: [구현 2차](./B311_CONCEPT_SKETCH.md#구현-2차-넥서스-보강-소유자-육안-반영).
- **판정·피해:** 106구성이 `a84a2fd`와 같다.
- **전후 프레임:** 1280, 1280 저품질, 360 저품질, 656 저품질을 다시 그렸다([evidence/b311/fx-flat](./evidence/b311/fx-flat/)).
- **회귀(로컬, 최종 코드):**
  - exit 0: `browser_b293_regular`, `browser_contact_cues --reference a84a2fd`, `browser_b308_dash_contact --survey --reference a84a2fd`, `browser_b307_combat_followup` 1280, `browser_b300 --only quiver-current`.
  - `browser_b299 --reference a84a2fd`: 전투 타임라인 90개 통과. 뒤쪽 B298→B299 서비스워커 게이트는 1차와 같이 historical 시간 초과다.
  - full 프로필 통과.
- **원격 CI(workflow_dispatch):**
  - 넥서스 2차 `e181e02`: 출시 준비 48764008477, 후반 12인 시각 48764012503 **성공**.
  - 공개 후보 `223951e`: 출시 준비 48764319836, 후반 12인 시각 48764324046 **성공**.
- **B311 공개 후보 `223951e`:** 빌드 표기 B311, 서비스워커 `breach-offline-v311-b311`, 업데이트 기록 B311, 매뉴얼 `#b311`. 런타임은 빌드 표기 외에 그대로다.
  - full 프로필 통과(`browser_release_notes` 포함).
  - main 병합·공개는 소유자 승인 후에만 한다. 롤백 기준은 공개 B310 `a84a2fd`이다.
- **다음:** 소유자의 넥서스 2차 육안 → 승인 시 main 병합과 Pages 공개, 실제 배포 파일 확인. 그다음 B312 개념 스케치(`breach-b312-fx-flat`) 선택.
- **미확인:** 넥서스 2차 소유자 육안, 실제 Fold, 성능, 소리, 장시간 난전, 공개 배포.


## B311 구현 1차 · 래티스·릴레이아·넥서스 1안 · 2026-12-11
- **소유자 선택:** 래티스 1안(격자 빔 벽), 릴레이아 1안(중계 리본), 넥서스 1안(명령 경로).
  - 넥서스 Q는 수정점을 반영했다: 원뿔 면을 아주 연하고 짧게 줄이고, 스캔선·조준 괄호·드론으로 차별화했다(패럴랙스 삼각 측거와 겹침 방지).
- **브랜치:** `breach-b311-fx-flat`(main `e2dde1f` 공개 B310에서 분기). 런타임은 FX만 바꿨다.
  - main 병합·공개는 소유자 승인 후에만 한다.
  - 롤백 기준은 공개 B310 `a84a2fd`이다.
- **런타임:**
  - 세 영웅의 원형 파동을 조용한 파동으로 바꿨다(영웅색 고리 없음, 팀 경계 유지).
  - `b311Cue`가 지연 여운 큐를 붙인다. 기존 큐 이름과 수명은 유지했다.
  - 래티스: S/E 원형/Q 격자 빔 벽·빔 지붕·빛 우리·타일 파편, E 회랑 가로대 판과 각진 마개, Q 예고, 격자점 상태.
  - 릴레이아: S/E/Q 중계 리본·바닥 꼬리·감김·채찍·꽃잎, Q 예고, 연결 도약장.
  - 넥서스: Q·배치·의료 주기·회수 파동을 스캔선·현 기둥·조준 괄호·십자·명령선으로 바꿨다. 드론 장 팀 경계는 그대로다.
  - 자세한 내용: [B311 구현 1차](./B311_CONCEPT_SKETCH.md#구현-1차-래티스릴레이아넥서스-1안-소유자-육안-대기).
- **판정·피해:** `browser_b309_lens_compare --damage --set b311`에서 106구성이 `a84a2fd`와 같다.
- **증거:** [evidence/b311](./evidence/b311/README.md#구현-1차-래티스릴레이아넥서스-1안-소유자-육안-대기).
  - 1280, 1280 저품질, 360 저품질, 656 저품질.
  - 좌우, 아군/적 시점 전후 프레임.
- **회귀(로컬):**
  - full 프로필 통과.
  - 대상 회귀 exit 0:
    - `browser_b293_regular`
    - `browser_contact_cues --reference a84a2fd`
    - `browser_b308_dash_contact --survey --reference a84a2fd`(피해 변화 0, 4겹 이상 경계 0)
    - `browser_b307_combat_followup` 1280
    - `browser_b300 --only quiver-current`
  - `browser_b299 --reference a84a2fd`:
    - 전투 타임라인 90개가 같다.
    - 효과 집합 차이는 릴레이아의 의도된 FX 차이(`ring:` 제거, `b311RelayAfter` 추가)뿐이다. 테스트에 이 차이를 문서화해 허용했다.
    - 뒤쪽 B298→B299 서비스워커 갱신 게이트는 B299 빌드를 기대하는 historical 모드라 시간 초과로 끝난다. 보관용으로 두고 고치지 않았다.
- **원격 CI(`3754e95`, workflow_dispatch):** 출시 준비 48759275641, 후반 12인 시각 48759279553 **성공**.
- **미확인:** 소유자 육안, 실제 Fold, 성능, 소리, 장시간 난전, 공개 배포.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:**
  1. 소유자 육안.
  2. 승인 시 B311 공개 후보(빌드 표기, 업데이트 기록, 매뉴얼, 서비스워커)를 만든다.
  3. 그다음 B309_FX_FLATNESS_RANKING 7위 이후 개념 스케치.

## B311 개념 스케치 · 래티스·릴레이아·넥서스 · 2026-12-11
- **브랜치:** `breach-b311-fx-flat`, main `e2dde1f`(공개 B310 + 공개 기록)에서 분기했다.
  - **런타임 변경 없음.** 도구, 스케치, 문서, 증거만 바꿨다.
  - main 병합·공개는 소유자 승인 후에만 한다.
- **시안:** [B311_CONCEPT_SKETCH.md](./B311_CONCEPT_SKETCH.md). 시트는 `evidence/b311/concept/`, 1280과 360 저품질 두 가지다.
  - 래티스: 1안 격자 빔 벽(권장), 2안 격자 그물.
  - 릴레이아: 1안 중계 리본(권장), 2안 중계 탑.
  - 넥서스: 1안 명령 경로(권장), 2안 드론 편대.
- **도구:** `tests/browser_b311_concept_sheet.py`와 `tests/b311_concept_sketches.js`.
  - 선행 시전(격자점, 연결, 드론 배치)을 실제로 한다.
  - 실제 범위와 큐(`b77bGrid`, `b242NexusCommand`)를 기록한다.
  - 상태 스냅샷(격자점, 연결점, 드론 위치·반경·목적지·경로)을 그 위에 그린다.
- **미확인:** 움직임(정지 프레임만), 양 팀 시점, 좌우 반전, 실제 Fold, 성능.
- **승인 수 변화 없음.**
- **다음:** 소유자가 안을 고르면 B311 구현을 B310 순서대로 진행한다. 판정·피해 기준선은 `a84a2fd`다.

## B310 공개 완료 · 2026-12-11
- **소유자 승인:** 업드래프트 정리(`90e9862`) 육안 승인. B310 공개 승인.
- **공개:** main을 `d988103`(B309 기록)에서 `a84a2fdbe8af6fb8127768649852d96cdfed8f00`(B310)로 fast-forward했다(강제 push 없음). **롤백 기준점은 `d988103`**(공개 B309)이고, 소유자 승인 없이 되돌리지 않는다.
- **CI(main, `a84a2fd`):** 모두 성공.
  - 출시 준비 48753186105
  - compact 상태 48753186216
  - 퀴버 현재 회귀 48753186064
  - Pages 배포 48753183684
  - 후보 CI 48725068884·48725065675(`a02b81e`)도 성공이다.
- **실제 공개 파일 대조**(`https://epicenterguy.github.io/mobile-battle-game/breach/`): 아래 네 파일이 `a84a2fd`의 파일과 바이트 단위로 같다.
  - `index.html`(meta `breach-build`=B310)
  - `sw.js`(`BUILD='B310'`, `CACHE='breach-offline-v310-b310'`)
  - `ui/release-notes.js`
  - `manual.html`(`#b310` 절)
- **미확인:** B309→B310 실제 기기 설치 갱신, 실제 Fold, 직접 청취, 성능, 장기 PvP.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **보류:** `browser_b300`의 남은 historical 모드(퀴버 E round tally)는 소유자 지시에 따라 보관용으로 두고 고치지 않는다.
- **다음(B311, 브랜치 `breach-b311-fx-flat`):** B309_FX_FLATNESS_RANKING 4–6위인 래티스·릴레이아·넥서스의 1·2안 개념 스케치를 만든다(런타임 변경 없음). 구현은 소유자가 안을 고른 뒤 한다.

## B310 공개 후보 · 업드래프트 정리 · b300 원인 · 2026-12-11
- **소유자 육안(1차):**
  - 배라지 S/E/Q, 세라프 S/E/Q **승인**.
  - 업드래프트는 1280 Q에서 겹친 벽·리본·잔해가 캐릭터와 숫자를 가린다는 지적이 있었다. `90e9862`에서 정리했다:
    - 상승장 벽은 현 끝마다 얇은 기둥 하나씩만 남겼다.
    - 안쪽은 벽에 붙은 리본 최대 2개만 남겼다.
    - 적중 큐는 벽 없이 흙먼지와 끝 꺾쇠만 그린다.
  - 자세한 내용: [구현 2차](./B310_CONCEPT_SKETCH.md#구현-2차-업드래프트-정리-90e9862-소유자-육안-반영).
- **B310 공개 후보(`a02b81e`):**
  - 빌드 표기 B310, 서비스워커 `breach-offline-v310-b310`, 업데이트 기록 B310, 매뉴얼 `#b310`.
  - 런타임은 `90e9862` + 빌드 표기다. **main 병합·공개는 소유자 승인 후**다. 롤백 기준점은 `d988103`(공개 B309).
- **판정·피해:** `--damage --set b310`에서 80구성이 `d988103`과 같다(`90e9862`).
- **증거:** [evidence/b310](./evidence/b310/README.md). `90e9862`로 다시 렌더했고, 1280·1280 저품질·360·656 저품질을 좌우와 아군/적 시점으로 전후 비교했다.
- **회귀(로컬, `90e9862`):**
  - full 프로필 통과.
  - 대상 회귀 exit 0: `browser_b293_regular`, `browser_contact_cues --reference d988103`, `browser_b308_dash_contact --survey --reference d988103`(피해 변화 0), `browser_b307_combat_followup` 1280.
  - `browser_b300 --only quiver-current` 통과.
  - `a02b81e`(공개 후보) full 프로필 통과(업데이트 기록·브라우저 회귀 포함).
- **`browser_b300` 원인:**
  - 이 도구는 B299→B300 공개 시점 게이트다(B300 캐시·업데이트 이력 비교). 지금 유지되는 부분은 `--only quiver-current`뿐이고, CI도 그것만 돌린다.
  - 전체 실행은 두 곳에서 낡은 가정으로 멈춘다.
    1. 녹스 Q는 B307부터 `b307NoxUltWarn` 큐로 예고한다. 그래서 b134 `ult` FX가 없어 TypeError가 났다. 테스트를 현재 계약(첫 타격 반경·각도와 연결된 예고)으로 고쳤다(`0c1d7f4`, 테스트만).
    2. 퀴버 E "round tally"(구형 b134 e 큐) 검사도 낡았다. 퀴버 재작업 뒤 정밀·궁극은 실제 발사 큐만 낸다. 고치지 않았다.
  - 남은 historical 모드를 현재 계약으로 옮길지, 보관용으로 둘지는 소유자 결정 사항이다.
- **원격 CI:**
  - `90e9862`: 출시 준비 48724179809, 후반 12인 시각 48724177294 **성공**.
  - `a02b81e`(공개 후보): 출시 준비 48725068884, 후반 12인 시각 48725065675 **성공**.
- **미확인:** 업드래프트 정리 소유자 육안, 실기기 Fold, 성능, 소리, 공개 배포.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:**
  1. 소유자 업드래프트 육안 → B310 공개 승인 시 main fast-forward·Pages·공개 파일 대조.
  2. B309_FX_FLATNESS_RANKING 4–6위 개념 스케치(래티스 33=런타임 32, 릴레이아 30=29, 넥서스 21=20). `browser_b310_concept_sheet.py`와 `b310_concept_sketches.js`를 확장한다. 이번 세션은 시간 때문에 미착수.

## B310 구현 1차 · 배라지·세라프·업드래프트 1안 · 2026-12-11
- **브랜치:** `breach-b310-fx-flat`(main `d988103`에서 분기). 런타임 `bb492a8`, 증거·문서 이후 커밋. **main 병합·공개는 소유자 승인 후.**
- **런타임(FX만):**
  - 배라지 "착탄 말뚝과 낙하 포탄"(`22a6af6`).
  - 세라프 "빛기둥과 깃털 칼"(`2d66c8e`).
  - 업드래프트 "상승 기류 기둥"(`bb492a8`).
  - 공용 고리, 예고 원과 공용 표적 눈금은 해당 영웅만 걷어냈다. 팀 경계는 한 줄로 유지했다.
  - 자세한 내용: [B310_CONCEPT_SKETCH 구현 1차](./B310_CONCEPT_SKETCH.md#구현-1차-브랜치-breach-b310-fx-flat-소유자-육안-대기).
- **판정·피해:** `browser_b309_lens_compare --damage --set b310`에서 80구성이 기준선 `d988103`과 같다. B309 60구성에 배라지·세라프·업드래프트를 더했다.
- **원 회전량(+1 아군 시점 최대, 1280 / 저품질):**

  | 영웅 | S | E | Q |
  |---|---|---|---|
  | 배라지 | 26.5→17.8 | 23.2→12.9 | 44.6→23.4 |
  | 세라프 | 17→11 | 17→14 | 21.8→16.7 |
  | 업드래프트 | 23.0→13.3 | 32.1→15.6 | 39.7→22.0 |

  저품질도 비슷하게 줄었다. 팀 경계와 캐릭터 몸체 원호가 포함된 값이다.
- **증거:** [evidence/b310](./evidence/b310/README.md#구현-1차-배라지-1안--세라프-1안--업드래프트-1안-소유자-육안-대기). 1280, 1280 저품질, 360·656 저품질 화면을 좌우와 아군/적 시점으로 전후 비교했다.
- **회귀(로컬 Chromium, `bb492a8`):**
  - full 프로필 통과.
  - 대상 회귀 exit 0: `browser_b293_regular`(배라지 Q 착탄 4회), `browser_contact_cues --reference d988103`, `browser_b308_dash_contact --survey --reference d988103`(피해 변화 0), `browser_b307_combat_followup` 1280.
  - `browser_b300`(`--reference`)은 바크/녹스 Q 경계 검사에서 `b134DrawFX(undefined)` TypeError로 실패한다. 공개 B309 `d988103` 자체에서도 똑같이 실패하므로 **기존 결함**이다(B310과 무관, 미수정). CI에는 `quiver-current`만 걸려 있다.
- **원격 CI(`bb492a8`, 수동):** 출시 준비 48721232981 성공, 후반 12인 시각 48721230127 성공.
- **미확인:**
  - 세 영웅 소유자 육안.
  - 1280 일반에서 업드래프트 벽이 복잡하지 않은지.
  - 실기기 Fold, 성능(입자·폴리곤 수), 소리.
  - 배라지 변질 2 중탄 착탄(`b293GrenadeContact`)과 업드래프트 S 변질 2 원뿔은 범위 밖이라 그대로다.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:**
  1. 소유자 육안.
  2. 승인 시 B310 공개 후보(버전·업데이트 기록·매뉴얼·서비스워커).
  3. `browser_b300` 바크/녹스 Q 검사 결함을 원인부터 조사한다.

## B309 공개 완료 · 2026-12-11
- **소유자 승인:** 포포 원호 제거, 꽃잎 맡김(360에서는 작지만 상태창 장수로 보완, 잠정 수치 유지), 아르카눔 E/Q 룬 결정, 케른 Q 예고 육안 승인. B309 공개 승인.
- **공개:** main을 `9af86e7`(B308 기록)에서 `9382fb24a3c88b373db65fcd759269a4065fcf42`(B309)로 fast-forward(강제 push 없음, 36커밋). **롤백 기준점은 `9af86e7`**(B308 런타임 `8ba6859`). 소유자 승인 없이 되돌리지 않는다.
- **CI(main, `9382fb2`):** 출시 준비 48719593031 성공, compact 상태 48719592986 성공, Pages 배포 48719588837 성공. 후보 CI 48718471743·48718474847(`31ff1b3`) 성공.
- **실제 공개 파일 대조**(`https://epicenterguy.github.io/mobile-battle-game/breach/`): `index.html`(meta `breach-build`=B309)·`sw.js`(`BUILD='B309'`, `CACHE='breach-offline-v309-b309'`)·`ui/release-notes.js`·`manual.html`(B309 절)이 `9382fb2`의 파일과 바이트 단위로 같다.
- **미확인:** B308→B309 실제 기기 설치 갱신, 실제 Fold, 직접 청취, 장기 PvP, 꽃잎 맡김 실전 밸런스. 승인 수 변화 없음(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **다음(B310, 브랜치 `breach-b310-fx-flat`):** 배라지 1안(착탄 말뚝과 낙하 포탄) → 세라프 1안(빛기둥과 깃털 칼) → 업드래프트 1안(상승 기류 기둥). main 병합·공개는 소유자 승인 후.

## B309 구현 5단계 · 포포 원호 제거·꽃잎 맡김 · 아르카눔 룬 결정 · 케른 Q 예고 · B309 공개 후보 · B310 개념 스케치 · 2026-12-11
- **소유자 육안(4단계):** 포포 Q, 라이멘 E **승인**. 포포 E 별 파열·꽃잎 승인, 단 피해 E·환수 E의 큰 살구색 원호 제거 요청 → 반영.
- **런타임(`20f75a0`):**
  - 포포 피해 E·환수 E: 공용 `slash()` 휘두름 원을 건너뜀(`b309PopoQuietSwing`). 팀 경계 유지. Q·환수 S는 그대로.
  - 포포 E 변질 2 "꽃잎 맡김"(의도된 규칙 변경, 잠정값): 이전 회복 +6 대신, 회복한 아군 중 가장 위급한 1명에게 꽃잎 3장·2.5초, 받는 피해 회당 −4 최대 3회. 양 팀 표시, 상태 목록, 봇 사용, 설명·매뉴얼.
  - 아르카눔 E: 룬 얼음 결정(바닥 현 끝까지)과 둔화 대상 발밑 서리. Q 두 룬 마무리: 교차 불꽃 + 룬 얼음 기둥. 공용 고리 끔.
  - 케른 Q 예고: 팀 경계 한 줄 + 바닥 예비 균열·단층 눈금(`b309CairnWarn`).
  - 자세한 내용: [감사 5단계](./B309_RING_FX_AUDIT.md#구현-5단계-포포-원호-제거꽃잎-맡김e-변질-2--아르카눔-룬-결정-eq--케른-q-예고-정리-후보-소유자-육안-대기).
- **판정·피해:** `browser_b309_lens_compare --damage --set stage5` 60구성이 기준선 `2e9110f`와 같다. 꽃잎 맡김은 `browser_b309_petal_levels.py`로 따로 기록(같은 레벨 L1/5/10 3연타 49.25→37.25, 이전 변질 2는 회복 +7.72).
- **증거:** [evidence/b309/stage5](./evidence/b309/README.md#구현-5단계). 전 = `1bf552b`.
- **B309 공개 후보:** 빌드 표기 B309, 서비스워커 `breach-offline-v309-b309`, 업데이트 기록 B309, 매뉴얼 B309 절(후보 표기 제거). **main 병합·공개는 소유자 승인 후.**
- **B310 첫 묶음 개념 스케치(런타임 아님):** 배라지·세라프·업드래프트 각 1·2안, [B310_CONCEPT_SKETCH.md](./B310_CONCEPT_SKETCH.md), 시트 `evidence/b310/concept/`.
- **회귀(로컬 Chromium, 최종 런타임 `31ff1b3`):** syntax·full 프로필 통과(브라우저 회귀·업데이트 기록 포함). 대상 회귀 exit 0: `browser_b307_combat_followup` 1280·360(PARALLAX_TRACK 포함), `browser_b308_dash_contact --survey --reference 2e9110f`(피해 변화 0, 경계 변화는 기존 의도분 케른 E·루베르 E뿐), `browser_contact_cues --reference`, `browser_b307_transitions`, `browser_last12_arm_review --shigure-chain`, `browser_b306_followup --reference 1bf552b`(케른 Q 단계별 예고 1개, 새 훅 반영). 기존 실패 3건(`b300`·`glyph_review`·`b299`)은 다시 돌리지 않았다.
- **원격 CI(`31ff1b3`, 수동 실행):** 후반 12인 시각 48718471743, 출시 준비 48718474847 둘 다 **성공**(이후 커밋은 증거·문서·`.gitignore`만).
- **미확인:** 포포 원호·꽃잎 맡김·아르카눔·케른 예고 소유자 육안, 꽃잎 실전 밸런스·봇 장기전, 실기기 Fold, 소리.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:**
  1. 소유자 육안: 포포 E 원호 제거, 꽃잎 맡김, 아르카눔 E/Q, 케른 Q 예고.
  2. 소유자 승인 시 B309 main 병합·공개(Pages 확인, 롤백 `9af86e7`).
  3. B310: 소유자가 고른 안으로 배라지 → 세라프 → 업드래프트 구현.


## B309 구현 4단계 · 506f399 검증 · 포포 별빛 꽃잎 · 라이멘 발판 판재 · 70명 밋밋함 순위 · 2026-12-11
- **506f399(패럴랙스 삼각 면 축소) 검증:**
  - 로컬: full 프로필 통과. `browser_b309_parallax_compare`는 1280·360·656·1280 저품질 모두 exit 0, CHANGED 0.
  - `browser_b307_combat_followup` 1280·360(PARALLAX_TRACK 포함), `browser_b308_parallax_audit`: exit 0.
  - `browser_b308_parallax_damage`: 출력이 기준선과 똑같다.
  - 원격 CI(`506f399`): 후반 12인 시각 48712937767, 출시 준비 48712940406 둘 다 **성공**.
- **소유자 육안(3단계):** 패럴랙스 전체(면 축소 포함), 루베르 S 응혈 결정, 케른 S/E/Q, 바리온, 아스트레아 **승인**. 삼각 사격은 관측 조건 자동 유지(선택 슬롯화 안 함).
- **런타임(`index.html`, FX만):**
  - 포포 E/Q 별빛 꽃잎:
    - 피해 E와 환수 E는 별똥별 파열과 바닥 꽃잎으로 바꿨다. 수평 머리와 바닥 꽃잎이 실제 사거리를 읽게 한다.
    - 치유는 몸에서 꽃잎과 반짝임이 떠오른다(팀 표식 유지).
    - Q 변신과 환수 마무리는 실제 반경 별비와 발도장이다. `ring()` 공용 고리 4개를 껐다.
  - 라이멘 E 발판 판재:
    - `pulseAt` quiet로 바꿨다. `b293DeckPulse` 큐와 `art.linked`는 유지하고 `b309LimenDeck`이 먼저 그린다.
    - 판재가 바닥을 따라 실제 반경까지 켜지고 괄호가 선다. 연결 시 금색 두 줄이다.
  - 자세한 내용: [감사 4단계](./B309_RING_FX_AUDIT.md#구현-4단계-포포-별빛-꽃잎-eq--라이멘-발판-판재-e-후보-소유자-육안-대기). 포포 E 변형 후보 2개를 제안했다(구현 안 함).
- **70명 밋밋함 순위:** [B309_FX_FLATNESS_RANKING.md](./B309_FX_FLATNESS_RANKING.md), 도구 `browser_b309_flatness_survey.py`(360 저품질, 공용 원 호출·FX 층 원 회전량·고유 스타일 수).
  - B310 후보 상위 10명: 배라지, 세라프, 업드래프트, 래티스, 릴레이아, 넥서스, 칸토르, 앵커, 트라이곤, 그레이븐. 각각 1·2안을 적었다.
  - 이 순위는 진단 숫자이지 승인이 아니다.
- **판정·피해:** `browser_b309_lens_compare --damage --set stage4` 52구성이 기준선 `2e9110f`와 같다.
- **증거:** [evidence/b309/stage4, flatness](./evidence/b309/README.md#구현-4단계). 전 = `506f399`.
- **회귀(로컬 Chromium, `91ff9ba` 런타임):** syntax·full 프로필 통과. 대상 회귀 exit 0: `browser_b307_combat_followup` 1280·360(`b293DeckPulse` 연결 확인 포함), `browser_b308_dash_contact --survey --reference`(피해 변화 0, 경계 변화는 3단계와 같은 케른 E·루베르 E뿐), `browser_contact_cues --reference`, `browser_b307_transitions`, `browser_last12_arm_review --shigure-chain`, `browser_b309_parallax_compare` 360. 기존 실패 3건(`b300`·`glyph_review`·`b299`)은 다시 돌리지 않았다.
- **원격 CI:** `91ff9ba` 수동 실행: 후반 12인 시각 48714686860, 출시 준비 48714689312 둘 다 **성공**(이후 커밋은 문서만).
- **미확인:** 포포·라이멘 소유자 육안, 실기기 Fold, 소리·타격감.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70. 육안 승인은 B309 FX 항목 승인이고, 등급 승인 수와는 별개다.
- **다음:**
  1. 소유자 육안: 포포 E/Q, 라이멘 E.
  2. 아르카눔 E/Q(룬 결정 1안), 케른 Q 예고 원형 정리.
  3. 포포 E 변형 후보 선택(선택 시 구현).
  4. B310 후보 선택(밋밋함 순위 상위 10명).
  - main 병합·공개는 소유자 승인 후에만 한다.

- **B309 3단계 후속(패럴랙스 삼각 면 축소):** 삼각 사격·교차 2단계의 반투명 삼각형 면이 360에서 화면을 덮는다는 지적에 따라 면 불투명도를 .18/.3→.05/.07(저품질 .035)로, 지속을 전체→처음 20%로 줄이고 꼭짓점 섬광(십자·확대 마름모)을 키웠다. 렌즈 표지·사선은 적 시점에서 그대로다. 판정·피해 불변(FX만). syntax 프로필만 통과했고 full 회귀·CI는 다음 세션이다. 전후 360 프레임: [parallax/stage3b](./evidence/b309/parallax/stage3b/prx3-qtri-360-low.jpg). 승인 수 변화 없음.

## B309 구현 3단계 · 루베르 S 재작업 · 케른 지층 균열 · 패럴랙스 측거 레일 + Q 삼각 사격 · 2026-12-11
- **소유자 피드백(2단계):** 바리온 기본·S, 루베르 E, 아스트레아 S·E 승인. 루베르 S는 360에서 꽃·바람개비처럼 보인다는 지적이 있었다.
- **소유자 선택:**
  - 패럴랙스 연출은 1안 "측거 레일", Q 변형은 "삼각 사격"(분광탄 제외).
  - 이어서 감사 순서대로 케른 → 포포 → 라이멘·아르카눔. 이번 세션은 케른까지 했고 포포·라이멘·아르카눔은 다음 세션이다.
- **런타임(`index.html`):**
  - `fd3fc2f`: 루베르, 케른, 패럴랙스, 삼각 사격, 봇, 설명.
  - `97d2a3e`: 케른 먼지·섬광을 원 대신 다각형으로.
  - 루베르 S(`b309BloodCrystal`): 방사 날을 없앴다. 중심에서 비껴 솟는 각진 결정 덩어리 6개(저품질 3개)가 깨지고, 파편은 유지했다.
  - 케른(지층 균열, FX만): 실제 발판 바닥선을 따라 균열과 암판이 생긴다.
    - S: 말뚝 타격과 균열. 공용 고리를 껐다.
    - E: 안쪽 75 미만은 균열, 바깥 띠는 암판 단층이다. 팀 경계를 새로 붙였다.
    - Q: 충격 순간 균열 전선이 안쪽에서 바깥으로 진행한다. Q 예고는 그대로다.
    - 자세한 내용: [감사 3단계](./B309_RING_FX_AUDIT.md#구현-3단계-루베르-s-재작업--케른-지층-균열-seq-후보-소유자-육안-대기).
  - 패럴랙스 측거 레일(FX만): 모든 탄에 수렴 이중 레일이 붙고 450 이후 금색이다.
    - E 3종 비행 실루엣(눈금, 탄두와 충격선, 잔상), 명중 렌즈 파편.
    - 교차 삼각형(2단계는 면 채움과 렌즈 닫힘).
    - Q 관통 레일 0.5초, 피격마다 파편, 시전자 미세 흔들림.
    - 관측 표지와 점선 사선을 양 팀에 표시한다.
  - Q 삼각 사격(의도된 규칙 변경):
    - Q 변형 슬롯이 없어서(변질은 S·E만, Q는 초월뿐) 관측이 살아 있을 때 Q가 갈리는 분기로 넣었다. 저장·빌드 형식은 바꾸지 않았다.
    - 총 계수 62+6n을 총구와 렌즈 표지 두 발로 나눈다. 추가 피해는 9+9, 초월 폭발은 총구 탄에만 붙는다.
    - 한 사선이 엄폐에 막히면 절반만 맞는다. 관측을 소비한다.
    - 봇 `b309PrxBotQ`: 표지 사선이 열렸을 때 쓰고, 막혔으면 아낀다(표적 25% 미만이면 예외).
    - Q 설명, 매뉴얼 B309 절(개발 후보 표기), 궁극기 정체성을 갱신했다.
    - 자세한 내용: [패럴랙스 감사 구현 3단계](./B309_PARALLAX_FX_AUDIT.md).
  - 2단계 별 잔상의 `undefined` 채우기를 `transparent`로 고쳤다. 직전 채우기 색이 새던 문제다.
- **판정·피해:**
  - `browser_b309_lens_compare --damage --set stage3`: 36구성(바리온·글리프·루베르·아스트레아 24 + 케른 12)이 기준선 `2e9110f`와 같다.
  - `browser_b309_parallax_compare`: 감사 6시전과 교차 1·2단계가 전후 같다(1280·360·656·1280 저품질, 좌우).
    - 삼각 사격(의도): 같은 장면 기존 단발 233.2 → 217.1(116.6 + 100.5). 차이는 기존 머리 정밀 규칙 때문이다. 기본 계수 합은 68로 같다.
    - 표지 사선 엄폐 시 116.6.
  - `browser_b308_parallax_damage`(L1/5/10 교차·장거리): 출력이 기준선과 똑같다.
  - `browser_b308_dash_contact --survey --reference`: 피해 변화 0. 경계 추가는 의도한 케른 E·루베르 E 0→1뿐이다.
- **증거:**
  - [evidence/b309/stage3, parallax/stage3](./evidence/b309/README.md#구현-3단계). 전 = `08cce01`(2단계)이다.
  - 원 회전량: 케른 E 14→11. 케른 S·Q 최대값은 같다. 최대값이 시전 직후·예고 프레임에서 정해지기 때문이고, S t12 프레임은 5.3→4.3바퀴다.
- **회귀(로컬 Chromium):** syntax·full 프로필 통과.
  - 통과한 대상 회귀(exit 0): `browser_b308_dash_contact --survey --reference`, `browser_contact_cues --reference`, `browser_b307_transitions`, `browser_last12_arm_review --shigure-chain`, `browser_b307_combat_followup` 1280·360(PARALLAX_TRACK 포함), `browser_b308_parallax_audit`(1280 +1), `browser_b308_parallax_damage`.
  - `browser_b291.py`의 케른 Q 확인은 새 FX 이름(`b309CairnQuake`)도 받도록 고쳤다. 이 스크립트는 B289/B290 참조가 필요해서 이번에 돌리지 않았다.
  - 기존 실패 3건(`b300`·`glyph_review`·`b299`)은 1단계 기록과 같고, 다시 돌리지 않았다.
- **원격 CI:** `3ee2371`(런타임 최종 `97d2a3e` 포함) 수동 실행: 후반 12인 시각 48686295404·출시 준비 48686298368 둘 다 **성공**(이후 커밋은 문서만).
- **미확인:** 소유자 육안, 실기기 Fold, 소리·타격감, 삼각 사격 실전 밸런스와 봇 장기전.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70.
- **다음:**
  1. 소유자 육안: 루베르 S, 케른 S/E/Q, 패럴랙스 레일과 삼각 사격.
  2. 포포 E/Q(별빛 꽃잎) → 라이멘 E(발판 판재) → 아르카눔 E/Q(룬 결정), 각 1안.
  3. 케른 Q 예고 원형 정리 후보.
  - main 병합·공개는 소유자 승인 후에만 한다.

## B309 구현 2단계 · 바리온 피드백 · 루베르 혈정 · 아스트레아 별자리 · 패럴랙스 감사 · 2026-12-11
- **소유자 피드백:**
  - 바리온 Q·E와 글리프 E·Q는 육안 승인됐다.
  - 바리온 기본·S는 360 저품질에서 가는 선 하나로 보여 약하다는 지적이 있었다. 판정 원뿔은 그대로 두고 연출만 키운다.
- **런타임(`index.html`, FX만, `0652909`):**
  - 바리온 기본·S(`b309GravityLens`):
    - 당김선을 7개(저품질 5)로 늘리고 굵기를 키웠다. 어두운 밑선을 깔고 잔상 2겹을 더했다.
    - 건틀릿에서 압축 플래시가 터진다(흰 마름모와 안쪽 눈금).
    - 명중 순간에는 새 `b309BaryonHit`이 안으로 무너지는 파편과 섬광을 그린다(바크 2형은 기존 그대로).
  - 루베르(혈정 결정·흡혈 줄기):
    - S는 공용 고리를 껐다. `b309BloodCrystal`이 고르지 않은 각기둥 결정을 세우고, 결정이 깨지며 파편과 핏방울이 튄다.
    - E는 `b309BloodDrain` 소용돌이와 적별 `b309BloodStreams` 줄기(최대 4)로 그린다. 줄기는 표적에서 손으로 흐르고 손에 회복 마름모가 맺힌다.
    - E에 팀 경계(`b88ContactCue`)를 새로 붙였다. 전에는 피해 범위 경계가 없었다.
  - 아스트레아(별자리선):
    - S는 공용 고리를 껐다. `b309StarSet`은 별이 내려앉으며 광선과 반짝임을 낸다.
    - E 예고는 `b309StarWarn`이다. 얇은 팀 경계선 한 겹에 안으로 모이는 광선을 더했다.
    - E 붕괴는 `b309StarCollapse`(광선 수렴, 8각 섬광, 파편)다. 별이 2개면 `b309StarLink`가 예고와 붕괴를 별자리선으로 잇는다.
    - 배치된 별은 `b309StarCores`(회전 5각 별, 둘 사이 점선)로 그린다.
  - 공용-1: 새 아트를 받은 루베르 S·E 무별, 아스트레아 S·E 붕괴만 `ring()`을 껐다. 팀 경계는 유지했다.
- **원 회전량(1280 / 360 저품질):**

  | 시전 | 1280 | 360 저품질 |
  |---|---|---|
  | 바리온 B | 10.9→6.6 | 10.2→5.9 |
  | 바리온 S | 16→9.4 | 14.3→7.7 |
  | 루베르 S | 13→10 | 11.5→8.5 |
  | 루베르 E | 11→12 | 10.2→10.5 (팀 경계 추가분) |
  | 아스트레아 S | 17.2→12.2 | 15.7→10.7 |
  | 아스트레아 E | 26.2→18.2 | 24.7→16.7 |

  자세한 내용은 [감사 문서 구현 2단계](./B309_RING_FX_AUDIT.md)에 있다.
- **판정·피해 불변:**
  - `browser_b309_lens_compare.py --damage --set stage2`의 24구성이 기준선 `2e9110f`와 같았다. 비교 항목은 피해, 위치, 둔화, 방벽, 혈정 스택, 별 수, 시전자 회복 HP다.
  - `browser_b308_dash_contact.py --survey --reference`에서 피해·시전 결과 변화는 0이다. 경계 3개 초과 시전도 없다.
    - 변한 것은 루베르 E 경계 0→1뿐이고, 의도한 변화다.
- **증거:** [evidence/b309/stage2](./evidence/b309/README.md)
  - 전후 프레임: 1280 일반·1280 저품질·360 저품질·656 저품질 × 좌우 × 아군/적 시점.
- **패럴랙스 FX 감사(런타임 변경 없음):** [B309_PARALLAX_FX_AUDIT](./B309_PARALLAX_FX_AUDIT.md). 도구는 `tests/browser_b309_parallax_fx.py`, 증거는 `evidence/b309/parallax/`다. B308 감사 도구를 3해상도·좌우로 다시 돌린 시트는 `parallax/b308-audit/`에 있다.
  - FX 면적을 동급 소총과 비교했다.
    - 기본: 0.27%로 볼트 0.30, 모놀리스 0.33과 비슷하다.
    - Q: 1.92%로 밴티지 4.22보다 작다.
  - 결함:
    1. 명중 순간이 비어 있다.
    2. E 3종이 비행 중에 구별되지 않는다.
    3. Q에 고유 아트가 없고 관통 경로가 보이지 않는다.
    4. 교차·거리 성공이 작은 표식 하나로 끝난다.
  - 제안 3안: 측거 레일(권장), 셔터 섬광, 렌즈 파편.
  - 새 변형 후보 2개: E "분광탄", Q "삼각 사격".
  - 구현은 소유자 선택 후에 한다.
- **루베르·아스트레아 변형 후보(구현 안 함):**
  - 루베르: S "혈정 가시밭", E "역류 줄기".
  - 아스트레아: S "쌍성", E "유성 낙하".
- **회귀(로컬 Chromium):** syntax·full 프로필 통과.
  - 통과한 대상 회귀(exit 0): `browser_b308_dash_contact --survey --reference`, `browser_contact_cues --reference`(568 경계 표본, 12 전투 타임라인 동일), `browser_b307_transitions`, `browser_last12_arm_review --shigure-chain`, `browser_b307_combat_followup` 1280·360, `browser_b309_lens_compare --damage`(1단계+2단계 전 구성 기준선과 동일).
  - 기존 실패 3건(`b300`·`glyph_review`·`b299`, 1단계 기록 참조)은 이번 묶음에서 다시 돌리지 않았다.
- **원격 CI:** `9e70464` 수동 실행: 후반 12인 시각 48679532041·출시 준비 48679537290 둘 다 **성공**(이후 커밋은 문서만).
- **미확인:** 소유자 육안, 실기기 Fold, 소리·타격감.
- **승인 수 변화 없음:** 후반 종합 0/20, 상체 3/12, 정규 2차 42/70. 바리온 Q·E와 글리프 E·Q 육안 승인은 B309 고리 FX 항목에만 기록한다.
- **다음:**
  1. 소유자 육안: 바리온 기본·S, 루베르, 아스트레아.
  2. 패럴랙스 안과 변형 선택.
  3. 케른 → 포포 → 라이멘·아르카눔.
  - main 병합·공개는 소유자 승인 후에만 한다.

## B309 구현 1단계 · 바리온 중력 렌즈 · 글리프 결 룬 · 2026-12-10
- **소유자 선택:** 공용-1, 영웅별 전부 1안. 순서는 [B309 감사](./B309_RING_FX_AUDIT.md#소유자-선택-요청)대로이고, 이번에는 바리온 B/S/E/Q와 글리프 E만 구현했다(글리프 Q 예고의 룬 순서 표시 포함).
- **런타임(`index.html`, FX만):**
  - `pulseAt(…,quiet)`: 바리온 Q와 글리프 E만 공용 `ring()`을 끈다.
  - 바리온:
    - `slash` 제외: 기본·S는 `b309GravityLens`로 원뿔 안 당김선이 건틀릿으로 흐른다.
    - E 시전은 `b309GravityStamp`, 지속장은 `b309GravityField`다. 바닥 렌즈 타원(남은 시간 표시)과 원형 범위 윤곽을 따르는 상승 기둥으로 그린다.
    - Q는 `b309GravitySpiral`이다. 나선 팔 3개가 검은 핵으로 감겨 든다.
  - 글리프:
    - E는 `b309GlyphRune` 결 룬 각인과 네모 봉인 틀로 그린다.
    - Q 예고는 `seal.runes`(표시 전용)로 소비한 룬 순서를 같은 문양으로 다시 보인다.
  - 팀 경계, 방벽 상태 원, 충돌 표식은 유지했다.
- **판정·피해 불변:**
  - `browser_b309_lens_compare.py --damage`(사거리 안 12구성: 피해·당김·둔화·방벽·스택·반중력 시계열)가 기준선 `2e9110f`와 동일했다.
  - `browser_b308_dash_contact.py --survey --reference`(70명 280시전)의 피해·시전 결과 변화는 0이다.
- **프레임 증거:** [evidence/b309/lens](./evidence/b309/README.md#구현-1단계-바리온-중력-렌즈--글리프-결-룬). 전후 × 1280 일반·1280 저품질·360·656 저품질 × 좌우 × 아군/적 시점이다.
- **회귀(로컬 Chromium):** syntax·full 프로필 통과.
  - 통과한 대상 회귀(exit 0): `browser_contact_cues.py --reference 2e9110f`(경계 그리기 표본·전투 12타임라인 동일), `browser_b307_transitions`, `browser_last12_arm_review --shigure-chain`, `browser_b307_combat_followup` 1280·360, `browser_quiver_review --reference`.
  - 기존 실패 3건: `browser_b300`(바크/녹스 Q `ult` FX 없음), `browser_glyph_review`(`fixed cue/consumption standard`), `browser_b299`(실입력 단계 30초 대기 초과; 90 전투 타임라인은 통과).
    - 셋 다 기준선 `2e9110f`(공개 B308 런타임) 자체 실행에서 같은 지점에서 실패한다. 이번 변경과 무관한 낡은 검사다. 정리는 별도 작업이다.
- **원격 CI:** `c4298df` 수동 실행: 후반 12인 시각 48676813050 **성공**, 출시 준비 48676816738 **성공**(이후 커밋은 문서만).
- **미확인:** 소유자 육안, 실기기 Fold, 소리·타격감(기준 8). 기본 공격 당김선은 일부러 약하게 했다(360 저품질 판독 확인 필요).
- **승인 수 변화 없음**(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **다음:** 소유자 육안(바리온·글리프) → 루베르·아스트레아 → 케른 → 포포 → 라이멘·아르카눔(각 1안). main 병합·공개는 소유자 승인 후에만 한다.

## B309 P3 고리 FX 감사 · 2026-12-10
- **브랜치:** `breach-b309-ring-fx`(main `9af86e7`, 공개본 B308에서 분기). **런타임 변경 없음**: 감사 도구·증거·문서만 있다. main 병합·공개는 소유자 승인 후에만 한다.
- **감사:** [B309_RING_FX_AUDIT](./B309_RING_FX_AUDIT.md). 대상은 바리온·케른·라이멘 E·아르카눔 E(+Q)·루베르 S/E·아스트레아 S/E·포포 E/Q·글리프 E(+Q)다. 1280·360·656 해상도, 좌우, 아군·적 시점, 저품질에서 실제 프레임을 비교했다. 측정값은 `arc`/`ellipse` 회전량이고, 출처별 기여는 단독 재렌더로 분리했다. 신규 도구는 `tests/browser_b309_ring_audit.py`(`--survey` 포함)와 `tests/browser_b309_baryon_sketch.py`다. 증거는 [evidence/b309](./evidence/b309/README.md)에 있다.
- **공용 원인:**
  - `pulseAt`가 팀 경계(`b88ContactCue` 전원)와 팀 구분 없는 영웅색 `ring()`을 같은 반경에 두 번 그리고, 영웅 아트가 세 번째 원을 더한다. 49명 88시전이 이 경로를 쓴다.
  - 저품질은 0–1.2바퀴만 줄인다.
  - 팀 경계(아군 실선·적 점선)는 유지한다.
- **영웅별 결과:**
  - 바리온 기본·S는 전방 원뿔(`b132Melee` cone 1.35) 판정인데, 몸 전체를 두르는 동심 호 3겹이 그려진다. E는 약 10바퀴, Q 포포는 20.7바퀴다.
  - 글리프 E는 경계와 공용 고리뿐이고 영웅 아트가 없다.
- **제안(소유자 선택 대기):** 영웅별 2–3안을 냈다. 권장안은 다음과 같다.
  - 바리온: 중력 렌즈
  - 케른: 지층 균열
  - 라이멘: 발판 판재
  - 아르카눔: 룬 결정
  - 루베르: 혈정 결정
  - 아스트레아: 별자리선
  - 포포: 별빛 꽃잎
  - 글리프: 결 룬
  - 공용: 공용-1, 즉 새 아트를 받는 영웅만 `ring()`을 끈다.
  - 바리온 3안은 정지 스케치 시트로 만들었다(런타임 아님).
- **검증:** 감사 3해상도 exit 0, 페이지 오류 0. 런타임 불변이라 CI 대상이 아니다. 소유자 육안·실기기는 미확인이다.
- **승인 수 변화 없음**(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **다음:** 소유자가 안을 고르면 바리온부터 구현한다. 판정·피해는 불변으로 두고, 3해상도 전후 프레임·회귀·full 프로필로 확인한다. 이후 P4 퀴버 착지 팔, P5 케른 Q 준비, P6 에스크로·루베르 실루엣이다.

## B308 공개 완료 · 2026-12-10
- **소유자 승인:** 케른·배너렛·돌진 경계 육안 승인, B308 공개 승인.
- **공개:** main을 `fc10815`(B307)에서 `8ba6859c29fd2167a4824b3588db3b323d814494`(B308)로 fast-forward(강제 push 없음, 31커밋). **롤백 기준점은 `fc10815`**(그 이전 B306 `9c10ba0`). 소유자 승인 없이 되돌리지 않는다.
- **CI(main, `8ba6859`):** 출시 준비 48667779795 성공, compact 상태 48667779825 성공, Pages 배포 48667774569 성공. 후보 브랜치 CI 48646011508·48646016020(`43b1f56`) 성공.
- **실제 공개 파일 대조**(`https://epicenterguy.github.io/mobile-battle-game/breach/`): `index.html`(meta `breach-build`=B308)·`sw.js`(`BUILD='B308'`, `CACHE='breach-offline-v308-b308'`)·`ui/release-notes.js`·`manual.html`이 `8ba6859`의 파일과 SHA-256 일치.
- **미확인:** B307→B308 실제 기기 설치 갱신, 실제 Fold, 직접 청취, 장기 PvP. 승인 수 변화 없음(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **다음(B309):** P3 고리 FX 과다 감사(바리온 C부터, 케른·라이멘 E·아르카눔 E·루베르 S/E·아스트레아 S/E·포포 E/Q·글리프 E), 소유자 선택용 안 비교 후 구현. 이후 P4 퀴버 착지 팔, P5 케른 Q 준비, P6 에스크로·루베르 실루엣.

## B308 공개 준비 · 2026-12-10 (공개 전 기록)
- **상태:** 브랜치 `breach-b308-steep-down`이 B308 공개 후보다. main(`fc10815`, B307)에서 fast-forward 가능(30커밋 앞섬). **main 병합·Pages 공개는 소유자 승인 후.** 롤백 기준점은 B307 `d4300df`/`fc10815`(그 이전 B306 `9c10ba0`).
- **버전:** `index.html` meta·`BREACH_BUILD` 기본값 B308, `sw.js` `BUILD='B308'`·`CACHE='breach-offline-v308-b308'`(캐시 목록 변경 없음 — B308은 새 런타임 파일 없음), `ui/release-notes.js` 최상단 B308 "삼각 측거·합류 구출·돌진 경계 정리", `manual.html#b308`(패럴랙스 얼굴 레이어·케른/배너렛 팔꿈치·돌진 경계 추가).
- **검증(로컬):** full 프로필(release_notes 포함) 통과, B307(`fc10815`)→B308 실제 SW 업데이트(타이틀 업데이트, 저장 70슬롯·로비·조작·연구소·설정 유지, 단일 캐시, 오프라인 재실행) 통과, 업데이트 기록 360·매뉴얼 1280 화면 확인.
- **P2 CI(`5822bab`, 수동 실행):** 후반 12인 시각 48644932058 성공, 출시 준비 48644946412 성공.
- **공개 후보 CI(`43b1f56`, 수동 실행):** 후반 12인 시각 48646011508 성공, 출시 준비 48646016020 성공(이후 커밋은 문서만).
- **공개 전 남은 확인:** 소유자 육안(케른·배너렛·P2 돌진 경계 — [폰 확인 항목](./B308_LATE20_AUDIT.md#폰-육안-확인-케른배너렛)), 공개 후 실제 Pages 파일 대조. 실기기·청취·장기 PvP는 미확인으로 공개 기록에 남는다.

## B308 P2 공용 돌진 접촉 경계 · 2026-12-10
- **기준:** `d7739fc`(CI 48622807264·48622810810 `4cfbc02` 성공, 소유자 확인). 케른 육안은 별도 진행 중(미확인).
- **조사:** 신규 `tests/browser_b308_dash_contact.py --survey` — 70명 기본·S/E/Q 280시전. 돌진 타격(`dashStrikeTick`이 tick마다 `area()`)만 경계가 25–48개 쌓였다: 템페스트 E, 이지스 S, 탈론 S·Q, 오닉스 S, 램파트 S, 이너시아 S, 리벳 S, 배너렛 E, 녹스 S.
- **수정:** `area(…,{cue})` 선택지 + `b308DashCue` — 돌진 타격당 경계 1개가 시전자와 함께 이동, 새 접촉 때 다시 밝아짐. 판정·피해·넉백 불변(280시전 적 피해·시전 결과 기준선과 동일). 상세 [B308_LATE20_AUDIT P2](./B308_LATE20_AUDIT.md#p2-공용-돌진-접촉-경계-수정), 증거 [evidence/b308/dash-contact](./evidence/b308/README.md#p2-공용-돌진-접촉-경계-b308).
- **검증(로컬 Chromium):** syntax·full 프로필 통과, 대상 회귀 11종(followup 6조합, last12+시구레, compare self-test, transitions, finish, b307 3해상도 실입력, rivet, hero standard, b292 배너렛, b306 followup `--reference d7739fc`)·`browser_contact_cues.py --reference d7739fc`(경계 그리기 90표본·전투 12타임라인 동일) exit 0. 원격 CI(`5822bab`): 후반 12인 시각 48644932058·출시 준비 48644946412 성공.
- **승인 수 변화 없음**(후반 종합 0/20, 상체 3/12, 정규 2차 42/70). 소유자 육안·실기기 미확인.

## B308 후반 20인 12개 기준 감사 · 2026-12-10
- **소유자 육안(이 단계 전):** 손 경로 후보 1 승인(공중 총 높이 유지), 모로우 R1 승인(엄폐 X·피격 깨진 등불 360 판독). CI 48614031693·48614037181(`ae3a62f`) 성공.
- **감사:** [B308_LATE20_AUDIT](./B308_LATE20_AUDIT.md) — 51–70 영웅별 12개 기준 잠정 등급(S/A/B/C/D/?)·결함·우선순위. 신규 도구 `tests/browser_b308_late20_audit.py`(20명 × 1280/360/656 × 좌우, 이동·점프·기본·S/E/Q, 실제 `drawActor` 관절 기록, pop/flip/분절/총구 원점/시전 결과). 증거 [evidence/b308/late20](./evidence/b308/README.md#후반-20인-12개-기준-감사-b308-마지막-단계).
- **결과:** 120구성 오류·누락·비유한 0, 원거리 투사체 원점=총구 0px, 시전 전부 성공. 측정 관절 결함은 케른·배너렛에만(1280 pop 12, flip 3).
- **수정(P1, 런타임):** 케른·배너렛 해머 팔꿈치 깊이 접힘 — `b308HammerFold`(6.5px 진입/10px 이탈 히스테리시스), `b170Elbow` 접힘 가지 재착석, 접힘 중 `b306ReviewElbow` 보류, `b307FoldClearance` 분리(같은 계산). pop 12→0, flip 3→1(케른 Q 준비 t52 7.9px, P5). 360·656 케른 동일, 배너렛 최단 분절만 짧아짐. 무기·손·판정·피해 불변. 관절 예외 기록은 감사 문서.
- **검증(로컬 Chromium, 런타임 `7f86efa`):** syntax·full 프로필(check_hero_standard·browser_regression·release_notes) 통과, 대상 회귀 11종(followup 6조합, last12+시구레 연쇄, compare self-test, transitions, finish, b307 3해상도 실입력, rivet, hero standard, b292 배너렛 전투, b306 followup `--reference f24467a`) exit 0. 원격 CI(`4cfbc02`, 수동 실행, 기록 시점 진행 중 — 성공 아님): 후반 12인 시각 48622807264, 출시 준비 48622810810.
- **남은 우선순위:** P2 공용 돌진 접촉 FX(`area()`→`b88ContactCue` 매 tick 누적, 리벳 S·배너렛 E·녹스 S 초승달 관), P3 고리 FX 과다(바리온 C 외), P4 퀴버 착지 뒤 팔 0.7px, P5 케른 Q 준비, P6 에스크로·루베르 실루엣.
- **미확인:** 8 감각·입력, 9 밸런스, 11 재미(전원), 실기기·청취·PvP. 승인 수 변화 없음(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **다음:** 소유자 육안 1명씩 시작 — 첫 대상 54 케른(감사 문서 "소유자 육안 테스트 순서 제안"). 병행 작업 P2.

## B308 하향 자세 후보 · 2026-12-10
- **브랜치:** `breach-b308-steep-down` (기준 main `fc10815`, 롤백 기준점 `9c10ba0`/B306 유지). main 병합·공개는 소유자 승인 후. 공개 main은 여전히 B307.
- **원인(실제 렌더 프레임):** 패럴랙스 급하향 얼굴 가림은 자세 좌표가 아니라 레이어 순서다. 공격 중 `headLast`가 거짓이 되어 렌즈 소총·후방 팔이 머리 위에 그려지고, 급하향에서는 총몸이 머리 높이라 발사 tick~반동(약 0.35초) 동안만 얼굴이 덮였다 드러났다. 평지 60° 하향에서 개머리가 머리 꼭대기 높이에 오는 것은 총 길이(66px)·어깨 높이(36px)·총구 바닥 여유 때문에 피할 수 없음(웅크림·젖힘 시험으로 확인, 미반영).
- **수정:** `b308ParallaxHeadLast` — 패럴랙스 기본 사격에서 무기 축 uy>.35이면 머리를 마지막에 그림(경계에서 총–머리 거리 16px 이상이라 전환 비가시). 관절·발사 자세·투사체 원점 불변. 상세: [REWORK_HANDOFF](./REWORK_HANDOFF.md#b308-하향-자세--패럴랙스-사격-레이어-claude-후보).
- **검증(로컬 Chromium, 이 브랜치):** syntax·full 프로필(check_hero_standard·browser_regression·release_notes) 통과, 대상 회귀 9종(last12+시구레, self-test, transitions, finish, b307, followup 6조합, rivet, hero standard) 통과. followup PARALLAX_TRACK 발사 2·누락 0·1280 착지 팔꿈치 0.65px(B307과 동일). 신규 `browser_b308_steep_down.py`로 좌우·0.75/1.05rad·지상/점프·착지 실제 프레임 전후 비교: 발사·반동·공중 사격 전 프레임에서 얼굴 보임.
- **원격 CI(`556e2a7`, 수동 실행):** 후반 12인 시각 48568179927 성공, 출시 준비 48568184924 성공(이후 커밋은 문서·증거·테스트 도구만).
- **증거(저장소):** [evidence/b308](./evidence/b308/README.md) — 하향 자세 전후 비교(1280·360·656, 좌우, 0.75/1.05rad, 지상·공중, 발사·반동; 관절 수치 세 해상도 모두 전후 동일), 패럴랙스 스킬 감사 화면.
- **미확인:** 소유자 육안 승인(하향 자세·이륙/착지 손 경로 결정 대기), 실기기·PC/Fold DOM 입력. 승인 수 변화 없음(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **남은 하향 결함:** 이륙·착지 후방 손 어깨 통과 IK 특이점(팔꿈치 10–15px, B306 연속 가지 시험 철회), 발사 시작 즉시 전환 팔꿈치 22–24px, 반동 시 개머리 머리 위 22px, 발사 tick 몸통 4.2px, 명령 반전 1 tick.
- **소유자 결정(2026-12-10):** 하향 자세 승인(3해상도 얼굴 보임), 이륙·착지 손 경로 보류(재설계 후 재검토). 패럴랙스 A안(삼각 측거) 선택.
- **패럴랙스 삼각 측거 구현(후보, 아래 커밋):** 교차 판정을 총구 45px 없이 실제 교차각으로(15° 미만 없음 / 15–35° 측거+1·피해+8 / 35°+ 측거+2·피해+8·삼각 확정 4초 → 다음 장거리 E 거리 무관 +14). 대상 머리 위 표식(렌즈·시간 막대·첫 관측 방향, 삼각형) 양 팀 표시, 첫 관측 지점 사선을 엄폐·지형으로 0.12초 가리면 관측 해제. E 기본=교차 확정, 중량=관측/삼각 대상 있을 때 엄폐 1개 관통, 이동=창 유지; 적중 연출 3종 분리. 봇 재시전·E 정책, HUD, 설명·매뉴얼 `#b308`. 상세: [REWORK_HANDOFF](./REWORK_HANDOFF.md#패럴랙스-삼각-측거-구현-b308-2번-소유자-선택-a안-후보).
- **검증(로컬, 이 브랜치):** syntax·full 프로필 통과, 대상 회귀(last12+시구레, self-test, transitions, finish, b307, followup 6조합, rivet, hero standard) 통과. 기준선 `18fbe97`과 같은 감사 프로브로 1280·360 전후 화면·수치 비교: [evidence/b308](./evidence/b308/README.md). 원격 CI(`d2bd852`, 수동 실행, 기록 시점 진행 중 — 성공 아님): 후반 12인 시각 48577966604, 출시 준비 48577974397.
- **CI:** `d2bd852` 후반 12인 시각 48577966604·출시 준비 48577974397 성공(소유자 확인).
- **2차 반영 런타임 `b40960f`, 로컬:** 대상 회귀(last12+시구레, self-test, transitions, finish, b307, followup 6조합, rivet, hero standard)·full 프로필 통과. 원격 CI(`427c72a`, 수동 실행, 기록 시점 진행 중 — 성공 아님): 후반 12인 시각 48584708682, 출시 준비 48584714976.
- **소유자 검토 2차(2026-12-11):** 관측 표식·교차 단계·엄폐 해제 승인. 수정 3건 반영(아래 커밋): E 적중 연출 확대·대비(360 저품질 구분 확인), 시간 막대 보강, 2단계 수치 C2b(측거 1·즉시 +8 없음·삼각 E +10 — 같은 레벨 재시전+근거리 E 63.7→49.6, B307 장거리 최대 49.0, 1단계 44.1; L1/5/10·대 L5 비교 기록). [상세](./REWORK_HANDOFF.md#패럴랙스-삼각-측거-소유자-검토-반영-b308-2번-2차).
- **하향 손 경로 후보(제안):** 1 공중 바닥 여유 유지(시험: 팔꿈치 튐 7/12→1, 공중 급하향 총구 최대 11.7/19.6px 상승), 2 들어올림 시간 늘리기, 3 깊이 통과 팔꿈치(총구 불변·일시 단축). 권장 1. [비교](./REWORK_HANDOFF.md#하향-자세-이륙착지-손-경로-후보-비교-제안-구현은-소유자-선택-후).
- **모로우 구출 감사(3번, 런타임 변경 없음):** 현재 판은 즉시 회복이라 엄폐 실패 이유·탈출 경로·상대 대응·성공/실패가 없음. 이전 세션 후보 `breach-b307-morrow-rescue`(`6edff38`, 미통합·CI 없음)는 지목→합류 성공 구조가 화면에서 작동(성공 53.2, 밀려남 기본치, 벽 불발)하나 자기 피격 영향 없음·불발 큐 작음·실패 손해 없음. 재설계안 R1 합류 구출 보강(권장)/R2 구난 견인줄/R3 구난 거점등. [감사](./REWORK_HANDOFF.md#모로우-구출-감사-b308-3번-런타임-변경-없음).
- **미확인:** 실제 PvP·장시간 체감과 밸런스(수치 잠정), 봇의 엄폐 대응(미구현), 656 스킬 화면, 모로우 360 화면, 실기기·PC/Fold DOM 입력, 업데이트 기록·버전·SW(공개 준비 때).
- **소유자 결정 3차(2026-12-10):** 패럴랙스 2차 육안 승인(E 3종 360 구분, 삼각 +10 유지). 손 경로 후보 1, 모로우 R1 선택.
- **구현(`0151fa1`, 증거 `f260333`):** ① 손 경로 1 — `b307FloorGap`이 패럴랙스(51)는 공중에서도 0(지상 상한) 반환. 점프 급하향 팔꿈치 3px 초과 7–12→1프레임(남은 1은 발사 시작 전환), 1280 착지 팔꿈치 0.65→0.62. **공중 급하향 발사 총구 0.75rad 10.9px·1.05rad 19.6px 위**(지상 0, 3해상도·좌우 동일). ② 모로우 R1 — 후보 `breach-b307-morrow-rescue` 6커밋을 체리픽(충돌 3곳: 패럴랙스 줄 유지, 통합 결과가 후보 diff와 동일함 확인) 후 보강: 지목 즉시 회복 70%(21/확장 26)+합류 21/25(성공 총량 B307 후보와 같음, 실패=성공의 50%), 구출 중 적 영웅 피격 시 약화(합류 보상 절반)·누적 24/피격 넉백/침묵이면 중단, 불발·실패·피격 표식 확대(360 저품질 확인), 비유도 안내선 3개(저품질 2개), HUD·설명·매뉴얼 `#b308`. 수처(파동·표식)·에스크로(계약 봉인)와 FX 형태(등불·신호등·쐐기)·역할 축(이동 합류) 분리 유지. 상세: [REWORK_HANDOFF](./REWORK_HANDOFF.md#b308-손-경로-후보-1모로우-r1-구현).
- **검증(로컬 Chromium 158, `0151fa1`):** syntax·full 프로필 통과, followup 6조합(PARALLAX_TRACK 발사 2·누락 0), last12+시구레, transitions, finish, b307(3해상도 실입력), rivet, compare self-test, hero standard, 모로우 Node 453검사, `browser_b307_morrow.py`(PC 양방향·Fold 커버/내부 터치·저품질). 원격 CI(`ae3a62f`, 수동 실행, 기록 시점 진행 중 — 성공 아님): 후반 12인 시각 48614031693, 출시 준비 48614037181.
- **미확인:** 소유자 육안(손 경로·모로우), 실제 팀전 체감·밸런스(수치 잠정), 봇의 모로우 피격 회피, 실기기·청취. 승인 수 변화 없음(후반 종합 0/20, 상체 3/12, 정규 2차 42/70). `b66h1Triage`는 이제 S1에서 쓰이지 않지만(정의만 남음) 정리는 보류.
- **다음:** 소유자 육안 확인(손 경로 시트·모로우 키 프레임) → B308 마지막 단계 후반 20인 12개 기준 종합 승인 준비(51–70 체크리스트별 증거 대기열).


## B307 공개 완료 · 2026-12-10
- **공개:** 소유자 승인 후 main을 `9c10ba0`(B306)에서 `d4300df605d21b0b31ad2a4084d4f8d3688a4faa`(B307)로 fast-forward했다(강제 push 없음, 163커밋). **롤백 기준점은 `9c10ba0`** 이며 소유자 승인 없이는 되돌리지 않는다.
- **CI(main, `d4300df`):** 출시 [48558122909](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48558122909) 성공, Pages 배포 48558101094 성공, Quiver 현행 48558122898·compact 상태 48558122872 성공. 통합 브랜치 `d4300df` 출시 48554530918·정지/팔꿈치 48554530898·후반 12인 시각 48554530879도 성공.
- **실제 공개 파일 확인**(`https://epicenterguy.github.io/mobile-battle-game/breach/`): `index.html` meta `breach-build`=B307, `sw.js` `BUILD='B307'`·`CACHE='breach-offline-v307-b307'`, `ui/release-notes.js` 최상단 B307 항목(제목 "교차 관측·월도 이격·꽃씨 전달·방벽 개척"), `manual.html#b307` 모두 `d4300df`의 파일과 바이트 단위로 일치.
- **미확인:** B306→B307 실제 설치 갱신(저장 유지·SW 교체)의 실기기 확인, 실제 Fold 단말, 직접 청취, 장기 PvP, 소유자 육안 승인. 승인 수 변화 없음(후반 종합 0/20, 상체 3/12, 정규 2차 42/70).
- **다음(B308):** 하향 자세 재설계 → 패럴랙스 스킬 재설계 → 모로우 구출 → 후반 20인 종합 승인과 실기기·청취·장기 플레이. 작업 브랜치 `breach-b307-parallax-motion-claude`·`breach-b307-morrow-rescue`는 손대지 않았다.

## 이전: B307 공개 결정 · 2026-12-10(공개 전 기록)

## B307 공개 결정 · 2026-12-10 (공개 전 세부)
- **소유자 결정:** 현재 통합 브랜치 `breach-b307-quality-integration` 기준으로 B307을 공개한다. 다음은 **B308로 이관**한다. ① 후반 20인 종합 승인 기준(현재 0/20) 충족, ② 패럴랙스 스킬 재설계, ③ 모로우 구출(구난) 심층 리워크, ④ 하향 자세(공용 급하향 조준 해법, 패럴랙스 후방 손·소총 후미 얼굴 가림, 발사 tick 몸통 전진, 명령 180° 반전 1 tick). 공개는 품질 승인이 아니다. 상체 시각 승인 3/12, 후반 종합 승인 0/20, 정규 1차 70/70, 공개 정규 2차 42/70, 궁극기 분석 70/70은 그대로 유지한다.
- **리벳 포함:** `breach-b307-rivet-followup`의 런타임 수정 5건(`b56c9b5` 웅크린 몸 중심 갈고리 지점, `4b154a4` 회수 큐 길이·명중/빗나감 갈고리 큐, `d05be6d` 부착 지점까지 사선 요구, `8cd5956` 사거리·엄폐·생명 변화 시 1회 해제 후 마지막 유효 지점에서 회수, `7006bd7` 해제·만료 후 지연 접촉의 재부착 차단)을 통합 최신 `28792e4` 위에 `breach/index.html` 부분만 적용했다. `4b154a4`는 `b63Recast` 한 줄이 패럴랙스·모로우 추가분과 충돌하여 통합 쪽 줄을 유지하고 리벳 변경(`115`→`Math.min(d,115)`)만 반영했다. 그 줄을 제외하면 리벳 브랜치의 index 변경과 동일하다. 회귀 `tests/browser_b307_rivet.py`도 가져왔다(6뷰포트 통과; 같은 테스트의 `--baseline`을 통합 `28792e4`에서 실행하면 부분 엄폐 `team-edge`가 `near`에 걸리는 기존 동작 재현). 리벳 브랜치의 문서·워크플로 커밋은 가져오지 않았다(원 브랜치에 보존).
- **공개 문서:** 업데이트 기록과 매뉴얼 B307 항목에 패럴랙스 리워크, 저품질·모션 줄이기 총구 섬광 수정, 리벳, 녹스·텟센·에스크로·라이멘·아스트레아(기록), 포포(매뉴얼)를 추가하고 제목을 "교차 관측·월도 이격·꽃씨 전달·방벽 개척"으로 바꿨다. 패럴랙스 Q 설명 56→62 정정은 main 대비 실제 문자열로 확인했다.
- **CI 근거:** `927c57f` 후반 12인 시각 [48506413867](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48506413867) **성공**(아래 기록의 "진행 중"을 갱신). PARALLAX_TRACK 6뷰포트 모두 출력, 누락 관절 0, 분절 12–13px, 실제 발사 2회. 공중 팔꿈치 최대 8.6–9.9px, 연사 5.8–7.2px, 명령 반전 frame 160 손 39px·축 170°(B308 하향 자세·반전 과제). `28792e4` 출시 [48507772766](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48507772766) 성공.
- **로컬 검증(공개 후보, Chromium 158):** `dev.py verify --profile full` 27/27 PASS, `browser_b307_combat_followup.py` 6뷰포트×56경로 통과(PARALLAX_TRACK 피크가 CI 48506413867과 전부 동일, 리벳 통합 영향 없음), `browser_b307_rivet.py` 6뷰포트 PASS, Node 전투 2,016·탑승 1,196 검사, vite-lab typecheck/build/check/`cmp`, `browser_b298_lab.py`(PC/Fold 커버·내부), Vite dev/preview `browser_check.py` 통과. 실제 Fold 단말·직접 청취·장기 PvP·소유자 육안 승인은 미검증.
- **건드리지 않은 브랜치:** `breach-b307-morrow-rescue`, `breach-b307-parallax-motion-claude`(B308 작업 브랜치), `breach-b307-independent-audit`, `breach-b307-motion-audit`.
- **다음(B308):** 공개 후 Pages·실제 공개 파일 B307 확인 → 하향 자세 재설계(`parallax-motion-claude` 문서 후보부터) → 패럴랙스 스킬 재설계 → 모로우 구출(`morrow-rescue` 재현 게이트부터) → 후반 20인 12개 기준 종합 승인과 실기기·청취·장기 플레이 대기열.

## 패럴랙스 후속 · 2026-12-10
- **원격 반영:** `927c57f`를 `breach-b307-parallax-motion-claude`로 push한 뒤 통합 브랜치에 fast-forward(`dc8d87e..927c57f`, 강제 push 없음). CI: 출시 48506413837 성공, 정지·팔꿈치 48506413898 성공, 후반 12인 시각 48506413867 진행 중(조회 시점; 이후 성공 확인, 위 B307 공개 결정 참조). 시각 CI 결과·PARALLAX_TRACK 미확인, 소유자 육안 승인·실기기 없음, 승인 수 증가 없음. 루트 `CLAUDE.md`(제공자 독립 진입점)를 `ai/claude-handoff-20261210`에서 가져왔다. 다음: 48506413867 결과 확인 → 실패 시 첫 실패 로그부터.
- **Claude 이전 첫 작업(`927c57f`):** 기준 `dc8d87e`. 로컬 Chromium 158에서 `browser_b307_combat_followup.py`를 실행해 실제 첫 실패를 재현했다. ① 1280/+1 `vertical recast ... jump`: 비관통 렌즈 재격발은 `simulateShots`가 첫 접촉에서 `seen` 기록 없이 제거하므로 `fired.seen.has(b.id)`는 항상 거짓(실제 명중·교차 FX·측거 +1은 성공). 소모된 투사체+원래 표적 히트박스 위 교차 큐+HP 감소+측거 정확히 1로 판정을 교정. 이 예외 때문에 CI에서는 PARALLAX_TRACK가 출력되지 않았다. ② 360/656 `rounds 0`(기준선에서도 동일 실패): 모션 줄이기에서 `updateCloth→resetCloth`가 매 tick `B437QA_FLASH`를 지워 **저품질/모션 줄이기의 실제 총구 섬광이 모든 총기 영웅에서 0회 그려지던 런타임 결함**. 발사 기록만 보존(기준 0/20·0/12·0/20 → 수정 20/20·12/12·20/20 그려짐, 패럴랙스·밴티지·메리디안).
- 실제 모션 수정(상세: [REWORK_HANDOFF](./REWORK_HANDOFF.md#패럴랙스-섬광착지-관절-연속성-claude-이전-1차)): 패럴랙스 섬광 75ms 동안 발사 tick만 정확한 발사 자세를 유지하고 이후 실제 반동 회복으로 수렴(`b307LensSettle/b307LensMix`, b162 도달 보정을 몸통→무기로 이양), 섬광 종료 후 남은 평타 동안 이동층 복귀(`b307LocoReturn`). 공용 `weaponPose` 급하향 조준의 바닥 여유를 공중에서도 실제 착지면 거리로 적용(`b307FloorGap/b307SoftCap`, 지상 결과 동일). 판정·피해·탄약·쿨다운 불변. 공중 급하향 조준 시 투사체 시작점은 그려진 총구와 같이 바닥 위로 올라온다(바닥 관통 발사 제거).
- 근거 1280/+1 360 tick: 착지 팔꿈치/손 9.56/9.05→0.65/0.65px, 섬광 종료(shot-to-air) 9.15→2.41, 3px 초과 프레임 팔꿈치 15→7·손 7→3·어깨 5→1, 어깨 최대 9.29→4.17. 6개 뷰포트·방향 followup, 전체 프로필(standard/regression/release notes), transitions/finish/b307/last12/self-test 로컬 통과. 총기 22인×2 각도 착지 비교: 개선 6(밴티지·패럴랙스·메리디안 어깨 8.0/5.4/4.5→1.9/2.0/1.5), 동일 37, 세라프 이륙 손 +0.67px. GitHub CI·소유자 육안 승인·실기기 미확인, 승인 수 증가 없음.
- 남은 실제 결함: 발사 tick b162 몸통 전진 4.2px, 지상 급하향 조준 시 소총 후미가 머리 위로 올라가 얼굴을 가림(공용 하향 해법), 후방 손이 어깨 3–5px까지 접혀 팔꿈치 급회전(공중→착지 292 tick 8.6px, 지상 311 tick 6.1px), 명령 180° 반전 1 tick. 다음: 하향 자세 재설계 후보 → PC/Fold DOM 입력·얕은 교차 FX → 모로우 구난.
- `9884b66`: 360 tick 렌더 표본에서 실제 상완/전완 최소·최대 길이, 누락 관절 수, 관절/손/팔 길이 변화 및 무기 축 변화 최대치를 장전·격발·공중·착지·명령 방향 전환별로 분리 기록하는 PARALLAX_TRACK JSON/CI 로그 추가. 수치 기준을 임의로 통과 처리하지 않으며 렌더 결과 확인 후 실코드 수정 대상으로 사용한다. `2d7c2f2` 출시 CI 48493161645 성공, 시각 48493161673 in_progress. 신규 CI 48494409297 in_progress, 48494409299 in_progress. 게임 런타임 및 품질 승인 변경 없음. B306 유지.
- `2d7c2f2`: 신규 시각 CI 48488371338 실패 로그는 장전·점프·착지 성공, 격발 집계 1회였다. 엔진 tick은 장전 완료와 실제 격발을 같은 tick에서 처리하므로 이전 순탄약 감소 집계는 첫 격발을 누락할 수 있다. B437QA_FLASH 실제 기본 격발 기록을 중복 없이 집계하고 장전 완료 tick의 장탄 기준으로 1발 소비를 검사하도록 수정했다. 360 tick과 2발 이상 조건 유지, 게임 런타임 변경 없음. 신규 CI 및 실제 렌더 미확인. 출시 48488370017 및 ca03ebe 출시 48488425536 성공. 다음: 새 시각 CI 확인 후 누락 관절/길이/변위와 착지·양손 파지, PC/Fold DOM 입력 및 얕은 교차 FX 검수, 모로우 구난 심층 리워크. main B306 유지, 승인 증가 없음.
- `de56dff`: 장전→반복 평타→점프→착지 360 tick 연속 표본, 실제 렌더 rig 양손/축/팔꿈치 상하완 길이 기록 및 비장전 파지/반복 사격/착지 조건 검사 추가. 기존 출시 CI 48487753162 성공, 시각 48487753158 실행 중. 신규 출시 48488370017·시각 48488371338 실행 중. 코드 반영만 완료, 실제 렌더 직접 검수 및 품질 승인 미완료. 다음: 신규 실패 해결, 관절 길이/프레임 변위 및 누락 관절 분석, 필요한 모션 수정, DOM 입력과 얕은 교차 FX 확인 후 모로우 심층 리워크. main B306 유지.
- `9b1263d`: 기존 B437C/렌즈 반동 프로필을 보존하며 실제 발사 기록에 평타·관측·재격발·E 변질·궁 구분을 추가. 기존 b66RangedPose는 castTime 동안 반동 회복을 건너뛰었으므로 패럴랙스만 발사 후 .075~.270초의 작은 축 방향 회복을 허용한다. 공중 진폭 감쇠, 피격/장전/저모션 제외, 실제 격발 프레임 및 판정 불변. `f6bdb38`: 재격발 실전 표본을 24개 실제 tick으로 연장하고 회복 시각·종류·저모션 분기를 검사하며 연속 렌더를 수집한다. 이전 `f4b50f9` 출시 CI 48486492521 성공, 시각 48486492099 실행 중. 신규 [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48487753162)·[시각 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48487753158) 대기. 코드/테스트 원격 반영만 확인, 실제 렌더 및 신규 CI 미확인. 다음: 신규 실패 해결, 연사·장전·착지·극각 연속 관절/파지 비교 및 얕은 교차 FX 가독성, PC/Fold 실제 DOM 입력, 이후 모로우 심층 리워크. main `9c10ba0` B306, 승인 증가 없음.
- `592659c`: 교차 명중 FX에 기존 관측탄과 새 사선의 실제 부호 있는 각도 차이를 전달하고, 적중점에서 이전 사선 점선·현재 사선 실선·중심 다이아몬드로 구분한다. 재격발의 일반 렌즈 발사 FX 중복을 제거하고 기존 실제 총구 b73Rail 큐를 유지한다. 판정·탄약·피해·쿨다운·반동 골격 변경 없음. `f4b50f9`: 실제 재격발 발사점/탄도/단일 FX, 교차 명중의 각도 메타데이터 검증 추가. `89c8446` [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48485947668) 성공, 시각 CI 조회 시 실행 중. 신규 [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48486492521) 대기·[시각 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48486492099) 실행 중. 구문/실제 렌더/실기기/직접 청취 미확인, 승인 증가 없음. 다음: 실패 해결, 교차 FX 얕은 사선·양방향 저품질 가독성, 연속 격발/장전/착지 관절·반동과 실제 PC/Fold DOM 입력 검수 및 필요한 모션 보강, 이후 모로우 구난 심층 리워크. 공개 B306 유지.
- `89c8446`: 실제 플레이어 tick의 SHIFT/E/점프/하강 입력 에지로 이동 측거 연계의 수직 재배치 2경로를 추가. 점프 및 분리된 발판에서 하강 후 원래 관측 만료 시각/HUD, 총구 변위·사선 변화, 1발 소비, 원래 표적 실제 HP 감소, 교차 FX와 측거 1회 증가를 검사한다. DOM 이벤트/실기기 검수와 신규 CI 결과는 아직 미확인. 런타임 변경 없음. `eda5837` 출시 CI 48485293388 통과. 새 시각 CI 실패 우선 해결 후 모션/타격감 및 모로우 구난 리워크. 공개판 B306 유지.
- `3a69bd6`: 이동 측거 E만 실제 적중하고 생존 중인 관측 대상의 SHIFT 재격발 창을 보존한다. 기존 만료 시각·탄약 소비·교차 각도 보상·피해·쿨다운 불변, 기본/중량 E는 기존대로 창을 닫는다. 변질 설명과 상태 HUD에 관측 유지 시간을 추가했다. `7acc677`은 실제 관측탄 충돌→E→플레이어 tick 후진→이동 변질 재격발 탄약/원래 대상/창 소모 검사를 3종에 추가했다. 신규 CI/렌더 결과 미확인, 실기기 및 품질 승인 미완료. `07c73ba` 출시 CI [48473468712](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48473468712) 성공 확인. 다음: 신규 CI 실패 우선 해결, 점프/층간 재격발 및 PC/Fold 실제 이벤트 입력·연속 렌더, HUD 가독성, 모로우 구난 심층 리워크. 공개 B306 유지.
- `d42b393`: 패럴랙스 E의 BOT 실제 시전 판단 분리. 기본은 총구 기준 예상 장거리(470 이상)·충전 최대·마무리·위기에서 사용하고, 중량은 충전 1 이상이면 가까운 사선에서도 즉시 사용, 이동은 충전 없이도 280 이내 저체력/노출 상황에서 이탈 가속을 위해 사용. 사선과 총구 차단 확인. 기존 플레이어 스킬 피해·쿨다운·이동 버프 및 관통 로직 불변. `e6b22d4`는 실제 b63Bot→skill 경로에서 6개 선택(기본 보존/장거리/충전 최대, 중량 즉시, 이동 보존/위기)과 발사·충전·가속을 검증하도록 추가. 정책 수치는 후보이며 장기 BOT/실제 플레이 우월성 및 신규 CI/육안 승인 미확인. 다음: 신규 시각 CI의 실패 해결, PC/Fold 직접 조작과 변질별 전투 흐름 및 모로우 심층 리워크. 공개 B306 유지.
- 시각 CI [48460845224](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48460845224) 실패 로그: `E projectile contact range` (PC 오른쪽 41경로 완료 후 왼쪽 실패). 기존 PREPARE x=465에서 왼쪽 600 거리 표적이 x=-135로 맵 밖이고 투사체는 x<0에서 제거된다. `35646b9`에서 E 시험 세 캐릭터를 맵 중앙으로 배치하고 양방향 240/600 거리, 실제 대상 충돌·HP 감소·변질별 접촉 FX·장거리 보너스 표시·이동 변질 실제 가속 상태를 확인하도록 보강했다. 투사체 수명 이내만 검사하고 명중 요건을 유지한다. 게임 런타임/밸런스 변경 없음. 새 시각 CI와 전체 BOT 마지막 탄약 경로의 통과 여부 및 육안 검수 미확인. 다음은 새 CI의 첫 실패를 해결하고 실제 PC/Fold 조작 및 변질 플레이 차별화, 모로우 심층 리워크. 공개판 B306 유지.
- `ad59ff3`: 실제 BOT 루프의 `b207BotShot`에서 유효한 동일 관측 대상과 재격발 창이 남은 경우 마지막 탄약 1발을 보존하도록 수정. 재격발 자체·일반 플레이어 사격·피해/쿨다운/변질 수치는 변경하지 않았다. `019c3f4`: 실제 `tick(STEP)`의 대상 탐색·일반 사격·경로 계획·점프·재격발·투사체 충돌을 마지막 탄약 조건에서 이어 검사하는 사례 추가(양방향/기존 뷰포트). CI 실행 중, 신규 테스트 결과 및 육안 승인 미확인. 다음은 실패 우선 수정, PC/Fold 실제 입력 및 E 기본/중량/이동 변질 플레이 차별화, 렌더 확인 후 모로우 심층 리워크. 공개판 B306 유지.
- 후속 런타임 `d11e284`: E 기본/중량/이동 측거의 총구·접촉 아트 분리, 이동 측거 가속 전용 큐, 공용 교차 각도 판정 함수. BOT은 동일 대상/생명주기·충전 여유·안전한 지상 조건에서 1회 점프 경로를 요청하고 실제 예상 총구·사선이 조건을 만족하면 재격발한다. 재격발 만료 직전에는 일반 사격으로 복귀. 피해·쿨다운·변질 효과 수치 변경 없음. `a03ca83`는 E 3종 실제 투사체/충전/FX와 BOT 정책+물리 점프 검사를 추가(전체 BOT 의사결정 루프/실전 및 육안 검수 별도). `46b0d0b` 출시·시각 CI 성공 확인, 신규 커밋 CI는 조회 시 실행 중. 신규 승인 없음. 다음: 신규 CI 실패 우선 수정, 렌더 확인, 실제 BOT 루프 및 PC/Fold 이동 입력 점검, E 변질 플레이 차별화 심층 검토 후 모로우. 공개판 B306 유지.
- 패럴랙스 심층 후보 `e90cd9c`: SHIFT 관측 적중의 대상/생명주기/실제 총구 위치·탄도를 저장, 후속 격발이 같은 적 영웅에게 HP 피해를 주고 총구 45 이상 및 사선 .12rad 이상 변화하면 측거 1(최대 3)을 추가한다. 별도 교차 적중 FX 및 강화 Q 렌즈 수렴 예고·분리 폭발 FX를 추가했다. 피해/쿨다운 변경 없음, Q 설명 56→실제 62 정정. 검사 `46b0d0b`: 실제 SHIFT 및 재격발의 동일 위치/교차 사선/다른 대상 경로 추가(위치 설정은 테스트 fixture, 이동 입력 실검수 별도). [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48456452906) · [시각 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48456452911) 조회 시 실행 중. 리벳 및 패럴랙스 육안 승인·신규 검사 통과 미확인. 기존 `4fb8d2f` 출시 CI는 성공. 다음은 신규 CI·실제 렌더, E/변질 및 교차 사격 이동 접근성·BOT 활용 점검 후 모로우.
- 실제 충돌 검사 `4fb8d2f`: `simulateShots(STEP)`로 보호막 흡수→두 번째 적 HP 피해→단일 후속 폭발, 별도 엄폐 경로에서 벽 피해와 적 무피해를 검증하도록 작성했다. 기존 `fb05153` 출시 CI는 성공, 시각 CI는 조회 시 진행 중. 신규 [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48455439301) · [시각 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48455439330)는 대기; 실제 신규 검사 통과와 육안 승인은 미확인. 수치·런타임 변경 및 승인 증가는 없음.
- 리벳 이전 후보 `79a9a56`의 출시·정지/팔꿈치·후반 상체 CI는 성공. [렌더 산출물](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48425862900) 생성 확인, 육안 판정은 미완료.
- 패럴랙스 런타임 `dc0359a`: 총구 차단 재격발 전용 FX 억제, 강화 Q 후속 폭발은 유효 적 영웅 HP 피해에만 예약. 기본 피해·쿨다운·사거리 변경 없음. 검사 `fb05153`: 실제 Q 발사 후 접촉 함수의 흡수·유효·중복 분기 확인용 테스트 추가. 실제 방벽 통과 경로 및 재격발 차단 렌더는 별도 검증 필요. [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48454966706) · [시각 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48454966669) 조회 시 대기. 신규 품질 승인 없음.
- 다음: 리벳 육안 검수, 패럴랙스 양방향·고저차·엄폐·렌즈 전환·실제 방벽 피해/후속 폭발 및 FX 차별화, 모로우 구난 기믹, 정규 43–45 병행. main B306 `9c10ba0` 유지.

- 공개 B306 `9c10ba0`, 통합 후보 `breach-b307-quality-integration`. [변질과 연속 전투 후속](./REWORK_HANDOFF.md#변질-조합과-연속-전투-후속)에서 실제 동작과 새 교전 분기를 확인한다.
- [아군 지정·발판 사선·압착](./REWORK_HANDOFF.md#지정-지원발판-우회방벽-압착)은 에스크로·라이멘·바리온 수정과 네 재현 경로를 기록한다.
- [캐릭터별 승인 대기열](./B307_APPROVAL_QUEUE.md) · [지속 교전](./tests/browser_b307_combat_followup.py) · [극각 렌더](./tests/browser_b307_finish.py) · [레반트 오프라인 검사](./tests/B307_OFFLINE_AUDIT.md)
- 전체 상체 시각 승인 3/12, 후반 종합 승인 0/20, 정규 1차 70/70, 공개 정규 2차 42/70, 궁극기 분석 70/70. 실제 Fold 단말·직접 청취·장기 PvP 미검증. 공개판 승격은 기존 검수 기준 충족 후 진행한다.
- [동작 전환 재현](./tests/browser_b307_transitions.py)은 화면과 방향을 좁힐 수 있다. [감속·반전 검증](./tests/browser_stop_review.py)과 [경량화·표준화 로드맵](./ROADMAP.md#b298-이후-병행-제작-도구)을 유지한다.

## 이전 B306 재개 기록

- 최신 main 및 Pages에서 B306을 확인한다. [캘리버 심층 리워크·다음 정규 검수·케른](./REWORK_HANDOFF.md#b306-캘리버-심층-리워크와-4042번-정규-2차) · [전체 체크리스트](./AGENTS.md)
- 정규 1차 **70/70**, 2차 **42/70**, 궁극기 분석 **70/70**. 다음 2차는 43–45번 핼버드·풀크럼·블룸. 캘리버 특별 리워크는 약실·반동·분사와 실제 피해의 관계를 기준으로 검증했다.
- 후반 51–70은 실전 재감사 **4명**, 12개 기준 완결 **0명**. 케른 다음은 배너렛이며 실기기·직접 청취·장기 PvP는 후속이다. 기술 회귀와 플레이 품질을 나눠 기존 완료 영웅도 다시 평가한다.
- Node 전투·탑승 검사는 실제 엔진 진입점을 읽도록 복구했다. [캘리버 전후 재현](./tests/browser_b306.py) · [정규·케른 재현](./tests/browser_b306_followup.py)

## B305 재개 기록

- 최신 main 및 Pages에서 B305 출시를 확인한다. [B305 정규 2차와 후반 재감사](./REWORK_HANDOFF.md#b305-수처글레이셔이너시아-정규-2차와-후반-재감사) · [전체 체크리스트](./AGENTS.md)
- 정규 1차 **70/70**, 정규 2차 **39/70**, 궁극기 분석 **70/70**. 다음 정규 대상은 40–42번 스위치백·콜로서스·트라이곤의 이력 확인과 남은 2차 검수다.
- 후반 51–53번 재감사에서 패럴랙스 E 장거리와 Q 대열 관통을 분리했다. 리벳·모로우의 실제 입력과 전투 판정 근거는 확보했다. 후반 전체 12개 기준 완료 **0/20**. 이어서 각도의 전 범위, 장기 팀전, 실기기와 직접 청취를 확인하고 54번 케른부터 재감사를 넓힌다.
- 실기기, 사람의 청취·장기 PvP는 미검증이다. 기존 전투·모션·1대1 검수 도구를 재사용한다. [B305 전후 재현](./tests/browser_b305.py)

## B304 재개 기록

- 공개 B304 `060bfad`의 [출시 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48183494679)와 [Pages](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48183493478)가 통과했다. 배포 산출물의 게임·매뉴얼·SW·기록·궁극기 연구소·FX 6개가 배포 커밋과 일치했다.
- 이 브랜치는 미공개 수처 2차 후보이다. 실제 회복 봉합 연출의 원격·자기 중심·엄폐·독성 분기 12개를 검증했다. [후속 및 51–53 재감사](./REWORK_HANDOFF.md#b304-이후-수처-후보와-후반-재감사-착수). 다음은 수처 난전과 Fold 가독성, 글레이셔 빙점 단계와 이너시아 탑승 전환이다.
- 최신 main 및 Pages를 먼저 확인한다. [B304 세 영웅 검증](./REWORK_HANDOFF.md#b304-램파트캘리버텍톤-정규-2차) · [12개 기준](./AGENTS.md)
- 퀴버 PR #105는 B303 `02c46d6`에서 공개됐다. B304는 램파트 실제 분담 경로, 캘리버 실제 산개 탄도, 텍톤 지면 파쇄와 여진을 구분했다. [재현](./tests/browser_b304.py) · [출시·Pages](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)
- 정규 1차 **70/70**, 정규 2차 **36/70**, 궁극기 분석 **70/70**. 수처·글레이셔·이너시아를 다음 정규 2차에서 검수한다. 후반 51–70 종합 재감사는 증거별로 별도 관리한다. 특정 영웅을 공통 합격선으로 사용하지 않는다.
- 실제 기기, 직접 청취와 장기 PvP는 후속이다. 기존 경량 도구와 자동 검수 근거를 사용한다. 신규 6인 및 추가 경량화는 동결한다.

## B303 이전 기록

# BREACH AI 재개 카드 — B303

- 퀴버 [PR #105](https://github.com/EpicenterGUY/mobile-battle-game/pull/105) 최종 `6bd1d3d`를 검수했다. [CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48180983830) · [인수인계](./REWORK_HANDOFF.md#b303-퀴버-역행-궤도-최종-연출)
- 다음 정규 2차 램파트·캘리버·텍톤. 1차 70/70, 2차 33/70. [12개 기준](./AGENTS.md)과 실제 연속 프레임·회귀·출시 근거를 유지한다. 무기와 전투 역할을 기준으로 각 영웅을 평가한다.
- 신규 6인과 신규 경량화 동결. 기존 탐색·캡처 도구를 활용한다. 최신 원격 main과 실제 배포를 작업마다 확인한다.

## B302 이전 재개 기록

# BREACH AI 재개 카드 — B302 글리프

- 최신 원격 main과 Pages를 다시 확인한다. [루트 지침](../AGENTS.md) · [12개 기준](./AGENTS.md) · [B302 글리프 검수](./REWORK_HANDOFF.md#b302-글리프-정규-1차-완료)
- 글리프 정규 1차로 `cccc13e`에 기존 인장 후보 `df8b3dd`를 통합했다. 열각 총구와 탄도, 결각 범위, 홀 룬 형태, Q의 0.24초 고정 예고와 네 인장, 넉백·사망·리스폰 취소를 확인했다. 공개 상태는 [main 출시·Pages](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)의 실제 SHA를 사용한다.
- 정규 1차 **70/70**, 2차 **33/70**, 궁극기 분석 **70/70**. 다음 정규 2차는 램파트·캘리버·텍톤이다. 후반 51–70 재감사는 모션뿐 아니라 스킬·타격감·FX를 함께 보고, 부족한 경우 스킬·기믹·고유 연출 재설계까지 검토한다. 기존 우수 캐릭터는 선택적 참고/회귀 비교용일 뿐 품질 합격선이나 상한이 아니다. 70인 모두 높은 독립 품질 목표로 평가·개선하며 리퍼 등도 예외 없다. 최신 breach/AGENTS.md 기준을 우선한다.
- 퀴버의 스킬 구성은 사용자 긍정 평가를 보존한다. 기믹은 유지하고 연출 규모감과 임팩트를 다음 별도 검수에서 다룬다. 신규 6인 동결, 추가 경량화 동결. 모션·1대1 도구를 재사용하고 자동화 확장은 일반 GPT의 독립 작업이다.
- B302 전후 실제 288개 조준, 표적 모션 32/64, 252개 모션 연구소 시점, 비대상 전투 77개, 1대1 고정 시드 12경기씩과 네 인장 비교를 기록했다. 실제 단말·직접 청취·장기 PvP는 후속이다. [글리프 전투 검사](./tests/browser_glyph_review.py)

## B302 독립 품질 검수 자동화

- 후보 [#101 모션](https://github.com/EpicenterGUY/mobile-battle-game/pull/101) `e38f7d6`: [CI 48174655667](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48174655667) 대표 64/64·640프레임, 후반 20인 160/160·1600프레임, 관측 좌표/파지 경고 0. 포포 Q는 별빛 0에서 거부, 1을 제공하면 정상 변신하는 조건을 검사 환경에 추가. 런타임 변경 없음.
- 후보 [#103 FX](https://github.com/EpicenterGUY/mobile-battle-game/pull/103) `9348fba`: [CI 48174692853](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48174692853) 대표 48/48·432프레임, 후반 120/120·1080프레임. 관측 cue 없음은 실제 FX 부재를 의미하지 않는다. 두 도구 모두 자동 검수 성공과 실제 미적 승인 분리.
- 후보 [#104 종합 증거](https://github.com/EpicenterGUY/mobile-battle-game/pull/104) `c797a64`: 자체 테스트 통과, 실제 두 CI 산출물 연동은 새 push의 성공 여부를 확인해야 한다. 후보는 미병합. 자료의 15개 품질 항목은 전부 사람 판단 대기이며 후반 종합 재감사 완료는 0/20 유지. 자동화 범위를 무한 확장하지 말고 실제 시각 검수와 램파트·캘리버·텍톤 2차, 후반 20인 개선, 전역 모션 자연스러움으로 전환한다. 기존 캐릭터를 품질 상한으로 삼지 않는다.

## B301 재개·실플레이 기록

- 최신 원격 main, 활성 후보 및 Pages를 다시 확인한다. [루트 지침](../AGENTS.md) · [12개 필수 기준](./AGENTS.md) · [B301 검수 및 인수인계](./REWORK_HANDOFF.md#b301-퀴버-특별-리워크와-후반-재감사-시작)
- 퀴버 특별 리워크 런타임 `4ff00ca`, 비교 main `da8f168`, 후보 분기 `breach-quiver-integration`. 일반 GPT의 자세 `0114e43`과 전투·발사·피격·음향 `073686b`를 통합했다. 반전점과 귀환 목표, Q 단일 반동, 터치·AI 사거리를 맞췄다. 공개 배포는 [GitHub Actions](https://github.com/EpicenterGUY/mobile-battle-game/actions?query=branch%3Amain)에서 실제 SHA와 확인한다.
- B301에서 전체 27/27, 비대상 전투 77개, 실제 양방향 전투 프레임 및 Web Audio 16개 비교, PC·Fold 커버/내부 입력과 B300→B301 설치 갱신을 검증했다. 직접 청취·주관 타격감, 실기기, 장비·레벨·장기 PvP와 난전 전수는 후속이다. [전투 검사](./tests/browser_quiver_combat.py) · [시각·음향 캡처](./tests/browser_quiver_review.py)
- 정규 1차 **69/70**의 글리프, 2차 **33/70**의 램파트·캘리버·텍톤을 이어간다. 글리프 복합 인장 후보 `df8b3dd`의 네 실전 연출·12개 판정 비교를 이어서 검수한다. [글리프 독립 브랜치](https://github.com/EpicenterGUY/mobile-battle-game/tree/breach-glyph-regular-review) 궁극기 코드 분석 **70/70**. 후반 51–70번의 80개 렌더는 초기 선별이고 12개 기준 완료 인원은 0명이다. 글리프·오로라와 램파트·텍톤의 실제 252개 모션 시점을 기준으로 삼는다.
- 모션 평가기는 별도 `breach-motion-integration`(`a21f5a2`)에서 최신 코드와 적용 범위를 확인한다. 568개 보행과 1,120개 정지 지원손 표본을 실제 엔진 두 작업 트리에서 비교했다. [최신 모션 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48127829682) [제작실 PR #95](https://github.com/EpicenterGUY/mobile-battle-game/pull/95)는 main에 병합됐다. 고정 시드 1대1은 다음 독립 자동화 과제다.
- 품질 > 안정성 > 효율 > 경량화 순서. 추가 경량화·대규모 엔진 분할·신규 6인 등록은 동결. `ㄱ`·`ㄱㄱ`·`다음`은 최신 상태를 확인한 뒤 다음 실제 개발·검수를 실행한다. 기존 이력이나 성공한 CI는 해당 SHA의 확인 범위로 읽는다.

## B301 실플레이 피드백 및 자동화
- 사용자 직접 플레이: 퀴버의 스킬 구성은 만족, 이펙트의 규모감·임팩트 부족. 기믹 유지하고 연출(특히 궁극기) 후속 검수. 후반 51–70번에 모션뿐 아니라 스킬 구성·품질 및 이펙트의 완성도 저하가 집중된다는 사용자 지적: 모션 전용 감사가 아닌 12개 기준 전체 재감사 우선. 리퍼·오르빗·오로라를 비교 기준으로 스킬의 개성/연계/활용도/중복, 일반기·궁극기의 규모감/독창성/가독성, 타격·음향, 공격/시전/파지/관절의 실제 연속 프레임을 확인. 좋은 기믹은 유지하고 부족하면 스킬 재설계 허용. 단순 색상·수치·크기 변경만으로 완료하지 않음. 자동 보행 통과와 시각 승인 구분.
- 모션 평가기 PR #98 main 병합 `d9a1dd1`, 후보 CI 48130691071: B301 보행 568/568 screen-pass, 정지·공중 파지 1120개 중 linked 560 screen-pass, no-linked-support-contact 560(해당 접촉 없음; 자연스러움 합격 아님). 통합 후 main CI 48131698290 성공, 전체 출시 CI 48131698344 성공.
- 밸런스 1v1 PR #99 후보 `a79035b`, CI 48131258113 성공: 시드 2개×좌우 4회, 동일 조건 재실행 일치, 퀴버 4승/럽처 0승(평지·AI·첫 처치 표본일 뿐 PvP 밸런스 판정 금지). 최신 B301 기반 PR #100 후보 33412b4 CI 48131986527 성공 후 main 0ff37a8 병합. 다음은 통합 SHA CI 및 시드/거리/역할 표본 확대. 게임 코드 및 수치 변경 없음.

- 코덱스 재투입 권장: 핵심 자동화 통합 및 기존 main 전체 회귀 성공. 한도 절약을 위해 한 번에 글리프 1차 완결을 우선하고 후반 종합 품질 재감사/정규 2차는 별도 배치로 진행. 퀴버 기믹 유지 및 연출 부족 지적 보존. 일반 GPT는 독립 자동화 확장 담당. 추가 경량화 동결. 0ff37a8 통합 자체의 CI는 아직 미확인.

- 사용자 추가 실플레이 피드백: 후반에 집중된 스킬/FX 품질 문제와 별개로 전체 캐릭터의 자세·모션이 여전히 어색하게 느껴짐. 전역 모션 자연스러움 감사 추가: 공통 리그/IK·무게중심/골반·상하체 연동·가속/감속·전환/회수·무기 무게/반동·실루엣을 실제 연속 프레임에서 분석하고 공통 원인과 개별 원인을 분리한다. 대표 한손/양손/근접/사격/특수형 후보를 먼저 비교 검증한 후 70인 회귀 및 개별 고유 모션 보존. 기술적 보행/파지 screen-pass는 자연스러움 승인 아님. 엔진 전면 교체 및 추가 경량화 금지; 독립 후보에서 검증. 후반 51–70 종합 재감사와 정규 리워크 병행 유지. 현 단계는 사용자 관찰 기록이며 원인 미확정.

## 이전 B300 재개 기록

재개 진입점: [루트 AGENTS](../AGENTS.md). 아래는 마지막 확인 기록이며 HEAD/CI는 해당 작업에서만 재확인. 상세 근거·수치·실험 이력은 [압축 전 원본](https://github.com/EpicenterGUY/mobile-battle-game/blob/79b2a7f47d9bb6c400b8c0b992da804e6fec21bf/breach/AI_RESUME.md)과 [이력](./AI_RESUME_HISTORY.md)에 보존.

## 다음 작업
- 사용자 확인: 코덱스 재설정권 이미 사용. B300에서 끊긴 게임 개발 재개가 최우선이며 재설정권 사용 권유/대기 금지. 추가 경량화 및 엔진 분할 동결. 기존 전체 CI 통과를 기반으로 퀴버 검수와 제작 자동화를 병행하며, 실제 조회량/품질 비교는 대표 작업에서만 실시. 3000자는 연성 목표, 기존 품질/출시 승인 유지.
- 우선 퀴버 [#94](https://github.com/EpicenterGUY/mobile-battle-game/issues/94): 발사 FX CI 48111472122, 피격 FX CI 48112874035(c746ffa), 음향 CI 48113990387(073686b) 모두 success. 다음은 최신 main과 후보 분기 차이 확인(22 ahead/65 behind), 실제 시각 캡처·청취·스킬 연계 평가, 전체 통합 회귀. 리퍼·오르빗·오로라 품질 기준. 후보만 수정.
- 정규 리워크: 1차 글리프(69/70), 2차 램파트·캘리버·텍톤(33/70), 궁극기 분석 70/70. 후반 표시 순번 51–70 재감사 유지. 신규 6인 동결.
- 병행 자동화: 제작실 PR #95 main 병합 확인(검토 전용, 자동 AI 호출/엔진 적용 없음). 자동 모션 평가기 후보 80873b12, CI 48104133956 성공, main과 8 ahead/67 behind; 다음은 최신 main과 충돌/회귀 검수 및 퀴버 실제 검수에 활용. 그 뒤 현행 엔진 기반 고정 시드 1v1 자동 밸런스, 3v3/레벨 확대, 통합 개발 관리. 정규 리워크를 기다리게 하지 않으며 검증/승인 생략 금지. [ROADMAP](./ROADMAP.md).

## 활성 후보·근거 (최신 원격 상태 아님)
| 범위 | 마지막 확인 코드/근거 |
|---|---|
| 공개 B300 | bb3bcee; Pages 48090498274 성공 기록, 공개 접근 별도. 27/27·전투92·파지1728·보행568+특수20·시점630. |
| main | ee17c543 설계 문서 기준 이후 AI 작업 규칙 문서 갱신; 실제 HEAD 재조회. |
| breach-quiver-quality-b300 | 0114e43, CI 48108768325 성공. 파지/모션, 162쌍/24 비교 시트 artifact 16189336987; 실제 시각 승인 남음. |
| breach-quiver-combat-b300 | 24215bc CI 48110900457 성공. 발사 FX 1bbd477, 검증 0d6f461; CI 48111472122 성공(0d6f461707fa19029fa56251aebf7d60980ff012). |
| breach-motion-assessment-b300 | 80873b12, CI 48104133956 성공. |
| CI 경량화 / Vite | 세 후보(Vite 63488b73, CI e11f6c59, phase3 c951710) 모두 main 조상, ahead 0. e11f6c59의 48098306515/48097548719 성공 확인. 최신 코드 ae55401 CI 48115273962: typed 생성 JS 일치/빌드·전체 회귀·모션 연구소/오프라인·Vite 브라우저 포함 최종 success. |

## 퀴버 핵심 기믹 (공개 미반영)
Q 실탄 최대 4발, 0.34초 뒤 사수 현재 위치로 역행, 탄당 10.5/12.5 피해, 관통 3·감쇠·엄폐 차단·헤드샷 제외. 정밀 E 첫 실제 HP 감소에서 일반탄 1회 회수. 연사 E 0.12초 간격 3발, 발사 순간 조준, 탄약 일회 예약, 다른 행동 제한 및 사망/리스폰 취소. SHIFT 속도/변질 유지. 정밀 E/Q 실제 총구·탄도 전용 FX 및 연사 발사별 FX. [이전 설계](./QUIVER_REDESIGN.md).
통합 전에 최신 main 회귀, 도감/연구소·변질·장비·팀전·70인, 실제 시각 및 음향 검수. 후보 분기 이력 주의(이전 13 ahead/38 behind).

## 작업 규칙
해당 심볼/호출자·필요 절만 조회; CI SHA별 1회; 일반 메타데이터 3000자 목표. [12개 기준](./AGENTS.md)·[도구](./DEV_START.md)·[배치 이력](./REWORK_HANDOFF.md)·[AI 이전](./AI_PORTABILITY.md). 자동 성공≠A/S 시각 승인. 실기기·장기 대전·장비/레벨·음향/타격감·난전 전수 미검증. 계정 한도 절감 보장 없음. 종료 시 현재 다음 작업/근거/미검증만 갱신하고 이전 카드 고정 링크 보존.

- AI 측정기 `tools/context_meter.py` 추가(cddcd5c): `python breach/tools/context_meter.py --log /tmp/breach-session.jsonl --kind metadata --label status -- python breach/tools/dev.py status`. 작업 단위별 새 로그, source/evidence 별도 분류. 출력·종료코드 보존, 메타데이터 누적 3000자 초과 경고. 로컬 단위 검사 통과; CI/실제 계정 사용량 미측정. CLI 출력용이며 채팅 커넥터는 반환 문자수 별도 집계.

- 퀴버 피격 FX 5c8f743: 실제 HP 감소에만 정밀/연사/왕복 Q별 충돌점 전용 효과. 검사 c746ffa: 왕복 각 1회·정밀 관통·연사 3회·엄폐/실패/보호. CI 마지막 조회 [{"id":48112874035,"name":"Breach Quiver combat experiment","status":"in_progress","conclusion":null}]. 실제 프레임 심미·음향·전체 회귀·공개 통합 미완료.
- AI 조회 도구 `tools/symbol_packet.py` (95cefc6): `--symbol bQTurn --symbol bQVolleyRound --plan-only` 또는 제한된 소스 미리보기. 기존 locate/packet 재사용, 중복 병합·예산 초과 거절, 완전한 함수/호출자는 별도 확인. 테스트 추가 b7b5676, 경로 제한 CI c1cb734. CI 48113473573 성공(c1cb734): 단위 검사와 실제 소스 계획/패킷 smoke 통과. 계정 사용량 미측정.

- 퀴버 음향 후보 5c014f2: 실제 피해 시 왕복/정밀/연사 3단계 음색 분리, 기존 타격 게이트·음량·동시 발음 제한 유지, 왕복 전환/탄약 회수 로컬 피드백. 수치/탄약 규칙 변경 없음. 검사 073686b: 6개 고유 음색, 실제 명중 라우팅, 엄폐/보호/빗나감 배제, 왕복/회수 피드백. CI 48113990387 queued, 청취·시각 승인 및 전체 회귀 미완료. 이전 피격 CI 48112874035 이번 조회 in_progress. 공개 통합 금지.

- 경량화 부작용 감사: 신규 경량화·추가 엔진 분할 잠정 중단. 기존 조회에서 TS/TSX/MTS/CTS 누락 발견, dev.py·hero_index.py 및 TS 검색→패킷 회귀 추가(b7d223d). 게임 런타임 변경 없음. 해당 SHA push CI 조회 시 실행 목록 없음, 통과 미확인. 다음은 이 CI 및 CI 경량화/통합 검증, 대표 작업의 누락·비용 대조. 정규 리워크 우선순위는 코덱스 재개 이후.

- 안정화 2차: TS 조회 CI 48114972688 성공(b7d223d, 단위/실제 소스 smoke). 동일 SHA 출시 회귀 48114972313 실행 중(브라우저 설치 단계 확인). CI 도구 중복 감사: release_packet→ci_release_pair→ci_status 재사용, artifact 별도 역할; 통합/삭제 불필요. 상태 판정에서 빈 단계·실패/미완료 단계가 job 성공으로 가려지면 UNVERIFIED로 처리하도록 보강(ae55401), 단일/쌍 CI 테스트 보강. 해당 SHA CI 조회 [{"id":48115273962,"status":"in_progress","conclusion":null}]; 새 수정 검증 완료 전까지 성공 주장 금지. 다음: 위 CI 확인, Vite/CI 후보 실제 통합 근거 및 대표 작업 비교. 추가 경량화 동결, 게임 코드 변경 없음.

- 안정화 3차: 세 후보는 이미 main 조상이므로 재병합 금지. main의 release-ready.yml은 타입 검사·Vite 빌드·생성 JS 원본 cmp·full profile·연구소/오프라인·Vite dev/preview를 유지한다. 48098306515의 full/연구소/Vite 성공 확인. 48115273962 최신 조회에서 생성 런타임 일치/빌드 성공, full 실행 중, 연구소/Vite 대기. 전체 성공·실기기·계정 사용량은 미확인. 다음은 해당 CI 결과 및 코덱스 인수인계 최종 승인; 추가 모듈화/경량화 및 후보 재병합 금지. 문서만 변경.

- 안정화 4차 및 손상 감사: CI 48115273962(ae55401) 최종 success, 모든 단계 통과. 기존 CI 상태 도구 main 자동 검사 8c05d9a의 48115813526 success. B297(18ebf3f)→B300(bb3bcee) 85개 변경, 삭제 파일 0; B300→8c05d9a 85커밋/31개 변경, 게임 런타임 파일 변경 0. 전체 프로필은 hero standard/browser regression/release notes이며 연구소·오프라인·Vite 별도 통과. 시각·음향·실기기 전수, 실제 AI 계정 절감은 미검증. 추가 경량화 동결; 자동 검증 준비 충족, 코덱스에서 퀴버 후보 검수 및 대표 작업의 정확성/사용량 실측을 우선. 재설정권 이미 사용(사용자 확인), 게임 개발 재개 우선.
