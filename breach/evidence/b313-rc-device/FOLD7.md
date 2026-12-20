# Fold7 실기기 검수표 · 통과

**사용자 실기기 확인 완료 · B313 공개 출시 승인 대기**　아래 결과는 사용자가 직접 확인한 범위로 한정한다. 실행 방법과 기대 결과는 검수 당시의 절차다.

| 순서 | 실행 | 기대 결과 | 결과 |
|---|---|---|---|
| 1 | 접힌 상태에서 B312를 열고 스위치백·조작 설정·동작 감소 ON·음향 OFF를 저장한다. 온라인 새로고침 후 화면을 기록한다. | B312 유지, 선택·설정 복원 | 사용자 준비 완료 보고 · 세부 미확인 |
| 2 | Wi-Fi와 모바일 데이터를 모두 끄고 새로고침한다. 다시 연결한다. | 오프라인 실행 및 서버 확인 불가 표시. 연결 후 서버 B312 확인 | 사용자 준비 완료 보고 · 세부 미확인 |
| 3 | 기존 탭의 타이틀에서 B313 안내를 기다린 뒤 ‘업데이트 적용’을 누른다. 60초 후에도 안내가 없으면 화면을 기록한다. | B313으로 열리고 타이틀·로비·업데이트 기록 일치. 이전 설정 보존 | 통과 · 업데이트 및 기존 캐릭터·설정 보존 |
| 4 | 펼친 화면에서 온라인 새로고침 후 오프라인으로 바꿔 다시 새로고침한다. 그 탭을 그대로 두고 연결한다. | 오프라인 B313 실행. 복귀 직후 수동 조작 없이 서버 B313과 최신 표시 확인 | 통과 · 펼침 오프라인 실행 및 온라인 재연결 |
| 5 | 접어서 4를 반복한 뒤 다시 펼친다. 각 화면에서 연습 이동·연사와 일시정지·재개를 확인한다. | 가림·입력 고착 없음. 재진입 후에도 처음 적은 설정과 선택 유지 | 통과 · 접힘 오프라인 실행 및 온라인 재연결. 조작 세부 항목은 별도 미확인 |

기기와 Android·Chrome 버전, 연결 종류, 접힘 여부, 최초 실패 시각·상태 문구를 기록한다. 자동 복귀 실패와 수동 확인·새로고침 후 성공을 구분한다. 설치가 막히거나 저장값 손실, 잘못된 버전, 인증 페이지 혼입이 보이면 전환을 중단하고 데이터를 유지한다.

## 제공자용 전환 절차 · 서버 전환 완료, 재실행하지 않음

1. **시작 조건**　소유자 인증 HTTPS 주소가 준비되면 비로그인 상태에서 게임 HTML과 워커 본문이 노출되지 않는지 확인한다. 인증된 별도 시험 프로필에서 B312를 연다. `sw.js`가 리디렉션 없이 JavaScript로 반환되고 등록·탭 제어와 아래 B312 캐시 대조가 모두 성공해야 한다. 인증 화면을 캐시하거나 워커를 차단하면 중단한다.
2. **B312 유지**　검수용 루트는 `/workspace/DEVICE/live`만 사용한다. 현재 대상은 `B312/breach`다. 사용자가 1~2번을 마치기 전에는 바꾸지 않는다. 공개 주소와 Sites v11은 사용하지 않는다.
3. **전환**　사용자 확인 후 검수 서버에서만 같은 디렉터리에 B313/breach를 가리키는 임시 심볼릭 링크를 만들고, 기존 live 링크를 원자적으로 교체한다. 서버가 요청마다 live를 다시 해석하는 조건이다. 호스트·포트·경로·인증·프로필은 그대로 둔다. 별도 인증 세션에서 `index.html`·`sw.js` 응답의 SHA-256을 [목록](identity.json)의 B313 값과 대조한 뒤 기기에서 업데이트를 적용한다.
4. **관찰**　활성화 중에만 캐시 두 개가 잠시 보일 수 있다. 완료 후 B313 한 개와 44개 항목을 확인한다. 열린 탭에서 연결 복귀 시 Network의 첫 `index.html?buildCheck=…`가 서버 HTTP 200이고 응답이 B313인지 확인한다. 원격 디버깅이 불가능하면 이 요청의 출처는 미검증으로 표시한다.
5. **중단**　인증 만료, 저장 손실, 버전 혼용, 최초 재연결 실패가 발생하면 화면과 상태를 남긴다. 워커 제거, 캐시 삭제, 자동 재전환 없이 원인 분류를 기다린다. 재시험은 별도 시험 프로필을 사용한다.

## 서비스 워커와 게임 확인

PC 연결 시 Chrome 원격 디버깅의 해당 탭에서 Application → Service Workers와 Cache Storage를 확인한다. 오프라인 강제 설정, Update on reload, Bypass for network는 끈다. **2번 전과 3번 직후**에 활성화가 끝나면 아래 식으로 확인할 수 있다. PC가 없으면 화면 결과만 적고 내부 상태는 미검증으로 남긴다.

| 빌드 | 예상 게임 캐시 한 개 | 기준 Git 커밋 |
|---|---|---|
| B312 | `breach-offline-v312-b312` | `5f67d39c2948bb2cfa8384b842d8e0d37ad069d7` |
| B313 | `breach-offline-v313-b313` | `5f909f7c3cfea5255dc828956755cdba99e79feb` |

Console에서 검수 탭의 등록·제어 상태와 기존 게임 캐시 내용을 읽는다. `active`와 `controller`가 모두 `activated`, 항목 44개, `cacheMatchesCommit`이 표와 일치해야 한다. 전환 중이라면 완료 뒤 다시 확인한다. 이 값은 44개 응답의 경로와 바이트를 기준 커밋에 대조한 결과다. 런타임 전체 55개와 워커 본문의 동일성은 별도 [파일 해시](identity.json)로 검사한다.

```js
(async () => {
  const build = document.querySelector('meta[name="breach-build"]')?.content
  const sw = navigator.serviceWorker
  const reg = await sw?.getRegistration()
  const scope = new URL('./', location.href).href
  const names = (await caches.keys()).filter(k => k.startsWith('breach-offline-'))
  const result = {build, secure: isSecureContext, scope: reg?.scope, active: reg?.active?.state,
    controller: sw?.controller?.state, script: sw?.controller?.scriptURL,
    waiting: reg?.waiting?.state, installing: reg?.installing?.state, names}
  if (names.length !== 1 || !await caches.has(names[0])) return result
  const c = await caches.open(names[0])
  const hash = async data => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', data)),
    x => x.toString(16).padStart(2,'0')).join('')
  const rows = []
  for (const req of await c.keys()) {
    if (!req.url.startsWith(scope)) return {...result, error:'scope'}
    rows.push(req.url.slice(scope.length)+' '+await hash(await (await c.match(req)).arrayBuffer()))
  }
  const fp = await hash(new TextEncoder().encode(rows.sort().join('\n')))
  const known = {
    B312:['breach-offline-v312-b312','ee4a981f0ba5e4b8a17d5c14abdecc0dc8c50b4cff11f2abf8a337f27e70e16f','5f67d39c2948bb2cfa8384b842d8e0d37ad069d7'],
    B313:['breach-offline-v313-b313','a0a39537681267e3af474f1a2a75e6897e59bfa227de6af81c63949d4ec990c6','5f909f7c3cfea5255dc828956755cdba99e79feb']
  }[build]
  const ok = isSecureContext && reg?.scope === scope && reg?.active === sw?.controller &&
    result.active === 'activated' && result.script === scope+'sw.js' && !reg.waiting &&
    !reg.installing && rows.length === 44 && known?.[0] === names[0] && known[1] === fp
  return {...result, entries:rows.length, fp, cacheMatchesCommit:ok ? known[2] : null}
})()
```
