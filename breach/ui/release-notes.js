/* Player-facing release notes. Add each entry with the validated public build.
 * B295 was a standards/documentation release with B294 runtime.
 * Keep this list separate from development candidates and live server checks.
 */
(() => {
  'use strict';
  const releases = [
    {version:'B313', kind:'전투 효과와 동작 감소', title:'타격 예고와 사격 후 동작을 다듬었습니다', notes:[
      '글레이셔 궁극기의 다음 타격 범위와 리퍼·캘리버·텍톤의 공격 효과를 더 쉽게 구분할 수 있게 다듬었습니다.',
      '동작 감소를 켰을 때 스위치백의 소총과 양손이 사격 후 부드럽게 돌아옵니다.',
      '오프라인에서 다시 연결될 때 서버 버전 확인이 실패할 수 있던 문제를 개선했습니다.'
    ]},
    {version:'B312', kind:'버튼별 효과 모양 · 움직임 1차', title:'오선·사슬·분광 파편, 드론 지휘, 살아 움직이는 효과', notes:[
      '이제 버튼마다 효과 모양이 다릅니다. S는 작고 짧게, E는 방향이 있는 선과 경로로, Q는 크고 고유한 구조물이나 폭발로 보입니다. 영웅 색과 재질은 그대로입니다.',
      '칸토르는 S가 짧은 마디, E가 바닥을 따라 흐르는 오선, Q가 오선 아치와 박자 줄입니다. 앵커는 S가 말뚝 박기와 족쇄, E가 팽팽한 사슬 견인, Q가 계류주와 현수 사슬입니다. 트라이곤은 무지개색 대신 청록·흰 결정 재질이고, 가장자리에만 얇은 보라·연금빛 굴절이 남습니다. Q는 예고 동안 노드마다 결정 창이 솟았다가 가운데로 모이고, 실제 명중 순간 한가운데에서 한 번 터집니다. 파편은 실제 연결 범위에 박혔다가 바닥으로 떨어져 사라집니다.',
      '래티스 S는 돔 없이 작은 바닥 격자로 바뀌었고, 돔은 Q에만 남았습니다. 넥서스는 본체에서 드론으로 이어지는 명령선, 드론 배치 섬광, 드론 중심 펄스(공격은 주황·금색, 의료는 초록)가 중심이고, 스캔 띠는 보조로 한 줄만 남았습니다. S 배치는 명령선 없이 낙하 빛줄기와 괄호만 보이고, E 이동 명령의 화살표는 한 번만 지나가며 도착 괄호는 한 번 조여 멈춥니다.',
      '잘 안 보이던 효과는 그림을 새로 그렸습니다. 스위치백 Q는 정밀·연사 총판이 양쪽에서 미끄러져 맞물리고 두 모드 키가 켜집니다. 벡터 S는 두 총의 탄이 엇박으로 앞으로 나가 갈라진 조준 표지 아래 멈추고, Q는 새 탄창 두 개가 올라와 끼워지며 속도 꺾쇠가 뒤로 떨어집니다. 풀크럼 S는 회전 약실이 한 칸 돌아 고른 탄이 위 약실에 켜지고 빈 탄피가 뒤로 떨어집니다.',
      '풀크럼 S(약실 넘기기)는 이제 탄이 1발만 남아도 쓸 수 있습니다(그 1발 소모). 0발이거나 장전 중이면 쓸 수 없고, 이때 누르면 총 옆에 회색 약실이 한 칸 딸깍 돌며 남은 탄과 이유(탄약 필요·장전 중·약실 가득 참)를 보여 줍니다. 피해·재사용 대기·사거리는 그대로입니다.',
      '텍톤 평타는 따로 그려진 램 없이 실제 해머가 닿는 지점에서 별 모양 충격과 돌 조각이 튀고, 실제 범위는 단층선으로 보입니다(B312g). 텍톤 S는 유압 램이 한 번 뻗습니다. S는 끝에서 지층 판이 밀려나고, 실제 범위가 단층선으로 보이며, 돌 조각이 바닥으로 떨어집니다. 콜로서스 평타는 건틀릿 주먹이 뻗고 압력판 세 장이 차례로 실제 사거리까지 나갑니다. 모로우 Q는 바닥 유도등이 실제 범위 양 끝에서 가운데로 모이고 빛기둥과 구조 십자가 솟습니다. 구조 대기 시간은 기둥이 차오르는 것으로 보이고, 공용 지원 범위 원은 옅게 남습니다.',
      '정적이던 효과 10명(리퍼·시구레·스위치백·벡터·텍톤·모로우·풀크럼·콜로서스·레반트·녹스)은 한 방향으로 한 번 펼쳐지거나 쓸리거나 날아온 뒤 감속해 멈추고, 여운에서는 흔들림 없이 가라앉습니다. 떨림·반복 진동은 없습니다. 저품질에서는 잔상이 꺼지고 움직임이 더 작으며, 모션 감소에서는 회전이 꺼집니다.',
      '판정, 피해, 범위, 시간, 회복, 보호막은 바뀌지 않았습니다.'
    ]},
    {version:'B311', kind:'원형 효과 정리 3차 · 래티스·릴레이아·넥서스', title:'격자 빔 벽·중계 리본·명령 경로', notes:[
      '래티스 S·E·Q는 실제 범위 양 끝에 빛 격자 벽 두 장이 서고 바닥 격자가 켜지며, 각진 빔 지붕으로 닫힙니다. 범위 안 적에게는 빛 우리가 씌워지고, 벽은 격자 타일로 부서져 떠오릅니다. E 회랑은 칸마다 채운 가로대 판과 팀색 레일, 각진 마개로 보입니다.',
      '릴레이아 S·E·Q는 시전자에서 지점까지 꼬인 중계 리본이 이어져 바닥에서 두 갈래 꼬리로 갈라지고, 범위 끝 매듭에서 멈춥니다. 아군에게는 민트 감김, 적에게는 분홍 채찍 균열이 보이고 여운은 꽃잎으로 풀립니다. 연결 도약장은 팀 경계 한 줄과 줄어드는 바닥 리본입니다.',
      '넥서스 Q·배치·의료 파동은 드론에서 바닥 범위 끝까지 굵은 스캔 띠가 여러 줄 쓸어내리고, 범위 양 끝에 팀색 기둥이 섭니다. 드론 발사 섬광과 조준 괄호가 조여 드는 순간의 잠금 번쩍임이 보이며, Q 여운에서 괄호가 모서리 파편으로 흩어집니다. 아군에게는 민트 십자가 내려옵니다.',
      '세 영웅 모두 겹겹이 퍼지던 원 대신 팀 경계 한 줄만 남겼습니다. 판정, 피해, 범위, 시간, 회복, 보호막은 그대로입니다.'
    ]},
    {version:'B310', kind:'원형 효과 정리 2차 · 배라지·세라프·업드래프트', title:'착탄 말뚝·빛기둥·상승 기류 기둥', notes:[
      '배라지 포탄 예고가 바닥 점선 띠, X 말뚝, 남은 시간 눈금과 떨어지는 포탄으로 보입니다. 착탄은 흙기둥과 범위 끝에서 멈추는 파편, 그을음이고 뒤에 연기와 분화구 조각이 남습니다.',
      '세라프 S·E·Q는 지점에 떨어지는 빛기둥과 범위 끝에 꽂히는 깃털 칼로 보입니다. 맞은 적의 발에는 깃털 칼이, 회복된 아군에게는 떠오르는 빛 조각과 날개 꺾쇠가 보입니다. Q 예고는 빛줄기 세 가닥입니다.',
      '업드래프트 상승장은 범위 양 끝의 얇은 기류 벽과 위쪽 꺾쇠로 보이며 남은 시간만큼 낮아집니다. 적중은 범위 끝까지 퍼지는 흙먼지와 양 끝에서 솟는 꺾쇠입니다.',
      '세 영웅 모두 겹겹이 퍼지던 원 대신 팀 경계 한 줄만 남겼습니다. 판정, 피해, 범위, 시간, 회복, 상승 보너스는 그대로입니다.'
    ]},
    {version:'B309', kind:'후반 영웅 연출 정리 · 패럴랙스 삼각 사격 · 포포 꽃잎 맡김', title:'원형 효과 정리·측거 레일·룬 결정', notes:[
      '바리온·글리프·루베르·아스트레아·케른·포포·라이멘·아르카눔의 스킬이 겹겹이 퍼지던 원 대신 각자의 모양으로 보입니다. 바리온은 중력 렌즈와 당김선, 글리프는 결 룬 각인, 루베르는 솟았다 깨지는 혈정 결정과 흡혈 줄기, 아스트레아는 별자리선, 케른은 바닥을 따라 갈라지는 균열과 암판, 포포는 별똥별과 꽃잎, 라이멘은 바닥 판재, 아르카눔은 룬 얼음 결정입니다. 실제 범위는 아군 실선·적 점선의 팀 경계 한 줄로 계속 보이며, 판정과 피해는 그대로입니다.',
      '패럴랙스의 모든 탄이 이중 평행선(측거 레일)을 남기고, 장거리 보너스 구간은 금색으로 보입니다. E 세 형태는 비행 중 모양이 다르고, 관측 중에는 첫 관측 지점의 렌즈 표지와 사선이 양 팀에 보입니다.',
      '패럴랙스 Q는 관측이 살아 있을 때 같은 총 피해를 총구와 렌즈 표지 두 곳에서 나눠 쏘는 삼각 사격이 됩니다. 한 사선이 엄폐물에 막히면 절반만 맞고, 삼각 사격은 관측을 소비합니다. 관측이 없으면 기존 Q 그대로입니다.',
      '포포 E 변질 2가 꽃잎 맡김으로 바뀝니다(이전: 회복량 +6). E로 회복한 아군 중 가장 위급한 한 명에게 꽃잎 3장을 2.5초 맡겨, 받는 피해를 한 번에 4씩 최대 3번 줄입니다. 꽃잎은 양 팀에 보이며 연타로 빨리 떨어집니다. 수치는 잠정값입니다.',
      '케른 Q 예고는 바닥을 따라 차오르는 예비 균열로, 아르카눔 E는 바닥에서 솟는 룬 결정과 둔화된 적 발밑의 서리로 보입니다.'
    ]},
    {version:'B308', kind:'패럴랙스 재설계 · 모로우 구출 · 후반 영웅 감사', title:'삼각 측거·합류 구출·돌진 경계 정리', notes:[
      '패럴랙스의 SHIFT 관측탄이 적 영웅에게 맞으면 그 적의 머리 위에 렌즈 표식이 생깁니다. 표식은 양 팀 모두에게 보이고, 막대는 남은 관측 시간, 화살표는 첫 관측이 날아온 방향입니다. 관측당한 적은 첫 관측 지점과 자신 사이를 엄폐물이나 지형으로 0.12초 이상 가리면 관측을 끊을 수 있습니다.',
      '패럴랙스 후속 격발의 교차 판정은 첫 관측 사선과 새 사선의 각도로만 정합니다. 15° 미만은 보상이 없고, 15~35°는 측거 1과 피해 +8, 35° 이상은 측거 1과 4초 동안의 삼각 확정입니다. 삼각 확정된 적에게는 다음 장거리 E가 비행 거리와 관계없이 피해 +10을 줍니다.',
      '패럴랙스 E 세 형태의 역할이 나뉩니다. 기본 E는 관측 중인 적을 다른 각도에서 맞혀 교차 보상을 확정하고, 중량 탄두는 관측 중이거나 삼각 확정된 적이 있으면 엄폐물 하나를 관통하며, 이동 측거는 관측 창을 유지한 채 재배치합니다. 세 E의 적중 표시는 크기와 모양이 달라 저품질에서도 구분됩니다.',
      '패럴랙스가 급하게 아래를 겨누고 사격해도 총이 얼굴을 덮지 않습니다. 공중에서 아래로 겨눌 때도 지상과 같은 높이로 총을 유지해 이륙·착지 때 뒤쪽 팔이 튀지 않습니다.',
      '모로우의 S1 구난 신호탄은 처음 닿은 부상 아군을 4초간 지목하고 바로 일부를 회복합니다. 지목 아군과 모로우(또는 신호등)가 사선이 열린 채 만나면 구출 성공으로 추가 회복과 수호를 얻습니다. 구출 중 모로우가 적 영웅에게 맞으면 등불에 금이 가며 약화되고, 크게 맞거나 밀려나거나 침묵되면 중단됩니다. 신호탄이 엄폐에 막히면 큰 X 표시가 남습니다.',
      '케른과 배너렛이 해머를 휘두를 때 손이 어깨 앞을 지나며 팔꿈치가 튀던 동작을 고쳤습니다. 팔이 아래·뒤로 접혔다가 펴지며, Q 내려찍기 뒤 팔꿈치가 들린 채 남지 않습니다.',
      '돌진하며 베는 스킬(템페스트 E, 이지스 S, 탈론 S·Q, 오닉스 S, 램파트 S, 이너시아 S, 리벳 S, 배너렛 E, 녹스 S)의 접촉 경계가 경로를 따라 수십 겹으로 쌓이던 문제를 고쳤습니다. 이제 경계 하나가 돌진과 함께 움직이고 새 대상에 닿을 때 다시 밝아집니다. 판정과 피해는 그대로입니다.'
    ]},
    {version:'B307', kind:'패럴랙스 리워크 · 정규 2차 · 후반 영웅 재감사', title:'교차 관측·월도 이격·꽃씨 전달·방벽 개척', notes:[
      '패럴랙스는 SHIFT 관측탄을 맞힌 적 영웅을 총구 위치와 사선을 바꿔 후속 격발로 다시 맞히면 측거를 1 더 얻습니다. 교차 명중은 이전 사선과 현재 사선이 함께 표시됩니다.',
      '패럴랙스의 E 기본·중량·이동 측거는 총구와 적중 연출이 서로 다릅니다. 이동 측거는 적중한 관측탄의 후속 격발 창을 유지하며(시간 연장 없음), 강화 Q의 후속 폭발은 적 영웅에게 실제 피해를 준 지점에서만 일어납니다. Q 설명의 기본 피해를 실제 값 62로 바로잡았습니다.',
      '패럴랙스의 연사·장전·점프·착지 중 팔과 장총이 더 자연스럽게 이어지며, 공중에서 아래로 조준해도 탄이 바닥 속에서 출발하지 않습니다. BOT 패럴랙스는 후속 격발에 쓸 마지막 탄을 남겨 둡니다.',
      '저품질·모션 줄이기 설정에서 총기 영웅의 총구 섬광이 그려지지 않던 문제를 고쳤습니다.',
      '리벳의 갈고리는 앉은 적의 몸 중심에 걸리고, 걸 지점까지 사선이 열려 있어야 합니다. 대상이 사거리·엄폐 밖으로 벗어나거나 쓰러지면 갈고리가 한 번만 풀리며 마지막 유효 지점에서 되감깁니다.',
      '녹스의 E는 표시한 방향으로 0.12초 뒤 베며, 강화 참격이 실제 피해를 주면 SHIFT가 빨리 돌아옵니다. Q는 다음 참격의 위치와 범위를 차례로 표시합니다.',
      '텟센은 부채를 펼치면 넓게 베고, 접으면 좁게 밀어냅니다. 접힌 대체 E는 방어 후 찌르며, 실제 피해를 주면 후퇴 보법이 2초 빨리 돌아옵니다.',
      '에스크로의 응급 정산은 직접 조준한 아군을 먼저 봅니다. 라이멘의 경사 충격은 자신의 발판과 충격 지점 사이 사선이 열려 있을 때만 강화됩니다.',
      '아스트레아의 Q 별핵 연결은 그 사이에 생긴 엄폐에 끊기며, 대체 E는 가장 오래된 별핵만 터뜨려 나중 별핵을 보존합니다.',
      '핼버드는 준비한 끝날 갈고리로 적 영웅에게 피해를 준 뒤 지상에서 X로 이격할 수 있습니다. 빗나가면 끝날 자세가 남습니다.',
      '풀크럼은 E 후 1.25초 안에 발사한 첫 기본탄이 적 영웅에게 피해를 주면 E 재사용 대기가 2초 줄어듭니다. Q 자동 반격은 현재 약실의 별도 기회입니다.',
      '블룸은 꽃씨가 있는 아군을 조준해 Q의 후속 치유를 옮길 수 있습니다. 여러 아군이 같은 방향에 있으면 조준점에 가까운 아군에게 전달됩니다.',
      '배너렛의 Q는 앞의 고정 방벽을 접어 더 멀리 전개할 수 있습니다. 임박한 타격의 실제 경계와 다음 지점의 순번이 따로 보입니다.',
      '시구레의 공중 피격 후 납도와 포포의 환수 복귀를 다듬었습니다. 포포는 환수가 발 위치를 중심으로 몸을 접으며 본체로 돌아옵니다.',
      '레반트는 공격 중 두 손이 같은 무기 축을 따라가며 공중 병장 전환 뒤 팔꿈치를 점진적으로 폅니다. 삼중 병장은 적중한 무기에 따라 타격 모양이 달라집니다.',
      '시구레의 잔향은 적중·방어·회피에 따라 다른 흔적을 남깁니다. 아르카눔의 화문 사선은 엄폐에서 멈추고, 바리온은 방벽이 깨진 뒤에도 쓸 수 있는 중력핵을 건틀릿에 표시합니다.'
    ]},
    {version:'B306', kind:'캘리버 특별 리워크', title:'반동 이탈과 밀폐 약실', notes:[
      '정밀탄 적중 후 SHIFT를 다시 눌러 탄약을 보충하면 약실이 7초간 닫힙니다.',
      'E는 압력 한 칸을 사용하면 가까운 적에게 피해를 줬을 때 반동으로 후퇴합니다. 대체 E는 압력을 보존하고 둔화탄 두 발을 발사합니다.',
      'Q의 산개와 밀폐탄을 선택할 수 있습니다. 밀폐탄이 적 영웅에게 피해를 주면 적중점에서 엄폐에 막히는 두 사선으로 분사합니다.',
      '레버 작동, 반동, 산개와 밀폐 격발에 각각 다른 동작과 음향을 적용했습니다.',
      '케른의 궁극기는 현재 타격의 범위와 남은 시간을 한 단계씩 예고합니다. 외곽 붕괴 안쪽의 안전 범위를 표시합니다.'
    ]},
    {version:'B305', kind:'정규 2차 검수', title:'원격 봉합·빙점 예고·관통축', notes:[
      '수처는 원격 환자와 회복에 성공한 아군을 각각 다른 모양으로 표시합니다.',
      '글레이셔의 빙점은 다음 타격 범위와 같은 자리에 오는 초월 재결빙을 따로 알립니다.',
      '이너시아는 바이크에 오르며 손과 발을 안장 쪽으로 옮기고, 착지 때 무릎을 접습니다.',
      '패럴랙스 E는 먼 표적에 강합니다. Q는 한 발에 여러 적을 꿰뚫으면 첫 유효 적중 뒤의 적 영웅에게 추가 피해를 줍니다.'
    ]},
    {version:'B304', kind:'정규 2차 검수', title:'분담·동시 격발·지면 파쇄', notes:[
      '램파트가 아군의 피해를 분담하면 보호받은 캐릭터와 램파트 사이에 짧은 선을 표시합니다. 궁극기의 밀치기는 바깥으로 펼쳐지는 방패판으로 읽힙니다.',
      '캘리버의 궁극기 섬광이 실제 총구와 탄의 산개 방향을 따릅니다.',
      '텍톤은 첫 지면 파쇄와 초월 여진을 각각 다른 형태로 표시합니다. 기존 공격 범위와 피해는 유지했습니다.'
    ]},
    {version:'B303', kind:'퀴버 연출', title:'역행 궤도의 발사와 귀환', notes:[
      '퀴버의 역행 궤도에 굵은 축 방향 섬광과 쐐기형 잔상을 추가했습니다. 반전 지점과 돌아오는 탄의 방향이 더 선명하게 보입니다.',
      '전진과 귀환에 실제로 적중하면 진행 방향을 따라 다른 파편이 나타납니다. 사격, 탄약, 피해와 판정은 기존과 같습니다.'
    ]},
    {version:'B302', kind:'글리프 리워크', title:'글리프의 복합 인장', notes:[
      '열각의 투사체와 결각의 둔화 범위를 서로 다른 모양으로 표시합니다. 홀에 기록된 열 룬은 삼각형, 결 룬은 사각형입니다.',
      '복합 인장은 지정 위치를 0.24초 동안 예고한 뒤 발동합니다. 룬 순서에 따라 마름모, 교차선, 파편, 모서리로 발동을 구분합니다.',
      '예고를 보고 범위를 벗어나거나 시전자를 넉백으로 방해할 수 있습니다.'
    ]},
    {version:'B301', kind:'퀴버 특별 리워크', title:'퀴버의 왕복탄과 탄창 운용', notes:[
      '정밀 특수 사격은 적에게 처음 유효 피해를 주면 일반 탄약 한 발을 돌려줍니다. 연사 특수 사격은 탄약 세 발을 예약하고 매 격발 때 현재 조준을 읽습니다.',
      '역행 궤도는 최대 네 발을 한 발로 모읍니다. 0.34초 뒤 시전자의 당시 위치를 향해 한 번 돌아오며, 진행 방향마다 적중 표시와 소리가 달라집니다.',
      '정밀과 연사의 지상 대기 파지, 총구 효과와 반동을 구분했습니다. 탄이 돌아서는 순간에는 시전자 쪽에도 귀환 지점을 표시합니다.'
    ]},
    {version:'B300', kind:'전투 가독성', title:'병장·참격·사격과 난전 연출', notes:[
      '레반트의 삼중 병장과 녹스의 무영 교차가 다음 타격의 방향과 범위를 예고합니다. 대검, 창, 철퇴의 궤적과 녹스의 교차 마무리를 더 뚜렷하게 표시합니다.',
      '퀴버의 특수 사격과 한계 초과는 소비한 탄수, 전술 장전은 실제 보충한 탄수를 표시합니다.',
      '메리디언의 층별 충격 순번, 업드래프트의 상승·밀치기 경계, 래티스의 격자 회랑을 더 읽기 쉽게 다듬었습니다.',
      '바리온의 사건의 지평선은 바깥쪽에서 수렴하고 실제 적중 표시는 대상 위에 나타납니다.'
    ]},
    {version:'B299', kind:'전투 가독성', title:'텟센·포포·바리온 전투 연출', notes:[
      '텟센의 철무 폭풍이 이동하는 시전자와 함께 예고 범위를 표시하고, 접힌 부채의 전방 마무리와 펼친 부채의 원형 마무리를 다르게 그립니다.',
      '포포의 별빛 봉합이 실제로 회복한 캐릭터에 십자 표시를 남깁니다.',
      '바리온이 방벽과 궁극기를 쓸 때 각각 다른 자세를 취하고, 사건의 지평선이 안쪽으로 모이는 화살촉과 적중 표시를 그립니다.'
    ]},
    {version:'B298', kind:'모션·연구소', title:'포지 외골격과 모션 비교 연구소', notes:[
      '포지 외골격의 후진 다리 장갑이 움직임을 덜 가리도록 다듬고, 발 장갑이 부츠 방향을 따라가게 했습니다.',
      '모션 비교 연구소에서 같은 배율로 두 캐릭터의 대기·전진·후진·급반전·점프를 살펴볼 수 있습니다.',
      '공용 접촉 호와 탄두·꼬리의 그리기 코드를 분리했습니다.'
    ]},
    {version:'B297.1', kind:'엔진 구조', title:'공용 엔진 모듈 및 개발 기반', notes:['공용 접촉 효과, 음향, 설정, 입력 및 HUD 코드를 분리했습니다.','기존 캐릭터 구성과 전투 규칙을 유지합니다.','입력 정책을 TypeScript 기반으로 전환했습니다.']},
    {version:'B297', kind:'모션·편의', title:'후진 보행과 업데이트 기록', notes:[
      '후진 이동 중 발 교대와 접지 동작을 개선했습니다.',
      '타이틀과 로비에서 현재 빌드와 이전 변경 사항을 확인할 수 있습니다. 오프라인에서도 열립니다.',
      '아군·적군 표식과 범위 테두리의 공통 그리기 코드를 정리했습니다.'
    ]},
    {version:'B296', kind:'엔진 구조', title:'이펙트 엔진 첫 모듈화', notes:[
      '공통 FX 선택 경로를 분리했습니다. 기존 공격·지원 판정과 이펙트 디자인을 유지합니다.',
      '저장 데이터, 기존 연구소 및 오프라인 실행 호환성을 검증했습니다.'
    ]},
    {version:'B295', kind:'제작 기반', title:'캐릭터 제작·모션·품질 규격', runtime:'B294', notes:[
      '70명 캐릭터의 제작 데이터와 관절·무기·모션 품질 승인 기준을 마련했습니다.',
      '게임 플레이 자체는 변경하지 않았습니다.'
    ]},
    {version:'B294', kind:'전투·모션', title:'보행 개선 및 궁극기 비교', notes:[
      '스위치백·트라이곤의 이동 중 양쪽 다리 교대를 복원했습니다.',
      '아르카눔·루베르·아스트레아·케스트럴·맨티스·베스퍼의 궁극기와 전투 기믹을 검수했습니다.',
      '70인 궁극기 비교 연구소를 추가했습니다.'
    ]},
    {version:'B293', kind:'전투·모션', title:'스위치백 하체와 6인 검수', notes:[
      '스위치백의 하체 방향과 골반 연결을 개선했습니다.',
      '라이멘·시구레·모노리스·배라지·오닉스·칸토르의 전투 판정과 연출을 개선했습니다.'
    ]},
    {version:'B292', kind:'전투', title:'방벽·요격·계약과 6인 검수', notes:[
      '배너렛의 방벽, 인터셉트의 투사체 요격, 에스크로의 피해 유예를 개선했습니다.',
      '리퍼·벡터·넥서스의 전투 기믹을 재검수했습니다.'
    ]},
    {version:'B291', kind:'전투·모션', title:'전투 정체성 및 공통 골반 개선', notes:[
      '풀크럼의 특수탄과 메리디언의 층간 전투를 개편했습니다.',
      '트라이곤의 공통 골반 연결을 복원했습니다.'
    ]},
    {version:'B290', kind:'전투·모션', title:'탑승 도약과 6인 검수', notes:[
      '밸러스트 탑승 상태의 도약 높이를 개선했습니다.',
      '비탈리스·펜듈럼·리벳·밴티지·그레이븐·오르빗을 검수했습니다.'
    ]},
    {version:'B289', kind:'전투', title:'스위치백 소총 전투 개편', notes:[
      '정밀·연사 태세, 양손 소총 파지 및 무기 변형을 개선했습니다.'
    ]}
  ];
  const known = '일부 특수형 전환과 실제 기기에서의 모션 품질은 계속 검수 중입니다.';
  function element(tag, text, className) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    if (className) el.className = className;
    return el;
  }
  function setup() {
    if (document.getElementById('breachReleaseNotes')) return;
    const titleTools = document.querySelector('.btTools');
    const lobbyTools = document.querySelector('#deckUtility .deckTools');
    if (!titleTools || !lobbyTools) return;
    const style = element('style');
    style.textContent = `
      #breachReleaseNotes{box-sizing:border-box;position:fixed;inset:0;margin:auto;width:min(720px,94vw);max-height:88vh;max-height:88dvh;max-width:94vw;padding:0;color:#e4efef;background:#14242f;border:1px solid #638f92;border-radius:12px;box-shadow:0 24px 90px #000b;overflow:hidden;font-family:inherit;line-height:1.55;text-align:left}
      #breachReleaseNotes::backdrop{background:#061018d9}
      #breachReleaseNotes[open]{display:flex;flex-direction:column}
      #breachReleaseNotes .brn-head{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:14px 16px;border-bottom:1px solid #415e68;flex:none}
      #breachReleaseNotes h2{font-size:clamp(17px,4vw,23px);margin:0;color:#e4efef;line-height:1.3}
      #breachReleaseNotes .brn-close{flex:none;min-height:44px;padding:8px 14px;color:#e4efef;background:#213943;border:1px solid #6e9c9d;border-radius:6px;cursor:pointer}
      #breachReleaseNotes .brn-body{overflow:auto;overscroll-behavior:contain;min-height:0;padding:14px 16px 22px;touch-action:pan-y;-webkit-overflow-scrolling:touch}
      #breachReleaseNotes .brn-version,#breachReleaseNotes .brn-known{font-size:13px;color:#b4ccd0;margin:0 0 12px}
      #breachReleaseNotes .brn-entry{padding:12px 0;border-top:1px solid #344b55}
      #breachReleaseNotes .brn-meta{font-size:11px;color:#a9d9cf;font-weight:700;letter-spacing:.035em;margin:0 0 3px}
      #breachReleaseNotes h3{font-size:16px;margin:0 0 6px;color:#edf4f3}
      #breachReleaseNotes ul{padding-left:20px;margin:0;font-size:13px;color:#d0e0e1}
      #breachReleaseNotes li{margin:3px 0}
      #breachReleaseNotes .brn-known{border-top:1px solid #415e68;padding-top:12px;margin:0}
      @media(max-height:450px){#breachReleaseNotes{max-height:94dvh}#breachReleaseNotes .brn-head{padding:6px 12px}#breachReleaseNotes .brn-body{padding:8px 12px 14px}}
    `;
    document.head.append(style);
    const dialog=element('dialog');
    dialog.id='breachReleaseNotes';
    dialog.setAttribute('aria-labelledby','breachReleaseNotesTitle');
    const head=element('header',null,'brn-head');
    const heading=element('h2','업데이트 기록');heading.id='breachReleaseNotesTitle';
    const close=element('button','닫기','brn-close');close.type='button';
    head.append(heading,close);
    const body=element('div',null,'brn-body');
    body.tabIndex=0;
    const build=document.querySelector('meta[name="breach-build"]')?.content || '확인 불가';
    body.append(element('p','현재 실행 중인 빌드: '+build+' · 배포 기록 (B289 이후 주요 변경)','brn-version'));
    const current = releases.findIndex(r=>r.version===build);
    for (const r of releases.slice(Math.max(0,current))) {
      const article=element('article',null,'brn-entry');
      article.dataset.version=r.version;
      article.append(element('p',r.version+' · '+r.kind+(r.runtime?' · 런타임 '+r.runtime:''),'brn-meta'),
        element('h3',r.title));
      const list=element('ul');
      for (const note of r.notes) list.append(element('li',note));
      article.append(list);body.append(article);
    }
    body.append(element('p',known,'brn-known'));
    dialog.append(head,body);document.body.append(dialog);
    let opener=null;
    function open(event) {
      opener=event.currentTarget;
      if (!dialog.open) { dialog.showModal(); body.scrollTop=0; close.focus(); }
    }
    close.addEventListener('click',()=>dialog.close());
    dialog.addEventListener('close',()=>{if(opener?.isConnected) opener.focus();});
    dialog.addEventListener('keydown',event=>event.stopPropagation());
    const titleButton=element('button','업데이트 기록');titleButton.id='btReleaseNotes';titleButton.type='button';
    titleButton.addEventListener('click',open);titleTools.append(titleButton);
    const card=element('article');
    const lobbyButton=element('button','업데이트 기록 열기');lobbyButton.id='lobbyReleaseNotes';lobbyButton.type='button';
    lobbyButton.addEventListener('click',open);
    card.append(element('h3','업데이트 기록'),element('p','최근 배포된 변경 사항을 확인합니다.'),lobbyButton);
    lobbyTools.append(card);
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',setup,{once:true});
  else setup();
})();
