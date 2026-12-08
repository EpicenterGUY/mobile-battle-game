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
