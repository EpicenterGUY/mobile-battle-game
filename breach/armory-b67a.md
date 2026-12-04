# B67a — 장비 개편 1차
- 105개 저장 ID 및 4슬롯 유지. 19종 수정: power, plate, runner, cycle, flux, hybrid, relay, redline, breaker, basalt, citadel, fortress, firstfang, hourglass, chaser, grapple, rhythm, sentinel, slidecoil.
- 다섯 조건부 효과 독립: pursuitHit, approachHit, rhythmHit(일반기 타임스탬프), escortHeal, airTurnHit. 기존 공통 피해/치유 상한과 장비 발동 HUD 경로 유지. hourglass 설명의 반환 간격 4→5초를 기존 구현에 일치.
- 배너렛/인터셉트/에스크로/라이멘 각 4빌드(16개) 교체; 전 232빌드 ID/슬롯 검사. 성장별 실제 피해·치유 보정을 상한 경고에 반영; 성장 곡선 자체 유지.
- 기본 장비와 일부 방호/화력 수치 잠정 조정. plate HP16→24, hybrid10→17, basalt14→23, citadel14→23, fortress15→24. power 피해8→7%, runner 이동8→7%, cycle 가속12→10%, flux 궁충전15→13%. plate 피해감소5→4.5%, hybrid 피해4→3.5%. relay 치유12→11%, 가속6→5.5%. redline/breaker 피해5→4.5%, firstfang4.5→3.5%, hourglass 가속8→7.5%. 일부 가격 조정.
- 모의 검사: B67a 419조건, 232빌드, 105장비; B66N 전체 회귀 451조건, 1178시전, 522자세, 71400틱, 12조건부 잠금; N2c 117조건, 96모의 렌더 통과. 구문 검사 통과. 실기·배포·실제 장비 승률 및 장시간 경제 미검증. 다음 B67b.
