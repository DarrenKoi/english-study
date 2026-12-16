# 2026-12-17 — 새 표현

오늘 배치는 skewnono_v3_nuxt 문서 4개와 대화 2개(장비 명부 Redis 키 변경, Bento 장표 로고)입니다. 문서와 대화 본문이 한국어라 영어는 대화에 함께 실린 프로젝트 규칙(`CLAUDE.md`), 메모리 목록, 작업 기록에서 골랐습니다. 짧게 줄여 쓴 메모가 많아 원인 짚기, 확인 못 한 것 밝히기, 끝난 논의 닫기에 쓸 말이 모였습니다. herdr, ponytail, MCP 지침의 표현은 대부분 이미 노트에 있어 건너뛰었습니다.

## "the larger half"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (테스트 실행 안내)
- 맥락: 둘로 나뉜 것 중 빠진 쪽이 오히려 더 크다고 짚을 때(설명, 리뷰)
- 한국어: 둘 중 더 큰 쪽
- 설명: 원문은 `tests/` 만 돌리면 나머지 테스트를 조용히 건너뛰는데 그쪽이 `the larger half and the part that guards the mock→office swap` 이라는 경고입니다. `half` 는 원래 똑같은 절반이지만 일상 영어에서는 "둘로 나눈 한쪽"이라 `larger` 를 붙여도 자연스럽습니다. 둘을 비교하므로 `largest` 가 아니라 `larger` 입니다.
- 예문: Fixing the bug took an hour; writing the migration was the larger half of the work.
- 유사어: the bulk of (대부분, 비율이 더 큼), the lion's share of (관용구, 가장 큰 몫)
- 반의어: the smaller half (작은 쪽), a small fraction of (아주 일부)

## "not worth it there"
- 레지스터: conversational
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (Git Workflow)
- 맥락: 규칙은 인정하되 이 경우에는 들이는 품이 아깝다고 예외를 둘 때(팀 규칙, 구어)
- 한국어: 그 경우에는 그럴 만한 값어치가 없다
- 설명: 원문은 `Single-file edits stay in the main tree; the worktree setup is not worth it there.` 입니다. 끝의 `there` 는 장소가 아니라 앞 문장의 상황(파일 하나만 고칠 때)을 받습니다. 이 한 단어 덕분에 "늘 쓸모없다"가 아니라 "거기서는 아깝다"로 범위가 좁아집니다.
- 예문: We write a design doc for every new service, but for a one-line config change it's not worth it there.
- 유사어: overkill for that (과하다, 구어), not justified in that case (격식)
- 반의어: well worth the effort (충분히 들일 만한)

## "settled, don't re-raise"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (저장소를 공개로 두는 결정)
- 맥락: 이미 결론 난 문제를 다시 꺼내지 말라고 적어 둘 때(회의록, 인수인계 메모)
- 한국어: 결론 난 사안이니 다시 꺼내지 말 것
- 설명: `re-raise` 는 `raise an issue`(문제를 제기하다)에 `re-` 를 붙인 말입니다. 메모라서 `This is` 를 뺐습니다. 사람에게 직접 말하면 꽤 딱딱하게 들리니 `I think we've settled this one` 정도로 풀어 쓰세요. 프로그래밍에서는 예외를 다시 던진다는 뜻으로도 씁니다.
- 예문: The naming question is settled, so please don't re-raise it in the review.
- 유사어: case closed (구어, 단호함), not up for discussion (더 강함), let's not reopen this (부드러움)
- 반의어: still up for debate (아직 논의 중인)

## "the only clue is ..."
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (NUL 바이트가 섞인 소스 파일)
- 맥락: 에러가 뜨지 않는 문제에서 알아챌 실마리가 하나뿐일 때(장애 기록, 디버깅 대화)
- 한국어: 단서라고는 ...뿐이다
- 설명: 원문은 `git stops diffing it; only clue is Bin in --stat` 로 관사를 뺀 메모체입니다. 문장으로 쓸 때는 `the only clue is` 로 관사를 살립니다. "무엇의 단서"는 `clue to`, "무엇에 관한 단서"는 `clue about` 입니다.
- 예문: The job exits cleanly, and the only clue is a missing line in the log.
- 유사어: the only giveaway is (숨긴 것이 드러나는 느낌, 구어), the sole indication is (격식)
- 반의어: there are telltale signs everywhere (티가 곳곳에 나는)

## "the only fix is not making the request"
- 레지스터: technical, conversational
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (브라우저 콘솔의 네트워크 에러)
- 맥락: 증상을 숨길 방법이 없으니 원인 행동을 하지 말아야 한다고 말할 때(기술 논의)
- 한국어: 해결책은 애초에 요청을 보내지 않는 것뿐이다
- 설명: 원문은 `only fix is not making the request` 입니다. `is` 뒤의 `not making` 은 부정 진행형이 아니라 동명사의 부정, 즉 "보내지 않는 것"입니다. 동명사를 부정할 때 `not` 은 항상 `-ing` 바로 앞에 옵니다. `not to make the request` 로 바꿔도 됩니다.
- 예문: You can't hide that warning, so the only fix is not loading the script on that page.
- 유사어: the only way around it is to (우회로를 말할 때), there is no workaround short of (격식, "~하지 않는 한 방법이 없다")
- 반의어: there's an easy workaround (쉬운 우회로가 있는)

## "so nothing looked broken"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (로그 환경 설정이 틀렸던 일)
- 맥락: 잘못돼 있었지만 겉으로는 멀쩡해 보여 늦게 알았다고 설명할 때(장애 회고)
- 한국어: 그래서 고장 난 것처럼 보이는 데가 없었다
- 설명: 원문은 `writer and /admin-logs shared the wrong alias, so nothing looked broken.` 쓰는 쪽과 읽는 쪽이 같은 값으로 틀려서 서로 맞아떨어진 경우입니다. `nothing was broken` 이면 실제로 멀쩡했다는 말이 됩니다. `looked` 가 겉모습과 사실을 갈라놓습니다.
- 예문: Both services used the same wrong time zone, so nothing looked broken until the audit.
- 유사어: everything appeared normal (격식), it all seemed fine (구어)
- 반의어: it was visibly broken (누가 봐도 고장 난)

## "check X before blaming Y"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (오래된 office.py 로 부팅이 실패한 일)
- 맥락: 남의 탓이나 큰 원인을 의심하기 전에 먼저 볼 것을 일러 줄 때(디버깅 조언)
- 한국어: Y 탓을 하기 전에 X 부터 확인하라
- 설명: 원문은 `check adapter freshness before blaming the data` 입니다. `blame` 은 사람뿐 아니라 데이터, 네트워크, 컴파일러에도 씁니다. 전치사는 두 갈래로 `blame the data for the error` 와 `blame the error on the data` 가 같은 뜻입니다.
- 예문: Check your own config before blaming the network.
- 유사어: rule out X first (격식 조금 위, 소거법), don't jump to conclusions (일반적인 충고)
- 반의어: jump straight to blaming (다짜고짜 탓하는)

## "Empty search is not absence"
- 레지스터: technical, professional
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (검색 결과가 비었을 때의 주의)
- 맥락: 검색에 안 나왔다고 없다고 결론 내리지 말라고 할 때(조사 보고, 리뷰)
- 한국어: 검색 결과가 비었다고 없는 것은 아니다
- 설명: 널리 쓰이는 격언 `Absence of evidence is not evidence of absence` 를 짧게 줄인 꼴입니다. 제목이라 관사를 뺐고 문장으로 쓰면 `An empty search result is not proof of absence` 가 됩니다. `absence` 는 존재하지 않는 상태를 가리키는 격식 있는 명사.
- 예문: An empty search is not absence, so I checked the folder by hand before calling the file missing.
- 유사어: absence of evidence is not evidence of absence (격언), no results doesn't mean it isn't there (구어)

## "run a control case"
- 레지스터: technical, professional
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (검색 결과가 비었을 때의 주의)
- 맥락: 방법 자체가 제대로 작동하는지 답을 아는 사례로 먼저 확인할 때(실험, 디버깅)
- 한국어: 대조 사례를 하나 돌려 보다
- 설명: 실험의 `control group`(대조군)에서 온 말입니다. 검색이 비었을 때 반드시 있는 단어로 한 번 더 검색해 보면 검색 명령이 틀렸는지 정말 없는지 갈립니다. 여기서 `control` 은 "조종"이 아니라 "비교 기준"이고 동사는 `run` 을 씁니다.
- 예문: Before trusting the zero result, run a control case with a word you know is in the file.
- 유사어: do a sanity check (구어, 범위가 넓음), test against a known case (풀어 쓴 말)

## "reads wrong"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt [MEMORY.md] (fleet 을 "함대"로 옮기지 말라는 메모)
- 맥락: 문법은 맞는데 읽으면 어색한 글을 지적할 때(번역, 문장 교정)
- 한국어: 읽어 보면 어색하다
- 설명: 원문은 `"fleet" translated literally reads wrong.` 입니다. 사람이 아니라 글이 주어인데도 능동형 `reads` 를 쓰고 "~하게 읽힌다"는 뜻이 됩니다. `reads well`, `reads like a manual` 도 같은 틀입니다. `translated literally` 는 "직역하면"이라는 분사구로 `fleet` 을 꾸밉니다.
- 예문: The sentence is grammatical, but it reads wrong to a native speaker.
- 유사어: sounds off (구어, 소리 내어 읽은 느낌), reads awkwardly (조금 더 점잖음)
- 반의어: reads naturally (자연스럽게 읽히는)

## "hint at more than it says"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt [prompt hook] (사용자의 속상한 메시지를 대하는 법)
- 맥락: 말에 드러난 것보다 더 깊은 사정이 있어 보일 때(대화, 글 해석)
- 한국어: 말한 것보다 더 많은 것을 내비치다
- 설명: 원문은 `it may hint at more than it says` 로 주어는 메시지입니다. `hint at` 은 대놓고 말하지 않고 넌지시 비친다는 뜻이고 전치사는 `at` 입니다. `hint to` 는 뒤에 듣는 사람이 올 때 씁니다. `may` 를 넣어 넘겨짚는 느낌을 줄였습니다.
- 예문: Her short reply hinted at more than it said, so I called her that evening.
- 유사어: suggest (중립, 격식), imply (논리적으로 함축), read between the lines (읽는 쪽이 주어)
- 반의어: spell it out (낱낱이 말하다)

## "stay out of git"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (office.py 를 커밋하지 않는 이유)
- 맥락: 비밀이나 사내 정보가 저장소에 들어가면 안 된다고 할 때(개발 규칙)
- 한국어: git 에 올라가지 않고 밖에 남다
- 설명: 원문은 `the copy may carry 사내 schema details that stay out of git` 입니다. `stay out of` 는 "~에 들어가지 않고 있다"로 사물에도 사람에도 씁니다. 사람에게 쓰면 `Stay out of it`(끼어들지 마)처럼 참견 말라는 말이 됩니다. 일부러 막는다는 느낌을 주려면 `keep ... out of git`.
- 예문: API keys live in a local file and stay out of git.
- 유사어: be kept out of (막는 주체가 있음), never get committed (git 에 한정한 말)
- 반의어: end up in the repo (어쩌다 저장소에 들어가는)

## "only if a real need appears"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (Pinia 를 쓰지 않는 이유)
- 맥락: 지금은 안 하지만 문을 완전히 닫지는 않을 때(설계 문서, 도구 선택)
- 한국어: 실제로 필요해질 때만
- 설명: 원문은 `Revisit Pinia only if a real need appears` 이고 뒤에 어떤 경우가 해당하는지 예를 답니다. `only if` 는 조건을 좁히고 `real` 은 "있으면 좋겠다" 수준을 걸러 냅니다. 조건절이라 미래의 일이어도 `will appear` 가 아니라 현재형입니다.
- 예문: Let's keep a single database for now and split it only if a real need appears.
- 유사어: if the need arises (격식, 굳은 표현), when we actually need it (구어)
- 반의어: just in case (혹시 모르니 미리)

## "not self-evident from X"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (커밋 메시지 규칙)
- 맥락: 제목이나 코드만 봐서는 알기 어려우니 설명을 붙이라고 할 때(문서 규칙, 리뷰)
- 한국어: X 만 봐서는 자명하지 않은
- 설명: 원문은 `when the change is not self-evident from the subject` 입니다. `self-evident` 는 따로 증명하지 않아도 분명하다는 격식 있는 말로 미국 독립선언문의 `We hold these truths to be self-evident` 로 유명합니다. `from` 뒤에는 판단의 근거가 옵니다.
- 예문: Add a comment when the reason is not self-evident from the code.
- 유사어: not obvious from (평이함), unclear from (모호하다는 쪽에 무게)
- 반의어: speaks for itself (설명이 필요 없는)

## "provably outdated"
- 레지스터: technical, professional
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (부팅 로그가 오래된 사본을 알려 주는 기능)
- 맥락: 의심이 아니라 증명되는 것만 골라 말할 때(도구 설명, 기술 문서)
- 한국어: 오래됐다는 것이 증명되는
- 설명: 원문은 `names any provably outdated copy` 입니다. `provably` 는 "증명 가능하게"라는 부사로 뒤의 형용사를 꾸밉니다. 확실히 낡은 사본만 알리고 애매한 것은 넘어간다는 뜻이 이 한 단어에 들어 있습니다. 문장의 `name` 은 "이름을 대다, 콕 집어 말하다"라는 동사.
- 예문: The linter flags only provably unused imports, so it misses a few.
- 유사어: demonstrably (격식, 눈에 보이는 증거), clearly (평이함, 주관이 섞임)
- 반의어: arguably (보기에 따라서는), possibly (어쩌면)

## "genuinely unknown"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] (mock 데이터 작성 원칙)
- 맥락: 찾아보지 않은 것이 아니라 정말로 알 길이 없다고 구분할 때(기술 문서, 보고)
- 한국어: 정말로 알 수 없는
- 설명: 원문은 `Where the real value is genuinely unknown, fabricate a plausible one and mark it OFFICE-VERIFY` 입니다. `genuinely` 는 `really` 보다 차분하고 "게을러서 모르는 것"을 배제합니다. `Where` 는 장소가 아니라 "~인 경우에는"이라는 조건으로 문서에서 자주 만납니다.
- 예문: Where the cause is genuinely unknown, say so instead of guessing.
- 유사어: truly unknown (조금 더 강함), an open question (명사형, 아직 답이 없는)
- 반의어: well documented (기록이 잘 남은)

## "needs a recheck after X"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [.remember recent.md] (2026-12-13 작업 기록)
- 맥락: 지금 결과를 확정하지 않고 어떤 시점 뒤에 다시 볼 일로 남길 때(작업 기록, 인수인계)
- 한국어: X 뒤에 다시 확인해야 한다
- 설명: 원문은 `is from the Office env, not prod, so it needs a recheck after prod redeploy` 입니다. 결과가 어디서 나왔는지 먼저 밝히고 그래서 다시 봐야 한다고 잇습니다. `recheck` 는 명사와 동사로 다 쓰고 명사일 때는 `a recheck` 처럼 관사가 붙습니다.
- 예문: That number came from staging, so it needs a recheck after the release.
- 유사어: should be re-verified (격식, 수동), worth another look (구어, 덜 급함)
- 반의어: confirmed in production (운영 환경에서 확인이 끝난)
