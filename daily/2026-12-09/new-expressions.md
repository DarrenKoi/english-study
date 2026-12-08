# 2026-12-09 — 새 표현

오늘 배치는 대화 세 개입니다. 실제 오간 말은 짧습니다. skewnono 대화의 한국어 질문과 답 한 번, herdr 자동 샘플 작업의 영어 지시 한 줄과 답이 전부입니다. 나머지는 대화에 함께 실려 온 시스템 안내문(skewnono `CLAUDE.md`, 스킬 설명, 자동 모드 안내)입니다. 이미 수집된 문구는 빼고, 처음 보는 표현만 골랐습니다.

## "I couldn't summarize it because there is no README.md at the repo root."
- 레지스터: conversational, professional
- 출처: transcript:herdr pm_notes worktree [assistant]
- 맥락: 맡은 일을 못 했을 때 못 한 사실과 이유를 한 문장에 담아 보고할 때(작업 보고·구어와 문어 모두)
- 한국어: 저장소 루트에 README.md 가 없어서 요약하지 못했습니다
- 설명: 결과(`couldn't summarize`)를 먼저 말하고 `because` 로 원인을 붙입니다. 변명처럼 들리지 않는 건 원인이 확인 가능한 사실("파일이 없다")이기 때문입니다. 뒤 문장에서 도구가 돌려준 메시지("File does not exist")를 그대로 인용해 근거까지 댔습니다.
- 예문: I couldn't run the migration because the staging database was still locked by last night's backup.
- 유사어: I wasn't able to ~ (조금 더 공손), ~ didn't go through because ~ (구어, 시도한 일이 실패했을 때)
- 반의어: I've summarized it below (해냈을 때)

## "search for other spellings"
- 레지스터: conversational, technical
- 출처: transcript:herdr pm_notes worktree [assistant]
- 맥락: 파일명·키워드의 대소문자나 표기 변형까지 찾아보는 일을 말할 때(개발 대화)
- 한국어: 다른 표기도 찾아보다
- 설명: 원문은 "so I didn't list the folder or search for other spellings like `readme.md`". `spelling` 은 철자 자체뿐 아니라 같은 이름의 표기 변형(대소문자, 하이픈 유무)을 가리킵니다. 하지 *않은* 일을 밝혀서, 지시를 지키느라 생긴 빈틈을 상대가 알게 했습니다.
- 예문: The search came back empty, so try other spellings like "e-mail" and "E-Mail" before we assume the field is missing.
- 유사어: variants (기술 문서체), case variations (대소문자 차이만 말할 때)

## "Tell me the right file name or path, or let me run a quick `ls` to find it"
- 레지스터: conversational
- 출처: transcript:herdr pm_notes worktree [assistant]
- 맥락: 막혔을 때 상대가 고를 다음 단계 두 개를 제시할 때(협업 대화)
- 한국어: 맞는 파일명이나 경로를 알려 주시거나, 아니면 제가 `ls` 를 한 번 돌려 찾게 해 주세요
- 설명: `Tell me A, or let me B` 는 "당신이 정보를 주거나, 내가 직접 찾을 권한을 주거나" 두 길을 한 문장에 놓는 구조입니다. `a quick` 이 붙어 부담 없는 작업이라는 뉘앙스를 더합니다. 금지된 행동(명령 실행)을 하기 전에 허락을 구하는 정석 문형입니다.
- 예문: Send me the exact error message, or let me take a quick look at the logs myself.
- 유사어: Either point me to X, or I can ~ (구어), Please advise whether ~ (격식, 이메일)

## "what this repo holds"
- 레지스터: conversational
- 출처: transcript:herdr pm_notes worktree [user]
- 맥락: 저장소·폴더·문서에 무엇이 들어 있는지 물을 때(구어)
- 한국어: 이 저장소에 무엇이 들어 있는지
- 설명: `hold` 는 "담고 있다". `contain` 보다 부드럽고 말에 가깝습니다. `what this repo is about`(주제)과 달리 `holds` 는 실제 내용물에 초점을 둡니다.
- 예문: Before we archive the old drive, can you check what each folder holds?
- 유사어: what's in ~ (가장 구어), what ~ contains (중립·문어)

## "This changes how you ask, not how often."
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt (자동 모드 안내문)
- 맥락: 새 규칙의 적용 범위를 오해 없게 좁힐 때(지침·운영 공지)
- 한국어: 이건 묻는 방식을 바꾸는 거지, 묻는 횟수를 바꾸는 게 아니다
- 설명: `how you ask` 와 `how often` 을 대비시켜 생략을 씁니다. 뒷부분은 `not how often (you ask)` 에서 반복되는 동사구가 빠졌습니다. 규칙을 하나 추가할 때 "그러니 덜 묻거나 더 물으라는 뜻은 아니다"라는 오해를 미리 막습니다.
- 예문: The new template changes how you report incidents, not how often.
- 유사어: The point is X, not Y (구어), This affects the format, not the frequency (문어, 명사로 풀어서)

## "end with that question in a paragraph of its own"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt (자동 모드 안내문)
- 맥락: 승인 요청을 본문에 묻히지 않게 따로 떼어 쓰라고 할 때(글쓰기 지침)
- 한국어: 그 질문으로 끝맺되 문단 하나를 따로 써라
- 설명: `of its own` 은 "자기만의, 독립된". `a paragraph of its own` 은 다른 내용과 섞이지 않은 단독 문단입니다. 원문은 이유를 `so they can see exactly what they would be approving` 으로 이어 붙였습니다. 가정법 `would` 가 "(승인한다면) 승인하게 될 것"을 가리킵니다.
- 예문: Put the decision you need from them in a paragraph of its own at the end of the email.
- 유사어: on its own line (한 줄짜리일 때), set it apart (구어, 눈에 띄게 떼어 놓다)

## "in plain words"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt (자동 모드 안내문)
- 맥락: 전문 용어나 링크 대신 누구나 알아듣는 말로 쓰라고 할 때(설명·지침)
- 한국어: 쉬운 말로, 꾸밈없이
- 설명: 원문은 "Name each action and its target in plain words, without links". `plain` 은 장식이나 전문어 없이 평이하다는 뜻입니다. 뒤의 `without links` 가 "링크 대신 말로 이름을 대라"를 덧붙입니다.
- 예문: Explain the outage to the sales team in plain words; they don't need the stack trace.
- 유사어: in plain English (가장 흔한 관용구), in layman's terms (비전문가 대상임을 강조)
- 반의어: in jargon (전문 용어로)

## "Never call it yourself: only a line that the user types starts it."
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt (스킬 설명 `ship-local`·`steward`)
- 맥락: 자동화 도구가 스스로 실행하면 안 되는 명령을 규정할 때(에이전트 지침·운영 문서)
- 한국어: 직접 호출하지 마라. 사용자가 입력한 한 줄만이 이걸 시작한다
- 설명: 앞은 금지 명령, 콜론 뒤는 그 이유가 되는 규칙입니다. `only` 를 주어 앞에 두어 "다른 어떤 경로도 아니고 이것만"을 강조합니다. 행위자를 사람(`the user`)이 아니라 `a line` 으로 잡아 트리거를 구체화했습니다.
- 예문: Don't deploy this from the scheduler: only a release tag pushed by a maintainer starts it.
- 유사어: must be user-initiated (문어), manual trigger only (운영 용어)
- 반의어: runs automatically (자동 실행)

## "Edits that look harmless can let changes merge unreviewed."
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt (스킬 설명 `claude-approvals`)
- 맥락: 사소해 보이는 설정 변경의 숨은 위험을 경고할 때(리뷰·보안 문서)
- 한국어: 무해해 보이는 수정이 변경을 리뷰 없이 병합되게 할 수 있다
- 설명: `let + 목적어 + 동사원형` 사역 구문입니다. `merge` 를 자동사로, `unreviewed` 를 상태를 덧붙이는 과거분사로 썼습니다("리뷰되지 않은 채 병합되다"). `look harmless` 의 `look` 이 "실제는 그렇지 않을 수 있다"는 대비를 깔아 줍니다.
- 예문: Settings that look harmless can let traffic bypass the firewall, so review them like code.
- 유사어: innocuous-looking changes (격식), seemingly minor edits (문어)

## "the costliest reviews"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt (스킬 설명 `code-review`)
- 맥락: 선택지 중 비용이 가장 큰 것을 짚어 신중하게 쓰라고 할 때(지침·견적)
- 한국어: 가장 비싼 리뷰
- 설명: 원문은 "they are the costliest reviews and start many reviewer subagents". `costly` 의 최상급입니다. `most expensive` 가 돈에 가깝다면 `costly` 는 시간·자원·대가 전반을 포괄합니다. 뒤에 이유(`start many ... subagents`)를 바로 붙여 "왜 비싼지"를 설명했습니다.
- 예문: Full regression runs are the costliest checks we have, so we only trigger them before a release.
- 유사어: the most expensive (돈 중심, 중립), the heaviest (구어, 무겁다)
- 반의어: the cheapest

## "a picture of a chart loses hover, data inspection and per-value comments"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt (스킬 설명 `dataviz`)
- 맥락: 정적 이미지가 원본 데이터 대비 무엇을 잃는지 설명할 때(기술 설계 설명)
- 한국어: 차트를 그림으로 만들면 호버, 데이터 확인, 값별 코멘트를 잃는다
- 설명: 무생물 주어(`a picture of a chart`)가 `lose` 의 주어가 됩니다. "그림으로 바꾸면 ~이 사라진다"를 영어는 사물이 무언가를 잃는 구조로 씁니다. `per-value` 는 `per-` 접두로 "값마다"를 압축한 복합 형용사입니다.
- 예문: A screenshot of the dashboard loses the live filters and drill-down, so share the link instead.
- 유사어: you lose ~ (구어, 사람 주어), ~ gets flattened (구어 비유, 납작해지다)

## "don't skip because it 'looks like a one-liner'"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt (스킬 설명 `claude-api`)
- 맥락: 일이 간단해 보인다고 절차를 건너뛰는 습관을 막을 때(지침·리뷰)
- 한국어: "한 줄짜리처럼 보인다"는 이유로 건너뛰지 마라
- 설명: `one-liner` 는 한 줄로 끝나는 코드나 짧은 농담을 가리킵니다. 인용부호로 감싸 "흔히 하는 핑계"라는 느낌을 줍니다. `looks like` 가 "보기엔 그렇지만 실제는 아닐 수 있다"를 담습니다.
- 예문: Write a test for it anyway; even fixes that look like one-liners break things.
- 유사어: just because it seems trivial (문어), it's never just a quick fix (구어)

## "tear the worktree down"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md`)
- 맥락: 임시로 만든 환경·리소스를 다 쓴 뒤 정리할 때(개발 운영)
- 한국어: 워크트리를 걷어내다(정리하다)
- 설명: `tear down` 은 세운 것을 허물다. 인프라·테스트 환경에서 `set up` 의 반대말로 자리 잡았습니다. 목적어가 명사면 `tear the worktree down` / `tear down the worktree` 둘 다 되고, 대명사면 `tear it down` 만 됩니다.
- 예문: The test fixture creates a temporary database and tears it down after each run.
- 유사어: clean up (가장 구어), dispose of (격식, 자원 해제)
- 반의어: set up / spin up

## "sweeps another session's half-finished edits into your commit"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md`)
- 맥락: 넓게 스테이징하면 의도하지 않은 변경까지 딸려 들어가는 위험을 말할 때(git 협업)
- 한국어: 다른 세션의 반쯤 된 수정을 내 커밋에 쓸어 담는다
- 설명: `sweep A into B` 는 빗자루로 쓸어 담듯 가리지 않고 한꺼번에 넣는다는 그림입니다. 주어는 `a broad stage` 로, 무생물이 행위를 합니다. `half-finished` 는 하이픈 복합 형용사로 "미완성"보다 생생합니다.
- 예문: Running `git add .` swept my debug prints into the release commit.
- 유사어: pull in (중립), drag in (구어, 원치 않게 끌려 들어옴)

## "as closely as what we know allows"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md`)
- 맥락: 정보가 허락하는 한도까지 최대한 맞추겠다고 할 때(설계 원칙·문서)
- 한국어: 우리가 아는 범위가 허락하는 만큼 가깝게
- 설명: 원문은 "A mock resembles the real thing as closely as what we know allows." `as ~ as` 비교의 뒤쪽에 명사절 주어(`what we know`)가 오고 `allows` 가 동사입니다. 노력의 상한을 "지식"으로 정해, 모르는 부분까지 책임지지는 않는다는 선을 긋습니다.
- 예문: We matched the production config as closely as our access allowed.
- 유사어: as far as we can tell (구어, 판단 한계), to the extent our knowledge permits (격식)

## "none of which apply to"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md`)
- 맥락: 조건 목록을 나열한 뒤 "현재는 하나도 해당 없다"로 결론 낼 때(설계 문서)
- 한국어: 그중 어느 것도 ~에 해당하지 않는다
- 설명: 원문은 "introduce it only if you need TTL, background refetch on focus, polling, or key-prefix invalidation — none of which apply to the current mock-data flows." `none of which` 는 앞의 목록 전체를 받는 관계대명사입니다. 문장을 끊지 않고 "도입 조건 → 현재 상태"를 한 호흡에 이어 줍니다.
- 예문: The library supports sharding, replication and offline sync, none of which we need yet.
- 유사어: and we need none of these (구어), neither of which (둘일 때)
- 반의어: all of which apply (모두 해당)
