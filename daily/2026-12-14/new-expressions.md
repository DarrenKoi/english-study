# 2026-12-14 — 새 표현

오늘 배치는 skewnono 기여 안내 문서 8개와 pm_notes 대화 3개입니다. 문서는 전부 한국어라 영어 표현은 대화 쪽에서만 골랐습니다. 두 군데가 쓸 만했습니다. 하나는 UpNote 공식 문서를 조사하라고 보조 에이전트에게 준 지시문이고, 다른 하나는 세션이 길어져 자동으로 만들어진 작업 요약입니다. 앞쪽은 "확인한 것만 말하라"는 조사 의뢰 문장, 뒤쪽은 "무엇을 했고 어디서 막혔고 어떻게 돌아갔나"를 적는 작업 보고 문장이 많습니다.

## "report only what they actually say"
- 레지스터: professional
- 출처: transcript:pm-notes-my-task [agent-prompt] (UpNote 공식 문서 조사 지시)
- 맥락: 조사·검토를 맡기면서 추측을 섞지 말라고 선을 그을 때(업무 의뢰, 글)
- 한국어: 문서에 실제로 적힌 것만 보고하세요.
- 설명: `only what + 주어 + 동사` 가 범위를 좁히고 `actually` 가 "네 짐작 말고 진짜로"를 얹습니다. `they` 는 앞에 나온 pages 를 받습니다. 사람이 아니라 문서가 `say` 한다는 점도 영어다운 쓰임입니다.
- 예문: Read the vendor's release notes and report only what they actually say about the breaking change.
- 유사어: stick to what the source says (회화체), do not infer beyond the text (더 격식, 금지형), quote the source directly (인용을 요구할 때)
- 반의어: read between the lines (행간을 읽다), speculate (추측하다)

## "say "not mentioned on the pages fetched" rather than "does not exist""
- 레지스터: professional
- 출처: transcript:pm-notes-my-task [agent-prompt]
- 맥락: "못 찾았다"와 "없다"를 구분해서 보고하라고 요구할 때(조사 의뢰, 리뷰 코멘트)
- 한국어: "없다"가 아니라 "가져온 페이지에는 언급이 없다"고 쓰세요.
- 설명: `A rather than B` 는 둘 중 A 를 고르라는 틀입니다. `the pages fetched` 는 `the pages that were fetched` 를 줄인 꼴로, 과거분사가 명사 뒤에 붙었습니다. 본 범위를 밝혀 두면 단정이 줄어듭니다.
- 예문: If the log has no entry for that job, say "not found in the logs I checked" rather than "it never ran".
- 유사어: instead of (가장 평이), as opposed to (대비를 강조, 격식), not A but B (강한 정정)

## "Keep it concise and factual"
- 레지스터: professional
- 출처: transcript:pm-notes-my-task [agent-prompt]
- 맥락: 보고서나 답변의 분량과 톤을 주문할 때(의뢰 마지막 줄, 글)
- 한국어: 짧게, 사실만 적으세요.
- 설명: `keep + 목적어 + 형용사` 는 "~한 상태로 유지하라"입니다. `concise` 는 짧되 빠진 것이 없다는 뜻이라 그냥 `short` 보다 칭찬에 가깝습니다. `factual` 은 의견과 수식을 빼라는 주문입니다.
- 예문: Keep the incident summary concise and factual; we will discuss causes in the review meeting.
- 유사어: keep it short and to the point (회화체), be brief (더 짧고 딱딱함), stick to the facts (사실만 강조)
- 반의어: long-winded (장황한), speculative (추측성의)

## "include the exact URL patterns verbatim"
- 레지스터: technical, professional
- 출처: transcript:pm-notes-my-task [agent-prompt]
- 맥락: 요약하지 말고 원문 글자 그대로 옮기라고 할 때(오류 메시지, 명령어, 주소를 다루는 글)
- 한국어: URL 패턴은 한 글자도 바꾸지 말고 그대로 넣으세요.
- 설명: `verbatim` 은 "글자 그대로"라는 부사입니다. 같은 요약문에 `kept verbatim`(그대로 보존된)으로도 나왔습니다. `exact` 와 뜻이 겹치지만 일부러 겹쳐 써서 바꿔 쓰지 말라는 요구를 못 박습니다.
- 예문: Please paste the error message verbatim instead of describing it.
- 유사어: word for word (회화체), as-is (손대지 않고), literally (구어, 뜻이 흐려지기 쉬움)
- 반의어: paraphrase (풀어서 옮기다), summarize (요약하다)

## "back-calculation showed Table 2 matches 116 defects + 5,000 normal"
- 레지스터: technical
- 출처: transcript:pm-notes [user] (자동 생성된 세션 요약)
- 맥락: 결과 수치에서 거꾸로 입력값을 추정했다고 밝힐 때(분석 보고, 논문 검증)
- 한국어: 역산해 보니 표 2는 결함 116장에 정상 5,000장일 때 맞아떨어졌다.
- 설명: `back-calculate` 는 결과에서 원인 쪽 숫자를 거꾸로 계산한다는 말입니다. 결과가 주어 자리에 오고 동사가 `showed` 라서 "내가 계산했다"보다 "계산이 보여 줬다"는 객관적인 말투가 됩니다. `match` 는 수치가 들어맞는다는 뜻입니다.
- 예문: Back-calculation from the reported F1 showed that the test set must contain 116 defects, not 58.
- 유사어: working backward from the numbers (회화체), reverse-engineering the figures (과정이 복잡할 때), deriving it from the reported metrics (격식)

## "abandoned that check and used `git log` with times instead"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes [user] (세션 요약, Errors and fixes)
- 맥락: 막힌 방법을 접고 다른 길로 갔다고 보고할 때(작업 기록, 회고)
- 한국어: 그 확인은 접고 시간이 찍힌 git log 를 대신 썼다.
- 설명: `abandon` 은 하던 것을 도중에 그만둔다는 말입니다. 문장 끝의 `instead` 가 대체 수단을 가리킵니다. "실패했다"로 끝내지 않고 무엇으로 바꿨는지까지 한 문장에 담는 꼴이라 보고에 좋습니다.
- 예문: The API kept timing out, so I abandoned that approach and read the data from the nightly dump instead.
- 유사어: dropped it and went with (회화체), gave up on (감정이 조금 실림), switched to (전환만 담담하게)
- 반의어: stuck with (끝까지 밀고 갔다), persisted with (격식)

## "None explicitly outstanding."
- 레지스터: professional
- 출처: transcript:pm-notes [user] (세션 요약, Pending Tasks)
- 맥락: 남은 일이 없다고 상태를 보고할 때(인수인계, 주간 보고)
- 한국어: 명시적으로 남은 일은 없음.
- 설명: `outstanding` 은 "뛰어난" 말고 "아직 처리되지 않은"이라는 뜻이 따로 있습니다. 업무 영어에서는 이쪽이 더 자주 나옵니다(outstanding issues, outstanding balance). `explicitly` 를 넣어 "요청받은 것 중에는"으로 범위를 좁혔습니다.
- 예문: There are two outstanding review comments on the pull request.
- 유사어: pending (대기 중, 가장 흔함), open (이슈·티켓에), unresolved (문제가 안 풀렸다는 어감)
- 반의어: resolved (해결된), closed (닫힌)

## "hit a 409 on the artifact"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes [user] (세션 요약, Current Work)
- 맥락: 작업 중 오류를 만났다고 동료에게 말할 때(구어, 채팅)
- 한국어: 아티팩트에서 409 오류를 만났다.
- 설명: `hit + 오류` 는 "~에 부딪혔다"입니다. 상태 코드는 셀 수 있는 명사처럼 `a 409` 로 씁니다. 격식 문서에서는 `received a 409 Conflict response` 로 풉니다.
- 예문: I hit a 403 on the staging bucket, so I think my token has expired.
- 유사어: ran into (가장 흔한 회화체), got (제일 가벼움), encountered (격식)

## "is concurrently editing this same folder"
- 레지스터: technical
- 출처: transcript:pm-notes [user] (세션 요약, Problem Solving)
- 맥락: 여럿이 같은 대상을 동시에 고치고 있다고 경고할 때(작업 공유, 충돌 설명)
- 한국어: 바로 이 폴더를 동시에 편집하고 있다.
- 설명: `concurrently` 는 `at the same time` 의 기술 문서 말투이고 동시성(concurrency)에서 온 단어입니다. `this same folder` 는 `this` 와 `same` 을 겹쳐 "다른 데가 아니라 바로 이"를 강조합니다.
- 예문: Two deploy jobs were concurrently writing to the same config file, which corrupted it.
- 유사어: at the same time (평이), simultaneously (격식, 정확히 같은 순간), in parallel (나란히 따로 진행)
- 반의어: sequentially (차례로), one at a time (하나씩)

## "accuracy trap under class imbalance"
- 레지스터: technical
- 출처: transcript:pm-notes [user] (세션 요약, Key Technical Concepts)
- 맥락: 정확도 하나만 보면 속는다고 지표를 설명할 때(ML 평가, 발표)
- 한국어: 클래스 불균형에서 생기는 정확도의 함정.
- 설명: `under + 조건` 은 "~인 상황에서"입니다(under load, under pressure). 정상이 98%면 전부 정상이라고 답해도 정확도 98%가 나옵니다. 그 착시를 `trap` 한 단어로 부릅니다.
- 예문: With only 116 defects in 5,116 images, reporting accuracy alone is a trap under class imbalance.
- 유사어: the accuracy paradox (통계 용어), a misleading metric (평이), a skewed baseline (기준선이 치우쳤다는 쪽)

## "zsh mangled ... in a git show loop"
- 레지스터: technical, conversational
- 출처: transcript:pm-notes [user] (세션 요약, Errors and fixes)
- 맥락: 도구가 입력을 엉뚱하게 바꿔 버렸다고 말할 때(디버깅 대화, 버그 보고)
- 한국어: zsh 가 (문자열을) 망가뜨렸다.
- 설명: `mangle` 은 형태를 알아볼 수 없게 뭉갠다는 동사입니다. 인코딩이 깨지거나 셸이 변수를 잘못 펼쳤을 때 씁니다. 도구를 주어로 세워 "누가 망쳤나"를 분명히 합니다.
- 예문: Excel mangled the lot IDs by stripping the leading zeros.
- 유사어: garbled (글자·신호가 깨졌을 때), corrupted (데이터 손상, 격식), messed up (casual)
- 반의어: preserved (보존했다), left intact (그대로 뒀다)

## "found no public fab deployment of instruction-tuned VLM on SEM"
- 레지스터: professional
- 출처: transcript:pm-notes [user] (세션 요약, 회사별 조사 결과)
- 맥락: 조사했지만 사례를 찾지 못했다고 결과를 적을 때(조사 보고, 격식)
- 한국어: 공개된 양산 적용 사례는 찾지 못했다.
- 설명: `found no + 명사` 는 `did not find any` 보다 짧고 문어적입니다. "없다"가 아니라 "찾지 못했다"라서 조사 범위 밖에 있을 여지를 남깁니다. `instruction-tuned` 처럼 `명사-과거분사` 를 하이픈으로 묶으면 형용사가 됩니다.
- 예문: We found no evidence of data loss in the three days of logs we reviewed.
- 유사어: could not find any (회화체), turned up nothing (casual), no such case has been reported (수동, 더 격식)
- 반의어: identified several (여럿 확인했다)

## "were verified only by Codex (stated in the doc)"
- 레지스터: professional
- 출처: transcript:pm-notes [user] (세션 요약, Problem Solving)
- 맥락: 내가 직접 확인하지 않은 부분을 구분해 밝힐 때(검증 범위 보고)
- 한국어: Codex 만 확인했다(문서에 그렇게 적어 둠).
- 설명: `only` 가 `by Codex` 바로 앞에 놓여 "확인한 쪽이 하나뿐"이라는 뜻이 됩니다. 수동태를 써서 확인된 대상을 주어로 세웠습니다. 괄호 속 `stated in the doc` 은 `which is stated` 를 줄인 과거분사 꼴입니다.
- 예문: The migration steps were verified only by the vendor, so we should rerun them on staging.
- 유사어: checked by X alone (평이), not independently confirmed (부정형, 격식), taken on X's word (casual, 믿고 넘어갔다는 어감)
- 반의어: cross-checked (교차 확인한), independently verified (독립적으로 검증한)

## "proceeded since this was a republish of a script-generated page"
- 레지스터: professional
- 출처: transcript:pm-notes [user] (세션 요약, Errors and fixes)
- 맥락: 걸리는 점이 있었지만 진행한 이유를 댈 때(작업 기록, 의사결정 설명)
- 한국어: 스크립트가 만든 페이지를 다시 올리는 것뿐이라 그대로 진행했다.
- 설명: `since` 는 시간 말고 이유도 나타냅니다. 듣는 쪽도 수긍할 만한 이유를 가볍게 댈 때 `because` 대신 씁니다. `proceed` 는 멈칫한 뒤에 계속 간다는 격식 동사입니다. `republish` 는 여기서 명사로 쓰였습니다.
- 예문: The linter warning was unrelated to my change, so I proceeded since the tests all passed.
- 유사어: went ahead (회화체), carried on (영국식 회화), continued regardless (무시하고 갔다는 어감)
- 반의어: held off (보류했다), stopped to check (멈추고 확인했다)

## "Content reviewed; publishing over the live version."
- 레지스터: professional, technical
- 출처: transcript:pm-notes [assistant]
- 맥락: 지금 하는 일을 한 줄로 알릴 때(커밋 메시지, 채팅 상태 보고)
- 한국어: 내용 확인 끝. 게시 중인 버전에 덮어써서 올립니다.
- 설명: 주어와 be 동사를 뺀 전보체입니다. `Content (has been) reviewed; (I am) publishing ...`. 세미콜론이 끝난 일과 하는 일을 가릅니다. `publish over` 의 `over` 는 덮어쓴다는 뜻이고 `live` 는 지금 서비스 중인 것을 가리킵니다.
- 예문: Tests passed; deploying over the current production build.
- 유사어: overwrite the live version (덮어쓰기를 직접 말함), replace the published copy (평이), push on top of (casual)

## "briefly describe the type and where it is located"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] (OASIS 논문의 평가 질문 인용)
- 맥락: 무엇을 얼마나 자세히 답할지 정해 주는 질문·지시문에서(프롬프트, 설문)
- 한국어: 종류와 위치를 간단히 설명하세요.
- 설명: `describe` 의 목적어가 둘입니다. 명사(`the type`)와 간접의문문(`where it is located`)을 `and` 로 묶었습니다. 간접의문문 안은 평서문 어순이라 `where is it located` 가 아닙니다.
- 예문: If the build fails, briefly describe the error and where it occurs.
- 유사어: give a short description of (명사형, 평이), summarize (요약에 초점), outline (뼈대만)
- 반의어: describe in detail (자세히), elaborate on (길게 풀어 설명하다)

## "do not preface with "I'll continue" or similar"
- 레지스터: professional
- 출처: transcript:pm-notes [user] (세션 요약 끝의 이어가기 지시)
- 맥락: 군말 없이 본론부터 시작하라고 할 때(작성 지침, 스타일 가이드)
- 한국어: "이어서 하겠습니다" 같은 말로 시작하지 마세요.
- 설명: `preface` 는 명사로 "머리말", 동사로 "~을 앞에 깔고 시작하다"입니다. 보통 `preface A with B` 로 쓰는데 여기서는 목적어가 빠졌습니다. `or similar` 는 `or something similar` 를 줄인 말이고 목록 끝에 붙입니다.
- 예문: Do not preface your answer with an apology; just give the fix.
- 유사어: open with (회화체), lead with (가장 먼저 내세우다), start by saying (풀어 쓴 꼴)
- 반의어: get straight to the point (바로 본론으로)
