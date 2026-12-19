# 2026-12-20 — 새 표현

오늘 배치는 prototypes 문서 2개와 대화 3개입니다. 문서 하나는 한국어 운영 기록이고, 다른 하나인 Codex 리뷰 요청문은 전에 다뤄서 지나친 문장 하나만 건졌습니다. 대화 쪽은 대부분 하네스 안내문이라 버렸고, 남은 영어는 세 군데입니다. worktree 정리 보고, 논문 수치 검증을 맡기는 프롬프트, 그리고 Dexter 모델 조사 보고. 13개를 담았습니다(`Closed loop, not one-shot.` 은 12-16 에 이미 담아서 뺐습니다). "확인한 것만 말한다"는 태도가 드러나는 표현이 많습니다.

## "there were none to remove"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt f60442bc [assistant] worktree 정리 보고
- 맥락: 시킨 일을 하려고 봤더니 대상이 아예 없었다고 보고할 때(작업 보고, 중립)
- 한국어: 지울 게 하나도 없었습니다
- 설명: `none` 뒤의 `to remove` 가 "지울 만한"으로 `none` 을 꾸밉니다. `there was nothing to remove` 와 뜻은 같지만 `none` 은 앞에 나온 복수 명사(worktrees)를 받는 말이라 동사가 `were` 입니다. "안 했다"가 아니라 "할 대상이 없었다"로 읽히게 하는 문장입니다.
- 예문: I checked for stale lock files before restarting, but there were none to remove.
- 유사어: there was nothing to remove (대상을 특정하지 않을 때), no worktrees needed removing (명사를 다시 말함, 조금 더 격식)

## "It was not a git checkout any more, only 268K of Nuxt caches"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt f60442bc [assistant] worktree 정리 보고
- 맥락: 이름은 그대로인데 내용물이 달라진 것을 설명하고, 남은 것이 별것 아니라고 덧붙일 때(작업 보고)
- 한국어: 더는 git 체크아웃이 아니었고, 268K 짜리 Nuxt 캐시만 남아 있었습니다
- 설명: `not A any more, only B` 는 "이제 A 는 아니고 B 뿐"이라는 틀입니다. 쉼표 뒤에 동사를 되풀이하지 않고 `only + 명사구` 만 붙여서 남은 것이 하찮다는 느낌을 줍니다. `268K of Nuxt caches` 처럼 크기 뒤에 `of` 로 내용물을 잇는 것도 익혀 둘 만합니다. `any more` 두 단어는 영국식, 미국식은 `anymore` 를 더 씁니다.
- 예문: The staging server is not a real environment any more, only a box that runs two cron jobs.
- 유사어: no longer a git checkout, just 268K of caches (`no longer` 가 조금 더 문어), all that was left was 268K of caches (남은 것을 주어로 세움)

## "so nothing was lost with that folder"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt f60442bc [assistant] worktree 정리 보고
- 맥락: 무언가를 지웠다고 알린 직후, 그래서 잃은 것은 없다고 안심시킬 때(작업 보고·메일)
- 한국어: 그래서 그 폴더와 함께 사라진 것은 없습니다
- 설명: 앞 절에서 근거(`it is on main`)를 대고 `so` 로 결론을 잇습니다. `lost with that folder` 의 `with` 는 "~와 함께 딸려서"입니다. 수동태 `nothing was lost` 는 누가 지웠는지보다 결과에 눈이 가게 합니다. 삭제 보고에는 이 한 줄이 꼭 따라붙어야 읽는 사람이 되묻지 않습니다.
- 예문: The report had already been exported to PDF, so nothing was lost with the old database.
- 유사어: so deleting it cost us nothing (구어, 능동), so the folder held nothing we need (폴더를 주어로)
- 반의어: so that work went with it (같이 날아갔다)

## "since neither is a worktree"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt f60442bc [assistant] worktree 정리 보고
- 맥락: 두 가지를 일부러 손대지 않았다고 밝히고 이유를 한 번에 댈 때(작업 보고, 중립~격식)
- 한국어: 둘 다 worktree 가 아니어서
- 설명: 원문은 `I left A and B alone, since neither is a worktree.` 입니다. `neither` 는 "둘 중 어느 쪽도 ~아니다"이고 단수 취급이라 `is` 가 옵니다. 셋 이상이면 `none of them` 을 씁니다. 이유를 대는 `since` 는 `because` 보다 가볍고, 듣는 사람도 수긍할 만한 이유에 어울립니다. `leave ~ alone` 은 "건드리지 않고 두다"입니다.
- 예문: I skipped the two config files, since neither is read at startup.
- 유사어: because neither one is a worktree (이유를 더 세게), as neither is a worktree (문어·영국식)
- 반의어: since both are worktrees (둘 다 해당)

## "Be strict: do not guess."
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae subagent af0433ee [agent-prompt] 논문 수치 검증 요청
- 맥락: 검증·대조 작업을 맡기면서 추측으로 빈칸을 메우지 말라고 못박을 때(작업 지시문)
- 한국어: 엄격하게 보세요. 추측하지 마세요.
- 설명: 콜론이 "엄격하다는 게 무슨 뜻이냐면"을 대신합니다. 앞은 태도, 뒤는 그 태도의 구체 행동입니다. `Don't` 대신 `do not` 으로 풀어 쓰면 글에서 무게가 실립니다. `strict` 는 기준을 느슨하게 적용하지 않는다는 뜻이라 사람에게 쓰면 "깐깐하게 봐 달라"가 됩니다.
- 예문: Be strict: do not mark a test as passing unless you saw it pass.
- 유사어: Don't fill gaps with guesses (구어, 풀어 씀), Err on the side of "not found" (모르면 없다고 하라, 격식), No guessing (메모체)
- 반의어: Use your best judgment (알아서 판단하라)

## "Report only what the pages state"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae subagent ac84e9ae [agent-prompt] Dexter 조사 요청
- 맥락: 조사를 맡기면서 출처에 적힌 사실만 가져오라고 범위를 그을 때(작업 지시문·리서치 요청)
- 한국어: 페이지에 적힌 것만 보고하세요
- 설명: `only` 가 `what the pages state` 앞에 놓여 범위를 좁힙니다. `state` 는 `say` 의 격식형으로, 문서가 무언가를 명시한다는 뜻입니다. 원문은 바로 뒤에 `(say "not stated" otherwise)` 를 붙여 없을 때의 답까지 정해 줍니다. 범위와 빈칸 처리를 한 문장에 넣는 꼴입니다.
- 예문: Report only what the logs show, and say "no evidence" where they are silent.
- 유사어: Stick to what the pages say (구어), Limit your report to what the sources state (격식), No inferences beyond the text (메모체)

## "Reply with a compact list keyed 1a..3d."
- 레지스터: technical, professional
- 출처: transcript:pm-notes c3e7edae subagent af0433ee [agent-prompt] 논문 수치 검증 요청
- 맥락: 답의 꼴을 지정해서 질문 번호와 답을 바로 맞춰 볼 수 있게 할 때(작업 지시문)
- 한국어: 1a부터 3d까지 번호를 단 짧은 목록으로 답해 주세요
- 설명: `keyed` 는 "~를 키로 삼은"입니다. `keyed by ID` 처럼 `by` 를 넣는 것이 보통이고 여기서는 지시문이라 줄였습니다. `Reply with + 명사` 는 답의 형식을 지정하는 틀입니다(`Reply with yes or no`). `compact` 는 짧다는 뜻에 "군말 없이 촘촘하다"가 더해집니다.
- 예문: Reply with a short table keyed by ticket number.
- 유사어: Answer in a short list labelled 1a to 3d (평이), Return a list indexed by claim ID (더 기술적)

## "Does bundle-level atomic swap (…) beat per-file no-clobber `put`?"
- 레지스터: technical, conversational
- 출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/codex-r1-prompt.md
- 맥락: 두 설계안 중 어느 쪽이 나은지 리뷰어에게 물을 때(리뷰 요청·설계 토론, 구어에 가까움)
- 한국어: 묶음 단위로 한 번에 바꿔치기하는 쪽이 파일마다 덮어쓰기 없이 올리는 쪽보다 낫습니까?
- 설명: `Does A beat B?` 는 "A 가 B 를 이기느냐"로 우열을 묻는 가장 짧은 질문입니다. 격식 문서라면 `Is A preferable to B?` 를 씁니다. `atomic swap` 은 중간 상태가 보이지 않게 통째로 바꾸는 것이고, `no-clobber` 는 기존 파일을 덮어쓰지 않는다는 뜻입니다(`clobber` = 덮어써서 망가뜨리다).
- 예문: Does a single nightly rebuild beat patching the index after every write?
- 유사어: Is A better than B? (평이), Is A preferable to B? (격식), Does A win over B? (구어)
- 반의어: Does A lose out to B? (A 가 밀리느냐)

## "Frames are about 200 ms apart"
- 레지스터: technical
- 출처: transcript:pm-notes c3e7edae subagent ac84e9ae [assistant] Dexter 조사 보고
- 맥락: 연속된 것들 사이의 시간·거리 간격을 말할 때(기술 설명, 중립)
- 한국어: 프레임 간격은 약 200 ms 입니다
- 설명: `수치 + apart` 는 "서로 그만큼 떨어져 있다"입니다. `interval` 같은 명사를 세우지 않아도 되어 짧습니다. 같은 보고에 `4 mouse states, 33 ms apart` 처럼 명사 뒤에 붙여 꾸미는 꼴도 나옵니다. 공간에도 똑같이 씁니다(`two metres apart`).
- 예문: The two deploys were only ten minutes apart, so the logs overlap.
- 유사어: at about 200 ms intervals (명사형, 격식), every 200 ms or so (구어, 주기로 말함), spaced about 200 ms apart (`spaced` 를 넣어 더 분명히)

## "It handles up to three steps but works best on single-task instructions."
- 레지스터: professional, technical
- 출처: transcript:pm-notes c3e7edae subagent ac84e9ae [assistant] Dexter 조사 보고
- 맥락: 되는 범위와 잘되는 범위를 한 문장에 나눠 말할 때(제품 평가·기술 요약)
- 한국어: 세 단계까지는 처리하지만 한 가지 일만 시킬 때 가장 잘 됩니다
- 설명: `handles up to N` 은 한계선, `works best on` 은 권장 범위입니다. `but` 하나로 "되긴 된다"와 "권하는 건 여기까지"를 갈라 줍니다. `handle` 은 "감당하다·처리하다"이고, `works best on/with/when` 은 도구의 적정 조건을 말하는 정해진 틀입니다.
- 예문: The parser handles files up to 2 GB but works best on files under 100 MB.
- 유사어: It can do up to three steps, though it's at its best with one (구어), It supports up to three steps; single-step instructions are most reliable (문어, 세미콜론으로 가름)
- 반의어: It struggles with anything beyond one step (한 단계만 넘어도 힘들어한다)

## "Dexter was never reported standalone"
- 레지스터: professional, technical
- 출처: transcript:pm-notes c3e7edae subagent ac84e9ae [assistant] Dexter 조사 보고
- 맥락: 벤치마크 수치가 다른 것과 묶인 결과뿐이고 단독 수치는 없다고 짚을 때(조사 보고, 격식)
- 한국어: Dexter 단독 성적은 한 번도 보고되지 않았습니다
- 설명: `standalone` 이 여기서는 부사처럼 "단독으로"입니다(`on its own` 과 같은 자리). `never` 는 `not` 보다 세서 "어느 표에도 없다"는 뜻이 됩니다. 이어지는 `and no standalone time per task is given` 에서는 같은 말을 형용사로 다시 씁니다. 수치를 읽을 때 무엇과 묶인 값인지 가르는 말이라 리뷰에서 자주 필요합니다.
- 예문: The cache layer was never benchmarked standalone, only together with the new index.
- 유사어: on its own (평이), in isolation (격식, 실험·분석 글), by itself (구어)
- 반의어: only as part of the full system (전체의 일부로만), in combination with a planner (묶어서)

## "Drag is described as supported, with no separate numbers."
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae subagent ac84e9ae [assistant] Dexter 조사 보고
- 맥락: 출처가 "된다"고만 하고 근거 수치는 안 줬다는 것을 거리를 두고 전할 때(조사 보고·리뷰, 격식)
- 한국어: 드래그는 지원한다고 적혀 있을 뿐, 따로 낸 수치는 없습니다
- 설명: `is supported` 라고 쓰면 내가 보증하는 말이 됩니다. `is described as supported` 는 "그쪽 설명으로는 그렇다"로 한 발 물러섭니다. 쉼표 뒤 `with no + 명사` 는 빠진 것을 덧붙이는 꼬리입니다. 주장과 증거를 갈라 적는 보고 문장의 본보기입니다.
- 예문: The feature is described as stable, with no test results to back that up.
- 유사어: The blog says drag works but gives no numbers for it (구어, 능동), Drag support is claimed but not quantified (더 짧고 격식)
- 반의어: Drag is supported, and the results table confirms it (근거까지 확인됨)

## "per the model card"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae subagent ac84e9ae [assistant] Dexter 조사 보고
- 맥락: 사실 하나의 출처를 문장 끝이나 괄호에 짧게 붙일 때(보고·문서, 격식)
- 한국어: 모델 카드에 따르면
- 설명: `per` 는 `according to` 를 한 단어로 줄인 것입니다. 원문은 `Released 2026-12-10 per the model card.` 와 `(gesture types per the model card)` 로 씁니다. 출처가 여럿이라 서로 조금씩 다를 때 문장마다 어느 쪽 말인지 달아 두는 용도입니다. 메일의 `per our conversation`, `as per your request` 도 같은 뿌리입니다.
- 예문: The limit is 50 requests per minute, per the API docs.
- 유사어: according to the model card (평이, 길지만 가장 무난), as stated in the model card (격식), the model card says … (구어, 주어로 세움)
