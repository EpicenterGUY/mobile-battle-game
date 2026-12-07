# 제작 규격 파일과 검사

- `hero.schema.json`은 작성 형식, `hero.template.json`은 미등록 예시다.
- `b294-technical-baseline.json`은 B294 런타임의 크기·초기 로드·프레임 작업 시간 기준이다.
- `roster-order.json`은 현재 문자열 ID와 슬롯의 B294 호환 잠금이다. 슬롯을 바꾸는 작업은 저장·온라인·HUD 마이그레이션을 독립 작업으로 검증한다.
- `check_hero_standard.py`는 로컬 HTTP에서 실제 게임을 초기화한다. Python, Playwright, Pillow, jsonschema, 시스템 Chromium을 사용한다.

```sh
python breach/tests/check_hero_standard.py --report /tmp/breach-audit.json
python breach/tests/check_hero_standard.py --report /tmp/breach-audit.json --gait --performance
python breach/tests/check_hero_standard.py --report /tmp/breach-audit.json --screenshots /tmp/breach-motion
python breach/tests/check_hero_standard.py --definition breach/standards/hero.template.json
```

템플릿의 필수 값·자료형·중복·행동 참조를 검사하고, 실제 등록 데이터는 실행 후 배열에서 관찰한다. 실제 등록의 중복/순번·필수 값·성장·장비/실행 함수 참조·각도·발사점·급반전·바닥과 좌표 수치를 검사한다. 일반 비웅크림 표본은 기존 렌더러의 분절·도달 한계와 연결 손의 파지점도 확인한다. 원시 길이와 접점은 JSON 보고서에 개별 수치로 남긴다. 그림의 자연스러움은 영상에서 검수한다. `--compatibility-only`는 기존 배열 오류를 전부 출력·저장하는 진단 실행이다. 순번 불일치, 중복 및 핵심 인터페이스 상실은 계속 실패한다. 정식 회귀는 기본 엄격 모드를 사용한다.

동작별 게임 실행의 추가 근거는 `browser_b294_gait.py`, `browser_b294.py`, `browser_regression.py`가 맡는다. 현재 점검은 모든 무기 형태, 모든 스킬 분기, 경로·타격 범위, 애니메이션 후 가림 마스크, 실기기·장시간 밸런스까지 일반화하지 않는다. 이 경계들의 테스트 진입점은 [모듈화 계획](../MODULARIZATION_PLAN.md)에 기록한다.
