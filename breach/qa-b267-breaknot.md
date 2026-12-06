# B267

브레이크노트 잽·훅·어퍼컷, 돌진·충돌·도약·급강하·착지·연쇄 균열, X 충격 저장, Z 지상/공중/벽 반동을 분리했다. 균열 잔여 시간과 궁극기 순차 예고를 추가했다. AI의 대체 SHIFT/E 사용 거리를 실제 범위에 맞추고 저장 충격 소비 기회를 추가했다. 밸러스트 방어/중갑·소환/지시/탑승/수호수 타격, 블룸 치유/보조기를 분리했다. 탑승 상태에 따라 HUD 이름을 구분했다. 피해·쿨타임·실제 판정은 유지.

JS syntax: passed. Isolated render: passed 780 calls; 26 distinct traces; mocked canvas and helper functions. Exact replacement guards: 14. Browser/device, all roster regression, audio, pose continuity, collision and competitive balance unverified.

## 매 배치 필수 검수 (완료 주장 아님)
- 콘셉트, 기본/SHIFT/E/Q/X/Z, 변질·초월, 연계, 개인전/팀전/성장, AI 활용도와 상대 대응 수단.
- 실루엣, 머리/의상/무기 레이어, 양손/한손 파지, 보조팔, 360도 조준, 대기/이동/후진/점프/착지/장전/시전/공격 회수, 관절 길이와 접점.
- 공격 방향과 타격 범위, 투사체 필요성/총구, 준비/발동/명중/잔상, 피격/음향, 자기/아군/적 효과, 변질·궁극기 고유 기하와 가독성, 소환수·탑승·변신, 저밀도/저모션.
- 기존 캐릭터 회귀와 실제 브라우저/모바일 조작, 성능, 밸런스. 미실행은 별도 기록. 리퍼 수준의 면/명암/다층 구조와 기능별 실루엣을 비교하고 단순 색상 변경은 통과 처리하지 않는다.
