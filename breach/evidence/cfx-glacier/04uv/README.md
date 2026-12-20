# C-FX 04U-V · 글레이셔 Q 검증 신뢰성 보강 보고서

**제작 A 후보 유지. Dot 독립 재검수 대기.** Dot v10 독립 검수 지적에 따라 검증 도구와 초월 Q 가독성 검수만 보강했다. 게임 연출은 고치지 않았다. 04U의 시간 연출과 3타 0.56초 여운은 그대로다. 빨리 감기 통합·배포·병합·최종 등급·보행 후속은 하지 않았다.

|구분|SHA|
|---|---|
|검수 게임 (런타임 불변)|aa17983a4a6ce4859eb57c3f8923d3ae90548321|
|비교 기준 04T|435b6bca5b0e1fda0418b230d3667c4984f52725|
|작업 시작|7bc1fb797277c422a740e3351dd7beb43bb53532|
|델타 도구·계측|2d793c1|
|초월 촬영·전 수명·8인 도구|50446ee|
|문서·증거|이 폴더를 추가한 커밋 (`git log -1 -- breach/evidence/cfx-glacier/04uv`)|

브랜치는 `claude/fervent-carson-29qgla`이고 `breach-b313-c-batch` ffe3a70e의 직계다. 활성 후보 브랜치는 갱신하지 않았다.

## 0. 런타임 불변

stage_candidate.py의 런타임 25개와 fx-b285.html·sw.js, 총 27개 파일이 aa17983a와 바이트 단위로 같다. aa17983a 이후 바뀐 파일은 문서·증거·검사 도구, 그리고 `breach/tests/browser_b313_glacier.py`(읽기 전용 계측 추가)뿐이다.

## 1. 델타 검사 도구 보완

**결함 재현.** 이전 glacier_04u_delta.py는 b258Ult 항목을 (x, y, 각도, r)로 묶었다. 그래서 초월 3타(t150)와 재결빙 4타(t204)처럼 같은 좌표·같은 75px 반경 연출이 하나로 합쳐지고, 첫 발생 틱만 비교됐다. 실제 후보 출력에서 360-QT-1의 4타를 지우거나, 1틱 늦추거나, 3타를 복제해도 이전 도구는 모두 통과시켰다([delta-old-tool-misses.json](delta-old-tool-misses.json)).

**계측.** `browser_b313_glacier.py` 프로브는 이제 생성된 b258Ult 객체와 3타 파편(b319Fracture) 객체마다 기록을 하나씩 남긴다. 기록 항목은 시점, 생성 틱, 좌표, 반경, 수명, 최대 수명, 단계/개수, 제거 틱이다. 객체 동일성으로 추적하고 게임 상태는 바꾸지 않는다. 기존 `--reference` 비교 키는 그대로다.

**새 [glacier_04u_delta.py](../../../tools/cfx/glacier_04u_delta.py)**:
- 양쪽 폴더 모두 예상 72조건(360: 기본+추가 22캐스트, 656·1280: 기본 7캐스트, 좌우 두 방향)과 정확히 같아야 한다. 빈 폴더, 누락, 추가, 손상된 JSON, 필수 키 누락은 거부한다.
- 상태, 필드, 성공, 합류, 연쇄, 라벨 수·겹침, 경고, b258Ult를 뺀 장면 목록, b258Ult를 뺀 모든 기록 행(피해 HP, 위치, 쿨다운, 둔화, 투사체 등)은 정확히 일치해야 한다.
- 연출 기록은 생성 순서대로 하나씩 비교한다. 시점·틱·종류·좌표·반경·단계·개수가 같아야 한다. 수명은 기준 0.40초(파편 0.32초)와 후보의 승인 표(b285-fx.js의 B322_ICE_LIFE/CHIP)만 허용한다. 틱 안 생성 오차도 양쪽이 같아야 한다.
- 표시 지속은 양쪽 모두 `제거 틱 − 생성 틱 = ceil(첫 관측 수명 × 120)`이어야 한다. 기록 끝까지 살아 있는 연출은 그 끝을 넘겨야 한다. 틱마다 기록 행의 b258Ult 개수와 계측의 살아 있는 연출 수가 같아야 한다.
- 일반 Q(Q·QC·QK·QR·QM)는 t30/90/150(r 160/115/75, 단계 1~3/3), QD는 t30만, 초월 QT는 t30/90/150/204(r 160/115/75/75, 단계 1~4/4)를 시점별로 확인한다. 다른 캐스트는 Q 연출 0개여야 한다.

**실제 비교**([delta.json](delta.json)): 435b6bca 대 aa17983a. 72조건 일치, Q 연출 128개를 하나씩 확인했다. QT는 04T 3타 t150→t197·4타 t204→t251, 04U 3타 t150→t202·4타 t204→기록 끝 이후로 분리돼 기록됐다.

**합성 실패 시험**([delta-selftest.json](delta-selftest.json), `--self-test`): 실제 두 출력을 복사해 하나씩 깨뜨렸다. 17개 변형이 모두 거부됐다. 빈 입력, 조건 누락(후보·양쪽), 조건 추가, 손상 JSON, 같은 반경 두 번째 연출 삭제(기록·행 모두 또는 기록만), 발생 지연(QT t204→205, Q t90→91), 중복 연출, 피해 변경(행 HP·상태 HP), 둔화 변경, 경고 변경, 미승인 수명(1타 0.50초), 표시 지속 초과, 파편 누락이다. 변경 없는 04T→04U 쌍만 통과했다.

## 2. 초월 Q 가독성

[glacier_04uv_frames.py](../../../tools/cfx/glacier_04uv_frames.py)는 04S 촬영 장면(적 3명·아군 1명, 215px)에 초월을 켠 QTM을 촬영한다. 화면은 360×840(dpr 3), Fold 접힘 915×412, 펼침 840×760, 저품질+동작 감소 360×840(dpr 1)이다. 각각 아군·적군 시점에서 t140~264를 2틱 간격으로 담았다.

- 8개 조합 모두 기준판·후보의 타격이 t30·87·90·150·204로 같다. 모든 프레임에서 대상 HP·둔화·무장 해제, 활성 경고, 필드, 시전자 동작이 같다([transcend-frames.json](transcend-frames.json)). 차이는 Q 연출과 파편의 표시 기간뿐이다. 상태 아이콘 귀속(b321 태그)은 이 도구로 따로 채집하지 않았다.
- 정지 시트: [360 아군](transcend-360-ally.jpg) · [360 적군](transcend-360-enemy.jpg) · [360 저품질 아군](transcend-360-low-ally.jpg) · [적군](transcend-360-low-enemy.jpg) · [접힘 적군](transcend-fold-cover-enemy.jpg) · [펼침 아군](transcend-fold-inner-ally.jpg). 각 시트는 위 04T, 아래 04U이고 t176·184·192·196·200·204를 담았다. ZIP에는 360 비교 영상(정상·¼속도)이 있다.

**3/4타 범위 밖 파편 (픽셀 수와 거리 구분).** [timing.json](timing.json)은 380px 캔버스에 월드 1px = 캔버스 1px로 그린 값이다.

|지표|04T|04U|
|---|---|---|
|75px 링 바깥 판독 픽셀(불투명도 ≥96)이 있는 틱|0|12틱 (t+31~42)|
|그 면적 최대|0|49 월드px² (t+38). 거리 아님|
|링 밖으로 나간 거리 최대|0|12.5 월드px (t+42). 360 화면 배율 0.6에서 7.5 CSS px, 접힘 1.06에서 약 13 CSS px|
|t+43 이후 링 밖 픽셀|0|0 (3/4 연출 제거 t+52 = t202)|
|재결빙 4타|t+54 (t204)|t+54 (t204)|

정리하면 04U에서는 마지막 외곽 파편(t+42) 이후 t+43~53의 11틱(약 0.09초) 동안 활성 75 경고선만 남고, 그 뒤 t+54에 재결빙이 온다. 실제 프레임에서 t+34 무렵 파편은 경고선 위·바깥의 작은 마름모 조각으로 떨어진다. 적군 시점에서는 조각이 청색, 위험선은 적색 점선이라 색으로도 구분된다. 프레임 검토상 이 조각을 위험선으로 읽을 형태(호·연속선·채움)는 없었다. 다만 **같은 반경의 다음 경고가 활성인 동안 링을 넘는다**는 점은 사실이므로 Dot 판단 항목으로 남긴다. 3타 추가 피해 파편(b319)은 t+53(t203)까지 대상 발밑에서 사라지며 링 안쪽이다. 저품질·동작 감소와 적군 시점의 측정값은 일반과 같다.

**수정 제안 (미적용).** 비최종 3/4타에서는 조각의 수평 비행을 링 안으로 제한하거나(x 속도를 `(r - |x|)/남은 시간` 이하로), 조각 불투명도를 해제 45% 지점부터가 아니라 해제 시작부터 줄인다. 4/4·3/3 최종타의 조각 낙하는 유지한다.

**04U 보고서 정정.** 04U는 "1·2타의 다음 범위 밖 띠가 t+24 전에 사라진다"고 썼다. 이는 정점 대비 2% 이상 기준일 때만 맞다. 그 아래의 작은 잔여는 남는다. 1타는 t+36까지 최대 24 월드px², 링 밖 최대 22.5px다. 2타는 t+43까지 최대 52px²이고, t+26 이후 링 밖 거리는 8.5px다. 04T는 t+25에 끝났다. 소진 바닥을 결정 불투명도의 절반으로 붙잡은 결정(흔들림 0 회복)의 비용으로 보인다. 제안(미적용): 붙잡은 바닥을 다음 반경 안쪽으로 자르거나, 다음 반경 밖 부분만 원래 0.40초 감쇠를 따르게 한다.

**전 수명 레이어**([layers-life.json](layers-life.json) · [04T](layers-life-04t.json), [glacier_04uv_layers.py](../../../tools/cfx/glacier_04uv_layers.py)). 7개 단계/개수 × 일반·저품질 × 아군·적군 색, 실제 수명의 모든 틱을 검사했다. 전경 레이어 잉크 0, 뒤+앞 합성과 한 번에 그린 결과 불일치 0, NaN 좌표 0, 예외 0이다. 3타 결정 꼭대기가 반경+3px 위로 솟는 기존 현상(04T 36틱, 최대 448px²)은 04U에서 57틱·453px², 3/4는 43틱·468px²로 길어졌다.

**전 수명 접점.** glacier_d03.py는 D-03 단언을 모두 통과했다. QM 피해 t30·87·90·150, t90 무장 해제 3명과 연결, t150 연결 0·파편 3이다. glacier_contact.py 7조건도 04T와 같다([contact.json](contact.json)). 초월 t204 타격은 위 전투 기록과 델타 검사에 포함된다.

**전 수명 흔들림**([motion-life.json](motion-life.json), [glacier_04uv_motion.py](../../../tools/cfx/glacier_04uv_motion.py)). 기존 조사를 Q만, 0~270틱, 초월 포함으로 늘렸다.

|vshake (기준: 04T + 0.15)|04T|04U|
|---|---|---|
|일반 4틱 / 2틱|0.10 / 0.02|0.06 / 0.02|
|초월 4틱 / 2틱|0.09 / 0.02|0.06 / 0.03|

모두 기준 이내다. 04T의 b258Ult 반전 1회(4틱)는 사라졌다. 초월 2틱에서는 4/4 재결빙 꼬리(t+62 부근)에 3.1px 반전 1회가 새로 생겼다. 조각이 바닥에 닿고 균열이 식는 시점이다. 층 전체 shake(겹친 연출을 합친 값, 기준 아님)는 일반 4틱 0.40→0.83, 초월 4틱 0.35→0.68로 올랐다. 겹치는 시간이 길어졌기 때문으로 보고 인스턴스별 vshake와 구분해 기록한다.

## 3. 대표 8인 렌더 간헐성

**원인 확인.** 프로브가 크롭 전에 부르는 render()는 `visualDensity = frameDensity(...) = max(b124zPerf.level, ...)`를 쓴다. b124zPerf.level은 b124zSample이 실제 프레임 비용(performance.now)으로 올리는 적응형 품질 단계다. 페이지 로드와 연습 시작 프레임이 무거우면 1이 된다. 단계 1(밀도 1)에서만 캘리버 B·S·E 6개와 이너시아 E 2개 크롭이 달라진다.

기준판 435b6bca끼리, 모드별 6회 페이지 로드로 확인했다([iso8-investigation.json](iso8-investigation.json)):

|조건|불일치 크롭|
|---|---|
|그대로|같은 8개(각 2가지 변형)|
|Math.random 로드 시 고정|같은 8개|
|Date.now만 고정|같은 8개|
|performance.now만 고정|0|
|performance.now+Date.now 고정|0|
|캘리버·이너시아를 뒤로 이동|0 (6회. 단계가 우연히 모두 0이었을 수 있어 근거로 쓰지 않음)|
|렌더 직전 단계 기록|6회 중 3회 단계 0·밀도 0, 3회 단계 1·밀도 1|
|렌더 직전 단계 0 고정|0|

**도구 보완.** [glacier_04uv_iso8.py](../../../tools/cfx/glacier_04uv_iso8.py)는 렌더 직전에 level·hot·cool을 0으로 고정한다. 고정 전에 발견한 단계도 기록해 흔들린 실행을 숨기지 않는다. 결과([iso8.json](iso8.json)): 기준판끼리와 기준판 대 후보를 3회씩, 6회 비교 모두 48/48이다. 2회차 기준판 실행 중 단계가 0→1로 바뀐 것이 기록됐지만 고정으로 영향이 없었다. 성공한 실행만 고르지 않았다. 고정 없는 이전 결과(40/48 2회 포함)는 04U 기록에 그대로 둔다.

**남은 도구 신뢰성 위험 (미해결).** render()를 직접 부르는 다른 검수 프로브(glacier 촬영, b312 동작 조사, browser_b313_glacier 프레임 이미지)도 같은 적응형 단계의 영향을 받을 수 있다. 전투 판정·델타 비교는 화상과 무관하므로 영향이 없다. 공용 프로브에 같은 고정을 넣을지는 별도 승인 항목으로 남긴다. 게임의 적응형 품질 동작 자체는 정상 기능이며 바꾸지 않았다.

## 4. 회귀·보존

- 로컬 full 27/27, HEAD 50446ee7, dirty=false([full.json](full.json)).
- 공개 B312 5f67d39c 대비 피해 206/206 동일.
- 전투 72조건은 위 델타 검사로 확인했다.
- 원격 CI는 이 브랜치에 후보 워크플로가 없어 실행 0건이다. CI 정책은 바꾸지 않았다.
- 실기기 Fold7, 청취, 장시간 실전, 원격 브라우저는 미검증이다.
- 기존 대기열을 그대로 둔다: F-01 동작 감소 적중 차이, B290 간헐 실패, 서비스 워커 재연결, 360px 난전 무기 가림, 보행·관절(C-RETURN 02), C-FX 05, D-04·05, 진행 승인 이력.

## 5. Dot 재검수 요청

1. 3/4타 외곽 조각(t+31~42, 링 밖 ≤12.5 월드px)이 같은 반경 재결빙 경고와 혼동되는지, 위 수정 제안이 필요한지.
2. 1·2타 잔여(t+25~43, 링 밖 ≤22.5/8.5 월드px)가 다음 경고와 혼동되는지.
3. 초월 4/4 꼬리 3.1px 반전과 층 단위 shake 증가가 체감되는지.
4. 새 델타 검사와 합성 실패 시험이 Dot v10 지적 범위를 다 덮는지.

## 재현

저장소 루트에서 REF=435b6bca 체크아웃, PUB=5f67d39c 체크아웃. Python Playwright 1.56, `/usr/bin/chromium`(Chromium 158).

```sh
out=$(mktemp -d)
python3 breach/tests/browser_b313_glacier.py --root "$REF" --out "$out/base"
python3 breach/tests/browser_b313_glacier.py --out "$out/new"
python3 breach/tools/cfx/glacier_04u_delta.py "$out/base" "$out/new" "$out/delta.json"
python3 breach/tools/cfx/glacier_04u_delta.py --self-test "$out/base" "$out/new" "$out/selftest.json"
python3 breach/tools/cfx/glacier_04uv_frames.py "$REF" "$out/t-ref" mobile cover inner low
python3 breach/tools/cfx/glacier_04uv_frames.py . "$out/t-new" mobile cover inner low
python3 breach/tools/cfx/glacier_04u_timing.py "$REF" "$out/timing-04t.json"
python3 breach/tools/cfx/glacier_04u_timing.py . "$out/timing.json"
python3 breach/tools/cfx/glacier_04uv_layers.py "$REF" "$out/layers-04t.json"
python3 breach/tools/cfx/glacier_04uv_layers.py . "$out/layers.json"
for t in "" --transcend; do for i in 4 2; do
  python3 breach/tools/cfx/glacier_04uv_motion.py $t -- --root "$REF" --only 38 --full --every $i --out "$out/ref$t-$i"
  python3 breach/tools/cfx/glacier_04uv_motion.py $t -- --only 38 --full --every $i --out "$out/new$t-$i"
done; done
python3 breach/tools/cfx/glacier_d03.py "$out/d03"
python3 breach/tools/cfx/glacier_contact.py --reference "$REF" --out "$out/contact.json"
python3 breach/tools/cfx/glacier_04uv_iso8.py "$REF" . "$out/iso8.json" --runs 3
python3 breach/tests/browser_b309_lens_compare.py --set b313 --damage --reference "$PUB" --out "$out/damage"
python3 breach/tools/dev.py verify --profile full --out "$out/full"
```

간헐성 조사 모드(asis·seed·clock·perf·date·순서·단계 기록·고정)는 같은 tecton_isolation 프로브에 초기화 스크립트나 렌더 직전 한 줄만 바꿔 6회씩 실행했다. 결과는 iso8-investigation.json에 있다.
