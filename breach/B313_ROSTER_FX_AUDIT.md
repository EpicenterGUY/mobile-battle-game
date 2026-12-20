# B313 70인 이펙트 종합 재감사

2026-12-13 · 후보 `breach-b313-fx` · 최초 조사 코드 `953735f14a862eac3a1a09e0b20b42e546f85300` · [촬영 조건과 재개 방법](evidence/b313-roster/README.md) · [버튼별 관측 시점 CSV](evidence/b313-roster/progress.csv)

**70/70명, 280/280동작의 화면 표본을 대조했다.** 화면 한정 임시 등급은 S 10명, A 24명, B 24명, C 9명, D 0명, 미검증 3명이다. [품질 기준](HERO_QUALITY_STANDARD.md#70명-공통-이펙트-비교)의 전체 검수는 진행 중이다. 승인 대기, 기존 승인 수 유지.

[1차 독립 시각 평가](B313_REVIEW_8.md)는 S 후보 3명(리퍼·텟센·글레이셔), 재검수 반영 A+ 3명(메리디언·밴티지·캘리버), A 2명(케른·배너렛)이다. 위 70인 기술·화면 표본 등급, 실기기 평가, 사용자 승인은 각각 별도다. [캘리버 국소 보완](evidence/b313l/README.md)은 독립 A → A+로 확인했다. 실기기 압력 판독은 미검증이다.

[리코셰 29](evidence/b313o/README.md) 제작 C → S 후보, 설계 B, 독립·실기기 미검증. 모노리스 제작 S 후보·독립 A+ 잠정 마감. 심층 후보 8명. 자동 진행 보류.

## 캐릭터별 S 후보 완성제

[품질 기준과 장기 단계](HERO_QUALITY_STANDARD.md) · [리퍼 S 후보 근거](evidence/b313f/README.md). **리퍼 19 → 텟센 64 → 메리디언 31 → 글레이셔 38 → 밴티지 13 → 캘리버 35 → 모노리스 60**. 한 명씩 설계를 사전 분류하고 FX가 S 후보에 도달할 때까지 다음 순번을 열지 않는다. 기술 회귀와 실기기·사용자 승인은 별도다.

리퍼 19와 [텟센 64](evidence/b313g/README.md)는 모두 설계 A 유지형, FX **S 후보**다. 텟센은 `336426b4`에서 접힌 평타·E의 직선과 펼친 쓸기, 실제 핀을 축으로 한 개폐, 혼전 끝선과 피해 숫자를 판독했다. [연속 9틱](evidence/b313g/sequence.jpg) · [커버 난전](evidence/b313g/canvas-360.jpg). 케른·배너렛을 포함한 임시 S 9/70, 새 기준 심층 판독 7/70·S 후보 7/70이다. 실기기·소유자 최종 승인 대기. 모션·설계·종합 S는 별도다.

[메리디언 31](evidence/b313h/README.md) C → **S 후보** · `985cd14a` · 설계 A 유지형. [적중](evidence/b313h/contact.jpg)과 [4층 혼전](evidence/b313h/yard.jpg) 확인.

[글레이셔 38](evidence/b313i/README.md) C → **S 후보** · `96e45f50` · 설계 A 유지형. [시차와 접점](evidence/b313i/contact-360.jpg) · [초월과 조건부](evidence/b313i/kit.jpg) · [템페스트 혼전](evidence/b313i/QM-360.jpg).

[밴티지 13](evidence/b313j/README.md) C → **S 후보** · `d8588460` · 설계 A 유지형. [총구와 양손 복귀](evidence/b313j/rig.jpg) · [정밀·표식 소비](evidence/b313j/contact.jpg) · [혼전](evidence/b313j/mixed.jpg). [B305 모로우 검사 실패](evidence/b313j/b305.md)는 기준판에서 재현됐으며 별도 추적한다.

[캘리버 35](evidence/b313k/README.md) C → **S 후보** · `32f6e625` · 설계 B 부분 리워크형. [밀폐와 분사](evidence/b313k/chamber.jpg) · [접점](evidence/b313k/contact.jpg). [8인 중간 검수](B313_REVIEW_8.md) 후 추가 FX 제작 보류.

[모노리스 60](evidence/b313m/README.md) C → **S 후보** · `3461db58` · 설계 B 부분 리워크형. [기존 화면](evidence/b313-roster/1280/60.jpg) · [거치](evidence/b313m/mount.jpg) · [관통](evidence/b313m/cover.jpg) · [급반전](evidence/b313m/turn.jpg). [독립 시각 검수](evidence/b313n/README.md) **A → A+** · `da9a58a3`. [동일 배율 팔꿈치·파지](evidence/b313n/body-1280-png.png), [발판·4인 귀속](evidence/b313n/team-360-png.png), [안정도·탄종](evidence/b313n/meter.png) 보완. 수직 조준의 팔 겹침, 동시 발사 귀속, 실기기 판독과 사용자 최종 승인은 남았다. 표의 S는 제작 측 등급이다. 다음 인물은 사용자 검토 후 정한다.

## 진단 후 1차 갱신 이력

[리퍼·텟센 전후 증거](evidence/b313d/README.md) · `218cb80dd1809551b392c2adf3822d608b1454c0`. 19와 64만 재평가했다. 19는 C → B, 64는 B → A다. 나머지는 최초 조사 결과를 유지한다. 맨 위 CSV는 최초 조사 시점의 기록이다. 두 영웅의 즉발 피해는 [추가 판독](evidence/b313d/1280.json)을 우선한다. 당시 묶음 순서는 아래 이력으로 보존한다.

## 최초 진단 대기열 이력

|차례|단위|재현한 편차와 다음 확인점|
|---|---|---|
|1 · 후보 수정|리퍼 19 · 텟센 64|두 영웅의 S/E를 수정했다. 평타와 Q의 캡처는 동일하다. 커버에서 리퍼 E와 피해 숫자 겹침, 텟센 E 끝의 난전 가독성을 확인한다.|
|2|메리디언 31 · 글레이셔 38|E와 Q의 실루엣 중복. 메리디언의 삼각 착점, 글레이셔의 눈꽃이 Q에도 반복된다. 360에서 글레이셔 Q 후반에도 숫자 아래 눈꽃이 남는다. 효과가 적용되는 단계마다 방향과 재질이 바뀌는지 본다.|
|3|밴티지 13 · 캘리버 35 · 모노리스 60|PC 평타 HP 감소 t0·2·4. 패럴랙스의 관측점과 비교하면 짧은 섬광 뒤 발사 주체를 추적하기 어렵다. 먼저 총구·접점·반동 복귀를 매 틱 대조하고 장거리와 강화탄도 재현한다.|
|4|리코셰 29 · 포지 09|첫 표적만 있는 조건에서 Q가 짧게 끝난다. 벽 도탄과 설치물 연계를 먼저 촬영한 뒤 궤적과 후속 반응의 수정 필요성을 결정한다.|
|5|폴라리스 06 · 크로노스 12 · 오르빗 15|여러 기술의 원형 중심과 경계가 한 덩어리로 보인다. 팀 범위선은 보존하고 극성·시간·공전이 각각 어떻게 변하는지 확인한다.|
|6|수처 37 · 비탈리스 49 · 베스퍼 27|S와 넓은 지원기에서 꽃·십자·둥근 표식이 겹친다. 이동 중인 수혜자가 여럿일 때 전달 경로와 종료 반응을 확인한다.|
|7|핼버드 43 · 밸러스트 46|평타 이후 부채꼴 날과 방사 침의 반복. 실제 도끼 끝과 추의 무게 이동을 먼저 표시한다.|
|별도 재현|풀크럼 44 · 인터셉트 56 · 에스크로 57|각각 후속 사격, 적탄 진입, 계약 이후 정산까지 녹화하고 등급을 정한다.|
|B 후속|럽처 01 · 배라지 22 · 업드래프트 32|기존 장시간 샘플을 이어서 지점 경계 중첩과 E/Q 구분을 본다. A인 배라지는 비교용이다.|

위 비교군은 유사성 검수용이다. 앞 네 명 이후에도 한 명씩 진행한다.

## 최초 조사 판독 범위

- 실제 Chromium에서 PC 일반 우향 시전자, Fold 내부 저품질 우향 표적, 커버 저품질 좌향 표적과 인물 중첩을 촬영했다. 각 동작의 PC 대표 5컷과 내부 1컷·커버 2컷을 나란히 읽고 일부 동작은 추가 시점도 확인했다. 16 평타는 보충본을 사용했다. 모든 저장 컷과 방향·시점·품질의 모든 조합을 확인한 것은 아니다.
- 평타는 같은 사거리에서 무기와 섬광의 위치, 회수와 접점이 남는 시간을 비교했다. 54·55는 [3차 전후 비교](evidence/b313c/README.md)의 실제 망치 끝과 t22·23 근거를 재사용했다. 나머지 68명의 정확한 궤적·판정 동기, 모든 영웅의 장시간 효과 종료·실기기·실전 난전은 이번 전수 검사에서 미검증이다. HP 감소 시점은 탐색용이며 즉발 스킬은 누락될 수 있다.
- Q는 표본 안에서 준비→변형→효과→잔류를 일반기와 비교했다. [1차](evidence/b313/README.md)의 럽처 지연 폭발, [2차 난전](evidence/b313b/360-crowd.jpg)의 위버·블룸·미라지, [기존 움직임](B312_MOTION_AUDIT.md)과 [형태](B312_SKILL_SHAPE_AUDIT.md), [평면성](B309_FX_FLATNESS_RANKING.md) 기록을 참고했다. 루베르의 결정 성장·분해와 세라프의 빛기둥·깃털처럼 단계마다 기능이 다른 형상을 보존한다.
- S는 현재 화면과 기존 반복 검증에서 보존할 기준작, A는 관찰 범위에서 강점 유지, B는 국소 편차, C는 복수 동작의 편차, D는 구조 재설계 대상이다. 미검증은 핵심 반응이 빠진 경우다. 모두 시각 진단용이며 결함 후보의 우선순위만 정한다. 기본 브라우저 회귀와 파일 검사는 통과했다. 전투 수치 전후 회귀는 게임 코드 변경이 없어 재실행하지 않았다.

## 현황표

19·64·31·38·13은 심층 검수 결과다. 이름은 PC 장면, 커버와 내부는 각 저품질 장면이다. 비교 열은 평타 대조 상대 번호다. t는 PC 주 표적의 첫 HP 감소 관측 틱이다. 각 칸은 보존점 또는 재검할 문제와 개선 제안이다. 숫자나 짧은 발동 시간만으로 감점하지 않았다.

|영웅|커버·내부|등급|비교|평타|S|E|Q|
|---|---|---|---|---|---|---|---|
|[01 럽처](evidence/b313-roster/1280/01.jpg)|[커버](evidence/b313-roster/360/01.jpg) [내부](evidence/b313-roster/656/01.jpg)|B|22|t4 · 총구와 짧은 불꽃 유지|넓은 예고 안 걸쇠 작음, 잠금 순서 강조|중심부 분해 유지|폭발 뒤 다음 원과 겹침, 파열 방향 분리|
|[02 템페스트](evidence/b313-roster/1280/02.jpg)|[커버](evidence/b313-roster/360/02.jpg) [내부](evidence/b313-roster/656/02.jpg)|A|19|t17 · 휘두름 끝 초승달 보존|평타와 같은 호, 역풍 회수 추가|가로 관통 잔상 유지|양 날 합류 보존, 끝바람 분리|
|[03 세라프](evidence/b313-roster/1280/03.jpg)|[커버](evidence/b313-roster/360/03.jpg) [내부](evidence/b313-roster/656/03.jpg)|A|18|t4 · 작은 섬광에 깃 끝 연결|기둥과 낙하 칼 유지|S와 외곽 동일, 칼이 갈라지는 순서 구별|낙주 뒤 바닥 깃 살리기|
|[04 이지스](evidence/b313-roster/1280/04.jpg)|[커버](evidence/b313-roster/360/04.jpg) [내부](evidence/b313-roster/656/04.jpg)|B|34|t6 · 짧은 돌진 끝 방패 접점 강조|전진 방벽 유지|제자리 호가 정체, 판 접기|겹방패가 S와 비슷해 순차 맞물림|
|[05 볼트](evidence/b313-roster/1280/05.jpg)|[커버](evidence/b313-roster/360/05.jpg) [내부](evidence/b313-roster/656/05.jpg)|B|13|t1 · 즉발 섬광에 전도 흔적|화살 촉 유지|작은 전류가 묻힘, 지그재그 분기|코일 전진 유지, 방전 결말 보강|
|[06 폴라리스](evidence/b313-roster/1280/06.jpg)|[커버](evidence/b313-roster/360/06.jpg) [내부](evidence/b313-roster/656/06.jpg)|C|15|t6 · 직선탄에 극성 잔광|고정 조준선에 극 이동|원판 축소 대신 극 전환|겹원 위주, 양극 수렴 후 튕김|
|[07 셰이드](evidence/b313-roster/1280/07.jpg)|[커버](evidence/b313-roster/360/07.jpg) [내부](evidence/b313-roster/656/07.jpg)|B|68|t13 · 얇은 베기 끝 보강|잔영과 찌르기 유지|템페스트 S와 닮은 호를 그림자로 절단|원 안 본체 묻힘, 잔영 교대 강조|
|[08 위버](evidence/b313-roster/1280/08.jpg)|[커버](evidence/b313-roster/360/08.jpg) [내부](evidence/b313-roster/656/08.jpg)|B|37|t5 · 얇은 실 끝 매듭 강조|수평선 당김을 굴곡으로|북 이동 보존|교차면과 이동 북 보존, 난전 교점 대비 재검|
|[09 포지](evidence/b313-roster/1280/09.jpg)|[커버](evidence/b313-roster/360/09.jpg) [내부](evidence/b313-roster/656/09.jpg)|C|51|t3 · 작은 탄착에 쇳가루 연결|톱니 표식 정체, 이 맞물림|착탄 원을 단조 자국으로|S 두 개처럼 보임, 가열과 탈형 구분|
|[10 미라지](evidence/b313-roster/1280/10.jpg)|[커버](evidence/b313-roster/360/10.jpg) [내부](evidence/b313-roster/656/10.jpg)|A|25|t4 · 짧은 반사면 보강|표식 안 반사 방향 강조|단일 탄에 굴절 꼬리|분신 판 전개와 분쇄 유지|
|[11 이그니스](evidence/b313-roster/1280/11.jpg)|[커버](evidence/b313-roster/360/11.jpg) [내부](evidence/b313-roster/656/11.jpg)|B|22|t7 · 화염 꼬리 유지|평타와 닮아 불씨 분리|부채꼴 불길의 끝 시차|외곽 불꽃 정체, 안으로 번지는 화선|
|[12 크로노스](evidence/b313-roster/1280/12.jpg)|[커버](evidence/b313-roster/360/12.jpg) [내부](evidence/b313-roster/656/12.jpg)|C|70|t4 · 짧은 탄에 시간차 잔상|평타와 구별할 지연상|본체 겹원에 역회전 눈금|큰 시계 안 작은 원 반복, 바늘 정지와 되감기|
|[13 밴티지](evidence/b313j/README.md)|[커버](evidence/b313j/compare-360.jpg) [내부](evidence/b313j/compare-656.jpg)|S|52|620px t30 일반탄과 집중탄 분리·정밀 이중 꺾쇠|t28 관통선·약점 소비·반동 복귀|t39 조리개 수축·실적중 후 재입력|t25 눈금과 금속판 개방. 초월은 685px에서 t28 직격·t65 잔향. FX 후보|
|[14 그레이븐](evidence/b313-roster/1280/14.jpg)|[커버](evidence/b313-roster/360/14.jpg) [내부](evidence/b313-roster/656/14.jpg)|B|36|t21 · 무기 상승과 충격 유지|예고 뒤 내려찍는 접점 추적|바퀴 분해 보존|겹원보다 방사 날 파손 차례 강조|
|[15 오르빗](evidence/b313-roster/1280/15.jpg)|[커버](evidence/b313-roster/360/15.jpg) [내부](evidence/b313-roster/656/15.jpg)|C| 6|t5 · 위성탄 꼬리 구부리기|연속 구체 간 속도차|바퀴가 그레이븐 E와 유사, 공전축 경사|겹원 대신 궤도 이탈과 재진입|
|[16 아크라이트](evidence/b313-roster/1280/16.jpg)|[커버](evidence/b313-roster/360/16.jpg) [내부](evidence/b313-roster/656/16.jpg)|B|69|t41 · t38 활시위 해제와 t41 착점 유지 [PC](evidence/b313-roster/bow/1280/16.jpg) [커버](evidence/b313-roster/bow/360/16.jpg) [내부](evidence/b313-roster/bow/656/16.jpg)|연속 화살 간격 강조|S와 같은 수평 사출, 갈래 구분|수직 줄과 원 고정, 순차 낙하|
|[17 탈론](evidence/b313-roster/1280/17.jpg)|[커버](evidence/b313-roster/360/17.jpg) [내부](evidence/b313-roster/656/17.jpg)|B|43|90px 미관측 · 55px 창끝 명중 유지 [PC](evidence/b313-roster/close/1280/17.jpg) [커버](evidence/b313-roster/close/360/17.jpg) [내부](evidence/b313-roster/close/656/17.jpg)|돌진과 창날 유지|작은 찌르기 회수 강조|S와 같은 첫 돌파, 귀환 교차 흔적|
|[18 오로라](evidence/b313-roster/1280/18.jpg)|[커버](evidence/b313-roster/360/18.jpg) [내부](evidence/b313-roster/656/18.jpg)|B| 3|t4 · 짧은 백색 접점 분광|다각면 팽창에 굴절 순서|수평 전류 유지|위버 X와 구별할 광막 접힘|
|[19 리퍼](evidence/b313f/README.md)|[커버](evidence/b313f/return-360.jpg) [내부](evidence/b313f/return-656.jpg)|S|50|t18 교대 얇은 날 유지|t19~23 실제 날끝에 수렴|t0 역베기·영혼 회수 유지|t103~111 표적명·연결선, 교차 절단과 초월 보존. FX 후보|
|[20 벡터](evidence/b313-roster/1280/20.jpg)|[커버](evidence/b313-roster/360/20.jpg) [내부](evidence/b313-roster/656/20.jpg)|B|40|t3 · 황색 선에 꺾임 표시|조준 괄호 이동 유지|이동 후 출발점 잔상|화살표 몰림, 경로를 따라 순차 점화|
|[21 넥서스](evidence/b313-roster/1280/21.jpg)|[커버](evidence/b313-roster/360/21.jpg) [내부](evidence/b313-roster/656/21.jpg)|A|30|t6 · 점탄에 송신 꼬리|착지 드론 보존|육각 전개 유지|연결선과 바닥 광선 보존, 밀집 시 드론 윤곽|
|[22 배라지](evidence/b313-roster/1280/22.jpg)|[커버](evidence/b313-roster/360/22.jpg) [내부](evidence/b313-roster/656/22.jpg)|A| 1|t4 · 탄착 불꽃 유지|작은 지점 신호에 말뚝 그림자|바닥 솟구침 보존|지점별 예고와 파열 유지, 경계 겹침 점검|
|[23 오닉스](evidence/b313-roster/1280/23.jpg)|[커버](evidence/b313-roster/360/23.jpg) [내부](evidence/b313-roster/656/23.jpg)|B|41|90px 미관측 · 55px 접점에 파쇄 강조 [PC](evidence/b313-roster/close/1280/23.jpg) [커버](evidence/b313-roster/close/360/23.jpg) [내부](evidence/b313-roster/close/656/23.jpg)|돌파 잔상 유지|보호면 접힘 강조|오르빗과 유사한 바퀴를 흑석 쐐기로|
|[24 칸토르](evidence/b313-roster/1280/24.jpg)|[커버](evidence/b313-roster/360/24.jpg) [내부](evidence/b313-roster/656/24.jpg)|A|30|t5 · 작은 음탄 유지|바닥 오선 출현에 위상차|파동 진행 유지|음표 상승과 악보 물결 보존|
|[25 케스트럴](evidence/b313-roster/1280/25.jpg)|[커버](evidence/b313-roster/360/25.jpg) [내부](evidence/b313-roster/656/25.jpg)|A|10|t3 · 짧은 피격에 깃 잔상|상승과 사출 유지|사선 분기 보존|공중 이탈로 잘림, 착지까지 추적|
|[26 맨티스](evidence/b313-roster/1280/26.jpg)|[커버](evidence/b313-roster/360/26.jpg) [내부](evidence/b313-roster/656/26.jpg)|B|42|t5 · 연두 날 궤적 유지|원형 끝날에 회전차|접힌 삼각날 펼침 강조|양측 협공 유지, 합류점 선명화|
|[27 베스퍼](evidence/b313-roster/1280/27.jpg)|[커버](evidence/b313-roster/360/27.jpg) [내부](evidence/b313-roster/656/27.jpg)|C|37|t5 · 작은 탄에 분열 꼬리|둥근 표식 안 변화 부족, 맥동 전달|S와 유사, 외피가 감싸도록|점선과 띠 사이 진행체 강조|
|[28 앵커](evidence/b313-roster/1280/28.jpg)|[커버](evidence/b313-roster/360/28.jpg) [내부](evidence/b313-roster/656/28.jpg)|A|54|t26 · 묵직한 호 유지|원 안 닻 박힘을 지면 균열로|바닥 사슬 보존|사슬 들림과 낙하 유지|
|[29 리코셰](evidence/b313o/README.md)|[커버](evidence/b313o/team360.jpg) [내부](evidence/b313o/team656.jpg)|S|48|직사·반사 분리|장전·벽 차단|분열·집중 관통|3·5발 교차, 동료 완전 중첩 보류|
|[30 릴레이아](evidence/b313-roster/1280/30.jpg)|[커버](evidence/b313-roster/360/30.jpg) [내부](evidence/b313-roster/656/30.jpg)|A|21|t5 · 쌍구체 보존|연결 마디 유지|S와 닮은 바닥선에 전송 방향|중계선 분기 유지, 난전 송수신 대비|
|[31 메리디언](evidence/b313h/README.md)|[커버](evidence/b313h/yard.jpg) [내부](evidence/b313h/Q-656.jpg)|S|52|235px t10·고지 t14 실제 코일 탄착|상승 측량대·하강 받침·수평 접이자|t33 세 착점과 수평 충격|t45·69·93 층별 축 이동, 초월 t117 금빛 절정. FX 후보|
|[32 업드래프트](evidence/b313-roster/1280/32.jpg)|[커버](evidence/b313-roster/360/32.jpg) [내부](evidence/b313-roster/656/32.jpg)|B|18|t4 · 공기 꼬리 유지|상승 점선 아래 기류 연결|얇은 벽 유지, 바닥 바람 방향|E와 비슷한 경계 안 소용돌이 높이차|
|[33 래티스](evidence/b313-roster/1280/33.jpg)|[커버](evidence/b313-roster/360/33.jpg) [내부](evidence/b313-roster/656/33.jpg)|A|21|t4 · 쌍발 흔적 유지|기둥 조립 보존|가로 격자 확장 유지|아치와 수직 벽 보존, 난전 뒤쪽 기둥 대비|
|[34 램파트](evidence/b313-roster/1280/34.jpg)|[커버](evidence/b313-roster/360/34.jpg) [내부](evidence/b313-roster/656/34.jpg)|B| 4|t0 · 방패 접촉 유지|전진 방패열 유지|보호 원에 판 잠금|이지스와 유사, 바깥 장갑부터 체결|
|[35 캘리버](evidence/b313k/README.md)|[커버](evidence/b313k/compare-360.jpg) [내부](evidence/b313k/compare-656.jpg)|S|13|620px t47 압력창과 짧은 심|t44 가는 절단면·명중 후 밀폐|162px t7 충격과 조건부 후퇴|620px 열린 t40 산개, 162px 밀폐 t7 분사 및 엄폐 절단. FX 후보|
|[36 텍톤](evidence/b313-roster/1280/36.jpg)|[커버](evidence/b313-roster/360/36.jpg) [내부](evidence/b313-roster/656/36.jpg)|A|54|t22 · 망치 호와 충격 유지|축 신장 보존|다지 갈래 회수 강조|지면 들림 후 균열 잔류 보강|
|[37 수처](evidence/b313-roster/1280/37.jpg)|[커버](evidence/b313-roster/360/37.jpg) [내부](evidence/b313-roster/656/37.jpg)|C|49|t5 · 녹색 투사에 실 꼬리|꽃형 문양을 봉합선으로 연결|방어 원 안 매듭 이동|S 확대처럼 보여 교차 봉합과 풀림|
|[38 글레이셔](evidence/b313i/README.md)|[커버](evidence/b313i/compare-360.jpg) [내부](evidence/b313i/compare-656.jpg)|S|61|215px t19·공중 t23 얼음촉과 파편|t17 캡슐 서리 전파, 대체 관통|t0 양쪽 기둥 성장·파쇄, 대체 압축|t30·90·150 빙판 결빙·압착·개열, 초월 t204 재결빙. FX 후보|
|[39 이너시아](evidence/b313-roster/1280/39.jpg)|[커버](evidence/b313-roster/360/39.jpg) [내부](evidence/b313-roster/656/39.jpg)|A|14|t21 · 관성 날 보존|밀림과 부채 전개 유지|정면 날 모임 구별|다발 날 흩어짐 보존, 중심 시야 확인|
|[40 스위치백](evidence/b313-roster/1280/40.jpg)|[커버](evidence/b313-roster/360/40.jpg) [내부](evidence/b313-roster/656/40.jpg)|B|20|t3 · 분절 탄선 유지|작은 금색 표식 전환 강조|점선 진행부 선명화|상단 전환 표시와 지면 궤적 연결|
|[41 콜로서스](evidence/b313-roster/1280/41.jpg)|[커버](evidence/b313-roster/360/41.jpg) [내부](evidence/b313-roster/656/41.jpg)|B|34|t0 · 판 밀기 보존|단일 판의 경사 변화 강조|방사 파편에 회전차|길어진 살 대신 판이 지면에 박히는 결말|
|[42 트라이곤](evidence/b313-roster/1280/42.jpg)|[커버](evidence/b313-roster/360/42.jpg) [내부](evidence/b313-roster/656/42.jpg)|A|26|t4 · 삼각탄 유지|작은 착점과 아래 격자 연결|부채 속 결정 분리 유지|삼각 지붕과 면 전개 보존|
|[43 핼버드](evidence/b313-roster/1280/43.jpg)|[커버](evidence/b313-roster/360/43.jpg) [내부](evidence/b313-roster/656/43.jpg)|C|28|t26 · 도끼 끝 조각 유지|부채에 늘어선 날을 손잡이부터 이동|S와 같은 날 배열, 끝단 쓸기|동일 조각 전방위 반복, 축 회전과 회수|
|[44 풀크럼](evidence/b313-roster/1280/44.jpg)|[커버](evidence/b313-roster/360/44.jpg) [내부](evidence/b313-roster/656/44.jpg)|미검증|35|t3 · 탄착 유지|머리 위 표식 후속 확인|후퇴 화살표 유지|자세 전환 뒤 후속 입력 재검|
|[45 블룸](evidence/b313-roster/1280/45.jpg)|[커버](evidence/b313-roster/360/45.jpg) [내부](evidence/b313-roster/656/45.jpg)|A|65|t5 · 작은 꽃탄 유지|낱꽃 흩어짐 유지|잎맥 회전 보존|개화와 회복 새싹 보존, 겹칠 때 줄기 대비|
|[46 밸러스트](evidence/b313-roster/1280/46.jpg)|[커버](evidence/b313-roster/360/46.jpg) [내부](evidence/b313-roster/656/46.jpg)|C|28|t32 · 후반 호에 추 끈 연결|평타와 닮은 호에 무게 이동|방사 침 균일, 아래로 쏠림|바퀴 팽창을 추 낙하와 반동으로|
|[47 브레이크노트](evidence/b313-roster/1280/47.jpg)|[커버](evidence/b313-roster/360/47.jpg) [내부](evidence/b313-roster/656/47.jpg)|B|41|t49 · 늦게 닿는 타점 재검|발사 후 원 안 매듭 강조|도약과 착지 유지|럽처와 닮은 중첩 원, 매듭 절단 순서|
|[48 스플린터](evidence/b313-roster/1280/48.jpg)|[커버](evidence/b313-roster/360/48.jpg) [내부](evidence/b313-roster/656/48.jpg)|B|29|t3 · 연타 숫자 아래 갈래 표시|평타 대비 갈라짐 강조|착탄 파편 보존|E와 닮은 스타형에 2차 파쇄|
|[49 비탈리스](evidence/b313-roster/1280/49.jpg)|[커버](evidence/b313-roster/360/49.jpg) [내부](evidence/b313-roster/656/49.jpg)|C|37|t4 · 백색 섬광에 맥박 흔적|방사 십자 순차 순환|수평 회복선 유지|S 확대와 유사, 수혜자별 맥류 회수|
|[50 펜듈럼](evidence/b313-roster/1280/50.jpg)|[커버](evidence/b313-roster/360/50.jpg) [내부](evidence/b313-roster/656/50.jpg)|B|19|t35 · 지연 낫 호 유지|E와 유사한 호에 왕복차|회전축 반대편 잔영|다중 날 회전 유지, 리퍼와 구별할 진자 복귀|
|[51 리벳](evidence/b313-roster/1280/51.jpg)|[커버](evidence/b313-roster/360/51.jpg) [내부](evidence/b313-roster/656/51.jpg)|A|55|t0 · 황동 리벳 호 유지|신장 후 궤적 유지|집게와 줄 보존|분리 판재 유지, 바깥 원과 틈 확보|
|[52 패럴랙스](evidence/b313-roster/1280/52.jpg)|[커버](evidence/b313-roster/360/52.jpg) [내부](evidence/b313-roster/656/52.jpg)|A|13|t0 · 관통 섬광 유지|시선 표식 유지|눈금 전진 보존|다중 선 수렴 유지, 관측점 대비|
|[53 모로우](evidence/b313-roster/1280/53.jpg)|[커버](evidence/b313-roster/360/53.jpg) [내부](evidence/b313-roster/656/53.jpg)|B|49|t4 · 작은 구체에 생기 흐름|가로 투사 후 표식 연결|아군 머리 위 신호에 전달선|기둥 조립 유지, 종료 시 지면 잔광|
|[54 케른](evidence/b313-roster/1280/54.jpg)|[커버](evidence/b313-roster/360/54.jpg) [내부](evidence/b313-roster/656/54.jpg)|S|55|t22 · t22 망치 절리 보존|지면 솟음 유지|양끝 판석 유지|후속 붕괴 보존, 숫자 가림 실기 확인|
|[55 배너렛](evidence/b313-roster/1280/55.jpg)|[커버](evidence/b313-roster/360/55.jpg) [내부](evidence/b313-roster/656/55.jpg)|S|54|t23 · t23 황동 충격 보존|버팀대 잠금 유지|피스톤 유지, 경계 재검|지점 압착과 분리 유지|
|[56 인터셉트](evidence/b313-roster/1280/56.jpg)|[커버](evidence/b313-roster/360/56.jpg) [내부](evidence/b313-roster/656/56.jpg)|미검증|20|t2 · 짧은 탄착 유지|사각 경계에 요격 반응 확인|수평 탄선 구별|확장 구역 안 실제 적탄 재검|
|[57 에스크로](evidence/b313-roster/1280/57.jpg)|[커버](evidence/b313-roster/360/57.jpg) [내부](evidence/b313-roster/656/57.jpg)|미검증|30|t4 · 보랏빛 구체 유지|원 안 대상 계약 상태 확인|본체 주변 변화 작아 연계 재검|S 같은 원 후 정산 확인|
|[58 라이멘](evidence/b313-roster/1280/58.jpg)|[커버](evidence/b313-roster/360/58.jpg) [내부](evidence/b313-roster/656/58.jpg)|A|33|t3 · 작은 판 조각 유지|수평 판재 등장 유지|층 분리 강조|문틀 전개 유지, 경계 중첩 확인|
|[59 시구레](evidence/b313-roster/1280/59.jpg)|[커버](evidence/b313-roster/360/59.jpg) [내부](evidence/b313-roster/656/59.jpg)|B|68|t15 · 청록 베기 유지|평타와 닮아 전진 궤적 보강|뒤늦은 호에 칼집 반사|금색 종결 유지, 앞선 베기 간격 구분|
|[60 모노리스](evidence/b313n/README.md)|[커버](evidence/b313n/native-360.png) [내부](evidence/b313n/native-656.png)|S|13|총구·양손 반동 복귀|준비탄·벽 접점|지면 고정과 장전·철수|종축 관통·반전·두 번째 벽 차단|
|[61 아르카눔](evidence/b313-roster/1280/61.jpg)|[커버](evidence/b313-roster/360/61.jpg) [내부](evidence/b313-roster/656/61.jpg)|A|70|t5 · 룬 탄착 유지|마름모 변환 유지|빙정의 연쇄 보존|다색 룬 순서 유지, 끝단 겹침 확인|
|[62 루베르](evidence/b313-roster/1280/62.jpg)|[커버](evidence/b313-roster/360/62.jpg) [내부](evidence/b313-roster/656/62.jpg)|A|66|t0 · 응혈 핵 유지|각진 결정과 분해 보존|혈류 회수 유지|흡수선 보존, S 대비 마지막 응축 대비|
|[63 아스트레아](evidence/b313-roster/1280/63.jpg)|[커버](evidence/b313-roster/360/63.jpg) [내부](evidence/b313-roster/656/63.jpg)|A|61|t4 · 별탄 유지|별꼭지 변형 유지|두 별의 연결 유지|삼각 성좌 전개 보존, 마지막 별 대비|
|[64 텟센](evidence/b313g/README.md)|[커버](evidence/b313g/blade-360.jpg) [내부](evidence/b313g/crowd-656.jpg)|S|02|t18 닫힌 직선·열린 부챗살|t0 실제 핀 중심 개폐|t0 황동판 회수·다섯 날 쓸기, 반격 t19|t26·71 전방과 원형 마무리, 난전 표적별 숫자. FX 후보|
|[65 포포](evidence/b313-roster/1280/65.jpg)|[커버](evidence/b313-roster/360/65.jpg) [내부](evidence/b313-roster/656/65.jpg)|A|45|t5 · 작은 꽃잎 유지|회전과 방출 보존|수호 잎 전달 대비|별 낙하와 포옹 유지|
|[66 바리온](evidence/b313-roster/1280/66.jpg)|[커버](evidence/b313-roster/360/66.jpg) [내부](evidence/b313-roster/656/66.jpg)|A|62|t0 · 렌즈 휨 보존|평타와 닮은 선에 압축차|입체 궤도 보존|흡인 중심과 잔류 궤도 유지|
|[67 레반트](evidence/b313-roster/1280/67.jpg)|[커버](evidence/b313-roster/360/67.jpg) [내부](evidence/b313-roster/656/67.jpg)|B|59|t0 · 황금 베기 유지|찌르기 방향 유지|평타와 같은 테두리, 회수 칼날 강조|전진 화살과 후속 호 연결|
|[68 녹스](evidence/b313-roster/1280/68.jpg)|[커버](evidence/b313-roster/360/68.jpg) [내부](evidence/b313-roster/656/68.jpg)|A|59|t0 · 대각 칼날 유지|겹베기 유지|한 줄 이탈 끝 반사|교차 검선 유지, 마지막 절단 대비|
|[69 퀴버](evidence/b313-roster/1280/69.jpg)|[커버](evidence/b313-roster/360/69.jpg) [내부](evidence/b313-roster/656/69.jpg)|B|16|t0 · 순간 화살 꼬리 보강|작은 시위 신호 연장|긴 화살촉 보존|다발 궤적 유지, 난전 합류점 분리|
|[70 글리프](evidence/b313-roster/1280/70.jpg)|[커버](evidence/b313-roster/360/70.jpg) [내부](evidence/b313-roster/656/70.jpg)|A|61|t4 · 룬 탄 유지|낱글자 비행 대비|사각 인장 보존|기록 순서와 개방 보존|
