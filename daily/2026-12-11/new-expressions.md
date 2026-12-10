# 2026-12-11 — 새 표현

오늘 배치는 skewnono 문서 세 개(전부 한국어)와 대화 세 개입니다. 직접 오간 말은 스큐보아 비교 세트 조회 수정 요청과 확인표 회신이고 거의 한국어라 코칭 카드가 많습니다. 영어는 대화에 실려 온 안내문(Google Drive·context7 연결 지침), UpNote 도움말을 읽어 오라는 하위 에이전트 프롬프트, 프로젝트 메모 색인에서 골랐습니다. herdr·browser-verify·ponytail 안내문은 이미 수집한 문구라 뺐습니다.

## "Drive will refuse the change"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 Google Drive)
- 맥락: 시스템이 요청을 받아 주지 않을 거라고 미리 알릴 때(문서·운영 안내)
- 한국어: Drive 가 그 변경을 받아 주지 않는다
- 설명: 사람이 아닌 시스템을 주어로 `refuse` 를 쓰면 "오류가 난다"보다 원인이 또렷합니다. 권한이 없어 거절당한다는 뜻이 동사 하나에 담깁니다. 원문은 `Skip each file where the value is false, because Drive will refuse the change, and do the rest.` 로, 건너뛸 것과 계속할 것을 한 문장에 묶었습니다.
- 예문: Skip any branch that is protected, because the server will refuse the push.
- 유사어: reject the change (API·검증 문맥에서 가장 흔함), turn down the request (사람끼리, 회화), block the change (정책이 막는다는 느낌)
- 반의어: accept the change, let the change through

## "what you get can look complete"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 Google Drive)
- 맥락: 잘린 결과가 멀쩡해 보여 속기 쉽다고 경고할 때(문서·구어 모두)
- 한국어: 받은 결과가 다 온 것처럼 보일 수 있다
- 설명: `what you get` 이 통째로 주어입니다. `the result` 라고 하지 않고 관계절로 풀어 말투가 가벼워졌습니다. `can look + 형용사` 는 "그렇게 보일 때가 있다"이고, 실제로는 아니라는 말이 뒤따른다는 신호입니다.
- 예문: The export stops at 10,000 rows, and what you get can look complete.
- 유사어: the output may appear complete (문어·격식), it can pass for the whole thing (구어, "~로 통한다"), it looks fine at a glance (가볍게)
- 반의어: is visibly truncated, is clearly cut off

## "If it stops at page 80, there's probably more."
- 레지스터: conversational
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 Google Drive)
- 맥락: 경계값에서 딱 끊긴 결과를 보면 더 있다고 의심하라고 일러 줄 때(구어·실무 팁)
- 한국어: 80쪽에서 끝났으면 뒤가 더 있을 가능성이 높다
- 설명: 조건절과 주절이 모두 짧은 현재형입니다. `there's probably more` 는 무엇이 더 있는지 명사를 붙이지 않고 닫아서 말하듯 들립니다. 상한과 똑같은 숫자가 나오면 잘린 것이라는 경험칙을 한 줄로 옮긴 문장입니다.
- 예문: If the query returns exactly 500 rows, there's probably more.
- 유사어: the rest was likely cut off (원인을 밝힘), you're probably not seeing everything (상대에게 직접), the result is likely truncated (문어)

## "Don't bring this up for other deletions."
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 Google Drive)
- 맥락: 어떤 안내를 해당 경우에만 꺼내고 나머지에서는 말하지 말라고 범위를 좁힐 때
- 한국어: 다른 삭제 건에서는 이 얘기를 꺼내지 마라
- 설명: `bring up` 은 화제를 꺼내다입니다. 대명사 목적어는 `bring this up` 처럼 가운데에 넣습니다. `for other deletions` 의 `for` 는 "그 경우에는"으로 읽습니다.
- 예문: Don't bring this up in the client meeting; we haven't decided yet.
- 유사어: mention (중립, 가장 무난), raise (회의·격식, "안건으로 올리다"), flag (주의가 필요하다고 표시)
- 반의어: leave it out, let it go

## "to keep someone out"
- 레지스터: conversational
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 Google Drive)
- 맥락: 누군가의 접근을 막으려는 목적을 말할 때(구어)
- 한국어: 누군가 못 들어오게 하려고
- 설명: 원문은 `If the person trashes a file to keep someone out` 입니다. `keep + 사람 + out` 은 물리적 출입에도, 파일 접근에도 씁니다. `revoke access` 같은 딱딱한 말 없이 의도를 전합니다.
- 예문: We changed the door code to keep former tenants out.
- 유사어: lock someone out (완전히 차단, 비밀번호·계정), revoke someone's access (격식·IT), shut someone out (감정이 실림)
- 반의어: let someone in, give someone access

## "even when you are confident"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 context7)
- 맥락: 예외를 인정하지 않는 규칙을 적을 때, 가장 흔한 핑계를 미리 막는 양보절(문서)
- 한국어: 확신이 들 때조차도
- 설명: 원문은 `This applies EVEN for short or simple questions, EVEN for popular libraries, and EVEN when you are confident.` 입니다. `even` 을 세 번 되풀이하며 빠져나갈 구멍을 하나씩 막습니다. 앞의 둘은 `for + 명사`, 마지막만 `when + 절` 이라 리듬이 끝에서 길어집니다.
- 예문: Run the tests before you push, even when you are confident the change is trivial.
- 유사어: no matter how sure you are (구어, 더 강함), however certain you feel (문어), regardless of your confidence (격식·건조)

## "Your training data can be out of date."
- 레지스터: technical, conversational
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 context7)
- 맥락: 알고 있는 정보가 낡았을 수 있다고 근거를 댈 때
- 한국어: 네가 학습한 자료는 낡았을 수 있다
- 설명: `out of date` 는 서술어 자리에서 띄어 쓰고, 명사 앞에서는 `out-of-date docs` 처럼 하이픈으로 잇습니다. `can be` 는 "늘 그런 것은 아니지만 그럴 때가 있다"입니다. `may be` 보다 일반적인 가능성을 말합니다.
- 예문: Check the release notes first, because the wiki page can be out of date.
- 유사어: outdated (한 단어, 문어에 흔함), stale (개발자 말투, 캐시·데이터), behind (구어, "뒤처진")
- 반의어: up to date, current

## "Agents often skip them"
- 레지스터: technical, conversational
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 context7)
- 맥락: 자주 빠뜨리는 항목을 나열하기 직전에 주의를 끌 때(체크리스트 머리말)
- 한국어: 에이전트가 자주 건너뛰는 것들이다
- 설명: 원문은 `Always call for these cases. Agents often skip them:` 입니다. 명령문 하나와 이유 한 줄을 짧게 끊어 놓고 목록으로 넘어갑니다. `skip` 은 일부러든 무심코든 건너뛰는 것을 가리킵니다.
- 예문: Always update the changelog. New contributors often skip it.
- 유사어: overlook (못 보고 지나침, 격식), miss (구어), leave out (빼먹다)

## "say "not stated" rather than guessing"
- 레지스터: professional
- 출처: transcript:pm-notes-my-task 2fb60678 (하위 에이전트 프롬프트)
- 맥락: 조사를 맡기면서 모르는 건 모른다고 적으라고 못 박을 때(업무 지시)
- 한국어: 짐작하지 말고 "명시 없음"이라고 적어라
- 설명: `A rather than B` 에서 A 가 동사원형(`say`)이어도 B 는 동명사(`guessing`)로 흔히 씁니다. 따옴표로 답의 글자까지 정해 준 점이 요령입니다. 받는 쪽이 빈칸을 추측으로 메우지 못합니다.
- 예문: If the contract doesn't cover a case, write "not covered" rather than guessing.
- 유사어: don't guess; say "not stated" (두 문장으로 끊어 더 단호), instead of guessing (같은 뜻, 조금 가벼움), leave it blank if you're unsure (회화)
- 반의어: make an educated guess, fill in the gaps

## "If the page fails to load"
- 레지스터: technical
- 출처: transcript:pm-notes-my-task 2fb60678 (하위 에이전트 프롬프트)
- 맥락: 실패할 때의 대안 경로를 미리 일러 줄 때(지시문·문서)
- 한국어: 페이지가 안 열리면
- 설명: `fail to + 동사` 는 "하려 했으나 못 하다"입니다. `doesn't load` 보다 실패라는 사건으로 다룹니다. 원문은 바로 뒤에 `try ... and fetch that` 으로 다음 수를 붙였습니다.
- 예문: If the build fails to start, check that the port is free and try again.
- 유사어: doesn't load (회화), won't open (구어, 고집스럽게 안 됨), times out (원인이 시간 초과일 때)
- 반의어: loads fine, comes up

## "any mention of a "back up now" button"
- 레지스터: professional
- 출처: transcript:pm-notes-my-task 2fb60678 (하위 에이전트 프롬프트)
- 맥락: 문서에 어떤 언급이 있는지 찾아 달라고 요청 목록에 넣을 때
- 한국어: "지금 백업" 버튼을 언급한 대목이 있는지
- 설명: `any mention of X` 는 "X 를 조금이라도 다룬 곳"입니다. 동사 없이 명사구만으로 요청 항목 하나가 됩니다. 동사는 `back up` 두 단어, 명사·형용사는 `backup` 한 단어입니다. 같은 프롬프트에 `automatic backup` 과 `back up notes` 가 나란히 나옵니다.
- 예문: Search the contract for any mention of early termination fees.
- 유사어: any reference to X (격식), anything about X (회화), whether X comes up (동사로 풀기)

## "a Premium-only feature"
- 레지스터: technical, professional
- 출처: transcript:pm-notes-my-task 2fb60678 (하위 에이전트 프롬프트)
- 맥락: 기능이 특정 요금제·환경에서만 된다고 말할 때(제품 문서·문의)
- 한국어: 프리미엄 요금제에서만 되는 기능
- 설명: `명사-only` 를 하이픈으로 이어 명사 앞에 붙입니다. `desktop-only`, `read-only`, `admin-only` 가 같은 틀입니다. 같은 프롬프트의 `available on desktop only` 처럼 서술어 자리에서는 하이픈 없이 뒤에 둡니다.
- 예문: Scheduled exports are an admin-only feature, so regular users won't see the menu.
- 유사어: available only on Premium (풀어 쓴 문장형), exclusive to Premium (마케팅 말투), gated behind Premium (개발자 말투, "막아 놓은")
- 반의어: available on all plans, free for everyone

## "The call ends your run, so make it your last step."
- 레지스터: technical
- 출처: transcript:pm-notes-my-task 2fb60678 (system 안내)
- 맥락: 어떤 동작이 되돌릴 수 없는 종료를 부르니 순서를 지키라고 할 때
- 한국어: 그 호출로 실행이 끝나니 맨 마지막에 하라
- 설명: 사실(`ends your run`)과 지시(`make it your last step`)를 `so` 로 이었습니다. `make it + 명사` 는 "그것을 ~로 삼아라"입니다. 규칙만 던지지 않고 이유를 앞에 둬서 받아들이기 쉽습니다.
- 예문: Submitting the form locks your answers, so make it your last step.
- 유사어: do it last (회화, 가장 짧음), save it for the end (구어), call it only when everything else is done (풀어서)
- 반의어: do it first, start with it

## "plain text you write at the end is not delivered"
- 레지스터: technical
- 출처: transcript:pm-notes-my-task 2fb60678 (system 안내)
- 맥락: 정해진 경로 밖으로 낸 출력은 전달되지 않는다고 경고할 때
- 한국어: 끝에 그냥 적은 글은 전달되지 않는다
- 설명: 주어가 `plain text (that) you write at the end` 로 깁니다. 관계대명사를 생략한 접촉절입니다. 누가 전달하는지는 중요하지 않아 수동태 `is not delivered` 로 닫았습니다.
- 예문: Comments you leave in the draft are not delivered to the reviewer until you press Submit.
- 유사어: never reaches the caller (능동, 도착점을 밝힘), gets dropped (구어, 중간에 버려짐), is discarded (문어)
- 반의어: reaches your caller, gets through

## "carry no sub-second digits"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 [assistant]
- 맥락: 데이터 값의 정밀도를 설명할 때(스키마 문서·커밋 메시지)
- 한국어: 초 아래 자릿수가 없다
- 설명: 원문은 `Hitachi timestamps carry no sub-second digits` 입니다. `carry` 는 값이 정보를 "싣고 있다"는 뜻이고 `carry no X` 로 부정합니다. `sub-second` 는 1초보다 작은 단위를 묶어 부르는 말입니다.
- 예문: The log timestamps carry no time zone, so we assume UTC.
- 유사어: have second-level precision (정밀도 용어로), are truncated to the second (잘렸다는 뜻이 섞임), don't include milliseconds (구체 단위로)
- 반의어: have millisecond precision, include fractional seconds

## "changed on disk since you last read it"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (system 알림)
- 맥락: 내가 본 뒤로 파일이 바뀌었다고 알릴 때(도구 메시지·동료에게)
- 한국어: 네가 마지막으로 읽은 뒤로 디스크에서 바뀌었다
- 설명: `since + 과거 시점` 이 붙었는데 동사는 과거형 `changed` 입니다. 현재완료가 정석이지만 알림문이나 미국 구어에서는 과거형도 흔합니다. `since you last read it` 의 `last` 는 부사로 동사 앞에 놓였습니다.
- 예문: The config has changed on disk since you last opened it, so reload before you edit.
- 유사어: was modified after your last read (격식·로그 문체), is newer than your copy (비교로 표현), has moved on since you looked (구어)

## "storage on hold"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MEMORY.md 색인)
- 맥락: 일을 취소하지 않고 잠시 멈춰 뒀다고 상태를 적을 때(메모·회의)
- 한국어: 스토리지 작업은 보류 중
- 설명: `on hold` 는 다시 시작할 여지를 남긴 중단입니다. 메모에서는 동사 없이 `X on hold` 로 씁니다. 문장으로는 `put X on hold`, `X is on hold` 가 됩니다. 원문은 뒤에 `would need a tool-side scheduled task` 를 붙여 재개 조건까지 적었습니다.
- 예문: We put the migration on hold until the vendor confirms the new API.
- 유사어: deferred (문서체, 뒤로 미룸), paused (가장 중립), on the back burner (구어, 우선순위가 밀림), shelved (사실상 접음)
- 반의어: back on track, resumed

## "stay invisible until office_utils is updated on the host"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MEMORY.md 색인)
- 맥락: 배포 순서 때문에 기능이 아직 안 보인다고 설명할 때
- 한국어: 호스트의 office_utils 가 갱신되기 전까지는 계속 안 보인다
- 설명: `stay + 형용사 + until` 은 "그때까지 그 상태가 이어진다"입니다. `are invisible` 보다 시간의 흐름이 느껴지고, 무엇이 풀어 주는지를 `until` 절이 알려 줍니다.
- 예문: The new columns stay invisible until the dashboard cache is rebuilt.
- 유사어: won't show up until (회화), remain hidden until (문어), don't take effect until (효력에 초점)
- 반의어: show up right away, are visible immediately

## "diff before commit"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MEMORY.md 색인)
- 맥락: 커밋 전에 바뀐 내용을 직접 확인하라는 짧은 수칙(메모·팀 규칙)
- 한국어: 커밋하기 전에 diff 를 봐라
- 설명: `diff` 를 동사로 쓴 명령문입니다. 원문 줄은 `Codex edits despite read-only brief — shared-worktree consult rewrote my file; diff before commit.` 로, 제목·사건·교훈을 대시와 세미콜론으로 끊었습니다. `despite + 명사` 는 "~인데도"이고 뒤에 절이 올 수 없습니다.
- 예문: Someone else may have touched the file, so diff before you commit.
- 유사어: review your changes before committing (풀어 쓴 문장), check the diff first (회화), eyeball the diff (구어, 훑어보다)
