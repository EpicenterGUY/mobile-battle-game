# BREACH Manager (Dot) · B313-RC-FIX 독립 검수

**기준**　활성 후보 9adfc4d6, 기존 게임 763bb28d, RC 기록 66e93321. 최초 버전 전환 0868f178, 최종 게임 및 패키징 5f909f7c. 검수 이력 커밋은 ZIP의 RESTORE.txt에서 확인한다. 소유자 승인 전까지 수정·통합·push·배포를 하지 않는다.

## 1. 복원

ZIP을 새 디렉터리에 풀고 `sha256sum -c SHA256SUMS`를 실행한다. 복원용 저장소는 9adfc4d6과 조상 이력이 필요하다. 공개판과 활성 후보의 작업 폴더를 전환하지 않는다. 독립된 복사본의 저장소 최상위에서 아래 명령을 실행한다. ZIP의 절대 경로를 Z에 지정한다.

```sh
git bundle verify "$Z/B313RC-FIX.bundle"
git fetch --no-tags "$Z/B313RC-FIX.bundle" refs/heads/b313-rc-fix
git checkout --detach FETCH_HEAD
git diff --name-status 9adfc4d6 HEAD
git diff 9adfc4d6 5f909f7c -- breach/sw.js breach/index.html breach/manual.html breach/ui/release-notes.js breach/tools/cfx/stage_candidate.py
```

evidence/runtime.json의 55개 해시와 대조한다. 9adfc4d6과 다른 런타임은 4개다. index.html에서 후보 배포용 버전, 주소의 ?v=B313만 되돌려 비교하면 동일해야 한다. 실제 게임 변경은 허용하지 않는다. 아래 직접 재현은 5f909f7c 체크아웃에서 원본 검수 결과와 같은 실행 SHA가 나온다.

## 2. 온라인 복귀와 업데이트

원격 주소로 테스트하지 않는다. PUB, BASE, PRE는 각각 별도 로컬 5f67d39c, 9adfc4d6, 84a259fe 저장소 최상위 경로다. 아래 재현은 Linux, Chromium 156, Playwright Python 1.62, Python 3.12를 사용한다. split은 Chromium 전용이며 로컬 시험 브라우저의 워커에서만 네트워크 복귀를 지연시킨다. 끝나면 브라우저 세션이 폐기된다.

```sh
D=$(mktemp -d)
E="$Z/evidence"
export PYTHONPATH="$PWD/breach/tests"
python3 "$E/race.py" "$BASE" 15 natural
python3 "$E/race.py" "$PWD" 15 natural
python3 "$E/race.py" "$BASE" 4 split
python3 "$E/race.py" "$PWD" 4 split
python3 breach/tests/browser_d03.py "$D/cold" --trace-on-failure
for i in 1 2 3; do
  python3 breach/tests/browser_d03.py "$D/hot$i" --live-reconnect --trace-on-failure
done
python3 "$E/update.py" "$PUB" "$PWD" warm pc 360 cover inner
python3 "$E/update.py" "$PUB" "$PWD" normal pc
```

- race.py는 관측 자료를 출력한다. 종료 코드만으로 판단하지 않는다. first와 events가 최초 확인이며 final은 수동 복구가 포함될 수 있다. 수정 전 natural의 실패율은 고정되지 않는다. split에서 구버전 워커의 ERR_INTERNET_DISCONNECTED와 페이지 ERR_FAILED를 확인하고, 수정 후에는 page 200 false, worker 빈 목록을 확인한다.
- PC → 360px → 접힘 → 펼침 순서를 유지한다. 최초 온라인 응답 본문과 실제 입력 성공을 확인한다. 오프라인에서의 버전 확인은 실패해야 하며 캐시 성공으로 처리하면 안 된다. D-03의 result 화면은 기존 end() 호출로 진입한다.
- update.py는 로컬 동일 출처에서 게임 경로를 전환하고 B312 타이틀의 실제 업데이트 버튼을 누른다. warm은 JS 응답에 600초 HTTP 캐시를 허용한다. 최종 체크아웃과 별개로 0868f178을 대상 경로로 지정해 warm pc를 재현하면 최초 로드 혼용을 검출할 수 있다. 전환 직후, 새로고침, 오프라인 및 재연결 후 두 번째 오프라인에서 44개 캐시와 23개 로드 파일의 차이, 기존 설정과 저장값, 구 캐시 제거를 확인한다.

## 3. 필수 회귀

```sh
T=breach/tests
python3 breach/tools/dev.py verify --profile full --out "$D/full"
python3 "$T/browser_b309_lens_compare.py" --set b313 --damage --reference "$PUB" --out "$D/damage"
python3 "$T/browser_f01r.py" "$PRE" . "$D/rifle"
python3 "$T/browser_b313_reaper_conditions.py" --reference "$BASE" --out "$D/reaper"
python3 breach/tools/cfx/tecton_check.py --reference "$BASE" --out "$D/tecton.json"
python3 breach/tools/cfx/glacier_contact.py --reference "$BASE" --out "$D/glacier.json"
python3 breach/tools/cfx/caliber_review.py --reference "$BASE" --out "$D/caliber"
python3 breach/tools/cfx/stage_candidate.py --out "$D/stage" --standalone "$D/test.html" --review switchback,reaper,caliber,tecton,glacier
```

기존 B290 착지 간헐 실패, D-05 서명 18조건과 보행 자동 판정 공백, 효과 미확인 230건 및 기존 승인 이력을 유지한다. 실기기 결과는 FOLD7.md에 따로 기록한다. 최종 승인 전 공개하지 않는다.
