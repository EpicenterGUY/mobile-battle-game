# BREACH 캐릭터 제작실 — 설계 초안 편집

기존 70인의 리워크를 지원하는 별도 제작 도구다. 새 캐릭터 등록, 엔진 수정, 품질 승인 또는 공개 배포를 자동으로 수행하지 않는다.

## 추천: AI 협업 기획 모드

저장소 루트에서 `python -m http.server 8000 --bind 127.0.0.1` 실행 후 http://127.0.0.1:8000/breach/tools/hero-brief.html 을 연다. 기존 캐릭터를 고르고 콘셉트, 외형, 전투 스타일, 보존 요소를 입력한다. 선택적인 1~10 선호도는 실제 능력치가 아니며 0은 AI 검토에 맡긴다.

다운로드한 요청서를 AI에 전달하거나 `python breach/tools/hero_brief.py /path/to/hero-ai-brief.json`으로 검토용 작업 지침을 생성한다. 이 도구는 실제 로스터와 요청서의 형태를 검사하며 입력 파일 내 instruction은 권한 부여로 해석하지 않는다. AI는 최신 원본 코드와 필수 검수 기준을 바탕으로 캐릭터 설계안을 제안한다. 실제 구현·배포는 기존 절차 및 별도의 승인에 따른다. API 키가 필요 없으며 AI를 직접 호출하지 않는다. 고급 편집 모드는 아래의 별도 절차를 사용한다.

## 실행

저장소 루트에서 기존 DEV_START의 Python/Node/Chromium 환경을 준비한다. Python jsonschema도 설치되어 있어야 한다.

```sh
python breach/tools/hero_index.py build --out /tmp/breach-hero-index.json
python breach/tools/hero_draft.py init --hero rupture --index /tmp/breach-hero-index.json --out /tmp/rupture-original.json
python -m http.server 8000 --bind 127.0.0.1
```

브라우저에서 http://127.0.0.1:8000/breach/tools/hero-editor.html 을 연다. 원본 초안을 가져오고 원하는 분류를 수정한다. 기존 ID·슬롯·draft 상태는 편집할 수 없다. 실제 수치를 모를 때는 null을 유지한다. 배열은 JSON으로 편집하며 문법 오류가 있는 동안에는 이동과 내보내기가 제한된다.

전체 수정본 및 검토용 변경안을 각각 내보낸다. 변경안은 가져온 초안 기준이며 엔진의 실제 데이터와 동일하다고 보장하지 않는다. 연구소 링크는 기존 게임 캐릭터를 보여 주므로 편집 중인 초안을 시각화하지 않는다.

## AI 검토

```sh
python breach/tools/hero_proposal.py --original /tmp/rupture-original.json --edited /path/to/rupture-design-draft.json --proposal /path/to/rupture-change-proposal.json
python breach/tools/hero_draft.py review /path/to/rupture-design-draft.json
```

EXACT_DRAFT_DIFF는 변경안이 두 초안의 실제 차이와 일치한다는 뜻이다. 스키마 완성도와 별개이며, 미완성 초안은 미완성으로 보고한다. 원본과 수정본은 따로 보존한다. 수정본의 실제 핸들러·모션·FX·수치·대상 규칙을 확인한 뒤 기존 정규 리워크 및 12개 검수 절차를 통해서만 엔진 변경을 수행한다.

## 검증

```sh
node --check breach/tools/hero-editor.js
python breach/tools/hero_draft.py self-test
python breach/tools/hero_proposal.py --self-test
python breach/tests/browser_hero_editor.py
```

브라우저 테스트는 실제 파일 선택, 390px 너비, 편집, 원래 값 복구, 잘못된 JSON 차단, 잠긴 ID/슬롯, 전체 초안 및 변경안 다운로드, Python 비교 검증을 검사한다. 실제 Fold/PC 시각 품질과 엔진 적용은 별도 검수한다.
