# B313-RC-FIX 변경 파일

코드 기준 9adfc4d6 → 0868f178 → 5f909f7c. [전체 코드 차이](evidence/code.patch) · [런타임 해시](evidence/runtime.json)

| 파일 | 변경 목적 |
|---|---|
| breach/sw.js | buildCheck 요청은 워커가 가로채지 않는다. 페이지의 no-store 요청을 그대로 사용한다. BUILD를 B313, 게임 캐시를 breach-offline-v313-b313으로 변경했다. |
| breach/index.html | 빌드 메타와 대체값을 B313으로 변경했다. B312와 내용이 다른 외부 JS 9개만 ?v=B313을 붙여 최초 로드의 HTTP 캐시 키를 분리했다. |
| breach/ui/release-notes.js | B313 항목을 첫 줄에 추가하고 기존 B312 이하 변경 기록을 유지했다. |
| breach/manual.html | B313 안내와 온라인 복귀 때 확인 방법을 추가했다. |
| breach/tools/cfx/stage_candidate.py | 단일 HTML로 묶을 때 기존 경로가 없으면 현재 빌드 메타와 일치하는 버전 주소도 인라인으로 치환한다. 게임 런타임에는 포함되지 않는다. |

**주소만 바뀐 스크립트**　b284-fx.js, b285-fx.js, b287-fx.js, b288-fx.js, b289-switchback.js, b291-fx.js, b292-fx.js, b293-fx.js. 이 8개는 활성 후보의 파일 바이트를 유지했다. 9번째는 업데이트 기록 파일이다. 캐시 대상 목록, 저장 키와 형식, 설정 로더, 기존 캐시 설치·활성화·삭제 규칙은 바꾸지 않았다.

검수 문서로 breach/AI_RESUME.md 및 breach/evidence/b313-rc-fix 아래의 보고서·변경 목록·체크리스트·Dot 지시서·검증 증거를 기록했다. 신규 캐릭터 검수 기능은 추가하지 않았다. 두 재현 스크립트는 격리된 브라우저 시험용 자료다. 문서 커밋까지 포함한 목록은 ZIP 루트의 CHANGED-FILES.txt에 있다.
