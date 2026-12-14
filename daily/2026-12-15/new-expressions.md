# 2026-12-15 — 새 표현

오늘 배치는 skewnono 기여 안내 문서 12개와 skewnono 대화 1개입니다. 문서는 거의 한국어라 영어는 링크 제목 하나와 로그 문구 하나만 건졌습니다. 나머지는 대화에 함께 실린 영어 지침(프로젝트 CLAUDE.md, 병합 충돌 해결 스킬, 브라우저 확인 스킬)과 어시스턴트의 진행 보고에서 골랐습니다. CLAUDE.md 는 여러 번 다룬 글이라 노트에 이미 있는 표현은 건너뛰었습니다. 병합할 때 지킬 원칙, 완료 기준을 못박는 문장, 테스트가 실제로 무엇을 돌리는지 따지는 말이 많습니다.

## "main is in step with the remote"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [assistant] (푸시 뒤 진행 보고)
- 맥락: 푸시나 동기화가 끝나 양쪽이 같아졌다고 짧게 알릴 때(작업 보고, 채팅)
- 한국어: main 이 원격과 같은 상태입니다.
- 설명: `in step with` 는 "발을 맞춰 걷다"에서 왔습니다. 두 쪽이 어긋나지 않고 같이 간다는 그림이라 코드와 문서, 로컬과 원격에 두루 씁니다. 같은 대화 뒤쪽에서는 `main matches the remote` 로 바꿔 말했는데, 뜻은 같고 이쪽이 더 건조합니다.
- 예문: After the rebase, my branch is back in step with main.
- 유사어: in sync with (개발자 사이에서 가장 흔함), matches (가장 건조), up to date with (한쪽이 따라잡았다는 느낌)
- 반의어: out of step with (어긋난), has drifted from (서서히 벌어진)

## "Preserve both intents where possible."
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [skill:resolving-merge-conflicts] (대화에 로드된 스킬 지침)
- 맥락: 충돌 해결이나 리뷰에서 한쪽을 버리지 말라는 원칙을 적을 때(지침·문서, 격식)
- 한국어: 가능하면 양쪽의 의도를 모두 살리세요.
- 설명: `intent` 를 복수로 썼습니다. 변경마다 의도가 하나씩 있다고 보고 세는 것입니다. `where possible` 은 `where it is possible` 의 줄임이고, `if possible` 보다 "되는 곳에서는 전부"라는 범위 느낌이 강합니다.
- 예문: When you merge the two config files, preserve both intents where possible instead of picking a side.
- 유사어: keep both changes if you can (회화체), reconcile the two changes (둘을 맞춰 하나로, 격식), honor both sides' intent (존중의 뉘앙스)
- 반의어: discard one side (한쪽을 버리다), overwrite (덮어쓰다)

## "Where incompatible, pick the one matching the merge's stated goal and note the trade-off."
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [skill:resolving-merge-conflicts]
- 맥락: 둘 다 살릴 수 없을 때 고르는 기준을 정해 줄 때(지침, 설계 문서)
- 한국어: 양립이 안 되면 병합이 내건 목표에 맞는 쪽을 고르고, 무엇을 포기했는지 적어 두세요.
- 설명: `Where incompatible` 은 `Where they are incompatible` 에서 주어와 be 동사를 뺀 꼴로, 지침문이 즐겨 쓰는 축약입니다. `stated goal` 은 짐작한 목표가 아니라 글로 밝힌 목표. `the one matching ...` 은 현재분사가 뒤에서 `the one` 을 꾸밉니다. `note the trade-off` 는 고른 대가를 기록으로 남기라는 주문입니다.
- 예문: Where incompatible, we picked the option matching the release's stated goal and noted the trade-off in the PR description.
- 유사어: if they conflict (평이), in case of conflict (규정·계약서 말투), write down what you gave up (trade-off 를 풀어 쓴 회화체)

## "Do not invent new behaviour."
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [skill:resolving-merge-conflicts]
- 맥락: 충돌 해결, 리팩터링, 이식 작업에서 범위를 넘지 말라고 못박을 때
- 한국어: 없던 동작을 새로 만들어 넣지 마세요.
- 설명: 여기서 `invent` 는 "발명하다"보다 "없던 것을 지어내다"에 가깝습니다. 병합은 두 변경을 합치는 일이지 세 번째 동작을 만드는 일이 아니라는 뜻입니다. `behaviour` 는 영국식 철자이고 미국식은 `behavior`. 한 문서 안에서는 하나로 맞춥니다.
- 예문: This is a pure refactor, so do not invent new behaviour while you move the code.
- 유사어: don't add anything that wasn't there (회화체), stay within scope (범위를 강조), keep it behaviour-preserving (리팩터링 용어)
- 반의어: introduce a behaviour change (동작을 일부러 바꾸다)

## "Understand deeply why each change was made, and what the original intent was."
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [skill:resolving-merge-conflicts]
- 맥락: 고치기 전에 배경부터 읽으라고 지시할 때(리뷰·충돌 해결 지침)
- 한국어: 각 변경이 왜 생겼고 원래 의도가 무엇이었는지 깊이 이해하세요.
- 설명: `understand` 의 목적어가 간접의문문 둘입니다(`why ... was made`, `what ... was`). 둘 다 평서문 어순입니다. `was made` 가 수동태인 것은 누가 했는지보다 변경 자체가 중요해서입니다. `original intent` 는 "작성자가 애초에 하려던 것"으로 굳어진 조합입니다.
- 예문: Before you revert the commit, understand why the change was made and what the original intent was.
- 유사어: get the full context first (회화체), figure out what they were trying to do (더 구어), trace the rationale (근거를 따라가다, 문어)

## "Fix anything the merge broke."
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [skill:resolving-merge-conflicts]
- 맥락: 병합이나 업그레이드 뒤 뒷정리를 시킬 때(짧은 지시, 구어)
- 한국어: 병합 때문에 깨진 건 전부 고치세요.
- 설명: `anything (that) the merge broke` 에서 관계대명사가 빠졌습니다. 주어가 사람이 아니라 `the merge` 인 점이 영어답습니다. 한국어라면 "병합하다가 깨진 것"처럼 부사절로 풉니다. `anything` 은 "있다면 무엇이든"이라 없을 수도 있다는 여지를 둡니다.
- 예문: Run the test suite after the upgrade and fix anything the new version broke.
- 유사어: clean up after the merge (뒷정리 전반), repair any regressions (격식), sort out whatever broke (영국식 구어)

## "Merging and pushing is not the end of the task"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md] (대화에 로드된 프로젝트 지침)
- 맥락: "여기까지 하면 끝"이라는 착각을 미리 막을 때(작업 규칙, 팀 문서)
- 한국어: 병합하고 푸시했다고 일이 끝난 것은 아닙니다.
- 설명: 동명사 둘이 `and` 로 묶였는데 동사는 `is` 입니다. 병합과 푸시를 한 덩어리 동작으로 보기 때문입니다. `X is not the end of Y` 뒤에는 콜론이나 다음 문장으로 진짜 끝이 어디인지 알려 주는 것이 보통이고, 원문도 콜론 뒤에 정리 명령을 붙였습니다.
- 예문: Shipping the feature is not the end of the task: you still need to remove the feature flag.
- 유사어: you're not done once it's merged (회화체), the job isn't finished until ... (조건을 붙일 때), there is still cleanup to do (남은 일을 강조)

## "A task is only done when `git worktree list` shows the main tree alone."
- 레지스터: technical, professional
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 완료 기준을 확인 가능한 조건으로 못박을 때(완료 정의, 체크리스트)
- 한국어: `git worktree list` 에 main 트리만 남아야 작업이 끝난 것입니다.
- 설명: `only ... when` 은 "그때에야 비로소"입니다. 문장 끝 `alone` 은 명사 뒤에서 "그것만"을 뜻합니다. `only the main tree` 로 써도 되지만 앞에 `only` 가 이미 있어 `alone` 으로 피했습니다. 완료를 느낌이 아니라 명령 출력으로 정의한 점도 따라 할 만합니다.
- 예문: A migration is only done when the old table shows zero reads for a full week.
- 유사어: not done until (부정으로 뒤집은 꼴, 더 흔함), the definition of done is ... (애자일 용어), counts as finished once (회화체)

## "is a filesystem check, not a config flag"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 어떤 판정이 무엇에 기대는지 한 줄로 밝혀 오해를 막을 때(설계 근거, 문서)
- 한국어: 설정값이 아니라 파일 시스템을 보고 판정합니다.
- 설명: `A, not B` 를 쉼표 하나로 붙인 대조입니다. 원문은 `The path remains exact because is_cloud() is a filesystem check, not a config flag.` 로, 경로를 한 글자도 바꾸면 안 되는 이유로 이 말을 댑니다. `flag` 는 켜고 끄는 설정값입니다.
- 예문: The admin gate is a cookie check, not a login, so do not treat it as authentication.
- 유사어: it checks the disk rather than the config (풀어 쓴 꼴), detected from the path, not configured (수동태로), hard-wired to the path (바꿀 수 없다는 뉘앙스)

## "are intentionally outside the bundle"
- 레지스터: technical, professional
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 빠진 것이 실수가 아니라 설계임을 알릴 때(배포 문서, 주의 사항)
- 한국어: 일부러 묶음에 넣지 않았습니다.
- 설명: `intentionally` 한 단어가 "빠뜨린 게 아니다"를 말해 줍니다. 원문은 `Do not replace that directory:` 를 먼저 두고 콜론 뒤에 이유로 이 절을 붙였습니다. 노트에 여러 번 나온 `deliberately` 와 뜻이 같고, 회화에서는 `on purpose` 를 씁니다.
- 예문: The secrets file is intentionally outside the repository, so a fresh clone will not contain it.
- 유사어: deliberately left out of (같은 격식), kept out of ... on purpose (회화체), by design (짧은 부사구로)
- 반의어: accidentally omitted (실수로 빠진), bundled (묶음에 포함된)

## "CI runs 3.14 only, so it never exercises 3.11"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 테스트가 실제로 어느 경로와 환경을 돌리는지 따질 때(테스트 범위 설명)
- 한국어: CI 는 3.14 만 돌리므로 3.11 은 한 번도 실행해 보지 않습니다.
- 설명: `exercise` 는 "운동시키다"에서 온 말로, 코드나 환경을 실제로 돌려 본다는 뜻입니다. `test` 가 "검증한다"라면 `exercise` 는 "그 길을 지나간다"에 가깝습니다. 테스트가 있어도 특정 분기를 지나가지 않으면 `never exercises that branch` 라고 합니다.
- 예문: The mock returns no nulls, so the suite never exercises the null-handling branch.
- 유사어: cover (커버리지 용어), hit (구어: the tests never hit that branch), run against (환경을 말할 때)

## "frontend code never branches on phase"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 환경별 분기를 코드에 넣지 않는다는 설계 원칙을 적을 때
- 한국어: 프런트엔드 코드는 단계(환경)에 따라 분기하지 않습니다.
- 설명: `branch on X` 는 "X 값을 보고 if 로 갈라지다"입니다. 전치사가 `on` 이라는 점만 기억하면 됩니다. 원문은 대시 뒤에 `only NUXT_API_TARGET changes` 를 붙여 "바뀌는 것은 설정 하나뿐"으로 닫습니다.
- 예문: The handler should not branch on the user's role; pass the permission in as data instead.
- 유사어: special-case (특정 경우만 따로 처리), switch on (switch 문 느낌), check which environment it is in (풀어 쓴 회화체)

## "leaves the running adapter serving 200s from old code"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 오류 없이 조용히 잘못 돌아가는 상태를 설명할 때(장애 원인, 주의 사항)
- 한국어: 실행 중인 어댑터가 옛 코드로 200 을 계속 내보내게 됩니다.
- 설명: `leave + 목적어 + -ing` 는 "~하는 채로 내버려 두다"입니다. 원문 주어는 `a git pull that moves the template` 로, 무생물이 원인 자리에 섰습니다. `200s` 는 상태 코드를 복수로 센 것입니다. 오류가 안 나서 더 위험하다는 뉘앙스가 깔려 있습니다.
- 예문: Restarting only the web tier leaves the workers running last week's code.
- 유사어: keeps ... running stale code (낡았다는 점을 강조), silently serves outdated responses (조용하다는 점을 강조, 문어), is still on the old version (가장 평이)

## "would teach something false about the real data"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 예시, 목 데이터, 문서가 읽는 사람에게 오해를 심는지 따질 때
- 한국어: 실제 데이터를 잘못 알게 만들 것이라면
- 설명: 데이터가 `teach` 한다고 썼습니다. 목 데이터를 보는 사람이 거기서 실제 데이터의 생김새를 배운다는 관점입니다. `would` 는 "그대로 두면 그렇게 될 것"이라는 가정이고, 원문 `the current ones would teach ...` 의 `ones` 는 앞의 `values` 를 받습니다.
- 예문: Remove the sample output from the README if it would teach readers something false about the API.
- 유사어: give the wrong impression of (인상에 초점, 더 흔함), misrepresent (격식, 한 단어), be misleading about (형용사로)

## "what separate a guess from a confirmed fact"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 표시, 라벨, 출처 표기가 왜 필요한지 설명할 때(문서 규칙의 근거)
- 한국어: 추측과 확인된 사실을 가르는 것
- 설명: 원문은 `the provenance marks below are what separate a guess from a confirmed fact`. `what` 절의 동사가 복수형 `separate` 인 것은 `what` 이 복수 주어 `marks` 를 가리켜서입니다. 주어가 단수면 `is what separates` 가 됩니다. `separate A from B` 는 "A 와 B 를 가르다", `provenance` 는 출처나 내력입니다.
- 예문: Timestamps and commit hashes are what separate a verified result from a remembered one.
- 유사어: distinguish A from B (격식, 가장 일반적), tell A apart from B (회화체), draw the line between A and B (경계를 긋다)
- 반의어: blur the line between (경계를 흐리다), conflate (하나로 뭉뚱그리다)

## "agent-facing instruction text rather than teammate-facing docs"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [CLAUDE.md]
- 맥락: 문서나 화면의 독자가 누구인지 구분할 때(문서 분류, 범위 설명)
- 한국어: 동료가 읽는 문서가 아니라 에이전트가 읽는 지시문
- 설명: `-facing` 은 "~를 향한, ~가 보는"입니다. `customer-facing`, `user-facing`, `internal-facing` 처럼 명사에 붙여 얼마든지 만듭니다. 한국어 "~용"과 거의 같지만, "누가 마주 보느냐"가 기준이라 화면과 문서에 주로 붙습니다.
- 예문: The error codes are developer-facing, so the customer-facing message should say what to do next instead.
- 유사어: meant for agents, not teammates (회화체), intended for (격식), aimed at (대상 독자를 말할 때, 구어)

## "Building a Page That Merges Cleanly"
- 레지스터: technical, professional
- 출처: repo:skewnono_v3_nuxt docs/contributing/README.md
- 맥락: 가이드의 절 제목으로 "무엇을 하는 법"을 내걸 때. `merge cleanly` 는 충돌 없이 합쳐진다는 말(Git, 통합 작업)
- 한국어: 깔끔하게 병합되는 페이지 만들기
- 설명: 영어 가이드 제목은 `How to build ...` 만큼이나 동명사 `Building ...` 으로 자주 시작합니다. `merges cleanly` 의 `merge` 는 자동사라 페이지가 "합쳐진다"로 읽힙니다. Git 이 충돌 없이 병합될 때 쓰는 말과 같은 꼴입니다. 제목이라 주요 단어의 첫 글자를 대문자로 썼습니다.
- 예문: Keep your commits small, and the branch usually merges cleanly.
- 유사어: applies without conflicts (패치·커밋에), integrates smoothly (시스템 통합, 격식), drops in without changes (그대로 끼워 넣는다는 뜻, 구어)
- 반의어: conflicts with (충돌하다), needs manual resolution (손으로 풀어야 한다)

## "contrib feature ... failed to load, skipped"
- 레지스터: technical
- 출처: repo:skewnono_v3_nuxt docs/office-migration/to-office-workspace-contrib-261214.md
- 맥락: 로그 한 줄에 무엇이 실패했고 시스템이 어떻게 대응했는지 남길 때
- 한국어: contrib 기능 … 로드 실패, 건너뜀
- 설명: 로그 문구는 관사와 be 동사를 뺍니다. 문장으로 풀면 `The contrib feature ... failed to load and was skipped.` 입니다. `fail to + 동사` 는 `did not load` 와 달리 "시도했으나 못 했다"를 담습니다. 쉼표 뒤 과거분사 `skipped` 하나가 조치를 알립니다. 실패와 조치를 함께 적는 이 꼴은 로그를 쓸 때 그대로 가져다 쓰기 좋습니다.
- 예문: The plugin failed to load and was skipped, so the rest of the app started normally.
- 유사어: could not be loaded; ignoring (같은 로그 말투), load error, continuing without it (조치를 풀어 씀), import failed (원인을 좁힘)
- 반의어: loaded successfully (정상 로드), registered (등록됨)

## "omitting it dumps PNGs at the repo root"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [skill:browser-verify] (대화에 로드된 스킬 지침)
- 맥락: 인자를 빼먹으면 생기는 지저분한 부작용을 경고할 때(도구 사용 메모, 구어체 문서)
- 한국어: 그걸 빼면 PNG 가 저장소 루트에 마구 떨어집니다.
- 설명: 동명사 주어 `omitting it` 이 "빼면"이라는 조건 노릇을 합니다. `dump` 는 "아무 데나 쏟아 놓다"라서 `save` 나 `write` 와 달리 원치 않는 자리에 쌓인다는 불만이 들어 있습니다.
- 예문: Running the script without an output directory dumps the logs in whatever folder you happen to be in.
- 유사어: litters the repo root with PNGs (어질러 놓는다는 뉘앙스), ends up writing to (중립), spills into (넘쳐 들어가다)
