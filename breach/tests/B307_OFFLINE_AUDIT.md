# B307 저장 트랙 비교

병행 후보 `7809f23`의 비교기와 다섯 자체 검사를 사용한다. 통합 검수는 같은 계산 함수와 수치 기준을 사용한다. 별도 병행 워크플로는 병행 브랜치의 검증 근거로 보존한다. [병행 CI](https://github.com/EpicenterGUY/mobile-battle-game/actions/runs/48339401470)

```sh
python breach/tests/compare_b307_tracks.py --self-test
python breach/tests/compare_b307_tracks.py /path/to/base /path/to/candidate --out comparison.json
```

두 폴더는 같은 `browser_b307_transitions.py` 재생 조건으로 만든 여섯 화면·방향의 `*-tracks.json` 전체를 담는다. 전체 실행과 `--focus original`을 모두 지원하며 두 폴더의 경로 집합은 같아야 한다. `--baseline`은 일부 공중 경로를 생략한다. `browser_b307_finish.py`의 JSON은 별도 극각·후진·철선 검사 형식이다.

레반트 54경로의 최소 분절, 최대 분절 변화, 팔꿈치 초과 이동, 무기축 이동, 같은 형태 끝점 이동과 발생 프레임을 기록한다. 경로와 프레임 수, 단계 일치 여부를 확인한다. 동일 입력 조건은 캡처 기록으로 대조한다. 기본 출력에는 전체 수치 검사 결과를, `--out`에는 경로별 데이터를 쓴다. 종료 코드 0은 수치 기준 충족, 1은 기준 초과, 2는 입력 오류다. 시각 판정은 연속 렌더로 기록한다.
