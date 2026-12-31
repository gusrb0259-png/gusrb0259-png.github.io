# PT 노트 (트레이너 개인 회원 노트 사이트) — 뼈대 키트

> 이 저장소는 다른 트레이너가 만든 PT 노트 시스템의 **뼈대**를 받은 것. 회원 정보는 없음(샘플 회원 1명만).
> 아래 '처음 세팅'이 끝나면 이 섹션의 체크를 채우고, 그다음부터는 아래 운영 설명을 따른다.
> 설명 속 '트레이너' = 이 사이트 주인 선생님. 'OO' = 회원 이름 자리. 날짜·요청 기록은 원래 사이트에서 정한 규칙의 출처.

## 처음 세팅 (Claude가 순서대로 — 선생님에게는 꼭 필요한 것만 물어볼 것)
1. **선생님 정보 받기**: 이름, 센터·지점, 연락처(PT 안내서 마지막 장), 자격·경력(안내서 1장), 가격표(안내서 7장 — 같은 지점이면 그대로 둬도 됨), 원하는 테마 색.
2. **GitHub 사이트**: 선생님 GitHub 계정에 저장소 `<아이디>.github.io` 만들고(공개) 이 폴더 내용 올리기 → Settings → Pages → main 브랜치 /(root) 로 켜기. 사이트 주소 = `https://<아이디>.github.io`.
   - `assets/site.js` 채우기(trainer·brand·branch·site). 전체에서 `gusrb0259-png.github.io` 를 실제 주소로 바꾸기(회원 index.html og:image 등).
   - 선생님 페이지 폴더 `coach-co8rde/` 을 **추측 못 하는 이름** `coach-<랜덤 소문자·숫자 6자>/` 로 바꾸고, 전체에서 `coach-co8rde` 글자도 바꾸기. 이 주소는 선생님만 앎.
3. **출석 창고(구글 Apps Script)** — 선생님 구글 계정으로:
   - 구글 시트 새로 만들기(이름 "PT노트 출석") → 확장 프로그램 → Apps Script → `_tools/attendance_apps_script.gs` 내용 통째로 붙여넣기.
   - `python3 _tools/make_key.py` 로 선생님 열쇠·지문 만들기 → 지문을 코드의 `RT_KEY_HASH` 에(저장소의 .gs 파일에도) 넣기. **열쇠는 선생님에게만 대화로 전달, 파일에 저장 금지.**
   - (인바디 결과지 자동 읽기를 쓰려면) 편집기 왼쪽 '서비스 +' → Drive API 추가.
   - 배포 → 새 배포 → 유형 '웹 앱', 실행 = 나, 액세스 = 모든 사용자 → 권한 승인 → 웹 앱 URL을 `assets/site.js` 의 `att_api` 에.
   - Claude가 선생님 컴퓨터의 내장 브라우저를 쓸 수 있고 구글 로그인이 돼 있으면 Claude가 직접(아래 '창고 배포는 Claude가' 참고), 아니면 선생님께 단계별로 안내.
4. **선생님 폰 연결**: `https://<사이트>/<coach 폴더>/#key=<열쇠>` 를 선생님 폰(평소 쓰는 브라우저·홈 화면 앱)에서 한 번 열기 → 홈 화면에 추가.
5. **테마**(선생님이 원하면): 아래 '테마 바꾸는 곳' 순서대로.
6. **PT 안내서**: guide.html(폰)·intro.html(아이패드)의 `[자격 n]`·`[경력]`·`OOO` 빈칸 채우기, `guide/placeholder.svg` 자리에 선생님 사진·비포애프터(회원 동의받은 것만)·화면 그림 넣기. 화면 그림(2장 '보기' 칸)은 샘플/실제 회원 노트를 Playwright로 찍어서.
7. **샘플 회원** `m/sample-k7d2qx/` 은 확인용 — 실제 회원이 생기면 지우고 members.js 에서도 빼기.
8. 끝나면 커밋·푸시, 사이트 열어서 확인, 이 '처음 세팅' 체크 표시.

### 처음 세팅 진행 (2026-11-11~12)
- [x] 1 정보: 박현규 · GYMTOS 도당점 · 테마 블랙+골드 (남 #1C1C1E+금 #C9A227 / 여 2026-11-12부터 "에르메스 대표색 느낌" 오렌지 #D35C14 + 브라운 #4A2A17 — style.css F 변수·exicons F·icons/F·food/F·coach .F·여성 회원 index theme-color·og.jpg(오렌지 배경+브라운 띠). PT 안내서 guide·intro 색은 그대로. 화면에 브랜드 이름은 안 씀). 가격표 그대로. **연락처·자격·경력은 나중에 받기로 함(트레이너 요청) — guide.html·intro.html 빈칸 남아 있음**
- [x] 2 GitHub: gusrb0259-png/gusrb0259-png.github.io, Pages main /(root) 켬. 선생님 페이지 coach-co8rde/
- [x] 3 출석 창고: 구글 시트 "PT노트 출석"(id 18po4y_uM6DBckDWfApIqwXTuUhIlMuy9_-p9Pcy1oXk) + 독립 Apps Script 프로젝트(1AJEhpYyWzXEGr07jgRd8WwWJe4ZbdJO5nqMHEeOsACfoQhUuaSOl04qn, Drive API 추가). 시트에 붙은 스크립트가 아니라서 붙여넣을 때 book_()의 `p.getProperty('SS')` 뒤에 `|| '<시트 id>'` 를 붙여서 넣음 — 재배포 때도 똑같이. 웹 앱 주소는 assets/site.js att_api.
- [ ] 4 선생님 폰 연결 (열쇠는 대화로 전달함)
- [ ] 6 PT 안내서 연락처·자격·경력·사진
- [ ] 7 샘플 회원은 첫 실제 회원 생기면 지우기

## 테마 바꾸는 곳 (선생님마다 자기 색)
- `assets/style.css` 맨 위 `:root` 색 변수(남 테마)와 `:root[data-sex="F"]`(여 테마) — 화면 대부분은 여기 변수만 바꾸면 됨. 그 밖에 #1F3864·#C2185B·#17294B 를 직접 쓴 곳 grep.
- `assets/exicons.js` 움직이는 아이콘 색(사람·기구·자극 부위, M/F).
- `assets/icons/M|F/` PNG 아이콘: `python3 _tools/make_icons.py assets/icons/M "<남 색>"` / F (+ make_icons_smith.py).
- `assets/muscle/`, 식단 그림(`_tools/make_diet_web.py`), 회원 og.jpg(테마색 배경), 회원 index.html·선생님 페이지의 theme-color, coach `manifest.webmanifest`.
- 로고 `assets/logo.png`(같은 센터면 그대로). PT 안내서 guide.html·intro.html 의 색.
- 바꾼 뒤 Playwright로 남·녀 회원 화면·선생님 페이지(폰 390px·아이패드 1180px) 찍어서 확인.

---


박현규 트레이너(GYMTOS 도당점)의 회원별 PT 노트 사이트. 깃허브 페이지로 공개: https://gusrb0259-png.github.io
답변은 항상 한국어로.

## 다른 선생님이 자기 Claude로 작업할 때 (2026-11-12 팀장 박현규 "선생님들 GitHub로 개인적으로 수정 가능하게")
- 이 저장소는 팀장 박현규(GitHub gusrb0259-png) 것. 선생님들(박준형·김애진·장동욱·이예찬·정현식)은 협업자로 초대받아 각자 Claude(클라우드 세션)로 작업할 수 있음. 선생님용 설명서 = Claude Docs "내 Claude로 PT 노트 고치기 — 선생님 설명서".
- **대화 시작 때 누구인지 확인**: 사용자가 이름을 안 밝혔으면 먼저 "어느 선생님이세요?"라고 물을 것. 단, 팀장 계정에만 있는 pt-note-start 스킬로 시작했으면 팀장이니 묻지 않음. 박현규 = 팀장(모든 작업 가능).
- 팀장이 아닌 선생님이면:
  - **그 선생님 담당 회원만** 고침. 담당은 data.js `tid`/`trainer`, 폰에서 만든 회원은 창고 coach:roster의 t·profile.trainer, 팀장이 바꾼 건 coach:assign — 저장소만으로 담당을 모르겠으면 선생님에게 "OO 회원님 담당 맞으세요?" 확인. 다른 선생님 회원이면 정중히 거절.
  - 그 선생님이 만드는 새 회원 정식 노트는 data.js에 `trainer: "<이름>"`(tid는 팀장 화면 선생님 관리에서 — 모르면 비움), og.jpg 띠 "담당 <이름> 트레이너".
  - **건드리지 않는 것**: assets/(style.css·app.js·exicons.js·icons·site.js 등 공통), coach-co8rde/(선생님 페이지·PT 안내서), index.html·404.html, _tools/attendance_apps_script.gs, 이 CLAUDE.md의 규칙. 이런 요청은 "팀장님과 상의할 부분이에요"라고 안내. 예외: 새 종목 아이콘이 꼭 필요하면 그렇게 말하고 팀장 확인을 받으라고 안내.
  - 출석 창고(Apps Script) 배포·구글 계정 작업은 하지 않음(팀장 컴퓨터에서만).
  - 커밋은 브랜치 + PR로(main에 직접 push 금지). PR 제목에 선생님 이름과 회원 이름. 회원 링크를 같이 알려 주고 "팀장님이 합치면 1~2분 뒤 반영"이라고 안내.
  - 선생님 링크·열쇠(#key=…)를 받지도 저장하지도 말 것.
- 루틴을 data.js로 고치기 전 '폰에서 고친 루틴' 확인 규칙(아래)은 선생님에게도 똑같이.

## 운영 원칙 (2026-11-03 트레이너 요청)
- "OO 회원님 자세 복습지 / 루틴 / 식단 만들어줘" → 이제 결과물은 **그 회원의 PT 노트에 최신화**하는 것.
- 그 회원 PT 노트가 없으면 **새로 만들고** 거기에 적용. 끝나면 회원 주소를 알려줌.
- 수정 후에는 커밋 → `git push` (main). 반영까지 1~2분.
- (2026-11-03 요청) PT 노트를 만들거나 고치면 **회원님께 보낼 링크를 항상 같이** 보냄: `https://gusrb0259-png.github.io/m/<주소>/` (특정 화면은 끝에 `#routine`, `#form-<id>` 등).

## 구조
```
index.html            짐토스 안내용 첫 화면 (회원 목록 없음)
robots.txt, .nojekyll 검색 차단 / Jekyll 끔
assets/site.js        사이트 기본 정보(2026-11-11): 트레이너 이름·센터·지점·사이트 주소·출석 창고 주소(att_api) — app.js·선생님 페이지가 읽음(회원 index.html·coach index.html에 script 태그)
assets/style.css      공통 디자인 (남 네이비 / 여 핑크, data-sex 로 분기)
assets/app.js         data.js를 읽어 화면을 그림 (아래 탭도 app.js가 그림: 홈·목표·루틴·복습지·식단·공지, 해시 주소 #home #goal #body(몸변화) #forms #form-<id> #routine #routine-mon~sun #diet #notice)
assets/exicons.js     움직이는 운동 아이콘(SVG) — PT 노트 화면은 이걸 먼저 씀 (아래 '움직이는 운동 아이콘')
assets/icons/M|F/     루틴일지 운동 아이콘 PNG (네이비/핑크, 192px). 종목명→아이콘은 app.js의 ICON_BY_NAME — exicons.js에 없는 이름(rest·treadmill 등)과 종이 루틴일지는 이 PNG
assets/logo.png       GYMTOS 브러시드 메탈 로고 (무채색)
m/<이름-랜덤6자>/     회원 한 명의 PT 노트
  index.html          껍데기 (제목·og 태그에 회원 이름)
  data.js             회원 데이터 — 내용 수정은 이 파일만
  og.jpg              카톡 미리보기 그림 (얼굴 없음, 네이비/핑크 배경 + "OOO 회원님")
  media/form-<id>/    복습지 영상·그림
_tools/make_icons.py  아이콘 생성 (python3 make_icons.py assets/icons/M "#1F3864" / F "#C2185B")
_tools/make_icons_smith.py 추가 아이콘만 그림: smith_bench_press·smith_row·smith_shoulder_press·smith_shrug·band_push_up(랙 안전바에 건 밴드를 손으로 쥐고)·incline_db_curl (2026-11-05)
_tools/make_food.py   종이 식단표 음식 그림 코드 (메모리 diet-log-code-2와 같음)
_tools/make_diet_web.py PT 노트 식단 탭 그림 → assets/food/<음식>.png + assets/food/M|F/ic_<끼니>.png
_tools/make_logo.py   로고 생성
_tools/anatomy_v3.py  인체모형 v3 (자극 부위 그림). build(경로, 앞 강조, 뒤 강조, sex="M"/"F")
```

## 회원 목록
| 회원 | 주소 | 성별 |
|---|---|---|
| 홍길동 (샘플, 가상) | m/sample-k7d2qx/ | M |
| 이다혜 | m/dahye-dfpttw/ | F |
| 홍지현 | m/jihyeon-d1xp2n/ | F |
| 백옥규 | m/okgyu-s4os2w/ | M |
| 채와와 (본명 송채원) | m/chaewon-ryfvmy/ | F |
| 양희란 | m/heeran-bh16wb/ | F |
| 유은정 | m/eunjeong-tojo9l/ | F |
| 송지혜 | m/jihye-693h3o/ | F |
| 전소희 | m/sohee-o8qtjv/ | F |
| 김민경 | m/minkyung-28f0xc/ | F |
| 최해리 | m/haeri-d06j2d/ | F |

## 폰에서 새 회원 노트 만들기 (2026-11-12 트레이너 "클로드 말고 PT 노트 안에서 이름만 넣으면 자동으로")
- 선생님 페이지 회원 목록 위 "＋ 새 회원 노트 만들기" → 이름·성별·PT 시작한 달·목표(선택) → 주소 `<이름 로마자>-<랜덤6>` 자동(성 빼고 이름만 로마자, coach index.html roman()) → 링크 복사·노트 열기.
- 저장: 창고 저장소 kv_set — `pub:m:<주소>:profile`(= data.js의 MEMBER와 같은 모양, routine·forms·diet 비어 있음) + `coach:roster`([{slug,name,sex,created}], 선생님 열쇠로만 읽기). 창고 재배포 필요 없음.
- 회원 노트: 그 주소엔 폴더가 없으니 GitHub Pages가 **/404.html**을 보여 줌 → 주소에서 회원 주소를 읽고 창고 GET ?m=<주소> 의 kv profile로 window.MEMBER를 만든 뒤 /assets/app.js 로 그림(폰에 ptnote:<주소>:profile 로 기억해서 창고가 느려도 열림). 카톡 미리보기 그림(og)은 없음.
- 선생님 페이지 LIST = members.js + coach:roster. 루틴은 선생님 폰 "✎ 새 루틴 만들기"로 바로 됨.
- **Claude가 이런 회원에게 복습지·식단 등을 올릴 때**: 그 주소로 `m/<주소>/` 폴더(index.html·data.js·og.jpg)를 만들어 정식 노트로 옮김 — profile 내용을 data.js로 옮기고 members.js에도 추가(roster엔 남아 있어도 중복 안 됨). 폴더가 생기면 404.html 대신 폴더가 열림.
- 아직 안 되는 것: PT 안내서(guide·intro)의 관리 현황 숫자, 다른 회원 루틴 가져오기 목록은 members.js 회원만 셈.

## 새 회원 PT 노트 만들기
0. **PT 시작일을 꼭 받기** (트레이너이 말해줌, "10월"처럼 달만 주면 그 달 15일로). 안 알려주면 물어볼 것. → data.js journey.start
1. 주소: `m/<이름 로마자>-<랜덤 소문자·숫자 6자>/` (예: jisu-k3x9qa). 추측하기 어렵게.
2. `m/sample-k7d2qx/index.html`·`manifest.webmanifest` 복사(스크립트 태그 그대로) → 제목·og:title·헤더 문구의 이름, og:image 경로, `<html data-sex>`, theme-color(남 기본 #0E1424 / 여 기본 #0B3550), 아이콘 icon-n|w(기본 테마), manifest 색·아이콘 바꾸기. (여자 회원은 기존 여자 회원 jihye-693h3o 폴더를 복사하는 게 쉬움)
3. data.js 작성 (아래 형식). 색은 sex에 따라 기본 테마(남 N / 여 W, 맨 아래 2026-11-28 색)로 자동.
4. og.jpg 생성: `python3 _tools/make_og.py m/<주소>/og.jpg "<이름>" N|W "<담당 이름> <직함>"` (남 기본 테마 = N / 여 기본 테마 = W, 색은 2026-11-28 기준. M·F는 옛 색이라 새 회원에게 쓰지 않음. 박현규는 "박현규 팀장", 다른 선생님은 "OOO 트레이너", 그룹 PT면 끝에 group).
5. 위 회원 목록 표에 추가하고, coach-co8rde/members.js에도 주소 추가.

## data.js 형식
- name, sex("M"/"F"), goal, care?(불편하거나 아픈 곳, 문자열·줄바꿈 가능 — 2026-11-12. 목표 탭 맨 위 주황 칸 + 선생님 페이지 회원 카드 ⚠ 한 줄. 선생님 폰에서 ✎로 고치면 창고 저장소 pub:m:<주소>:care 가 이김(빈 글자 = 지움). PT 안내서 데모에선 안 보임), journey{start:"YYYY-MM-DD"} (PT 시작일 — 있으면 홈에 '나의 PT 여정' 요약·목표 탭(#goal) 내용이 나옴, 없으면 숨김), notices[{date,title,body,link?}] (최신이 위), next_class(문자열 또는 null), diet(null이면 "준비 중", 문자열이면 그대로, 객체면 아래 식단 형식)
- forms[] (최신이 위): id, member?(그룹 PT에서 그 복습지 주인 — 히어로에 "OOO 회원님"), dir("media/form-<id>/"), date, exercise, exercise_en, part, targets[], benefit, key_point, good_points[3]{title,desc}, primary_muscles[{name,where}], secondary_muscles, feel_good, feel_stop, steps[3]{title,desc,chip,media,loop?}, do[3], dont[3]
- routine: version, updated, title, plan[3], key_point, note, cardio{minutes,options}, days[{day:"월"…"일", part, en, cardio:bool, rest?, cardio_only?(분, 유산소만 하는 날 · items:[] · note?), items[{name,en,tag?("메인"/"워밍업"/"선행"),tip,sets[[횟수,kg],…],form?,icon?}]}] — 횟수 자리에 "30초" 같은 글자, kg 자리에 null(=맨몸)도 됨
- diet 객체 (2026-11-05, 종이 다이어트 식단표 표준 틀과 같은 구성 — spec과 거의 같은 이름): member(그룹 PT면 식단 하는 사람), updated, title, title_en, rules[3], rules_note, key_point, stats[{label,value,unit}], formula[3]{icon,title,sub}, formula_result{title,sub}, carbs[]/prots[]{icon,name,amount} (단백질 칸 끝에 금색 "1종" 카드 자동), day_sub, day[]{icon,name,line1,line2,line3?}, lunch_do[], lunch_dont[], extras[]{icon,name,tag,lines[]}, notes_title, notes_sub, notes[]{icon,title,chip,desc}, safety
  - icon: 음식 이름(assets/food/<이름>.png: sweet_potato·rice_white·rice_brown·oatmeal·potato·chicken·beef·fish·egg·pork·tofu·shrimp·veg·salt·talk·clipboard) 또는 ic_끼니(ic_sun·ic_moon·ic_tray·ic_shaker·ic_water·ic_scale, 테마색). 새 음식은 make_food.py에 함수 추가 → make_diet_web.py 다시 실행
  - **끼니별로 정해진 식단** (2026-11-05, OO님 벌크업 식단처럼 메뉴가 정해진 경우): carbs/prots 대신 `meals[{no:"1식", name?, tag?("운동 후" → 금색 강조), note?, options[{label?, foods[{icon,name,amount?}]}]}]` — options가 2개 이상이면 사이에 '또는'. meals_title·meals_sub로 제목 변경 가능. carbs/prots·rules는 없어도 됨.
  - 음식 그림 추가(2026-11-05): bagel(베이글)·carbo(카보린 같은 탄수화물 보충제 파우치)
- 복습지·루틴·식단을 새로 올리면 notices 맨 위에 공지 한 줄 추가.
- **순환 루틴** (2026-11-04, 교대근무 등 쉬는 요일이 매주 다른 회원): routine.rotation: true, rotation_start:"YYYY-MM-DD", days[].day = "DAY 1"…"DAY N" (rest 날 없이 운동하는 날만).
  - 주소 #routine-d1 … dN. 루틴 탭 01 '순서 한눈에'(DAY 타일 + 7칸 채우는 '휴 · 근무표 따라' 타일).
  - 홈 '오늘 할 운동' = rotation_start부터 오늘 전까지 출석 체크한 날 수 ÷ N 의 나머지 + 1 → DAY 번호.
  - 출석률 = 출석 ÷ (지난 날 수 × N/7). 달력은 결석 표시 없이 출석 / 쉰 날만. 연속 출석은 3일 넘게 비면 끊김.
  - 종이 루틴일지도 같은 순서(DAY 1~N + 쉬는 날 타일, spec.rotation)로 만듦.
- **로테이션 날** (2026-11-06, OO님 — 주말에 한 번 부위를 골라서): days[] 한 칸을 `{ day:"토", part:"로테이션", en:"Free Pick", pick:["mon",…], items:[], note? }` → 홈은 "오늘은 골라서 하는 날!", 루틴 탭은 고를 수 있는 요일 카드(누르면 그 요일 루틴). 출석률엔 운동하는 날로 셈, PT 안내서 '주 n회'에선 빠짐. 코드 app.js pickList.

## 그룹 PT (2026-11-05 트레이너 요청)
- 그룹 PT는 페이지 하나를 같이 씀: name "A · B", 주소 m/<이름1>-<이름2>-<랜덤6>/, 출석도 한 줄(같이 오니까).
- og.jpg 문구 "MY PT NOTE · 함께하는 그룹 PT 노트", 위 막대는 "A·B 그룹 PT 노트"로 짧게.
- 루틴 tip에 파트너 운동 느낌(번갈아 1세트씩, 쉬는 쪽이 보조·횟수 세기). routine.cardio: null이면 유산소 줄이 안 나옴. (OO·OO v3부터 유산소 15분 — 무릎 때문에 천국의 계단 X)

## PT 여정 (2026-11-03 트레이너 요청)
- 회원과 1~12개월 함께 가는 느낌. 3단계: 1단계 기초(1~2개월: 머신 사용법·스트레칭·근육 이해) / 2단계 변화(2~7개월: 자신감·어느 순간 몸의 변화·머신 투어·반복 숙달) / 3단계 자립(7~12개월: 혼자서도·프리웨이트·다음 목표 또는 졸업).
- 홈에는 '나의 PT 여정' 요약(그래프+지금 단계), 자세한 건 '목표' 탭(#goal: 회원 goal 문구, 그래프, 3단계 카드).
- 단계 문구는 app.js의 STAGES. 그래프 선은 '몸의 변화·자신감' 개념 곡선(실측 아님, 회원마다 속도 다름 안내).
- 그래프 움직임 (2026-11-06 "시안D로 가자"): 화면 열 때마다 지금까지 선이 그려지고 → '지금 여기' 점이 톡 → 이름표 → 앞으로 갈 점선이 깃발 쪽으로 계속 흐름 + 깃발 펄럭 + 점에서 물결. style.css의 .jc-done·.jc-pop·.jc-lab·.jc-ahead·.jc-sonar·.jc-wave.
- **바프 모드** (2026-11-05, OO님 — 바디프로필이 목표라 의지가 큰 회원만 특별하게): data.js `journey: { start, mode: "bodyprofile", shoot?: "YYYY-MM-DD" }`.
  - 단계는 app.js의 STAGES_BP: 1단계 기초(0~2개월) → 2단계 벌크·근육 꽉 채우기(2~8개월) → 3단계 컷팅·바프 완성(8~12개월, 16주 컷팅).
  - **여성 회원은 핑크 골드** (2026-11-09 OO님 "여성 회원인 핑크 골드 컨셉으로"): sex "F"면 패널이 진한 로즈·와인 그라데이션 + 금색 테두리·띠(style.css `:root[data-sex="F"] .jpanel.bp`), 카메라 선 색은 --bp-ink. 남성은 네이비 골드 그대로.
  - 그래프는 진한 네이비+금색 패널: 근육(금색 실선)·체지방(분홍 점선) 두 줄, 선이 갈라지는 곳 "몸이 선명해지는 순간", 끝에 카메라 D-DAY. 개념 그래프(실측 아님).
  - 움직이는 그라데이션 (2026-11-08 요청): 패널 배경 천천히 흐름(bpBg) · 근육 선 금빛이 흐르는 SVG 그라데이션(<animateTransform>) · 선 아래 금색 빛 + 반짝이는 띠가 촬영 쪽으로 쓸고 지나감 · 앞길 점선·체지방 점선 흐름 · 지금 점 물결 · 카메라 빛 · 띠 글자 반짝. app.js journeyChartBP(defs) + style.css .bp-done·.bp-area·.bp-ahead·.bp-flow·.bp-sonar·.bp-glow·bpShine. 움직임 줄이기 설정이면 전부 멈춤.
  - **촬영일 맞춤** (2026-11-09, OO님 — 4월 말 촬영처럼 12개월보다 짧을 때): `journey: { start, mode: "bodyprofile", shoot, fit: true }` → 그래프·단계가 시작일~촬영일 길이(N개월)에 맞춰짐. 3단계 컷팅 = 촬영 전 16주(짧으면 6주까지 줄임), 1단계 기초 = 전체의 18%(0.75~2개월), 사이가 2단계 벌크. 단계 기간은 "11월 초 ~ 12월 초"처럼 달로, 눈금은 시작·OO월·OO월·촬영. 곡선은 12개월 모양을 단계별로 늘이고 줄임(app.js jWarp·JFIT·JT). 선생님 페이지·PT 안내서(guide·intro)의 개월차·단계도 같은 규칙(jFit). fit 없으면 기존 12개월 그대로(OO님).
  - 홈 제목 "나의 바프 여정", 위에 BODY PROFILE 띠 — shoot(촬영일)을 넣으면 D-숫자 카운트다운, 없으면 "촬영 날짜는 선생님과 정해요".

## 출석 체크 (2026-11-04 트레이너 요청)
- 홈 제목 카드 오른쪽 "오늘 출석" 상자(안 눌렀을 때 LED처럼 은은하게 깜빡임). 누르면 출석, 한 번 더 누르면 취소.
- 목표 탭: 01 출석률 · 출석 달력(2026-11-08 한 칸으로 합침 — 위 게이지·이번 달·연속·누적, 점선 아래 달력·지난달 넘기기, #att) → 02 나의 배지 → 03 12개월 그래프 → 04 단계별 목표. (몸 변화 기록은 '몸변화' 탭, 근육 지도는 '루틴' 탭)
- 출석률 게이지(2026-11-08): 링·숫자 모두 그라데이션(좋음 초록 / 조금만 더 주황 / 낮음 빨강 / 시작 전 테마색→분홍, style.css --g1·--g2), 100%면 숫자 작게(.gnum.full). 공용 .good 상자 모양이 게이지에 씌워지지 않게 막아 둠.
- 출석률 = 출석한 날 ÷ 루틴상 운동하는 날(쉬는 날 제외). 집계 시작 = PT 시작일·att_since·2026-11-04 중 가장 늦은 날.
- 기록 저장: 트레이너 구글 계정의 Apps Script 웹 앱(app.js의 ATT_API). 시트 "PT노트 출석" > "출석" 탭에 회원주소·이름·날짜·시간 한 줄씩. 코드는 _tools/attendance_apps_script.gs
  - 선생님은 회원 주소로 들어가면 회원이 누른 출석이 그대로 보임(선생님이 누르면 그 회원 출석으로 기록됨).
  - 창고에 못 닿으면 휴대폰에만 임시 저장 후 "인터넷 연결 확인" 안내.

## 몸 변화 기록 · 인바디 (2026-11-06 트레이너 요청)
- 아래 메뉴 '몸변화' 탭(#body, 목표 다음 — 2026-11-06 "목표항목에서 따로 빼볼까"): 01 지난달 vs 이번 달(비교표·올리기) → 02 한눈에 보는 흐름(최근 12개 기록 골격근량·체지방량·체지방률·체중 작은 선 그래프, 기록 2개부터) → 03 정확하게 재는 법(팁 5개).
- 회원이 '몸변화' 탭에서 "이번 달 인바디 올리기" → 결과지 사진(선택) + 측정일 + 체중·골격근량·체지방량(비우면 체중×체지방률 자동)·체지방률.
- 비교: 가장 최근 기록 vs 그보다 앞선 달의 마지막 기록. 골격근 ↑ 초록, 체지방 ↓ 초록, 반대는 빨강, 체중은 색 없음. 한 줄 요약 문구(ibSummary). 지난 기록 목록에서 결과지 사진 보기·삭제(두 번 눌러야 삭제).
- 홈 '나의 PT 여정' 아래 한 줄 띠(지난달보다 골격근 ±·체지방 ±) → 몸변화 탭으로.
- 저장: 출석과 같은 Apps Script(ATT_API) — 시트 "인바디" 탭(회원주소·이름·측정일·숫자 4개·사진ID·기록ID), 사진은 구글 드라이브 "PT노트 인바디 사진" 폴더. 업로드는 POST(본문 JSON), 보기 a=inbody, 사진 a=inbody_img, 삭제 a=inbody_del. 코드 _tools/attendance_apps_script.gs (doPost 추가) — **코드를 바꾸면 Apps Script에서 '배포 관리 → 수정 → 새 버전'으로 다시 배포해야 반영**.
- 창고가 옛 버전이면(응답에 inbody 없음) "곧 열려요"로 표시. 그룹 PT 페이지(이름에 ·)와 data.js inbody:false 인 회원은 숨김(몸변화 탭 자체가 없음).
- 선생님 보기에서도 올리기·삭제 가능(수업 때 대신 올려줄 수 있게).
- 결과지 자동 읽기(OCR, 2026-11-06): 사진을 고르면 창고에 POST a=inbody_ocr → Apps Script가 구글 드라이브 OCR(Drive API 고급 서비스 — 편집기 왼쪽 '서비스 +'에서 Drive API 추가 필요)로 글자만 돌려줌 → app.js ibParse가 체중·골격근량·체지방량·체지방률·검사일 찾아 빈 칸만 채움(분홍 테두리 = 자동, 회원이 확인 후 저장). 표준 범위(a~b)는 건너뛰고 체지방량은 체중×체지방률로 검산. 숫자 찾는 규칙은 ibParse만 고치면 됨(창고 재배포 불필요).

## 출석 배지 · 근육 지도 · 월간 리포트 (2026-11-08 트레이너 "이렇게 ㄱㄱ" — 디자인 캔버스 "PT 노트 재미 기능 시안")
- 코드는 app.js의 badgeList·bgIcon·badgeSection·badgeCheck / muscleCounts·mmFigure·muscleSection / reportData·reportCard·renderReport. 출석 기록(출석 창고)·인바디·루틴에서 자동 계산.
- **배지 12개** (목표 탭 02, 주소 #goal-badges): 첫 출석·출석 10(Lv.1)·30(Lv.2)·50(Lv.3)·100(Lv.4) / 연속 3(Lv.1)·7(Lv.2)·14(Lv.3) / 새벽 운동(7시 전 출석)·주말 전사(같은 주말 토·일 둘 다) / 첫 인바디(그룹 PT·inbody:false면 대신 연속 30, Lv.4) / 루틴 레벨업(루틴 v2 이상, 날짜 = routine.updated).
  - '연속'은 운동하는 날을 빠짐없이 나온 횟수(쉬는 날은 안 끊김, 순환 루틴은 3일 넘게 비면 끊김) — 그래서 "연속 7회"로 씀.
  - 등급 그림: Lv.1 한 줄 테두리 → Lv.2 두 겹 → Lv.3 금빛 월계수 → Lv.4 금빛 바탕+리본+반짝. 못 받은 배지는 같은 모양 회색. 링은 SVG(이미지 저장에도 그대로).
  - LED 효과(2026-11-08 "단계가 올라갈수록 LED, 움직이는 그라데이션"): 받은 배지만. Lv.1 없음 → Lv.2 금빛이 은은하게 숨쉬듯(.bdg-glow) → Lv.3 더 밝게 + 동그라미 위로 빛줄기가 지나감(.bdg-fx) → Lv.4 바깥 테두리가 금·분홍 그라데이션으로 돌고(.bdg-ring) 금빛↔분홍 빛 + 별 두 개 반짝(.bdg-spark). 움직임 줄이기 설정이면 멈춘 빛만. 리포트 이미지 저장 때는 .bdg-fx·.bdg-ring 빼고 찍음.
  - 새 배지 팝업: 출석 창고에서 기록을 받은 뒤·출석 누른 뒤·인바디 올린 뒤 확인, 배지마다 한 번(localStorage ptnote:<주소>:badges). 여러 개면 등급 높은 것 하나 + "외 n개". 선생님 보기·PT 안내서 보기에서는 안 뜸. 새 공지 팝업이 떠 있으면 기다렸다가.
- **근육 지도** (루틴 탭 맨 아래 03, #muscle — 2026-11-08 "루틴 항목에 넣는 게 컨셉에 맞지"로 목표 탭에서 옮김): 출석한 날의 루틴(주간 = 그 요일, 순환 = 그 전까지 출석 수로 DAY 순서, 로테이션·쉬는 날·유산소만 날은 셈 안 함) 종목 이름 → 부위 8개(가슴·등·어깨·팔·복근·허벅지·엉덩이·종아리) — 규칙은 MG_RULES(종목명), 못 찾으면 MG_PART(부위명). 1~2회 / 3~4회 / 5회 이상 진하게. 이번 달·지난달 바꾸기, TOP3, "아직 하얀 곳"(루틴엔 있는데 이번 달 안 한 부위).
  - 그림: assets/muscle/M|F/base.png + 부위별 투명 그림 8장 (`python3 _tools/make_musclemap.py`, 인체모형 v3). 새 부위를 넣으면 GROUPS·MG 둘 다.
- **월간 리포트** (#report = 이번 달 진행 중, #report-YYYY-MM — 근육 지도 오른쪽 위 "OO월 리포트 →", 아래 탭은 루틴): 1080×1350 카드(남녀 같은 네이비) — 출석·출석률·최고 연속·새 배지 / 근육 지도 / 인바디(그 달 마지막 기록 vs 그 전 기록, 그룹 PT는 제일 많이 한 부위) / 이번 달 받은 배지 / 한마디. "이미지로 저장 · 공유" = html2canvas(cdnjs 1.4.1) → 공유 시트, 안 되면(카톡 안) 그림을 띄워 길게 눌러 저장.
  - 선생님 한마디: data.js에 `reports: { "2026-11": "이번 달 등 운동이 제일 성실했어요.\n다음 달엔 종아리까지!" }` → "OOO 트레이너의 한마디". 없으면 자동 한 줄 요약.
  - 매달 1~7일 홈 맨 위 "OO월 리포트가 도착했어요" 카드(지난달 출석이 있을 때만).

## 움직이는 운동 아이콘 (2026-11-10 트레이너 "시안D로 가자")
- assets/exicons.js: 종목마다 관절 좌표(0~100) 두 자세 p0(시작)·p1(끝)만 적으면 사람(테마색)·기구(회색)·**자극 부위(남 분홍 / 여 네이비)**를 SVG로 그리고 두 자세 사이를 계속 반복(SMIL animate, 2.8초: 멈춤 → 힘 줘서 빠르게 → 멈춤 → 천천히 돌아옴). 자극 부위는 힘 줄 때 진해짐.
- app.js img(key, cls, still): EXI.has(key)면 SVG, 아니면 예전 PNG. 루틴 탭 종목 카드·홈 '오늘 할 운동' 큰 아이콘은 움직이고, 작은 칸(일주일 한눈에·홈 종목 목록)은 멈춘 그림(still). 휴대폰 '동작 줄이기'면 전부 멈춘 그림.
- 회원 index.html에 `<script src="../../assets/exicons.js">`가 app.js 앞에 있음(없는 옛 껍데기는 app.js가 뒤늦게 불러와 다시 그림).
- 루틴에 쓰는 종목 전부 + 별칭. 아이콘 이름은 PNG와 같음(bench_press, lat_pulldown …).
- 2026-11-10 트레이너 수정 요청으로 정한 것:
  - **사이드 레터럴 레이즈 머신 = 스탠딩**(도당점엔 스탠딩만 있음): 종목 이름을 "사이드 레터럴 레이즈 머신" 하나로 통일(예전 "레터럴 레이즈 머신"·"머신 레터럴 레이즈"), 아이콘 lateral_raise_standing(뒤에 기둥 + 팔 패드). lateral_raise_machine은 같은 그림.
  - "시티드 레터럴 레이즈"(덤벨, 등받이 없는 벤치) = seated_lateral_raise (PNG 대비 그림도 assets/icons/M|F/에 있음).
  - "시티드 로우 머신" → **"뉴텍 시티드 로우 머신"**으로 이름 변경(회원 data.js 전부). OO님 "시티드 로우"만 그대로.
  - 펙덱 · 리버스 펙덱은 **위에서 본 모습**(화면 위가 앞): 펙덱 = 등받이가 뒤, 팔을 앞으로 모음, 가슴 강조 / 리버스 = 가슴 패드가 앞, 팔을 뒤로 벌림, 등·어깨 뒤 강조.
  - 케이블 풀오버 = 케이블을 **등지고 앞을 보고** 머리 위에서 앞·아래로 당김(스트레이트 암 풀다운은 케이블을 마주 보고).
  - 해머스트렝스 로우로우(low_row) = 가슴 패드 + 위에서 내려온 지렛대(원판)를 낮은 곳에서 골반 쪽으로. 뉴텍 버티컬 풀다운(vertical_pulldown) = 옆모습, 머리 위 손잡이를 당기면 뒤쪽 원판이 올라감.
  - "머신 인클라인 프레스" → **"인클라인 프레스 머신"**으로 이름 변경(회원 data.js), 아이콘 incline_machine_press는 등받이·상체 **45도**, 손잡이를 등받이와 직각으로 밀어 올림(팔이 몸통 앞을 지나서 자극 부위를 팔 아래에 그림 — bones 안 {hlHere:1}).
  - **"뉴텍 체스트 프레스 머신"** (2026-11-10 OO님 영상) = 도당점 뉴텍은 **누워서 미는 라잉 방식** → 아이콘 lying_chest_press(벤치에 누움 + 머리 뒤 기둥에서 내려온 지렛대 손잡이를 가슴 위로). 그냥 "체스트 프레스(머신)"은 앉아서 미는 chest_press 그대로.
  - 앞모습 종목은 mir()로 좌우 대칭 — 기본 자세의 오른쪽 값이 안 따라가 랫풀다운·이너타이가 비뚤던 버그 고침.
- **새 종목 추가**: exicons.js의 EX에 한 칸 추가 — 비슷한 종목을 복사해 좌표만 고침(옆모습 SIDE: head·sh·hip·kn·ft·toe·el·ha / 앞모습 FRONT: …L만 적고 mir()로 좌우 대칭). arcs = 관절을 축으로 도는 부위(팔꿈치 축으로 도는 손 등), fx = 따라 움직이는 점 계산, hl = 자극 부위, back/front = 기구(몸 뒤/앞). 그다음 `_tools/exicons_sheet.html`(시작·끝·움직임 확인판, ?sex=F ?only=이름)을 열어 두 자세를 눈으로 확인하고 app.js ICON_BY_NAME에 종목 이름 연결.

## 루틴 고치기 — 선생님 폰에서 바로 (2026-11-10 트레이너 "선생만 건들 수 있게, 수정하면 바로 회원님들 최신화")
- 선생님 보기(선생님 페이지를 연 폰, COACH_MODE)에서만 루틴 탭 위 금색 점선 띠 "✎ 루틴 고치기". 안내서 데모(DEMO)·회원 폰에선 안 보임.
- 고치는 중: 종목 카드마다 ✎ 고치기(이름·영어·구분 워밍업/선행/메인·팁·세트 횟수/kg·복습지 연결) · ↑↓ 순서 · 삭제(두 번), "+ 종목 추가", "✎ 이날 정보"(부위 이름·영어·마무리 유산소·쉬는 날로), 쉬는 날엔 "+ 이날 운동 넣기", 위 띠 "제목·계획"(제목·KEY POINT·계획·메모·유산소), "처음 루틴으로". 아래 검은 띠 "저장 · 바로 반영" → 버전 올리기(v4→v5)·새 공지 띄우기 선택. 루틴 없는 회원은 "✎ 새 루틴 만들기"(7일 다 쉬는 날에서 시작).
- **종목 추가 = 아이콘 눌러서 고르기** (2026-11-11): "+ 종목 추가" → 종목 고르기 창(검색칸 + 부위 칩 전체·이 회원님·가슴·등·어깨·팔·하체·엉덩이·복근 + 아이콘 3칸 격자) → 누르면 이름·영어 채워진 고치기 창. '이 회원님'에서 고르면 그 종목의 팁·세트도 복사. 목록 = app.js RT_CAT(도당점 종목 이름 그대로 — 새 종목이 생기면 여기·ICON_BY_NAME·exicons에 추가), 맨 아래 "목록에 없는 종목 직접 입력". 고치기 창 왼쪽 위 그림(바꾸기)을 눌러도 같은 창으로 종목만 바꿈(세트는 그대로).
- **세트 빠르게 넣기** (2026-11-11 "피라미드 3·4·5세트 다양하게"): 종목 고치기 창 세트 아래 — 피라미드 3세트(12·10·8)·4세트(15·12·10·8)·5세트(15·12·10·8·6)·5세트 고반복(20·15·12·10·8) / 같은 횟수 15×3·12×3·12×4·10×4·10×5·20×3 / 무게 그대로·+2·+2.5·+5kg씩(1세트 칸 무게부터 세트마다 올림). 목록은 app.js RT_PRESETS.
- **다른 회원 루틴 가져오기** (2026-11-11): 고치는 중 위 띠 "가져오기" / 루틴 없는 회원은 "다른 회원 루틴 복사" → 선생님 페이지 members.js 회원들 data.js(+폰에서 고친 루틴) 목록 → 미리보기 → 통째로 복사(복습지 연결 form은 뺌, 버전·날짜는 지금 회원 것 유지). 순환 루틴끼리 / 요일 루틴끼리만. 저장 전엔 회원에게 안 보임. app.js rtLoadOthers·rtCopySheet.
- 저장: 출석 창고 POST routine_save {m, key, rec:{base, routine, notice}} → 시트 "루틴" 탭(회원당 한 줄) + "루틴기록" 탭(고칠 때마다 전체 JSON 한 줄 — 되살리기용). routine_reset = 지우기. GET 출석 응답에 routine 같이 옴.
- 회원 폰: 출석 창고에서 받으면 localStorage ptnote:<주소>:routine 에 기억 → 다음부터 열자마자 고친 루틴. notice가 있으면 공지 맨 위에 끼워 넣음(새 공지 팝업도 뜸).
- **기준(base) = data.js 루틴의 "version|updated"**. data.js 루틴을 새로 올리면 기준이 달라져서 폰에서 고친 루틴은 꺼지고 data.js가 이김(선생님 띠에 "예전에 폰에서 고친 것은 꺼졌어요"). → **Claude가 data.js로 루틴을 고치기 전에, 폰에서 고친 게 있는지 트레이너에게 먼저 물어볼 것**(있으면 그 내용을 받아서 data.js에 합치기 — 시트 "루틴" 탭의 JSON).
- 선생님 열쇠: Apps Script의 RT_KEY_HASH(SHA-256)만 코드에 있음, 열쇠 자체는 저장소에 넣지 말 것(공개 저장소). 폰에 넣는 법: 선생님 페이지 주소 끝 `#key=<열쇠>` 로 한 번 열기(localStorage ptkey), 또는 저장할 때 열쇠 칸에 직접. 열쇠는 트레이너만 앎(대화로 전달함).
- **복습지 자동 연결** (2026-11-10): 루틴 카드의 "▶ 자세 복습지 보기" = item.form이 있으면 그것, 없으면 종목 이름이 복습지 exercise와 같은(띄어쓰기·가운뎃점·괄호 무시) 가장 최근 복습지(app.js itemForm). 그래서 복습지는 data.js forms에만 올리면 폰에서 고친 루틴에도 알아서 붙음 — 복습지 올릴 때 루틴(data.js routine)은 건드리지 않아도 됨. 이름이 다르면(예: 복습지 "덤벨 사이드 레터럴 레이즈" ↔ 루틴 "사이드 레터럴 레이즈 (덤벨)") form id로 연결. form:"-" = 연결 안 함(폰 고치기 창의 '연결 안 함').
- 선생님 페이지 회원 카드: 폰에서 고친 루틴이면 "루틴 v5 ✎", 쉬는 날 판정도 고친 루틴으로.
- 코드: app.js 맨 위 rtUse/RT_BASE(적용) · "루틴 고치기" 블록(rtTopBar·rtItemSheet·rtDaySheet·rtInfoSheet·rtSaveSheet·setupRtEdit), RT_EN·RT_PART_EN = 종목·부위 영어 자동 채우기. style.css .rtbar·.rtctl·.rtadd·.rtsave·.rtsheet.
- 창고 잠금(2026-11-11): 보기(GET)는 잠그지 않고 출석 쓰기·루틴 저장만 LockService(25초). 예전엔 보기도 잠가서 선생님 페이지가 회원 14명을 한꺼번에 부르면 줄 서다 10초 넘겨 실패 → 그 직후 루틴 저장도 막혀 "인터넷 연결" 오류가 났음. 폰 쪽은 저장 실패 시 2.5초 뒤 한 번 자동 재시도, 문구는 "창고가 잠깐 바빠요".
- 창고 코드가 바뀌었으니 Apps Script에 붙여넣고 '배포 관리 → 수정 → 새 버전' 해야 저장됨(옛 버전이면 "창고를 새 버전으로 다시 배포해야" 안내).

## 하단 탭 점등 (2026-11-11 트레이너 "루틴이나 자세복습지 업데이트하면 하단 아이콘도 점등")
- 루틴(version·updated·폰에서 고친 시각) / 복습지(새 id) / 식단(diet.updated)이 **14일 안에** 바뀌었는데 이 폰에서 그 탭을 아직 안 열었으면 아래 탭 아이콘이 LED처럼 빛남(분홍빛 숨쉬기 + 빛나는 점, style.css .tabs a.lit / --led). 그 탭을 열면 꺼짐(localStorage ptnote:<주소>:lit). 공지 탭 빨간 점(has-new)은 따로 그대로.
- 복습지 목록 카드: 14일 안의 복습지 중 아직 안 열어 본 것에 NEW 칩(.fnew, ptnote:<주소>:fopen — 그 복습지를 열면 사라짐).
- 그래서 data.js에 복습지·루틴·식단을 올리거나 폰에서 루틴을 저장하면 따로 할 일 없이 자동으로 켜짐. PT 안내서 데모(DEMO)에선 안 켜짐. 코드 app.js litSigs·litApply·formNew.

## 전체 공지 · 이번 달 출석왕 (2026-11-11 트레이너 "1,5,8 ㄱㄱ")
- **전체 공지**: 선생님 페이지 "전체 공지" 칸 → 제목·내용·바로가기(없음/홈/루틴/복습지/식단/목표/몸변화) → "모든 회원님께 보내기". 창고 POST bn_add {m:"coach", key, title, body, link} / bn_del {id} (선생님 열쇠), 시트 "전체공지" 탭(번호·날짜·제목·내용·바로가기·기록시각). 보낸 목록·삭제(두 번)도 거기서. GET ?m=coach&a=bn = 목록.
  - 회원 노트: 출석 창고 GET 응답의 bnotices(60일 안, 최신 20개)를 localStorage ptnote:bn에 기억 → app.js nBuild가 data.js 공지 + 전체 공지 + 폰 루틴 공지를 날짜순으로 합침. "전체 공지" 꼬리표(.nall), 새 공지 팝업·빨간 점 그대로. 공지 지우면 다음 열 때 사라짐.
  - data.js에 올리는 회원별 공지는 그대로 Claude가. PT 안내서 '최근 관리 기록'엔 전체 공지 안 들어감.
- **이번 달 출석왕**: 선생님 페이지 '오늘 한눈에' 아래. 회원별 이번 달 출석 횟수 순위(동점 같은 등수, 1~3등 금·은·동), 막대, 지난달 같은 날까지와 비교(▲▼, 괄호 = 지난달 같은 날까지 횟수). 5명까지 보이고 "전체 순위 보기". 누르면 그 회원 목표 탭. 코드 coach-co8rde/index.html renderRank (창고 재배포 필요 없음).

## 창고 범용 저장소 (2026-11-11 트레이너 "배포 귀찮다" → 앞으로 창고 재배포 줄이기)
- 시트 "저장소" 탭(이름·값(JSON)·기록시각). 새 기능의 저장은 되도록 이걸로 — Apps Script 코드를 안 바꾸면 재배포 필요 없음.
- 이름 규칙: `pub:all:…`(모든 회원 노트가 받음) · `pub:m:<회원주소>:…`(그 회원 노트가 받음) → 읽기 누구나, 쓰기 선생님 열쇠 / `mw:<회원주소>:…` = 회원 폰도 쓰기 가능(4KB 이하, 그 회원 주소로만) / 그 밖(`coach:…` 등) = 선생님 열쇠로만 읽기·쓰기(선생님 메모 같은 비공개).
- 회원 노트: 출석 GET 응답에 `kv`(pub:all:* + pub:m:<회원>:* + mw:<회원>:*). 선생님: POST kv_get {key, prefix} / kv_set {key?, k, v} 또는 {items:{k:v}} (v=null 지움, 한 번에 50개까지, 값 40KB까지).

## 창고 배포는 Claude가 (2026-11-11 트레이너 "배포 귀찮다, 권한 주면 너가 해")
- 트레이너 컴퓨터의 Claude 앱 내장 브라우저(built-in browser)에 구글 로그인돼 있음 → Claude가 직접 배포. 사용자에게 붙여넣기·배포를 시키지 말 것.
- 순서: 내장 브라우저로 Apps Script 프로젝트 편집기 열기(script.google.com/home → 내 프로젝트) → javascript로 `monaco.editor.getModels()[0].pushEditOperations([], [{range: md.getFullModelRange(), text: CODE}], ()=>null)` (CODE = _tools/attendance_apps_script.gs 내용, JSON 문자열로) → 저장 아이콘 → 배포 ▾ → 배포 관리 → 연필 → 버전 "새 버전" → 배포. 배포 ID는 그대로라 사이트 주소 안 바꿔도 됨.
- 확인: github.io 탭에서 fetch(ATT_API+"?m=sample-k7d2qx") 응답 키(ok·days·routine·bnotices·kv). 컴퓨터가 꺼져 있거나 로그인이 풀렸으면 그때만 트레이너에게 부탁.

## 칸 접기·펼치기 — 회원 노트 (2026-11-12 트레이너 "항목들 펼치고 접을 수 있는 토글")
- 번호 제목(.head)이 첫 줄인 모든 칸(section)에 오른쪽 위 ⌄ 버튼 — 제목줄을 눌러도 접힘/펼침. 기기마다 기억(localStorage ptnote:<주소>:fold, 키 = 화면:제목, #goal-badges 등은 goal로 묶음).
- 주소로 찾아간 칸(#goal-badges)은 접혀 있어도 펼쳐 보여 줌. 월간 리포트는 제외. 배지 칸처럼 나중에 다시 그리는 칸은 다시 그린 뒤 setupFold() 다시 부름(이미 감싼 칸은 건너뜀). 코드 app.js setupFold, style.css .foldable·.fold-btn·.fbody(display:contents).

## 회원 정보 고치기 — 선생님 폰 (2026-11-12 트레이너 "항목들 내가 수정할 수 있게")
- 선생님 보기에서 목표 탭 맨 위 "✎ 회원 정보 고치기" → 목표·PT 시작한 달·다음 수업·불편하거나 아픈 곳 → 저장 = 창고 저장소 `pub:m:<주소>:info` {goal, start, next_class} + `pub:m:<주소>:care`. data.js 값 위에 덮어씀(빈 칸 = data.js 값 / next_class 빈 칸 = 숨김).
- 회원 폰: ptnote:<주소>:info 에 기억해 두고 app.js 맨 처음(infoApply)에 적용 → 창고에서 바뀐 값이 오면 다시 그림, 시작일이 바뀌었으면 새로고침(PT 여정 계산이 처음에 정해져서). 선생님 페이지 카드도 목표·시작일 반영.
- **Claude가 data.js로 goal·journey.start·next_class를 고칠 때**: 폰에서 고친 info가 있으면 그게 계속 이김 → 트레이너에게 폰에서 고친 게 있는지 먼저 물을 것(또는 info를 지우라고 안내). 다음 수업 칸은 홈 맨 위(제목 카드 바로 아래)로 옮김.

## 터치해서 고치기 — 루틴·식단 (2026-11-12 트레이너 "그 항목 터치해서 그 부분 고치는 식으로")
- 선생님 보기(CAN_EDIT)에서만. 루틴: 종목 카드(.ex[data-exi])를 누르면 고치기 모드로 들어가며 그 종목 고치기 창, 루틴 제목 카드 = 제목·계획 창. 저장은 기존 "저장 · 바로 반영"(창고 routine_save). 아무것도 안 고치고 닫으면 고치기 모드도 끝남.
- 유산소(2026-11-12 "유산소도 수정 가능하게"): 유산소 카드(마무리 유산소·유산소만 하는 날)나 STEP 03 유산소를 누르면 rtCardioSheet — 이날 마무리 유산소 켜기/끄기, 시간(분, 모든 요일 공통 routine.cardio.minutes), 종류(options) / 유산소만 하는 날은 그날 분·메모. 저장은 루틴과 같은 "저장 · 바로 반영".
- 식단(표): 식단 탭 위 금색 띠 "고치고 싶은 글자를 눌러 보세요" → 누른 글자와 같은 글자를 diet 데이터에서 찾아(dPaths, icon·updated 제외) 그 칸만 고치는 창(같은 글자가 여러 곳이면 한꺼번에) → 창고 `pub:m:<주소>:diet` {base, diet, at}, diet.updated = 오늘(하단 식단 탭 점등). 못 찾으면 "Claude에게" 안내.
- 식단(없음/글): "식단 글로 쓰기" → `{base, text}` (글 그대로, HTML 막음). "처음 식단으로" = 지우기.
- base = data.js 식단 기준(dietBase: 표면 "o|updated", 글이면 앞 60자). **Claude가 data.js 식단을 새로 올리면 폰에서 고친 식단은 꺼짐** → 루틴처럼 먼저 트레이너에게 폰에서 고친 게 있는지 물을 것(시트 "저장소" 탭의 pub:m:<주소>:diet).
- 코드 app.js dietApply·dietServer·dietBar·dPaths + "터치해서 고치기" 클릭 핸들러, style.css .dtbar.

## 복습지 사진·영상 — 선생님 폰에서 올리기 (2026-11-12 트레이너 "복습지에 내가 직접 사진이나 영상 추가")
- 선생님 보기에서: 모든 복습지에 "선생님이 올린 사진 · 영상" 칸(+ 올리기 / 사진마다 삭제 두 번), 복습지 탭 맨 위 "＋ 사진·영상 복습지 만들기"(운동 이름·부위·메모만 → 간단 복습지, 이름·메모 고치기·복습지 지우기).
- 파일: 창고 POST media_add {m, key, data(base64), mime, name} → 드라이브 "PT노트 복습지 사진·영상" 폴더, 링크가 있는 사람 보기 허용 → 파일 id. media_del {id} = 휴지통. 사진은 폰에서 긴 쪽 1600px JPEG로 줄여 올림, 영상은 35MB까지(30초 이하 추천).
- 목록: 창고 저장소 `pub:m:<주소>:fmedia` {복습지id: [{id, t:"img"|"vid", cap, at}]} / 간단 복습지 `pub:m:<주소>:fx` [{id:"x…", exercise, part, note, date}] → app.js가 M.forms 맨 앞에 simple:true로 끼움(renderSimpleForm). 회원 폰은 ptnote:<주소>:fm / :fx 에 기억.
- 보여 주기: 사진 = https://lh3.googleusercontent.com/d/<id>=w1200 (안 되면 drive thumbnail), 영상 = drive.google.com/file/d/<id>/preview iframe(올린 뒤 몇 분은 "처리 중").
- **창고 코드 바뀜(media_add·media_del) → Apps Script 새 버전 배포해야 올리기가 됨** (옛 버전이면 "창고를 새 버전으로 다시 배포해야" 안내).
- 클래스 이름은 .fmd*(식단 .fm 과 겹치지 않게).
- **영상 자동 줄이기** (2026-11-12 "영상 올리면 알아서 크기 맞추고"): 6MB 넘는 영상은 올리기 전에 폰 브라우저에서 한 번 재생하며 다시 녹화(app.js fmShrink: 긴 쪽 960px · 30fps · 1.6Mbps · 소리 없음 · MediaRecorder mp4 우선, 안 되면 webm). 영상 길이만큼 걸림("화면을 켜 둔 채"). 2분 넘으면 거절, 줄인 게 더 크면 원본, 줄인 뒤에도 35MB 넘으면 거절. 브라우저가 못 줄이면 35MB 이하 원본만.
- 정식 자세 복습지(영상·단계 그림·자극 부위)는 지금처럼 트레이너가 대화에 영상을 보내면 Claude가 아래 '자세 복습지 미디어 만들기'대로 만듦.

## 앱처럼 — 회원 노트 (2026-11-12 트레이너 "앱처럼 만들기 2번")
- 화면 넘김: 아래 탭 순서 기준 오른쪽 탭으로 가면 오른쪽에서, 왼쪽이면 왼쪽에서 0.3초 미끄러져 들어옴(.view.v-in-r/-l), 고른 탭 아이콘 톡(.tab-pop).
- 옆으로 밀기: 본문을 좌우로 70px 넘게 빠르게 밀면 옆 탭으로. 가로로 밀리는 칸(요일 타일 등)·입력칸·고치기 창·팝업 위에선 안 함(app.js blocked).
- 당겨서 새로고침: 맨 위에서 아래로 당기면 동그란 아이콘 → 놓으면 창고에서 출석·인바디 다시 받고 화면 다시 그림("새로 불러왔어요"). 브라우저 기본 당김은 overscroll-behavior로 끔.
- 시작 화면: 이 창에서 처음 열 때 한 번(테마색 + 로고 + "OOO 회원님"), 0.9초. iframe(아이패드 선생님 화면)·PT 안내서 데모에선 없음(sessionStorage ptsplash:<주소>).
- 눌림: 버튼·카드·탭 누르면 살짝 작아짐. 휴대폰 '동작 줄이기'면 애니메이션 전부 끔. 코드 app.js appAnim·touch 핸들러, style.css "앱처럼" 블록.

## 선생님 여러 명 · 한 사이트 (2026-11-12 트레이너 "선생님 7명 정도, 관리자 모드로 한 페이지에서" → "하나의 사이트에 다 같이")
- 같은 선생님 페이지(coach-co8rde/)를 모두 씀. **누구인지는 폰에 저장된 열쇠로 정해짐**: 팀장(박현규) 열쇠 = 창고 RT_KEY_HASH → 관리자 / 선생님 열쇠 = 창고 저장소 `coach:trainers` [{id:"t랜덤6", name, h:열쇠 SHA-256 지문, at, off?}] → 그 선생님.
- 팀장 화면: "선생님 관리" 칸(추가·새 링크·끄기/켜기·삭제, 선생님별 담당 회원 수), 회원 목록 위 선생님 칩(모든 선생님·박현규·…·개수), 회원 카드마다 "담당 ▾" 바꾸기, 새 회원 만들 때 담당 선생님 고르기. 전체 공지·PT 안내서는 팀장만.
- **선생님 줄 토글** (2026-11-13 팀장 "선생님 관리 토글"): 선생님 관리 칸의 선생님 줄은 이름·담당 회원 수만 보이고, 줄(또는 오른쪽 ⌄)을 누르면 그 선생님 버튼(관리자로·개인 사이트·새 링크·끄기·삭제)이 펼쳐짐 — 한 번에 한 명(coach index.html TR_OPEN, .tri.open). 칸 전체 접기(⌄)는 원래대로.
- 선생님 추가: 팀장 폰에서 16자 열쇠를 만들고 지문만 창고에 저장 → 링크 `…/coach-co8rde/#key=<열쇠>` 를 **한 번만** 보여 줌(복사해서 그 선생님께만). 잃어버리면 "새 링크"(예전 링크는 막힘). "끄기" = 그 선생님 열쇠로 아무것도 못 함(목록에 "열쇠가 맞지 않아요").
- 선생님 화면: 자기 담당 회원만 보임(이름·출석·출석왕도 자기 회원만). 새 회원 노트 만들기·루틴·식단·복습지·회원 정보 고치기는 똑같이 됨. 선생님 관리·전체 공지·PT 안내서 카드는 숨김.
- 담당 정하는 순서: `coach:assign` {회원주소: 선생님id}(팀장이 카드에서 바꾼 것) > 노트 profile.tid(폰에서 만든 회원) > coach:roster 의 t > 팀장. 지워진 선생님 id면 팀장. members.js 회원(data.js)은 기본 팀장 담당.
- 회원 노트의 "담당 OOO 트레이너" = 창고 `pub:m:<주소>:trainer`(팀장이 담당 바꿀 때 같이 저장) > data.js `trainer` > site.js trainer. 폰에서 만든 회원은 profile.trainer.
- 창고: kv_get 응답에 who {admin:true} 또는 {admin:false,id,name}. bn_add·bn_del·`coach:trainers` 쓰기는 팀장 열쇠만(error "admin"). 다른 기능은 선생님 열쇠도 됨.
- 한계: 같은 팀이라 숨김은 화면에서만 — 선생님 열쇠로도 창고의 다른 회원 기록을 읽고 고칠 수는 있음(주소를 알면). 선생님 7명 이상 열쇠는 Claude가 알 필요 없음(팀장 폰에서 만듦, 저장소에 열쇠 없음).
- **관리자 한 명 더** (2026-11-12 "관리자로 한 명 더 초대하고 싶은데"): 선생님 관리에서 그 선생님 줄 "관리자로"(두 번) → coach:trainers 항목에 `admin: 1`. 그 선생님은 원래 링크 그대로 쓰는데 화면이 팀장과 같아짐(모든 회원·선생님 관리·전체 공지·PT 안내서, 위 이름은 자기 이름). 창고 isAdmin_ = RT_KEY_HASH 또는 admin 표시된 선생님(꺼짐 제외), kv_get who {admin:true,id,name}. 관리자 선생님도 다른 선생님 관리자 켜기/빼기 가능, 팀장(RT_KEY_HASH)은 못 건드림.
- **밀어서 삭제** (2026-11-12 "회원 항목 오른쪽으로 슬라이드하면 삭제, 바로 말고 한 번 더 물어보게"): 선생님 페이지 회원 카드를 오른쪽으로 96px 넘게 밀면 빨간 "삭제" → 놓으면 확인 창(취소/삭제) → 삭제 후 8초 "되돌리기". 폰에서 만든 회원 = coach:roster에서 빼고 pub:m:<주소>:profile 지움 / members.js 정식 노트 = `coach:hidden` [주소]에 넣어 목록에서만 뺌(파일·링크 그대로 — 다시 보이게 하거나 파일까지 지우는 건 Claude가: hidden에서 빼기 / m/<주소>/ 폴더·members.js 줄 삭제는 트레이너 확인 후). 연결된 다른 선생님 사이트 회원은 안 밀림. 출석 기록은 시트에 남음. 코드 coach index.html mAsk·mDel·uToast.
- **☰ 선생님별로 보기** (2026-11-12 팀장 "선생님들 내가 편하게 볼 수 있게 카테고리로 나눠줘, 세 줄 아이콘으로"): 팀장 화면 위 막대 오른쪽 ☰ 버튼(고른 선생님 이름 표시) → 오른쪽에서 나오는 서랍: 모든 선생님·박현규·각 선생님(회원 수·오늘 출석/미출석·개인 사이트 연결) + "선생님 관리" 바로가기. 고르면 회원 목록·오늘 한눈에·출석왕·위 부제가 그 선생님 회원만으로 바뀜(TF, sessionStorage ptcoach:tf). 회원 목록 위 선생님 칩과 같은 상태. 코드 coach index.html tStat·sumDraw·setTF·tdDraw.
- **선생님 개인 사이트 연결** (2026-11-12 "그 선생님 거 그대로 건들지 말고 그대로 쓸 수 있게 한 다음 내 거 연동"): 같은 키트로 자기 사이트를 따로 가진 선생님 → coach:trainers 항목에 `ext: {site:"https://<아이디>.github.io", coach:"coach-xxxxxx"}`(팀장 화면 선생님 관리의 "개인 사이트" 버튼, 그 선생님 페이지 주소를 넣음). 팀장 페이지가 그 사이트의 site.js(att_api)·coach/members.js·m/<주소>/data.js를 **sandbox iframe(allow-scripts만, 다른 출처 취급) 안에서** 읽어 결과만 JSON으로 받음(남의 코드가 열쇠 든 localStorage에 못 닿게 — 처음 Web Worker는 아이폰 사파리에서 안 돼서 바꿈) 그 선생님 담당 회원으로 목록·출석·출석왕에 같이 보여 줌. 카드엔 "OOO 선생님 개인 사이트" 꼬리표, 누르면 그 사이트 회원 노트를 새 창으로(그 사이트에선 회원 보기라 **출석 상자를 누르면 출석이 찍힘** — 팀장에게 안내함). 담당 바꾸기·고치기는 안 됨(그 선생님이 자기 사이트에서). 그 사이트에서 폰으로 만든 회원은 그 사이트 창고의 **공개 목록 `pub:m:roster-list:members`** [{slug,name,sex,goal,start}] (GET ?m=roster-list)가 있어야 보임 — 그 사이트 선생님 페이지가 회원을 만들/고칠/지울 때와 열 때 이 공개 목록도 같이 저장해야 함(장동욱 사이트는 아직 그 수정 전이면 안 보임). 회원 정보는 pub:m:<주소>:member(장동욱 사이트) 또는 :profile.
  - 연결된 사이트: 장동욱 = https://gymtos-dodang.github.io (coach-tqqnlh, 회원 14명, GitHub gymtos-dodang — 팀장 저장소에 협업자로도 초대됨).
- **Claude가 다른 선생님 회원의 정식 노트(data.js)를 만들 때**: data.js에 `tid`(선생님 id — 창고 coach:trainers에서)·`trainer`(이름) 넣고, og.jpg 띠의 "담당 OOO 트레이너"도 그 선생님 이름으로.

## 회원별 테마 (2026-11-13 트레이너 — 이다혜 회원님 "키티 느낌 비슷하게")
- data.js `"theme": "pinkcheck"` → html[data-theme="pinkcheck"]: 분홍 체크무늬(배경·히어로·시작 화면) + 하트, 둥근 카드, 움직이는 아이콘 색 exicons STY.P, 홈 히어로 오른쪽 아래·시작 화면에 **직접 디자인한 아기 토끼 "보니"**(긴 귀·노란 헤어밴드·작은 덤벨, app.js bunny()). 회원 index.html theme-color #EE86A8.
- **헬로키티 등 남의 캐릭터를 따라 그리거나 닮게 만들지 않음**(흰 고양이·귀 리본 X). 회원이 캐릭터를 원하면 새로 만든 캐릭터로.
- `"theme": "chihuahua"` (2026-11-13 채와와 회원님): **트레이너가 준 성난 치와와 그림**으로 — assets/theme/chihuahua/ splash.webp(시작 화면 통째, 이름은 위쪽) · face.webp(홈 히어로 오른쪽 아래 동그란 얼굴 — 부들부들 떨다 폴짝 + 💢 커졌다 작아짐 + 콧김 두 개 + "왈!" 톡, 2.6초 반복 · 시작 화면도 그림이 부들부들 + "왈!") · tile.webp(그림 왼쪽 위 발바닥·뼈다귀를 연하게 한 배경 무늬, 180px). 색 = 그림의 베이지 #F7E8D9 + 모카 #A97E5D + 브라운 #5E4334, exicons STY.C, theme-color #A97E5D. (처음엔 직접 그린 SVG 치와와였는데 트레이너가 그림을 줘서 바꿈)
- **돌아다니는 강아지** (2026-11-17 팀장 "우리집 강아지 이가, 동욱쌤처럼 움직이게"): data.js `"pet": "dog", "pet_name": "이가"` → 아래 탭 위를 걷다 앉음(고양이 펫과 같은 코드, app.js .pet.dog). 팀장 사진 보고 그린 장모 치와와(검정 등·황갈색 눈썹·흰 주둥이·가슴, 털귀 쫑긋, 혀 헥헥). 누르면 쓰담(헥헥 좋아멍)·뼈다귀 냠냠·한마디. (2026-11-19 팀장 "채와와는 이가 말고 와와햄" = **이름만** 와와햄 — 그림은 이 강아지 그대로, data.js pet_name "와와햄")
- 햄스터 그림(pet "hamster", 기본 이름 햄찌)도 있음 — 처음에 와와햄을 햄스터로 잘못 알아듣고 그린 것, 지금 쓰는 회원 없음. **이름만 바꾸라는 요청이면 그림은 그대로 둘 것.**
- **돌아다니는 토끼 보니** (2026-11-18 팀장 "이다혜님도 토끼 캐릭터"): 이다혜 data.js `"pet": "bunny", "pet_name": "보니"` — 동욱쌤 쪽 깡충 토끼 펫 코드에 pinkcheck 테마면 홈 마스코트 보니 색(흰 털·갈색 선·노란 헤어밴드)으로 바꿔 칠함(app.js `PET === "bunny" && THM === "pinkcheck"`).
- **모든 회원 펫 + 감성 한마디** (2026-11-19 팀장 "남자는 멋있는 동물, 여자는 귀여운 동물 랜덤, 누르면 오늘 하루 고생했다 F감성 글귀"): data.js pet이 없으면 회원 주소로 정해지는 랜덤(늘 같은 동물) — 남 wolf 로키·panther 팬텀·doberman 듀크 / 여 cat 모모·bunny 토롱이·puppy 몽이. 늑대·도베르만·강아지 = 이가 그림(dog) 색만 바꿈, 흑표범 = 고양이 그림 색만 바꿈(app.js PCOL). 직접 정하려면 data.js `"pet": "wolf"` 등 + `"pet_name"`, 끄려면 `"pet": "none"`. 누르면 하트 + 화면 아래쪽에 "OO가 전하는 말" 카드(감성 글귀 40개 PQ 중 랜덤, 연달아 같은 것 X, 6.5초 뒤·누르면 닫힘, style.css .petq). 밥 먹기·말풍선 반응은 뺌. 카드 첫 줄에 회원 이름 부르기(2026-11-19 "수업 때처럼 이름 옆에 님") = data.js `call`(채와와 = "채원") 또는 이름에서 성 뺀 것 + "님,"(그룹 PT는 안 부름).
- 지금 쓰는 회원: 이다혜 pinkcheck(m/dahye-dfpttw) · 채와와 chihuahua(m/chaewon-ryfvmy). 다른 회원은 기본 테마(남 N / 여 W, 2026-11-28 색). 코드 style.css 맨 아래 테마 블록, app.js THM·mascot() — 새 테마는 THM 허용 목록·mascot()·exicons STY·style.css 블록 넷 다.

## 동욱쌤 사이트 기능 합침 (2026-11-14 팀장 "내 것도 동욱쌤 거처럼, 테마는 그대로")
- 장동욱 사이트(gymtos-dodang.github.io, GitHub gymtos-dodang/gymtos-dodang.github.io)의 회원 노트 앱 화면을 이 사이트에 합침. 두 사이트 공통 조상 = 그쪽 커밋 e550a3b(2026-11-11 site.js) → app.js·style.css·exicons.js를 3-way 합치기(git merge-file)하고 충돌은 손으로 정리.
- 들어온 것(설명은 그쪽 CLAUDE.md와 같음): 앱 화면 A안(떠 있는 아래 탭 홈·운동·식단·기록·나, 위 종·⚙️ 설정·이름 동그라미) · 출석 도장 · 오늘 운동 큰 카드·위젯 · 운동 탭(루틴 | 자세 복습지 전환) · 루틴 한눈에·종목 자세히 보기 창(회원 폰에서 종목 카드 누르면) · ✓ 운동 기록·기록 탭(#log, mw:<주소>:log) · 첫날 vs 오늘(#growth) · 이번 주 요일 옮기기(mw:<주소>:mv) · 복습지 부위별 칩 · 처음 둘러보기(튜토리얼)·⚙️ 설정 · 앱으로 설치 안내(#app) · 뒤로 가기 버튼 · 화면 넘김 D안 · 로딩 화면(앱 아이콘) · 선생님 메모(assets/memo.js, 창고 coach:memo:<주소>) · 회원별 스킨(data.js skin: bunny/sheep, assets/theme/bunny·sheep).
- **이 사이트 것 그대로 둔 것**: 색(남 블랙+골드 / 여 오렌지+브라운 — 그쪽 빨강·핑크는 전부 우리 색으로 바꿈, 도장 --seal 남 금색·여 오렌지) · 담당 선생님 이름(TRN·TRL, 박현규 팀장) · 회원별 테마 pinkcheck·chihuahua(마스코트는 홈 '오늘' 제목 오른쪽 .hlead .mascot, 큰 카드·도장 색도 테마색) · 복습지 날짜별 묶음 + 그날 더 한 운동(부위 칩과 같이 — 칩을 고르면 그 부위 없는 날짜 칸은 숨김) · 사진·영상 복습지 · 회원 정보·불편한 곳 · 터치해서 고치기(선생님 보기에선 종목 카드 누르면 고치기 창, 회원 폰에선 자세히 보기 창 — html.can-edit) · 식단 고치기 · 선생님 페이지(coach-co8rde/)는 그대로(우리 팀장·선생님 여러 명 화면) · 404.html(폰에서 만든 회원 = pub:m:<주소>:profile).
- 빠진 것: 이 사이트의 옛 '앱처럼' 화면 넘김·옆으로 밀기·당겨서 새로고침·시작 화면(로고+이름)·채와와 치와와 시작 화면 그림 → 그쪽 D안·로딩 화면으로 바뀜.
- 홈 화면 앱 아이콘: `python3 _tools/make_member_icon.py`(노트 표지 + GYMTOS 로고, 남 블랙·금색 책갈피 / 여 오렌지·흰 책갈피) → assets/icon-m|f-180·192·512.png. 회원 폴더마다 manifest.webmanifest, index.html `<html data-sex>`·홈 화면 앱 메타. **새 회원 껍데기도 이 모양으로**(sample 복사).
- 코드 고친 뒤 커밋 전에 `python3 _tools/bump_ver.py`(아이폰 홈 화면 앱 캐시 — 주소 끝 ?v= 바꿈).
- 앞으로 동욱쌤 쪽에 새 기능이 생겨 또 가져오려면: 그쪽 저장소를 받아 이번 합친 뒤 그쪽 커밋(2026-11-14 663f528)을 기준으로 다시 3-way.

## 동욱쌤 기능 2차 합침 (2026-11-17 팀장 "핸드폰도 빠르게, 동욱쌤 거 카피해서 업그레이드")
- 기준 = 그쪽 663f528 → a93f456. app.js·style.css·exicons.js·memo.js 3-way, 토끼 스킨 그림(assets/theme/bunny) 새것.
- 들어온 것: 배지 리메이크(45개 에나멜 핀·출석/기록/성장 탭·획득 팝업·홈 대표 배지 칩, mw:<주소>:bg) · ✓하면 자동 출석 + 나 탭 이번 달 출석 순위(이름 가림) · 루틴 고치기 개편(꾹 눌러 끌기·요일 정리·종목 ⋯) · 요일 옮기기 개선 · 칸 접기 애니메이션 · 돌아다니는 펫(data.js pet:"bunny"/"cat") · 새 종목·아이콘(스파이더 컬·프리처 컬 머신·와이드/클로즈그립 풀다운·프론트 로우 머신·티바로우 머신·페이스풀(서서)).
- 안 가져온 것: 그쪽 유리(뒤 흐림) 효과 — 폰이 느려져서 style.css "가볍게"에서 backdrop-filter 전부 끔(대신 거의 불투명 색). 근육 지도 v4 그림(그쪽 색이라 우리 금색·오렌지 그대로). 선생님 페이지 변경.
- 다음에 또 가져올 때 기준 커밋 = a93f456.

## 복습지 본 표시 (2026-11-18 팀장 "회원님들이 복습지 보면 본 거 알 수 있게")
- 회원 폰에서 복습지(#form-<id>)를 열면 창고 `mw:<주소>:seen` = {복습지id: [처음 본 시각, 마지막 본 시각, 본 횟수]}(초, 10분 안에 다시 열면 안 셈). 폰 기억 ptnote:<주소>:seen, 다른 폰 기록과 합침. 선생님 보기·PT 안내서 데모에서 연 건 안 셈. 재배포 필요 없음.
- 선생님 보기에서만 보임: 복습지 목록 카드 "✓ 봤어요 11/18"(초록) / "아직 안 봤어요"(회색), 복습지 안 맨 위 한 줄(처음 본 시각·몇 번·마지막). 선생님 페이지 회원 카드(꾹 눌러 펼침) "복습지 n개 · 봄 m". 코드 app.js seenMark·seenServer·seenChip·seenLine, coach index.html r.M._seen.
- 기록은 이 기능을 올린 뒤부터(그 전에 본 건 모름).

## 먹은 것 기록 — 식단 사진 (2026-11-20 팀장 "식단 사진으로 찍어 나도 회원님도 기록, 양·칼로리·순탄수·순단백·지방 분석")
- 식단 탭 맨 위 "먹은 것 기록": 날짜 넘기기(‹ ›, 미래 X) · 하루 칼로리 합계 + 순탄수·순단백·지방 g·칼로리 비율 막대 · "📷 사진 찍어 기록하기" · 끼니 카드(사진·음식별 g/kcal/탄단지·메모·한마디·고치기·삭제 두 번). 회원 폰·선생님 보기 둘 다 기록·고치기·삭제(누가 썼는지 "회원님 기록/선생님 기록"). PT 안내서 데모에선 버튼 숨김.
- 기록 창: 끼니(아침·점심·저녁·간식·운동 후) · 사진(앨범/카메라, 긴 쪽 1280px JPEG) · "✨ 사진 보고 자동 분석" · 메모 · 음식 줄(이름·g·kcal·탄·단·지). 음식 이름이 app.js FOOD_DB(100g당 대략값 60여 개)에 있으면 g 넣으면 자동 계산, 자동 분석 값도 g를 고치면 비례로 다시 계산.
- 저장: 창고 kv `mw:<주소>:meal:<YYYY-MM-DD>` [{id,t,img,memo,note,items:[{n,g,kcal,c,p,f}],by,at}] (하루 4KB ≈ 6~8끼). 폰 기억 ptnote:<주소>:meal. c = 순탄수(식이섬유 뺀).
- 사진: 창고 POST meal_img {m, data} → 드라이브 "PT노트 식단 사진" 폴더(회원 폰도 올림, 열쇠 X). 자동 분석: POST meal_ai {data, hint} → 스크립트 속성 **GEMINI_KEY**(구글 AI Studio 키) 있으면 Gemini(GEMINI_MODEL, 기본 gemini-2.5-flash)가 {items, note} — 키가 없으면 "자동 분석 준비 중" 안내만. **창고 코드 바뀜(meal_img·meal_ai) → 새 버전 배포 + UrlFetchApp 권한 승인 필요.**
- 코드 app.js FOOD_DB·mealServer·mealSection·mealSheet·mealSave, style.css "먹은 것 기록" 블록.

## 로고 뺌 (2026-11-20 팀장 "짐토스 마크 싹다 빼줘")
- GYMTOS 로고 그림(assets/logo.png)을 화면에서 전부 뺌: 회원 노트·404·선생님 페이지 위 막대 왼쪽 = 글자 "PT NOTE"(.bar-brand), 첫 화면 index.html·아이패드 소개(intro.html) 로고 삭제, PT 안내서 표지 GYMTOS 글자 → PT NOTE, 월간 리포트·성장 카드 위 브랜드 → MY PT NOTE.
- 홈 화면 앱 아이콘(make_member_icon.py)은 로고 대신 덤벨 그림, 선생님 앱 아이콘(assets/icon-coach-*)은 블랙 바탕 "PT" + 금색 COACH 띠. og.jpg(make_og.py)도 로고 빼고 아래 띠 "담당 박현규 팀장"으로 전부 다시 만듦.
- 남겨 둔 것: 브라우저 탭 제목·선생님 페이지 부제 등 글자 "GYMTOS 도당점"(site.js brand). 새로 만드는 화면에도 로고 그림 넣지 말 것.

## 가볍게 (2026-11-17 팀장 "홈페이지·핸드폰 전체가 렉")
- 로딩 화면 최소 1초 → 0.35초. 계속 움직이는 큰 카드 빛 덩어리의 blur 필터·위 막대·아래 탭·팝업의 backdrop-filter(뒤 흐림) 뺌(모양은 거의 같음, style.css 맨 아래 "가볍게").
- 화면 밖 칸은 .offv로 CSS 애니메이션 멈춤 + 그 안 움직이는 SVG 아이콘 pauseAnimations, 앱을 안 볼 땐(html.hid) 전부 멈춤 — app.js "가볍게" 블록(IntersectionObserver, #view 자식 감시). 새 칸도 자동.
- 새 꾸밈을 넣을 때: 계속 움직이는 것에 filter: blur·backdrop-filter 쓰지 말 것.

## 새 공지 팝업 (2026-11-05 트레이너 요청)
- data.js notices 맨 위에 새 공지를 올리면, 회원이 PT 노트를 열 때 화면 위에서 팝업이 내려왔다가 약 5초 뒤 사라짐(위로 밀어도 닫힘). 누르면 공지 탭의 그 공지로 이동해 반짝 표시.
- 공지 하나당 팝업은 한 번만. 공지 탭을 열기 전까지 아래 '공지' 탭에 빨간 점. 14일 넘은 공지는 새 공지로 안 침.
- 공지 구분은 date + title. 기록은 회원 휴대폰(localStorage)에만 → 다른 폰·브라우저로 열면 다시 뜸. 코드는 app.js의 showNoticePop.

## 선생님 페이지 (2026-11-05 트레이너 요청)
- 주소: https://gusrb0259-png.github.io/coach-co8rde/ (선생님만 아는 주소, 회원에게 보내지 말 것). 홈 화면에 추가하면 앱 하나("PT노트 쌤")로 모든 회원 PT 노트에 들어감.
- 구성: 오늘 한눈에(오늘 출석·미출석·담당 회원 수) → 회원 카드(오늘 "출석"+초록 LED·시간 / "미출석"(빨강) / 쉬는 날, 이번 달 출석 횟수, 마지막 출석, 루틴 버전, 복습지 수, 바로가기 홈·출석·목표·루틴·복습지).
- **아이패드 화면** (2026-11-11 "PT통합노트도 아이패드버전"): 같은 주소(coach-co8rde/)인데 폭 760px 이상이면 두 칸(body.pad) — 왼쪽 380px(1100px↑ 430px) = 지금 선생님 페이지 그대로(자체 스크롤), 오른쪽 = 누른 회원 PT 노트를 iframe으로 바로 띄움(회원 카드·바로가기·출석왕 링크 다 가로챔, 고른 카드 테두리 강조, 위 띠 이름 + 새로고침 + 새 창으로 ↗, 마지막으로 연 회원은 sessionStorage ptpane로 다시 열기). iframe 안에선 "← 회원 목록" 버튼 안 붙음(app.js window.self === window.top 확인), 루틴 고치기·출석 보기는 그대로 됨. 폰(760px 미만)은 예전 그대로.
- **칸 접기·펼치기** (2026-11-11 "공간 확보"): 오늘 한눈에·이번 달 출석왕·전체 공지·회원 목록·앱처럼 쓰기 — 제목이나 오른쪽 ⌄ 누르면 접힘(›)/펼침, 그 폰에 기억(localStorage ptcoach:fold). 접으면 제목 옆에 한 줄 요약(출석 n · 미출석 n / 1등 이름 n회 / 보낸 공지 n개 / n명). section[data-fold] + JS가 .fbody로 감쌈, 요약은 fsum(키, 글).
- **회원 목록 = 앱 아이콘 타일** (2026-11-14 팀장 "동욱쌤처럼 간편하게"): 4칸 격자, 성(첫 글자) 네모 아이콘(남 블랙·여 오렌지) + 이름(성 뺌) + 오늘 상태(출석 시각 초록 / 미출석 빨강 / 쉬는 날 회색). 출석이면 초록 테두리, 불편한 곳(care)이 있고 아직 안 왔으면 금색 테두리. **누르면 바로 노트, 꾹(0.5초) 누르면 그 자리에서 펼침**(전체 이름·목표·⚠·출석 정보·담당 ▾·바로가기·접기·삭제) — 한 번에 하나. 밀어서 삭제는 펼친 카드에서만. 코드 coach index.html card()·꾹 누르기 블록, CSS "회원 목록 = 앱 아이콘 타일".
- **빨리 열기** (2026-11-19 팀장 "폰으로 보면 랙이 너무 심해"): 예전엔 연결된 다른 선생님 개인 사이트(동욱쌤 14명) 회원을 다 불러올 때까지(10~20초) 목록을 하나도 안 그렸음 → 이제 내 회원부터 바로 그리고 개인 사이트 회원은 다 오면 아래에 덧붙임. 창고 coach:* 답(kv_get)은 폰에 기억(localStorage ptcoach:boot)해서 다음부터 열자마자 그걸로 그리고, 새 답이 같으면 다시 안 그림. 회원별 출석도 기억(ptcoach:days)해서 '불러오는 중' 없이 지난 값부터 보여 줌. 앱으로 돌아올 때 1분 안이면 다시 안 불러옴. 코드 coach index.html render·draw·coachApply·coachCached·RGEN·EXT_ROWS.
- 회원 목록 위 검색칸(스크롤해도 위에 붙음): 이름 일부·초성(ㅊㅈㅎ) 검색 + 전체/출석/미출석 거르기 칩(개수 표시).
- 회원 목록은 coach-co8rde/members.js — **새 회원 PT 노트를 만들면 여기에도 주소 추가**.
- 선생님 페이지를 한 번 연 휴대폰(localStorage ptcoach)에서는 회원 페이지 위에 "← 회원 목록" 버튼이 생기고, 출석 상자는 보기 전용(눌러도 안 바뀜).
- 출석 창고 주소(ATT_API)가 app.js와 coach-co8rde/index.html 두 곳에 있음 — 바꾸면 둘 다.

## PT 안내서 (2026-11-06 트레이너 요청, 처음 이름 "세일즈북" → "대놓고 세일즈한다 느낌"이라 PT 안내서로 바꿈 — 손님에게 보이는 곳에 '세일즈' 쓰지 말 것)
- 워크인·OT 상담 때 선생님 폰으로 넘겨 보여주는 화면: https://gusrb0259-png.github.io/coach-co8rde/guide.html (선생님 페이지 맨 위 분홍 "PT 안내서 열기" 카드, 옛 주소 sales.html은 guide.html로 넘겨줌). 디자인 시안은 Claude 디자인 캔버스 "PT 세일즈북 시안"(A 5장 + B 관리 현황).
- **폰·아이패드 둘 다 8장·같은 문구** (2026-11-07): 1 표지·트레이너 소개(자격 3갈래) → 2 이런 고민 → PT 노트로 해결(폰: 2×3 칸, 칸마다 잘리지 않는 2:1 실제 화면 그림 guide/t3-*.jpg(화면 부품을 통째로 찍은 것 — 잘린 조각 X) + 분홍 "보기 →", 누르면 아무 회원 실제 노트) → 3 12개월 계단(3단계 다음 목표 = 바디프로필·대회 도전·혼자 운동 졸업) + 첫 달 → 4 남성 비포애프터 + 인바디 → 5 여성 비포애프터 → **6 지금 관리 현황(자동, "다시 넣어줘")** — 담당 회원·루틴 업데이트·복습지·식단 숫자, 최근 관리 기록 4줄, 회원별 단계 칩 → 7 가격(10~100회 막대) → 8 상담 안내(연락처). ✎ = 담당 회원 수(비우면 자동) + 연락처, 기기마다 localStorage ptsales에 따로 저장(폰 버전·아이패드 버전 둘 다 ✎ 있음). **쪽마다 스크롤 없이 한 화면**(.in.fit, 760px 이하는 @media로 더 줄임, 작은 폰은 2쪽 아래 띠 숨김) — 내용 바꾸면 390×844·375×667에서 넘치는지 확인. 한쪽을 고치면 다른 쪽도 같은 문구로 맞출 것.
- "실제로 보기" 버튼(.go data-go=routine/form/diet/goal/body/home): 그 내용이 있는 회원 중 아무나 골라 /m/<주소>/#탭 으로 이동. 이동 전 sessionStorage "ptdemo"=안내서 주소#p쪽 → 회원 PT 노트(app.js DEMO)는 이름 가운데 글자 O로 가림(제목·위 막대·화면 글자 전부), 위 막대 "← PT 안내서"(그 쪽으로 돌아옴), 새 공지 팝업 안 띄움. 선생님 페이지·안내서를 열면 ptdemo 지움. 회원 주소 끝에 ?demo 를 붙여도(예 /m/sample-k7d2qx/?demo#routine) 이름만 가림 — 가로형 소개 슬라이드 "보기 →" 링크가 이걸 씀.
- 사진은 coach-co8rde/guide/ (trainer·ba-m1·ba-m2·ba-w1·ba-w2·inbody·rv017~026). 옛 소개 PPT에서 뽑은 것.
- 자격·경력: PT 안내서(guide.html·intro.html)의 [자격 n]·[경력] 빈칸을 처음 세팅 때 채움.
- **폰 버전 / 아이패드 버전** (2026-11-07): guide.html = 폰(세로 8쪽), coach-co8rde/intro.html = 아이패드·컴퓨터(가로 8장, 1920×1080을 화면에 맞춰 줄임, 밀어서·화살표로 넘김, #p쪽).
  - guide.html은 가로로 넓은 화면(폭 900 이상 & 가로)이면 intro.html로 자동 이동. 위 "아이패드"/"폰 버전" 버튼으로 바꾸면 localStorage ptview(pad/phone)에 기억해서 그걸 따름.
- **포인트 그라데이션** (2026-11-08 시안 B "약간 움직이는 그라데이션 느낌으로"): 배경은 그대로, 볼 곳에만 — 제목 글자(네이비/흰색 사이로 분홍빛이 9초에 한 번 천천히 지나감), 분홍 칸(상담 띠·관리 현황 끝 띠·'오늘 시작' 등)·100회 막대에 빛이 6초 흐름, 계단 위→아래 진해짐, 금색 '다음 목표' 칩 반짝, 나머지 가격 막대·숫자 칸은 살짝 광. 폰 guide.html·아이패드 intro.html 둘 다(@keyframes gflow, intro는 인라인 색으로 골라 씀). 움직임 줄이기 설정이면 멈춤.
- 숫자·기록은 members.js 회원들의 data.js에서 자동 계산: 담당 회원 = 이름 수(그룹은 2명), 루틴 업데이트 = 루틴 버전 숫자 합, 복습지 수, 맞춤 식단 수, 최근 관리 기록 = notices(“PT 노트가 열렸어요” 제외) 최신 8개, 회원별 현황 = 단계·개월차·주 n회·루틴 버전·복습지·식단.
- 상담 손님에게 보이는 화면이라 회원 이름은 가운데 글자를 O로 가림(공지 제목 속 이름도). 비포애프터 사진은 옛 소개 PPT에 쓰던 것만(새 사진은 동의받은 회원만).
- "✎ 고치기": 담당 회원 수(비우면 자동), 등록 혜택, 연락처 — 그 휴대폰 localStorage(ptsales)에만 저장. 혜택·연락처가 비어 있으면 그 줄이 안 보임.

## 복습지 목록 날짜별 (2026-11-12 트레이너 "날짜별 ㄱ")
- 회원 노트 복습지 탭(#forms)은 복습지 date(“2026. 11. 12” 꼴, 숫자 3개만 읽음)로 묶어서 "11월 12일 (목) · 3개" 제목 아래 보여 줌. 최신 날짜가 위, 같은 날은 forms 순서 그대로, 올해가 아니면 "2025년 …". 홈 '최근 자세 복습지'는 그대로 2개. 코드 app.js formKey·formDays, style.css .fday. → **복습지 date는 수업한 날짜로** 넣을 것.

## 그날 더 한 운동 (2026-11-12 트레이너 "수업한 날 회원님들이 추가로 운동을 더 하면 종목을 더 추가하고 싶다")
- 회원 노트 복습지 탭: 날짜 칸마다 "＋ 이날 더 한 운동 추가"(오늘 칸이 없으면 맨 위 "＋ 오늘 더 한 운동 기록하기") → 운동 이름(도당점 종목 목록 RT_CAT 자동 완성)·세트·횟수·kg·메모 → 그 날짜 칸 아래 "이날 더 한 운동" 목록(아이콘 + 3세트 × 15회 · 25kg + 메모, 삭제 두 번). 복습지 없는 날도 더 한 운동만 있으면 날짜 칸이 생김. 날짜 제목 옆 "복습지 n개 · 더 한 운동 n개".
- **세트 표** (2026-11-20 팀장 "운동 기록 앱처럼 세트추가·세트삭제"): 기록 창이 세트마다 KG·회·완료 ✓ 줄 + "＋ 세트추가"(바로 위 세트 값 복사, 20세트까지)·"－ 세트삭제"(1세트는 남김) + 볼륨(kg×회 합) 자동. 기록마다 ✎로 다시 고치기. 목록엔 "4세트 · 25kg×12✓ · 30×10 … · 볼륨 1,200kg". 저장 sets [[kg,회,완료0/1],…] + 옛 화면용 s·r·w(세트 수·첫 세트 회·가장 무거운 kg). 코드 app.js xdSetsText·data-xadd 핸들러, style.css .xs-*.
- 회원 본인 폰에서 바로 됨(열쇠 필요 없음) — 창고 저장소 `mw:<주소>:xd:<YYYY-MM-DD>` [{id, n, sets?, s, r, w, memo, at}] (하루 4KB까지 ≈ 20개), 폰 기억 ptnote:<주소>:xd. 선생님 보기에서도 같이 보이고 추가·삭제 됨. 창고 재배포 필요 없음(기존 kv_set mw 규칙). PT 안내서 데모에선 버튼 숨김. 코드 app.js XD·xdServer·xdBlock·formDays·xdSave, style.css .xd*.

## 자세 복습지 미디어 만들기 (영상 1개 기준)
- 웹 영상 (2026-12-07 용량 때문에 720px·crf26으로 내림 — 사이트가 GitHub Pages 1GB 한도에 0.92GB까지 찼음. 480은 전체 화면에서 흐려서 선생님이 720 선택. 11-12에 540·crf27은 "깨진다"는 말 들었음): `ffmpeg -i in.mov -an -vf "scale=720:-2,fps=30" -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p -movflags +faststart form.mp4` (약 1MB). poster.jpg는 1080px 그대로. 사이트 용량은 가끔 `du -sh --exclude=.git .`로 확인(1GB 넘으면 안 올라감).
- 카톡 대비 움직이는 그림: `-vf "scale=324:-2,fps=10" -c:v libwebp_anim -loop 0 -quality 40 form.webp`
- 아이폰 영상이 HDR(HLG, 10bit)이면 먼저 SDR로 바꾸기: `-vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"` (안 하면 색이 허옇게 뜸)
- poster.jpg (첫 장면 720px), step1.jpg (시작 자세 정지 화면), step2/3.webp (내리기·올리기 구간 1.8초, 288px, fps 12, quality 50)
- anatomy.png: 인체모형 v3 (`_tools/anatomy_v3.py`, 메모리 anatomy-v3-code 1·2와 같은 코드), 주동근 PRIMARY / 보조근 SECOND
  - 로우·풀다운 계열: 앞 {biceps, forearm: SECOND} / 뒤 {lat: PRIMARY, teres_major·rhomboid·trap_mid·delt_post·forearm: SECOND}
- 복습지 구성은 종이 복습지(2026-10 리메이크)와 같음: 히어로+KEY POINT → 01 영상 → 02 잘한 점 3개 → 03 자극 부위 → 04 동작 3단계 → 05 O·X. 트레이너 코멘트·숫자 타일·느낌 체크는 넣지 않음.

## 루틴 규칙 (루틴일지 v2.7과 같음)
- 워밍업 → 메인(피라미드 15·12·10·8, 금색) → 나머지. 하체 날은 레그 익스텐션 워밍업 → 이너·아웃타이 선행 → 메인.
- 머신·케이블은 뉴텍 5kg 단위, 덤벨 2kg 단위(한 손 무게).

## "기억해요!" 문구 (2026-11-04 트레이너 요청)
- 모든 화면 아래 "기억해요!" 띠 문구 = app.js의 QUOTES, 화면 열 때마다 랜덤.
- 루틴일지 꼬리말 문구(build_log.js FOOTER_MSGS, 메모리 routine-log-code)와 **똑같이 유지**. 루틴일지 문구를 추가·수정하면 여기 QUOTES도 같이 고칠 것.
- 맨 아래 3개(복습지용)는 PT 노트에만 있는 문구.

## 커밋
작성자: 선생님 GitHub 계정(처음 세팅 때 정한 이름·이메일로)

## 자세 복습지 달력
- 복습지 탭 맨 위 fdCal(): 월 달력(‹ › 달 넘김, FC_M). 점: 복습지=테마색(.fc-f), 더 한 운동=주황(.fc-e).
- 기록 있는 날 누르면 #fd-YYYY-MM-DD(.fday)로 스크롤+반짝. 기록 없는 지난 날은 data-xadd라 그날 더 한 운동 적기 창이 열림(DEMO 제외).
- 날짜별 접기(토글): .fday 제목(data-fdt) 누르면 접고 펼침. 처음엔 제일 최근 날만 펼침(FD_OPEN). 달력에서 날짜 누르면 그 날 펼침, 부위 탭 고르면(.fc-on) 전부 펼친 채로 시작하고 하나씩 접을 수 있음, 전체로 돌아오면 원래 접힘 상태(2026-12-24 팀장 "토글 안 먹어" — 예전엔 CSS가 강제로 펼쳐 둬서 안 접혔음).

## 운동 목록 (2026-11-20, 운동 탭 세 번째 칸 #exlib)
- app.js EXL = [이름, 부위, 기구, 아이콘 키] 약 120개. 위 3줄 탭: 전체/좋아하는(하트, 이 폰 localStorage ptnote:<slug>:exl)/자주하는·최근(XD 기록)/커스텀(목록에 없는 이름으로 적은 운동) · 부위 · 기구. 검색칸.
- 그림은 exicons 움직이는 그림 — 화면에 보이는 것만 움직임(IntersectionObserver, 나머지는 멈춘 그림). 종목별 그림이 없으면 가장 비슷한 그림을 씀.
- 운동 누르면 오늘 날짜 '더 한 운동' 세트 표가 이름 채워진 채로 열림(data-xadd + data-xname) → 세트추가·kg·회 저장(XD). 저장하면 목록에 "지난번 날짜 · 무게 × 회" 표시.
- 2차(같은 날, "플릭 앱처럼"): 종목 218개(케틀벨·전신 칸 추가). 운동 그림 누르면 exInfo() 창 — 큰 움직이는 그림, 부위·기구, 한 번수·최고 무게·추정 1RM(Epley, 15회까지)·최고 볼륨, 최고 무게 그래프(최근 10번), 최근 기록 5개, ＋기록하기.
- 세트 표: 이름 넣으면 "지난번 기록" + 그대로 불러오기(#xsLoad). 세트 ✓ 누르면 휴식 타이머(기본 90초, ±15초 바꾸면 이 폰에 기억 ptnote:<slug>:rest, 끝나면 진동).

## 출석 순위 숨김 (2026-11-20 팀장 "출석 순위 나만 보이게")
- 회원 노트 나 탭의 "N월 출석 순위"는 COACH_MODE(선생님 페이지에서 연 노트)일 때만 그림. 회원님 화면엔 안 나오고 배지가 02번이 됨. 선생님 페이지 출석왕은 그대로.

## 복습지 앞·옆·뒤 (2026-11-20 팀장 "한 영상에 앞 옆 뒤 찍어서 보내면")
- data.js 복습지에 `"angles": ["앞","옆","뒤"]`(있는 방향만, 2개 이상) → 01 영상 위에 앞·옆·뒤 탭. 파일: 앞 = form.mp4·poster.jpg·form.webp / 옆 = form-side.* / 뒤 = form-back.* (app.js renderForm ANG, setupPlayer angBar).
- 한 영상으로 받으면 contact sheet로 방향 바뀌는 시각을 찾아 `-ss 시작 -to 끝`으로 잘라 각각 같은 설정으로 만듦(카메라 옮기는 흔들린 부분은 버림). step1~3 그림은 앞(없으면 옆) 구간에서.

## 근육 위치 보기 (2026-11-21 팀장 "주동근·보조근 어디 근육인지 모르니 누르면 알 수 있게")
- 복습지 03 자극 부위의 주동근·보조근 이름이 밑줄 버튼(.mbtn) → 누르면 "근육 위치" 창: 이 복습지 근육 칩 + 몸 지도(앞·뒷모습)에서 그 근육만 깜빡이며 칠함(주동근 진한 색 / 보조근 연한 색) + 위치·하는 일.
- 몸 지도 = assets/muscle/map-M.svg·map-F.svg (`python3 _tools/make_muscle_svg.py`, 인체모형 v3 모양 그대로, 근육마다 path data-k). 근육 이름 → 그림 키·설명은 app.js MU(위에서부터 먼저 맞는 규칙). 보조근 글은 "·"로 나눔(괄호 안 · 는 안 나눔, muSplit).
- 새 근육 이름을 복습지에 쓰면 MU에 규칙이 있는지 확인(없으면 "그림에는 아직 표시하지 못하는 근육" + data의 where만 나옴).
- 2차(같은 날 "진짜 해부학처럼 디테일하게"): 지도에 피부색·근육색(연살구)·근육 결 무늬(긴 축 방향 PCA → 15° 단위 pattern fa0~fa165, .fb 층) — 고른 근육은 진한 빨강(주동근)/주황(보조근)으로 깜빡, 나머지는 옅게. 고르면 그 근육이 더 넓게 보이는 쪽(앞/뒤)으로 확대(viewBox 애니메이션) + 이름표(.mlab), 아래 "앞모습·뒷모습·전체 몸" 버튼. 코드 app.js muSheet muZoom.
- 3차(같은 날 "이다혜님 봐봐"): 03 자극 부위 큰 그림(anatomy.png)도 열 때 같은 해부도 지도로 바꿔 그림(app.js muInline — 주동근 빨강·보조근 주황, 이름은 MU 규칙으로 찾음, 누르면 근육 위치 창). 지도를 못 불러오거나 이름을 하나도 못 찾으면 anatomy.png 그대로. 03 칸 주동근·보조근 칩 색도 빨강·주황.

## 짐토스 글자도 뺌 (2026-11-21 팀장 "내가 짐토스 싹다 빼라고 했잖아")
- 로고뿐 아니라 글자 GYMTOS·짐토스·도당점도 화면에서 전부 뺌: site.js brand·branch = "" → 회원 노트 아래 띠 "MY PT NOTE · PERSONAL TRAINING", 리포트 "담당 박현규 팀장"만, 회원 index.html·og:title "OOO 회원님 PT 노트", 404·첫 화면·선생님 페이지 제목·부제(PT NOTE), PT 안내서 문구. **새 회원 껍데기·새 화면에도 GYMTOS/짐토스/도당점 글자 넣지 말 것.** (코드 주석·_tools는 화면에 안 나와서 그대로)
## 옛 화면 자동 새로고침 (2026-11-21)
- bump_ver.py가 assets/ver.txt에 버전을 씀 → app.js가 열 때 ver.txt(no-store)를 보고 지금 화면의 ?v= 보다 새것이면 한 번 location.reload(). GitHub Pages가 index.html을 최대 10분 캐시해서 "안 바뀌었다"가 생겼음. **코드 고치면 꼭 bump_ver 돌릴 것.**
- (2026-11-23 "여기도 짐토스 있잖아") 선생님 페이지도 같은 자동 새로고침(coach index.html 맨 위, site.js ?v= 와 ver.txt 비교) + 앱으로 돌아올 때(visibilitychange)도 확인. 선생님 페이지 부제는 "PT NOTE · 담당 회원 n명".

## (옛 색 — 지금 색은 아래 2026-11-28) 여성 기본 테마 = 애프리콧·플럼·모브 (2026-11-24 팀장 "여자 회원님들은 이 색으로, 기본 테마인 사람들만")
- 애프리콧 #FCA873 · 플럼 #3A1D37 · 모브 #A868A6. data.js theme이 없는 여성 회원만(지금 홍지현·양희란·유은정·송지혜·전소희). 이다혜 pinkcheck·채와와 chihuahua는 예전 그대로.
- style.css 맨 아래 `:root[data-sex="F"]:not([data-theme])` 변수 덮어쓰기(큰 카드 = 플럼 바탕 + 모브·애프리콧 빛, 버튼·점 = 모브). 그림: app.js icv() = "W" → assets/icons/W(make_icons.py "#A868A6" + smith), assets/food/W(make_diet_web.py), exicons STY.W(모브 사람 + 애프리콧 자극 부위), 홈 화면 앱 아이콘 icon-w-*.png(make_member_icon.py "w"), og.jpg make_og.py W, 회원 index theme-color #3A1D37. 선생님 페이지 여자 회원 동그라미·막대 = 모브.
- 예전 오렌지(F) 파일은 회원 테마 회원(pinkcheck·chihuahua)이 PNG·아이콘에 아직 쓰니까 지우지 말 것.

## (옛 색 — 지금 색은 아래 2026-11-28) 남성 기본 테마 = 제트 블랙·세룰리언·네온 로즈 (2026-11-24 팀장 "남자는 이 조합으로")
- #0A0A0A · #007BA7 · #FF2D95. data.js theme 없는 남성 회원(지금 백옥규·샘플). style.css 맨 아래 `:root[data-sex="M"]:not([data-theme])` — 큰 카드 블랙 + 세룰리언·로즈 빛, 글자 강조 세룰리언, 도장·점·LED 로즈. 루틴 메인 종목 금색 표시는 규칙이라 그대로.
- 그림: app.js icv() = "N" → icons/N(make_icons.py "#007BA7" + smith), food/N, exicons STY.N(블랙 사람 + 로즈 자극 부위), icon-n-*.png, og.jpg make_og.py N, 회원 index theme-color #0A0A0A. **새 남자 회원은 icon-n·theme-color #0E1424·og N으로.**
- exicons.js svg()가 sex를 F/M만 받던 걸 F·W·N도 받게 고침(P·C 테마 회원은 예전처럼 M 그림 — 건드리지 않음).

## 이다혜 앱 아이콘 = 분홍 체크 + 덤벨 (2026-11-27 팀장 "이다혜님 핸드폰에 뜨는 아이콘 덤벨로")
- assets/icon-p-180/192/512.png (`python3 _tools/make_icon_dumbbell.py`) — 이다혜 index.html·manifest만 씀. 아이폰은 홈 화면 아이콘을 지우고 다시 추가해야 바뀜.

## 기본 테마 색 바꿈 (2026-11-28 팀장 인스타 디자인 캡처 "남잔 왼쪽 위 사진 색감, 여잔 오른쪽 사진 위 색감")
- 남(N) = 크롬 스틸 나이트: 딥 네이비 블랙 #0E1424 · 스틸 블루 #6E8FBF(글자 강조 #4E6E9E) · 아이스 #9DB8E0 · 실버 #C9D8EE. icons/N = make_icons.py "#4E6E9E", theme-color #0E1424.
- 여(W) = 깊은 바다 리퀴드 글래스: 딥 오션 #0B3550 · 틸 #1D6F8E · 아쿠아 #6EC3DC · 물거품 #EAF4F8 (자극 부위 산호 #F08A6E). icons/W = make_icons.py "#1D6F8E", theme-color #0B3550.
- 위 2026-11-24 남·여 기본 테마 설명의 색 숫자는 이걸로 바뀜(파일·구조는 그대로 N/W). og.jpg·앱 아이콘·food·exicons STY.N/W 전부 다시 만듦. 테마 회원(pinkcheck·chihuahua)은 그대로.
- 2026-11-28 "한강 윤슬 느낌"(팀장 사진): 여성 기본 테마 큰 카드(.thero·.hero) = 짙은 회청색 물(#2A3135→#444D52) + 동그란 빛망울(흰 속·분홍/살구/연보라 테두리), 위는 듬성·아래는 촘촘한 띠, 세 겹이 다른 방향으로 흘러 반짝(style.css 맨 아래 yunseul, blur 없음, 화면 밖·움직임 줄이기면 멈춤).

## 블렌더 3D 꾸밈 (2026-12-31 팀장 "안 바뀌잖아" → "더 디테일하고 완벽하게, 테마 있는 사람들도")
- 모든 회원(스킨 회원만 예전 그림). 색 4벌 assets/d3/W(여 기본)·N(남 기본)·P(이다혜 pinkcheck)·C(채와와 chihuahua): 출석 도장(stamp·stamp_on) · 오늘 카드 덤벨(24장 움직임, 쉬는 날은 moon) · 출석률 링(ring/00~20 = 5%씩, 숫자는 실제 값) · 불꽃 · PT 여정 계단(새싹·덤벨·트로피) + 핀 · 아래 탭 아이콘(t_home·t_ex·t_food·t_log·t_me).
- 배지: assets/d3/badge/<배지 id>.webp (공통). 새 배지를 BG_ST에 넣으면 그림도 만들 것(badge_tex.js → badge.py <id> → conv2.py), 없으면 깨진 그림. 못 받은 건 CSS로 회색. 바프 완료 배지만 예전 SVG.
- 펫: assets/d3/pet/<cat·panther·dog·wolf·doberman·puppy·bunny·boni>.webp = 10칸 그림띠(0~7 걷기·폴짝, 8 앉기, 9 웃는 눈). 햄스터는 예전 SVG. 홈 보니(이다혜) = assets/d3/boni.webp. 채와와 홈 치와와는 트레이너가 준 그림 그대로.
- 새 회원 테마를 만들면 base4.py 색 한 벌 + conv2.py + app.js d3() 색 글자 추가.
- 만드는 코드 _tools/blender/(pip install bpy, 작업 폴더 /home/claude/work/b3d 기준). 화면 코드 app.js d3()·journey3d()·bgIcon()·P3, style.css 맨 아래. 바프 모드 그래프는 예전 그대로.
