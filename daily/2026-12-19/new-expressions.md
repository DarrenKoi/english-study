# 2026-12-19 — 새 표현

오늘 배치는 prototypes 의 bulk_recipe_copy 문서 25개와 대화 1개입니다. 문서는 거의 다 한국어와 코드라서 영어는 FTP 프록시 배치 크기를 정한 ADR 한 편에서 골랐습니다. 이 ADR 은 전에도 한 번 다뤄서 `load-bearing`, `briefly co-resident`, `deliberately defers` 같은 표현은 이미 노트에 있습니다. 그때 지나친 12개만 새로 담았습니다. 숫자를 대며 한계를 설명하는 말이 많습니다.

## "~300 hosts, of which only 20–30 carry large files"
- 레지스터: professional, technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 전체 수를 말한 뒤 그중 일부만 해당한다고 좁힐 때(설계 문서·보고서, 격식)
- 한국어: 호스트 약 300대, 그중 큰 파일이 있는 건 20~30대뿐
- 설명: `of which` 는 앞의 명사를 받아 "그중"으로 잇는 관계대명사입니다. 사람이면 `of whom` 을 씁니다. `only` 가 붙어 "전체에 비하면 적다"는 판단까지 실립니다. `carry` 는 파일이 '들어 있다'를 호스트가 짐을 지고 있는 그림으로 말합니다.
- 예문: We run about 40 nightly jobs, of which only three touch the production database.
- 유사어: and only 20–30 of them carry large files (구어, 문장을 둘로 나눔), 20–30 of the ~300 hosts (가장 짧음, 표·요약용)

## "Roughly 4× more HTTP round trips for the same fleet"
- 레지스터: technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 결정의 비용을 요청 횟수로 밝힐 때(ADR 의 Consequences, 성능 논의)
- 한국어: 같은 장비 대수에 HTTP 왕복이 대략 4배
- 설명: `round trip` 은 요청을 보내고 응답을 받는 한 번의 왕복입니다. 배치를 20에서 5로 줄이면 왕복이 15번에서 60번으로 늘어납니다. `for the same fleet` 이 "일의 양은 그대로인데"라는 조건을 답니다. 동사 없이 명사구로만 쓴 것은 Consequences 목록의 관례입니다.
- 예문: Fetching each row separately costs one round trip per row, so batch the query instead.
- 유사어: requests (왕복이라는 느낌 없이 횟수만), back-and-forth (구어, 사람 사이 대화에도 씀)

## "small batches stop being enough"
- 레지스터: conversational, technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 지금 해법이 어느 조건부터 안 통하는지 말할 때(설계 논의, 구어에 가까운 문어)
- 한국어: 배치를 작게 잡는 것만으로는 부족해진다
- 설명: `stop being + 형용사` 는 "더는 ~하지 않게 되다"입니다. `are not enough` 는 지금 부족하다는 말이고 `stop being enough` 는 지금은 충분하다는 사실을 깔고 있습니다. 원문은 `If the file profile changes materially` 조건 뒤에 이 말을 놓고 곧바로 `the proxy should move to a streaming transport` 로 다음 수를 댑니다.
- 예문: Once the table passes a few million rows, a single index stops being enough.
- 유사어: no longer suffice (격식, 문서), won't cut it anymore (구어, 캐주얼)
- 반의어: still hold up (아직 버틴다)

## "The direct Airflow path is unaffected"
- 레지스터: professional, technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 변경 범위 밖에 있는 것을 한 줄로 선을 그을 때(ADR·변경 공지·PR 설명)
- 한국어: Airflow 직접 경로는 영향이 없다
- 설명: 변경을 알리는 글에서 읽는 사람이 먼저 묻는 것은 "내 쪽도 바뀌나"입니다. `X is unaffected` 가 그 질문에 답합니다. 원문은 콜론을 찍고 이유(`it streams (Mode B) … on its own worker`)를 바로 붙였습니다.
- 예문: Existing API clients are unaffected: the new field is optional and defaults to the old behavior.
- 유사어: X doesn't change (구어), X is out of scope (범위 밖이라는 선언, 영향 여부는 말하지 않음), no change to X (공지문의 짧은 표기)
- 반의어: X is impacted, X takes the hit (구어)

## "lets one stalled host consume the entire request budget"
- 레지스터: technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 설정값 하나가 어떤 사고를 허용하는지 설명할 때(장애 분석, 설계 근거)
- 한국어: 멈춘 호스트 한 대가 요청에 주어진 시간을 통째로 써 버리게 둔다
- 설명: 주어가 설정(`host_timeout=60 ≥ harakiri=60`)이고 동사가 `lets` 입니다. 설정이 사고를 일으키는 게 아니라 '막지 못한다'는 뜻이 담깁니다. `stalled` 는 죽지도 응답하지도 않는 상태이고 `budget` 은 돈이 아니라 시간 한도를 가리킵니다.
- 예문: A missing timeout lets one slow query consume the entire connection pool.
- 유사어: eat up the whole budget (구어), exhaust the request budget (격식), hog (혼자 차지하다, 캐주얼)

## "Two structural facts of the proxy make large files expensive"
- 레지스터: professional, technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 원인을 나열하기 전에 개수와 성격을 먼저 알릴 때(설계 문서·발표의 도입 문장)
- 한국어: 프록시의 구조상 두 가지 사실 때문에 큰 파일은 비용이 크다
- 설명: 번호 목록 앞에 놓는 길잡이 문장입니다. `Two` 로 개수를 예고하고 `structural` 로 "버그가 아니라 설계에서 오는 것"이라고 못 박습니다. `make A expensive` 의 `expensive` 는 메모리와 시간이 많이 든다는 뜻입니다.
- 예문: Two structural facts of the old schema make this migration slow.
- 유사어: There are two reasons large files are costly (평이), Two things about the proxy make big files a problem (구어)

## "the downloader's per-host backstop fires first"
- 레지스터: technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 타임아웃이나 안전장치 둘 중 어느 쪽이 먼저 걸리는지 말할 때(설계 근거, 장애 분석)
- 한국어: 다운로더의 호스트별 안전장치가 먼저 작동한다
- 설명: `fire` 는 타이머·트리거·알람이 '발동하다'입니다. 사람이 누르는 게 아니라 조건이 차면 저절로 걸립니다. `first` 가 요점입니다. 45초짜리가 60초짜리보다 먼저 걸려야 요청이 강제 종료되지 않고 일부 결과라도 돌아옵니다.
- 예문: Set the client timeout below the gateway's so that the client's retry fires first.
- 유사어: kicks in first (구어), triggers first (중립), takes effect first (격식, 규칙·정책에도 씀)

## "even stacked on an 800 MB pandas task"
- 레지스터: technical
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 최악의 겹침을 가정해도 한도 안이라고 보일 때(용량 계산, 설계 근거)
- 한국어: 800 MB 짜리 pandas 작업 위에 얹혀도
- 설명: `even + 과거분사구` 는 `even if it is stacked on …` 을 줄인 꼴입니다. 370 MB 가 한도 아래라는 말에 "가장 나쁜 경우까지 따져 봤다"를 덧붙입니다. `stacked on` 은 같은 워커의 메모리에 두 작업이 포개지는 그림입니다.
- 예문: The export stays under the memory limit even stacked on a full cache rebuild.
- 유사어: even on top of an 800 MB task (구어), even when it coincides with (격식, 시점이 겹친다는 쪽에 무게)

## "It cannot stream per-file the way the direct path does"
- 레지스터: conversational, professional
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 한쪽에는 있고 다른 쪽에는 없는 능력을 견줄 때(설계 설명, 회의)
- 한국어: 직접 경로처럼 파일 단위로 흘려보내지는 못한다
- 설명: `the way S does` 는 "S 가 하는 것처럼"입니다. 문법책은 `as the direct path does` 를 권하지만 실무 글에서는 `the way` 가 더 흔합니다. 끝의 `does` 는 `streams per-file` 을 대신합니다. 부정문에 쓰면 "저쪽은 되는데 이쪽은 안 된다"는 대비가 됩니다.
- 예문: The mobile app can't cache responses the way the web client does.
- 유사어: as the direct path does (격식), like the direct path does (구어, 격식 글에서는 피함), unlike the direct path (문장 앞에 두는 대비)

## "resolved in the grilling session"
- 레지스터: professional
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 수치나 전제가 어디서 확정됐는지 괄호로 밝힐 때(ADR·회의록)
- 한국어: 그릴링 세션에서 확정됨
- 설명: `resolve` 는 열려 있던 질문을 '매듭짓다'입니다. `decided` 는 여럿 중 고른 것이고 `resolved` 는 모르던 것을 알아낸 쪽에 가깝습니다. 원문은 `File profile (resolved in the grilling session):` 처럼 괄호에 넣어 출처만 남겼습니다. `grilling` 은 질문을 몰아붙여 계획을 검증하는 자리입니다.
- 예문: The retention period, resolved in last week's review, is 20 days.
- 유사어: settled in (구어에 가까움), confirmed during (확인했다는 쪽), agreed in (합의에 무게)
- 반의어: still open, left unresolved

## "a batch landing several large hosts"
- 레지스터: technical, conversational
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md
- 맥락: 운 나쁘게 무거운 것이 한 묶음에 몰리는 경우를 말할 때(최악 사례 설명)
- 한국어: 큰 호스트가 여럿 걸린 배치
- 설명: `land` 를 타동사로 써서 "(우연히) 손에 넣다, 걸리다"를 뜻합니다. `land a job` 과 같은 쓰임입니다. 배치가 호스트를 고르는 게 아니라 어쩌다 그렇게 묶인다는 우연의 느낌이 납니다. 현재분사구가 `a batch` 를 뒤에서 꾸밉니다.
- 예문: A worker landing two heavy reports at once can run out of memory.
- 유사어: a batch that happens to include (평이하고 정확), a batch that draws (추첨의 그림), an unlucky batch with (구어)

## "landed in sensible alphabetical positions"
- 레지스터: conversational, professional
- 출처: transcript:english-study [assistant] (11-20 배치 마무리 중 진행 보고)
- 맥락: 자동으로 넣은 항목이 제자리에 들어갔는지 확인한다고 말할 때(작업 진행 보고)
- 한국어: 알파벳 순으로 맞는 자리에 들어갔다
- 설명: 원문은 `I'm now checking that the new index entries landed in sensible alphabetical positions.` 입니다. 여기서 `land` 는 자동사로 "결과적으로 ~에 놓이다"입니다. `correct` 대신 `sensible` 을 고른 것은 정렬 규칙이 느슨해 정답이 하나가 아니기 때문입니다. `check that + 절` 은 "~인지 확인하다"입니다.
- 예문: After the merge, I checked that the new config keys landed in the right section.
- 유사어: ended up in the right place (구어), were inserted at the correct positions (격식, 수동), went where they should (캐주얼)
