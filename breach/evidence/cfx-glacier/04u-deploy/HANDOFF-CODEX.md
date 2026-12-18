# C-FX 04U 비공개 검수 후보 · Codex 배포 인수인계

**상태: 배포하지 않았다.** Claude 환경에는 기존 소유자 전용 Sites의 배포·조회 도구가 없다. 이 환경의 Claude 아티팩트 도구에는 12월 16일의 옛 후보 아티팩트(d74f842)만 있고, 지정된 Sites(v8, 게임 435b6bca)와는 다른 저장소다. 그래서 우회하지 않았고 새 사이트도 만들지 않았다. 아래는 Sites 도구가 있는 환경(Codex)에서 실행할 정확한 절차다.

|구분|값|
|---|---|
|저장소·활성 브랜치|EpicenterGUY/mobile-battle-game · breach-b313-c-batch|
|활성 HEAD|544d883ed98d78abdb3f9ce28350c787ee1e0bd3 (게임 변경 없는 문서 커밋)|
|실제 게임 SHA|aa17983a4a6ce4859eb57c3f8923d3ae90548321|
|통합 CI|[50342300911](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/50342300911) 대상 16a94d48 success (syntax 프로필)|
|기존 Sites|v8, 게임 435b6bca. 목표: 같은 주소에 04U (다음 버전)|
|패키지|CFX04U-Deploy.zip (stage/ 25개 파일, 단일 HTML, SHA256SUMS.txt, MANIFEST.json, 직접 실행 결과, 도구)|

## 배포 파일 (stage/)

stage_candidate.py의 기존 25개 런타임 파일이다. 23개는 aa17983a와 바이트 단위로 같다. `index.html`과 `settings/storage.js`는 검수 후보 변환만 다르다. 변환을 되돌리면 aa17983a 원본과 정확히 같다(직접 확인). 서비스 워커는 등록하지 않는다(호스트가 거부함, 기존 방식). 연습 설정은 메모리에만 쓴다.

## Codex가 실행할 절차

1. **패키지 무결성** — 압축을 푼 폴더에서 `sha256sum -c SHA256SUMS.txt`가 26개 모두 OK여야 한다.
2. **원본 대조(선택, 권장)** — 저장소를 `breach-b313-c-batch` 544d883e로 체크아웃하고 다음을 실행한다. 만든 폴더가 stage/와 같아야 한다.
   ```sh
   python3 breach/tools/cfx/stage_candidate.py --out /tmp/stage --sha aa17983a --branch breach-b313-c-batch \
     --label 'C-FX 04U' --review glacier,reaper,caliber,tecton --standalone /tmp/Glacier-aa17983a.html
   diff -r /tmp/stage <패키지>/stage && echo identical
   ```
3. **배포** — 기존 소유자 전용 사이트(breach-private)의 소스를 stage/ 내용으로 갱신해 v8의 다음 버전을 만든다. 이전 배포와 같은 방식(런타임 25개만)으로 한다. **접근 권한·주소·공개 설정은 바꾸지 않는다.** 새 사이트를 만들지 않는다. 최상위에 index.html이 와야 한다.
4. **배포 후 확인**
   - 소유자 로그인 상태에서 index.html의 SHA-256이 `128673b7377368e27f9f0b98bf02813a23aa450213f675e53f5d7063350fa2ae`, storage.js가 `d31d4cabaa4f339a4cc9def7ce6fe6b6231c2d61079ee58f9fdf97adfd7c9dce`인지, 나머지 23개가 SHA256SUMS와 같은지 본다.
   - 화면 하단 배지가 `후보 breach-b313-c-batch · 게임 aa17983a · C-FX 04U · 공개판 아님`인지 본다.
   - 로그인하지 않은 요청이 계속 거부되는지 확인한다(권한 확대 없음).
   - 라이브 대상 직접 실행: `python3 breach/tools/cfx/glacier_04u_direct.py <폴더> out.json aa17983a breach-b313-c-batch`는 폴더를 HTTP로 서빙한다. 라이브에는 같은 시나리오를 소유자 브라우저에서 수동으로 한다. 글레이셔 즉시 연습, 일반 Q(t30·90·150), 초월 Q(4타 t204), 리퍼·캘리버·텍톤 재선택.
5. **기록** — Sites 버전, 주소(current_live_url), 사이트 소스 SHA, 위 확인 결과를 `breach/AI_RESUME.md` 맨 위 절에 쓰고 push한다(강제 push 금지). 배포 전에는 이 후보를 "배포됨"으로 기록하지 않는다.

## Claude가 로컬에서 직접 실행한 결과 (배포 환경이 아님)

stage/와 단일 HTML을 각각 로컬 HTTP로 서빙해 같은 시나리오를 실행했다. 결과는 [direct-stage.json](direct-stage.json), [direct-standalone.json](direct-standalone.json), 도구는 [glacier_04u_direct.py](../../../tools/cfx/glacier_04u_direct.py)다.

- 4화면(PC 1280×800 키보드, 360×840·접힘 915×412·펼침 840×760 터치): 배지에 게임 SHA 표시, 검수 패널(글레이셔 현재, 리퍼·캘리버·텍톤 이전), 타이틀 버튼, 글레이셔 즉시 연습, 전투 시계 진행.
- 일반 Q: 단계 1/3→2/3→3/3, 반경 160→115→75, 연출 수명 0.48·0.48·0.56초. 초월 Q: 1/4→2/4→3/4→4/4, 반경 160→115→75→75, 수명 0.48·0.48·0.44·0.56초. 입력은 PC 키보드 Q, 모바일 `#touchUlt` 터치 탭이다. 적 더미 1~2명 HP 감소. 화면 간 적중 수 차이는 조준·배치 차이이며 이 검사는 판정 동일성을 주장하지 않는다(판정은 04U-V 델타 검사 72조건 기준).
- 저장 데이터: 4화면 모두 setItem/removeItem 호출 0, localStorage 내용 동일. 페이지 오류·콘솔 오류 0.
- 재선택: 새 타이틀에서 패널로 글레이셔→리퍼→캘리버→텍톤→글레이셔 각각 즉시 연습 시작, 영웅 일치, 모드 practice. 진행 중인 경기에는 타이틀 복귀 버튼이 숨겨지는 게임 설계라 경기 도중 복귀 경로는 시험하지 않았다.
- **설정 보조:** Q 직전에 궁극기 충전 100, 쿨다운 0, 초월은 `me.transcend=true`를 페이지 상태로 설정했다. 키/탭 자체는 실제 입력이다.

## 기존 검사 결과 (이번에 다시 실행하지 않음)

로컬 full 27/27(HEAD 50446ee7), 공개 B312 피해 206/206, 델타 검사 72조건·Q 128개와 합성 실패 17/17, 8인 렌더 6/6 48/48(품질 고정), 원격 경량 CI 50342300911 성공. 상세는 [04U](../04u/README.md), [04U-V](../04uv/README.md).

## 미검증

원격 소유자 전용 Sites 환경에서의 실행, 라이브 주소 접근·권한, 실기기 Fold7, 청취, 장시간 실전, 원격 full·브라우저. 04U-V의 신규 잔여 검수 5건(델타 검사 프레임 배열 공백·기록 행 각도/수명 변조 검출, 공통 촬영 도구 적응형 품질 표준화, 초월 4/4 t266 꼬리 반전 실기, 초월 상태 아이콘 귀속 미계측), F-01, B290, 서비스 워커 재연결, 360px 난전 가림, 보행·관절, 1·2타 잔여·3/4 외곽 조각 수정 제안은 그대로 유지한다. 제작 A 후보 유지, 최종 등급 승인 없음.
