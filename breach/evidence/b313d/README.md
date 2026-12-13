# B313 전수 진단 후 첫 개선 · 리퍼와 텟센

코드 `218cb80dd1809551b392c2adf3822d608b1454c0` · 기준 `953735f14a862eac3a1a09e0b20b42e546f85300` · [70인 표](../../B313_ROSTER_FX_AUDIT.md)

[PC 1280×800](kit-1280.jpg) · [커버 360×840](kit-360.jpg) · [내부 656×728](kit-656.jpg)

각 요약은 평타, S 전후, E 전후, Q 순서다. 아래 전체 시트는 우향 시전자·표적, 좌향 시전자·표적 순서로 각 두 행씩 base와 new를 짝지었다. 번호는 런타임 ID다. 기본 거리는 90px, 120Hz, 무변이, 고정 난수다. 두 Fold 화면은 Chromium 터치 모의·저품질·동작 감소다.

|영웅|PC|커버|내부|
|---|---|---|---|
|리퍼|[B](18-B-1280.jpg) [S](18-S-1280.jpg) [E](18-E-1280.jpg) [Q](18-Q-1280.jpg) [SP](18-SP-1280.jpg) [EP](18-EP-1280.jpg)|[B](18-B-360.jpg) [S](18-S-360.jpg) [E](18-E-360.jpg) [Q](18-Q-360.jpg) [SP](18-SP-360.jpg) [EP](18-EP-360.jpg)|[B](18-B-656.jpg) [S](18-S-656.jpg) [E](18-E-656.jpg) [Q](18-Q-656.jpg) [SP](18-SP-656.jpg) [EP](18-EP-656.jpg)|
|텟센|[B](63-B-1280.jpg) [S](63-S-1280.jpg) [E](63-E-1280.jpg) [Q](63-Q-1280.jpg) [SP](63-SP-1280.jpg) [EP](63-EP-1280.jpg)|[B](63-B-360.jpg) [S](63-S-360.jpg) [E](63-E-360.jpg) [Q](63-Q-360.jpg) [SP](63-SP-360.jpg) [EP](63-EP-360.jpg)|[B](63-B-656.jpg) [S](63-S-656.jpg) [E](63-E-656.jpg) [Q](63-Q-656.jpg) [SP](63-SP-656.jpg) [EP](63-EP-656.jpg)|

SP·EP는 추가 조건이다. 리퍼는 120px와 영혼 3개, 텟센은 90px와 열린 부채로 시작한다. 리퍼의 95px 바깥날과 영혼 소모, 텟센의 S 닫기와 E 펼친 쓸기를 확인한다.

## 화면 판독과 임시 재평가

- **리퍼 C → B**. 기본 낫날은 t18에 피해와 함께 호가 생긴다. 기존 S/E는 피해가 먼저 들어간 뒤 낫을 들어 올렸고, 넓은 호가 두 버튼의 진행을 가렸다. 새 S는 첫 타격에서 낫 끝과 바깥날이 이어진다. t3~9에 갈고리가 내려가고 t12~24에 안쪽으로 걷힌다. E는 올려 베며 절단면이 엇갈리고 영혼 소비 시 조각이 돌아온다. 95px 구분과 실제 범위선은 유지했다. Q의 세 번 수확은 그대로다. 커버에서 E의 두 절단면과 피해 숫자가 겹치고 Q 중심의 반복 원형이 남아 있어 B로 두었다.
- **텟센 B → A**. t18 평타 부챗살과 Q 두 차례의 분리·마무리를 보존했다. S는 t0부터 경첩을 축으로 철제 테두리와 서로 다른 면이 돌아 나오며 t9~16에 면이 넓어지고 t24부터 접혀 빠진다. 열린 상태에서는 반대로 닫힌다. E는 접은 부채의 직선 찌르기에서 양옆 날이 갈라진다. 열면 긴 날들이 옆으로 회전하며 빠진다. 저품질에서도 S의 면과 E의 날이 구별된다. 좁은 화면에서 닫힌 E의 끝과 표적 숫자는 실전 재검 대상이다.
- 두 영웅의 **평타와 Q 672쌍이 캔버스 캡처 기준 동일**하다. 수정하지 않은 기존 Q는 전수 진단 때의 평가를 유지한다. 이번 임시 등급은 네 버튼 간 편차에 대한 판단이며 실기 승인 대기다.

## 동기와 회귀

[비교 집계](comparison.json) · [거리와 각도](ranges.json) · [흔들림](motion.json) · 실제 무기 좌표 [PC](contact-1280.json) [커버](contact-360.json) [내부](contact-656.json)

- 8개 기본 동작 96쌍과 추가 조건 48쌍을 비교했다. [PC](1280.json)·[커버](360.json)·[내부](656.json) 합계 1,872쌍의 시점과 9,024개 틱의 표적 HP·좌표·둔화, 시전자 좌표·잠금·쿨다운·자원 및 소유 FX 위치·반경·방향·수명을 대조했다. 상태 차이는 없었다.
- t0은 시전 직후 첫 틱이다. 스킬 호출 전 표적 HP 2000을 기준으로 즉시 피해를 포함한다. 기본 S/E와 SP/EP 96개 경로에서 t0에 피해가 들어갔다. 그릴 때 다각형에서 낫 끝과 부채 중앙 살 끝을 직접 읽어 월드 좌표로 역변환했다. 공격 중심 기준 전방이 +x, 아래가 +y다. 이펙트 시작점과 끝점의 차이는 각 표본에서 0.01px 미만이다. PC 우향 시전자 리퍼 S는 (71.994, −11.407), E는 (73.133, −6.853), 텟센 S는 (44.183, 1.711), E는 (44.146, 1.620)이다. 첫 접점만 고정하고 잔상은 분리한다. 판정은 기존 부채꼴이다. 무기 길이와 판정 반경이 같다는 뜻은 아니다.
- 평타 t18, 리퍼 Q t21·62·103, 텟센 Q t26·71에 피해와 무기 위치를 확인했다. Q는 광역 효과와 시차가 있어 무기 끝과 표적의 직접 접촉을 요구하지 않는다. 같은 조건에서 본 첫 평타 기준이다. 연속 평타 전 단계, 모든 변이, 임의 경사와 모든 카메라 조건까지 검증한 것은 아니다.
- 반경 r에서 표적 중심 r+10과 r+12, 시야각 1.14와 1.18라디안으로 안팎을 분리했다. 64건의 명중·빗나감 및 피해·쿨다운·둔화·밀림이 기준과 같았다. 공개 B312 대비 206개 피해·상태와 70인 돌진 검사에서 변화 없음. 568개 접촉 샘플, 90개 Canvas/dispatch와 12개 전투 경로, B307 화면별 28경로 및 full 27/27 통과.
- 첫 시안은 후반부 시전자 표식과 범위선의 비중이 역전되며 리퍼 S/E와 텟센 S의 vshake가 0.17·0.32·0.75까지 올랐다. 시전자 표시와 리퍼 보조선의 여운을 먼저 정리해 중심 이동을 안정시켰다. 최종 8동작 모두 B312 대비 +0.15 이내다. 실제 기기, 소리, 장시간 난전 및 PWA 갱신은 미검증이다.

## 재현

breach 폴더에서 REF는 기준 코드, PUBLIC은 공개 B312의 저장소 루트를 가리킨다. 전후 raw 캐시 경로는 각각 별도로 둔다. 세 테스트는 독립 프로세스로 실행한다.

```sh
python tests/browser_b313_blades.py --root "$REF" --cache /tmp/rpre --out /tmp/rlook
python tests/browser_b313_blades.py --reference /tmp/rpre --cache /tmp/rpost --out /tmp/rcheck
python tests/browser_b313_blade_contacts.py --out /tmp/rcheck
python tests/browser_b313_blade_ranges.py --reference "$REF" --out /tmp/rcheck
python tests/browser_b312_motion_survey.py --root "$PUBLIC" --out /tmp/rpublic --every 2 --full --only 19,64
python tests/browser_b312_motion_survey.py --out /tmp/rnew --every 2 --full --only 19,64
python tests/browser_b309_lens_compare.py --set b313 --damage --reference "$PUBLIC" --out /tmp/rdamage
python tests/browser_contact_cues.py --reference "$PUBLIC" --out /tmp/rcontacts.json
python tests/browser_b308_dash_contact.py --survey --reference "$PUBLIC" --out /tmp/rdash
python tests/browser_b307.py --paths-only --out /tmp/r307
cd ..
python breach/tools/dev.py verify --profile full --out /tmp/rfull
```
