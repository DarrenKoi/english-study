# 2026-12-13 — 새 표현

오늘 배치는 pm_notes 대화 두 개와 어제 자 english-study 실행 기록입니다. 직접 쓴 말은 지표 질문 세 개와 문서 정리 요청이고 `push` 한 단어만 빼면 모두 한국어입니다. 영어는 대화에 실려 온 시스템 안내문, 스킬 설명, 커넥터 지침에서 골랐습니다. 지시문이라 "무엇을 하고, 안 되면 어떻게 넘어가라"는 문장이 많습니다. 작업 요청 메일이나 운영 문서에 옮겨 쓰기 좋은 꼴입니다.

## "Be sure to adhere to these instructions."
- 레지스터: professional
- 출처: transcript:pm-notes [system] (프로젝트 지침을 붙이는 안내문)
- 맥락: 규정·지침을 반드시 따르라고 못 박을 때(공지·정책 문서, 격식)
- 한국어: 이 지침을 반드시 지키세요.
- 설명: `adhere to` 는 "달라붙다"에서 온 말이라 규칙에 딱 붙어 벗어나지 않는다는 느낌입니다. `follow` 보다 딱딱하고 대상은 규칙, 기준, 일정 같은 명사입니다. `Be sure to` 는 명령문 앞에 붙여 "잊지 말고"를 얹습니다.
- 예문: Be sure to adhere to the naming convention when you add new config files.
- 유사어: follow (가장 평이, 어디서나), stick to (회화체), comply with (법규·계약, 가장 격식)
- 반의어: deviate from (벗어나다), disregard (무시하다)

## "it isn't part of the user's message"
- 레지스터: professional, technical
- 출처: transcript:pm-notes [system] (자동 첨부 컨텍스트 안내)
- 맥락: 덧붙은 정보가 상대의 요청 본문이 아니라고 선을 그을 때(문서·메일, 중간 격식)
- 한국어: 그건 사용자가 보낸 메시지의 일부가 아니다.
- 설명: 원문은 `Claude Code attached this context automatically; it isn't part of the user's message.` 입니다. 세미콜론 앞에서 사실을 말하고 뒤에서 그 뜻을 정리합니다. `be part of` 는 관사 없이 쓰는 편이 자연스럽습니다(`a part of` 도 틀리진 않지만 덩어리 하나를 세는 느낌이 납니다).
- 예문: The signature block is added by the mail server; it isn't part of the original message.
- 유사어: it doesn't come from the user (출처 쪽에서 말함), it's separate from the request (평이), it falls outside the request (문어체)
- 반의어: it's built into the message (메시지에 들어 있다)

## "from here on"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes [system] (커밋·PR 서명 안내)
- 맥락: 지금 이 시점 뒤로 규칙이 바뀐다고 알릴 때(회의·안내문, 구어와 문어 모두)
- 한국어: 지금부터는, 이 뒤로는
- 설명: 원문은 `pull requests you create from here on` 처럼 명사구 뒤에 붙어 "앞으로 만드는 것"으로 범위를 자릅니다. 이전 것은 그대로 두고 이후만 바뀐다는 뜻이 들어 있죠. `from now on` 과 거의 같고 `here` 는 문서나 대화 안의 "이 지점"을 가리키는 맛이 납니다.
- 예문: From here on, every schema change needs a migration script.
- 유사어: from now on (가장 흔함), going forward (업무 회화·메일), henceforth (아주 격식, 계약서)
- 반의어: up to this point (여기까지는), until now (지금까지는)

## "This session is non-interactive, so Claude cannot run the OAuth flow here."
- 레지스터: technical
- 출처: transcript:english-study [system] (MCP 인증 안내)
- 맥락: 무인 실행이라 사람 입력이 필요한 단계를 못 밟는다고 설명할 때(기술 문서·장애 보고)
- 한국어: 이 세션은 사람이 응답할 수 없는 방식이라 여기서는 OAuth 절차를 돌릴 수 없다.
- 설명: `non-interactive` 는 실행 중에 사람이 끼어들 수 없는 방식(cron, CI, 배치)입니다. `so` 하나로 원인과 결과를 잇고 끝의 `here` 가 "다른 데서는 된다"는 여지를 남깁니다. `run the flow` 는 인증처럼 여러 단계로 된 절차를 끝까지 밟는다는 말입니다.
- 예문: The nightly job is non-interactive, so it cannot prompt for a password.
- 유사어: unattended (지켜보는 사람 없이), headless (화면 없이 돌아가는), batch mode (일괄 실행)
- 반의어: interactive (대화형), attended (사람이 지켜보는)

## "the capability is unavailable until they do"
- 레지스터: professional, technical
- 출처: transcript:english-study [system] (MCP 인증 안내)
- 맥락: 상대가 선행 조치를 하기 전에는 기능을 못 쓴다고 알릴 때(지원 답변·안내문)
- 한국어: 그렇게 하기 전까지는 그 기능을 쓸 수 없다.
- 설명: 끝의 `do` 가 앞에 나온 동사구(authorize it)를 통째로 대신합니다. 같은 말을 되풀이하지 않는 대동사 용법입니다. `until` 절은 미래 일이어도 현재형을 씁니다.
- 예문: Export is unavailable until an admin approves the request, and it stays that way until they do.
- 유사어: it won't work until they do (회화체), it stays locked until then (비유를 섞은 구어), access is pending authorization (공문 어투)
- 반의어: it works out of the box (설정 없이 바로 된다)

## "even if they didn't name it explicitly"
- 레지스터: professional
- 출처: transcript:english-study [system] (MCP 인증 안내)
- 맥락: 상대가 콕 집어 말하지 않았어도 해당된다고 범위를 넓힐 때(지침·요구사항 문서)
- 한국어: 그것을 명시적으로 거론하지 않았더라도
- 설명: `name` 을 동사로 써서 "이름을 대다, 지목하다"입니다. `explicitly` 는 돌려 말하지 않고 글자로 적었다는 뜻이고 반대는 `implicitly` 입니다. `even if` 는 조건이 참이든 아니든 결론이 같다고 말합니다.
- 예문: Flag any change that touches billing, even if the ticket didn't name it explicitly.
- 유사어: even if it goes unmentioned (문어체), whether or not they spelled it out (회화체), even if only implied (짧은 문어체)
- 반의어: only when explicitly asked (명시적으로 요청받았을 때만)

## "calling them directly will fail with InputValidationError"
- 레지스터: technical
- 출처: transcript:english-study [system] (지연 로딩 도구 안내)
- 맥락: 어떤 오류로 실패할지 미리 알려 줄 때(API 문서·코드 리뷰)
- 한국어: 직접 호출하면 InputValidationError 로 실패한다.
- 설명: `fail with + 오류 이름` 은 "그 오류를 내며 실패한다"는 굳은 꼴입니다. 동명사 `calling them directly` 가 주어라서 `if you call` 없이 조건을 품습니다. 원문 앞 절 `Their schemas are NOT loaded` 가 이유이고 대시 뒤가 그 결과입니다.
- 예문: Running the script without the token will fail with a 401 error.
- 유사어: throw (언어 차원의 예외를 던질 때), error out with (구어), be rejected with (서버가 거절할 때)
- 반의어: go through (통과하다), succeed (성공하다)

## "print only the answer, not a raw Bash or Read result"
- 레지스터: technical
- 출처: transcript:pm-notes [system] (context-mode 지침)
- 맥락: 가공 안 한 출력을 통째로 내놓지 말고 결론만 달라고 할 때(지시문·코드 리뷰)
- 한국어: Bash 나 Read 결과를 날것으로 내놓지 말고 답만 출력해라.
- 설명: `A, not B` 대비로 원하는 것과 원치 않는 것을 한 줄에 세웁니다. `raw` 는 손대지 않은 원본 그대로라는 뜻이라 `raw data`, `raw output`, `raw log` 로 널리 씁니다.
- 예문: Print only the row count, not the raw query output.
- 유사어: unprocessed (문어체), as-is (있는 그대로, 구어), verbatim (글자 그대로)
- 반의어: summarized (요약한), filtered (걸러 낸)

## "Use it even when they do not say how"
- 레지스터: professional
- 출처: transcript:pm-notes [system] (UpNote 스킬 설명)
- 맥락: 상대가 방법을 정해 주지 않아도 이 수단을 쓰라고 적을 때(지침·매뉴얼)
- 한국어: 어떻게 하라는 말이 없어도 이걸 써라.
- 설명: `say how` 뒤에 `to do it` 이 빠져 있습니다. 의문사만 남기고 뒤를 자르는 생략은 영어에서 흔합니다(`I don't know why.`, `Tell me when.`). `even when` 은 실제로 자주 생기는 상황을 가리키고 `even if` 는 가정에 가깝습니다.
- 예문: Run the linter before every commit, even when the reviewer does not say how strict to be.
- 유사어: regardless of whether they specify a method (문어체), no matter how they phrase it (회화체)
- 반의어: only when told to (시킬 때만)

## "each cover a different part"
- 레지스터: professional, technical
- 출처: transcript:pm-notes [system] (UpNote 스킬 설명)
- 맥락: 여러 수단이 서로 다른 영역을 맡는다고 설명할 때(설계 문서·도구 소개)
- 한국어: 저마다 다른 부분을 맡는다.
- 설명: 원문은 `the URL scheme, backup files and screen control each cover a different part` 입니다. 주어가 복수이고 `each` 가 그 뒤에 부사처럼 붙으면 동사는 복수형(`cover`)입니다. `Each of them covers` 처럼 `each` 가 주어 머리로 오면 단수가 됩니다. 한국인이 자주 헷갈리는 수 일치 지점입니다.
- 예문: The three dashboards each cover a different part of the pipeline.
- 유사어: each handle a separate piece (구어), are responsible for different areas (격식), split the work between them (일을 나눈다는 쪽)
- 반의어: overlap (겹치다), duplicate each other (서로 중복되다)

## "whatever access they have"
- 레지스터: professional
- 출처: transcript:pm-notes [system] (Google Drive 커넥터 지침)
- 맥락: 조건이 어떻든 결론이 같다고 덧붙일 때(정책 설명·지원 답변)
- 한국어: 그 사람 권한이 어떻든 간에
- 설명: `whatever + 명사 + 주어 + 동사` 가 양보절을 만듭니다. `no matter what access they have` 를 줄인 꼴이고 문장 가운데 쉼표로 끼워 넣습니다. 원문은 `this connector can usually only change files it made, whatever access they have` 입니다.
- 예문: The audit log is read-only, whatever role you have.
- 유사어: no matter what access they have (풀어 쓴 회화체), regardless of their access level (문어체), irrespective of permissions (아주 격식)

## "and do the rest"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes [system] (Google Drive 커넥터 지침)
- 맥락: 안 되는 건 넘기고 나머지를 처리하라고 시킬 때(업무 지시, 구어와 문어 모두)
- 한국어: 나머지는 진행해라.
- 설명: 원문은 `Skip each file where the value is false, because Drive will refuse the change, and do the rest.` 입니다. `skip A and do the rest` 가 한 묶음으로, 하나가 막혔다고 전체를 멈추지 말라는 지시가 됩니다. `the rest` 는 뒤에 명사가 없어도 "남은 것 전부"입니다.
- 예문: Skip the two tests that need the database and do the rest.
- 유사어: carry on with the others (계속 이어 가라), handle the remainder (문어체), take care of everything else (회화체)
- 반의어: stop at the first failure (첫 실패에서 멈추다), abort the whole run (전체를 중단하다)

## "Search tools are session-based."
- 레지스터: technical
- 출처: transcript:english-study [system] (Desktop Commander 지침)
- 맥락: 도구가 호출 한 번이 아닌 세션 단위로 돌아간다고 설명할 때(API 문서)
- 한국어: 검색 도구는 세션 단위로 동작한다.
- 설명: `명사-based` 는 "~을 기반·단위로 하는" 형용사를 찍어 내는 틀입니다(`file-based`, `token-based`, `usage-based pricing`). 뒤 문장이 세션을 열고(`creates`), 결과를 읽고(`reads`), 일찍 끝내는(`ends it early`) 세 동작으로 풀어 줍니다.
- 예문: Billing is usage-based, so idle servers cost nothing.
- 유사어: stateful (상태를 유지하는, 기술 용어), tied to a session (풀어 쓴 말)
- 반의어: stateless (상태 없는), one-shot (한 번 호출로 끝나는)
